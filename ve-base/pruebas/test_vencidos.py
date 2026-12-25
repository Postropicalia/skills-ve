"""Prueba de vencidos.py. Intención (encargo de la suite): «una prueba de vencidos.py con resultado
esperado escrito a mano». Las salidas esperadas se escribieron leyendo las tablas de esta carpeta y
contando los días en un calendario, no copiando lo que imprime el script.
"""
import pathlib
import subprocess
import sys
import unittest

AQUI = pathlib.Path(__file__).parent
SCRIPT = AQUI.parent / "scripts" / "vencidos.py"


def correr(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


class Vencidos(unittest.TestCase):
    maxDiff = None

    def test_una_vencida_una_sin_fuente_una_fecha_mala_y_una_fila_rota(self):
        # Al 20-ene-2027: a C-03 le quedan 11 días de enero; a C-08, 11 + 28 + 31 + 19 = 89;
        # C-09 venció el 15, hace 5 días.
        codigo, salida, _ = correr(str(AQUI / "cifras-fijas.md"), "--hoy", "2027-01-20")
        self.assertEqual(salida, (
            "vigente     C-03    cifras-fijas.md  hasta el 2027-01-31, faltan 11 días\n"
            "SIN FUENTE  C-05    cifras-fijas.md  la celda fuente no trae un enlace\n"
            "vigente     C-08    cifras-fijas.md  hasta el 2027-04-19, faltan 89 días\n"
            "VENCIDO     C-09    cifras-fijas.md  venció el 2027-01-15, hace 5 días; comprobado el 2026-12-24\n"
            "FECHA MALA  C-11    cifras-fijas.md  comprobado «24-12-2026», vence «2027-03-31»\n"
            "FILA ROTA   C-12    cifras-fijas.md  9 celdas, se esperaban 8\n"
            "6 filas al 2027-01-20: 2 vigentes, 4 con problema\n"
        ))
        self.assertEqual(codigo, 1)

    def test_el_dia_del_vencimiento_todavia_vale(self):
        codigo, salida, _ = correr(str(AQUI / "normas-vigentes.md"), "--hoy", "2027-01-31")
        self.assertEqual(salida, (
            "vigente     N-01    normas-vigentes.md  hasta el 2027-01-31, faltan 0 días\n"
            "vigente     N-02    normas-vigentes.md  hasta el 2027-04-19, faltan 78 días\n"
            "2 filas al 2027-01-31: 2 vigentes, 0 con problema\n"
        ))
        self.assertEqual(codigo, 0)

    def test_una_fila_comprobada_despues_de_hoy_es_un_error_de_fecha(self):
        # Las dos filas dicen «comprobado 2026-12-24»: leídas el 1-dic-2026, esa fecha aún no llegó.
        codigo, salida, _ = correr(str(AQUI / "normas-vigentes.md"), "--hoy", "2026-12-01")
        self.assertEqual(salida, (
            "FECHA MALA  N-01    normas-vigentes.md  comprobado el 2026-12-24, después de hoy\n"
            "FECHA MALA  N-02    normas-vigentes.md  comprobado el 2026-12-24, después de hoy\n"
            "2 filas al 2026-12-01: 0 vigentes, 2 con problema\n"
        ))
        self.assertEqual(codigo, 1)

    def test_varios_archivos_se_suman(self):
        # 6 filas de cifras-fijas.md y 2 de normas-vigentes.md; el 1-feb-2027 C-03 y N-01 ya vencieron.
        codigo, salida, _ = correr(str(AQUI / "cifras-fijas.md"), str(AQUI / "normas-vigentes.md"), "--hoy", "2027-02-01")
        self.assertEqual(salida.splitlines()[-1], "8 filas al 2027-02-01: 2 vigentes, 6 con problema")
        self.assertEqual(codigo, 1)

    def test_sin_tablas_revisables_no_dice_que_todo_esta_vigente(self):
        codigo, salida, error = correr(str(AQUI / "test_vencidos.py"))
        self.assertEqual(salida, "")
        self.assertIn("ninguna fila revisable", error)
        self.assertEqual(codigo, 2)


if __name__ == "__main__":
    unittest.main()
