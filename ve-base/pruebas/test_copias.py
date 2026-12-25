"""Prueba de las copias de cada skill. Intención: cada skill se puede instalar solo. Un guion copia dentro de
cada skill lo que usa de ve-base y de ve-impuestos, como copias reales y no como enlaces simbólicos, y esta
prueba falla si una copia difiere de su fuente.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[2]
COPIAR = RAIZ / "ve-base" / "scripts" / "copiar.py"
IGNORAR = shutil.ignore_patterns(".git", "corridas", "dist", "__pycache__")


def comprobar(raiz):
    r = subprocess.run([sys.executable, str(COPIAR), "--comprobar", "--raiz", str(raiz)],
                       capture_output=True, text=True)
    return r.returncode, r.stdout


class Copias(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.suite = pathlib.Path(self.tmp.name) / "suite"
        shutil.copytree(RAIZ, self.suite, ignore=IGNORAR)
        self.copia = self.suite / "ve-iva" / "ve-base" / "CONTRATO.md"

    def tearDown(self):
        self.tmp.cleanup()

    def test_las_copias_del_repositorio_coinciden_con_su_fuente(self):
        codigo, salida = comprobar(RAIZ)
        self.assertEqual((codigo, salida), (0, ""))

    def test_una_copia_alterada_hace_fallar_la_prueba(self):
        self.copia.write_text(self.copia.read_text(encoding="utf8") + "\nLínea añadida.\n", encoding="utf8")
        codigo, salida = comprobar(self.suite)
        self.assertEqual(codigo, 1)
        self.assertIn("ve-iva/ve-base/CONTRATO.md: difiere de su fuente ve-base/CONTRATO.md", salida)

    def test_un_enlace_simbolico_en_lugar_de_copia_hace_fallar_la_prueba(self):
        self.copia.unlink()
        self.copia.symlink_to(self.suite / "ve-base" / "CONTRATO.md")
        codigo, salida = comprobar(self.suite)
        self.assertEqual(codigo, 1)
        self.assertIn("ve-iva/ve-base/CONTRATO.md: es un enlace simbólico", salida)

    def test_una_copia_que_falta_hace_fallar_la_prueba(self):
        self.copia.unlink()
        codigo, salida = comprobar(self.suite)
        self.assertEqual(codigo, 1)
        self.assertIn("falta la copia de ve-base/CONTRATO.md", salida)

    def test_la_sincronizacion_repara_una_copia_alterada(self):
        self.copia.write_text("alterada", encoding="utf8")
        subprocess.run([sys.executable, str(COPIAR), "--raiz", str(self.suite)], check=True,
                       capture_output=True)
        codigo, salida = comprobar(self.suite)
        self.assertEqual((codigo, salida), (0, ""))


if __name__ == "__main__":
    unittest.main()
