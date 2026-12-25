"""Seis mundos tropicales en SVG por código: los dibujos provisionales del sitio.

Cada mundo es un lienzo de 300 x 400 en tres capas: fondo (cielo, luz y horizonte), medio (arquitectura y
jardín) y frente (hojas). Paleta pálida a lo Reverón, bandas de jardín a lo Burle Marx, piezas a lo Villanueva.
Sin Ávila, sin palmeras, sin fauna.

Cada capa sale como un SVG propio y el sitio la pone con <img>: una imagen en sitio/ilustraciones/ la
reemplaza sin tocar nada más (ver generar.py, `url_de_capa`).
"""
import math

BL = "#FBF8F1"
LIN = "#B8BCAE"
TIN = "#20302A"
S1, S2, S3, S4 = "#E2E9DB", "#CAD7C3", "#A8BCA2", "#86A083"
A1, A2, A3 = "#E1EBE9", "#C6D9D7", "#A5C1C0"
R1, R2, R3 = "#F1E6D4", "#E3D3B7", "#CBB590"
O1, O2 = "#F3E1D8", "#E5C6B8"
L1, L2 = "#E6E4EE", "#CFCEE0"
C1, C2 = "#EFE8CB", "#DDD09F"


def hoja(x, y, largo, ancho, ang, color, op=0.9):
    """Hoja ancha (no palmera): una sola forma con su nervio, escalada."""
    return (f'<use href="#pv-hj" width="1" height="1" fill="{color}" opacity="{op}" '
            f'transform="translate({x},{y}) rotate({ang}) scale({ancho/50:.2f},{largo/100:.2f})"/>')


HOJA = ('<symbol id="pv-hj" overflow="visible"><path d="M0,0C31,-25 28,-80 0,-100C-28,-80 -31,-25 0,0Z"/>'
        f'<path fill="none" stroke="{BL}" stroke-width=".9" opacity=".55" vector-effect="non-scaling-stroke" '
        'd="M0,0V-96M0,-30q14,-8 21,-20M0,-30q-14,-8 -21,-20M0,-50q14,-8 21,-20M0,-50q-14,-8 -21,-20M0,-70q12,-8 18,-18M0,-70q-12,-8 -18,-18"/></symbol>')


def cielo(clave, tinte):
    return (f'<rect width="300" height="400" fill="url(#pv-cielo-{clave})"/>'
            '<use href="#pv-ray" width="300" height="400"/>')


RAYOS = ('<symbol id="pv-ray" viewBox="0 0 300 400"><rect width="300" height="400" fill="url(#pv-luz)"/><g fill="#fff">'
         + "".join(f'<path d="M{x},0h34l116,400h-54Z" opacity="{op}"/>' for x, op in ((-30, .22), (70, .16), (175, .2)))
         + '</g></symbol>')


def defs():
    grads = "".join(
        f'<linearGradient id="pv-cielo-{k}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#FDFBF6"/><stop offset=".55" stop-color="{t}"/>'
        f'<stop offset="1" stop-color="{t}"/></linearGradient>'
        for k, t in TINTES.items())
    return (grads +
            '<radialGradient id="pv-luz" cx=".28" cy=".12" r=".75">'
            '<stop offset="0" stop-color="#fff" stop-opacity=".95"/>'
            '<stop offset=".5" stop-color="#fff" stop-opacity=".35"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="pv-agua" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient>'
            '<linearGradient id="pv-velo" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#fff" stop-opacity=".0"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity=".35"/></linearGradient>'
            f'<pattern id="pv-cel" width="25" height="24" patternUnits="userSpaceOnUse" x="37.5" y="96">'
            f'<circle cx="12.5" cy="12" r="8.5" fill="#fff" stroke="{R2}" stroke-width="1.6"/></pattern>'
            '<pattern id="pv-luces" width="24" height="15" patternUnits="userSpaceOnUse" patternTransform="translate(66,260) skewX(41)">'
            '<ellipse cx="12" cy="7.5" rx="7" ry="3.2" fill="#FFF9EC"/></pattern>'
            f'<pattern id="pv-qb" width="7" height="34" patternUnits="userSpaceOnUse" x="97.6" y="156"><rect width=".8" height="34" fill="{LIN}"/></pattern>'
            f'<pattern id="pv-fr" width="300" height="9" patternUnits="userSpaceOnUse" y="220"><rect width="300" height="1.6" fill="{A1}" opacity=".9"/></pattern>'
            '<filter id="pv-grano" x="0" y="0" width="1" height="1">'
            '<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" stitchTiles="stitch"/>'
            '<feColorMatrix values="0 0 0 0 .13  0 0 0 0 .19  0 0 0 0 .16  0 0 0 .09 0"/></filter>')


