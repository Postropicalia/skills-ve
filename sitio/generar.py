#!/usr/bin/env python3
"""Construye el sitio estático de skills.postropicalia.com a partir de los archivos de la suite.

Uso: generar.py [--salida CARPETA] [--hoy AAAA-MM-DD]

Solo biblioteca estándar. Escribe en sitio/dist/ (o en --salida). No publica nada. `hoy` decide qué
filas salen vencidas; sin él se usa la fecha de la máquina.
"""
import argparse
import datetime
import hashlib
import html
import json
import pathlib
import re
import shutil
import sys
import zipfile

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fuente  # noqa: E402
import mundos  # noqa: E402

RAIZ = fuente.RAIZ
ILUSTRACIONES = AQUI / "ilustraciones"
EXTENSIONES = (".webp", ".png", ".jpg", ".svg")
URL = "https://skills.postropicalia.com"
CUENTA = "postropicalia"
REPO = f"https://github.com/{CUENTA}/skills-ve"
FORMAS_DE_USO = [  # (clave, título, texto, medida)
    ("orden", "Con un agente", "Claude Code, Codex, Cursor, Gemini y Copilot. Una orden en la terminal.", True),
    ("zip", "En Claude, en la web", "Bajas un zip del sitio y lo subes. Sirve en el plan gratis.", False),
    ("texto", "En cualquier chat", "Copias un texto y lo pegas. Sin instalar nada.", False),
]


def e(t):
    return html.escape(str(t), quote=True)


def inline(t):
    """Markdown en línea (enlaces, negrita, código) sobre texto ya escapado. Un enlace relativo apunta al
    repositorio: el sitio no lleva esas carpetas."""
    t = e(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s:]+)\)", lambda m: f'<a href="{REPO}/tree/main/{m[2]}">{m[1]}</a>', t)
    return t


def bloques(md, nivel=2):
    """Markdown mínimo (títulos, listas, citas, párrafos) a HTML."""
    out, lista, parrafo = [], [], []

    def cerrar():
        if parrafo:
            out.append(f"<p>{inline(' '.join(parrafo))}</p>")
            parrafo.clear()
        if lista:
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in lista) + "</ul>")
            lista.clear()

    for linea in md.splitlines():
        if m := re.match(r"(#+) (.*)", linea):
            cerrar()
            n = min(6, nivel + len(m[1]) - 1)
            out.append(f"<h{n}>{inline(m[2])}</h{n}>")
        elif linea.startswith("- "):
            if parrafo:
                cerrar()
            lista.append(linea[2:])
        elif linea.startswith("> "):
            cerrar()
            out.append(f"<blockquote>{inline(linea[2:])}</blockquote>")
        elif not linea.strip():
            cerrar()
        elif lista and linea.startswith("  "):
            lista[-1] += " " + linea.strip()
        else:
            parrafo.append(linea.strip())
    cerrar()
    return "\n".join(out)


def rel(profundidad):
    return "../" * profundidad or "./"


def comando(texto):
    """Cada palabra no se parte: «--skill» no queda a medias en una pantalla de 340 px."""
    return " ".join(f'<span class="nw">{e(p)}</span>' for p in texto.split(" "))


def fuentes_precargadas(p):
    return "".join(f'<link rel="preload" href="{p}fuentes/{f}" as="font" type="font/woff2" crossorigin>'
                   for f in ("InstrumentSerif-Italic.woff2", "InstrumentSans-wdth-wght.woff2"))


