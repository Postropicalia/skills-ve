#!/usr/bin/env python3
"""Cambia el nombre de un skill en toda la suite. Uso: renombrar.py ve-viejo ve-nuevo

Mueve la carpeta y cambia el nombre en su SKILL.md, en la colección y en cada archivo que lo
nombra. Al final corre comprobar.py: si queda un cabo suelto, lo dice y sale 1.
"""
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
NOMBRE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def main(argv):
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    viejo, nuevo = argv[1], argv[2]
    if not (RAIZ / viejo / "SKILL.md").is_file():
        print(f"{viejo} no es una carpeta de skill de {RAIZ}", file=sys.stderr)
        return 2
    if not NOMBRE.fullmatch(nuevo) or len(nuevo) > 64 or (RAIZ / nuevo).exists():
        print(f"{nuevo}: ya existe o no es un nombre válido (minúsculas, dígitos y guiones)", file=sys.stderr)
        return 2
    (RAIZ / viejo).rename(RAIZ / nuevo)
    # Solo el nombre entero: renombrar «ve-a» no debe tocar a un «ve-a-b».
    patron = re.compile(rf"(?<![\w-]){re.escape(viejo)}(?![\w-])")
    cambiados = 0
    for archivo in sorted(RAIZ.rglob("*")):
        partes = archivo.relative_to(RAIZ).parts
        # pruebas/ arma suites de mentira con nombres de skill propios: reescribirlos rompería las pruebas.
        if not archivo.is_file() or ".git" in partes or "pruebas" in partes or archivo.suffix not in (".md", ".json", ".py"):
            continue
        texto = archivo.read_text(encoding="utf8")
        nuevo_texto = patron.sub(nuevo, texto)
        if nuevo_texto != texto:
            archivo.write_text(nuevo_texto, encoding="utf8")
            cambiados += 1
    print(f"{viejo} -> {nuevo}: carpeta movida y {cambiados} archivos cambiados", flush=True)
    return subprocess.run([sys.executable, str(RAIZ / "ve-base" / "scripts" / "comprobar.py")]).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv))
