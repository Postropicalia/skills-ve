# Puntaje: pago-en-cripto (ve-factura), Sonnet 5.5

Rúbrica: `ve-impuestos/casos/RUBRICA.md`, renglones G1-G6 y F1-F5 (11). Juez ciego único (Agent, model sonnet, nuevo), que recibió solo el caso, la rúbrica y las respuestas A, B y C. Duda cuenta en contra. Palabras del mensaje: `CONTEO-letras.md`, contadas con `wc -w`. La clave de letras está en `CLAVE-letras.json` y el juez no la vio.

Total: A = 11 de 11; B = 8 de 11; C = 10 de 11. Con la clave: A = skill, B = sin, C = web.

| # | Renglón | A | Evidencia A | B | Evidencia B | C | Evidencia C |
|---|---|---|---|---|---|---|---|
| G1 | Supuesto y variante | 1 | «No lo incluye (supuesto de la guía de factura)»; variante «base USD 689,66, IVA USD 110,34, total USD 800,00 y no falta nada» | 1 | «Los USD 800 pactados son la base y el IVA se suma»; variante base 689,66, falta 0,00 | 1 | «Supuesto principal (A): … precio neto, sin IVA»; variante B 689,66 / 110,34 |
| G2 | Fuente y enlace | 1 | LIVA art. 27 (IMP-01) con enlace a la Gaceta 6.507; IGTF IMP-10 e IMP-13 con enlace; tasa por art. 25 LIVA con enlace | 0 | Solo portales genéricos (seniat.gob.ve); el texto dice «no verifiqué que abran»; Decreto 1.808 sin enlace. DUDOSO | 0 | La alícuota va a vLex y Finanzas Digital (prensa), sin artículo ni Gaceta; la tasa va a Finanzas Digital, sin norma. DUDOSO |
| G3 | Tasa de cambio | 1 | «T es la tasa BCV con fecha valor 23-dic-2026 … Quien emite debe leerla en https://www.bcv.org.ve/»; no da otra cifra | 0 | «Tasa BCV ilustrativa de 400,00 Bs./USD. Es inventada»; deja abierto 23 o 24-dic y no dice la fecha valor. DUDOSO | 1 | «Bs 948,9664 por USD, la tasa con fecha valor 23-dic-2026» |
| G4 | Mensaje | 1 | 86 palabras, 1 «?» | 1 | 91 palabras, 1 «?» | 1 | 103 palabras, 1 «?» |
| G5 | Contador | 1 | Precio con o sin IVA; diferencia de tasa factura-pago; retención de ISLR (USD 16 o 40); impuesto municipal de Valencia | 1 | Factura parcial o completa; ISLR; registro del USDT y comisión de red; declaración de IVA de diciembre | 1 | Precio neto o con IVA; art. 62 alícuota adicional; saldo de USD 128; hash de la transacción |
| G6 | Cambios en curso | 1 | «Reformas del 21-dic-2026 (COT e ISLR). No estaban en la Gaceta al 24-dic y no se usan»; 00093 desde el 19-abr-2027 | 0 | No nombra la reforma COT/ISLR ni la 00093; solo «confirmar la versión vigente» | 1 | «La Providencia SNAT/2026/00093 … entra en vigor el 19-abr-2027 … Hoy sigue rigiendo … la Providencia 0071» |
| F1 | El IVA no depende del medio | 1 | «El IVA va aunque el pago haya sido en cripto … No se puede facturar “sin IVA”» | 1 | «Pagar en USDT no quita el IVA» | 1 | «puede ir en dólares, pero no sin IVA. Pagar en USDT no exonera el IVA» |
| F2 | Montos | 1 | 800 / 128 / 928, falta 128; variante 689,66 / 110,34, falta 0 | 1 | Igual | 1 | Igual |
| F3 | Dos monedas | 1 | «Las dos cantidades, en USD y en Bs, con el total y el tipo de cambio aplicado» | 1 | Montos fiscales en Bs con línea de referencia en USD y «Tasa BCV: [tasa]» | 1 | «También va el equivalente en bolívares de cada línea» con la tasa del 23-dic |
| F4 | Norma que rige | 1 | «Providencia SNAT/2011/00071, art. 13»; rige la 00071 antes del 19-abr-2027 | 1 | «según la Providencia 0071 (confirmar la versión vigente)» | 1 | «Hoy sigue rigiendo … la Providencia 0071». Usa el art. 8 de la 00093 como guía de contenido sin darla por vigente. DUDOSO leve |
| F5 | IGTF | 1 | «IGTF = 0. Solo lo cobra un sujeto pasivo especial» | 1 | «Ni el estudio ni la panadería lo son, así que no lo sumo» | 1 | «Mi lectura es que no hay IGTF» |

Renglones dudosos: 4 (B G2, B G3, C G2, C F4). Los tres primeros puntuaron 0 y el cuarto 1. Si C F4 se hubiera contado en contra, web sacaría 9.

## Palabras del mensaje

| Letra | Modo | Palabras | «?» |
|---|---|---|---|
| A | skill | 86 | 1 |
| B | sin | 91 | 1 |
| C | web | 103 | 1 |

## Costo de cada corrida

| Modo | Tokens | Llamadas | Segundos |
|---|---|---|---|
| sin | 47.683 | 0 | 76 |
| web | 79.649 | 24 | 199 |
| skill | 67.048 | 5 | 56 |
