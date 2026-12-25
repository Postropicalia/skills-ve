#!/usr/bin/env python3
"""Lee la tasa oficial del dólar del BCV que vale para una fecha. No la guarda.

Uso: tasa_bcv.py [--fecha AAAA-MM-DD] [--html ARCHIVO]

--fecha es el día del pago o del hecho que se factura (por defecto, hoy). --html lee una
copia guardada de la portada del BCV y no toca la red.

El BCV publica cada tarde la tasa del día hábil bancario siguiente, así que la portada
puede mostrar una fecha valor posterior a la fecha pedida. En ese caso la tasa de la
portada puede no ser la que vale: se busca la de la fecha en bcv.today, un tercero que
republica al BCV, y la salida dice que viene de ahí.

Si la fecha pedida no es día hábil bancario no tiene tasa propia: se imprimen la
anterior y la siguiente, porque cuál vale depende de para qué se usa.

Imprime una línea por tasa, con su fecha valor, de dónde salió y cuándo se leyó.
Sale 1 si no hay una tasa que valga para la fecha: no se inventa una.
"""
import datetime
import json
import re
import ssl
import sys
import urllib.error
import urllib.request

PORTADA = "https://www.bcv.org.ve/"
HOJAS = "https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc"
HISTORICO = "https://bcv.today/api/v1/history/{fecha}.json"
AGENTE = {"User-Agent": "Mozilla/5.0"}


def extraer(html):
    """(tasa como texto con coma decimal, fecha valor) de la portada del BCV."""
    dolar = re.search(r'id="dolar".*?<strong[^>]*>\s*([\d.]+,\d+)\s*</strong>', html, re.S)
    fecha = re.search(r'Fecha Valor:.*?content="(\d{4}-\d{2}-\d{2})', html, re.S)
    if not dolar or not fecha:
        raise ValueError("la portada del BCV cambió de forma: no encuentro el dólar o la fecha valor")
    return dolar.group(1), datetime.date.fromisoformat(fecha.group(1))


def leer_portada():
    """(html, certificado verificado). El BCV sirve una cadena de certificados incompleta."""
    pedido = urllib.request.Request(PORTADA, headers=AGENTE)
    try:
        with urllib.request.urlopen(pedido, timeout=30) as r:
            return r.read().decode("utf8", "replace"), True
    except urllib.error.URLError as e:
        if not isinstance(e.reason, ssl.SSLCertVerificationError):
            raise
    # Sin verificar, la cifra pudo ser alterada en el camino: la salida lo dice y quien la usa la confirma.
    contexto = ssl.create_default_context()
    contexto.check_hostname = False
    contexto.verify_mode = ssl.CERT_NONE
    with urllib.request.urlopen(pedido, timeout=30, context=contexto) as r:
        return r.read().decode("utf8", "replace"), False


def leer_historico(fecha):
    """(tasa con coma decimal, fecha valor) según bcv.today, o None si no tiene ese día (un día futuro)."""
    url = HISTORICO.format(fecha=fecha.isoformat())
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENTE), timeout=30) as r:
            dato = json.loads(r.read().decode("utf8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    return f"{dato['USD']:.8f}".replace(".", ","), datetime.date.fromisoformat(dato["effective_date"])


def main(argv):
    args = argv[1:]
    try:
        fecha = datetime.date.fromisoformat(args[args.index("--fecha") + 1]) if "--fecha" in args else datetime.date.today()
        copia = args[args.index("--html") + 1] if "--html" in args else None
    except (IndexError, ValueError):
        print(__doc__, file=sys.stderr)
        return 2
    leida = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
    try:
        if copia:
            html, verificado = open(copia, encoding="utf8", errors="replace").read(), None
        else:
            html, verificado = leer_portada()
        tasa, fecha_valor = extraer(html)
    except (OSError, ValueError) as e:
        print(f"sin tasa: {e}", file=sys.stderr)
        return 1
    certificado = {True: "certificado verificado", False: "certificado NO verificado, confirma la cifra en la página",
                   None: "copia local"}[verificado]
    if fecha_valor <= fecha:
        nota = "" if fecha_valor == fecha else " | es la última publicada: para un día posterior es una estimación"
        print(f"Bs {tasa} por USD | fecha valor {fecha_valor} | para el {fecha} | {PORTADA} | leída {leida} | {certificado}{nota}")
        return 0
    if copia:
        print(f"sin tasa: la portada ya muestra la del {fecha_valor}, que no vale para el {fecha}. Busca la del {fecha} en {HOJAS}", file=sys.stderr)
        return 1
    tercero = f"leída {leida} | tercero que republica al BCV: la cifra oficial está en {HOJAS}"
    un_dia = datetime.timedelta(days=1)
    try:
        # bcv.today no tiene días futuros: se retrocede hasta el último que conoce.
        dia, hallado = fecha, leer_historico(fecha)
        while hallado is None and (fecha - dia).days < 10:
            dia -= un_dia
            hallado = leer_historico(dia)
        if hallado is None:
            raise ValueError("no tiene tasas de los diez días anteriores")
        anterior, valor_anterior = hallado
        origen_anterior = HISTORICO.format(fecha=dia)
        if valor_anterior == fecha:
            print(f"Bs {anterior} por USD | fecha valor {valor_anterior} | para el {fecha} | {origen_anterior} | {tercero}")
            return 0
        # La fecha no es día hábil bancario. La siguiente tasa es la de la portada, salvo que haya
        # otro día hábil en medio: se camina día por día hasta hallar la primera fecha valor posterior.
        siguiente, valor_siguiente, origen = tasa, fecha_valor, f"{PORTADA} | leída {leida} | {certificado}"
        dia = fecha + un_dia
        while dia < fecha_valor:
            hallado = leer_historico(dia)
            if hallado and hallado[1] > fecha:
                siguiente, valor_siguiente, origen = hallado[0], hallado[1], f"{HISTORICO.format(fecha=dia)} | {tercero}"
                break
            dia += un_dia
    except (OSError, ValueError, KeyError) as e:
        print(f"sin tasa: la portada ya muestra una fecha valor posterior al {fecha} y bcv.today no respondió ({e}). Busca la del {fecha} en {HOJAS}", file=sys.stderr)
        return 1
    print(f"El {fecha} no es día hábil bancario: no tiene tasa propia.")
    print(f"anterior: Bs {anterior} por USD | fecha valor {valor_anterior} | {origen_anterior} | {tercero}")
    print(f"siguiente: Bs {siguiente} por USD | fecha valor {valor_siguiente} | {origen}")
    print("Para la base del IVA de una factura vale la siguiente (Ley de IVA, artículo 25). Para convertir un pago, la que las partes pactaron; si no pactaron, se valida.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