TINTES = {"iva": S1, "ret": R1, "igtf": A1, "fac": O1, "cot": L1, "cob": C1}


ARB = '<symbol id="pv-arb" overflow="visible"><circle cx="-10" cy="-7" r="16"/><circle cx="11" cy="-4" r="10"/><circle cx="24" cy="-6" r="13"/><circle cx="41" cy="-7" r="16"/><circle cx="62" cy="-4" r="10"/><circle cx="74" cy="-6" r="13"/><circle cx="91" cy="-7" r="16"/><circle cx="112" cy="-4" r="10"/><circle cx="125" cy="-6" r="13"/><circle cx="142" cy="-7" r="16"/><circle cx="163" cy="-4" r="10"/><circle cx="176" cy="-6" r="13"/><circle cx="193" cy="-7" r="16"/><circle cx="214" cy="-4" r="10"/><circle cx="227" cy="-6" r="13"/><circle cx="244" cy="-7" r="16"/><circle cx="264" cy="-4" r="10"/><circle cx="277" cy="-6" r="13"/><circle cx="294" cy="-7" r="16"/><rect x="0" y="-2" width="300" height="6"/></symbol>'


def horizonte_arboles(y, color, op=.65, semilla=1):
    return f'<use href="#pv-arb" width="1" height="1" fill="{color}" opacity="{op}" transform="translate(0,{y})"/>'


# ---------- IVA: Jardín de la base ----------
def iva():
    fondo = cielo("iva", S1) + horizonte_arboles(212, S2, .55, 2) + (
        # pérgola lejana sobre pilotis
        f'<rect x="38" y="178" width="150" height="4" fill="{BL}" stroke="{LIN}" stroke-width=".7"/>'
        + "".join(f'<line x1="{x}" y1="182" x2="{x}" y2="210" stroke="{LIN}" stroke-width=".9"/>'
                  for x in range(46, 190, 20)))
    medio = (
        f'<path d="M0,212 L300,212 L300,400 L0,400Z" fill="{S1}"/>'
        # banda ancha: la base
        f'<path d="M0,236 C80,220 140,262 220,246 S300,230 300,230 L300,334 C230,352 160,302 90,326 S0,342 0,342Z" fill="{S2}"/>'
        # banda angosta: el 16 %
        f'<path d="M0,282 C70,266 120,300 190,287 S280,266 300,274 L300,293 C270,286 230,307 190,305 S80,290 0,301Z" fill="{S4}" opacity=".75"/>'
        f'<path d="M0,360 C90,338 170,382 300,352 L300,400 L0,400Z" fill="{R1}"/>'
        f'<path d="M0,372 C90,352 170,394 300,366" fill="none" stroke="{R3}" stroke-width="1" opacity=".5"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
            (226, 234, 11, S3), (241, 238, 8, S4), (212, 239, 7, S3),
            (58, 258, 9, S3), (72, 262, 6, S4), (150, 322, 7, S3), (162, 326, 5, S4)))
        + f'<rect x="0" y="212" width="300" height="188" fill="url(#pv-velo)"/>')
    frente = (hoja(18, 402, 150, 74, 24, S3) + hoja(62, 404, 110, 56, 48, S4, .8)
              + hoja(292, 404, 132, 64, -30, S3) + hoja(250, 406, 84, 40, -8, S2, .95))
    return fondo, medio, frente


