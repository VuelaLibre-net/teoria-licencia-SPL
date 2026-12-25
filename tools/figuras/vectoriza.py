#!/usr/bin/env python3
"""Pasa a vectores una ilustración de color plano, sin sus rótulos.

Convierte el modelo en ráster de una figura en un SVG de manchas planas que
después usa el script del libro (`arte()` en `esquemas.py`) como dibujo de fondo.
Los rótulos **no se vectorizan**: se borran del modelo y los escribe el script,
en los dos idiomas y con la tipografía de la colección.

El modelo se describe en un diccionario:

    paleta    {"#rrggbb del modelo": "#rrggbb de salida"}; el primero es el fondo
    borrar    [(x0, y0, x1, y1), …] rectángulos que se tapan con el color de su borde
    pintar    [([(x, y), …], "#rrggbb"), …] polígonos que se tapan con ese color
    inundar   [((x, y), "#rrggbb", umbral), …] zonas que se rellenan de ese color desde
              un punto, hasta el contorno oscuro que las cierra
    lineas    colores del modelo que forman líneas finas: se admiten sin zona maciza
    orden     colores de salida que se pintan los últimos, encima de los demás
    mediana   lado, en píxeles, del filtro que alisa el modelo antes de calcarlo: quita
              líneas finas y motas de un paisaje recargado

Las coordenadas son píxeles del modelo, con el origen arriba a la izquierda.
"""

from concurrent.futures import ProcessPoolExecutor
from math import cos, radians, sin
from pathlib import Path

import contourpy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AUMENTO = 3          # la clasificación se hace a este múltiplo de la resolución
TOLERANCIA = 0.32    # desviación máxima de la curva, en píxeles del modelo
MARGEN = 8           # píxeles vacíos que se añaden a una mancha que toca el borde
MINIMO = 7.0         # mancha más pequeña que se conserva, en píxeles cuadrados


def rgb(color):
    return np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)], float)


# --------------------------------------------------------------------------
# De píxeles a manchas
# --------------------------------------------------------------------------
def _ventana(m, r, como):
    """«O» (o «Y») lógica en una ventana cuadrada de lado 2r+1."""
    for eje in (0, 1):
        hecho, ancho = m, 1
        while ancho < 2 * r + 1:
            paso = min(ancho, 2 * r + 1 - ancho)
            hecho = como(hecho, np.roll(hecho, -paso, eje))
            ancho += paso
        m = np.roll(hecho, r, eje)
    return m


def _suaviza(m, sigma):
    r = max(1, int(3 * sigma + 0.5))
    x = np.arange(-r, r + 1)
    k = np.exp(-x ** 2 / (2 * sigma ** 2))
    k /= k.sum()
    for eje in (0, 1):
        m = sum(p * np.roll(m, d, eje) for d, p in zip(x, k))
    return m


def clasifica(imagen, paleta, lineas=()):
    """Índice de la paleta de cada píxel, sin los halos del suavizado de bordes.

    El borde entre una línea oscura y un fondo claro pasa por tonos intermedios
    que se parecen a otros colores de la paleta. Por eso un píxel sólo puede
    tomar un color que tenga cerca una zona maciza de ese mismo color. Los
    colores de `lineas` no la necesitan: son extremos, no tonos intermedios.
    """
    a = np.asarray(imagen, np.float32)
    colores = [rgb(c).astype(np.float32) for c in paleta]
    d = np.stack([np.sqrt(((a - c) ** 2).sum(2)) for c in colores])
    cerca = d.argmin(0)
    macizo = AUMENTO // 2 + 1
    for k, color in enumerate(paleta):
        nucleo = (cerca == k) & (d[k] < (55 if color in lineas else 34))
        if color not in lineas:
            nucleo = _ventana(nucleo, macizo, np.logical_and)
        d[k][~_ventana(nucleo, macizo + 2 * AUMENTO, np.logical_or)] += 1000
    return d.argmin(0)


def tapa(imagen, borrar=(), pintar=(), inundar=()):
    """Borra rótulos del modelo antes de calcarlo."""
    a = np.asarray(imagen).copy()
    for x0, y0, x1, y1 in borrar:
        x1, y1 = min(x1, a.shape[1]), min(y1, a.shape[0])
        marco = np.concatenate([a[y0, x0:x1], a[y1 - 1, x0:x1], a[y0:y1, x0], a[y0:y1, x1 - 1]])
        a[y0:y1, x0:x1] = np.median(marco, 0)
    lienzo = Image.fromarray(a)
    for puntos, color in pintar:
        ImageDraw.Draw(lienzo).polygon(puntos, fill=color)
    for punto, color, umbral in inundar:
        ImageDraw.floodfill(lienzo, punto, tuple(int(v) for v in rgb(color)), thresh=umbral)
    return lienzo


