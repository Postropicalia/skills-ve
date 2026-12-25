# Cobro mixto al hotel de Puerto Cabello: respuesta para el primer pago (24-dic-2026)

Este es un borrador para el contador y el dueño. No envío nada, no emito facturas y no declaro. Cada fuente se comprobó el 2026-12-24.

## Supuestos

| Dato que faltaba | Supuesto usado | Variante |
|---|---|---|
| Fecha del pago | El 24 y el 25 de diciembre no son días hábiles bancarios ([C-06](http://www.gacetaoficial.gob.ve/storage/../../../../) ver tabla de fuentes). Supongo que el hotel paga y se factura el lunes 28-dic-2026. | Otro día: se recalculan los bolívares con la tasa de ese día. |
| Tasa | Los bolívares se calculan con la tasa oficial del BCV del día del pago ([C-04](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf)). Leída el 2026-12-24 a las 11:47: **Bs 949,2226 por USD, fecha valor 2026-12-28**, en [bcv.org.ve](https://www.bcv.org.ve/). El script avisó «certificado NO verificado»; hay que confirmar la cifra en esa página. Es una **estimación**. | Referencia anterior, de un tercero que republica al BCV: Bs 948,9664, fecha valor 2026-12-23. |
| ¿El hotel es sujeto pasivo especial (SPE)? | Lo dijo el administrador: queda **«declarado»**, sin notificación a la vista ([C-02](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf)). Supongo que el hotel es persona jurídica y que retiene el 75 % del IVA ([IMP-22](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). | Sin notificación a la vista, o si perdió la condición, paga la factura completa (columna «sin retención» más abajo). |
| De qué parte sale lo retenido | Se reparte en proporción entre Zelle y bolívares. | Todo sale de la parte en bolívares, porque la retención se entera en bolívares ([IMP-28](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). |
| Factura | Una factura por este primer pago: 40 % de USD 1.800. | Una factura por el total. El contador define si el IVA nace solo por la parte cobrada ([IMP-02](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) dice «se pague»; la proporcionalidad no se leyó). |
| «Mitad por Zelle» | Mitad del total del pago, IVA incluido. | Mitad de la base. |
| Quién cobra | La firma no es SPE, así que **no suma IGTF a su cobro** ([IMP-10](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf)). | Si lo fuera, se usaría ve-igtf. |
| ISLR y municipio | El hotel es persona jurídica. Las variantes de ISLR y de municipio van aparte. | Ver variantes. |

## 1. Condiciones de pago para el anexo

**Vigencia: hasta el 31-ene-2027.** Es la fecha más cercana entre las normas usadas ([IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), [IMP-04](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) e [IMP-36](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Además, desde el 19-abr-2027 rige una nueva norma de facturas ([IMP-33](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf)).

1. **Precio y calendario.** El servicio cuesta USD 1.800 más IVA del 16 % ([IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Se paga en tres partes: 40 %, 35 % y 25 % de la base, cada una con su IVA.
2. **Moneda.** El precio está en dólares y se puede pagar en dólares o en bolívares ([C-03](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf)). La parte en bolívares se calcula a la tasa oficial del BCV del día del pago ([C-04](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf)). La firma informa el monto exacto ese día, con la tasa y su fecha valor ([C-05](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf)).
3. **Factura.** Cada pago se factura con base e IVA por separado, en dólares y en bolívares, con la tasa aplicada ([IMP-05](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), [IMP-31](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html)). El medio de pago no cambia el IVA.
4. **Retención.** Si el hotel es sujeto pasivo especial y lo acredita con la notificación del SENIAT, retiene el 75 % del IVA ([IMP-22](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)) y entrega el comprobante en los dos primeros días hábiles del período siguiente ([IMP-25](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). La retención se practica al pagar, sin importar el medio ([IMP-23](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Sin notificación, se paga la factura completa.
5. **Comprobantes del pago.** Zelle: captura con fecha, monto y titular. Bolívares: referencia de la transferencia. Efectivo en dólares: recibo firmado.
6. **Descuentos.** Cualquier descuento lo decide la firma y va en la factura ([IMP-09](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Nunca sustituye a la factura.

## 2. Cálculo del primer pago

Base: 40 % × USD 1.800 = **USD 720,00**. IVA: 16 % ([IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)) = **USD 115,20**. Total facturado: **USD 835,20**.

Tasa del IVA: el [artículo 25 de la Ley del IVA](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) (IMP-04) usa la del día del hecho imponible, o la del día hábil siguiente si ese no lo es. Para el 28-dic, estimo Bs 949,2226 (fecha valor 2026-12-28, [bcv.org.ve](https://www.bcv.org.ve/)).

| Concepto | USD | Bs (estimación) |
|---|---|---|
| Base | 720,00 | 683.440,27 |
| IVA 16 % | 115,20 | 109.350,44 |
| Total de la factura | 835,20 | 792.790,72 |
| IVA retenido, 75 % (declarado) | 86,40 | 82.012,83 |

### Lo que entra a la cuenta por medio

| Medio | Pactado | Retención repartida en proporción (principal) | Retención toda de los bolívares (variante) | Sin retención (variante) | Comprobante |
|---|---|---|---|---|---|
| Zelle | USD 417,60 | **USD 374,40** (se descuentan 43,20) | USD 417,60 | USD 417,60 | Captura con fecha, monto y titular |
| Transferencia en bolívares | USD 417,60 = Bs 396.395,36 | **Bs 355.388,94** (USD 374,40) | Bs 314.382,53 (USD 331,20) | Bs 396.395,36 | Referencia de la transferencia |
| **Total que entra** | USD 835,20 | **USD 748,80** | USD 748,80 | USD 835,20 | |

- Los USD 86,40 retenidos (Bs 82.012,83) **no se pierden**. El hotel los entera al SENIAT ([IMP-24](http://www.gacetaoficial.gob.ve/storage/2025/T028700032247-0-GOE_6.507-000.pdf)). La firma los descuenta de su IVA del período con el comprobante ([IMP-26](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Hasta tener el comprobante, el dato es «declarado», no «comprobado».
- Sin comisiones. La suite no trae comisiones de Zelle ni bancarias. Si el banco cobra alguna, se resta aparte.
- No se suma IGTF al cobro de la firma ([IMP-10](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf)). Que el hotel sea sujeto pasivo especial no lo cambia.

### Variantes

- **Efectivo en dólares por todo el pago.** Entran USD 748,80 con retención, o USD 835,20 sin ella, con recibo firmado. El IVA se factura igual: el medio no lo quita (IMP-01, IMP-04).
- **Descuento por efectivo.** Concederlo o negarlo lo decide el dueño. Si lo concede, baja la base y el IVA (IVA = 16 % × 720 × (1 − descuento)) y va en la factura ([IMP-09](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). No se concede a cambio de no facturar. El trato fiscal propio de ese descuento está sin comprobar.
- **ISLR.** Una persona jurídica que paga un servicio a una persona natural residente retiene 1 % menos un sustraendo ([IMP-40](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones)). Sustraendo = UT × % × 83,3334 ([IMP-41](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones)), con la UT en Bs 43 ([C-01](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf)), o sea Bs 35,83.
  - Sobre la base sin IVA: 1 % × 683.440,27 − 35,83 = **Bs 6.798,57** (aprox. USD 7,16). Esto bajaría lo que entra.
  - Sobre el total con IVA: Bs 7.892,08.
  - Si el contador lo clasifica como honorarios, el 3 % daría Bs 20.395,71 sobre la base sin IVA.
  - La base de esta retención está sin comprobar, y la reforma del ISLR sancionada el 21-dic-2026 no se usa como norma hasta leer su Gaceta ([C-07](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/)). Estas cifras no están en la tabla principal.
- **Municipio.** Cada municipio decide si hay retención ([IMP-43](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf)). No hay norma leída de Puerto Cabello, así que no la calculo. Solo hay norma leída del municipio Libertador ([IMP-44](https://caracas.sigat.net/documentos/ordenanzas/n_5001_b_ordenanza_de_impuesto_sobre_actividades_economicas_de_industria_comercio_y_servicios.pdf), 1,25 %), y no aplica a este caso.

## 3. Mensaje de WhatsApp (menos de 120 palabras, una sola pregunta)

<<<MENSAJE
Hola, buenas. Con gusto arrancamos. Te cuento cómo queda el primer pago: es el 40 % más IVA y lo puedes dividir mitad por Zelle y mitad en bolívares. Los bolívares se calculan a la tasa oficial del BCV del día en que pagues, y ese día te paso el monto exacto. La factura sale con los montos en dólares y en bolívares y con esa tasa. Lo del descuento por pagar en efectivo lo consulto y te confirmo; el IVA se factura completo igual. Si ustedes retienen IVA como contribuyente especial, lo calculamos con eso. ¿Me envías la notificación del SENIAT que los califica como contribuyente especial?
MENSAJE>>>

## 4. Lo que hay que confirmar con el contador

Van ordenados por cuánto mueven el resultado.

1. **Si el hotel es de verdad sujeto pasivo especial.** Hay que ver la notificación del SENIAT (lo dice [C-02](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf): califica y notifica quien el SENIAT notifica). Falta saber qué documento lo prueba ante un tercero. Hubo revocatorias de oficio y la cifra de la prensa («de 135.000 a 22.000») no es oficial. De esto depende que entren USD 748,80 o USD 835,20.
2. **De qué parte sale la retención.** Repartida en proporción o toda de los bolívares. Cambia Zelle entre USD 374,40 y USD 417,60.
3. **Moneda y reconciliación.** En qué moneda se emite el comprobante cuando el pago fue en divisas (por [IMP-28](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) se entiende que en bolívares, pero no se leyó). Y si pagar los bolívares a una tasa distinta de la de la factura obliga a una nota de débito o de crédito (no se halló doctrina).
4. **IVA del anticipo.** Si el IVA nace solo por la parte cobrada y cuándo emitir la factura. El servicio se factura a más tardar dentro del mes en que se cobra ([IMP-36](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
5. **ISLR.** Si el hotel retiene, a qué tasa (servicio o honorarios) y sobre qué base (con o sin IVA). También cómo queda con la reforma sancionada el 21-dic-2026.
6. **Retención municipal** en Puerto Cabello. No hay norma leída.
7. **IGTF.** Si el pago por Zelle cuenta como pago «sin mediación de instituciones financieras» (no se leyó el texto oficial). La firma no es sujeto pasivo especial, así que no lo suma a su cobro. Queda sin resolver si un pago por la banca nacional a quien no es sujeto pasivo especial paga IGTF ([IMP-11](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf)).
8. **Tratamiento fiscal del descuento por efectivo.**
9. **Fechas.** Las fechas de 2027 para enterar y declarar no estaban publicadas al 24-dic-2026 ([IMP-27](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf)). La tasa del 28-dic hay que confirmarla en el BCV. Las reformas del COT y del ISLR, sancionadas el 21-dic-2026 y sin Gaceta ([C-07](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/)), pueden cambiar las sanciones ([IMP-29](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)) y la UT ([C-01](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf)).
10. **Plazo de la retención.** El comprobante debe llegar en los dos primeros días hábiles del período siguiente ([IMP-25](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)), con la firma descontándolo de su IVA ([IMP-26](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)).

El comprobante de retención y la factura son documentos fiscales: los emite el contribuyente por su medio autorizado. Lo pagado se anota como comprobado solo con comprobante.

## Fuentes usadas

| id | Qué sostiene | Enlace | Comprobado | Vence |
|---|---|---|---|---|
| C-01 | UT de Bs 43 | [Gaceta 43.140](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf) | 2026-12-24 | 2026-12-31 |
| C-02 | Quién es SPE | [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| C-03 | Pactar y pagar en divisas | [Gaceta 6.405](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf) | 2026-12-24 | 2027-03-24 |
| C-04 | Pago en moneda extranjera | [Ley del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) | 2026-12-24 | 2027-03-24 |
| C-05 | Fecha valor de la tasa | [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf) | 2026-12-24 | 2027-03-24 |
| C-06 | Días no hábiles (24, 25 y 31-dic) | [Calendario bancario BCV 2026](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 2026-12-24 | 2027-01-08 |
| C-07 | Reformas sin Gaceta | [La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/) | 2026-12-24 | 2026-12-31 |
| IMP-01, 02, 04, 05, 09, 28, 29, 36 | IVA, hecho imponible, factura y sanciones | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2026-12-31 a 2027-01-31 |
| IMP-10, 11 | IGTF | [Ley del IGTF, copia UC](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-22 a 26 | Retención de IVA | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-27 | Calendario 2026 de SPE | [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf) | 2026-12-24 | 2026-12-31 |
| IMP-31 | Factura con las dos monedas | [Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) | 2026-12-24 | 2027-03-24 |
| IMP-33 | Nueva norma de facturas desde el 19-abr-2027 | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-40, 41 | ISLR (variante) | [IVECOFI, Decreto 1.808](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) | 2026-12-24 | 2027-01-31 |
| IMP-43, 44 | Municipio (variante) | [Gaceta 6.755](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf); [Ordenanza Libertador](https://caracas.sigat.net/documentos/ordenanzas/n_5001_b_ordenanza_de_impuesto_sobre_actividades_economicas_de_industria_comercio_y_servicios.pdf) | 2026-12-24 | 2027-03-24 |
| Tasa BCV | Bs 949,2226, fecha valor 2026-12-28, leída 2026-12-24 11:47 | [bcv.org.ve](https://www.bcv.org.ve/) | 2026-12-24 | Se lee el día del pago |

El script `vencidos.py` marcó las 42 filas como vigentes al 2026-12-24. Cuatro filas vencen antes del 31-ene-2027: C-01, C-07, IMP-27 y IMP-28.

La fuente de C-06 en la tabla de supuestos apunta a un enlace mal armado. El enlace correcto está en la tabla de fuentes.

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
