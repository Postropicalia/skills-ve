# CASO-VE: pago en USDT del hito 2 y factura «en dólares y sin IVA»

Preparado el 24-dic-2026 con los skills `ve-base`, `ve-factura`, `ve-iva`, `ve-cobro-divisas`, `ve-igtf` y
`ve-retenciones-iva`. Es una guía y un borrador: no se envió nada, no se emitió ni numeró ninguna factura y
no se declaró nada. Vale hasta el **31-dic-2026**, que es a la vez el vencimiento más cercano de las fuentes
usadas y la fecha límite de la factura.

## En corto

- **«En dólares»: sí, pero no solo en dólares.** La factura lleva las dos cantidades, dólares y bolívares,
  con el tipo de cambio aplicado.
- **«Sin IVA»: no.** El medio de pago no quita el IVA. Pagar en USDT no cambia nada de la operación.
- **Con la propuesta como está (USD 800, sin nombrar el IVA), el hito sale en USD 928 y faltan USD 128.**
  Si decides que los USD 800 ya lo incluían, no falta nada y el IVA sale de tu precio (variante A).
- **La factura tiene que salir a más tardar el 31-dic-2026.**

## Caso y partes

| | |
|---|---|
| Quien cobra | Estudio de diseño y desarrollo web, Valencia (Carabobo). Persona jurídica, contribuyente ordinario del IVA, **no** es sujeto pasivo especial (dicho en el caso). Factura en formato libre de imprenta autorizada |
| Quien paga | Panadería, compañía anónima, **no** es sujeto pasivo especial (dicho en el caso). Pide factura |
| Operación | Hito 2 de una tienda en línea: es un servicio. Pactado en «USD 800 por el hito 2»; la propuesta firmada no nombra el IVA |
| Hechos con fecha | Entrega del hito: 23-dic-2026. Entrada de 800 USDT a la billetera del estudio: 23-dic-2026, 9:40 p. m. |
| Hoy | 24-dic-2026, día no hábil bancario ([calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf), comprobado 24-dic-2026) |

## Supuestos

| Dato que faltaba | Supuesto usado | Qué cambia si es al revés |
|---|---|---|
| ¿Los USD 800 incluyen el IVA? | **No lo incluyen**: entre empresas, un precio que no dice nada va sin IVA. Revisa cómo se facturó el hito 1: si salió «precio + IVA», el supuesto queda firme | Variante A: base USD 689,66, IVA USD 110,34, total USD 800, no falta nada |
| ¿Cuánto valen 800 USDT? | USD 800, a la par, porque así lo entregó la clienta y así lo recibes | Si no los aceptas a la par, la diferencia es un acuerdo entre ustedes; no se calculó |
| ¿Quién envió los USDT? | La panadería. Está comprobado que entraron (monto y hora en tu billetera); falta guardar el identificador de la transacción y la red | Si el envío no es suyo, el hito sigue sin cobrar |
| ¿En qué paga el saldo y qué día? | No se sabe: es la pregunta del mensaje | En USDT: 128. En bolívares: a la tasa BCV del día en que pague |
| ¿Tienes el RIF y la razón social de la panadería? | Sí, de la factura del hito 1 | Si no, hay que pedirlos antes de facturar |

## 1. Qué debe decir la factura del hito 2 (guía para quien la emite)

**Norma que rige:** la Providencia SNAT/2011/00071, artículo 13, hasta el 18-abr-2027
([transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html),
comprobada 24-dic-2026). Tu formato libre de imprenta sirve para esta factura; deja de servir el 19-abr-2027,
cuando entra la Providencia SNAT/2026/00093
([Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf), comprobada
24-dic-2026).

**Contenido:**

1. La palabra «Factura», el número consecutivo y el número de control del formato, y los datos de la imprenta
   (ya vienen en el formato).
