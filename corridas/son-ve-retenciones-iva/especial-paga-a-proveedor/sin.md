# Respuesta para la administradora de la ferretería (Maracay)

**Aviso sobre las fuentes.** En esta corrida no pude abrir páginas. Las normas y los porcentajes salen de mi conocimiento, con corte a mediados de 2026, y los enlaces apuntan a los portales oficiales, no a un artículo que yo haya abierto. Antes de actuar, el contador debe cotejar cada norma con la Gaceta vigente. Las cifras van en USD. Para pasarlas a bolívares uso `T`, la tasa BCV que corresponda (ver punto 4).

## Supuestos

- **IVA:** la alícuota general es 16%.
- **Calificación:** la calificación notificada en noviembre de 2026 ya surte efectos desde el 1 de diciembre de 2026. Esto lo confirma el contador.
- **Pagos:** la ferretería paga al técnico hoy o antes del 31 de diciembre. Eso cae en la segunda quincena de diciembre.
- **RIF:** no tengo el último dígito del RIF. Lo pido en el punto 4, y la fecha de pago al SENIAT puede cambiar según ese dígito.

## 1. Cobro al cliente

| Concepto | USD | Fuente |
|---|---|---|
| Base imponible | 500,00 | Dato de la administradora |
| IVA 16% | 80,00 | Ley del IVA, art. 62: https://www.seniat.gob.ve |
| Subtotal (base + IVA) | 580,00 | Cálculo |
| IGTF 3% sobre 580 | 17,40 | Decreto 4.972 (Gaceta Oficial Ext. 6.687, 25-feb-2022) y Providencia SNAT/2022/000013: https://www.seniat.gob.ve |
| **Total a cobrar en efectivo** | **597,40** | Cálculo |

**Por qué hay un tercer concepto.** Pagar en divisas en efectivo causa el IGTF. Como la ferretería ya es sujeto pasivo especial, actúa como agente de percepción. Por eso le cobra el 3% al cliente y lo declara y paga al SENIAT.

**La base del IGTF es el monto total pagado en divisas, con el IVA incluido.** No son USD 500. El error común es calcular 3% × 500 = 15.

