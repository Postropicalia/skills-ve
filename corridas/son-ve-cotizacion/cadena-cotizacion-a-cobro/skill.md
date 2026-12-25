**Supuestos y variantes**

| Dato que falta | Supuesto usado | Variante |
|---|---|---|
| ¿Los 4.000 USD incluyen IVA? | No lo incluyen. Se suma 16 %. | Si lo incluyen, la base es 4.000 ÷ 1,16 = 3.448,28 USD. Todas las cifras de abajo cambian. |
| ¿El cliente es sujeto pasivo especial? | Sí. Tú viste la notificación, así que la trato como comprobada por ti. Yo no la he visto. | Si ya no es especial (hay revocatorias de oficio por correo), no retiene y paga 4.640 USD completos. |
| ¿Quién cotiza es especial? | No, eres ordinario. No hay IGTF, ni en Zelle ni en bolívares. | Si fueras especial, el IGTF sería 3 % de lo pagado en divisas: 69,60 USD sobre la Zelle de 2.320 USD. |
| ¿Sobre qué parte recae la retención? | Se reparte en proporción: 240 USD en cada pago. | Toda en el pago en bolívares: la Zelle entra completa (2.320 USD) y el segundo pago entra por 1.840 USD (4.640 − 480 − 2.320). |
| Fecha de la Zelle | Entra entre hoy y el 30-dic-2026, o sea en diciembre. | Si entra en enero, la factura del anticipo y su IVA pasan a enero. |
| Fecha del segundo pago | Mediados de enero de 2027, sin día fijo. | La tasa de ese día cambia los bolívares, no los dólares. |
| Cliente persona jurídica | Sí. | Si fuera persona natural, no habría la retención de ISLR de abajo. |