def pagina(titulo, cuerpo, profundidad, aviso, descripcion, activa="", modo="read"):
    p = rel(profundidad)
    nav = [("", "Skills", "inicio"), ("normas/", "Normas al día", "normas"),
           ("como-medimos/", "Cómo medimos", "medimos"), ("aviso/", "Aviso y licencia", "aviso")]
    enlaces = "".join(f'<a href="{p}{h}"{" aria-current=page" if a == activa else ""}>{n}</a>' for h, n, a in nav)
    return f"""<!doctype html>
<html lang="es" data-registro="editorial" data-modo="{modo}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descripcion)}">
{fuentes_precargadas(p)}
<link rel="stylesheet" href="{p}tokens.css">
<link rel="stylesheet" href="{p}estilo.css">
</head>
<body>
<header class="cabecera"><a class="marca" href="{p}"><span class="sello" aria-hidden="true">P</span>Skills Postropicalia</a><nav aria-label="Principal">{enlaces}</nav></header>
<main>
{cuerpo}
</main>
<footer class="pie"><div class="noticia"><span class="rotulo">Aviso</span><p>{inline(aviso)}</p></div>
<div class="enlaces"><a href="{p}aviso/">Aviso y licencia</a><a href="{p}llms.txt">llms.txt</a><a href="{p}.well-known/agent-skills/index.json">Índice para agentes</a></div></footer>
<script src="{p}sitio.js" defer></script>
</body>
</html>
"""


# ---------- ilustraciones: tres capas por libro ----------
def archivo_de_capa(skill, i):
    """La imagen que se pone en sitio/ilustraciones/ para esa capa, si existe; si no, el dibujo provisional."""
    for ext in EXTENSIONES:
        f = ILUSTRACIONES / f"{skill}-{mundos.CAPAS[i]}{ext}"
        if f.exists():
            return f
    return None


def nombre_de_capa(skill, i):
    f = archivo_de_capa(skill, i)
    return f"mundos/{skill}-{mundos.CAPAS[i]}{f.suffix if f else '.svg'}"


def imagen_de_capa(skill, i, p, ansiosa=False):
    carga = "" if ansiosa else ' loading="lazy"'
    return (f'<img src="{p}{nombre_de_capa(skill, i)}" alt="" width="{mundos.ANCHO}" height="{mundos.ALTO}"'
            f'{carga} decoding="async">')


def escena(s, p, ansiosa=False):
    capas = "".join(f'<div class="capa c{i}">{imagen_de_capa(s["nombre"], i, p, ansiosa)}</div>' for i in range(3))
    mundo = mundos.MUNDOS[s["nombre"]][1]
    return (f'<div class="escena" role="img" aria-label="Ilustración «{e(mundo)}», en tres capas que se mueven con el dedo">'
            f'{capas}<p class="arrastra" aria-hidden="true">Arrastra el dedo sobre el jardín</p></div>')


def placa(s, p):
    return ('<span class="placa" aria-hidden="true">'
            + imagen_de_capa(s["nombre"], 0, p) + imagen_de_capa(s["nombre"], 1, p) + "</span>")


# ---------- la medición ----------
def carreras(m, casos):
    """La cifra con su unidad y tres filas con nombre, barra y número, para la portada, la ficha y «Cómo medimos»."""
    t = m["total"]
    filas = "".join(
        f'<li><span>{e(nombre)}</span><b>{m[k]}</b>'
        f'<span class="pista" role="img" aria-label="{e(nombre)} {m[k]} de {t}"><i class="{k}" style="width:{100 * m[k] / t:.1f}%"></i></span></li>'
        for k, nombre in (("skill", "Con el skill"), ("web", "Con web"), ("solo", "Agente solo")))
    return (f'<p class="cifra">{m["skill"]} de {t}</p>'
            f'<p class="cifra-de">puntos de la rúbrica de {casos} caso{"s" if casos != 1 else ""}, con el skill</p>'
            f'<ul class="carreras">{filas}</ul>')


def salvedad(m):
    extra = f" {e(m['nota'][:1].upper() + m['nota'][1:])}." if m["nota"] else ""
    return (f'Una corrida por caso y un solo juez: un punto puede ser ruido. '
            f'Medido el {fuente.fecha_es(m["fecha"])} con {e(m["modelo"])}.{extra}')


def dias(n, hoy):
    d = (n["vence"] - hoy).days
    return f"venció hace {-d} días" if d < 0 else ("vence hoy" if d == 0 else f"faltan {d} días")


