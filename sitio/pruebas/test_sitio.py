"""Pruebas del sitio. Intención: el encargo de skills.postropicalia.com (ningún número a mano, una prueba
falla si sitio y fuente difieren; aviso corto en pie y fichas, sin etiqueta de revisión por contador;
sin rastreadores ni recursos de otro servidor; llms.txt e índice de agentes)."""
import datetime
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "sitio"))
import fuente  # noqa: E402
import generar  # noqa: E402

HOY = datetime.date(2026, 12, 24)


def leer(p):
    return p.read_text(encoding="utf8")


def medida_webp(b):
    """(ancho, alto) de un WebP con pérdida, leído de su cabecera RIFF; sin librerías de imagen."""
    assert b[:4] == b"RIFF" and b[8:12] == b"WEBP"
    if b[12:16] == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    assert b[12:16] == b"VP8 "
    return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF


def tabla_del_readme():
    """skill -> (skill, web, solo, total, modelo), leída con su propia expresión, aparte de fuente.py."""
    filas = {}
    for linea in leer(RAIZ / "README.md").splitlines():
        m = re.search(r"\[(ve-[a-z-]+)\]\(.*(\d+)/(\d+)/(\d+) de (\d+).*· ([A-Za-z]+ [\d.]+)\s*\|$", linea)
        if m:
            filas[m[1]] = m.groups()[1:]
    return filas


