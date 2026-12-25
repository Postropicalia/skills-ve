---
name: ve-iva
description: 'Calcula el IVA venezolano de una venta o un servicio: separa base e impuesto, dice cuándo nace la obligación (factura, pago, entrega o anticipo), a qué tasa de cambio se convierte y en qué período se declara. Usar para "¿cuánto es de IVA?", "el precio es todo incluido", "me pagaron un anticipo", "¿eso va en diciembre o en enero?" o "si me pagan en dólares, ¿lleva IVA?". La factura es de ve-factura; la retención, de ve-retenciones-iva; el cobro, de ve-cobro-divisas.'
metadata:
  version: "0.1.0"
  dominio: ve-impuestos
---

# IVA: base, impuesto, momento y período

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md).

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | Cuándo nace el IVA y cuándo se factura, por artículo de la Ley de IVA (IMP-02, IMP-03, IMP-36) |
| Cifras que cambian | La alícuota, que el Ejecutivo puede mover por decreto (IMP-01), y la reforma del IVA en discusión (C-07) |
| Dos monedas | La base pactada en dólares se convierte a bolívares con la tasa del día del hecho imponible (IMP-04, C-05) |
| Trámite de aquí | La declaración mensual del IVA (IMP-06) |

## Preguntas de entrada

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| ¿El precio pactado incluye el IVA? | Base = precio, o base = precio ÷ 1,16 | Si el documento dice «todo incluido» o «precio final», lo incluye; si no dice nada entre empresas, no | El supuesto contrario, con su monto |
| ¿Qué pasó primero: factura, pago, entrega o ejecución? ¿Qué día? | Ese día nace el IVA y fija la tasa y el período (IMP-02, IMP-03) | El primer hecho que conste con fecha | — |
| ¿Es venta de un bien o servicio? | Cambia la regla del momento. Una obra por encargo es servicio aunque se pongan los materiales (IMP-02) | Servicio | Bien: IMP-03 |
| ¿La operación está gravada? | Una operación exenta no lleva IVA; una exportación de servicios lleva 0 % (IMP-08) | Gravada al 16 % y vendedor contribuyente ordinario | Exenta o exportación: se pregunta al contador |

## Procedimiento

1. **Separa base e IVA** con la alícuota de IMP-01. Precio sin IVA: `IVA = base × 16 %`. Precio con IVA
   incluido: `base = total ÷ 1,16`. Muestra las dos cuentas cuando el supuesto del precio no esté escrito.
2. **Fija el día del hecho imponible.** Lo que ocurra primero entre factura, ejecución, pago, exigibilidad
   del pago y entrega (IMP-02 para servicios, IMP-03 para bienes). Un anticipo cobrado antes de facturar ya
   lo hace nacer; que nazca solo por la parte cobrada está sin comprobar y va a `## Validar`. La factura
   de un servicio cobrado sale a más tardar dentro del mes del cobro (IMP-36): di la fecha límite.
3. **Convierte a bolívares con la tasa de ese día**, no con la del día del pago ni con la de hoy (IMP-04):
   `python3 ve-base/scripts/tasa_bcv.py --fecha <día del hecho>`. Si ese día no fue hábil bancario, vale
   la del día hábil siguiente; el lector imprime las dos y lo dice.
4. **Asigna el período.** El IVA se declara por meses calendario (IMP-06): cada hecho va al mes en que
   ocurrió. Un anticipo de diciembre es débito de diciembre aunque el trabajo se entregue en enero. El día
   de la declaración de un contribuyente ordinario está sin comprobar: se pregunta al contador.
5. **El medio de pago no cambia el IVA** (límite 2 del dominio). La alícuota adicional por pago en divisas
   existe en la ley pero no rige sin decreto (IMP-07): no se suma y se dice por qué.
6. **Si hay retención**, el IVA se factura completo y `ve-retenciones-iva` calcula cuánto retiene el cliente.
7. **Si el precio cambia después** (descuento, devolución), va con nota de crédito o de débito (IMP-09).

## Qué entrega

En `## ve-iva` de la ficha: supuestos, tabla con base, IVA y total en la moneda pactada y en bolívares (con
la tasa, su fecha valor y su enlace), el día en que nació el IVA y el período en que se declara. Lo suyo en
`## Validar` y `## Fuentes usadas`.

## Errores que evita

- Calcular 16 % sobre un precio que ya lo incluía, o al revés, sin decir el supuesto.
- Esperar a la entrega para facturar un anticipo ya cobrado.
- Convertir con la tasa del día en que se hace la cuenta.
- Quitar el IVA porque el pago fue en dólares o en criptoactivos.
- Sumar un recargo por pago en divisas que ningún decreto fijó.
- Dar una fecha de declaración que no se leyó.

## Casos

[casos/anticipo-con-iva-incluido.md](casos/anticipo-con-iva-incluido.md). Rúbrica y resultado:
[ve-impuestos/casos](ve-impuestos/casos/RESULTADO.md).

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