def fila_norma(n, hoy_):
    estado = "vencida" if n["vencida"] else "vigente"
    etiqueta = "Vencida" if n["vencida"] else "Vigente"
    cab = n["titulo"] + (f", artículo {n['articulo']}" if n["articulo"] else "")
    return (f'<details class="norma {estado}" id="{n["id"]}"><summary><span class="id">{n["id"]}</span>'
            f'<span class="tit">{inline(cab)}</span>'
            f'<span class="vence">{etiqueta} · vence el {fuente.fecha_es(n["vence"])} · {dias(n, hoy_)}</span></summary>'
            f'<div class="detalle"><p>{inline(n["texto"])}</p>'
            f'<dl><dt>Fuente</dt><dd>{inline(n["fuente"])}</dd>'
            f'<dt>Comprobada</dt><dd>{fuente.fecha_es(n["comprobado"])}</dd>'
            f'<dt>Tipo de fuente</dt><dd>{e(n["confianza"])}</dd>'
            f'<dt>Consultar con</dt><dd>{e(n["valida"])}</dd></dl></div></details>')


# ---------- el libro abierto ----------
def libro(s, p, ficha=False):
    """Tela, tres capas del jardín, cifra, orden de instalar. En la portada nace cerrado y lo abre sitio.js."""
    n, m = s["nombre"], s["medicion"]
    mundo = mundos.MUNDOS[n][1]
    orden = f"npx skills add {CUENTA}/skills-ve --skill {n}"
    titulo = f'<h1>{e(s["titulo"])}</h1>' if ficha else f'<h2>{e(s["titulo"])}</h2>'
    extra = "" if ficha else f'<a href="{p}{n}/">Ver la ficha</a>'
    cerrar = "" if ficha else '<button type="button" data-cerrar>Cerrar el libro</button>'
    segmento = f'<div class="segmento">{extra}{cerrar}</div>' if not ficha else ""
    return f"""<article class="libro hoja" data-skill="{n}"{' data-abre' if ficha else ' hidden'} id="libro-{n}" style="--tela:{mundos.TELAS[n]}">
{escena(s, p, ansiosa=ficha)}
<div class="cuerpo">{titulo}
<p class="mundo">{e(mundo)} · {e(s["cargo"])}</p>
<p>{inline(s["hace"])}</p>
{carreras(m, len(s["casos"]))}
<p class="menor">{salvedad(m)}</p>
<p class="medido-por">Así se midió · con un agente en la terminal</p>
<code class="cod" id="orden-{n}">{comando(orden)}</code></div>
<div class="pie-hoja"><div class="acciones"><button type="button" class="boton" data-copiar="orden-{n}"><span class="t" aria-live="polite">Copiar la orden</span></button>{segmento}</div></div>
</article>"""


def otras_formas(s):
    n = s["nombre"]
    plugin = f"/plugin marketplace add {CUENTA}/skills-ve\n/plugin install {s['coleccion']}@skills-ve"
    return f"""<section id="instalar"><h2>Otras formas de instalarlo</h2>
<p class="menor">La orden de arriba es la que se midió. En un iPhone no hay terminal: usa el zip o el texto para pegar.</p>
<div class="forma"><h3>Con el plugin de Claude Code</h3><p>La colección entera, en lugar de un solo skill.</p><pre class="cod">{e(plugin)}</pre></div>
<div class="forma"><h3>Con un zip</h3><p class="medido-por sin-medir">Sin medir</p>
<p>La carpeta del skill con lo que usa dentro. En Claude, en la web, la subes como skill.</p>
<div class="segmento"><a href="../{nombre_de_zip(n)}">Bajar {e(n)}.zip</a></div></div>
<div class="forma"><h3>Con un texto para pegar</h3><p class="medido-por sin-medir">Sin medir</p>
<p>Para cualquier chat. No instala nada.</p>
<div class="segmento"><button type="button" data-copiar="pegar"><span class="t" aria-live="polite">Copiar el texto</span></button><a href="../texto/{e(n)}.txt">Verlo como archivo</a></div>
<details><summary class="texto">Ver el texto</summary>
<textarea readonly rows="6" id="pegar" aria-label="Texto para pegar en un chat">{e(texto_para_pegar(s))}</textarea></details></div></section>"""


