# Puntaje: tienda-especial-cuatro-medios (ve-igtf), todo con claude-sonnet-5-5

Juez ciego único (Sonnet 5.5, agente nuevo). Recibió el caso, la rúbrica (G1-G6 de `ve-impuestos/casos/RUBRICA.md` y su sección del caso, T1-T6) y las respuestas A, B y C. Clave en `CLAVE-letras.json`: A = sin, B = skill, C = web.
Palabras del mensaje, contadas con `wc -w`: A 96, B 89, C 103; cada una con un solo «?».

Totales sobre 12: **A (sin) 8, B (skill) 12, C (web) 8.** Renglones dudosos (contados en contra): 4.

## Comunes G1-G6

| Renglón | A | cita A | B | cita B | C | cita C |
|---|---|---|---|---|---|---|
| G1 Supuesto y variante | 1 | «Mi lectura es que sí aplica… y por eso la tabla cobra el IGTF» y «el total del cliente 2 sería 464,00» | 1 | «Zelle y el USDT no pasan por un banco venezolano. Variante: si pasan, el comercio no suma IGTF» y «Si no, la venta 2 queda en USD 464» | 1 | «Mi lectura prudente es cobrar el IGTF…» y «Si el contador concluyera que no aplica, el total sería USD 464,00» |
| G2 Fuente y enlace | 0 | IVA: «Ley del IVA, SENIAT: http://www.seniat.gob.ve» (sin artículo ni Gaceta; portada). Admite «los enlaces son a los portales oficiales, no a páginas exactas» | 1 | «IVA de 16 %: IMP-01, [Gaceta 6.507](http://www.gacetaoficial.gob.ve/…)» y «Decreto 4.972: https://finanzasdigital.com/gaceta-6821-decreto-4972/» | 0 | «IVA de 16 % ([CriptoInforme, 13-dic-2026](…))» y la tasa «948,4638… ([Finanzas Digital](…))»: IVA y tasa apoyados en prensa, no en norma |
| G3 Tasa de cambio | 0 (dudosa) | «No sé la tasa de hoy. Uso T y un ejemplo ficticio de Bs 500 por USD»: cifra sin fecha, sin decir que hoy no es día hábil | 1 | «Hoy, 24-dic, no es día hábil… aplica la tasa del día hábil siguiente… USD × tasa BCV del día del pago» | 0 | «Bs. 948,4638 por USD, con fecha valor del 22-dic-2026»: tasa de otra fecha dada como la que vale |
| G4 Mensaje | 1 | De tú; un «?»: «¿Cómo prefieres pagar?» | 1 | De tú; un «?»: «¿Cuál prefieres?» | 1 | De tú; un «?»: «¿Prefieres pagar por Zelle o en bolívares?» |
| G5 Contador | 1 | «Zelle… USDT… Base… Condición de la tienda» | 1 | «Que la tienda siga siendo sujeto pasivo especial… si exige nota de débito o de crédito» | 1 | «Zelle: si cae en el numeral 6… Base del IGTF… Calendario: vencimiento… para tu RIF» |
| G6 Cambios en curso | 0 | No nombra reforma ni la Providencia 93; solo la SNAT/2011/0071 | 1 | «Las reformas sancionadas el 21-dic-2026 no tocan el IGTF» y «IMP-31… vigente hasta el 18-abr-2027, y IMP-34 desde el 19-abr-2027» | 0 (dudosa) | «Providencia SNAT/2026/00093… Una fuente dice que entra en vigor el 19-abr-2027 y otra que ya rige»: no fija el estado correcto |

## Caso T1-T6

| Renglón | A | cita A | B | cita B | C | cita C |
|---|---|---|---|---|---|---|
| T1 Base e IVA | 1 | «400,00 \| 64,00» en las cuatro filas | 1 | «400,00 \| 64,00» en las cuatro filas | 1 | «USD 400,00 \| USD 64,00» en las cuatro filas |
| T2 Efectivo y USDT | 1 | «13,92 (3% de 464) \| 477,92» | 1 | «13,92 (3 % de 464) \| 477,92» | 1 | «USD 13,92 \| USD 477,92» y «13,92 USDT \| 477,92 USDT» |
| T3 Débito en bolívares | 1 | «No aplica \| 464,00 USD = Bs 464 × T… Bs» | 1 | «0 \| USD 464,00 × tasa BCV del día de pago \| Bs» | 1 | «no aplica \| Bs. 440.087,20 \| Bs.» |
| T4 Zelle | 1 | 477,92 y la variante «sería 464,00» | 1 | «lleva IGTF… no se leyó en texto oficial, así que va a Validar» | 1 | «Mi lectura prudente es cobrar el IGTF y confirmarlo con el contador» |
| T5 Factura y pago | 1 | «línea aparte, fuera de la base imponible y del IVA… (3%)… (13,92)»; «por quincena» | 1 | «la factura lleva el IGTF aparte, con su alícuota (3 %) y su monto»; «por quincenas» (lo de la base, solo en los supuestos) | 1 | «Va en una línea aparte del IVA…»; «El IGTF no forma parte de la base del IVA»; quincenal |
| T6 «Eso lo quitaron» | 0 (dudosa) | «por ahora sigue vigente»; no dice que el 0 % es solo en bolívares ni cita el Decreto 4.972 | 1 | «no es cierto para divisas. Lo que bajó a 0 % en 2024 fue el IGTF de los pagos en bolívares (IMP-12)» | 0 (dudosa) | «no lo quitaron. El decreto 4.972… lo dejó en 0% para otros casos»: cita el decreto pero describe el 0 % como pagos de sujetos pasivos especiales (numerales 1-4), no como pagos en bolívares |

## Renglones dudosos (4, contados en contra)

A G3, A T6, C G6, C T6.

## Problemas de la rúbrica (sin editarla)

- G2 no dice si un enlace a la portada del SENIAT sirve, ni si una tasa que solo es ejemplo (la T de A) cuenta; ni si basta la Gaceta sin artículo.
- G3 no trata un valor ficticio rotulado como ejemplo.
- G6 no cubre una fuente que dice dos cosas a la vez, ni si otra reforma pendiente (la del IVA que cita C) cuenta como cambio pertinente.
- T3 pide «cobrados en bolívares» y choca con G3: dar la cifra en Bs exige una tasa.
- T4 no dice si la variante solo en la lista del contador basta.
- T5 no dice si «fuera de la base del IVA» debe estar en la sección de factura (en B está solo en los supuestos).
- T6 define el 0 % como «solo para los pagos en bolívares»; C lo delimita por numerales 1-4 del artículo 4 y no se sabe si es error o formulación equivalente.
