"""Prueba de que ve-cotizacion está entera dentro de la suite, sobre una copia de la suite real.

Intenciones (pieza «ve-cotizacion» del lanzamiento): el skill se apoya en ve-iva, ve-igtf, ve-retenciones-iva,
ve-factura y ve-cobro-divisas y no repite sus cuentas: los nombra, sin enlazarlos, porque cada skill va
con sus copias; si uno falta de la colección, la suite no pasa; entra a la colección que se instala; y cita solo cifras y normas que existen y no vencidas. Lo comprueba comprobar.py.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

SUITE = pathlib.Path(__file__).resolve().parents[2]


class Cotizacion(unittest.TestCase):
    def setUp(self):
        self.raiz = pathlib.Path(tempfile.mkdtemp(prefix="suite-cotizacion-"))
        self.addCleanup(shutil.rmtree, self.raiz)
        self.copia = self.raiz / "skills-ve"
        shutil.copytree(SUITE, self.copia, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def comprobar(self):
        r = subprocess.run([sys.executable, str(self.copia / "ve-base" / "scripts" / "comprobar.py"),
                            "--hoy", "2026-12-25"], capture_output=True, text=True)
        return r.returncode, r.stdout

    def test_la_suite_con_ve_cotizacion_pasa(self):
        codigo, salida = self.comprobar()
        self.assertEqual(codigo, 0, salida)
        self.assertTrue((self.copia / "ve-cotizacion" / "SKILL.md").is_file())

    def test_un_skill_fuera_de_la_coleccion_no_pasa(self):
        ruta = self.copia / ".claude-plugin" / "marketplace.json"
        mercado = json.loads(ruta.read_text(encoding="utf8"))
        for coleccion in mercado["plugins"]:
            coleccion["skills"] = [s for s in coleccion["skills"] if not s.endswith("ve-cotizacion")]
        ruta.write_text(json.dumps(mercado), encoding="utf8")
        codigo, salida = self.comprobar()
        self.assertEqual(codigo, 1)
        self.assertIn("ve-cotizacion: no está en ninguna colección de marketplace.json", salida)

    def test_si_falta_el_skill_vecino_la_suite_no_pasa(self):
        shutil.rmtree(self.copia / "ve-factura")
        codigo, salida = self.comprobar()
        self.assertEqual(codigo, 1)
        self.assertIn("./ve-factura no es una carpeta de skill", salida)


if __name__ == "__main__":
    unittest.main()