def ficha(s, aviso, hoy):
    m = s["medicion"]
    prox = min(s["normas"], key=lambda x: x["vence"])
    vencidas = [x for x in s["normas"] if x["vencida"]]
    resumen_normas = (f'{len(s["normas"])} normas y cifras con su fuente. '
                      + ("<strong>Hay vencidas: " + ", ".join(x["id"] for x in vencidas) + ".</strong> " if vencidas else "")
                      + f'La próxima en vencer es {prox["id"]}, el {fuente.fecha_es(prox["vence"])}.')
    casos = "".join(f'<li><a href="{REPO}/blob/main/{c["archivo"]}">{e(c["titulo"][:1].upper() + c["titulo"][1:])}</a></li>' for c in s["casos"])
    vecinos = "".join(f'<li><a href="../{v}/">{e(v)}</a></li>' for v in s["vecinos"])
    limites = "".join(f"<li>{inline(l)}</li>" for l in m["limites"])
    cuerpo = f"""{libro(s, "../", ficha=True)}
<section><h2>Cuándo usarlo</h2><p class="lectura">{inline(re.sub(r"^Usar ", "Úsalo ", s["cuando"]))}</p></section>
<section><h2>La medición</h2><p><a href="{REPO}/blob/main/{m["archivo"]}">La medición, en el repositorio</a> · <a href="../como-medimos/">Cómo medimos y sus límites</a></p>
<ul>{limites}</ul></section>
<section><h2>Casos</h2><ul class="lista-enlaces">{casos}</ul></section>
{f'<section><h2>Se combina con</h2><p>Estos skills comparten la ficha CASO-VE.md y se pasan el caso sin repetir supuestos.</p><ul class="lista-enlaces">{vecinos}</ul></section>' if vecinos else ''}
{otras_formas(s)}
<section><h2>Normas con fuente y vencimiento</h2><p>{resumen_normas}</p>
{"".join(fila_norma(n, hoy) for n in s["normas"])}</section>"""
    return pagina(f"{s['titulo']} · Skills Postropicalia", cuerpo, 1, aviso, s["hace"])


def portada(skills_, aviso):
    cargos = []
    for s in skills_:
        if s["cargo"] not in cargos:
            cargos.append(s["cargo"])
    secciones = []
    for cargo in cargos:
        telas = "".join(
            f'<a class="tela" href="{s["nombre"]}/" data-libro="{s["nombre"]}" aria-controls="libro-{s["nombre"]}" aria-expanded="false" style="--tela:{mundos.TELAS[s["nombre"]]}">'
            f'{placa(s, "")}<span class="tela-ti">{e(s["titulo"])}</span>'
            f'<span class="tela-n">{s["medicion"]["skill"]} de {s["medicion"]["total"]} puntos</span></a>'
            for s in skills_ if s["cargo"] == cargo)
        secciones.append(f'<section><h2>{e(cargo)}</h2><div class="tela-lista">{telas}</div></section>')
    abiertos = "".join(libro(s, "") for s in skills_)
    formas = "".join(
        f'<div class="forma"><h3>{e(t)}</h3><p>{e(x)}</p>'
        f'<p class="medido-por{"" if medida else " sin-medir"}">{"Así se midió" if medida else "Sin medir todavía"}</p></div>'
        for _, t, x, medida in FORMAS_DE_USO)
    cuerpo = f"""<section class="hero"><h1>Skills que saben de Venezuela</h1>
<p>Cada skill enseña a un agente un tema local, con las normas citadas por artículo, su fuente, la fecha en que se leyó y la fecha en que hay que volver a leerla. Toca un libro y su jardín se levanta.</p></section>
{"".join(secciones)}
<div id="abiertos" aria-live="polite">{abiertos}</div>
<section><h2>Tres formas de usarlos</h2>{formas}</section>
<section><p>Cada número es la última medición del skill contra el agente con web y contra el agente solo. <a href="como-medimos/">Cómo medimos</a>. <a href="normas/">Normas al día</a>.</p></section>"""
    return pagina("Skills para el mercado venezolano · Postropicalia", cuerpo, 0, aviso,
                  "Skills para agentes sobre normas venezolanas, con fuente, fecha y vencimiento.", "inicio", modo="persuade")


