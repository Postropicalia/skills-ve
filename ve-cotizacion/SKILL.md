---
name: ve-cotizacion
description: 'Arma una cotización venezolana en dólares y bolívares con su capa fiscal: IVA, retención de IVA si el cliente es sujeto pasivo especial, IGTF solo si quien cobra lo es, aviso de la retención de ISLR, medio de pago, vigencia y el texto corto para el cliente. Usar para "ármame la cotización", "cotízame en dólares y bolívares", "¿cómo le explico el precio al cliente?", "me pide descuento por pagar en efectivo" o "¿le pongo IVA a la cotización?". El precio ya viene decidido. El IVA es de ve-iva; la retención, de ve-retenciones-iva; el IGTF, de ve-igtf; la factura, de ve-factura; el cobro, de ve-cobro-divisas.'
metadata:
  version: "0.1.0"
  dominio: ve-impuestos
---

# Cotización en dos monedas con su capa fiscal

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md) y [cifras.md](ve-base/cifras.md).

Este skill presenta un precio **que ya está decidido**: no lo fija, no lo negocia, no envía la cotización y no
emite la factura. Un agente solo, ante «ármame la cotización», suele hacer una buena propuesta comercial y
dejar la capa fiscal sin nombrar. Eso es lo que este skill agrega.

## Los skills de los que se apoya

No repite sus cuentas: `ve-iva`, `ve-retenciones-iva`,
`ve-igtf`, `ve-factura` y
`ve-cobro-divisas`.

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | IVA de 16 % (IMP-01); retención de 75 % del IVA si el cliente es especial (IMP-22); IGTF de 3 % si quien cobra es especial (IMP-10, IMP-12); retención de ISLR que puede restar el cliente (IMP-40) |
| Cifras que cambian | La tasa del BCV con su fecha valor (C-05); quién es sujeto pasivo especial (C-02); reformas sancionadas sin Gaceta (C-07) |
| Dos monedas | Todo monto va en dólares y en bolívares, y los bolívares se atan a la tasa del día del pago (C-03, C-04, IMP-04) |
| Medios de pago de aquí | Zelle, efectivo en dólares, transferencia y pago móvil en bolívares: cada uno cambia lo que entra y si hay IGTF |
| Trámite de aquí | La constancia o notificación que prueba que el cliente retiene (C-02); el comprobante de retención (IMP-25) |

## Preguntas de entrada

En orden de cuánto mueven el resultado. Si falta una, usa el supuesto, dilo en la primera línea del cálculo
y da la variante (regla 5 del contrato). Al final se hace una sola pregunta: la del dato que más mueve.

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| ¿El precio incluye el IVA? | Cambia la base | No lo incluye: se suma 16 % | Lo incluye: base = precio ÷ 1,16 |
| ¿El cliente es sujeto pasivo especial, con notificación a la vista? | Retiene 75 % del IVA (IMP-22) | Desconocido: se avisa y se pide la constancia; el cálculo principal no la asume | Lo es: retención con su monto y neto |
| ¿Quien cotiza es sujeto pasivo especial? | Solo así cobra IGTF (IMP-10) | No lo es: sin IGTF | Lo es: 3 % sobre lo pagado en divisas |
| Medio de pago y fecha | Fijan la tasa, el IGTF y el comprobante | Transferencia en bolívares al pagar | Un renglón por cada medio que el cliente propuso |
| ¿Cliente persona jurídica? | Puede restar ISLR (IMP-40) | Persona jurídica | Persona natural: sin retención por esta vía |
| ¿Hay descuento? | Es decisión de quien cotiza; su trato fiscal está sin comprobar | Sin descuento | Con descuento: va en la factura y a `## Validar` |

## Procedimiento

1. **Lee la ficha.** Si `ve-iva`, `ve-retenciones-iva`, `ve-igtf` o `ve-factura` ya escribieron su sección,
   toma de ahí sus cifras sin recalcularlas. Si no están instaladas, usa las filas de normas y dilo.
2. **Base e IVA.** `IVA = 16 % × base` (IMP-01). El medio de pago no quita el IVA. Muéstralos en partida
   separada del precio (IMP-05).
3. **Bolívares.** Lee la tasa con `python3 ve-base/scripts/tasa_bcv.py --fecha <día del pago>` y copia la
   línea con su fecha valor. La cotización dice que el monto en bolívares es una **referencia** que se fija con
   la tasa del día del pago (C-04), no la del día en que se cotiza. Con el día de pago sin definir, da la
   fórmula `USD × tasa BCV del día del pago` y, a modo de ejemplo, el monto con la última tasa publicada,
   señalada como tal. Nunca una tasa sin fecha valor ni de memoria.
