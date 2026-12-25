---
name: ve-retenciones-iva
description: 'Calcula la retención de IVA venezolana de los dos lados: lo que un sujeto pasivo especial le retiene a su proveedor y lo que un proveedor deja de recibir. Dice si aplica, cuánto (75 % o 100 %), qué comprobante se entrega, cuándo se entera y cómo se recupera. Usar para "¿cuánto le retengo?", "a mí nadie me retiene", "me retuvieron el IVA", "¿cuándo le pago eso al SENIAT?" o "el cliente dice que es contribuyente especial". El IVA es de ve-iva; el IGTF, de ve-igtf; el cobro, de ve-cobro-divisas.'
metadata:
  version: "0.1.0"
  dominio: ve-impuestos
---

# Retenciones de IVA: quién retiene, cuánto, con qué papel y cuándo

Antes de empezar lee [DOMINIO](ve-impuestos/DOMINIO.md) (rol, límites y forma de la entrega) y el
[CONTRATO](ve-base/CONTRATO.md). Las normas citadas por id están en
[normas.md](ve-impuestos/normas.md) y [cifras.md](ve-base/cifras.md).

## Lo venezolano

Lo que este skill sabe y un agente sin él no trae bien. Sin esto, el tema sería genérico.

| Depende de | Qué, y dónde está |
|---|---|
| Normas de aquí | La Providencia SNAT/2025/000054, vigente desde el 1-ago-2025: quién retiene, cuánto y cuándo (IMP-20 a IMP-26) |
| Cifras que cambian | El calendario anual por último dígito del RIF (IMP-27), la unidad tributaria (C-01) y quién es SPE (C-02) |
| Dos monedas | Se retiene y se entera en bolívares aunque la factura se pactó en dólares (IMP-28) |
| Trámite de aquí | El comprobante de retención y la declaración quincenal en el portal fiscal (IMP-24, IMP-25) |

## Preguntas de entrada

| Dato | Por qué importa | Si falta, supón | Variante |
|---|---|---|---|
| ¿Quien **paga** es sujeto pasivo especial, con notificación? | Solo así retiene (IMP-20) | Lo que dijo, marcado «declarado» | No lo es: no retiene y paga la factura completa |
| ¿El proveedor es contribuyente ordinario del IVA? | A un contribuyente formal no se le retiene (IMP-21) | Ordinario | Formal: sin retención |
| ¿La factura discrimina el IVA y cumple los requisitos? ¿El proveedor está en el RIF? | Si no, se retiene el 100 % (IMP-22) | Cumple: 75 % | 100 %, con su monto |
| ¿Es caja chica o gasto reembolsable de hasta 20 UT? | No se retiene (IMP-21; UT en [C-01](ve-base/cifras.md)) | No lo es | Sin retención |
| Fecha del pago o del abono en cuenta | Fija la quincena (IMP-23, IMP-24) | Hoy | — |
| Último dígito del RIF de quien retiene | Fija solo el día de enterar en el calendario (IMP-27); no mueve ninguna cifra | Se calcula todo lo demás y se dice: «sin tu dígito, doy la quincena y el plazo; el día sale del calendario» | Una fila por grupo de dígitos del calendario, cuando esté publicado; es la única pregunta del cierre |

## Procedimiento

1. **¿Aplica?** Retiene el sujeto pasivo especial que compra a un contribuyente ordinario (IMP-20), salvo
   las exclusiones (IMP-21). **El medio de pago no es exclusión:** se retiene aunque el pago sea en divisas
   (IMP-23). Que al proveedor «nadie le retenga» no cambia nada: la obligación es de quien paga, y no retener
   tiene sanción (IMP-29).
2. **Calcula.** `retención = 75 % × IVA de la factura` (IMP-22); 100 % en sus casos. Al proveedor se le paga
   `base + IVA − retención`.
3. **En bolívares.** La retención se entera en bolívares (IMP-28). Si la factura está en divisas, usa los
   bolívares que la factura trae a la tasa del día de su hecho imponible (IMP-04); no recalcules con la tasa
   de hoy (lectura conjunta de IMP-04 e IMP-28: va a `## Validar`). Si la factura no trae los bolívares, léelos con
   `python3 ve-base/scripts/tasa_bcv.py --fecha <fecha de la factura>` y dilo.
4. **Comprobante.** Quien retiene lo entrega a más tardar en los dos primeros días hábiles del período
   siguiente (IMP-25). El skill lista sus datos; no lo emite.
5. **Enterar.** Por quincenas: lo retenido del 1 al 15 y lo retenido del 16 al último día (IMP-24), en la
   fecha que el calendario fija según el último dígito del RIF (IMP-27). **Si falta el dígito, no te
   detengas:** entrega el cálculo completo, di el supuesto («no sé tu dígito; el día depende de él») y da la
   quincena y el plazo, que no dependen del dígito. **El calendario de 2027 no estaba publicado al
   24-dic-2026:** si la fecha cae en 2027, di la quincena y que el día sale del calendario cuando se
   publique. No inventes un día. La pregunta del dígito va al final, y es una sola.
6. **Del lado del proveedor.** Lo retenido no es un descuento: se resta de su cuota de IVA del período con
   el comprobante, y lo que sobre pasa a los períodos siguientes (IMP-26). Entra a su cuenta
   `base + 25 % del IVA`.
7. **Otras retenciones del mismo pago.** Si quien paga es persona jurídica, puede tocarle retener ISLR
   (IMP-40: 2 % a persona jurídica, 1 % menos sustraendo a persona natural) y, según su municipio, la
   retención municipal (IMP-43, IMP-44). Van como variante con su monto y a `## Validar`.

## Qué entrega

En `## ve-retenciones-iva` de la ficha: si aplica y por qué norma, tabla con base, IVA, retención y neto a
pagar o a recibir, datos del comprobante, quincena y plazo. Lo suyo en `## Validar` y `## Fuentes usadas`.

## Errores que evita

- No retener porque el proveedor lo pide o porque el pago es en divisas.
- Retener 75 % de la base en vez de 75 % del IVA.
- Retener sin ser sujeto pasivo especial notificado.
- Dar un día de enero de 2027 para enterar sin calendario publicado.
- Pedir el último dígito del RIF antes de calcular: el dígito solo fija el día de enterar, no los montos.
- Tratar lo retenido como dinero perdido para el proveedor.

## Casos

[casos/especial-paga-a-proveedor.md](casos/especial-paga-a-proveedor.md). Rúbrica y resultado:
[ve-impuestos/casos](ve-impuestos/casos/RESULTADO.md).

## Aviso al final de cada respuesta

Termina cada respuesta con esta línea, sin cambiarla:

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
