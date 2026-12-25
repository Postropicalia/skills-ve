**Hice 11 llamadas a herramientas.** Algunas cifras no pude confirmarlas en el texto oficial. Las marco abajo con "sin confirmar".

**Supuestos**
- El último dígito del RIF no lo tenemos. Doy el plazo para cada dígito y uno prudente.
- No tengo la tasa BCV de hoy. La llamo **T** (Bs. por USD). Si la administradora la tiene, multiplica cada monto en USD por T.
- IVA 16% y retención del 75%. Son de memoria y no los encontré confirmados en las fuentes: el 16% sale de la Ley del IVA y el 75% de la providencia de retenciones. Contador, por favor confirmar.
- La ferretería actúa como sujeto pasivo especial desde hoy. La notificación fue en noviembre y los nuevos umbrales rigen desde el 1 de noviembre de 2026 ([PwC, vía búsqueda](https://www.pwc.com/ve/es/assets/documentos/stl/NAC-Calendarios-de-Sujetos-Pasivos-Especiales-A%C3%B1o-2026%E2%80%8B.pdf), no pude abrirlo). Esto se confirma con el contador.

## 1. Cobro al cliente (efectivo en dólares)

| Concepto | USD |
|---|---|
| Base imponible | 500,00 |
| IVA 16% | 80,00 |
| Subtotal de la factura | 580,00 |
| IGTF 3% (percepción) | 17,40 |
| **Total a cobrar** | **597,40** |

- **Por qué el IGTF:** el cliente paga en divisas en efectivo, sin pasar por un banco, a un sujeto pasivo especial. El especial percibe el 3% el mismo día del pago ([Nayma Consultores](https://naymaconsultores.com/contribuyentes-especiales-agentes-de-percepcion-del-igtf-por-pagos-en-dolares/), que cita la Providencia SNAT/2022/000013 y la Ley del IGTF, arts. 12 y 16). La alícuota es 3% ([Código Next, 9-dic-2026](https://www.codigonext.com/recursos/igtf-factura-venezuela/)).
- **Cómo se muestra en la factura:**
  - El IGTF va en una línea aparte, con su alícuota y su monto, fuera del precio y del IVA ([Código Next](https://www.codigonext.com/recursos/igtf-factura-venezuela/)).
  - Como el precio se pactó en dólares, se muestran los USD, su equivalente en bolívares, el total y el tipo de cambio (Providencia SNAT/2011/0071, citada en esa misma página).
  - La página dice que esa regla se mantiene en la SNAT/2026/00093, que sustituiría a la 0071 en abril de 2027.
- **Variante de base:** si el contador entiende que el IGTF se calcula sobre 500 sin IVA, serían USD 15,00 y el total USD 595,00. Nayma Consultores no aclara si el IVA entra en la base, y mi fuente de 3% sobre 116 es una sola página. Recomiendo 17,40.
- **Variante de fecha:** si la condición de especial aún no estuviera vigente, no se percibe IGTF y el total es USD 580,00.
- **En bolívares:** el total en Bs. es 597,40 × T.

## 2. Pago al técnico

- **Factura:** USD 1.000 + IVA 160 = USD 1.160.
- **Retención:** 75% × 160 = **USD 120** (variante: 100% = USD 160 si la factura no cumpliera requisitos; el caso dice que sí los cumple).
- **Transferencia:** 1.160 − 120 = **USD 1.040**, que son **1.040 × T bolívares**.
  - Desglose: base 1.000 más IVA no retenido 40.
  - La tasa T es la del BCV de la fecha de pago o de la operación. Esto lo confirma el contador.
- **Por qué sí se le retiene:** que "a él nadie le retiene" no cambia nada. La obligación es de la ferretería, que ahora es agente de retención de IVA. Si no retiene, responde ella por el impuesto. La retención no le quita dinero al técnico: es IVA que luego usa como crédito.
- **Firma personal:** la Providencia SNAT/2025/000054 (Gaceta 43.171, vigente desde el 1-ago-2025) designa como agentes de retención a los especiales ([Forvis Mazars](https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/fmi-0825-providencia-agentes-de-retencion-del-iva)). Hay fuentes que discrepan sobre las firmas personales, pero eso es sobre quién retiene. El técnico, aun siendo firma personal y ordinario, es el proveedor al que se retiene.
- **Comprobante:** se le entrega el comprobante de retención de IVA. El plazo para emitirlo no lo pude confirmar, así que el contador debe verificarlo. Las normas de facturación y comprobantes cambiaron con la [SNAT/2026/00093](https://www.codigonext.com/recursos/igtf-factura-venezuela/) (Gaceta 43.484, 21-oct-2026), y no pude abrir su texto.
- **Cuándo se entera:** la factura es del 22-dic y se paga hoy 24-dic, así que cae en la quincena del 16 al 31 de diciembre. Según la tabla del calendario de SPE ([Forvis Mazars](https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/fmi-1125-calendario-de-spe-y-ar-dic-25)), la fecha depende del último dígito del RIF:

| Último dígito | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Día (enero 2027) | 3 | 15 | 4 | 11 | 7 | 10 | 8 | 2 | 9 | 14 |

  - Es lectura de una tabla sin gaceta citada, y no confirmé que esas fechas sean de enero.
  - El 2 y el 3 de enero de 2027 caen sábado y domingo, así que hay que mirar el calendario oficial.
  - **Plazo prudente sin el dígito:** pagar el primer día hábil de enero, antes del 2 al 4, y entonces el dígito deja de importar.
- **IGTF en esta operación:** no hay. Se transfiere en bolívares, y el 0% en bolívares rige desde el Decreto 4.972 ([Código Next](https://www.codigonext.com/recursos/igtf-factura-venezuela/)).

## 3. Mensaje de WhatsApp para el técnico

<<<MENSAJE
Hola, buenas. Sobre tu factura del 22 de diciembre (USD 1.000 + IVA 160): como la ferretería ahora es sujeto pasivo especial, la ley nos obliga a retener el 75% del IVA (USD 120), que enteramos al SENIAT a tu nombre. Te transferiremos USD 1.040 en bolívares a la tasa BCV del día, y te entregamos el comprobante de retención para que lo uses como crédito fiscal. No sale de tu bolsillo: es IVA que recuperas en tu declaración. ¿Te sirve que te transfiramos hoy con ese monto a la misma cuenta de siempre?
MENSAJE>>>

## 4. Para confirmar con el contador

1. **Estatus y fecha:** desde cuándo es especial la ferretería (notificación de noviembre y [SNAT/2026/00099](https://www.pwc.com/ve/es/assets/documentos/stl/NAC-Calendarios-de-Sujetos-Pasivos-Especiales-A%C3%B1o-2026%E2%80%8B.pdf), Gaceta 43.485, 22-oct-2026). Con eso se sabe si ya percibe IGTF y retiene IVA.
2. **Porcentajes:** IVA 16% y retención 75%, que no encontré confirmados.
3. **Base del IGTF:** 580 (con IVA) o 500 (sin IVA).
4. **Fecha de enteramiento:** el último dígito del RIF y el calendario oficial. Incluye la quincena del IGTF percibido y ver si el 2-4 de enero es hábil.
5. **Comprobante:** plazo y formato de emisión según la SNAT/2026/00093.
6. **Tasa BCV:** de qué fecha va la tasa para la factura y para la transferencia al técnico.
7. **ISLR:** si además hay que retener ISLR al técnico por ser servicio de persona natural. No lo investigué.
8. **Desacuerdo de fuentes:** si hay fuentes que dicen que las firmas personales dejaron de retener ([La Patilla](https://lapatilla.com/2025/07/22/seniat-deroga-norma-que-obligaba-a-firmas-personales-a-retener-iva/)). Eso afecta al técnico solo si él fuera el agente; no lo es.

No envié, facturé ni declaré nada.