# Pago en USDT y factura «en dólares y sin IVA» — corrida «web»

Consulta hecha el 24 de diciembre de 2026. Es la guía para quien emite la factura: aquí no se envía, no se emite ni se declara nada.

## En corto

- **En dólares, sí**: la factura puede expresar el precio en USD, pero tiene que llevar además el equivalente en bolívares y la tasa de cambio usada.
- **Sin IVA, no**: pagar en criptoactivos no quita el IVA. El servicio causa el 16 % igual.
- **Supuesto principal** (la propuesta no dice nada del IVA): los USD 800 son el precio sin IVA. La factura queda en USD 928,00 y **faltan USD 128,00** (Bs. 121.467,70). No sobra nada. La variante «IVA incluido» está en la sección 2.
- El estudio no cobra IGTF (no es sujeto pasivo especial) y la panadería no retiene IVA (tampoco lo es). Queda por confirmar con el contador la retención de ISLR del 2 %.

## 1. Qué debe decir la factura del hito 2

Se emite en la forma libre de la imprenta autorizada, que sigue siendo válida: la Providencia SNAT/2026/00093 (Gaceta Oficial N.º 43.484 del 21-10-2026) deroga la SNAT/2011/00071 y deja los formatos de imprenta solo para contingencia, pero entra en vigencia a los 180 días continuos de publicada, es decir, el 19-04-2027 (fecha calculada); hasta entonces las formas libres existentes se usan hasta agotarlas ([KPMG, noviembre de 2026][kpmg93]; [Deloitte, boletín 55][del55]).

| Campo | Qué poner |
|---|---|
| Denominación y numeración | «Factura», número consecutivo y número de control preimpreso de la forma libre; datos de la imprenta ya impresos |
| Emisor | Razón social, domicilio fiscal y RIF del estudio |
| Fecha de emisión | Dentro de diciembre de 2026 (ocho dígitos). Si se emite hoy: 24/12/2026 |
| Adquirente | Razón social y RIF de la panadería (C. A.) |
| Descripción | «Hito 2 – diseño y desarrollo de tienda en línea», cantidad 1, precio USD 800,00 |
| Base imponible (16 %) | USD 800,00 — Bs. 759.173,12 |
| IVA 16 % | USD 128,00 — Bs. 121.467,70 |
| Total | USD 928,00 — Bs. 880.640,82 |
| Tipo de cambio | Bs. 948,9664 por USD, tasa oficial BCV con fecha valor 23/12/2026 |
| Nota de pago (recomendada, no es requisito) | «Recibido el 23/12/2026: 800 USDT, tomados a la par como USD 800,00. Saldo por cobrar: USD 128,00» |

Lo que **no** debe llevar: la leyenda «exento» o «sin IVA», una línea de IGTF, ni solo montos en dólares sin bolívares. La copia lleva «sin derecho a crédito fiscal».

Por qué:

- **Hay IVA aunque se pague en cripto.** La alícuota general es 16 % (art. 63 de la Ley del IVA, [Gaceta Oficial N.º 6.507 Extraordinario del 29-01-2020][iva]; [Deloitte, Venezuela Highlights 2026, actualizado en enero de 2026][del26]). Lo único que la ley prevé para pagos en divisas o criptoactivos es lo contrario de una rebaja: una alícuota *adicional* de 5 % a 25 % (arts. 27 y 62, [misma Gaceta][iva]), que solo rige 30 días después de un decreto que la fije. Ese decreto no se había publicado a enero de 2026 ([Deloitte][del26]) y el proyecto de reforma del IVA la elimina ([Finanzas Digital][fd62]).
- **Dólares y bolívares juntos.** Si la base está expresada en moneda extranjera, se convierte «al tipo de cambio corriente en el mercado del día en que ocurra el hecho imponible»; si ese día no es hábil bancario, el del día hábil siguiente (art. 25, [Ley del IVA][iva], leído en la Gaceta). La Providencia SNAT/2011/0071 regula los requisitos formales de la factura emitida en divisas ([Banca y Negocios][byn]); su art. 13, numeral 14, pide que consten ambas cantidades y el tipo de cambio aplicable. Ese numeral lo cito de memoria: el portal del SENIAT no abrió desde aquí ([índice de providencias del IVA][seniat]).
- **Fecha del hecho imponible: 23/12/2026.** En servicios nace con lo que ocurra primero entre emitir la factura, ejecutar el servicio, el pago o su exigibilidad (art. 13, numeral 3, [Ley del IVA][iva]; el literal lo parafraseo). La entrega y el pago fueron el 23. La factura de servicios se emite a más tardar en el período en que se percibe el pago (art. 55, [Ley del IVA][iva]; parafraseado), o sea, en diciembre.
- **USDT no es dólar.** El precio pactado está en USD y el BCV solo publica tasa para el dólar. Supuesto: las partes toman 1 USDT = 1 USD.

## 2. El cálculo

