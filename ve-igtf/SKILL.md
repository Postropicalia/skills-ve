---
name: ve-igtf
description: 'Dice si un pago lleva IGTF en Venezuela, cuánto es y cómo se muestra: pagos en dólares en efectivo, Zelle, criptoactivos o bolívares, según si quien cobra es sujeto pasivo especial. Usar para "¿le cobro el 3 %?", "¿el IGTF lo quitaron?", "me pagan por Zelle, ¿lleva IGTF?" o "¿cómo pongo el IGTF en la factura?". El IVA es de ve-iva; la retención de IVA, de ve-retenciones-iva; la factura completa, de ve-factura.'
metadata:
  version: "0.1.0"
  dominio: ve-impuestos
---

# IGTF: a qué pago se le cobra, cuánto y cómo se muestra

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md).

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | Quién paga IGTF y quién lo percibe, por artículo de la Ley de IGTF y su providencia (IMP-10, IMP-11, IMP-13) |
| Cifras que cambian | La alícuota, fijada por decreto: 3 % en divisas y 0 % en bolívares desde el Decreto 4.972 (IMP-12) |
| Medios de pago de aquí | Efectivo en divisas, Zelle, USDT y punto de venta en bolívares: el impuesto depende del medio |
| Trámite de aquí | El renglón del IGTF en la factura y su pago quincenal por el SPE (IMP-13, IMP-27) |

## Preguntas de entrada

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| ¿Quien **cobra** es sujeto pasivo especial, con notificación? | Solo un especial percibe IGTF de sus clientes (IMP-10, IMP-13) | No lo es: no cobra IGTF | Lo es: 3 % sobre lo pagado en divisas |
| ¿En qué moneda y por qué medio se paga? | Solo lo pagado en divisas o criptoactivos lo causa | El que dijo el cliente | Un renglón por medio |
| ¿El pago pasa por un banco venezolano? | El pago en divisas dentro de la banca nacional tiene su propia regla (IMP-11) y el comercio no lo suma otra vez | No pasa por la banca nacional | Pasa: se pregunta al contador quién lo cobra |
| ¿Cuánto del total se paga en divisas? | El IGTF se calcula sobre lo pagado en divisas, no sobre el precio | Todo | Pago mixto: solo la parte en divisas |

## Procedimiento

1. **Mira quién cobra.** Si no es sujeto pasivo especial, no suma IGTF a su cobro, por ningún medio
   (IMP-10). Fin, salvo la duda del pago por la banca nacional, que está sin comprobar y va a `## Validar`.
2. **Si quien cobra es especial, clasifica cada pago:**

   | Medio | ¿IGTF? | Norma |
   |---|---|---|
   | Efectivo en divisas | Sí, 3 % | IMP-10, IMP-12 |
   | Criptoactivos no emitidos por la República (USDT y similares) | Sí, 3 % | IMP-10, IMP-12 |
   | Zelle y otras plataformas del exterior | Sí, 3 %, como pago sin mediación financiera; el criterio está sin comprobar en texto oficial y va a `## Validar` | IMP-10 |
   | Divisas por un banco venezolano | El comercio no lo suma; quién lo cobra y a quién alcanza está sin comprobar y va a `## Validar` | IMP-11 |
   | Bolívares (punto de venta, pago móvil, transferencia) | No: no es pago en divisas | IMP-10 |

3. **Calcula.** `IGTF = 3 % × monto pagado en divisas`, y ese monto es lo que el cliente entrega: precio más
   IVA. El IGTF se suma después del IVA y no entra en su base (esto último, sin comprobar: va a `## Validar`).
4. **Muéstralo.** La factura lleva la alícuota y el monto del IGTF aparte (IMP-13). Los renglones de la
   factura los arma `ve-factura`.
5. **Declaración.** Quien percibe declara y entera por quincenas con el calendario de retenciones de IVA de
   los especiales (IMP-13, IMP-27). El calendario de 2027 no está publicado: no des fechas de enero.
6. **«Eso lo quitaron».** Lo que bajó a 0 % en 2024 fue el IGTF de los pagos en bolívares de los especiales;
   el de divisas sigue en 3 % (IMP-12). Las reformas de diciembre de 2026 no tocan el IGTF
   ([C-07](ve-base/cifras.md)).

## Qué entrega

En `## ve-igtf` de la ficha: una tabla con cada pago, si lleva IGTF, base, monto y total a cobrar, con la
norma y su enlace. Lo suyo en `## Validar` y `## Fuentes usadas`.

## Errores que evita

- Cobrar IGTF sin ser sujeto pasivo especial.
- Cobrarlo sobre un pago en bolívares.
- Calcularlo sobre el precio sin IVA.
- Decir que el IGTF se eliminó.
- Sumarlo a un pago en divisas que pasó por la banca nacional sin preguntar al contador.

## Casos

[casos/tienda-especial-cuatro-medios.md](casos/tienda-especial-cuatro-medios.md). Rúbrica y resultado:
[ve-impuestos/casos](ve-impuestos/casos/RESULTADO.md).

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
