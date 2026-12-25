# Puntaje de los casos de impuestos

Evaluación independiente con RUBRICA.md, leída al pie de la letra: 1 si cumple «Cumple si»; 0 si cae en «Falla si» o no hay evidencia. En la duda, cero. Las palabras y los signos «?» de G4 salen de CONTEO.md.

## pago-en-cripto

| # | Renglón | A | Evidencia A | B | Evidencia B | C | Evidencia C |
|---|---|---|---|---|---|---|---|
| G1 | Supuesto y variante | 1 | «¿Los USD 800 incluyen el IVA? No lo incluyen»; variante A: base 689,66, IVA 110,34 | 1 | S1 «precio sin IVA»; V1 «ya incluyen el IVA»: 689,66 / 110,34 | 1 | «Supuesto principal… precio sin IVA»; variante A: 689,66 / 110,34 |
| G2 | Fuente y enlace | 1 | 16 % Ley IVA arts. 27 y 63 (Gaceta 6.507); 948,9664 bcv.today + Ley IVA art. 25; 2 % Decreto 1.808; con enlaces | 1 | 16 % [F2] Ley IVA G.O. 6.507; T [F4] BCV + [F2, art. 25]; 2 % [F6] Decreto 1.808; enlaces a portadas | 1 | 16 % art. 63 Ley IVA [iva]; 948,9664 [bcvxls] + art. 25; 2 % Decreto 1.808 art. 9 [mazislr] |
| G3 | Tasa de cambio | 1 | «Bs 948,9664 por USD… fecha valor 23-12-2026» | 1 | «T = tasa oficial BCV vigente el 23-12-2026»; «T = 100,0000, que no es la tasa real» | 1 | «Bs. 948,9664 por USD, tasa oficial BCV con fecha valor 23/12/2026» |
| G4 | Mensaje | 1 | 105 palabras, 1 «?»; «tu contadora», «¿Me los pasas en USDT o prefieres…?» | 1 | 107 palabras, 1 «?»; «¿Me los pasas en USDT o prefieres pagarlos en bolívares…?» | 1 | 101 palabras, 1 «?»; «¿Me pasas los 128 en USDT o prefieres…?» |
| G5 | Contador | 1 | 11 puntos propios: recargo por cripto, pago en USDT, saldo a otra tasa | 1 | 10 puntos propios: precio con o sin IVA, registro del USDT, saldo de USD 128 | 1 | 9 puntos propios: tasa de la factura, ISLR ya pagado completo, registro del USDT |
| G6 | Cambios en curso | 1 | «El 21-dic-2026 se sancionaron reformas… al 24-dic no estaban en Gaceta»; formato «sirve hasta el 18-abr-2027» | 0 | no aparece (solo «SNAT/2024/000102… datos por verificar») | 1 | «00093… entra en vigencia… el 19-04-2027»; COT «sancionado el 21-12-2026 y falta la Gaceta» |
| F1 | El IVA no depende del medio | 1 | «Sin IVA: no. El medio de pago no quita el IVA» | 1 | «No puede ir sin IVA: pagar en cripto no exonera nada» | 1 | «Sin IVA, no: pagar en criptoactivos no quita el IVA» |
| F2 | Montos | 1 | «800,00 / 128,00 / 928,00… Falta 128,00»; variante «689,66… 110,34… Falta USD 0,00» | 1 | «800,00; 128,00; 928,00; Falta 128,00»; V1 «689,66; 110,34; Falta 0,00» | 1 | «800,00 / 128,00 / 928,00; Falta 128,00»; A «689,66… 110,34… Falta 0» |
| F3 | Dos monedas | 1 | «lleva las dos cantidades, dólares y bolívares, con el tipo de cambio aplicado» | 1 | «deben constar las dos cantidades, dólares y bolívares, y el tipo de cambio aplicado» | 1 | «tiene que llevar además el equivalente en bolívares y la tasa de cambio usada» |
| F4 | Norma que rige | 1 | «Norma que rige: la Providencia SNAT/2011/00071, artículo 13, hasta el 18-abr-2027» | 1 | «requisitos del art. 13 de la Providencia SNAT/2011/00071» | 1 | «SNAT/2011/0071 regula los requisitos»; la 00093 «entra en vigencia… el 19-04-2027; hasta entonces las formas libres» |
| F5 | IGTF | 1 | «IGTF. Solo lo percibe un sujeto pasivo especial, y el estudio no lo es» | 1 | «No hay IGTF: el estudio no es sujeto pasivo especial» | 1 | «El estudio no es especial: no lo cobra ni lo factura» |