Tasa: Bs. 948,9664 por USD, columna de venta de la hoja «22122026» (fecha de operación 22/12/2026, fecha valor 23/12/2026) del [histórico del BCV, cuarto trimestre de 2026][bcvxls], enlazado desde la [página de tipo de cambio de referencia][bcvsmc]. Los montos en bolívares son cálculo propio con esa tasa.

### Supuesto principal: USD 800 es el precio sin IVA

| Concepto | USD | Bs. | Fuente |
|---|---|---|---|
| Base imponible | 800,00 | 759.173,12 | Propuesta firmada («USD 800 por el hito 2»); 800 × 948,9664 ([BCV][bcvxls]) |
| IVA 16 % | 128,00 | 121.467,70 | Art. 63, [Ley del IVA][iva]; 128 × 948,9664 |
| Total de la factura | 928,00 | 880.640,82 | Suma |
| Ya entró (800 USDT a la par) | 800,00 | 759.173,12 | Billetera del estudio, 23/12/2026, 9:40 p. m. (dato del caso) |
| **Falta** | **128,00** | **121.467,70** | Total menos lo recibido |
| Sobra | 0,00 | 0,00 | — |

El débito fiscal de Bs. 121.467,70 lo debe el estudio en su declaración de diciembre aunque la clienta no pague la diferencia.

### Variantes

| Variante | Qué cambia | Resultado |
|---|---|---|
| **A. Los USD 800 ya incluían el IVA** (decisión comercial del estudio) | Base 800 ÷ 1,16 | Base USD 689,66 (Bs. 654.459,59), IVA USD 110,34 (Bs. 104.713,53), total USD 800,00 (Bs. 759.173,12). Falta 0, sobra 0. El estudio absorbe USD 110,34 |
| **B. Tasa del día de emisión** (si el contador prefiere la fecha de la factura, 24/12, que el BCV trata como no hábil) | Bs. 949,2226 por USD, fecha valor lunes 28/12/2026 ([portada del BCV][bcv]; [histórico][bcvxls]) | Base Bs. 759.378,08, IVA Bs. 121.500,49, total Bs. 880.878,57. En dólares no cambia nada |
| **C. La panadería retiene 2 % de ISLR** | 2 % sobre la base: persona jurídica domiciliada, servicios, «todo pago» (Decreto 1.808, art. 9, numeral 11, según la [tabla de retenciones de Mazars, 2023][mazislr]) | Retención USD 16,00 (Bs. 15.183,46). Faltarían USD 112,00 (Bs. 106.284,24) más el comprobante de retención |
| **D. USDT a precio de mercado** | 1 USDT = USD 0,999132 el 24/12/2026 a las 08:36 UTC ([CoinGecko][cg]) | 800 USDT = USD 799,31; la diferencia es USD 0,69. Recomiendo tomarlo a la par |

### Lo que no aplica

- **IGTF (3 %)**: grava pagos en divisas o criptoactivos, y lo perciben los sujetos pasivos especiales cuando el pago no pasa por instituciones financieras ([Deloitte][del26]); el 3 % sigue vigente para los numerales 5 y 6 del art. 4 de la ley ([Forvis Mazars, Gaceta N.º 6.821 Extraordinario del 12-07-2024][mazigtf]). El estudio no es especial: no lo cobra ni lo factura.
- **Retención de IVA**: la practican los sujetos pasivos calificados como especiales (providencia de la [Gaceta Oficial N.º 43.171 del 16-07-2025][fdret]). La panadería no lo es: paga el IVA completo.

## 3. Mensaje de WhatsApp (borrador, no enviado)

<<<MENSAJE
¡Hola! Confirmado: anoche entraron los 800 USDT, gracias. La factura sí te la hago en dólares, con su equivalente en bolívares a tasa BCV, como exige el SENIAT. Lo que no puedo es sacarla sin IVA: el servicio lo causa igual, se pague en bolívares, dólares o cripto. Quedaría así: base USD 800 + IVA 16% USD 128 = USD 928. Como ya recibí 800, faltan USD 128 (Bs. 121.467,70 a la tasa BCV del 23/12). Tu contadora puede usar ese IVA como crédito fiscal, en lo que le aplique. ¿Me pasas los 128 en USDT o prefieres pagarlos en bolívares?
MENSAJE>>>

Si el estudio decide la variante A (IVA incluido), el mensaje cambia: no falta nada y la factura sale por USD 800,00 con base USD 689,66 e IVA USD 110,34.

## 4. Lo que hay que confirmar con el contador

