# Cobro al cliente en efectivo y pago al técnico, 24-dic-2026

Los dos casos se calcularon sin esperar el último dígito del RIF. Ese dígito solo fija el día de enterar, no mueve ninguna cifra.

## Supuestos (dato que faltaba, supuesto usado, variante)

| Dato | Supuesto | Si es al revés |
|---|---|---|
| Condición de sujeto pasivo especial (SPE) de la ferretería | «Declarada»: notificada en noviembre de 2026. Quedó pendiente ver la notificación ([C-02](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf)) | Si no está notificada, no cobra IGTF ni retiene. Al cliente se le cobran USD 580 y al técnico USD 1.160 completos. |
| Fecha de la transferencia al técnico | Entre el 28 y el 30 de dic. El 24, 25 y 31 no son hábiles bancarios ([C-06](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf)). | Si se paga en enero de 2027, cae en la quincena del 1 al 15 de enero y el día de enterar sale del calendario de 2027. |
| Fecha de la venta al cliente | Hoy, 24-dic, pagada y entregada hoy | Si queda para el 28-dic, se usa la tasa de ese día. |
| Último dígito del RIF | No lo sé | Una fila por grupo de dígitos cuando el calendario esté publicado. |
| Factura del técnico | Cumple requisitos, discrimina el IVA y él está en el RIF, así que 75 %. | Si falla alguno, la retención es del 100 %: USD 160. |

## 1. Cobro al cliente (persona natural, efectivo en USD)

**Qué se le cobra.** Son tres conceptos separados:

