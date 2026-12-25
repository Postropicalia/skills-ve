"""Prueba de renombrar.py y comprobar.py sobre una suite mínima armada en una carpeta temporal.

Intenciones (ajustes del encargo): los nombres de los skills son provisionales y deben ser «fáciles de
renombrar», así que un cambio de nombre no puede dejar un enlace, una colección o un name apuntando al
viejo; y «el moat es que sean venezolanos», así que un skill que no dice de qué norma o cifra de aquí
depende no pasa el comprobador.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = pathlib.Path(__file__).parent.parent / "scripts"

# 2099: la prueba es del renombrado; el vencimiento lo prueba test_vencidos.py.
CIFRAS = """| id | cifra | fuente | comprobado | vence |
|---|---|---|---|---|
| C-03 | Moneda de pago libre entre las partes | [Gaceta 6.405](http://www.gacetaoficial.gob.ve/) | 2026-12-24 | 2099-12-31 |
"""


def skill(nombre, cuerpo, venezolano="## Lo venezolano\n\nDos monedas (C-03).\n\n## Procedimiento\n\n"):
    return f"---\nname: {nombre}\ndescription: 'Skill de prueba {nombre}.'\n---\n\n{venezolano}{cuerpo}\n"


class Renombrar(unittest.TestCase):
    def setUp(self):
        self.raiz = pathlib.Path(tempfile.mkdtemp(prefix="suite-ve-"))
        self.addCleanup(shutil.rmtree, self.raiz)
        shutil.copytree(SCRIPTS, self.raiz / "ve-base" / "scripts")
        self.escribir("ve-base/SKILL.md", skill("ve-base", "Base."))
        self.escribir("ve-base/cifras.md", CIFRAS)
        self.escribir("ve-iva/SKILL.md", skill("ve-iva", "Usa C-03."))
        self.escribir("ve-iva-importacion/SKILL.md", skill("ve-iva-importacion", "Otro skill."))
        self.escribir("ve-factura/SKILL.md", skill("ve-factura", "El dueño del IVA es [ve-iva](../ve-iva/SKILL.md)."))
        self.escribir(".claude-plugin/marketplace.json", json.dumps({"plugins": [
            {"name": "ve-compartidos", "skills": ["./ve-iva", "./ve-iva-importacion", "./ve-factura"]}]}))

    def escribir(self, ruta, texto):
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf8")

    def leer(self, ruta):
        return (self.raiz / ruta).read_text(encoding="utf8")

    def correr(self, script, *args):
        r = subprocess.run([sys.executable, str(self.raiz / "ve-base" / "scripts" / script), *args],
                           capture_output=True, text=True)
        return r.returncode, r.stdout, r.stderr

    def test_renombra_carpeta_name_coleccion_y_enlaces(self):
        codigo, salida, _ = self.correr("renombrar.py", "ve-iva", "ve-impuesto-al-valor")
        self.assertEqual(codigo, 0, salida)
        self.assertFalse((self.raiz / "ve-iva").exists())
        self.assertIn("name: ve-impuesto-al-valor\n", self.leer("ve-impuesto-al-valor/SKILL.md"))
        self.assertEqual(json.loads(self.leer(".claude-plugin/marketplace.json"))["plugins"][0]["skills"],
                         ["./ve-impuesto-al-valor", "./ve-iva-importacion", "./ve-factura"])
        self.assertIn("[ve-impuesto-al-valor](../ve-impuesto-al-valor/SKILL.md)", self.leer("ve-factura/SKILL.md"))
        self.assertIn("ve-iva -> ve-impuesto-al-valor: carpeta movida y 3 archivos cambiados\n", salida)
        self.assertTrue(salida.endswith("4 skills, 1 cifras y normas, 5 archivos: todo en orden\n"), salida)

    def test_no_toca_un_skill_cuyo_nombre_empieza_igual(self):
        self.correr("renombrar.py", "ve-iva", "ve-impuesto-al-valor")
        self.assertIn("name: ve-iva-importacion\n", self.leer("ve-iva-importacion/SKILL.md"))
        self.assertTrue((self.raiz / "ve-iva-importacion").is_dir())

    def test_no_renombra_sobre_un_skill_que_ya_existe(self):
        codigo, salida, error = self.correr("renombrar.py", "ve-iva", "ve-factura")
        self.assertEqual(codigo, 2)
        self.assertIn("ve-factura: ya existe o no es un nombre válido", error)
        self.assertTrue((self.raiz / "ve-iva" / "SKILL.md").is_file())

    def test_comprobar_nombra_cada_cabo_suelto(self):
        self.escribir("ve-igtf/SKILL.md", skill("ve-otro", "Cita C-99 y enlaza [esto](../ve-nada/SKILL.md).",
                                                venezolano="## Lo venezolano\n\nSe escribe en español.\n\n## Procedimiento\n\n"))
        codigo, salida, _ = self.correr("comprobar.py")
        self.assertEqual(codigo, 1)
        self.assertEqual(salida.splitlines(), [
            "ve-igtf/SKILL.md: name «ve-otro» no coincide con la carpeta",
            "ve-igtf: no está en ninguna colección de marketplace.json",
            "ve-igtf/SKILL.md: falta «## Lo venezolano» con al menos un id de cifra o de norma",
            "ve-igtf/SKILL.md: cita C-99, que no existe en cifras.md ni en un normas.md",
            "ve-igtf/SKILL.md: el enlace ../ve-nada/SKILL.md no abre",
            "5 skills, 1 cifras y normas, 6 archivos: 5 fallas",
        ])


if __name__ == "__main__":
    unittest.main()
