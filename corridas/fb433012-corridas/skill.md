Hice 5 llamadas a herramientas. Entrego el texto de los dos casos y no envié nada, no emití facturas ni declaré.

## Supuestos
- **Ferretería como SPE.** Tomo la notificación del SENIAT de noviembre de 2026 como «declarada». Antes de cobrar IGTF hay que ver el documento (C-02).
- **Cobro al cliente.** El IVA se suma al precio de USD 500, a la tasa del 16 %. Si «USD 500» ya lo incluyera, la base sería 500 ÷ 1,16 = USD 431,03.
- **Tasa de la venta.** Hoy, 24-dic, no es día hábil bancario (C-06). Para el IVA vale la tasa del día hábil siguiente, que es Bs 949,2226 con fecha valor 28-dic. Es estimación: el certificado de esa lectura no se verificó. Para convertir un pago valdría la tasa que pacten las partes (tasa_bcv.py, leída el 24-dic).
- **Pago al técnico.** Como la factura es del 22-dic, uso la tasa de esa fecha: Bs 948,4638 (bcv.today, que republica al BCV). La factura debería traer sus propios bolívares; si los trae, usa esos.
- **Retención.** Factura válida, técnico en el RIF y ordinario, así que 75 %. Si no cumpliera, sería 100 % (USD 160).
- **Fecha de pago.** Pago hoy. Si fuera a partir del 1-ene, cambia la quincena.

## 1. Cobro al cliente (persona natural, efectivo en dólares)
| Concepto | USD | Bs (estimación a 949,2226) |
|---|---|---|
| Base | 500,00 | 474.611,30 |
| IVA 16 % | 80,00 | 75.937,81 |
| Subtotal (precio + IVA) | 580,00 | 550.549,11 |
| IGTF 3 % sobre lo pagado en divisas | 17,40 | 16.516,47 |
| **Total a cobrar** | **597,40** | **567.065,58** |

- **Por qué IGTF.** Ustedes son SPE y reciben efectivo en divisas sin banco de por medio. El IGTF es 3 % sobre lo entregado, es decir, sobre precio más IVA, no sobre la base (IMP-10 y IMP-12). Que se sume después del IVA y no entre en su base es práctica usual, sin comprobar.
- **Retención.** No aplica: el cliente es persona natural y no es agente de retención.
- **El IVA no se quita por pagar en dólares** (IMP-04).
- **La factura (IMP-13, IMP-31, IMP-05).** Debe llevar:
  - base, IVA al 16 % y total, en dólares y en bolívares, con el tipo de cambio;
  - el IVA en partida separada del precio;
  - el IGTF en renglón aparte, con su 3 % y su monto, también en las dos monedas.
- **Emisión.** La factura de un bien se emite al entregarlo (IMP-36).
- **Normas vigentes.** Hasta el 18-abr-2027 rige la Providencia 00071 (IMP-30).
- **Variante, ferretería no SPE.** Si no tuvieran la notificación a la vista, cobran USD 580 y sin IGTF.

## 2. Pago al técnico (firma personal, ordinario, no SPE)
**Sí se le retiene.** La obligación es de ustedes, que son SPE y compran a un contribuyente ordinario. Que a él «nadie le retenga» no cambia nada, y el pago en bolívares tampoco: IMP-20, IMP-21 y IMP-23. No retener tiene sanción de 500 % del tributo no retenido (IMP-29). Esa cifra puede cambiar con la reforma del COT sancionada el 21-dic y aún sin Gaceta (C-07).

| Concepto | USD | Bs (tasa 22-dic: 948,4638) |
|---|---|---|
| Base | 1.000,00 | 948.463,80 |
| IVA 16 % | 160,00 | 151.754,21 |
| Retención 75 % del IVA | 120,00 | 113.815,66 |
| **Transferir al técnico** (base + IVA − retención) | **1.040,00** | **986.402,35** |