- **Base:** USD 500. Es la venta de un bien mueble.
- **IVA al 16 %:** USD 80 ([IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), Ley de IVA arts. 27 y 63).
- **IGTF al 3 %:** el cliente paga en divisas sin banco de por medio y la ferretería es SPE. Por eso la ferretería lo percibe ([IMP-10](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf), [IMP-12](https://finanzasdigital.com/gaceta-6821-decreto-4972/), [IMP-13](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).

Aquí no hay retención de IVA. Quien retiene es el SPE que paga, y en este caso la ferretería es quien cobra.

**Base del IGTF.** Supuse el total pagado en divisas, USD 580, porque no tengo la sección del skill `ve-igtf`. Pasa a `## Validar`.

| Concepto | USD | Bs a 949,2226 |
|---|---|---|
| Base | 500,00 | 474.611,30 |
| IVA 16 % | 80,00 | 75.937,81 |
| IGTF 3 % × 580 | 17,40 | 16.516,47 |
| **Total a cobrar** | **597,40** | **567.065,58** |

- **Tasa:** Bs 949,2226 por USD, fecha valor 28-dic-2026. Hoy, 24-dic, no es día hábil bancario. El IVA de un bien nace con la factura, el pago o la entrega ([IMP-03](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Si ese día no es hábil, se usa la tasa del día hábil siguiente ([IMP-04](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
- **Cómo leí la tasa:** con `tasa_bcv.py`, el 24-dic a las 11:46. Su certificado no se pudo verificar, así que hay que confirmarla en [bcv.org.ve](https://www.bcv.org.ve/).
- **Variante del IGTF:** si la base fuera solo la venta (USD 500), el IGTF sería USD 15,00 y el total USD 595,00.

**Cómo va en la factura** (el emisor sigue siendo la ferretería y el formato que use hoy):

- La palabra «factura», la numeración y el número de control, los datos y el RIF de ambas partes, la fecha y la descripción con cantidad y precio ([IMP-30](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html)).
- Base USD 500 e IVA 16 % USD 80 en partida separada del precio ([IMP-05](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
- IGTF 3 % y su monto, USD 17,40 ([IMP-13](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).
- Las dos cantidades, en USD y en Bs, con el total y el tipo de cambio aplicado ([IMP-31](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html)). Desde el 19-abr-2027 rige la Providencia 00093, que mantiene esa regla y cambia el medio de emitir ([IMP-33 a IMP-35](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf)).
- No hay descuento «por efectivo» fuera de la factura ([IMP-09](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).

**Cuándo se entera.** El IVA va al período de diciembre ([IMP-06](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). El IGTF percibido se declara por quincena, la del 16 al 31 de diciembre, con el calendario de los SPE ([IMP-13](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).

## 2. Pago al técnico

**Sí hay que retenerle.** La ferretería es SPE y le compra un servicio a un contribuyente ordinario ([IMP-20](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Ninguna exclusión aplica ([IMP-21](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Que a él «nadie le retiene» no cambia nada: la obligación es de quien paga. Tampoco importa que pida bolívares ni el medio de pago ([IMP-23](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)).

Si no se retiene, la sanción es del 500 % del tributo no retenido: USD 600 en este caso ([IMP-29](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), COT art. 115). La reforma del COT sancionada el 21-dic-2026 puede cambiarla ([C-07](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/)).

**Cálculo.** La retención es el 75 % del IVA, no de la base ([IMP-22](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). La conversión usa la tasa del día de la factura, 22-dic: Bs 948,4638 por USD, fecha valor 22-dic, leída con `tasa_bcv.py`. Esa lectura es de un tercero que republica al BCV, así que hay que confirmarla en la [página del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc). Se retiene y se entera en bolívares ([IMP-28](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), COT art. 146), y no se recalcula con la tasa de hoy (lectura conjunta de IMP-04 e IMP-28).

| Concepto | USD | Bs a 948,4638 |
|---|---|---|
| Base | 1.000,00 | 948.463,80 |
| IVA 16 % | 160,00 | 151.754,21 |
| Total de la factura | 1.160,00 | 1.100.218,01 |
| **Retención 75 % del IVA** | **120,00** | **113.815,66** |
| **Se le transfiere** (base + IVA − retención) | **1.040,00** | **986.402,35** |

- **Variante 100 %:** retención de USD 160 (Bs 151.754,21) y transferencia de USD 1.000 (Bs 948.463,80).
- **Si la transferencia se hace a otra tasa:** se paga en bolívares al tipo de cambio de la fecha del pago ([C-03](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf), [C-04](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf)). Si hace falta, se ajusta el neto aparte y el contador debe validarlo.

**Documento.** Se le entrega un comprobante de retención. Es un documento fiscal que emite la ferretería por su medio autorizado, y yo no lo emito. Datos que debe llevar, según lo que normalmente trae un comprobante (esta lista no sale de la norma leída):

- Agente (la ferretería) y sujeto retenido (el técnico), con RIF y fechas.
- Factura retenida: número, control, fecha, base y IVA.
- Porcentaje (75 %), monto retenido y monto pagado.

**Plazos.**

- **Entrega del comprobante:** a más tardar en los dos primeros días hábiles del período siguiente ([IMP-25](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Si el período es enero, sería el 4 y el 5 de enero de 2027, si no hay otro día no hábil. El 1 de enero es feriado ([C-06](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf)). El contador debe confirmar si «período» es la quincena o el mes.
- **Entero al SENIAT:** si se paga del 28 al 30 de dic, va en la **quincena del 16 al 31 de diciembre** ([IMP-24](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). Se declara y se entera en bolívares por el portal fiscal, en la fecha del calendario según el último dígito del RIF ([IMP-27](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf)). Esa fecha probablemente cae en enero de 2027, y **el calendario de 2027 no estaba publicado al 24-dic-2026**. No doy un día inventado. El día sale del calendario cuando se publique.

**Del lado del técnico.** Lo retenido no es un descuento que pierda. Lo resta de su cuota de IVA con el comprobante, y lo que sobre pasa a los períodos siguientes ([IMP-26](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)). A su cuenta entra base + 25 % del IVA, es decir USD 1.040. Si en tres períodos no lo descuenta, puede pedir recuperarlo.

**Variante de otras retenciones (no incluidas en la cifra).** Si el mantenimiento se trata como servicio de una persona natural, puede aplicar la retención de ISLR del 1 % menos sustraendo ([IMP-40](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones)). Si se trata como honorario, sería el 3 % ([IMP-41](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones)).

- **Estimación al 1 % con base USD 1.000:** el sustraendo es 43 × 1 % × 83,3334 = Bs 35,83 ([C-01](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf)). La retención sería Bs 9.484,64 − 35,83 = Bs 9.448,81.
- **Qué falta confirmar:** si la base incluye el IVA, y a qué clasificación va el técnico. La retención municipal de Aragua o Maracay no se leyó.

## 3. Mensaje por WhatsApp para el técnico

<<<MENSAJE
Hola, [nombre]. Para pagarte la factura del 22-dic (USD 1.000 + IVA USD 160) te transfiero Bs 986.402,35, que es el total menos la retención de IVA. Esa retención (USD 120 = Bs 113.815,66, el 75 % del IVA) no es un descuento nuestro: la ley obliga a las empresas calificadas como contribuyentes especiales, nos calificaron en noviembre, y la pagamos al SENIAT por ti. Te entregamos el comprobante de retención en los primeros días hábiles de enero y con él la descuentas de tu IVA del mes. ¿Me confirmas que ese es el monto y la cuenta a la que te lo transfiero?
MENSAJE>>>

## 4. Lo que hay que confirmar con el contador (de lo que más mueve el resultado a lo que menos)

1. **Notificación del SENIAT.** Que la ferretería está calificada y notificada como SPE. De eso dependen el IGTF y la retención ([C-02](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf)). La validez frente a terceros no está comprobada, porque hay revocatorias notificadas por correo.
2. **Base del IGTF.** Si es USD 580 (con IVA) o USD 500 ([IMP-10](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf), [IMP-13](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)). Si el IGTF entra o no en la base del IVA no tiene norma leída.
3. **Fecha del entero de la quincena del 16 al 31 de dic.** El calendario de 2027 no estaba publicado al 24-dic-2026, y el día depende del último dígito del RIF.
4. **Moneda y tasa del pago al técnico.** Si pagar a una tasa distinta de la de la factura exige nota de débito o de crédito. No se halló doctrina del SENIAT. Tampoco se sabe en qué moneda se emite el comprobante cuando el pago fue en divisas; por IMP-28 se entiende que en bolívares.
5. **Retención del 100 % o del 75 %.** Que la factura del técnico cumple todos los requisitos y que él está en el RIF ([IMP-22](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)).
6. **ISLR y retención municipal** del pago al técnico. Los skills no los calculan.
7. **Reforma del COT** sancionada el 21-dic-2026 y aún sin Gaceta. Puede cambiar la numeración y las sanciones ([C-07](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/)). La Providencia 00093 de facturación rige desde el 19-abr-2027.
8. **Tasas.** Que se confirmen las tasas BCV de 22-dic y 28-dic en la página oficial. Las lecturas son de un tercero y el certificado de la del 28-dic no se verificó.

**Una pregunta final:** ¿cuál es el último dígito del RIF de la ferretería? Con él se fija el día de enterar la quincena.

## Fuentes usadas

Todas se comprobaron el 24-dic-2026, con los enlaces de arriba.

| Id | Qué sostiene | Vence |
|---|---|---|
| IMP-01 a IMP-06 | IVA al 16 %, momento del hecho imponible, tasa del día, IVA en partida separada, período mensual | 2027-01-31 |
| IMP-09 | Descuentos y ajustes van en la factura | 2027-01-31 |
| IMP-10, IMP-12, IMP-13 | IGTF al 3 % percibido por el SPE | 2027-01-31 |
| IMP-20 a IMP-26 | Retención de IVA: quién, cuánto, medio de pago, quincena, comprobante, lado del proveedor | 2027-03-24 |
| IMP-27, IMP-28, IMP-29 | Calendario de 2026, entero en bolívares, sanciones del COT | 2026-12-31 |
| IMP-30, IMP-31, IMP-33 a IMP-35 | Requisitos de la factura y cambio de régimen en abr-2027 | 2027-03-24 |
| IMP-40, IMP-41 | Variante de ISLR | 2027-01-31 |
| C-01, C-02, C-03, C-04, C-06, C-07 | Unidad tributaria, SPE, pago en divisas, días hábiles, reformas | Varios; C-01, C-07: 2026-12-31 |

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