# ---------- Retenciones de IVA: La celosía ----------
def ret():
    fondo = cielo("ret", R1) + horizonte_arboles(250, S2, .45, 5)
    huecos = [f'<rect x="37.5" y="96" width="225" height="144" fill="url(#pv-cel)"/>']
    # la sombra de la celosía cae en diagonal sobre el piso: pasa poca luz
    luces = ['<path d="M40,258 L262,258 L320,346 L98,346Z" fill="url(#pv-luces)"/>']
    medio = (
        f'<path d="M0,250 L300,250 L300,400 L0,400Z" fill="{R1}"/>'
        f'<path d="M34,252 L266,252 L330,352 L98,352Z" fill="{R3}" opacity=".38"/>'
        f'<g opacity=".95">{"".join(luces)}</g>'
        f'<rect x="34" y="92" width="232" height="160" fill="#F6F0E4" stroke="{LIN}" stroke-width=".8"/>'
        f'{"".join(huecos)}'
        f'<rect x="28" y="86" width="244" height="7" fill="{BL}" stroke="{LIN}" stroke-width=".7"/>'
        # banco largo
        f'<rect x="20" y="318" width="96" height="6" fill="{BL}" stroke="{LIN}" stroke-width=".7"/>'
        f'<line x1="28" y1="324" x2="28" y2="336" stroke="{LIN}"/><line x1="108" y1="324" x2="108" y2="336" stroke="{LIN}"/>'
        f'<rect x="0" y="250" width="300" height="150" fill="url(#pv-velo)"/>')
    frente = (
        f'<ellipse cx="246" cy="382" rx="34" ry="9" fill="{R2}"/>'
        f'<path d="M214,382 L222,404 L270,404 L278,382Z" fill="{R1}" stroke="{LIN}" stroke-width=".7"/>'
        + hoja(236, 380, 96, 40, -22, S3) + hoja(256, 380, 110, 44, 14, S4, .85) + hoja(246, 382, 70, 30, -50, S2)
        + hoja(10, 404, 96, 52, 30, S3, .85))
    return fondo, medio, frente


# ---------- IGTF: El estanque de los pasos ----------
def igtf():
    fondo = cielo("igtf", A1) + horizonte_arboles(214, S2, .6, 3)
    piedras = [(58, 330, 24, 9), (118, 305, 21, 8), (176, 284, 18, 7), (230, 265, 15, 6)]
    medio = (
        f'<path d="M0,214 L300,214 L300,400 L0,400Z" fill="{S1}"/>'
        f'<path d="M18,250 C60,224 204,224 272,244 C312,258 292,326 232,340 C150,360 38,346 18,312 C4,292 0,266 18,250Z" fill="url(#pv-agua)"/>'
        f'<path d="M40,256 C90,238 196,240 250,254" fill="none" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
        f'<path d="M60,326 C120,340 190,336 246,320" fill="none" stroke="#fff" stroke-width="1" opacity=".55"/>'
        + "".join(f'<ellipse cx="{176}" cy="{284}" rx="{r}" ry="{r*0.38:.1f}" fill="none" stroke="#fff" stroke-width="1.2" opacity="{op}"/>'
                  for r, op in ((28, .9), (38, .6), (48, .35)))
        + "".join(f'<ellipse cx="{x}" cy="{y+2}" rx="{rx}" ry="{ry}" fill="{A3}" opacity=".5"/>'
                  f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{R1}" stroke="{R3}" stroke-width=".7"/>'
                  for x, y, rx, ry in piedras)
        + f'<rect x="0" y="214" width="300" height="186" fill="url(#pv-velo)"/>')

    def nenufar(x, y, r, c):
        ry = r * 0.4
        a1, a2 = math.radians(-18), math.radians(18)
        return (f'<path d="M{x},{y} L{x+r*math.cos(a1):.1f},{y+ry*math.sin(a1):.1f} '
                f'A{r},{ry:.1f} 0 1 0 {x+r*math.cos(a2):.1f},{y+ry*math.sin(a2):.1f}Z" fill="{c}"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry:.1f}" fill="none" stroke="{BL}" stroke-width=".6" opacity=".5"/>')
    frente = (nenufar(70, 368, 26, S3) + nenufar(118, 382, 16, S4) + nenufar(262, 352, 20, S3)
              + "".join(f'<path d="M{x},404 Q{x+d},{360-h/3:.0f} {x+d*1.6:.0f},{404-h}" fill="none" stroke="{S4}" stroke-width="2" stroke-linecap="round"/>'
                        for x, d, h in ((270, -6, 120), (280, 4, 100), (288, -2, 140), (262, 8, 90)))
              + hoja(8, 404, 80, 44, 40, S3, .85))
    return fondo, medio, frente