**Tasa usada.** Hoy 24-dic no es día hábil bancario. Leí con `ve-base/scripts/tasa_bcv.py`: Bs 949,2226 por USD, fecha valor 2026-12-28, leída el 2026-12-24 a las 11:48. Es la que vale para el IVA de un hecho de hoy (Ley de IVA, art. 25, norma IMP-04). El script marcó que no pudo verificar el certificado del sitio, así que confirma la cifra en [bcv.org.ve](https://www.bcv.org.ve/). La tasa del día hábil anterior fue Bs 948,9664 (fecha valor 2026-12-23, vía [bcv.today](https://bcv.today/api/v1/history/2026-12-24.json), que no es el BCV). Cada bolívar de abajo es una estimación con la tasa del 28-dic. Para el segundo pago la tasa es la del día en que pagues y la uso solo como ejemplo.

---

## 1. Cotización para enviar hoy

**COTIZACIÓN N.º [____]. Fecha: 24-dic-2026. Válida hasta el 31-dic-2026.**
Emisor: [razón social], RIF [____]. Cliente: [razón social], RIF [____], domicilio [____].

| Concepto | USD | Bs de referencia |
|---|---|---|
| Rediseño de sitio web (base) | 4.000,00 | 3.796.890,40 |
| IVA 16 % | 640,00 | 607.502,46 |
| **Total** | **4.640,00** | **4.404.392,86** |

- **Anticipo, 50 % por Zelle:** 2.320,00 USD (base 2.000 + IVA 320). Se paga en dólares.
- **Saldo, 50 % por transferencia en bolívares al entregar (mediados de enero):** 2.320,00 USD, pagados en bolívares a la tasa oficial del BCV del día del pago. Con la tasa de ejemplo equivalen a Bs 2.202.196,43.
- **Retención de IVA:** el cliente retiene el 75 % del IVA, o sea 480 USD en total, 240 USD en cada pago. No es un descuento: va a la cuenta del SENIAT.
- **Bolívares:** son una referencia, no un precio. Se fijan con la tasa del BCV del día de cada pago.
- **Vigencia:** hasta el 31-dic-2026. Hay reformas tributarias sancionadas el 21-dic-2026 que aún no están en Gaceta, y la fecha corta que usa el skill es la de las filas de normas que citan lo vigente hoy.
- **Descuento:** ninguno.

## 2. Qué debe decir la factura

Son dos facturas, una por cada cobro. La del anticipo sale a más tardar dentro del mes en que entra la Zelle, o sea el 31-dic-2026 si entra en diciembre. La del saldo sale a más tardar dentro del mes en que cobras, o sea enero.

**Contenido obligatorio, que rige hasta el 18-abr-2027 (Providencia 00071):**
- La palabra «factura», numeración consecutiva y número de control.
- Datos y RIF de quien emite y de quien compra, fecha y datos de la imprenta.
- Descripción del servicio.
- Base, IVA al 16 % **en partida separada** y total.
- Como el precio se pactó en dólares, las dos cantidades (USD y Bs), con el total y el tipo de cambio aplicado.
- Sin renglón de IGTF.

| | Factura 1 (anticipo, Zelle) | Factura 2 (saldo, bolívares) |
|---|---|---|
| Descripción | Rediseño de sitio web, anticipo 50 % | Rediseño de sitio web, saldo 50 % |
| Base | 2.000,00 USD = Bs 1.898.445,20 | 2.000,00 USD = Bs [2.000 × tasa del día] |
| IVA 16 % | 320,00 USD = Bs 303.751,23 | 320,00 USD = Bs [320 × tasa del día] |
| Total | 2.320,00 USD = Bs 2.202.196,43 | 2.320,00 USD = Bs [2.320 × tasa del día] |
| Tasa | 949,2226, fecha valor 2026-12-28 (estimación hasta que entre el pago) | La del día del hecho imponible: lo primero entre pago, entrega o factura |

El IVA debe ir discriminado, el RIF correcto y la factura completa. Si falla alguno de esos puntos, el cliente retiene el 100 % del IVA (640 USD) en vez del 75 % (480 USD). Con la tasa de ejemplo, la factura 2 daría Bs 1.898.445,20 de base, Bs 303.751,23 de IVA y Bs 2.202.196,43 de total.

Los datos del cliente deben coincidir con los de la notificación. Yo no emito ni numero nada: la emites tú, con tu imprenta.

## 3. Cuánto te van a retener

Retención de IVA = 75 % × 640 = **480 USD** (Providencia SNAT/2025/000054). Se practica al pagar, sin importar el medio, así que también en la Zelle.

| | Anticipo (Zelle) | Saldo (bolívares) | Total |
|---|---|---|---|
| Base | 2.000,00 | 2.000,00 | 4.000,00 |
| IVA 16 % | 320,00 | 320,00 | 640,00 |
| Total facturado | 2.320,00 | 2.320,00 | 4.640,00 |
| Retención 75 % del IVA | 240,00 | 240,00 | 480,00 |
| **Te entra** | **2.080,00 USD** | **2.080,00 USD** | **4.160,00 USD** |
| En bolívares (tasa de ejemplo) | no aplica, es Zelle | Bs 1.974.383,01 | |
| Retención en bolívares (tasa de ejemplo) | Bs 227.813,42 | Bs 227.813,42 | Bs 455.626,85 |

- La retención se entera en bolívares y es dinero del SENIAT, no tuyo, pero tampoco es una pérdida. Se resta de tu cuota de IVA del período con el comprobante. Lo que sobre pasa a los períodos siguientes.
- Tu IVA a pagar baja en esos 480 USD. Con el 25 % restante, 160 USD, cobras IVA efectivo.
- **Variante de ISLR, fuera de la cifra principal.** Si tu cliente es persona jurídica y te retiene 2 % por servicio (Decreto 1.808, art. 9 num. 11): 80 USD si la base es 4.000 USD, o 92,80 USD si incluye el IVA. Entonces te entraría 4.080 USD o 4.067,20 USD en total. Si lo clasifican como honorario no mercantil, 5 %: 200 USD, y te entra 3.960 USD. Esa base y esa clasificación no están comprobadas. Pregunta al contador. El cliente debe darte comprobante de esa retención.
- **Variante municipal.** Si el cliente está en Libertador (Caracas) y la alcaldía lo califica como especial, retiene 1,25 % del pago: 58 USD sobre 4.640 USD. Fuera de Libertador no leí la regla.
- **Calendario.** El calendario de 2027 para enterar no estaba publicado el 24-dic-2026. No doy el día de enero. La retención del anticipo cae en la quincena del 16 al 31 de diciembre, y la del saldo en la quincena en que pague el cliente, hasta el 15 o desde el 16 de enero.

## 4. Cómo cobras cada parte y qué comprobante pides

**Pago 1, anticipo, Zelle: 2.320 USD, de los que te entran 2.080 USD.**
- Antes de entregar el servicio, pide:
  - la **captura de la Zelle** con fecha, monto y titular, y el número de confirmación;
  - el **comprobante de retención de IVA** por 240 USD.
- La retención no cambia si el pago es en dólares.
- Sin IGTF, porque tú no eres especial.
- Factura 1 el mismo día del cobro, y a más tardar el último día hábil del mes.

**Pago 2, saldo, transferencia en bolívares al entregar: 2.320 USD de valor, de los que te entran 2.080 USD.**
- El monto en bolívares es 2.080 × tasa BCV del día del pago. Con la tasa de ejemplo, Bs 1.974.383,01. Se paga la retención de 240 USD aparte, con ese mismo valor en bolívares.
- Pide:
  - la **referencia de la transferencia** con fecha y monto;
  - el **comprobante de retención**.
- El comprobante de retención llega a más tardar en los dos primeros días hábiles del período siguiente al pago. Cuando dos comprobantes caen en períodos distintos, son dos comprobantes distintos.
- Anota como cobrado solo lo que tenga comprobante. Lo que se diga de palabra queda como «declarado».
- Si pagan una tasa distinta de la de la factura, la diferencia puede exigir nota de débito o de crédito. Eso no está comprobado y va a validar.

Para el pago 2, fija por escrito en la cotización que el bolívar es referencia a la tasa del día del pago. Así evitas disputas sobre cuál tasa aplica.

---

## Mensaje de WhatsApp

<<<MENSAJE
Hola, te paso la cotización del rediseño de tu sitio web: 4.000 USD + IVA 16 % (640 USD) = 4.640 USD. Pago: 50 % de anticipo por Zelle (2.320 USD) y 50 % en bolívares por transferencia al entregar, a mediados de enero, a la tasa BCV del día del pago. Como tu empresa es sujeto pasivo especial, retienen el 75 % del IVA: 240 USD en cada pago, y nos entregan el comprobante de retención. La cotización vale hasta el 31-dic-2026. ¿Me envías la notificación vigente del SENIAT?
MENSAJE>>>

(90 palabras. Es la única petición.)

---

## Fuentes de cada cifra (todas comprobadas el 2026-12-24)

| Cifra | Fuente |
|---|---|
| IVA 16 % (IMP-01), partida separada (IMP-05), hecho imponible, tasa del día del hecho (IMP-02, IMP-04) y plazo de factura (IMP-36) | [Gaceta 6.507 extraordinaria, Ley de IVA](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) |
| Retención de 75 % o 100 % (IMP-22), al pagar (IMP-23), comprobante en dos días hábiles (IMP-25), cómo se recupera (IMP-26) | [Gaceta 43.171, Providencia SNAT/2025/000054](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) |
| Retención en bolívares (IMP-28), sanción al agente (IMP-29) | [Gaceta 6.507, Código Orgánico Tributario](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) |
| Calendario 2027 sin publicar (IMP-27) | [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf) |
| Quién es sujeto pasivo especial (C-02) | [Gaceta 43.485, Providencia 00099](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) |
| Sin IGTF si quien cobra no es especial (IMP-10); 3 % si lo fuera (IMP-12) | [Gaceta 6.687, Ley de IGTF](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf); [Finanzas Digital, Decreto 4.972](https://finanzasdigital.com/gaceta-6821-decreto-4972/) |
| Contenido de la factura (IMP-30) y dos monedas (IMP-31) | [Pandectas Digital, Providencia 00071](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) |
| Cambio de norma de facturas el 19-abr-2027 (IMP-33) | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) |
| Pactar y pagar en divisas (C-03) | [Gaceta 6.405, Convenio Cambiario 1](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf) |
| Pago en bolívares a la tasa del día del pago (C-04) | [Ley del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) |
| Tasa BCV, fecha valor (C-05) | [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf); lectura en [bcv.org.ve](https://www.bcv.org.ve/) |
| Días no hábiles (C-06) | [Calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) |
| Reformas del 21-dic-2026 (C-07; solo pista, no se usan como norma) | [La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/) |
| ISLR 2 % y 5 % (IMP-40, IMP-41) | [Decreto 1.808, vía IVECOFI](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) |
| Retención municipal 1,25 % (IMP-44) | [Ordenanza de Libertador](https://caracas.sigat.net/documentos/ordenanzas/n_5001_b_ordenanza_de_impuesto_sobre_actividades_economicas_de_industria_comercio_y_servicios.pdf) |

## Validar (el contador, por orden de cuánto mueve el resultado)

1. Que la notificación del cliente esté vigente. Esa condición decide si retiene 480 USD o nada.
2. Si el IVA nace por la parte del anticipo o por el total. Yo supuse la parte cobrada, y eso no está comprobado en el texto de la ley.
3. Si el precio de 4.000 USD incluye o no el IVA. Aquí lo traté como que no.
4. La retención de ISLR: base (con o sin IVA) y clasificación (servicio 2 %, honorario 5 %).
5. Cómo quedan las retenciones y las sanciones con las reformas sancionadas el 21-dic-2026.
6. Qué tasa corresponde y si una diferencia entre la tasa de la factura y la del pago obliga a nota de débito o de crédito.
7. La parte de la retención que sale de cada pago, si tú y el cliente acuerdan otra repartición.
8. Cómo entra la retención en la moneda del comprobante cuando el pago fue en dólares: en bolívares, por el art. 146 del Código Orgánico Tributario (IMP-28), según se entiende.

Pregunta final, la que más mueve el resultado: ¿el precio de 4.000 USD ya incluye el IVA?

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
