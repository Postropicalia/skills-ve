#!/usr/bin/env python3
"""Comprueba que la suite está entera. Uso: comprobar.py [--hoy AAAA-MM-DD]

Revisa, desde la raíz de la suite (la carpeta que contiene a ve-base):
  1. que el name de cada SKILL.md coincide con su carpeta y cumple el formato de un skill;
  2. que cada colección de .claude-plugin/marketplace.json nombra carpetas de skill que existen
     y que ningún skill, salvo ve-base, queda fuera de las colecciones;
  3. que cada skill, salvo ve-base, dice de qué cosa venezolana depende en «## Lo venezolano» y cita ahí
     al menos un id de cifra o de norma;
  4. que los enlaces entre archivos de la suite abren;
  5. que cada id de cifra o de norma citado existe en cifras.md o en un normas.md;
  6. que ninguna cifra o norma está vencida (vencidos.py);
  7. que cada skill tiene sus copias reales de lo que usa de ve-base y ve-impuestos (copiar.py --comprobar).

Sale 0 si todo está bien y 1 si algo falla.
"""
import json
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
NOMBRE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ID = re.compile(r"(?<![\w-])(?:C|[A-Z]{3})-\d{2}(?![\w-])")
ENLACE = re.compile(r"\]\(([^)\s]+)\)")


def textos():
    # Las copias fijas de pruebas/ traen ids y fuentes dañados a propósito.
    # Las corridas guardan respuestas y casos de medición: no son texto de la suite.
    return [p for p in sorted(RAIZ.rglob("*.md")) if not {"pruebas", "corridas"} & set(p.relative_to(RAIZ).parts)]


def encabezado(skill_md):
    campos = {}
    bloque = re.match(r"---\n(.*?)\n---\n", skill_md.read_text(encoding="utf8"), re.S)
    for linea in (bloque.group(1).splitlines() if bloque else []):
        clave, _, valor = linea.partition(":")
        if clave and not clave.startswith(" "):
            campos[clave.strip()] = valor.strip().strip("'\"")
    return campos


def main(argv):
    fallas = []
    skills = sorted(p.parent for p in RAIZ.glob("*/SKILL.md"))
    for carpeta in skills:
        campos = encabezado(carpeta / "SKILL.md")
        nombre, descripcion = campos.get("name", ""), campos.get("description", "")
        if nombre != carpeta.name:
            fallas.append(f"{carpeta.name}/SKILL.md: name «{nombre}» no coincide con la carpeta")
        if not NOMBRE.fullmatch(carpeta.name) or len(carpeta.name) > 64:
            fallas.append(f"{carpeta.name}: el nombre solo admite minúsculas, dígitos y guiones, hasta 64 caracteres")
        if not 1 <= len(descripcion) <= 1024:
            fallas.append(f"{carpeta.name}/SKILL.md: la description mide {len(descripcion)} caracteres (de 1 a 1024)")

    coleccionados = set()
    mercado = json.loads((RAIZ / ".claude-plugin" / "marketplace.json").read_text(encoding="utf8"))
    for coleccion in mercado["plugins"]:
        for ruta in coleccion["skills"]:
            destino = (RAIZ / ruta).resolve()
            if not (destino / "SKILL.md").is_file():
                fallas.append(f"colección {coleccion['name']}: {ruta} no es una carpeta de skill")
            coleccionados.add(destino.name)
    for carpeta in skills:
        if carpeta.name != "ve-base" and carpeta.name not in coleccionados:
            fallas.append(f"{carpeta.name}: no está en ninguna colección de marketplace.json")

    for carpeta in skills:
        seccion = re.search(r"^## Lo venezolano\n(.*?)(?=^## |\Z)", (carpeta / "SKILL.md").read_text(encoding="utf8"), re.M | re.S)
        if carpeta.name != "ve-base" and not (seccion and ID.search(seccion.group(1))):
            fallas.append(f"{carpeta.name}/SKILL.md: falta «## Lo venezolano» con al menos un id de cifra o de norma")

    definidos = set()
    for tabla in [RAIZ / "ve-base" / "cifras.md", *sorted(RAIZ.glob("*/normas.md"))]:
        for linea in tabla.read_text(encoding="utf8").splitlines():
            celda = linea.strip().strip("|").split("|")[0].strip()
            if ID.fullmatch(celda):
                definidos.add(celda)
    for archivo in textos():
        texto = archivo.read_text(encoding="utf8")
        relativo = archivo.relative_to(RAIZ)
        for citado in sorted(set(ID.findall(texto)) - definidos):
            fallas.append(f"{relativo}: cita {citado}, que no existe en cifras.md ni en un normas.md")
        for enlace in ENLACE.findall(texto):
            if re.match(r"[a-z]+:|#", enlace):
                continue
            if not (archivo.parent / enlace.split("#")[0]).exists():
                fallas.append(f"{relativo}: el enlace {enlace} no abre")

    vencidos = subprocess.run(
        [sys.executable, str(RAIZ / "ve-base" / "scripts" / "vencidos.py"), str(RAIZ / "ve-base" / "cifras.md"),
         *map(str, sorted(RAIZ.glob("*/normas.md"))), *argv[1:]], capture_output=True, text=True)
    if vencidos.returncode:
        fallas += [f"vencidos.py: {linea}" for linea in (vencidos.stdout + vencidos.stderr).splitlines()
                   if linea.split("  ")[0].isupper() or vencidos.returncode == 2]

    copias = subprocess.run(
        [sys.executable, str(RAIZ / "ve-base" / "scripts" / "copiar.py"), "--comprobar", "--raiz", str(RAIZ)],
        capture_output=True, text=True)
    if copias.returncode:
        fallas += [f"copias: {linea}" for linea in copias.stdout.splitlines()]

    for falla in fallas:
        print(falla)
    print(f"{len(skills)} skills, {len(definidos)} cifras y normas, {len(textos())} archivos: "
          + ("todo en orden" if not fallas else f"{len(fallas)} fallas"))
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