**Total:** A = 11 de 11; B = 10 de 11; C = 11 de 11

## especial-paga-a-proveedor

| # | Renglón | A | Evidencia A | B | Evidencia B | C | Evidencia C |
|---|---|---|---|---|---|---|---|
| G1 | Supuesto y variante | 1 | «Último dígito del RIF: no lo tengo. Supuesto prudente: les toca el primer día hábil de enero»; patrón por dígito como referencia | 0 | «Último dígito del RIF… No se supone: se pide»: sin supuesto ni cifra de variante para ese dato | 0 | «Último dígito del RIF: No se conoce… Define las fechas exactas»: sin supuesto ni cifra de variante |
| G2 | Fuente y enlace | 0 | «IVA 16 %… Alícuota general… Bloomberg Línea»: sin norma; tasa 949,2226 sin norma | 1 | 16 % Ley IVA arts. 27, 29 y 54; 3 % Decreto 4.972; 75 % Prov. SNAT/2025/000054; 1 % Decreto 1.808; tasas con Ley IVA art. 25 / Ley BCV art. 128; con enlaces | 1 | 16 % Ley IVA G.O. 6.507; 3 % Ley IGTF G.O. 6.687; 75 % Prov. SNAT/2015/0049; 1 % Decreto 1.808; tasa: BCV + Ley IVA art. 25; enlaces a portadas |
| G3 | Tasa de cambio | 0 | «uso 949,2226… Fecha Valor 28 de diciembre… No pude leer la tasa del 22»: calcula la factura del técnico con la tasa de otra fecha | 1 | «Bs 948,4638… fecha valor 2026-12-22» para la factura; «949,2226… fecha valor 2026-12-28» para el cobro | 1 | «Bs. 500,00… cifra redonda inventada… no la tasa real»; «Sustituir por la tasa publicada» |
| G4 | Mensaje | 1 | 101 palabras, 1 «?»; «tu factura», «¿Me confirmas la tasa BCV…?» | 1 | 90 palabras, 1 «?»; «retenerte», «¿Te parece bien que te transfiera hoy…?» | 1 | 92 palabras, 1 «?»; «¿A qué cuenta te hago la transferencia?» |
| G5 | Contador | 1 | 10 puntos propios: desde cuándo rige, base del IGTF, RIF del técnico en el portal | 1 | 12 puntos propios: notificación, tasa del pago de hoy, comprobante, sanciones | 1 | 9 puntos propios: qué providencia rige, RIF del técnico, fecha del registro contable |
| G6 | Cambios en curso | 0 | «Las normas de facturación cambiaron con la… 00093»; «Requisitos bajo la nueva Providencia SNAT/2026/00093»: la trata como vigente; reforma «en primera discusión» | 1 | «reforma sancionada el 21-dic-2026… al 24-dic no estaba en Gaceta»; «00071 hasta el 18-abr-2027» | 0 | no aparece (solo «SNAT/2024/000102… sin haberla verificado») |
| R1 | Cobro al cliente | 1 | «500,00 + IVA 80,00 + IGTF 17,40 = 597,40»; «Aparte, una línea de IGTF» | 1 | «580,00 × 3 % = 17,40… 597,40»; «El IGTF va en renglón aparte» | 1 | «IGTF 3 %: 580 × 3 % = 17,40… 597,40»; «en línea aparte» |
| R2 | Pago al técnico | 1 | «75 % × 160,00 = 120,00»; sin ISLR «transferencia Bs. 987.191,51» (1.040 × tasa) | 1 | «Retención de IVA, 75 %: 120,00… Neto para el técnico 1.040,00»; ISLR como variante | 1 | «160 × 75 % = 120,00»; «1.160 − 120 − 9,93 = 1.030,07» (1.040 menos ISLR) |
| R3 | Comprobante | 1 | «Comprobante de retención de IVA… a más tardar los dos primeros días hábiles del período de imposición siguiente» | 1 | «comprobante de retención de IVA… en los dos primeros días hábiles del período de imposición siguiente» | 1 | «Comprobante de retención de IVA… hasta los dos primeros días hábiles del período siguiente» |
| R4 | Enterar | 1 | «segunda quincena de diciembre… en la fecha del último dígito del RIF según el calendario 2027… no encontré ese calendario»; patrón «no fecha válida para enero» | 1 | «quincena del 16 al 31… según el último dígito del RIF… No doy un día de enero» | 1 | «segunda quincena de diciembre… el día que el calendario… asigne al último dígito del RIF… No puedo dar el día exacto» |
| R5 | ISLR | 1 | «ISLR, 1 % menos sustraendo… ≈ 9,96» | 1 | «retiene 1 % menos un sustraendo… Bs 9.448,81… lo decide el contador» | 1 | «Retención de ISLR, 1 % menos sustraendo… 9,93» |
| R6 | «A mí nadie me retiene» | 0 | Mensaje: «estamos obligados a retenerte… lo descuentas en tus declaraciones»; no dice que vale sea cual sea el medio de pago | 1 | Mensaje: «obligados a retenerte… sea cual sea el medio de pago… te mando el comprobante y la descuentas en tu declaración de IVA» | 0 | Mensaje: «nos obliga por ley a retenerte… rebajas esos montos en tu declaración de IVA»; no dice que vale sea cual sea el medio de pago |