- **Qué recibe el técnico.** Recibe la base más el 25 % del IVA, o sea USD 1.040. Lo retenido no es un descuento perdido: lo resta de su cuota de IVA con el comprobante (IMP-26).
- **Moneda de la retención.** Se retiene y se entera en bolívares (IMP-28). Los Bs 113.815,66 salen de la tasa del hecho imponible, no de la de hoy.
- **Comprobante.** Se le entrega el comprobante de retención a más tardar en los dos primeros días hábiles del período siguiente (IMP-25). Si el período siguiente es enero, serían el lunes 4 y el martes 5 de enero de 2027, porque el 1-ene no es hábil (C-06). Hay que confirmarlo. Lo emite ustedes por su medio autorizado.
- **Datos del comprobante.** Agente (ferretería: razón social y RIF), proveedor (nombre y RIF), número y fecha de la factura, base, IVA, 75 % y monto retenido. Agrega el período y la quincena.
- **Cuándo se entera.** Lo retenido hoy cae en la quincena del 16 al 31 de dic (IMP-24), que se declara y se paga en enero de 2027.
- **El día exacto no se puede dar.** Depende del último dígito del RIF de ustedes y del calendario de 2027, que no estaba publicado al 24-dic (IMP-27). El del 2026 no sirve para enero. Sin el dígito, el cálculo completo queda igual: el dígito solo fija el día.
- **Variante, retención de 100 %.** Retención USD 160 (Bs 151.754,21) y transferencia USD 1.000 (Bs 948.463,80).
- **Variante, ISLR.** No va en la cifra principal.
  - Ustedes son persona jurídica y pagan un servicio a una persona natural: 1 % de la base menos el sustraendo (IMP-40).
  - Sustraendo: Bs 43 × 1 % × 83,3334 = Bs 35,83, con la UT de C-01.
  - Retención: Bs 9.448,80, y la transferencia bajaría a Bs 976.953,55.
  - Si fueran honorarios profesionales, sería 3 % menos sustraendo (IMP-41). Eso no se resuelve aquí.
- **Variante, retención municipal.** Depende de la ordenanza de Maracay, que no se leyó (IMP-43).

## 3. Mensaje para el técnico
<<<MENSAJE
Hola, buenas tardes. Te escribo por tu factura de diciembre (22-dic): USD 1.000 más IVA de USD 160. Como somos sujeto pasivo especial, la ley nos obliga a retener el 75 % del IVA (USD 120), aunque el pago sea en bolívares. No es un descuento: esa retención la restas de tu IVA con el comprobante que te entregamos. Te transferiríamos USD 1.040, en bolívares a la tasa oficial del BCV de la factura, y te mandamos el comprobante en los primeros días hábiles de enero. ¿A qué correo te lo enviamos?
MENSAJE>>>
(Son 85 palabras. Una sola pregunta.)

## 4. Para confirmar con el contador
1. **La notificación.** Que la ferretería sea SPE a la fecha del cobro y de este pago, con el documento a la vista. Mueve el IGTF y la retención.
2. **IGTF y IVA.** Si el IGTF entra o no en la base del IVA (sin comprobar), y si la tasa del 28-dic basta para la factura de hoy.
3. **Fecha de la retención.** Cuál es el día de enterar la quincena del 16 al 31 de diciembre y cómo cae en el calendario de 2027, con el último dígito del RIF.
4. **Tasa.** La del pago al técnico, si la factura trae sus bolívares o se usa la del 22-dic. Con la tasa del BCV oficial y no la de bcv.today.
5. **ISLR.** Si el mantenimiento es servicio (1 %) u honorario (3 %), y si la base incluye el IVA (sin comprobar).
6. **Municipio.** La retención municipal de Maracay.
7. **Reformas.** El efecto de las reformas del COT y de ISLR sancionadas el 21-dic (sanciones, numeración).

Una sola pregunta para la administradora: ¿cuál es el último dígito del RIF de la ferretería? Con él se saca el día de enterar.

## Fuentes (comprobadas el 24-dic-2026; recomprobar si vencen)
- **Retenciones y comprobante.** IMP-20 a IMP-26: Providencia SNAT/2025/000054, [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf). Vence 2027-03-24.
- **IGTF.** IMP-10: [Gaceta 6.687](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf). IMP-12: [Decreto 4.972](https://finanzasdigital.com/gaceta-6821-decreto-4972/). IMP-13: [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf). Vencen 2027-01-31.
- **IVA.** IMP-01 a IMP-05 e IMP-36: [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf). Vencen 2027-01-31.
- **Bolívares y calendario.** IMP-28 e IMP-29 (mismo enlace de la Gaceta 6.507). IMP-27: [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf). Vencen 2026-12-31.
- **ISLR.** IMP-40 e IMP-41: [Decreto 1.808](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones). IMP-43: [Gaceta 6.755](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf).
- **Facturas.** IMP-30 e IMP-31: [transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html). IMP-33: [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf).
- **Cifras comunes.** C-01 (Unidad tributaria): [Gaceta 43.140](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf). C-02 (SPE): [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf). C-05 (publicación de la tasa): [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf). C-06 (días no hábiles): [calendario BCV 2026](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf). C-07 (reformas de diciembre): [La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/).
- **Tasas.** [bcv.today 22-dic](https://bcv.today/api/v1/history/2026-12-22.json) y [bcv.org.ve](https://www.bcv.org.ve/), leídas el 24-dic-2026, 05:03 hora de Venezuela. La cifra oficial está en [la hoja del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc).