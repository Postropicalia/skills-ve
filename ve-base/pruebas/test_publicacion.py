"""Prueba de lo que se publica con la suite. Intención: dos colecciones con los seis nombres fijos; licencia
MIT; un AVISO.md con el aviso completo; la línea corta en cada skill; el recorte del BCV marcado fuera de la
licencia, con su fuente; y ninguna frase de revisión por contador en lo que se publica.
"""
import json
import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SKILLS_SEIS = {"ve-iva", "ve-retenciones-iva", "ve-igtf", "ve-factura", "ve-cotizacion", "ve-cobro-divisas"}
COLECCIONES = {
    "ve-administracion": ["./ve-iva", "./ve-retenciones-iva", "./ve-igtf", "./ve-factura"],
    "ve-ventas": ["./ve-cotizacion", "./ve-cobro-divisas"],
}
FRASES_DE_REVISION = ["sin revisar por un contador", "revisado por un contador", "revisada por un contador", "revisión de un contador", "revisión por un contador"]
LINEA_CORTA = "Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado."


class Publicacion(unittest.TestCase):
    def test_las_dos_colecciones_tienen_los_seis_skills_con_sus_nombres_fijos(self):
        mercado = json.loads((RAIZ / ".claude-plugin" / "marketplace.json").read_text(encoding="utf8"))
        colecciones = {c["name"]: c["skills"] for c in mercado["plugins"]}
        self.assertEqual(colecciones, COLECCIONES)
        self.assertEqual({s.removeprefix("./") for v in COLECCIONES.values() for s in v}, SKILLS_SEIS)

    def test_hay_licencia_mit(self):
        self.assertTrue((RAIZ / "LICENSE").read_text(encoding="utf8").startswith("MIT License\n"))

    def test_el_aviso_completo_esta_en_avisos_md(self):
        aviso = (RAIZ / "AVISO.md").read_text(encoding="utf8")
        self.assertIn("No sustituye a un abogado ni a un contador público colegiado.", aviso)
        self.assertIn("Postropicalia no responde por decisiones tomadas con este material.", aviso)

    def test_cada_skill_lleva_la_linea_corta_y_la_nombra_en_su_respuesta(self):
        for skill in sorted(SKILLS_SEIS):
            with self.subTest(skill=skill):
                texto = (RAIZ / skill / "SKILL.md").read_text(encoding="utf8")
                self.assertIn(LINEA_CORTA, texto)

    def test_el_recorte_del_bcv_esta_marcado_fuera_de_mit_con_su_fuente(self):
        marca = (RAIZ / "ve-base" / "pruebas" / "LICENCIA.md").read_text(encoding="utf8")
        self.assertIn("portada-bcv-2026-12-24.html", marca)
        self.assertIn("No está bajo la licencia MIT", marca)
        self.assertIn("https://www.bcv.org.ve/", marca)
        self.assertIn("portada-bcv-2026-12-24.html", (RAIZ / "AVISO.md").read_text(encoding="utf8"))

    def test_ninguna_frase_de_revision_de_contador_aparece_en_lo_publicado(self):
        publicado = [RAIZ / "README.md", RAIZ / "AVISO.md"] + [RAIZ / s / "SKILL.md" for s in sorted(SKILLS_SEIS)]
        for ruta in publicado:
            texto = ruta.read_text(encoding="utf8").lower()
            for frase in FRASES_DE_REVISION:
                with self.subTest(archivo=ruta.name, frase=frase):
                    self.assertNotIn(frase, texto)

    def test_no_existe_el_archivo_de_revision_de_contador(self):
        self.assertFalse((RAIZ / "REVISION-CONTADOR.md").exists())

if __name__ == "__main__":
    unittest.main()