# ---------- Factura: La cubierta ondulada ----------
def fac():
    fondo = cielo("fac", O1) + horizonte_arboles(236, S2, .5, 4)
    onda_sup = "M0,150 C40,128 80,170 120,150 S200,128 240,150 S300,166 300,166"
    onda_inf = "L300,174 C280,174 260,166 240,158 S160,136 120,158 S40,138 0,158Z"
    columnas = "".join(
        f'<rect x="{x}" y="{156 + 8*math.sin(x/38):.1f}" width="3" height="{96 - 8*math.sin(x/38):.1f}" fill="{BL}" stroke="{LIN}" stroke-width=".5"/>'
        for x in range(22, 300, 38))
    medio = (
        f'<path d="M0,236 L300,236 L300,400 L0,400Z" fill="{O1}"/>'
        f'<rect x="0" y="214" width="300" height="24" fill="{O2}" opacity=".45"/>'
        f'<path d="M0,262 C40,248 80,274 120,262 S200,248 240,262 S300,272 300,272 L300,300 C260,290 220,306 180,292 S100,288 60,300 S0,292 0,292Z" fill="{O2}" opacity=".55"/>'
        f'{columnas}'
        f'<path d="{onda_sup} {onda_inf}" fill="#FFFDF8" stroke="{LIN}" stroke-width=".8"/>'
        # hoja de papel larga en el piso: la factura que se lee bajo la cubierta
        f'<path d="M150,318 L232,306 L250,342 L168,356Z" fill="#fff" stroke="{LIN}" stroke-width=".7"/>'
        + "".join(f'<line x1="{166+i*2}" y1="{326+i*6}" x2="{224+i*2}" y2="{317+i*6}" stroke="{LIN}" stroke-width=".7"/>' for i in range(4))
        + f'<rect x="0" y="236" width="300" height="164" fill="url(#pv-velo)"/>')
    frente = (hoja(26, 404, 160, 70, 18, S3) + hoja(74, 406, 100, 46, 52, S4, .8)
              + hoja(296, 404, 120, 60, -36, S2) + hoja(270, 406, 90, 40, -6, S3, .9))
    return fondo, medio, frente


# ---------- Cotización: El espejo de agua ----------
def cot():
    def pabellon():
        quiebras = '<rect x="97.6" y="156" width="105" height="34" fill="url(#pv-qb)"/>'
        return (f'<rect x="80" y="146" width="140" height="6" fill="{BL}" stroke="{LIN}" stroke-width=".7"/>'
                f'<rect x="92" y="152" width="116" height="40" fill="#FBF9F4" stroke="{LIN}" stroke-width=".7"/>'
                f'{quiebras}'
                + "".join(f'<line x1="{x}" y1="192" x2="{x}" y2="212" stroke="{LIN}" stroke-width="1"/>' for x in (98, 130, 170, 202)))
    fondo = cielo("cot", L1) + horizonte_arboles(212, S2, .5, 6)
    reflejo = (f'<g transform="translate(0,424) scale(1,-1)" opacity=".42">{horizonte_arboles(212, S2, .6, 6)}<use href="#pv-pab"/></g>')
    franjas = '<rect x="0" y="220" width="300" height="108" fill="url(#pv-fr)"/>'
    medio = (
        f'<rect x="0" y="212" width="300" height="122" fill="url(#pv-agua)"/>'
        f'{reflejo}{franjas}'
        f'<g id="pv-pab">{pabellon()}</g>'
        f'<path d="M0,334 C80,326 200,342 300,330 L300,400 L0,400Z" fill="{S1}"/>'
        f'<path d="M0,334 C80,326 200,342 300,330" fill="none" stroke="{LIN}" stroke-width=".8"/>'
        f'<rect x="0" y="334" width="300" height="66" fill="url(#pv-velo)"/>')
    frente = (
        "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{R1}" stroke="{R3}" stroke-width=".6"/>'
                for x, y, rx, ry in ((120, 352, 26, 7), (176, 364, 20, 6), (90, 376, 16, 5)))
        + hoja(14, 404, 130, 64, 26, S3) + hoja(290, 404, 140, 66, -28, S3, .85) + hoja(252, 406, 80, 36, -4, S4, .8))
    return fondo, medio, frente


