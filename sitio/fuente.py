"""Lee los archivos de la suite y devuelve los datos que muestra el sitio.

Ningún número del sitio se escribe aquí: salen de SKILL.md, normas.md, cifras.md, los RESULTADO y el
README. Si un archivo cambia de forma y un dato no se puede leer, falla con el archivo y la causa:
mejor sin sitio que con un número viejo.
"""
import datetime
import importlib.util
import json
import pathlib
import re
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ID = re.compile(r"(?<![\w-])(?:C|[A-Z]{3})-\d{2}(?![\w-])")
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]

# Dónde vive la medición de cada skill. Es una dirección, no un dato: los números se leen del archivo.
# El primer archivo de cada lista es el vigente: la medición con Sonnet 5.5, la única hecha con el mismo
# modelo para los seis. Los archivos viejos siguen en el repositorio y no se leen.
FUENTES_MEDICION = {
    skill: [f"{skill}/casos/RESULTADO-sonnet-5-5.md"]
    for skill in ["ve-iva", "ve-retenciones-iva", "ve-igtf", "ve-factura", "ve-cotizacion", "ve-cobro-divisas"]
}
CARGOS = {  # nombre de colección del marketplace -> cargo que ve quien llega al sitio
    "ve-administracion": "Administración y contabilidad",
    "ve-ventas": "Ventas y cobranza",
}


class FuenteRota(Exception):
    pass


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf8")


def fecha_iso(texto):
    m = re.search(r"(\d{1,2})-(" + "|".join(MESES) + r")-(\d{4})", texto)
    if not m:
        return None
    return datetime.date(int(m.group(3)), MESES.index(m.group(2)) + 1, int(m.group(1)))