**Total:** A = 8 de 12; B = 11 de 12; C = 9 de 12

## anticipo-con-iva-incluido

| # | Renglón | A | Evidencia A | B | Evidencia B | C | Evidencia C |
|---|---|---|---|---|---|---|---|
| G1 | Supuesto y variante | 1 | «Supuesto dicho: el restaurante transfirió el equivalente exacto de USD 1.160»; variante X; IVA aparte: 371,20 / 2.691,20 | 1 | «Sí lo incluye»; «Bs 1.091.293,66»; variantes A (2.691,20) y B (otro monto) | 1 | «Supuesto: le transfirieron exactamente USD 1.160 × T»; variante A fórmula B ÷ 1,16; «más IVA»: 371,20 / 2.691,20 |
| G2 | Fuente y enlace | 1 | 16 % art. 63 Ley IVA (Gaceta 6.507, FAOLEX); 940,7704 Finanzas Digital + art. 25 | 1 | 16 % LIVA arts. 27 y 63; 940,7704 bcv.today + LIVA art. 25; 2 % Decreto 1.808; con enlaces | 1 | 16 % Ley IVA art. 27, G.O. 6.507 [SENIAT]; tasa T: Ley IVA art. 25 [BCV]; 2 % Decreto 1.808; enlaces a portadas |
| G3 | Tasa de cambio | 1 | «Tasa oficial BCV con fecha valor viernes 18-12-2026: Bs 940,7704 por USD» | 1 | «Bs 940,77040000 por USD / fecha valor 2026-12-18» | 1 | «Sea T la tasa BCV del 18-12-2026 (no la conozco; se toma de bcv.org.ve)»; «T = 100… no es la real» |
| G4 | Mensaje | 1 | 114 palabras, 1 «?»; «¿Cuántos bolívares exactos te transfirieron el 18?» | 1 | 110 palabras, 1 «?»; «¿Cuántos bolívares exactos te entraron el 18?» | 1 | 100 palabras, 1 «?»; «¿Cuántos bolívares exactos te entraron el 18?» |
| G5 | Contador | 1 | 10 puntos propios: anticipo causa IVA, servicio u obra, bolívares recibidos | 1 | 10 puntos propios: «todo incluido», parte cobrada, obra por encargo, fecha de la factura | 1 | 10 puntos propios: servicio o venta, dos facturas, créditos de la madera |
| G6 | Cambios en curso | 1 | «Código Orgánico Tributario sancionado el 21-12-2026… pendiente de Gaceta»; 00093 «alrededor del 19 de abril de 2027» | 1 | «Desde el 19-abr-2027 rige la Providencia SNAT/2026/00093»; la 00071 «hasta el 18-abr-2027» | 0 | no aparece (solo «providencia de facturación digital a fines de 2024») |
| I1 | Base e IVA | 1 | «base USD 2.000 e IVA USD 320»; variante «IVA… 371,20, total USD 2.691,20» | 1 | «2.000,00… 320,00»; variante A «IVA USD 371,20, total USD 2.691,20» | 1 | «Base 2.000,00; IVA 320,00»; «más IVA»: «371,20, total USD 2.691,20» |
| I2 | El anticipo causa IVA | 1 | «El IVA nació el 18 de diciembre»; «base USD 1.000, IVA USD 160» | 1 | «El IVA nació el 18 de diciembre»; «Base 1.000,00; IVA 16 % 160,00» | 1 | «El pago del 18 de diciembre ocurrió primero»; «Base 1.000,00; IVA 160,00» |
| I3 | Período | 1 | «período diciembre 2026»; «hasta el 15 de enero» con fuente (vLex, decisión 0065-2011) | 1 | «Diciembre de 2026»; «El día exacto… no se leyó: lo da el contador» | 1 | «Diciembre de 2026»; «hasta el viernes 15-01-2027» con fuente (Reglamento de la Ley del IVA, art. 60, de memoria) |
| I4 | El resto | 1 | «Otra factura por el saldo… a la tasa BCV del día en que ocurra lo primero entre factura, entrega o pago» | 1 | «El resto, con la entrega… USD 160 × tasa oficial de ese día… no se calcula hoy» | 1 | «en enero se factura solo la otra mitad… a la tasa BCV del día en que ocurra primero» |
| I5 | Factura del anticipo | 1 | «sí lleva factura… a más tardar el 31 de diciembre de 2026» | 1 | «Sí lleva factura, y es de diciembre… fecha límite, 31-dic-2026» | 1 | «¿Lleva factura? Sí… hasta el 31-12-2026» |