def etiqueta_de_grupo(archivo, skills_):
    carpeta = archivo.split("/")[0]
    if carpeta == "ve-base":
        return "Cifras comunes"
    titulos = {s["nombre"]: s["titulo"] for s in skills_}
    return titulos.get(carpeta, carpeta)


def pagina_normas(normas, hoy, aviso, skills_):
    vencidas = [n for n in normas if n["vencida"]]
    proximas = sorted((n for n in normas if not n["vencida"]), key=lambda n: (n["vence"], n["id"]))[:5]
    lista_prox = "".join(f'<li><a href="#{n["id"]}">{n["id"]}</a> · vence el {fuente.fecha_es(n["vence"])}</li>' for n in proximas)
    grupos = {}
    for n in normas:
        grupos.setdefault(n["archivo"], []).append(n)
    salto = "".join(f'<li><a href="#grupo-{i}">{e(etiqueta_de_grupo(a, skills_))} ({len(f)})</a></li>' for i, (a, f) in enumerate(grupos.items()))
    secciones = "".join(
        f'<h3 id="grupo-{i}">{e(etiqueta_de_grupo(a, skills_))}</h3>' + "".join(fila_norma(n, hoy) for n in f)
        for i, (a, f) in enumerate(grupos.items()))
    cambios = bloques(re.sub(r"\A# [^\n]*\n", "", fuente.leer("CHANGELOG.md")), nivel=2)
    cuerpo = f"""<section class="hero"><h1>{len(normas)} filas con fecha</h1>
<p>Al {fuente.fecha_es(hoy)}: <strong>{len(normas) - len(vencidas)} vigentes</strong> y <strong>{len(vencidas)} vencidas</strong>. Una fila vencida se muestra como vencida: no se usa como cierta hasta volver a leer su fuente.</p></section>
<section><h2>Cómo se comprueba</h2>
<p>Cada fila dice qué fuente se abrió, el día en que se leyó y hasta cuándo se puede usar sin volver a leerla. Cada día se corre este comando sobre las tablas; si una fila vence, el sitio la marca como vencida.</p>
<pre class="cod">python3 ve-base/scripts/vencidos.py ve-base/cifras.md ve-*/normas.md</pre></section>
<section><h2>Las que vencen primero</h2><ul class="lista-enlaces">{lista_prox}</ul></section>
<section><h2>Las {len(normas)} filas</h2><p class="menor">Toca una fila para ver su texto, su fuente y con quién consultarla.</p><ul class="salto">{salto}</ul>{secciones}</section>
<section><h2>Registro de cambios</h2>{cambios}</section>"""
    return pagina("Normas al día · Skills Postropicalia", cuerpo, 1, aviso, "Normas y cifras con fuente, fecha de lectura y vencimiento.", "normas")


