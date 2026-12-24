#!/usr/bin/env python3
"""Servidor local del taller de ilustraciones SPL."""

import argparse
import io
import json
import os
import secrets
from functools import lru_cache
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qs, urlsplit

from PIL import Image, ImageOps

from catalogo import FORMATOS, Libro, imagen_de
from edicion import MAX_IMAGEN, Conflicto, guardar


HOST = "127.0.0.1"
PUERTO = 8765
MAX_PETICION = MAX_IMAGEN * 4 // 3 + 1024 * 1024
CARPETA = Path(__file__).resolve().parent
REPO = CARPETA.parents[1]
MIME = {"PNG": "image/png", "JPEG": "image/jpeg", "WEBP": "image/webp", "SVG": "image/svg+xml"}


@lru_cache(maxsize=256)
def miniatura(ruta, modificacion):
    with Image.open(ruta) as original:
        imagen = ImageOps.exif_transpose(original)
        imagen.thumbnail((480, 360))
        salida = io.BytesIO()
        imagen.save(salida, "WEBP", quality=80)
        return salida.getvalue()


class Taller(ThreadingHTTPServer):
    def __init__(self, raiz, datos):
        self.raiz = raiz
        self.datos = datos
        self.libros = {
            c.parent.name for c in raiz.glob("[0-9][0-9]-*/_quarto.yml")
            if not c.is_symlink() and not c.parent.is_symlink()
        }
        self.token = secrets.token_urlsafe(32)
        self.edicion = Lock()
        super().__init__((HOST, PUERTO), PeticionTaller)


class PeticionTaller(BaseHTTPRequestHandler):
    server: Taller

    def responder(self, contenido, tipo, codigo=HTTPStatus.OK):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenido)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("Content-Security-Policy", (
            "default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; "
            "img-src 'self' blob: data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'"
        ))
        self.end_headers()
        self.wfile.write(contenido)

    def json(self, datos, codigo=HTTPStatus.OK):
        contenido = json.dumps(datos, ensure_ascii=False, default=str).encode()
        self.responder(contenido, "application/json; charset=utf-8", codigo)

    def ejecutar(self, escritura=False):
        try:
            autoridad = f"{HOST}:{PUERTO}"
            if self.headers.get("Host") != autoridad:
                self.json({"error": f"Abre el taller en http://{autoridad}."}, HTTPStatus.FORBIDDEN)
                return
            if escritura:
                if (
                    self.headers.get("Origin") != f"http://{autoridad}" or
                    not secrets.compare_digest(self.headers.get("X-Taller", ""), self.server.token)
                ):
                    self.json({"error": "Recarga el taller antes de guardar."}, HTTPStatus.FORBIDDEN)
                    return
            url = urlsplit(self.path)
            consulta = {k: v[0] for k, v in parse_qs(url.query).items()}
            if escritura:
                self.escribir(url.path, consulta)
            else:
                self.leer(url.path, consulta)
        except Conflicto as error:
            self.json({"error": str(error)}, HTTPStatus.CONFLICT)
        except (ValueError, KeyError) as error:
            self.json({"error": str(error)}, HTTPStatus.BAD_REQUEST)
        except FileNotFoundError:
            self.json({"error": "No se encontró el recurso."}, HTTPStatus.NOT_FOUND)
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as error:
            self.log_error("%s", error)
            self.json({"error": f"Error leyendo o guardando los archivos: {error}"}, HTTPStatus.INTERNAL_SERVER_ERROR)

    def do_GET(self):
        self.ejecutar()

    def do_POST(self):
        self.ejecutar(escritura=True)

    def libro(self, consulta):
        nombre = consulta.get("libro")
        if nombre not in self.server.libros:
            raise FileNotFoundError
        return Libro(self.server.raiz, nombre)

    def imagen(self, libro, consulta):
        clave = consulta.get("imagen", "")
        ruta = libro.imagen(clave)
        if not ruta:
            raise FileNotFoundError
        return clave, ruta

    def leer(self, ruta, consulta):
        recursos = {
            "/": ("index.html", "text/html"),
            "/app.js": ("app.js", "text/javascript"),
            "/estilo.css": ("estilo.css", "text/css"),
        }
        if ruta in recursos:
            archivo, tipo = recursos[ruta]
            self.responder((CARPETA / "web" / archivo).read_bytes(), f"{tipo}; charset=utf-8")
        elif ruta in {"/fuentes/regular", "/fuentes/bold"}:
            peso = "Bold" if ruta.endswith("/bold") else "Regular"
            datos = (REPO / "recursos" / "fonts" / f"LibertinusSans-{peso}.otf").read_bytes()
            self.responder(datos, "font/otf")
        elif ruta == "/api/libros":
            libros = [
                Libro(self.server.raiz, nombre).metadatos() for nombre in sorted(self.server.libros)
            ]
            self.json({"libros": libros, "token": self.server.token})
        elif ruta == "/api/libro":
            libro = self.libro(consulta)
            self.json(list(libro.inventario()))
        elif ruta == "/api/figura":
            libro = self.libro(consulta)
            self.json(libro.detalle(*self.imagen(libro, consulta)))
        elif ruta == "/imagen":
            # Las miniaturas no necesitan volver a recorrer el índice de capítulos.
            nombre = consulta.get("libro")
            if nombre not in self.server.libros:
                raise FileNotFoundError
            archivo = imagen_de(self.server.raiz, self.server.raiz / nombre, consulta.get("imagen", ""))
            if not archivo:
                raise FileNotFoundError
            if consulta.get("mini") == "1" and archivo.suffix.lower() != ".svg":
                self.responder(miniatura(archivo, archivo.stat().st_mtime_ns), "image/webp")
            else:
                self.responder(archivo.read_bytes(), MIME[FORMATOS[archivo.suffix.lower()]])
        else:
            raise FileNotFoundError

    def escribir(self, ruta, consulta):
        if ruta != "/api/figura":
            raise FileNotFoundError
        if self.headers.get_content_type() != "application/json":
            raise ValueError("Se esperaba una petición JSON.")
        largo = int(self.headers.get("Content-Length", 0))
        if largo <= 0 or largo > MAX_PETICION:
            self.json({"error": "El archivo supera el límite de importación."}, HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
            return
        payload = json.loads(self.rfile.read(largo))
        if not isinstance(payload, dict):
            raise ValueError("Se esperaba un objeto con la edición.")
        with self.server.edicion:
            libro = self.libro(consulta)
            clave, imagen = self.imagen(libro, consulta)
            resultado = guardar(libro, clave, imagen, payload, self.server.datos)
        self.json(resultado)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raiz", type=Path, default=REPO, help="raíz del repositorio Quarto")
    estado = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    parser.add_argument("--copias", type=Path, default=estado / "taller-spl" / "copias")
    args = parser.parse_args()
    raiz, datos = args.raiz.resolve(), args.copias.resolve()
    if datos.is_relative_to(raiz):
        parser.error("Las copias de seguridad deben quedar fuera del repositorio.")
    if not any(raiz.glob("[0-9][0-9]-*/_quarto.yml")):
        parser.error("No se encontraron libros en esa raíz.")
    datos.mkdir(parents=True, mode=0o700, exist_ok=True)
    with Taller(raiz, datos) as servidor:
        print(f"Taller de ilustraciones SPL: http://{HOST}:{PUERTO}/", flush=True)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            return


if __name__ == "__main__":
    main()
