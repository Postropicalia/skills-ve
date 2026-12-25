"""Prueba de tasa_bcv.py sin red. Intención (encargo de la suite): «la tasa se lee del BCV el día y no se
guarda fija». El recorte de la portada es una lectura real del 24-dic-2026: ese día mostraba ya la tasa del
lunes 28, y darla como la del 24 es el error que esta prueba impide.
"""
import pathlib
import subprocess
import sys
import unittest

AQUI = pathlib.Path(__file__).parent
SCRIPT = AQUI.parent / "scripts" / "tasa_bcv.py"
PORTADA = str(AQUI / "portada-bcv-2026-12-24.html")


def correr(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


class TasaBcv(unittest.TestCase):
    def test_da_la_tasa_cuando_la_fecha_valor_es_el_dia_pedido(self):
        codigo, salida, _ = correr("--fecha", "2026-12-28", "--html", PORTADA)
        self.assertTrue(salida.startswith(
            "Bs 949,22260000 por USD | fecha valor 2026-12-28 | para el 2026-12-28 | https://www.bcv.org.ve/ | leída "), salida)
        self.assertTrue(salida.endswith(" | copia local\n"), salida)
        self.assertEqual(codigo, 0)

    def test_no_da_la_tasa_del_lunes_como_si_fuera_la_del_jueves(self):
        codigo, salida, error = correr("--fecha", "2026-12-24", "--html", PORTADA)
        self.assertEqual(salida, "")
        self.assertIn("la portada ya muestra la del 2026-12-28, que no vale para el 2026-12-24", error)
        self.assertEqual(codigo, 1)

    def test_avisa_que_es_la_ultima_publicada_si_el_dia_pedido_es_posterior(self):
        codigo, salida, _ = correr("--fecha", "2026-12-30", "--html", PORTADA)
        self.assertIn("fecha valor 2026-12-28 | para el 2026-12-30", salida)
        self.assertIn("es la última publicada", salida)
        self.assertEqual(codigo, 0)

    def test_sin_cifra_si_la_pagina_no_trae_el_dolar(self):
        codigo, salida, error = correr("--html", str(AQUI / "cifras-fijas.md"))
        self.assertEqual(salida, "")
        self.assertEqual(error, "sin tasa: la portada del BCV cambió de forma: no encuentro el dólar o la fecha valor\n")
        self.assertEqual(codigo, 1)


if __name__ == "__main__":
    unittest.main()
