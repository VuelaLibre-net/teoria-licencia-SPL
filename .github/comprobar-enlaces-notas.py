#!/usr/bin/env python3
"""Comprueba los enlaces de las notas al pie contra tools/fuentes.yml.

Una nota al pie puede enlazar su cita a la fuente oficial. La URL de ese
enlace, sin el ancla, tiene que figurar en tools/fuentes.yml: así no se cuelan
copias no oficiales ni versiones fechadas que se quedan viejas sin que nadie
lo note. Sin argumentos no usa la red y sirve para el CI.

Con --red descarga además cada página enlazada y comprueba que el ancla
existe. Un 200 no basta: el BOE devuelve el texto entero aunque el ancla no
exista, y el navegador lo abre por el principio sin avisar (el art. 33 del
RD 1180/2018 es #a3-5, no #a33). Junto a cada ancla enseña el texto que la
sigue, para comprobar a ojo que apunta al artículo citado. Un 202, 403 o 429
es el filtro antirrobots de la fuente (EUR-Lex responde 202, la BGA 403), y
también un 200 cuyo contenido es la página de desafío (EASA): cuenta como
«no verificable», no como roto ni como bueno. Esas URL se comprueban a mano
en un navegador. La red no va en el CI porque esas respuestas
lo harían fallar sin que haya nada roto.

Lee los .qmd con `quarto pandoc`, no con un grep: un enlace sólo está dentro
de una nota si el árbol de pandoc lo dice.

Uso: comprobar-enlaces-notas.py [--red] [fichero.qmd ...]
"""
import glob
import html
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from urllib.parse import urldefrag

import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTES = os.path.join(RAIZ, "tools", "fuentes.yml")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
NO_VERIFICABLE = {202, 403, 429}
# Algunos filtros antirrobots responden 200 con una página de desafío en vez
# del documento (EASA: «Client Challenge»). Contarla como buena sería dar por
# comprobado lo que no se ha visto.
DESAFIO = re.compile(r"<title>\s*(Client Challenge|Just a moment|Attention Required)", re.I)


def texto(nodo):
    if isinstance(nodo, list):
        return "".join(texto(n) for n in nodo)
    if isinstance(nodo, dict):
        t = nodo.get("t")
        if t == "Str":
            return nodo["c"]
        if t in ("Space", "SoftBreak", "LineBreak"):
            return " "
        c = nodo.get("c")
        return texto(c) if isinstance(c, (list, dict)) else ""
    return ""


def enlaces_en_notas(nodo, dentro, salida):
    """Recoge (texto, url) de cada Link que cuelga de un Note."""
    if isinstance(nodo, list):
        for n in nodo:
            enlaces_en_notas(n, dentro, salida)
        return
    if not isinstance(nodo, dict):
        return
    t = nodo.get("t")
    if t == "Link" and dentro:
        _, contenido, (url, _) = nodo["c"]
        salida.append((texto(contenido), url))
    dentro = dentro or t == "Note"
    for v in nodo.values():
        if isinstance(v, (list, dict)):
            enlaces_en_notas(v, dentro, salida)


def arbol(ruta):
    # Los atajos de Quarto ({{< ... >}}) no son Markdown: se quitan antes.
    with open(ruta, encoding="utf-8") as f:
        fuente = re.sub(r"\{\{<.*?>\}\}", "", f.read())
    salida = subprocess.run(
        ["quarto", "pandoc", "-f", "markdown", "-t", "json"],
        input=fuente, capture_output=True, text=True, check=True,
    ).stdout
    return json.loads(salida)


def descarga(url):
    """(código, html) de la página; html vacío si no hay cuerpo útil."""
    peticion = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(peticion, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, TimeoutError) as e:
        return f"sin respuesta ({e})", ""


def texto_tras_ancla(pagina, ancla):
    m = re.search(r'\b(?:id|name)="%s"' % re.escape(ancla), pagina)
    if not m:
        return None
    inicio = pagina.find(">", m.end()) + 1  # el resto de la etiqueta no es texto
    resto = re.sub(r"<[^>]+>", " ", pagina[inicio:inicio + 2000])
    return " ".join(html.unescape(resto).split())[:70]


def main():
    args = sys.argv[1:]
    red = "--red" in args
    ficheros = [a for a in args if a != "--red"]
    if not ficheros:
        ficheros = sorted(glob.glob(os.path.join(RAIZ, "[0-9][0-9]-*", "*.qmd"))
                          + glob.glob(os.path.join(RAIZ, "en", "[0-9][0-9]-*", "*.qmd")))

    with open(FUENTES, encoding="utf-8") as f:
        fuentes = yaml.safe_load(f)
    permitidas = {fuente["url"]: fuente for fuente in fuentes if not fuente.get("prefijo")}
    # `en`: la misma fuente en inglés, para la edición inglesa.
    permitidas.update({fuente["en"]: fuente for fuente in fuentes if fuente.get("en")})
    # Una fuente con `prefijo: true` admite cualquier URL que empiece por la
    # suya: el AIP publica cada sección en su propia URL fija.
    prefijos = [fuente["url"] for fuente in fuentes if fuente.get("prefijo")]

    def admitida(base):
        return base in permitidas or any(base.startswith(p) for p in prefijos)

    errores = 0
    usadas = {}  # url completa -> [(fichero, texto)]
    for ruta in ficheros:
        # Sin nota al pie y sin enlace no hay nada que buscar: pandoc tarda
        # casi un segundo por fichero y la mayoría no tienen ninguno.
        with open(ruta, encoding="utf-8") as f:
            crudo = f.read()
        if "^[" not in crudo or "](http" not in crudo:
            continue
        enlaces = []
        enlaces_en_notas(arbol(ruta).get("blocks", []), False, enlaces)
        relativa = os.path.relpath(ruta, RAIZ)
        for etiqueta, url in enlaces:
            base, _ = urldefrag(url)
            if not admitida(base):
                print(f"{relativa}: «{etiqueta}» enlaza a {base}, que no está en tools/fuentes.yml")
                errores += 1
            usadas.setdefault(url, []).append((relativa, etiqueta))

    print(f"{sum(len(v) for v in usadas.values())} enlaces en notas al pie, "
          f"{len(usadas)} URL distintas, {errores} fuera de tools/fuentes.yml.")

    if red:
        paginas = {}
        no_verificables = 0
        for url in sorted(usadas):
            base, ancla = urldefrag(url)
            if base not in paginas:
                paginas[base] = descarga(base)
            codigo, pagina = paginas[base]
            sitio = usadas[url][0]
            if codigo in NO_VERIFICABLE or (codigo == 200 and DESAFIO.search(pagina[:5000])):
                motivo = f"HTTP {codigo}" if codigo != 200 else "página de desafío antirrobots"
                print(f"  ?  {url}  ({motivo}: no verificable)")
                no_verificables += 1
            elif codigo != 200:
                print(f"  ✗  {url}  (HTTP {codigo}) en {sitio[0]}, «{sitio[1]}»")
                errores += 1
            elif ancla:
                tras = texto_tras_ancla(pagina, ancla)
                if tras is None:
                    print(f"  ✗  {url}  (el ancla #{ancla} no existe) en {sitio[0]}, «{sitio[1]}»")
                    errores += 1
                else:
                    print(f"  ✓  {url}  «{sitio[1]}» → {tras}")
            else:
                print(f"  ✓  {url}")
        print(f"Red: {no_verificables} no verificables.")

    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