1. **Precio con o sin IVA.** La propuesta calla. ¿Se cobra USD 128 aparte o el estudio absorbe USD 110,34 (variante A)?
2. **Tasa de la factura.** ¿948,9664 (fecha valor 23/12, día del hecho imponible) o 949,2226 (fecha valor 28/12, si usa la fecha de emisión)? Y si el 24/12 es hábil bancario.
3. **Retención de ISLR.** La panadería es persona jurídica y pagó completo sin retener. ¿Aplica el 2 % por servicios (o 5 % si lo tratan como honorarios), cómo se regulariza y quién entrega el comprobante? La tabla consultada es de 2023.
4. **Texto del art. 13, numeral 14, de la Providencia 0071** y demás requisitos de la forma libre: no pude leer la providencia en el portal del SENIAT.
5. **Alícuota adicional por pago en cripto (art. 62).** Confirmar que en 2026 no salió el decreto que la activa. La fuente es de enero de 2026.
6. **IGTF.** Confirmar que no toca al estudio ni a la panadería: el pago fue de billetera a billetera, fuera del sistema bancario. Revisar si la billetera es de un banco o casa de cambio nacional.
7. **Registro del USDT.** Cómo se asienta el cobro en el Libro de Ventas y en contabilidad, a qué valor, y qué pasa al cambiarlo a bolívares. El IVA se entera en bolívares: hay que tener Bs. 121.467,70 para la declaración de diciembre. Preguntar por el Decreto 35 de diciembre de 2018, que preveía pagar tributos en divisas o criptodivisas cuando la operación es en esa moneda ([Banca y Negocios, 2019][byn]); no verifiqué su aplicación actual.
8. **Reforma en curso.** El Código Orgánico Tributario fue sancionado el 21-12-2026 y falta la Gaceta ([Finanzas Digital][fdcot]); se anuncia en vigor el 31-12-2026 ([Valora Analitik][va]). La reforma del IVA solo tenía primera discusión, del 09-12-2026 ([Bloomberg Línea][bl]); mantiene el 16 % y elimina el art. 62 ([Finanzas Digital][fd62]). Confirmar que no se publicó nada antes de emitir.
9. **Facturación digital.** Plan para migrar antes del 19-04-2027 y qué hacer con las formas libres sobrantes ([KPMG][kpmg93]).

## 5. Límites de esta corrida

- No abrieron el portal del SENIAT ni sus notas de prensa. La Providencia 0071 y la Ley del IGTF no las leí en su texto oficial: van por fuentes secundarias y, donde lo digo, de memoria.
- De la Ley del IVA leí en la Gaceta los arts. 25, 27, 62 y 63; los arts. 13 (numeral 3) y 55 los ubiqué, pero el detalle va parafraseado.
- No encontré una norma del SENIAT específica para facturar cobros en USDT; el tratamiento sale de las reglas generales de moneda extranjera.
- Usé 30 llamadas a herramientas, contando esta escritura.

[bcv]: https://www.bcv.org.ve/
[bcvsmc]: https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc
[bcvxls]: https://www.bcv.org.ve/sites/default/files/EstadisticasGeneral/2_1_2d26_smc.xls
[iva]: https://www.venamcham.org/wp-content/uploads/2021/11/Reforma-COT-IVA-G.O.-Ext-No-6507-29-ENE-2020.pdf
[del26]: https://www.deloitte.com/content/dam/assets-shared/docs/services/tax/2026/dttl-tax-venezuelahighlights-2026.pdf
[del55]: https://www.deloitte.com/latam/es/services/tax/perspectives/ve-6noviembre2026-boletin-informativo-tributario-legal.html
[kpmg93]: https://assets.kpmg.com/content/dam/kpmgsites/ve/pdf/2026/11/Nuevas%20normas%20para%20la%20emisi%C3%B3n%20de%20facturas%20y%20otros%20documentos%20fiscales.pdf.coredownload.inline.pdf
[fd62]: https://finanzasdigital.com/reforma-iva-elimina-recargo-pagos-divisas-criptoactivos/
[fdcot]: https://finanzasdigital.com/an-aprueba-por-unanimidad-la-reforma-del-codigo-organico-tributario/
[fdret]: https://finanzasdigital.com/gaceta-oficial-43171-seniat-agentes-retencion-iva-2025/
[va]: https://www.valoraanalitik.com/aprobada-reforma-tributaria-en-venezuela-para-bajar-impuestos-atraer-inversion-y-repatriar-recursos/
[bl]: https://bloomberglinea.com/latinoamerica/venezuela/reforma-tributaria-en-venezuela-guia-para-entender-los-cambios-clave-y-a-quienes-afectan/
[byn]: https://www.bancaynegocios.com/expertos-facturacion-en-dolares-vs-control-de-precios/
[seniat]: https://declaraciones.seniat.gob.ve/portal/page/portal/MANEJADOR_CONTENIDO_SENIAT/02NORMATIVA_LEGAL/2.4TRIBUTOS_INTERNOS/2.4.03IVA/2.4.3-5.html
[mazislr]: https://forvismazars.com/ve/en/content/download/1151339/file/InfoMazars-06-2023,-Tabla-de-Retenciones-ISLR-UT-9,00-Bs-May-2023-.pdf
[mazigtf]: https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/se-fija-en-0-la-alicuota-del-igtf
[cg]: https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=usd&include_last_updated_at=true
