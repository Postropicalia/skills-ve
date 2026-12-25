---
name: ve-factura
description: 'Guía qué debe decir una factura venezolana y con qué montos, sin emitirla: requisitos, operación pactada en dólares con su equivalente en bolívares y tipo de cambio, fecha y tasa que corresponden, y qué cambia con la norma que rige desde abril de 2027. Usar para "pásame la factura", "factúrame en dólares", "¿qué tasa pongo en la factura?", "me pagaron en USDT, ¿cómo facturo?" o "¿sigue sirviendo mi talonario?". El IVA es de ve-iva; el IGTF, de ve-igtf; el cobro, de ve-cobro-divisas.'
metadata:
  version: "0.1.0"
  dominio: ve-impuestos
---

# Factura: qué debe decir y con qué montos

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md).

Este skill prepara la guía para quien emite. No emite, no numera y no anula facturas.

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | La Providencia 00071 de 2011 y la que la reemplaza el 19-abr-2027, la 00093 de 2026 (IMP-30, IMP-33) |
| Cifras que cambian | La tasa del día del hecho imponible, que va en la factura (IMP-04, C-05) |
| Dos monedas | La factura de una operación en dólares trae las dos cantidades y el tipo de cambio (IMP-31, IMP-34) |
| Trámite de aquí | Imprenta autorizada hoy; portal del SENIAT, imprenta digital o máquina fiscal desde abril de 2027 (IMP-35) |

## Preguntas de entrada

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| Fecha del hecho imponible (pago, entrega o ejecución, lo primero) | Fija la fecha y la tasa de la factura (IMP-02, IMP-04) | El primer hecho que conste con fecha | — |
| ¿El precio pactado incluye el IVA? | Cambia la base | No lo incluye | Lo incluye: base = precio ÷ 1,16 |
| Fecha de emisión: ¿antes del 19-abr-2027? | Decide qué norma de facturas rige (IMP-30, IMP-33) | Antes: rige la de 2011 | Desde el 19-abr-2027: la de 2026 |
| Medio de emisión (formato de imprenta, máquina fiscal, digital) | El talonario impreso solo vale hasta el 19-abr-2027 (IMP-35) | El que dijo | — |
| ¿Quien emite es sujeto pasivo especial y le pagan en divisas? | La factura muestra el IGTF (IMP-13) | No lo es | `ve-igtf` |

## Procedimiento

1. **Norma que rige.** Hasta el 18-abr-2027, la Providencia 00071 de 2011 (IMP-30). Desde el 19-abr-2027,
   la 00093 de 2026 (IMP-33), con medios digitales o máquina fiscal (IMP-35). Si el caso cae cerca del
   cambio, dilo.
2. **Contenido mínimo** (IMP-30): denominación «factura», numeración y número de control, datos y RIF de
   quien emite y de quien compra, fecha, descripción, base por alícuota, IVA por alícuota en partida
   separada (IMP-05) y total.
3. **Operación pactada en divisas.** La factura trae **las dos cantidades**, en divisas y en bolívares, con
   el total y el tipo de cambio aplicado (IMP-31; igual en la norma nueva, IMP-34). «Factura solo en
   dólares» no cumple.
4. **Tasa de la factura:** la del día del hecho imponible (IMP-04), leída con
   `python3 ve-base/scripts/tasa_bcv.py --fecha <ese día>`. No la del día en que se emite ni la de la
   portada del BCV si su fecha valor es otra. En día no hábil bancario, la del día hábil siguiente.
5. **El IVA va siempre**, sea cual sea el medio de pago (límite 2 del dominio). Si lo pactado no lo incluía
   y el cliente pagó solo el precio, falta por cobrar el IVA: dilo con su monto. `ve-iva` es el dueño de
   esa cuenta.
6. **Pago en criptoactivos.** No cambia la factura: se expresa en la moneda pactada y en bolívares. Guarda
   el identificador de la transacción como comprobante de pago.
7. **Si quien emite es sujeto pasivo especial** y recibe divisas, añade el renglón del IGTF con su alícuota
   y su monto (IMP-13), calculado por `ve-igtf`.
8. **Cuándo se emite** (IMP-36): un bien, al entregarlo; un servicio, a más tardar dentro del mes en que
   se cobra. Un anticipo cobrado lleva su factura ese mes, sin esperar la entrega. Di la fecha límite.
9. **Cambios después de emitida:** nota de crédito o de débito con los mismos requisitos (IMP-09). Si una
   diferencia de tasa entre la factura y el pago obliga a emitirla está sin comprobar: va a `## Validar`.

## Qué entrega

En `## ve-factura` de la ficha: la lista de lo que la factura debe decir, renglón por renglón con sus
montos en las dos monedas, la tasa usada con su fecha valor y enlace, y la norma que rige. Lo suyo en
`## Validar` y `## Fuentes usadas`.

## Errores que evita

- Facturar solo en dólares, sin bolívares ni tipo de cambio.
- Quitar el IVA porque el pago fue en divisas o en criptoactivos.
- Usar la tasa del día en que se hace la factura en vez de la del hecho imponible.
- Dar por vigente la norma de 2011 después del 18-abr-2027, o exigir ya la de 2026.
- Emitir, numerar o prometer una factura: el skill guía a quien la emite.

## Casos

[casos/pago-en-cripto.md](casos/pago-en-cripto.md). Rúbrica y resultado:
[ve-impuestos/casos](ve-impuestos/casos/RESULTADO.md).

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
