import base64
import io
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from catalogo import Libro
from edicion import Conflicto, escribir, guardar


RAIZ = Path(__file__).resolve().parents[2]
LIBRO = "01-derecho-aereo-atc"
IMAGEN = "imagenes/01-cap03-placa-ignifuga.jpg"


class EdicionTest(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        base = Path(temporal.name)
        self.raiz = base / "repo"
        self.copias = base / "copias"
        self.copias.mkdir()
        self.directorio = self.raiz / LIBRO
        shutil.copytree(RAIZ / LIBRO, self.directorio, symlinks=True, ignore=shutil.ignore_patterns(
            "_book", ".quarto", "*_files",
        ))
        # Las pruebas necesitan una figura en revisión, con marca y nota: se la pone aquí para no
        # depender de que el libro tenga alguna marcada.
        pagina = self.directorio / "cap03-marcas-de-nacionalidad-y-matricula-de-aeronaves.qmd"
        texto = pagina.read_text()
        self.assertIn("{#fig-01-cap03-placa-ignifuga}", texto)
        pagina.write_text(texto.replace(
            "![Ejemplo de placa ignífuga de fabricante (ASK 21) con espacio reservado para grabar la matrícula.](imagenes/01-cap03-placa-ignifuga.jpg)"
            "{#fig-01-cap03-placa-ignifuga}",
            "![Ejemplo de placa ignífuga de fabricante (ASK 21) con espacio reservado para grabar la matrícula. *(CORREGIR: rótulo de prueba.)*]"
            "(imagenes/01-cap03-placa-ignifuga.jpg){#fig-01-cap03-placa-ignifuga .corregir}",
        ))
        self.libro = Libro(self.raiz, LIBRO)
        self.ruta = self.libro.imagen(IMAGEN)
        ficha = self.libro.detalle(IMAGEN, self.ruta)
        self.pagina = self.directorio / ficha["usos"][0]["pagina"]
        self.payload = {"huella": ficha["huella"], "usos": ficha["usos"]}

    def guardar(self):
        return guardar(self.libro, IMAGEN, self.ruta, self.payload, self.copias)

    def adjuntar(self):
        imagen = io.BytesIO()
        Image.new("RGBA", (320, 260), (94, 143, 191, 200)).save(imagen, "PNG")
        self.payload.update({"imagen": base64.b64encode(imagen.getvalue()).decode(), "origen": "chatgpt"})

    def test_pie_y_sustitucion_conservan_id_y_marca(self):
        anterior = self.ruta.read_bytes()
        self.payload["usos"][0]["pie"] = "Pie corregido con *cursiva*."
        self.payload["usos"][0]["alternativo"] = 'Un rótulo entre "comillas".'
        self.adjuntar()
        resultado = self.guardar()
        self.assertEqual((Path(resultado["copia"]) / LIBRO / IMAGEN).read_bytes(), anterior)
        nuevo = Libro(self.raiz, LIBRO).detalle(IMAGEN, self.ruta)
        self.assertEqual(nuevo["formato"], "JPEG")
        self.assertEqual(nuevo["dimensiones"], [320, 260])
        self.assertEqual(nuevo["usos"][0]["identificador"], "fig-01-cap03-placa-ignifuga")
        self.assertEqual(nuevo["usos"][0]["pie"], "Pie corregido con *cursiva*.")
        self.assertEqual(nuevo["usos"][0]["alternativo"], 'Un rótulo entre "comillas".')
        self.assertTrue(nuevo["usos"][0]["revision"])
        self.assertTrue(nuevo["usos"][0]["motivo"])
        self.assertEqual(nuevo["ficha"]["datos"]["estado"], "borrador")
        self.assertIn("ChatGPT", nuevo["ficha"]["datos"]["herramienta"]["nombre"])

    def test_retirada_explicita_y_conflicto(self):
        self.payload["usos"][0]["retirar"] = True
        self.guardar()
        nuevo = Libro(self.raiz, LIBRO)
        uso = nuevo.detalle(IMAGEN, self.ruta)["usos"][0]
        self.assertFalse(uso["revision"])
        self.assertFalse(uso["motivo"])
        self.assertEqual(uso["pie"], self.payload["usos"][0]["pie"])
        with self.assertRaises(Conflicto):
            guardar(nuevo, IMAGEN, self.ruta, self.payload, self.copias)

    def test_error_al_guardar_no_deja_edicion_parcial(self):
        antes = self.pagina.read_bytes(), self.ruta.read_bytes()
        self.payload["usos"][0]["pie"] = "Pie nuevo."
        self.adjuntar()

        def simular_fallo(archivo, datos):
            if archivo == self.ruta:
                raise OSError("fallo simulado")
            escribir(archivo, datos)

        with patch("edicion.escribir", side_effect=simular_fallo):
            with self.assertRaises(OSError):
                self.guardar()
        self.assertEqual((self.pagina.read_bytes(), self.ruta.read_bytes()), antes)

    def test_cubierta_conserva_enlace_y_registra_pie_local(self):
        cubierta = self.directorio / "cover/frente.jpg"
        destino = self.raiz / "recursos/covers" / cubierta.resolve().name
        destino.parent.mkdir(parents=True)
        shutil.copyfile(RAIZ / LIBRO / "cover/frente.jpg", destino)
        libro = Libro(self.raiz, LIBRO)
        detalle = libro.detalle("cover/frente.jpg", destino)
        self.adjuntar()
        self.payload.update({"huella": detalle["huella"], "usos": [], "pie_local": "Portada nueva"})
        guardar(libro, "cover/frente.jpg", destino, self.payload, self.copias)
        self.assertTrue(cubierta.is_symlink())
        self.assertEqual(Libro(self.raiz, LIBRO).ficha("cover/frente.jpg")["datos"]["pie_de_galeria"], "Portada nueva")

    def test_un_svg_se_lista_pero_no_se_sustituye(self):
        clave = "imagenes/01-cap05-alturas-minimas.svg"
        ruta = self.libro.imagen(clave)
        self.assertIn(clave, [figura["id"] for figura in self.libro.inventario()])
        detalle = self.libro.detalle(clave, ruta)
        self.assertEqual(detalle["formato"], "SVG")
        self.assertIn("01_derecho_aereo.py", detalle["prompts"]["metodo"])
        self.adjuntar()
        self.payload.update({"huella": detalle["huella"], "usos": detalle["usos"]})
        with self.assertRaisesRegex(ValueError, "por código"):
            guardar(self.libro, clave, ruta, self.payload, self.copias)


if __name__ == "__main__":
    unittest.main()