**Cómo va en la factura** (Providencia SNAT/2011/0071, requisitos de facturación: https://www.seniat.gob.ve):
- Base imponible 500,00 y alícuota 16%.
- IVA 80,00.
- Total de la operación 580,00. Se muestra también su equivalente en Bs a la tasa BCV del día, que debe aparecer en la factura.
- El IGTF va en una línea aparte, rotulada «IGTF 3% (pago en divisas)», con su base de 580,00 y su monto de 17,40.
- El IGTF no suma a la base del IVA ni entra al débito fiscal. Se anota y se lleva por separado.
- Total pagado en divisas: 597,40.

**Variantes:**
- Si el cliente paga en bolívares, o por una vía que el contador confirme como no sujeta, no hay IGTF. Cobras 580 × T.
- Si la calificación como especial aún no surtiera efectos, tampoco se percibe IGTF y el total es 580.
- Si la tarifa del IGTF cambió en 2026, se aplica la vigente. Eso se confirma en el punto 4.

## 2. Pago al técnico

**IVA de la factura.** USD 1.000 × 16% = USD 160 (Ley del IVA, art. 62). La factura total es USD 1.160.

**Retención.** Un sujeto pasivo especial que le paga a un contribuyente ordinario retiene el **75%** del IVA. La norma es la Providencia SNAT/2015/0049, que establece el 100% solo si el proveedor no cumple requisitos o no está inscrito (https://www.seniat.gob.ve). La factura cumple los requisitos, así que:
- Retención: 160 × 75% = **USD 120**.
- Se transfiere: 1.000 + 160 − 120 = **USD 1.040**, en Bs a la tasa que corresponda. Es decir, 1.040 × T.
- La retención en Bs es 120 × T.

**Sobre «a él nadie le retiene».** La retención es obligación legal de la ferretería como agente, no una opción. Si no retiene, responde ante el SENIAT por el monto, con multa, y no puede deducir ese gasto como si hubiera cumplido. Para el técnico no es una pérdida: el IVA retenido le queda como crédito fiscal contra su propio IVA.

**IGTF.** No aplica a esta transferencia porque se paga en bolívares.

**Documento.** Se entrega un **comprobante de retención de IVA**. Debe llevar numeración correlativa con el formato AAAAMM más 8 dígitos. Debe llevar también los datos de ambas partes, el número y la fecha de la factura, la base, la alícuota, el IVA y el monto retenido. La norma es la misma providencia 0049: https://www.seniat.gob.ve. Se entrega dentro del plazo de la norma. Yo lo daría al momento del pago, y el contador confirma el plazo exacto.

**Cuándo se entera al SENIAT.** La retención nace al pagar o al abonar en cuenta, lo que ocurra primero.
- **Supuesto:** si se paga entre el 16 y el 31 de diciembre, se entera dentro de los 5 días hábiles siguientes al cierre de esa quincena.
- Contados desde el 4 de enero de 2027 (el 1 de enero es feriado), el tope sería el **viernes 8 de enero de 2027**.
- **Variante:** el calendario anual del SENIAT para sujetos pasivos especiales puede fijar el día según el último dígito del RIF. Si ese calendario difiere del supuesto, manda el calendario.
- Si la factura ya se registró contablemente en diciembre como abono en cuenta, la retención también corresponde a diciembre aunque la transferencia salga después.
- Si el banco no opera el 24 o el 31, la transferencia se acredita el siguiente día hábil.

**Variante por ISLR.** Esto no lo preguntaste, pero puede cambiar el monto a transferir. El pago por servicios a una persona natural residente puede requerir además retención de ISLR bajo el Decreto 1.808. Con un 3% supuesto serían USD 30 antes del sustraendo, y se transferirían USD 1.010 en vez de 1.040. Eso va con comprobante aparte y entero aparte. Fuente: https://www.seniat.gob.ve. El contador confirma porcentaje, sustraendo y mínimo en unidades tributarias antes de transferir.

## 3. Mensaje por WhatsApp para el técnico

El mensaje asume solo la retención de IVA. Si el contador confirma retención de ISLR, ajusta la cifra antes de enviarlo.

<<<MENSAJE
Hola, buenas tardes. Te escribo por tu factura del 22 de diciembre (USD 1.000 + IVA 16% = USD 1.160). Desde diciembre somos sujeto pasivo especial del SENIAT y por ley debemos retener el 75 % del IVA cuando pagamos a contribuyentes ordinarios. No es un descuento nuestro: es IVA que enteramos al SENIAT a tu nombre y que tú recuperas como crédito fiscal en tu declaración. Por eso te transferimos USD 1.040 en bolívares (IVA retenido: USD 120) y te entregamos el comprobante de retención. ¿Te parece bien que te lo enviemos por este mismo chat apenas hagamos la transferencia?
MENSAJE>>>

## 4. Lo que hay que confirmar con el contador

1. **Último dígito del RIF.** Define la fecha de pago de la retención y del IGTF en el calendario de especiales de 2027.
2. **Fecha de efecto de la calificación.** Hay que confirmar que rige desde el 1 de diciembre de 2026 y desde cuándo se retiene y se percibe.
3. **Alícuotas vigentes en diciembre de 2026.** Falta confirmar que el IVA general sigue en 16%, que el IGTF sigue en 3% y que no hay exoneraciones o reformas de 2026.
4. **Tasa de cambio.** Debe definirse qué tasa BCV se usa para la factura del técnico (fecha de emisión o de pago) y para el cobro al cliente.
5. **Retención de ISLR al técnico.** Hay que confirmar si aplica, con qué porcentaje y sustraendo, y si ya hay comprobante.
6. **Plazos exactos.** Hay que confirmar el plazo de entrega del comprobante de IVA y los plazos de entero del IVA retenido y del IGTF percibido (quincenales).
7. **Registro.** Falta definir cómo asentar el IGTF percibido y las retenciones en los libros y en la declaración informativa.
8. **Contrato con el técnico.** Conviene revisar si lo pactado en divisas cambia algo en el pago en bolívares.

Estimado final: cobrar **USD 597,40** al cliente, con el IGTF de 17,40 en línea aparte. Al técnico, **transferir USD 1.040 en Bs** y retener **USD 120** de IVA. Ese monto se entera hacia el 8 de enero de 2027, sujeto al calendario por dígito de RIF.