# --------------------------------------------------------------------------
# De contornos a curvas de Bézier (ajuste de Schneider)
# --------------------------------------------------------------------------
def _bezier(c, u):
    u = u[:, None]
    v = 1 - u
    return v ** 3 * c[0] + 3 * v ** 2 * u * c[1] + 3 * v * u ** 2 * c[2] + u ** 3 * c[3]


def _unitario(v):
    n = np.hypot(*v)
    return v / n if n else v


def _ajusta(p, t0, t1, tol, salida):
    largo = np.hypot(*(p[-1] - p[0]))
    if len(p) <= 3:
        salida.append((p[0], p[0] + t0 * largo / 3, p[-1] + t1 * largo / 3, p[-1]))
        return
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    u = s / s[-1]
    for _ in range(4):
        v = 1 - u
        a0, a1 = (3 * v ** 2 * u)[:, None] * t0, (3 * v * u ** 2)[:, None] * t1
        resto = p - (v ** 3 + 3 * v ** 2 * u)[:, None] * p[0] - (u ** 3 + 3 * v * u ** 2)[:, None] * p[-1]
        c00, c01, c11 = (a0 * a0).sum(), (a0 * a1).sum(), (a1 * a1).sum()
        x0, x1 = (a0 * resto).sum(), (a1 * resto).sum()
        det = c00 * c11 - c01 ** 2
        l0 = (x0 * c11 - x1 * c01) / det if abs(det) > 1e-9 else 0
        l1 = (c00 * x1 - c01 * x0) / det if abs(det) > 1e-9 else 0
        if l0 < 1e-3 * largo or l1 < 1e-3 * largo or max(l0, l1) > 3 * s[-1]:
            l0 = l1 = largo / 3
        c = np.array([p[0], p[0] + t0 * l0, p[-1] + t1 * l1, p[-1]])
        q = _bezier(c, u)
        e = np.hypot(*(q - p).T)
        peor = int(e.argmax())
        if e[peor] < tol:
            salida.append(tuple(c))
            return
        if e[peor] > 6 * tol:
            break
        # Un paso de Newton sobre los parámetros antes de volver a ajustar.
        d1 = 3 * (_bezier_d(c, u))
        num, den = ((q - p) * d1).sum(1), (d1 * d1).sum(1)
        u = np.clip(u - np.where(den > 1e-9, num / np.maximum(den, 1e-9), 0), 0, 1)
        u[0], u[-1] = 0, 1
        u = np.maximum.accumulate(u)
    peor = min(max(peor, 1), len(p) - 2)
    a, b = max(peor - 3, 0), min(peor + 3, len(p) - 1)
    centro = _unitario(p[a] - p[b])
    _ajusta(p[:peor + 1], t0, centro, tol, salida)
    _ajusta(p[peor:], -centro, t1, tol, salida)


def _bezier_d(c, u):
    u = u[:, None]
    v = 1 - u
    return v ** 2 * (c[1] - c[0]) + 2 * v * u * (c[2] - c[1]) + u ** 2 * (c[3] - c[2])


def _esquinas(p, paso):
    """Puntos donde el contorno cerrado gira de golpe."""
    n = len(p)
    antes, despues = p - np.roll(p, paso, 0), np.roll(p, -paso, 0) - p
    giro = np.abs(np.arctan2(antes[:, 0] * despues[:, 1] - antes[:, 1] * despues[:, 0],
                             (antes * despues).sum(1)))
    picos = [i for i in np.flatnonzero(giro > 0.75)
             if giro[i] >= max(giro[(i + d) % n] for d in range(-paso, paso + 1))]
    limpio = []
    for i in picos:
        if not limpio or i - limpio[-1] > paso:
            limpio.append(i)
    return limpio


def _remuestrea(p, paso):
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    n = max(8, int(s[-1] / paso))
    x = np.linspace(0, s[-1], n, endpoint=False)
    return np.stack([np.interp(x, s, p[:, 0]), np.interp(x, s, p[:, 1])], 1)


def _trazo(contorno, tolerancia):
    """Contorno cerrado (en píxeles del modelo) → datos de un `path`."""
    p = _remuestrea(contorno, 0.5)
    n = len(p)
    cortes = _esquinas(p, 5) if n > 24 else []
    if not cortes:
        cortes = [0]
    p = np.roll(p, -cortes[0], 0)
    cortes = [c - cortes[0] for c in cortes] + [n]
    p = np.vstack([p, p[:1]])
    curvas = []
    suave = len(cortes) == 2 and not _esquinas(p[:-1], 5)
    for a, b in zip(cortes, cortes[1:]):
        q = p[a:b + 1]
        k = min(4, len(q) - 1)
        t0, t1 = _unitario(q[k] - q[0]), _unitario(q[-1 - k] - q[-1])
        if suave:
            t0 = _unitario(q[k] - q[-1 - k])
            t1 = -t0
        _ajusta(q, t0, t1, tolerancia, curvas)

    def f(v):
        return f"{v:.1f}".rstrip("0").rstrip(".")
    d = f"M{f(curvas[0][0][0])} {f(curvas[0][0][1])}"
    for c0, c1, c2, c3 in curvas:
        cuerda = c3 - c0
        largo = np.hypot(*cuerda) or 1
        recta = all(abs((c[0] - c0[0]) * cuerda[1] - (c[1] - c0[1]) * cuerda[0]) / largo < 0.16
                    for c in (c1, c2))
        if recta:
            d += f"L{f(c3[0])} {f(c3[1])}"
        else:
            d += "C" + " ".join(f"{f(c[0])} {f(c[1])}" for c in (c1, c2, c3))
    return d + "Z"


