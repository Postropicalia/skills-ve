---
name: ve-cobro-divisas
description: 'Prepara cómo cobrar en Venezuela una venta pactada en dólares: moneda, tasa oficial del día del pago, lo que entra de verdad a la cuenta por cada medio (Zelle, bolívares, efectivo, criptoactivos), comprobantes y condiciones de pago. Usar para "¿a qué tasa me lo calculas?", "te pago mitad en bolívares", "¿cuánto me entra?" o un pago mixto. El IVA es de ve-iva, la retención de ve-retenciones-iva, el IGTF de ve-igtf y la factura de ve-factura.'
metadata:
  version: "0.2.0"
  dominio: ve-impuestos
---

# Cobro en divisas: de un precio en dólares a lo que entra en la cuenta

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md) y [cifras.md](ve-base/cifras.md).

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | La moneda de pago es libre entre las partes y la referencia es la tasa oficial (C-03, C-04). Un cliente SPE retiene el 75 % del IVA (IMP-22) |
| Cifras que cambian | La tasa del BCV del día del pago, con su fecha valor (C-05). Quién es SPE (C-02) |
| Dos monedas | Precio en dólares, pago en bolívares o en divisas, factura con las dos (IMP-31) |
| Medios de pago de aquí | Zelle, efectivo en dólares, transferencia y pago móvil en bolívares, USDT: cada uno deja entrar un monto distinto |
| Trámite de aquí | El comprobante de retención que el cliente debe entregar (IMP-25) |

## Preguntas de entrada

En orden de cuánto mueven el resultado. Si falta una, usa el supuesto y da la variante.

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| ¿El precio incluye el IVA? | Cambia todo el cálculo | No lo incluye: se suma 16 % | Lo incluye: base = precio ÷ 1,16 |
| ¿Quien paga es sujeto pasivo especial, con notificación a la vista? | Retiene 75 % del IVA (IMP-22) | Lo que dijo, marcado «declarado» | Sin notificación: paga la factura completa |
| ¿Quien cobra es sujeto pasivo especial? | Percibe IGTF sobre lo pagado en divisas (IMP-10) | No lo es | Lo es: ve-igtf |
| Medio y fecha de cada pago | Fija la tasa y el comprobante | Los que propuso el cliente; fecha, hoy | — |
| ¿Quien paga es persona jurídica? ¿En qué municipio? | Puede restar ISLR (IMP-40) y retención municipal (IMP-43, IMP-44) | Persona jurídica; municipio sin retención | Con ISLR; con retención municipal |

## Procedimiento

1. **Moneda de cuenta.** El precio se pactó en dólares y puede pagarse en dólares o en bolívares
   ([C-03](ve-base/cifras.md)). Lo pagado en bolívares se convierte a la tasa oficial del BCV **del día
   del pago** ([C-04](ve-base/cifras.md)), nunca a la del día de la propuesta ni a la del paralelo.
2. **Lee la tasa.** `python3 ve-base/scripts/tasa_bcv.py --fecha <día del pago>`. Copia la línea con su
   fecha valor. Si el pago es otro día, el monto en bolívares es una estimación y se dice.
3. **Base e IVA de cada pago**, no solo del total (IMP-01). Si `ve-iva` ya escribió su sección, tómalo de ahí.
4. **Resta lo que el cliente retiene.** Si es sujeto pasivo especial: 75 % del IVA (IMP-22). No es un
   descuento: se recupera en la declaración con el comprobante (IMP-26), que debe llegar en los dos primeros
   días hábiles del período siguiente (IMP-25). En un pago mixto hay que acordar de qué parte sale lo
   retenido: por defecto se reparte en proporción y se nombra la otra opción (todo de la parte en
   bolívares, porque la retención se entera en bolívares, IMP-28).
5. **Variantes de ISLR y municipio.** Una persona jurídica que paga un servicio puede restar 2 % de ISLR a
   otra persona jurídica (IMP-40) y, según su municipio, una retención municipal (IMP-44 en Libertador).
   Van como **variante con su monto**, no dentro de la cifra principal: la base de la retención de ISLR y la
   regla de cada municipio están sin comprobar.
6. **IGTF.** Quien no es sujeto pasivo especial no lo suma a su cobro (IMP-10). Si lo es, `ve-igtf`.
7. **Una línea por medio de pago:** monto pactado, monto que entra, moneda, tasa y comprobante que se pide.
   Zelle: captura con fecha, monto y titular. Bolívares: referencia de la transferencia. Efectivo: recibo
   firmado. Criptoactivos: identificador de la transacción y red.
8. **Condiciones de pago**, de tres a seis renglones, con fecha de vigencia. Hay reformas sancionadas sin
   Gaceta ([C-07](ve-base/cifras.md)) y una norma de facturas que entra en vigencia el 19-abr-2027
   (IMP-33): las condiciones valen hasta la fecha más cercana de `vence` entre las filas usadas.
9. **Lo pagado se anota como comprobado solo con comprobante.** Lo dicho de palabra queda como declarado.

## Qué entrega

En `## ve-cobro-divisas` de la ficha, con la forma del dominio: supuestos, condiciones de pago, tabla por
pago y por medio (pactado, IVA, retenido, entra a la cuenta), mensaje si se pide, y lo suyo en `## Validar`
y `## Fuentes usadas`.

## Errores que evita

- Dar la tasa de la portada del BCV como la de hoy cuando su fecha valor es otro día.
- Fijar los bolívares con la tasa del día de la propuesta.
- Sumar IGTF al cobro de quien no es sujeto pasivo especial.
- Dar por cierto que el cliente retiene sin ver su notificación.
- Restar ISLR dentro de la cifra principal, o callarlo: va como variante con su monto.
- Conceder o negar un descuento: es decisión del dueño. Nunca a cambio de no facturar.
- Un mensaje con cinco peticiones. Va una.

## Casos

[casos/cobro-mixto.md](casos/cobro-mixto.md). Resultado: [ve-impuestos/casos](ve-impuestos/casos/RESULTADO.md). La rúbrica del caso nuevo, escrita antes de medirlo, está en el repositorio: `corridas/cobro-mixto-nuevo/RUBRICA.md`.

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
