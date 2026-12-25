#!/usr/bin/env python3
"""Avisa qué cifras y normas de la suite ya no se pueden usar como ciertas.

Uso: vencidos.py RUTA [RUTA ...] [--hoy AAAA-MM-DD]

Se revisa cada fila de cada tabla cuyo encabezado tenga las columnas id, fuente,
comprobado y vence. Para la suite entera: vencidos.py ve-base/cifras.md ve-*/normas.md

Sale 0 si todas las filas están vigentes, 1 si alguna está vencida, sin fuente o con
una fecha ilegible, y 2 si no se pudo revisar nada.
"""
import datetime
import pathlib
import re
import sys

COLUMNAS = ("id", "fuente", "comprobado", "vence")


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def filas(ruta):
    """Filas de las tablas revisables de un archivo, como diccionarios por nombre de columna."""
    encabezado = None
    for linea in ruta.read_text(encoding="utf8").splitlines():
        if not linea.lstrip().startswith("|"):
            encabezado = None
            continue
        partes = celdas(linea)
        if encabezado is None:
            nombres = [p.lower() for p in partes]
            # Una tabla sin estas columnas no es de cifras: se salta entera.
            encabezado = nombres if all(c in nombres for c in COLUMNAS) else []
            continue
        if not encabezado or all(set(p) <= set("-: ") for p in partes):
            continue
        if len(partes) != len(encabezado):
            # Un «|» dentro de una celda corre las columnas: mejor avisar que leer la fecha de otra.
            yield {"id": partes[0], "roto": f"{len(partes)} celdas, se esperaban {len(encabezado)}"}
            continue
        yield dict(zip(encabezado, partes))


def revisar(fila, hoy):
    """Devuelve (estado, detalle). Los estados en mayúsculas cuentan como problema."""
    if "roto" in fila:
        return "FILA ROTA", fila["roto"]
    # La Gaceta Oficial solo responde por http: se aceptan los dos.
    if not re.search(r"https?://\S", fila["fuente"]):
        return "SIN FUENTE", "la celda fuente no trae un enlace"
    try:
        comprobado = datetime.date.fromisoformat(fila["comprobado"])
        vence = datetime.date.fromisoformat(fila["vence"])
    except ValueError:
        return "FECHA MALA", f"comprobado «{fila['comprobado']}», vence «{fila['vence']}»"
    if comprobado > hoy:
        return "FECHA MALA", f"comprobado el {comprobado}, después de hoy"
    if vence < hoy:
        return "VENCIDO", f"venció el {vence}, hace {(hoy - vence).days} días; comprobado el {comprobado}"
    return "vigente", f"hasta el {vence}, faltan {(vence - hoy).days} días"


def main(argv):
    args = argv[1:]
    hoy = datetime.date.today()
    if "--hoy" in args:
        i = args.index("--hoy")
        try:
            hoy = datetime.date.fromisoformat(args[i + 1])
        except (IndexError, ValueError):
            print("--hoy pide una fecha AAAA-MM-DD", file=sys.stderr)
            return 2
        del args[i:i + 2]
    if not args:
        print(__doc__, file=sys.stderr)
        return 2
    total = problemas = 0
    for ruta in map(pathlib.Path, args):
        if not ruta.is_file():
            print(f"no existe: {ruta}", file=sys.stderr)
            return 2
        for fila in filas(ruta):
            estado, detalle = revisar(fila, hoy)
            total += 1
            problemas += estado.isupper()
            print(f"{estado:<10}  {fila['id']:<6}  {ruta.name}  {detalle}")
    if total == 0:
        print("ninguna fila revisable: ¿cambió el encabezado de las tablas?", file=sys.stderr)
        return 2
    print(f"{total} filas al {hoy}: {total - problemas} vigentes, {problemas} con problema")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