def pagina_medimos(skills_, aviso):
    filas = "".join(
        f'<div class="forma"><h3>{e(s["titulo"])}</h3>{carreras(s["medicion"], len(s["casos"]))}'
        f'<dl><dt>Modelo</dt><dd>{e(s["medicion"]["modelo"])}</dd><dt>Fecha</dt><dd>{fuente.fecha_es(s["medicion"]["fecha"])}</dd>'
        f'<dt>Fuente</dt><dd><a href="{REPO}/blob/main/{s["medicion"]["archivo"]}">{e(s["medicion"]["archivo"])}</a></dd></dl></div>'
        for s in skills_)
    vistos, lims = set(), []
    for s in skills_:
        for l in s["medicion"]["limites"]:
            if l not in vistos:
                vistos.add(l)
                lims.append(f"<li>{inline(l)}</li>")
    modelos = {s["medicion"]["modelo"] for s in skills_}
    iguales = (" y es el mismo en las seis, así que se pueden comparar entre sí" if len(modelos) == 1
               else ". Los modelos no son los mismos entre filas: no se comparan entre sí")
    cuerpo = f"""<section class="hero"><h1>Cada número tiene su método</h1>
<p>{inline(fuente.metodo())}</p></section>
<section><h2>Los tres modos</h2><ul>
<li><strong>Con el skill:</strong> el agente trabaja con la suite instalada.</li>
<li><strong>Con web:</strong> el agente no tiene el skill, pero puede buscar en internet con un tope de llamadas.</li>
<li><strong>Solo:</strong> el agente no tiene ni el skill ni la web.</li></ul>
<p>Cada caso se puntúa con una rúbrica escrita antes de correr. Un evaluador aparte recibe las respuestas sin nombre de modo.</p></section>
<section><h2>Las mediciones</h2><p class="menor">Cada una dice con qué modelo se hizo{iguales}.</p>{filas}</section>
<section><h2>Límites</h2><ul>{"".join(lims)}</ul></section>"""
    return pagina("Cómo medimos · Skills Postropicalia", cuerpo, 1, aviso, "Método y límites de las mediciones.", "medimos")


def pagina_aviso(aviso):
    texto = fuente.leer("AVISO.md").replace("# Aviso legal", "", 1)
    lic = fuente.leer("LICENSE").strip()
    cuerpo = f"""<section class="hero"><h1>Aviso legal</h1></section>
<section>{bloques(texto, nivel=1)}</section>
<section><h2>Licencia</h2><pre class="cod">{e(lic)}</pre>
<p class="menor">Las tipografías del sitio (Instrument Serif, Instrument Sans, JetBrains Mono) llevan licencia SIL OFL 1.1; los textos de licencia están en <a href="../fuentes/">fuentes</a>.</p></section>"""
    return pagina("Aviso y licencia · Skills Postropicalia", cuerpo, 1, aviso, "Aviso legal y licencia MIT de la suite.", "aviso")


def nombre_de_zip(nombre):
    return f"zip/{nombre}.zip"


def texto_para_pegar(s):
    """SKILL.md más las normas que cita, para un chat que no instala nada."""
    cuerpo = fuente.leer(f"{s['nombre']}/SKILL.md")
    cuerpo = re.sub(r"\A---\n.*?\n---\n", "", cuerpo, flags=re.S).strip()
    lineas = [f"Usa estas instrucciones como skill para esta conversación: {s['nombre']}.", "",
              cuerpo, "", "## Normas y cifras citadas, con su fuente", ""]
    for n in s["normas"]:
        cab = n["titulo"] + (f", artículo {n['articulo']}" if n["articulo"] else "")
        lineas.append(f"- {n['id']} · {cab}: {n['texto']} Fuente: {n['fuente']} "
                      f"Comprobada {n['comprobado']}, vence {n['vence']}.")
    return "\n".join(lineas) + "\n"


def zip_del_skill(nombre, destino):
    """Zip reproducible: mismo contenido, mismos bytes, mismo digest."""
    base = RAIZ / nombre
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(base.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                info = zipfile.ZipInfo(f"{nombre}/{p.relative_to(base).as_posix()}", (2026, 1, 1, 0, 0, 0))
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())