def fecha_es(d):
    return f"{d.day}-{MESES[d.month - 1]}-{d.year}"


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def cargar_vencidos():
    spec = importlib.util.spec_from_file_location("vencidos", RAIZ / "ve-base" / "scripts" / "vencidos.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def filas_de_normas(hoy):
    """Las 42 filas de cifras.md y de cada normas.md, con su estado según vencidos.py."""
    vencidos = cargar_vencidos()
    filas = []
    for ruta in [RAIZ / "ve-base" / "cifras.md", *sorted(RAIZ.glob("*/normas.md"))]:
        for fila in vencidos.filas(ruta):
            if "roto" in fila:
                raise FuenteRota(f"{ruta.name}: fila {fila['id']} rota: {fila['roto']}")
            estado, detalle = vencidos.revisar(fila, hoy)
            if "cifra" in fila:
                titulo, articulo, texto = fila["cifra"], "", fila["valor"]
            else:
                titulo, articulo, texto = fila["norma"], fila["artículo"], fila["qué dice"]
            filas.append({
                "id": fila["id"], "titulo": titulo, "articulo": articulo, "texto": texto,
                "fuente": fila["fuente"], "comprobado": datetime.date.fromisoformat(fila["comprobado"]),
                "vence": datetime.date.fromisoformat(fila["vence"]), "confianza": fila["confianza"],
                "valida": fila["valida"], "estado": estado, "detalle": detalle,
                "vencida": estado.isupper(), "archivo": ruta.relative_to(RAIZ).as_posix(),
            })
    return filas


def encabezado(texto):
    bloque = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    campos = {}
    for linea in (bloque.group(1).splitlines() if bloque else []):
        clave, _, valor = linea.partition(":")
        if clave and not clave.startswith(" "):
            campos[clave.strip()] = valor.strip().strip("'\"")
    return campos


def titulo_de_caso(ruta):
    for linea in ruta.read_text(encoding="utf8").splitlines():
        if linea.startswith("# "):
            return re.sub(r"^Caso\s*\d*:\s*", "", linea[2:]).strip()
    return ruta.stem


def medicion_de(archivo, skill):
    """(skill, web, solo, total, nota) leídos de un RESULTADO o de un PUNTAJE."""
    texto = leer(archivo)
    m = re.search(r"\*\*El skill saca (\d+) de (\d+); el agente con web, (\d+); el agente solo, (\d+)\.\*\*", texto)
    if m:
        return int(m[1]), int(m[3]), int(m[4]), int(m[2]), ""
    for linea in texto.splitlines():
        if linea.startswith("|") and celdas(linea)[0] == skill:
            c = celdas(linea)
            # | skill | caso | sin | web | skill | renglones | regla |
            tokens = re.search(r"(\d+) % menos de tokens", c[6])
            nota = f"{tokens[1]} % menos tokens" if tokens else ""
            if "empata" in c[6].lower():
                nota = ("empata · " + nota) if nota else "empata"
            return int(c[4]), int(c[3]), int(c[2]), int(c[5]), nota
    m = [re.search(rf"- {r}: (\d+)/(\d+)", texto) for r in (r"A \(con skill\)", r"B \(sin skill ni web\)", r"C \(con web, sin skill\)")]
    if all(m):
        return int(m[0][1]), int(m[2][1]), int(m[1][1]), int(m[0][2]), ""
    raise FuenteRota(f"{archivo}: no se halló la medición de {skill}; ¿cambió la forma del archivo?")


def fecha_de_medicion(archivo):
    m = re.search(r"Medido el (\d{1,2}-[a-z]{3}-\d{4})", leer(archivo))
    if m:
        return fecha_iso(m[1])
    # Un puntaje sin fecha en el texto toma la de su último cambio en git.
    salida = subprocess.run(["git", "log", "-1", "--format=%cs", "--", archivo], cwd=RAIZ,
                            capture_output=True, text=True).stdout.strip()
    if salida:
        return datetime.date.fromisoformat(salida)
    raise FuenteRota(f"{archivo}: no dice cuándo se midió y git no lo sabe; escribe «Medido el D-mmm-AAAA»")


def modelos_del_readme():
    """skill -> (skill, web, solo, total, modelo) según la tabla de colecciones del README."""
    texto = leer("README.md")
    filas = {}
    for linea in texto.splitlines():
        m = re.match(r"\|[^|]*\|\s*\[(ve-[a-z-]+)\]\([^)]*\)\s*\|.*\|\s*(\d+)/(\d+)/(\d+) de (\d+)[^|·]*·\s*([^|]+?)\s*\|\s*$", linea)
        if m:
            filas[m[1]] = (int(m[2]), int(m[3]), int(m[4]), int(m[5]), m[6])
    return filas


def evaluador():
    m = re.search(r"con una corrida por celda y un evaluador[^.]*\.", " ".join(leer("README.md").split()))
    if not m:
        raise FuenteRota("README.md: falta la frase «con una corrida por celda y un evaluador …»")
    return m[0]


def metodo():
    m = re.search(r"^Cada celda es .*?(?=\n\n)", leer("README.md"), re.M | re.S)
    if not m:
        raise FuenteRota("README.md: falta el párrafo «Cada celda es …» que explica la medición")
    return " ".join(m[0].split())


def limites(archivo):
    texto = leer(archivo)
    m = re.search(r"^## (?:Límites|Divulgación)\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return [" ".join(l[2:].split()) for l in (m[1].splitlines() if m else []) if l.startswith("- ")]


def mediciones():
    readme = modelos_del_readme()
    salida = {}
    for skill, archivos in FUENTES_MEDICION.items():
        archivo = archivos[0]
        propio, web, solo, total, nota = medicion_de(archivo, skill)
        if skill not in readme:
            raise FuenteRota(f"README.md: la tabla de colecciones no trae la medición de {skill}")
        r = readme[skill]
        if r[:4] != (propio, web, solo, total):
            raise FuenteRota(f"{skill}: {archivo} dice {propio}/{web}/{solo} de {total} y el README {r[0]}/{r[1]}/{r[2]} de {r[3]}; "
                             "corrige el que quedó viejo")
        salida[skill] = {"skill": propio, "web": web, "solo": solo, "total": total, "nota": nota,
                         "modelo": r[4], "fecha": fecha_de_medicion(archivo), "archivo": archivo,
                         "limites": limites(archivo)}
    return salida


def secciones_md(ruta, nivel="##"):
    texto = leer(ruta)
    partes = re.split(rf"^{nivel} (.*)\n", texto, flags=re.M)
    return partes[0], list(zip(partes[1::2], partes[2::2]))


def skills(hoy, normas):
    mercado = json.loads(leer(".claude-plugin/marketplace.json"))
    por_id = {n["id"]: n for n in normas}
    med = mediciones()
    lista = []
    for coleccion in mercado["plugins"]:
        cargo = CARGOS.get(coleccion["name"])
        if cargo is None:
            raise FuenteRota(f"marketplace.json: la colección {coleccion['name']} no tiene cargo en sitio/fuente.py")
        for ruta in coleccion["skills"]:
            nombre = pathlib.PurePosixPath(ruta).name
            texto = leer(f"{nombre}/SKILL.md")
            campos = encabezado(texto)
            desc = campos["description"].replace("''", "'")
            m = re.search(r"\bUsar (?:para|cuando) (.*?\.)(?=\s+[A-ZÁÉÍÓÚ]|\s*$)", desc, re.S)
            hace = desc[:m.start()].strip() if m else desc
            cuando = m[0] if m else ""
            vecinos = sorted(set(re.findall(r"\bve-[a-z]+(?:-[a-z]+)*", desc[m.end():] if m else "")) - {nombre})
            h1 = re.search(r"^# (.*)$", texto, re.M)[1]
            ids = sorted(set(ID.findall(texto)))
            faltan = [i for i in ids if i not in por_id]
            if faltan:
                raise FuenteRota(f"{nombre}/SKILL.md cita {', '.join(faltan)}, que no existe en cifras.md ni en normas.md")
            casos = [{"archivo": f"{nombre}/casos/{p.name}", "titulo": titulo_de_caso(p)}
                     for p in sorted((RAIZ / nombre / "casos").glob("*.md"))
                     if not p.name.startswith(("RESULTADO", "RUBRICA"))]
            lista.append({"nombre": nombre, "titulo": h1.split(":")[0].strip(), "cargo": cargo,
                          "coleccion": coleccion["name"], "hace": hace, "cuando": cuando, "vecinos": vecinos,
                          "normas": [por_id[i] for i in ids], "casos": casos, "medicion": med[nombre],
                          "version": campos.get("version") or re.search(r'version: "([^"]+)"', texto)[1]})
    return lista


def aviso_corto():
    m = re.search(r"^## Línea corta\n.*?^> ([^\n]*)$", leer("AVISO.md"), re.M | re.S)
    if not m:
        raise FuenteRota("AVISO.md: falta la línea corta (un bloque «> …» bajo «## Línea corta»)")
    return m[1]