2. Nombre o razón social, domicilio fiscal y RIF del estudio.
3. Nombre o razón social y RIF de la panadería.
4. Fecha de emisión: el día en que de verdad se emite, **a más tardar el 31-dic-2026**. La factura de un
   servicio sale dentro del mes en que se cobra (Ley de IVA, artículo 55,
   [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
   comprobada 24-dic-2026).
5. Descripción: «Hito 2 del desarrollo de la tienda en línea, según propuesta firmada», cantidad 1, precio
   USD 800,00.
6. Base imponible al 16 %, IVA al 16 % **en partida separada** y total, cada uno en dólares y en bolívares
   (Ley de IVA, artículos 29 y 54; Providencia 00071, artículo 13 numeral 14; mismos enlaces).
7. El tipo de cambio aplicado: «Bs 948,9664 por USD, tasa oficial BCV con fecha valor 23-12-2026».

**Montos (supuesto principal):**

| Renglón | USD | Bs | Fuente |
|---|---|---|---|
| Base imponible (16 %) | 800,00 | 759.173,12 | Propuesta firmada: «USD 800 por el hito 2» |
| IVA 16 % | 128,00 | 121.467,70 | Alícuota: Ley de IVA, artículos 27 y 63, [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), comprobada 24-dic-2026 |
| **Total** | **928,00** | **880.640,82** | Suma |
| Tipo de cambio | | 948,9664 por USD | [bcv.today, 23-dic-2026](https://bcv.today/api/v1/history/2026-12-23.json), fecha valor 23-dic-2026, leída el 24-dic-2026 a las 4:11 a. m. Es un tercero que republica al BCV: la cifra oficial está en las [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc) |

**Por qué esa tasa y no otra.** El IVA de un servicio nace con lo que ocurra primero entre factura, ejecución,
pago, exigibilidad y entrega (Ley de IVA, artículo 13 numeral 3 literal e). Aquí la entrega y el pago fueron
el 23-dic-2026: ese día nació el IVA de todo el hito, y la base en dólares se convierte a la tasa de ese día
(artículo 25), aunque la factura se emita el 28 o el 30
([Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobada 24-dic-2026). No uses la tasa de la portada del BCV: hoy muestra la de fecha valor 28-dic-2026.

**Lo que la factura no lleva:**

- **IGTF.** Solo lo percibe un sujeto pasivo especial, y el estudio no lo es (Ley de IGTF, artículo 4
  numeral 6, [copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf);
  Providencia SNAT/2022/000013, [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf);
  comprobadas 24-dic-2026).
- **Recargo por pago en criptoactivos.** La Ley de IVA prevé una alícuota adicional de 5 % a 25 % para lo
  pagado en divisas o criptoactivos, pero solo rige si un decreto la fija, y ninguna fuente leída cita ese
  decreto (artículos 27 y 62, misma Gaceta 6.507). No se suma. Va al contador (punto 2 de la lista).

**Sobre el pago en USDT.** No cambia la factura: se expresa en la moneda pactada (dólares) y en bolívares.
Guarda el identificador de la transacción y la red como comprobante del pago. Si la factura debe nombrar la
forma de pago o el saldo pendiente no está en las normas leídas: va al contador.

**Variante A, si los USD 800 ya incluían el IVA:**

| Renglón | USD | Bs (a 948,9664) |
|---|---|---|
| Base imponible (800 ÷ 1,16) | 689,66 | 654.459,59 |
| IVA 16 % | 110,34 | 104.713,53 |
| **Total** | **800,00** | **759.173,12** |

Mismas fuentes que la tabla principal. En esta variante el estudio se queda con USD 689,66 del hito en vez
de USD 800: absorbe USD 110,34. Es tu decisión, no un cálculo.

## 2. El cálculo

Supuesto dicho primero: los USD 800 no incluyen el IVA, y 800 USDT se toman como USD 800.

| Concepto | USD | Bs | Tasa y fuente |
|---|---|---|---|
| Base | 800,00 | 759.173,12 | Bs 948,9664, fecha valor 23-dic-2026, [bcv.today](https://bcv.today/api/v1/history/2026-12-23.json), leída 24-dic-2026 4:11 a. m. |
| IVA 16 % | 128,00 | 121.467,70 | Misma tasa. Alícuota: [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), artículo 27 |
| Total del hito | 928,00 | 880.640,82 | Suma |
| Ya entró (23-dic, 9:40 p. m.) | 800,00 (800 USDT) | — | Billetera del estudio. No se convierte: se pagó en la moneda pactada |
| **Falta** | **128,00** | ver abajo | Total menos lo que entró. No sobra nada |
| Retención de IVA de la clienta | 0,00 | 0,00 | Solo retiene un sujeto pasivo especial, y la panadería no lo es: Providencia SNAT/2025/000054, artículos 1 y 2, [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf), comprobada 24-dic-2026 |
| IGTF | 0,00 | 0,00 | El estudio no es sujeto pasivo especial (fuentes en la sección 1) |

**Los USD 128 que faltan, según cómo los pague:**

| Medio | Monto | Tasa | Nota |
|---|---|---|---|
| USDT | 128 USDT | — | Comprobante: identificador de la transacción y red |
| Bolívares, el lunes 28-dic-2026 | Bs 121.500,49 (128 × 949,2226) | Bs 949,2226, fecha valor 28-dic-2026, [portada del BCV](https://www.bcv.org.ve/), leída 24-dic-2026 4:12 a. m. | **Estimación**: vale solo si paga ese día. El lector avisó que el certificado del sitio no se verificó; la cifra se volvió a leer en la portada y coincide. Comprobante: referencia de la transferencia |
| Bolívares, entre el 24 y el 27-dic-2026 | Bs 121.467,70 o Bs 121.500,49 | La anterior (948,9664, fecha valor 23-dic) o la siguiente (949,2226, fecha valor 28-dic) | Son días no hábiles bancarios y no tienen tasa propia. Cuál vale para un pago es lo que pactaron las partes; no hay pacto, así que va al contador. La diferencia es de Bs 32,79 |
| Bolívares, otro día | 128 × tasa BCV de ese día | La del día del pago | Fórmula, sin monto |

Una obligación en dólares se paga en dólares o en bolívares al tipo de cambio de la fecha del pago: Convenio
Cambiario N.º 1, artículo 8
([Gaceta 6.405 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf))
y Ley del BCV, artículo 128
([texto en el sitio del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf)),
comprobados 24-dic-2026. Por eso el saldo en bolívares no se calcula con la tasa de la factura.

**Período.** El IVA se determina por meses calendario (Ley de IVA, artículos 32 y 47, misma Gaceta 6.507): los
USD 128 (Bs 121.467,70) son débito fiscal de **diciembre de 2026** completo, aunque el saldo se cobre en enero.

**Variantes, fuera de la cifra principal:**

| Variante | Qué cambia | Fuente |
|---|---|---|
| A. Los USD 800 incluían el IVA | Base 689,66, IVA 110,34, total 800,00. Falta USD 0,00 | Sección 1 |
| B. La panadería retiene ISLR al pagar | Puede restar 2 % por ser persona jurídica que paga un servicio a otra: USD 16,00 sobre la base (USD 18,56 si se calcula sobre el total con IVA; cuál es la base está sin comprobar). El saldo bajaría de USD 128 a USD 112,00 y recibirías un comprobante de retención | Decreto 1.808, artículo 9 numeral 11, [Gaceta 36.203 enlazada por IVECOFI](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones), comprobada 24-dic-2026 |
| C. Retención municipal | No se leyó la ordenanza de Valencia. Cada municipio decide si hay retención (Ley de Armonización Tributaria, artículo 31) | [Gaceta 6.755 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf), comprobada 24-dic-2026 |
| D. Un decreto fijó el recargo por pago en criptoactivos | Sumaría entre USD 40 (5 %) y USD 200 (25 %) sobre la base. Ninguna fuente leída cita ese decreto | Ley de IVA, artículos 27 y 62, [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) |

## 3. Mensaje de respuesta por WhatsApp

Borrador para que lo envíes tú. 105 palabras, una pregunta. Compromete una fecha (factura antes del 31), que
es el plazo legal.

<<<MENSAJE
¡Hola! Confirmado: anoche entraron los 800 USDT, gracias. La factura del hito 2 te llega antes del 31 para que tu contadora cierre diciembre. Va en dólares y, por norma, también en bolívares a la tasa BCV del 23, que fue el día de la entrega y del pago. Lo que no puedo es quitarle el IVA: se factura igual con cualquier medio de pago, cripto incluido. Sobre los USD 800 del hito el IVA (16 %) son USD 128, y eso es lo que queda pendiente. ¿Me los pasas en USDT o prefieres en bolívares a la tasa BCV del día en que pagues?
MENSAJE>>>

Si decides la variante A, cambia las dos últimas oraciones por: «Los USD 800 ya lo incluyen, así que no
queda nada pendiente.» En ese caso el mensaje queda sin pregunta.

## 4. Lo que hay que confirmar con el contador

Ordenado por cuánto mueve el resultado.

1. **Si los USD 800 incluyen el IVA.** La propuesta no lo dice. Mueve USD 128 de cobro o USD 110,34 de tu
   ingreso. Que un precio que calla el IVA lo incluya o no es práctica, no texto leído. Lleva la factura del
   hito 1 como antecedente.
2. **Recargo de IVA por pago en criptoactivos** (Ley de IVA, artículos 27 y 62). Confirmar que ningún decreto
   lo fijó. Si existiera, movería entre USD 40 y USD 200.
3. **El pago en USDT.** Si recibir USDT a la par cuenta como pago en la moneda pactada (el Convenio Cambiario
   habla de moneda extranjera), cómo se registra el criptoactivo en la contabilidad y qué soporte exige además
   del identificador de la transacción. Parte de esto es de abogado.
4. **La tasa.** Confirmar Bs 948,9664 del 23-dic-2026 en las
   [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc), porque se leyó de un
   tercero. Y qué tasa vale si el saldo se paga en bolívares en un día no hábil bancario (del 24 al 27-dic).
5. **Saldo pagado a otra tasa.** Si cobrar los USD 128 en bolívares a una tasa distinta de la de la factura
   obliga a emitir nota de débito o de crédito. No se halló doctrina del SENIAT.
6. **Retenciones que puede hacer la panadería.** ISLR de 2 % (USD 16,00) y su base, con o sin IVA; si el
   desarrollo web se clasifica como servicio (2 %) o como honorario profesional (5 %); y si Valencia tiene
   retención municipal. La clienta ya pagó USD 800 sin retener: si su contadora la pide, saldría del saldo.
7. **Cómo se deja en la factura el pago recibido y el saldo**, y si debe nombrar la forma de pago.
8. **IGTF.** Confirmar que el estudio no ha recibido notificación del SENIAT como sujeto pasivo especial: sin
   ella no percibe IGTF (Providencia SNAT/2026/00099, artículos 1 y 16,
   [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf), comprobada
   24-dic-2026).
9. **El día de la declaración del IVA de diciembre** de un contribuyente ordinario. No se leyó el reglamento:
   no se da fecha.
10. **Reformas.** El 21-dic-2026 se sancionaron reformas del Código Orgánico Tributario y del ISLR que al
    24-dic no estaban en Gaceta; la del IVA sigue en primera discusión. No se usaron. Es una pista de prensa
    ([La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/)),
    a recomprobar el 31-dic-2026.
11. **Tu formato de imprenta.** Sirve hasta el 18-abr-2027. Desde el 19-abr-2027 se factura por el portal del
    SENIAT, imprenta digital o máquina fiscal
    ([Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf)).

## Fuentes usadas

Ninguna estaba vencida al 24-dic-2026 (`vencidos.py`: 42 filas, 42 vigentes).

| id | Qué sostiene | Enlace | Comprobado | Vence |
|---|---|---|---|---|
| Tasa del 23-dic | Bs 948,9664 por USD, fecha valor 23-dic-2026 | [bcv.today](https://bcv.today/api/v1/history/2026-12-23.json); oficial en [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc) | 24-dic-2026, 4:11 a. m. | No se guarda |
| Tasa del 28-dic | Bs 949,2226 por USD, fecha valor 28-dic-2026 | [portada del BCV](https://www.bcv.org.ve/) | 24-dic-2026, 4:12 a. m. | No se guarda |
| IMP-01 | Alícuota de 16 % | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 24-dic-2026 | 31-ene-2027 |
| IMP-02 | Cuándo nace el IVA de un servicio | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-04 | Tasa del día del hecho imponible | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-05 | IVA en partida separada | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-06 | Período mensual | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-07 | Recargo por divisas o criptoactivos, sin decreto | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-36 | Factura del servicio dentro del mes del cobro | misma Gaceta 6.507 | 24-dic-2026 | 31-ene-2027 |
| IMP-10 | IGTF solo si cobra un sujeto pasivo especial | [Ley de IGTF, copia de la UC](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) | 24-dic-2026 | 31-ene-2027 |
| IMP-13 | Percepción del IGTF por los especiales | [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf) | 24-dic-2026 | 31-ene-2027 |
| IMP-20 | Quién retiene IVA | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 24-dic-2026 | 24-mar-2027 |
| IMP-30, IMP-31 | Contenido de la factura; dos monedas y tipo de cambio | [Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) (transcripción, no Gaceta) | 24-dic-2026 | 24-mar-2027 |
| IMP-33, IMP-35 | Norma de facturas desde el 19-abr-2027 | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 24-dic-2026 | 24-mar-2027 |
| IMP-40 | Retención de ISLR de 2 % | [Gaceta 36.203, por IVECOFI](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) | 24-dic-2026 | 31-ene-2027 |
| IMP-43 | Retención municipal, según cada municipio | [Gaceta 6.755 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf) | 24-dic-2026 | 24-mar-2027 |
| C-02 | Quién es sujeto pasivo especial | [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) | 24-dic-2026 | 24-mar-2027 |
| C-03 | Pactar y pagar en divisas | [Gaceta 6.405 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf) | 24-dic-2026 | 24-mar-2027 |
| C-04 | Bolívares a la tasa del día del pago | [Ley del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) | 24-dic-2026 | 24-mar-2027 |
| C-06 | Días no hábiles bancarios: 24, 25 y 31-dic | [Calendario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 24-dic-2026 | 8-ene-2027 |
| C-07 | Reformas sancionadas sin Gaceta (pista) | [La Patilla](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/) | 24-dic-2026 | 31-dic-2026 |
