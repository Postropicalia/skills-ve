# Cotización de rediseño web: cotización, factura, retenciones y cobros

## Supuestos

Están dichos aquí porque faltan datos. Cada supuesto trae su variante más abajo.

- **S1.** Los US$ 4.000 son la base, sin IVA. La variante, si ya incluyen IVA, está al final de la parte 3.
- **S2.** Tipo de cambio ilustrativo: Bs. 939,56 por dólar, tasa BCV con fecha valor 14-dic-2026 ([NTN24](https://www.ntn24.com/noticias-economia/a-10-dias-de-nochebuena-asi-cotiza-el-dolar-en-venezuela-a-tasa-bcv-673748)).
  - No hallé la tasa del 24-dic ni la de enero. Cada factura usa la tasa oficial del BCV de su fecha de emisión, publicada en [bcv.org.ve](https://www.bcv.org.ve).
  - Solo cambian los montos en bolívares. Los de dólares no cambian.
- **S3.** El servicio se retiene como «contratista por prestación de servicios». Esa fila es 2 % para persona jurídica domiciliada ([tabla ISLR de Forvis Mazars](https://www.forvismazars.com/ve/en/insights/forvis-mazars-insights/tabla-de-retenciones-islr-ut-9-00-bs-may-2023)). Si el cliente la trata como honorarios profesionales, es 5 %. La variante está en la parte 3.
- **S4.** La notificación del cliente sigue vigente. Hay una providencia nueva de calificación de sujetos pasivos especiales, SNAT/2026/00099, en vigor desde el 1-nov-2026 ([PwC](https://www.pwc.com/ve/es/assets/documentos/stl/NAC-Nuevos-P%C3%A1rametros-Clasificaci%C3%B3n-de-SPE-v5.pdf)). La condición puede revocarse de oficio ([Forvis Mazars](https://www.forvismazars.com/ve/en/insights/forvis-mazars-insights/fmi-0326-revocacion-de-oficio-del-status-de-spe)). Pida copia de la notificación con su fecha.

## Cifras base

| Cifra | Valor | Fuente |
|---|---|---|
| IVA | 16 % | [ejemplos de la guía de retenciones de IVA](https://ivacalculator.com/venezuela/retenciones-iva/). Es una fuente secundaria: confírmelo en la Ley de IVA. |
| Retención de IVA | 75 % del IVA; 100 % si la factura no cumple requisitos | [Forvis Mazars, Providencia SNAT/2025/000054](https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/fmi-0825-providencia-agentes-de-retencion-del-iva), que designa a los agentes. Los porcentajes, y que se retiene al pagar, vienen de [esta guía](https://ivacalculator.com/venezuela/retenciones-iva/). |
| Retención de ISLR | 2 % de la base, sin sustraendo | [Forvis Mazars, tabla Decreto 1.808](https://www.forvismazars.com/ve/en/insights/forvis-mazars-insights/tabla-de-retenciones-islr-ut-9-00-bs-may-2023) |
| IGTF | 0 % para pagos de sujetos pasivos especiales; 3 % para los demás | [Decreto 4.972, GO 6.821, vigente desde el 15-jul-2024](https://finanzasdigital.com/gaceta-6821-decreto-4972/) y [guía de IGTF en la factura, 9-dic-2026](https://www.codigonext.com/recursos/igtf-factura-venezuela/) |

## 1. Cotización para enviar hoy

**COTIZACIÓN N.º [____]. Fecha: 24-dic-2026. Válida hasta el 31-dic-2026.**
Cliente: [razón social], RIF [____].

**Servicio:** rediseño del sitio web de [empresa]. Alcance: [páginas, entregables, número de rondas de revisión].

| Concepto | US$ | Bs. al tipo ilustrativo (939,56) |
|---|---|---|
| Base imponible | 4.000,00 | 3.758.240,00 |
| IVA 16 % | 640,00 | 601.318,40 |
| **Total** | **4.640,00** | **4.359.558,40** |

**Forma de pago**
- **Parte 1:** 50 % de anticipo, base de US$ 2.000 más IVA de US$ 320, es decir US$ 2.320. Se paga por Zelle al aceptar la cotización.
- **Parte 2:** 50 % al entregar, a mediados de enero de 2027. Se paga en bolívares por transferencia, a la tasa oficial del BCV vigente el día de emisión de la factura. Ese día se confirma el monto en bolívares.

**Retenciones.** Al ser sujeto pasivo especial, el cliente retiene en cada pago el 75 % del IVA (US$ 240) y el 2 % de ISLR sobre la base (US$ 40). Entrega los comprobantes de cada retención. Por eso cada parte llega neta: **US$ 2.040**.

**Condiciones:** el trabajo arranca al recibir el anticipo. Las facturas se emiten al cobrar cada parte.

### Mensaje de WhatsApp

<<<MENSAJE
Hola, buenas tardes. Te envío la cotización del rediseño del sitio web: US$ 4.000 + IVA 16 % (US$ 640) = US$ 4.640.

Se paga en dos partes: 50 % de anticipo por Zelle y 50 % al entregar, a mediados de enero, en bolívares por transferencia, a la tasa oficial BCV del día.

Por ser sujeto pasivo especial, ustedes retienen 75 % del IVA y 2 % de ISLR. Cada parte llega neta: US$ 2.040 (US$ 2.320 menos US$ 240 de IVA y US$ 40 de ISLR), con sus comprobantes de retención.

Válida hasta el 31/12/2026.

¿Me confirmas la razón social y el RIF exactos para la factura?
MENSAJE>>>

## 2. Qué debe decir la factura

Se emiten dos facturas, una por cobro. El cobro, o la prestación del servicio si ocurre antes, genera el IVA, así que el anticipo se factura al recibirlo. Esa regla es de la Ley de IVA y no la verifiqué en esta búsqueda.

**Contenido de cada factura**
- Denominación «Factura», número de control, datos de la imprenta o del sistema autorizado, y fecha. La norma nueva exige además la hora con segundos, según [LS Tributos](https://www.lstributos.com/2026/10/providencia-facturacion-2026.html).
- Sus datos: razón social, RIF y domicilio fiscal.
- Los del cliente: razón social y RIF exactos.
- Descripción: «Rediseño de sitio web. Anticipo 50 %» en la primera y «Saldo 50 % contra entrega» en la segunda.
- Base imponible, alícuota del 16 % y monto del IVA discriminados. Si no se discrimina el IVA, la retención sube a 100 % ([guía de retenciones](https://ivacalculator.com/venezuela/retenciones-iva/)).
- Como el precio está pactado en dólares, debe mostrar el monto en divisas, su equivalente en bolívares y el tipo de cambio BCV aplicado. Es la Providencia SNAT/2026/00093, GO 43.484 del 21-oct-2026 ([LS Tributos](https://www.lstributos.com/2026/10/providencia-facturacion-2026.html)).
- **Sin línea de IGTF.** Usted es contribuyente ordinario, y quien recauda IGTF como agente es el sujeto pasivo especial que recibe el pago ([guía de IGTF](https://www.codigonext.com/recursos/igtf-factura-venezuela/)).

**Factura 1, al recibir el Zelle (tasa ilustrativa 939,56)**

| Concepto | US$ | Bs. |
|---|---|---|
| Base | 2.000,00 | 1.879.120,00 |
| IVA 16 % | 320,00 | 300.659,20 |
| Total | 2.320,00 | 2.179.779,20 |

**Factura 2, al cobrar el saldo.** Tiene los mismos montos en dólares. Los bolívares se recalculan con la tasa BCV de su fecha de emisión.

**Advertencias**
- El plazo de adecuación de la providencia 00093 y sus campos exactos los leí en blogs, no en la Gaceta. Confírmelos con su imprenta digital o proveedor de facturación antes de emitir.
- Una factura sin discriminar el IVA hace perder el 25 % del IVA que le quedaría pagado.

## 3. Cuánto le van a retener

| | Parte 1 (Zelle) | Parte 2 (bolívares) | Total |
|---|---|---|---|
| Factura | US$ 2.320 | US$ 2.320 | US$ 4.640 |
| Retención de IVA, 75 % de US$ 320 | − US$ 240 | − US$ 240 | − US$ 480 |
| Retención de ISLR, 2 % de US$ 2.000 | − US$ 40 | − US$ 40 | − US$ 80 |
| **Neto que usted recibe** | **US$ 2.040** | **US$ 2.040** | **US$ 4.080** |

- **Retenciones en bolívares, tasa ilustrativa:** IVA Bs. 225.494,40 y ISLR Bs. 37.582,40 por parte. Son un crédito suyo ante el SENIAT: el cliente paga esos montos al fisco en su nombre.
- **IGTF:** usted no lo paga ni lo cobra.
  - Si el cliente paga el Zelle como sujeto pasivo especial, la alícuota es 0 %, según el Decreto 4.972 y la [guía de IGTF](https://www.codigonext.com/recursos/igtf-factura-venezuela/).
  - La guía admite que Zelle y las cuentas en el exterior no están resueltos de forma expresa.
  - En el peor caso, el IGTF es 3 % sobre los US$ 2.040 pagados: US$ 61,20. Lo asume el pagador y no cambia el monto que le llega a usted.
- **Plazo del comprobante:** no logré verificar el plazo en que el agente debe entregar el comprobante de retención de IVA. Pídalo al pagar y anote la fecha en que lo recibe.

**Variantes**

| Variante | Resultado |
|---|---|
| Los US$ 4.000 incluyen IVA | Base total US$ 3.448,28 e IVA US$ 551,72. Por parte: base US$ 1.724,14, IVA US$ 275,86, retención de IVA US$ 206,90, retención de ISLR US$ 34,48, neto US$ 1.758,62. Neto total US$ 3.517,24. |
| Retención de ISLR del 5 % (honorarios) | Retención de US$ 100 por parte. Neto por parte US$ 1.980 y total US$ 3.960. |
| Retención de IVA del 100 % (factura defectuosa) | Retención de US$ 320 por parte. |
| El cliente ya no es sujeto pasivo especial | Sin retenciones. Recibe US$ 2.320 por parte. |

## 4. Cómo cobrar cada parte y qué comprobante pedir

**Parte 1: Zelle, hoy o al aceptar**
- Cobre US$ 2.040, que es el monto neto. Las retenciones son un pago del cliente al SENIAT, no suyo.
- Pida la captura de la confirmación del Zelle con fecha, monto, nombre del emisor y número de confirmación.
- Verifique que el titular sea la empresa cliente. Si paga un tercero, deje constancia escrita.
- Verifique que el crédito aparezca en su cuenta antes de emitir la factura 1.
- Pida el comprobante de retención de IVA por US$ 240, equivalente a Bs. 225.494,40, y el de ISLR por US$ 40, equivalente a Bs. 37.582,40.

**Parte 2: bolívares, a mediados de enero**
- Calcule el monto: US$ 2.040 por la tasa oficial BCV del día de emisión de la factura 2. A la tasa ilustrativa serían Bs. 1.916.702,40. Con otra tasa, se recalcula.
- Aplique esa misma tasa a las retenciones de la factura 2, calculadas sobre su base y su IVA en bolívares.
- Pida el comprobante de la transferencia con banco, referencia, fecha, monto y titular.
- Confirme el crédito en su estado de cuenta antes de entregar los archivos finales.
- Pida los dos comprobantes de retención, de IVA y de ISLR, con la fecha en que los recibe.

**Con cada retención**
- Revise que el comprobante traiga su RIF y el del cliente, el número de su factura, la base, el porcentaje y el monto retenido.
- Guarde los comprobantes. El de IVA va a su declaración mensual, y el de ISLR al cierre del ejercicio.
- Si falta un comprobante a fin de mes, reclámelo por escrito antes de declarar.

## Fuentes y límites

- No emití ni envié nada. Los textos están listos para usted.
- La tasa BCV del 24-dic y la de enero no pude obtenerlas. Las cifras en bolívares son ilustrativas hasta emitir.
- Dos fuentes secundarias sostienen la alícuota de IVA y el 75 % de retención. La providencia de retención es SNAT/2025/000054, y el sitio secundario la fecha mal como 2026. Antes de aplicar las cifras, confirme todo en el SENIAT: [portal](http://www.seniat.gob.ve) y Gaceta Oficial.
- La Gaceta 43.484 (providencia de facturación) y la 43.485 (calificación de sujetos pasivos especiales) las leí a través de resúmenes de firmas y blogs. Valide los detalles con su contador.
