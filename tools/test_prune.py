"""Pruebas de limpieza sobre un build temporal: python3 tools/test_prune.py."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class PruneTest(unittest.TestCase):
    def setUp(self):
        temporal = TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.raiz = Path(temporal.name)

    def crear(self, nombre):
        ruta = self.raiz / nombre
        ruta.parent.mkdir(exist_ok=True)
        ruta.write_bytes(b"contenido")
        return ruta

    def prune(self, *args):
        subprocess.run(
            [sys.executable, Path(__file__).with_name("prune.py"), self.raiz,
             "09-navegacion", "09-navigation", *args],
            check=True, stdout=subprocess.PIPE,
        )

    def test_version_y_desempate_por_fecha(self):
        for version in ("1.0-rc.18", "1.0.0-rc.0", "1.0.0-rc.9", "1.0.0-rc.10"):
            self.crear(f"pdf/09-navigation-{version}-261221.pdf")
        ultima = self.crear("pdf/09-navigation-1.0.0-rc.10-261222.pdf")
        self.prune("--simular")
        self.assertEqual(len(list(ultima.parent.iterdir())), 5)
        self.prune()
        self.assertEqual(list(ultima.parent.iterdir()), [ultima])
        final = self.crear("pdf/09-navigation-1.0.0-261222.pdf")
        self.prune()
        self.prune()
        self.assertEqual(list(final.parent.iterdir()), [final])

    def test_limpieza_automatica_aislada(self):
        for fecha in ("261221", "261222"):
            for libro in ("09-navegacion", "09-navigation", "manual-completo"):
                self.crear(f"rag/{libro}-0.9.0-{fecha}.md")
            self.crear(f"web/09-navegacion-0.9.0-{fecha}.web.tar.gz")
            self.crear(f"anki/manual-completo-0.9.0-{fecha}.apkg")
        antes = set(self.raiz.glob("*/*"))
        self.prune("--generado", self.raiz / "rag/09-navegacion-0.9.0-261222.md")
        antigua = self.raiz / "rag/09-navegacion-0.9.0-261221.md"
        self.assertEqual(set(self.raiz.glob("*/*")), antes - {antigua})
        self.prune()
        self.assertEqual(set(self.raiz.glob("*/*")), {p for p in antes if "261222" in p.name})

    def test_conserva_copia_util_y_ficheros_ajenos(self):
        for fecha in ("261221", "261222"):
            self.crear(f"anki/otro-0.9.0-{fecha}.apkg")
            self.crear(f"audio/09-navigation-0.9.0-{fecha}.md")
        anterior = self.crear("anki/09-navigation-0.9.0-261221.apkg")
        vacio = anterior.with_name("09-navigation-0.9.0-261222.apkg")
        vacio.touch()
        anterior.with_name("09-navigation-0.9.0-261223.apkg").symlink_to(anterior)
        antes = set(self.raiz.glob("*/*"))
        self.prune()
        self.assertEqual(set(self.raiz.glob("*/*")), antes)


if __name__ == "__main__":
    unittest.main()