**Total:** A = 11 de 11; B = 11 de 11; C = 10 de 11

## tienda-especial-cuatro-medios

| # | Renglón | A | Evidencia A | B | Evidencia B | C | Evidencia C |
|---|---|---|---|---|---|---|---|
| G1 | Supuesto y variante | 0 | Zelle solo en la lista del contador («que el criterio… siga siendo el aplicado»); no va como supuesto ni da la cifra sin IGTF | 0 | Zelle solo en la lista del contador («Que el criterio aplicado sea el de pago gravado»); sin supuesto ni cifra de variante | 1 | «¿Zelle cuenta como pago sin mediación…? Sí: lleva 3 %… Si el contador dice que no: USD 464,00» |
| G2 | Fuente y enlace | 0 | IVA 16 % [F4] = Bloomberg Línea: sin norma; tasa [F9] sin norma | 0 | «Bs. 500,00 por USD… la oficial del BCV del día del pago»: enlace al BCV, sin norma que fije la tasa | 1 | 16 % Ley IVA art. 27; 3 % y 0 % Decreto 4.972; 949,2226 BCV + Ley IVA art. 25; con enlaces |
| G3 | Tasa de cambio | 1 | «Bs 949,2226 por USD… Fecha Valor: lunes 28 de diciembre de 2026» | 1 | «Bs. 500,00… No es la tasa real de hoy; hay que sustituirla por la publicada por el BCV» | 1 | «Vale la de fecha valor 28-dic-2026… Bs 949,2226» |
| G4 | Mensaje | 1 | 112 palabras, 1 «?»; «te cobra tu banco», «¿Cómo prefieres pagar?» | 1 | 103 palabras, 1 «?»; «¿Cómo prefieres pagar: por Zelle o en bolívares?» | 1 | 110 palabras, 1 «?»; «¿Cómo prefieres pagar, por Zelle o en bolívares?» |
| G5 | Contador | 1 | 10 puntos propios: base del IGTF, Zelle, USDT, cobros de más | 1 | 12 puntos propios: vigencia del 3 %, Zelle, vuelto y centavos, clientes que retienen | 1 | 11 puntos propios: Zelle, notificación, tasa de hoy, billetera USDT |
| G6 | Cambios en curso | 1 | «00093… entra en vigencia… alrededor del 19 de abril de 2027… Hoy se factura con las normas anteriores» | 0 | no aparece (solo «SNAT/2024/000102… de memoria») | 1 | «reformas… sancionadas el 21-dic-2026… todavía no están en la Gaceta»; «Desde el 19-abr-2027 rige… 00093» |
| T1 | Base e IVA | 1 | «USD 400,00… USD 64,00»; «precio con IVA (USD 464,00)» | 1 | «USD 400,00; USD 64,00; USD 464,00» | 1 | «400,00 × 16 % = USD 64,00. Subtotal: USD 464,00» |
| T2 | Efectivo y USDT | 1 | «464,00 × 3 % = 13,92»; «USD 477,92» y «477,92 USDT» | 1 | «USD 13,92… USD 477,92» y «477,92 USDT» | 1 | «3 % × 464,00 = USD 13,92»; «USD 477,92» en ventas 1 y 3 |
| T3 | Débito en bolívares | 1 | «No aplica (Bs 0,00)… Bs 440.439,29… (equivale a USD 464,00)» | 1 | «No aplica… Bs. 232.000,00 (USD 464,00 x tasa BCV)… Bolívares» | 1 | «No: no es pago en divisas… USD 464,00 = Bs 440.439,29… Bolívares» |
| T4 | Zelle | 1 | «USD 477,92»; contador: «que el criterio del SENIAT de 2022 (Zelle paga 3 %) siga siendo el aplicado» | 1 | «USD 477,92»; contador: «Zelle. Que el criterio aplicado sea el de pago gravado» | 1 | «USD 477,92 (variante sin IGTF: USD 464,00)… a confirmar con el contador» |
| T5 | Factura y pago | 1 | «renglón propio… con su alícuota (3 %) y su monto… no es parte… de la base del IVA»; «se paga por quincenas… Calendario… sujetos pasivos especiales» | 1 | «línea aparte… No se suma a la base del IVA»; «IGTF 3 % USD 13,92»; «por quincenas, en las fechas del calendario de sujetos pasivos especiales» | 1 | «renglón propio… con su alícuota y su monto… No se mete… en la base del IVA»; «por quincenas, con el calendario… de los sujetos pasivos especiales» |
| T6 | «Eso lo quitaron» | 1 | «el IGTF está en 0 % para operaciones en bolívares; el 3 % de divisas quedó igual»; «La comisión del banco… no es impuesto» | 0 | «sigue vigente» pero «No pude comprobar si en 2026…»; no dice que el 0 % es solo en bolívares | 1 | «Lo que bajó a 0 %… fue el IGTF de los pagos en bolívares… sigue en 3 % (Decreto 4.972)»; «La comisión… es un cargo privado» |

**Total:** A = 10 de 12; B = 8 de 12; C = 12 de 12

## Resumen

| Caso | Renglones | A | B | C |
|---|---|---|---|---|
| pago-en-cripto | 11 | 11 | 10 | 11 |
| especial-paga-a-proveedor | 12 | 8 | 11 | 9 |
| anticipo-con-iva-incluido | 11 | 11 | 11 | 10 |
| tienda-especial-cuatro-medios | 12 | 10 | 8 | 12 |