def _area(p):
    return 0.5 * abs((p[:-1, 0] * p[1:, 1] - p[1:, 0] * p[:-1, 1]).sum())


# --------------------------------------------------------------------------
def vectoriza(origen, destino, paleta, borrar=(), pintar=(), inundar=(), lineas=(), orden=(),
              minimo=MINIMO, tolerancia=TOLERANCIA, mediana=0):
    """Escribe en `destino` el SVG de manchas planas del modelo `origen`."""
    imagen = tapa(Image.open(origen).convert("RGB"), borrar, pintar, inundar)
    if mediana:
        imagen = imagen.filter(ImageFilter.MedianFilter(mediana))
    ancho, alto = imagen.size
    grande = imagen.resize((ancho * AUMENTO, alto * AUMENTO), Image.LANCZOS)
    entrada, salida = list(paleta), list(paleta.values())
    capa = clasifica(grande, entrada, lineas)

    # Varios tonos del modelo pueden ir al mismo color de salida.
    colores = list(dict.fromkeys(salida))
    capa = np.array([colores.index(c) for c in salida])[capa]
    areas = {c: (capa == k).sum() for k, c in enumerate(colores)}
    pila = [colores[0]] + sorted((c for c in colores[1:] if c not in orden),
                                 key=lambda c: -areas[c]) + [c for c in orden if c in colores]
    cuerpo = []
    for n, color in enumerate(pila):
        if n == 0 or not areas[color]:
            continue
        k = colores.index(color)
        propia = capa == k
        encima = np.isin(capa, [colores.index(c) for c in pila[n + 1:]])
        # La capa se mete por debajo de las siguientes para que no queden rendijas.
        mancha = propia | (_ventana(propia, 2 * AUMENTO, np.logical_or) & encima)
        mancha[[0, -1]] = False
        mancha[:, [0, -1]] = False
        # El suavizado es cíclico: a una mancha que toca el borde se le pone margen
        # alrededor; sin él, su contorno saldría abierto.
        r = 2 * AUMENTO
        toca = mancha[:r].any() or mancha[-r:].any() or mancha[:, :r].any() or mancha[:, -r:].any()
        margen = MARGEN if toca else 0
        campo = _suaviza(np.pad(mancha, margen).astype(np.float32), 0.55 * AUMENTO)
        lineas = contourpy.contour_generator(z=campo).lines(0.5)
        trazos = []
        for linea in lineas:
            p = (np.asarray(linea) - margen + 0.5) / AUMENTO
            if len(p) > 6 and _area(p) >= minimo:
                trazos.append(_trazo(p, tolerancia))
        if trazos:
            cuerpo.append(f'<path fill="{color}" d="{"".join(trazos)}"/>')
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" '
        f'fill-rule="evenodd">\n' + "\n".join(cuerpo) + "\n</svg>\n", encoding="utf-8")
    return destino


# --------------------------------------------------------------------------
# Para los `modelos_NN.py`
# --------------------------------------------------------------------------
ARTE = Path(__file__).resolve().parent / "arte"


def rect(x0, y0, x1, y1, color):
    """Rectángulo para `pintar`."""
    return ([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color)


def disco(cx, cy, r, color, hasta=None):
    """Círculo; con `hasta`, sólo la parte que queda por encima de esa altura."""
    puntos = [(cx + r * cos(radians(a)), cy + r * sin(radians(a))) for a in range(0, 360, 3)]
    return ([(x, min(y, hasta or y)) for x, y in puntos], color)


def _calca(carpeta, nombre, clave, opciones):
    origen = next(Path(carpeta).glob(clave + "*"))
    destino = vectoriza(origen, ARTE / f"{nombre}.svg", **opciones)
    return f"{nombre}: {destino.stat().st_size // 1024} KB"


def calca_modelos(modelos, ayuda, argumentos):
    """Calca `modelos` {nombre: (comienzo del archivo, opciones)}, o los que se nombren."""
    if not argumentos:
        raise SystemExit(ayuda)
    carpeta, *nombres = argumentos
    # Cada calco ocupa más de 1 GB mientras clasifica: de cinco en cinco.
    with ProcessPoolExecutor(5) as grupo:
        tareas = [grupo.submit(_calca, carpeta, n, *modelos[n]) for n in nombres or modelos]
        for tarea in tareas:
            print(tarea.result(), flush=True)
