#!/usr/bin/env python3
"""Copia dentro de cada skill lo que usa de ve-base/ y de ve-impuestos/.

Uso: copiar.py [--comprobar] [--raiz CARPETA]

Por cada skill (una carpeta con SKILL.md, salvo ve-base) sigue las referencias a ve-base/ y a
ve-impuestos/ de su SKILL.md y de los archivos que va trayendo, y copia cada uno, con la misma ruta
relativa, a <skill>/ve-base/ y <skill>/ve-impuestos/. Las copias son archivos reales, no enlaces: así
la carpeta de un skill sola, o su zip, funciona sin el resto de la suite.

Sin --comprobar escribe las copias y borra las que sobran. Con --comprobar no escribe nada y sale 1 si
falta una copia, sobra una, difiere byte a byte de su fuente o es un enlace simbólico.
"""
import argparse
import filecmp
import pathlib
import re
import sys

RAIZ_PREDETERMINADA = pathlib.Path(__file__).resolve().parents[2]
COMUNES = ("ve-base", "ve-impuestos")
# Una referencia en texto plano («ve-base/scripts/tasa_bcv.py»), dentro de un enlace o de un comando.
REF_TEXTO = re.compile(r"(?<![\w./-])((?:ve-base|ve-impuestos)/[\w./-]*[\w])")
# Un enlace relativo (../ve-base/x.md) dentro de un archivo que vive en la carpeta de referencia.
ENLACE = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")


def skills(raiz):
    return sorted(p.parent for p in raiz.glob("*/SKILL.md") if p.parent.name != "ve-base")


def traidos_por(archivo, raiz):
    """Archivos de ve-base/ o ve-impuestos/ que el archivo nombra, resueltos en la fuente."""
    texto = archivo.read_text(encoding="utf8")
    hallados = set()
    for ruta in REF_TEXTO.findall(texto):
        hallados.add(raiz / ruta)
    for destino in ENLACE.findall(texto):
        if destino.startswith(("http://", "https://", "mailto:")):
            continue
        absoluto = (archivo.parent / destino).resolve()
        try:
            relativo = absoluto.relative_to(raiz.resolve())
        except ValueError:
            continue
        if relativo.parts and relativo.parts[0] in COMUNES:
            hallados.add(absoluto)
    return {p for p in hallados if p.is_file() and "pruebas" not in p.relative_to(raiz).parts}


def cierre(skill, raiz):
    """Todos los archivos comunes que el skill necesita, con su ruta fuente."""
    pendientes = list(traidos_por(skill / "SKILL.md", raiz))
    necesarios = {}
    while pendientes:
        fuente = pendientes.pop()
        if fuente in necesarios:
            continue
        necesarios[fuente] = fuente.relative_to(raiz)
        pendientes.extend(traidos_por(fuente, raiz))
    return necesarios


def esperado(raiz):
    """Para cada skill: el mapa destino -> fuente que debe existir."""
    mapa = {}
    for skill in skills(raiz):
        por_destino = {}
        for fuente, relativo in cierre(skill, raiz).items():
            por_destino[skill / relativo] = fuente
        mapa[skill] = por_destino
    return mapa


def archivos_de_copias(skill):
    for carpeta in COMUNES:
        base = skill / carpeta
        if base.is_symlink() or base.is_file():
            yield base
        elif base.is_dir():
            for ruta in sorted(base.rglob("*")):
                yield ruta


def comprobar(raiz):
    fallas = []
    for skill, mapa in esperado(raiz).items():
        for destino, fuente in mapa.items():
            if destino.is_symlink():
                fallas.append(f"{destino.relative_to(raiz)}: es un enlace simbólico; debe ser una copia")
            elif not destino.is_file():
                fallas.append(f"{destino.relative_to(raiz)}: falta la copia de {fuente.relative_to(raiz)}")
            elif not filecmp.cmp(destino, fuente, shallow=False):
                fallas.append(f"{destino.relative_to(raiz)}: difiere de su fuente {fuente.relative_to(raiz)}")
        for ruta in archivos_de_copias(skill):
            if ruta.is_symlink():
                if ruta not in mapa:
                    fallas.append(f"{ruta.relative_to(raiz)}: enlace simbólico; debe ser una copia")
            elif ruta.is_file() and ruta not in mapa:
                fallas.append(f"{ruta.relative_to(raiz)}: sobra; no lo usa el skill")
    return fallas


def sincronizar(raiz):
    for skill, mapa in esperado(raiz).items():
        for ruta in list(archivos_de_copias(skill)):
            if ruta.is_symlink() or (ruta.is_file() and ruta not in mapa):
                ruta.unlink()
        for destino, fuente in mapa.items():
            destino.parent.mkdir(parents=True, exist_ok=True)
            if destino.is_symlink():
                destino.unlink()
            destino.write_bytes(fuente.read_bytes())
        for carpeta in COMUNES:
            base = skill / carpeta
            if base.is_dir():
                for sub in sorted(base.rglob("*"), reverse=True):
                    if sub.is_dir() and not any(sub.iterdir()):
                        sub.rmdir()
                if not any(base.iterdir()):
                    base.rmdir()


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--comprobar", action="store_true", help="no escribe; sale 1 si una copia no coincide")
    ap.add_argument("--raiz", type=pathlib.Path, default=RAIZ_PREDETERMINADA)
    args = ap.parse_args(argv)
    raiz = args.raiz.resolve()
    if args.comprobar:
        fallas = comprobar(raiz)
        for falla in fallas:
            print(falla)
        return 1 if fallas else 0
    sincronizar(raiz)
    print(f"copias escritas en {len(skills(raiz))} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