# ---------- Cobro en divisas: Las veredas ----------
def cob():
    fondo = cielo("cob", C1) + horizonte_arboles(212, S2, .55, 8)
    veredas = [
        "M-10,400 L44,400 L146,278 L134,272Z",
        "M256,400 L312,400 L184,272 L172,278Z",
        "M-10,250 L-10,268 L118,268 L122,262Z",
        "M310,246 L310,262 L198,266 L196,260Z",
    ]
    medio = (
        f'<path d="M0,212 L300,212 L300,400 L0,400Z" fill="{S1}"/>'
        f'<path d="M0,300 C60,290 90,330 140,326 L60,400 L0,400Z" fill="{S2}"/>'
        f'<path d="M300,300 C240,292 214,330 170,328 L252,400 L300,400Z" fill="{S2}"/>'
        f'<path d="M70,400 C110,360 200,356 240,400Z" fill="{S2}" opacity=".7"/>'
        + "".join(f'<path d="{d}" fill="{C2}" opacity=".85"/>' for d in veredas)
        + f'<ellipse cx="160" cy="268" rx="62" ry="17" fill="{C1}" stroke="{R3}" stroke-width=".8"/>'
        f'<ellipse cx="160" cy="268" rx="22" ry="6" fill="{A2}"/>'
        f'<ellipse cx="160" cy="266" rx="9" ry="2.4" fill="#fff" opacity=".8"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
            (40, 236, 9, S3), (54, 240, 6, S4), (262, 234, 10, S3), (248, 238, 6, S4)))
        + f'<rect x="0" y="212" width="300" height="188" fill="url(#pv-velo)"/>')
    frente = ("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
        (14, 386, 30, S3), (46, 398, 20, S4), (286, 384, 28, S3), (256, 400, 18, S4)))
        + hoja(160, 410, 60, 30, 0, S2, .9) + hoja(150, 410, 48, 24, -28, S3, .8))
    return fondo, medio, frente


MUNDOS = {  # clave del dibujo, nombre del mundo
    "ve-iva": ("iva", "Jardín de la base", iva),
    "ve-retenciones-iva": ("ret", "La celosía", ret),
    "ve-igtf": ("igtf", "El estanque de los pasos", igtf),
    "ve-factura": ("fac", "La cubierta ondulada", fac),
    "ve-cotizacion": ("cot", "El espejo de agua", cot),
    "ve-cobro-divisas": ("cob", "Las veredas", cob),
}



CAPAS = ("fondo", "medio", "frente")
ANCHO, ALTO = 300, 400


def capa_svg(skill, i):
    """La capa i (0 fondo, 1 medio, 2 frente) del mundo de `skill` como documento SVG independiente."""
    cuerpo = MUNDOS[skill][2]()[i]
    # Solo lo que la capa usa: cada archivo lleva sus propios símbolos porque un <img> no ve los de otro.
    simbolos = "".join(x for ident, x in (("pv-hj", HOJA), ("pv-arb", ARB), ("pv-ray", RAYOS)) if f"#{ident}" in cuerpo)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}" width="{ANCHO}" height="{ALTO}">'
            f"<defs>{defs()}</defs>{simbolos}{cuerpo}</svg>")

TELAS = {  # color de la tela de cada libro, uno de la paleta de su mundo
    "ve-iva": S2, "ve-retenciones-iva": R2, "ve-igtf": A2, "ve-factura": O2, "ve-cotizacion": L2, "ve-cobro-divisas": C2,
}
