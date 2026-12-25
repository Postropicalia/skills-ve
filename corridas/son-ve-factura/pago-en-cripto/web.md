# Factura del hito 2: cliente pagó USDT 800 y pide «en dólares y sin IVA»

**Resultado en una línea:** la factura puede ir en dólares, pero no sin IVA. Pagar en USDT no exonera el IVA. Con el supuesto de abajo, la factura es de USD 928 y faltan USD 128.

## Supuestos, y qué falta confirmar

- **Supuesto principal (A):** la cifra «USD 800 por el hito 2» es **precio neto, sin IVA**. La propuesta no dice «IVA incluido». Si tampoco dice que el IVA va aparte, esta es la lectura más común, pero hay que confirmarla contra el texto firmado. La variante B está más abajo.
- **Tasa del BCV:** usé **Bs 948,9664 por USD**, la tasa con fecha valor 23-dic-2026, que es el día de la entrega y del pago. Sale de [Finanzas Digital, tasa del 23-dic-2026](https://finanzasdigital.com/tasa-de-cambio-bcv-23-diciembre-2026/). La cifra la tomé de ese reporte y no pude contrastarla en bcv.org.ve. Verifícala antes de emitir.
- **Qué día corresponde:** si el contador decide que el hecho imponible es otro día, por ejemplo el de la emisión el 24-dic, se rehacen solo los bolívares con esa tasa. No encontré la tasa del 24-dic.
- **Normas verificadas:** casi todo viene de prensa y firmas, no del texto oficial. Cada fuente lleva su nivel de confianza en el cuadro de cifras.

## 1. Qué debe decir la factura

La factura es de formato libre de imprenta autorizada. La [Providencia SNAT/2026/00093](https://galac.com/galac-blog/facturacion-en-venezuela-2026-la-maquina-fiscal-deja-de-ser-obligatoria-nueva-providencia-snat-2026-00093-ve/) entra en vigor el 19-abr-2027, según ese resumen, que es fuente secundaria. Hoy sigue rigiendo el régimen anterior, la Providencia 0071. Vale la pena que el contador confirme esto.

Contenido sugerido, además de los datos obligatorios de siempre (número y control de la imprenta, RIF y domicilio de ambas partes, fecha):

1. **Descripción:** «Desarrollo de tienda en línea, hito 2 (entregado el 23-dic-2026), según propuesta firmada».
2. **Importe en moneda de la operación:** USD 800,00 como base imponible.
3. **Tipo de cambio:** «Tasa oficial BCV al 23-dic-2026: Bs 948,9664 por USD». También va el equivalente en bolívares de cada línea. El [art. 8, num. 12 de la 00093](https://galac.com/galac-blog/facturacion-en-venezuela-2026-la-maquina-fiscal-deja-de-ser-obligatoria-nueva-providencia-snat-2026-00093-ve/) pide importe en moneda extranjera, equivalente en bolívares y tipo de cambio.
4. **IVA:** «Alícuota general 16 %» como línea separada, con su monto en USD y en Bs.
5. **Total** en USD y en Bs.
6. **Nota de pago (informativa):** «Abono recibido: USDT 800 el 23-dic-2026. Saldo: USD 128». No pongas «exento», «sin IVA» ni «IGTF».

## 2. Cálculo (supuesto A: USD 800 es neto)

| Concepto | USD | Bs (× 948,9664) | Fuente |
|---|---|---|---|
| Base imponible | 800,00 | 759.173,12 | Propuesta firmada; tasa en [Finanzas Digital](https://finanzasdigital.com/tasa-de-cambio-bcv-23-diciembre-2026/) |
| IVA 16 % | 128,00 | 121.467,70 | La alícuota general sigue en 16 %: [vLex](https://vlexvenezuela.com/vid/reforma-ley-establece-iva-929608712) y [Finanzas Digital, 10-dic-2026](https://finanzasdigital.com/reforma-iva-elimina-recargo-pagos-divisas-criptoactivos/) |
| **Total factura** | **928,00** | **880.640,82** | Suma |
| Entró (USDT 800) | 800,00 | 759.173,12 | Billetera del estudio, 23-dic 9:40 p. m. |
| **Falta** | **128,00** | **121.467,70** | Total menos lo recibido |

- **Equivalencia asumida:** 1 USDT = 1 USD. Hay que confirmar que los 800 USDT llegaron completos, sin comisión de red descontada.
- **El saldo de USD 128** se cobra en dólares, o en USDT si el estudio lo acepta. Los bolívares de la factura quedan fijos a la tasa de arriba.

**Variante B: el IVA ya estaba dentro de los USD 800.** Esto aplica si la propuesta o el correo de cierre dicen «IVA incluido». No quedaría saldo:

- Base: USD 689,66, que son Bs 654.464,17.
- IVA: USD 110,34, que son Bs 104.708,95.
- Total: USD 800,00, que son Bs 759.173,12.

**Variante C: tasa del 24-dic.** Se mantienen los USD. Solo cambian los bolívares: USD × tasa del día elegido.

## 3. Por qué no se puede facturar «sin IVA»

- **El IVA no depende del medio de pago.** La ley no exonera por pagar en cripto. Lo que existe es lo contrario: el art. 62 de la Ley del IVA prevé una **alícuota adicional de 5 % a 25 %** para ventas pagadas en divisas o criptoactivos distintos a los de la República ([vLex](https://vlexvenezuela.com/vid/reforma-ley-establece-iva-929608712) y [Finanzas Digital](https://finanzasdigital.com/reforma-iva-elimina-recargo-pagos-divisas-criptoactivos/)).
- **Esa adicional parece estar en el texto vigente.** El proyecto de reforma que la elimina solo pasó **primera discusión (9-dic-2026)**. No está sancionado ni publicado, y entraría en vigor 60 días después de publicarse ([Finanzas Digital](https://finanzasdigital.com/reforma-iva-elimina-recargo-pagos-divisas-criptoactivos/), [Descifrado](https://www.descifrado.com/2026/12/09/an-aprueba-en-primera-discusion-proyecto-de-ley-para-reformar-ley-del-iva/)).
- **No encontré** un decreto que fije el porcentaje de esa adicional, ni confirmación de que se aplique hoy. Por eso este cálculo usa solo el 16 %. El contador debe confirmarlo.
- **IGTF (3 %):** según el resumen de [Acceso a la Justicia sobre la reforma de 2022](https://accesoalajusticia.org/reforma-de-la-ley-de-impuesto-a-la-grandes-transacciones-financieras/), el art. 4, num. 6 grava los pagos en divisas o criptoactivos **a sujetos pasivos especiales** sin mediación bancaria. El estudio no lo es, y el pago entró por billetera, no por banco. Mi lectura es que no hay IGTF, pero es lectura de una fuente secundaria. Tampoco hay retención de IVA, porque el cliente no es especial.

## 4. Mensaje de WhatsApp (empieza en el renglón siguiente y termina en el de cierre)

<<<MENSAJE
Hola, ¡gracias por el pago! Ya vi entrar los 800 USDT.

Sobre la factura: sí te la hago en dólares, con su equivalente en bolívares a la tasa oficial del BCV, que es lo que necesita tu contadora. Lo que no puedo es emitirla sin IVA: el IVA (16 %) se cobra igual aunque se pague en cripto, y omitirlo nos traería problemas a los dos ante el SENIAT.

Quedaría así: hito 2, USD 800 + IVA USD 128 = USD 928. Como ya abonaste 800, faltarían USD 128.

¿Me puedes enviar esos 128 USDT hoy, para emitirte la factura con todo cancelado?
MENSAJE>>>

Son unas 105 palabras y una sola pregunta. Antes de enviarlo, confirma la lectura A (precio neto) con la propuesta firmada. Si fuera B, el mensaje cambia: «el IVA ya estaba incluido, no falta nada».

## 5. Qué confirmar con el contador

1. **Precio neto o con IVA:** si «USD 800» incluye IVA, y cómo lo interpreta frente a la propuesta firmada. Define A o B.
2. **Art. 62, alícuota adicional por pago en divisas o criptoactivos:** si hoy se aplica, a qué porcentaje y si el Ejecutivo la fijó. El recargo aparece en el texto vigente según las fuentes, pero no hallé decreto que lo fije.
3. **IGTF:** que no aplica, porque el estudio no es sujeto pasivo especial y el cobro fue por billetera. Preguntar también por la recategorización de contribuyentes que, según la nota de [Criptonoticias](https://www.criptonoticias.com/regulacion/5-claves-entender-impuestos-criptomonedas-venezuela/), el SENIAT habría empezado en noviembre de 2026. Mi fuente no confirma los detalles. Hay que verificar que el estudio no haya sido calificado.
4. **Normativa de factura:** si hoy rige la 0071 y la 00093 entra el 19-abr-2027 ([Gálac](https://galac.com/galac-blog/facturacion-en-venezuela-2026-la-maquina-fiscal-deja-de-ser-obligatoria-nueva-providencia-snat-2026-00093-ve/)). Y qué leyenda de moneda y tasa debe llevar la factura de formato libre.
5. **Fecha de la tasa y del hecho imponible:** entrega y pago el 23-dic contra emisión el 24-dic.
6. **Registro contable del cobro en USDT:** a qué tasa se registra el ingreso, cómo se trata la diferencia de cambio, y la declaración de ISLR de ingresos en criptoactivos ([El Diario, 12-mar-2026](https://eldiario.com/2026/03/12/ingresos-por-criptomonedas-tambien-deben-declararse-en-el-islr-ante-el-seniat/)).
7. **Saldo de USD 128:** cómo facturar y cobrar el faltante, y si se emite una sola factura o una por cobro. Conviene guardar el hash de la transacción y la fecha y hora de recepción.
8. **Reforma del IVA en curso:** que no cambie nada para operaciones de diciembre. No ha sido sancionada, y entraría 60 días después de publicarse.

**Pendientes por verificar:** la tasa BCV en bcv.org.ve y el texto oficial del art. 62 y de las providencias. Todo salió de fuentes secundarias, y varias páginas no cargaron completas.