class Sitio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = pathlib.Path(tempfile.mkdtemp())
        cls.dist = cls.tmp / "dist"
        generar.construir(cls.dist, HOY)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def pagina(self, ruta):
        return leer(self.dist / ruta)

    def test_cada_ficha_muestra_el_numero_de_la_fuente(self):
        tabla = tabla_del_readme()
        self.assertEqual(len(tabla), 6)
        for skill, (propio, web, solo, total, modelo) in tabla.items():
            html = self.pagina(f"{skill}/index.html")
            self.assertIn(f"{propio} de {total}", html, skill)
            self.assertIn(f"<span>Con web</span><b>{web}</b>", html, skill)
            self.assertIn(f"<span>Agente solo</span><b>{solo}</b>", html, skill)
            self.assertIn("puntos de la rúbrica", html, skill)
            self.assertIn(modelo, html, skill)
            self.assertRegex(html, r"Medido el \d{1,2}-[a-z]{3}-\d{4}", skill)

    def test_un_numero_que_difiere_entre_readme_y_resultado_rompe_la_construccion(self):
        copia = self.tmp / "copia"
        shutil.copytree(RAIZ, copia, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__"))
        readme = copia / "README.md"
        readme.write_text(leer(readme).replace("12/7/7 de 12", "12/9/7 de 12"), encoding="utf8")
        anterior = fuente.RAIZ
        fuente.RAIZ = copia
        try:
            with self.assertRaises(fuente.FuenteRota) as c:
                fuente.mediciones()
        finally:
            fuente.RAIZ = anterior
        self.assertIn("ve-retenciones-iva", str(c.exception))

    def test_normas_al_dia_trae_todas_las_filas_y_marca_las_vencidas(self):
        fuera = subprocess.run([sys.executable, str(RAIZ / "ve-base/scripts/vencidos.py"), "--hoy", "2027-01-01",
                                str(RAIZ / "ve-base/cifras.md"), *map(str, sorted(RAIZ.glob("*/normas.md")))],
                               capture_output=True, text=True).stdout
        filas = [l.split() for l in fuera.splitlines() if re.match(r"(vigente|VENCIDO)\s", l)]
        vencidas = {f[1] for f in filas if f[0] == "VENCIDO"}
        self.assertTrue(vencidas)
        generar.construir(self.tmp / "tarde", datetime.date(2027, 1, 1))
        html = leer(self.tmp / "tarde/normas/index.html")
        self.assertEqual(len(re.findall(r'<details class="norma ', html)), len(filas))
        marcadas = set(re.findall(r'<details class="norma vencida" id="([^"]+)"', html))
        self.assertEqual(marcadas, vencidas)
        self.assertIn(f"{len(filas) - len(vencidas)} vigentes", html)
        self.assertIn("Registro de cambios", html)

    def test_aviso_corto_en_el_pie_y_en_cada_ficha_sin_etiqueta_de_contador(self):
        corta = "Valida antes de declarar, pagar, facturar, retener o firmar."
        self.assertIn(corta, leer(RAIZ / "AVISO.md"))
        for ruta in self.dist.rglob("index.html"):
            html = leer(ruta)
            pie = html[html.index('<footer class="pie">'):]
            self.assertIn(corta, pie, ruta)
            self.assertNotIn("## Leyes y gacetas", pie, ruta)
            self.assertIn("no sustituye a un contador público ni a un abogado colegiado", pie, ruta)
            if ruta.parent.name != "aviso":  # esa página es el aviso mismo, más el del pie
                self.assertEqual(re.sub(r"<textarea.*?</textarea>", "", html, flags=re.S).count(corta), 1, f"{ruta}: el aviso legal sale una sola vez, al pie")
            for frase in ("sin revisar", "revisado por", "revisó un contador", "revisión de un contador"):
                self.assertNotIn(frase, html.lower(), ruta)

    def test_las_tres_formas_de_instalar_dicen_cual_se_midio(self):
        for ruta in self.dist.glob("ve-*/index.html"):
            html = leer(ruta)
            self.assertEqual(html.count("Sin medir"), 2, ruta)
            self.assertEqual(html.count("Así se midió"), 1, ruta)
            self.assertIn(f"npx skills add postropicalia/skills-ve --skill {ruta.parent.name}", re.sub(r"<[^>]+>", "", html))

    def test_nada_se_carga_de_otro_servidor_ni_hay_rastreadores(self):
        for ruta in [*self.dist.rglob("*.html"), *self.dist.rglob("*.css")]:
            html = leer(ruta)
            for carga in re.findall(r'<(?:script|link|img|iframe|source)\b[^>]*?(?:src|href)="([^"]+)"', html):
                self.assertFalse(re.match(r"(https?:)?//", carga), f"{ruta}: carga {carga}")
            for url in re.findall(r"url\(([^)]+)\)", html):
                self.assertFalse(re.match(r"['\"]?(https?:)?//", url), f"{ruta}: url({url})")
            self.assertNotIn("@import", html)
        for ruta in self.dist.rglob("*.js"):
            self.assertNotRegex(leer(ruta), r"https?://|XMLHttpRequest|fetch\(|sendBeacon")

    def test_llms_txt_e_indice_de_agentes(self):
        llms = self.pagina("llms.txt")
        indice = json.loads(self.pagina(".well-known/agent-skills/index.json"))
        nombres = sorted(p.name for p in RAIZ.glob("ve-*/") if (p / "SKILL.md").exists() and p.name != "ve-base")
        self.assertEqual(sorted(s["name"] for s in indice["skills"]), nombres)
        for s in indice["skills"]:
            self.assertIn(f"[{s['name']}]", llms)
            zip_ = self.dist / "zip" / f"{s['name']}.zip"
            self.assertEqual(s["digest"], "sha256:" + hashlib.sha256(zip_.read_bytes()).hexdigest())
            with zipfile.ZipFile(zip_) as z:
                dentro = z.namelist()
            self.assertIn(f"{s['name']}/SKILL.md", dentro)
            self.assertIn(f"{s['name']}/ve-base/CONTRATO.md", dentro)

    def test_el_zip_es_reproducible(self):
        generar.construir(self.tmp / "otra", HOY)
        for z in (self.dist / "zip").glob("*.zip"):
            self.assertEqual(z.read_bytes(), (self.tmp / "otra/zip" / z.name).read_bytes())

    def test_el_texto_para_pegar_lleva_el_skill_y_sus_normas(self):
        txt = self.pagina("texto/ve-retenciones-iva.txt")
        self.assertIn("IMP-22", txt)
        self.assertIn("# Retenciones de IVA", txt)


def encabezados(html):
    return [int(n) for n in re.findall(r"<h([1-6])[ >]", html)]


class RediseñoDeLibros(unittest.TestCase):
    """Intención: el encargo de rehacer el sitio como seis libros de tela cuyo jardín se levanta en tres capas,
    con ilustraciones cambiables sin tocar el resto, y la revisión de texto, accesibilidad y estructura."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = pathlib.Path(tempfile.mkdtemp())
        cls.dist = cls.tmp / "dist"
        generar.construir(cls.dist, HOY)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def test_cada_libro_trae_tres_capas_que_existen_y_son_del_lienzo_3_4(self):
        for skill in generar.mundos.MUNDOS:
            html = leer(self.dist / skill / "index.html")
            capas = re.findall(r'<div class="capa c(\d)"><img src="\.\./([^"]+)"', html)
            self.assertEqual([c for c, _ in capas], ["0", "1", "2"], skill)
            for _, ruta in capas:
                archivo = self.dist / ruta
                if archivo.suffix == ".svg":
                    self.assertEqual(ET.fromstring(leer(archivo)).get("viewBox"), "0 0 300 400", ruta)
                else:
                    ancho, alto = medida_webp(archivo.read_bytes())
                    self.assertEqual(ancho * 4, alto * 3, ruta)

    def test_una_imagen_en_ilustraciones_reemplaza_su_capa_y_solo_esa(self):
        carpeta = self.tmp / "ilustraciones"
        carpeta.mkdir()
        anterior = generar.ILUSTRACIONES
        generar.ILUSTRACIONES = carpeta
        try:
            generar.construir(self.tmp / "sin", HOY)
            (carpeta / "ve-igtf-medio.png").write_bytes(b"\x89PNG\r\n\x1a\nfalso")
            generar.construir(self.tmp / "con", HOY)
        finally:
            generar.ILUSTRACIONES = anterior
        html = leer(self.tmp / "con/ve-igtf/index.html")
        self.assertIn("../mundos/ve-igtf-medio.png", html)
        self.assertIn("../mundos/ve-igtf-fondo.svg", html)
        self.assertIn("../mundos/ve-igtf-frente.svg", html)
        self.assertEqual((self.tmp / "con/mundos/ve-igtf-medio.png").read_bytes(), (carpeta / "ve-igtf-medio.png").read_bytes())
        self.assertFalse((self.tmp / "con/mundos/ve-igtf-medio.svg").exists())
        self.assertEqual(leer(self.tmp / "con/ve-iva/index.html"), leer(self.tmp / "sin/ve-iva/index.html"))

    def test_como_medimos_sin_markdown_crudo_ni_frase_repetida(self):
        html = leer(self.dist / "como-medimos/index.html")
        self.assertNotIn("](", html)
        self.assertIn(f'href="{generar.REPO}/tree/main/corridas/"', html)
        self.assertEqual(html.count("con una corrida por celda y un evaluador"), 1)

    def test_ninguna_ficha_habla_en_primera_persona_del_orquestador(self):
        for ruta in self.dist.rglob("index.html"):
            self.assertNotIn("ni los míos", leer(ruta), ruta)

    def test_encabezados_sin_saltos_y_un_solo_h1(self):
        for ruta in self.dist.rglob("index.html"):
            niveles = encabezados(leer(ruta))
            self.assertEqual(niveles.count(1), 1, ruta)
            self.assertEqual(niveles[0], 1, f"{ruta}: nada encima del título")
            for antes, despues in zip(niveles, niveles[1:]):
                self.assertLessEqual(despues, antes + 1, f"{ruta}: salto de h{antes} a h{despues}")

    def test_ficha_con_orden_medida_boton_de_copiar_y_aviso_en_vivo(self):
        for ruta in self.dist.glob("ve-*/index.html"):
            html = leer(ruta)
            self.assertRegex(html, r'data-copiar="orden-ve-[a-z-]+"')
            self.assertIn('aria-live="polite">Copiar la orden', html)
            self.assertIn('<span class="nw">--skill</span>', html, "el comando no se parte en «--skill»")

    def test_la_hoja_de_estilo_lee_tokens_y_no_trae_colores_propios(self):
        css = leer(RAIZ / "sitio/estilo.css")
        self.assertEqual(re.findall(r"#[0-9A-Fa-f]{3,8}\b", css), [])
        self.assertIn("tokens.css", self.pagina_inicio())

    def pagina_inicio(self):
        return leer(self.dist / "index.html")

    def test_portada_lista_seis_libros_con_enlace_a_su_ficha(self):
        html = self.pagina_inicio()
        telas = re.findall(r'<a class="tela" href="(ve-[a-z-]+)/" data-libro="([^"]+)"', html)
        self.assertEqual(len(telas), 6)
        for href, libro in telas:
            self.assertEqual(href, libro)
            self.assertIn(f'<article class="libro hoja" data-skill="{libro}" hidden', html)


if __name__ == "__main__":
    unittest.main()