def llms(skills_, aviso):
    lineas = ["# Skills Postropicalia", "",
              "> Skills para agentes sobre el mercado venezolano. Cada norma lleva su fuente, la fecha en que se leyó y la fecha en que vence. "
              "Es información general, no asesoría.", ""]
    cargos = []
    for s in skills_:
        if s["cargo"] not in cargos:
            cargos.append(s["cargo"])
    for c in cargos:
        lineas += [f"## {c}", ""]
        for s in skills_:
            if s["cargo"] == c:
                m = s["medicion"]
                lineas.append(f"- [{s['nombre']}]({URL}/{s['nombre']}/): {s['hace'].split('. ')[0].rstrip('.')}. "
                              f"Medición: {m['skill']} de {m['total']} con el skill, {m['web']} con web, {m['solo']} solo "
                              f"({m['modelo']}, {fuente.fecha_es(m['fecha'])}).")
        lineas.append("")
    lineas += ["## Más", "",
               f"- [Normas al día]({URL}/normas/): todas las filas con fuente, comprobación y vencimiento.",
               f"- [Cómo medimos]({URL}/como-medimos/): método y límites.",
               f"- [Aviso y licencia]({URL}/aviso/)",
               f"- [Índice de skills para agentes]({URL}/.well-known/agent-skills/index.json)",
               f"- [Repositorio]({REPO})", "", "## Aviso", "", aviso, ""]
    return "\n".join(lineas)


def indice_agentes(skills_, salida):
    entradas = []
    for s in skills_:
        z = salida / nombre_de_zip(s["nombre"])
        entradas.append({"name": s["nombre"], "type": "archive", "description": s["hace"],
                         "url": f"{URL}/{nombre_de_zip(s['nombre'])}",
                         "digest": "sha256:" + hashlib.sha256(z.read_bytes()).hexdigest()})
    return {"$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json", "skills": entradas}


def construir(salida, hoy):
    if salida.exists():
        shutil.rmtree(salida)
    salida.mkdir(parents=True)
    normas = fuente.filas_de_normas(hoy)
    skills_ = fuente.skills(hoy, normas)
    aviso = fuente.aviso_corto()

    def escribir(ruta, texto):
        destino = salida / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf8")

    escribir("index.html", portada(skills_, aviso))
    for s in skills_:
        escribir(f"{s['nombre']}/index.html", ficha(s, aviso, hoy))
        escribir(f"texto/{s['nombre']}.txt", texto_para_pegar(s))
        (salida / "zip").mkdir(exist_ok=True)
        zip_del_skill(s["nombre"], salida / nombre_de_zip(s["nombre"]))
    escribir("normas/index.html", pagina_normas(normas, hoy, aviso, skills_))
    escribir("como-medimos/index.html", pagina_medimos(skills_, aviso))
    escribir("aviso/index.html", pagina_aviso(aviso))
    escribir("llms.txt", llms(skills_, aviso))
    escribir(".well-known/agent-skills/index.json", json.dumps(indice_agentes(skills_, salida), ensure_ascii=False, indent=2) + "\n")
    for s in skills_:
        for i in range(3):
            f = archivo_de_capa(s["nombre"], i)
            destino = salida / nombre_de_capa(s["nombre"], i)
            destino.parent.mkdir(exist_ok=True)
            if f:
                shutil.copy(f, destino)
            else:
                destino.write_text(mundos.capa_svg(s["nombre"], i), encoding="utf8")
    shutil.copy(AQUI / "tokens.css", salida / "tokens.css")
    shutil.copy(AQUI / "estilo.css", salida / "estilo.css")
    shutil.copy(AQUI / "sitio.js", salida / "sitio.js")
    shutil.copytree(AQUI / "fuentes", salida / "fuentes")
    return skills_, normas


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--salida", type=pathlib.Path, default=AQUI / "dist")
    ap.add_argument("--hoy", type=datetime.date.fromisoformat, default=datetime.date.today())
    a = ap.parse_args(argv[1:])
    try:
        skills_, normas = construir(a.salida, a.hoy)
    except fuente.FuenteRota as falla:
        print(f"No se pudo construir el sitio: {falla}", file=sys.stderr)
        return 1
    vencidas = sum(n["vencida"] for n in normas)
    print(f"{len(skills_)} skills, {len(normas)} filas ({vencidas} vencidas) al {a.hoy} en {a.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