4. **Retención de IVA del cliente.** Si es especial, retiene 75 % del IVA (IMP-22) al pagar (IMP-23): no es
   un descuento, se recupera en la declaración con el comprobante (IMP-26). Calcula el neto que entra. Si no
   se sabe, **no lo asumas**: da la variante con su monto y pide la notificación vigente, porque quién es
   especial cambió con la Providencia 00099 y los calificados antes del 1-nov-2026 la conservan (C-02).
5. **IGTF.** Solo si quien cotiza es especial, y solo sobre lo que el cliente pague en divisas: 3 % del
   monto pagado, precio más IVA (IMP-10, IMP-12). Un escenario en bolívares no lleva IGTF. Si no es
   especial, di que no lo cobra. El cálculo por medio es de `ve-igtf`.
6. **ISLR.** Una persona jurídica que paga un servicio puede restar ISLR (IMP-40: 2 % a persona jurídica
   domiciliada; a persona natural, 1 % menos sustraendo; honorarios no mercantiles, IMP-41). Va como
   **variante con su monto**, fuera de la cifra principal, con la pregunta al contador: la base y la
   clasificación del ingreso están sin comprobar.
7. **Escenarios de pago.** Una tabla con una fila por escenario que el cliente pidió: monto en dólares,
   bolívares de referencia, IVA, IGTF, retención y lo que entra. Si pidió uno solo, uno solo.
8. **Descuento por pagar en divisas o en efectivo.** Lo decide quien cotiza y se muestra en la cotización y en
   la factura (IMP-09). Nunca a cambio de no facturar. Su trato fiscal no se comprobó (ver «Sin comprobar»
   de [normas.md](ve-impuestos/normas.md)): va a `## Validar`.
9. **Vigencia.** La cotización vale hasta la fecha más cercana de `vence` entre las filas usadas o, si es
   antes, hasta 15 días, y dice por qué: hay reformas sancionadas sin Gaceta (C-07) y la norma de facturas
   cambia el 19-abr-2027 (IMP-33).
10. **Texto para el cliente.** Hasta 120 palabras, tuteo o usted según el cliente, una sola petición
    (regla 10). Explica el precio en las dos monedas, que los bolívares se fijan con la tasa del día del
    pago, el IVA, el medio de pago y la vigencia. Si el cliente puede ser especial, la única petición es la
    notificación vigente. Cuenta las palabras con un comando antes de entregarlo.

## Qué entrega

1. Supuestos y variantes, en la primera línea.
2. La cotización lista para copiar, con los campos por llenar entre corchetes.
3. La tabla fiscal por escenario, cada cifra con el enlace de su fila y su fecha de comprobación (regla 1).
4. El texto corto para el cliente.
5. `## Validar` y una sola pregunta al final.

En la ficha escribe `## ve-cotizacion`: precio, base, IVA, escenarios, vigencia y las cifras que los demás
skills deben tomar sin recalcular (base, IVA, retención, IGTF). Lo suyo en `## Supuestos`, `## Validar` y
`## Fuentes usadas`. Lo que `ve-factura` y `ve-cobro-divisas` necesitan de aquí está en esa sección; ellos no
vuelven a preguntar.

## Errores que evita

- Una cotización con el precio y sin IVA, o con el IVA y sin decir que es un supuesto.
- Los bolívares fijados con la tasa del día de la cotización o con una tasa de memoria.
- Sumar IGTF a quien cotiza sin ser especial, o a un escenario en bolívares.
- Dar por hecho que el cliente retiene sin ver su notificación vigente, o callar la retención.
- Callar la retención de ISLR, o restarla dentro de la cifra principal.
- Conceder un descuento como si lo mandara la norma, o atarlo a no facturar.
- Más de una petición en el texto al cliente.
- Fijar el precio, enviar la cotización o prometer la factura: este skill no hace nada de eso.

## Qué valida un profesional

Contador público: el trato fiscal de un descuento por pagar en divisas; la base y el porcentaje de la
retención de ISLR; la condición de especial de las partes; cómo queda todo con las reformas sancionadas el
21-dic-2026. Todo va a `## Validar`.

## Casos

[casos/manual-de-marca.md](casos/manual-de-marca.md),
[casos/agencia-especial-descuento.md](casos/agencia-especial-descuento.md) y
[casos/cadena-cotizacion-a-cobro.md](casos/cadena-cotizacion-a-cobro.md). Rúbrica y resultado:
[casos/RUBRICA.md](casos/RUBRICA.md) y [casos/RESULTADO.md](casos/RESULTADO.md).

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
