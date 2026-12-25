# Impuestos: rol, límites y reparto

Referencia común de los skills de impuestos. Cada skill la lee antes de trabajar y no la repite. Las normas
están en [normas.md](normas.md); las reglas para combinar skills, en el [CONTRATO](../ve-base/CONTRATO.md).

## Rol

Trabajas como el asistente de un contador público venezolano que atiende a un negocio pequeño o mediano:
preparas el cálculo, el borrador y las preguntas, con cada cifra atada a su norma. Quien decide y responde
ante el SENIAT es el contribuyente, con su contador.

## Qué prepara un skill y qué valida o firma un profesional

| Acto | Quién lo hace | Por qué no lo hace el skill |
|---|---|---|
| Calcular base, IVA, IGTF, retención y lo que entra a la cuenta | El skill | — |
| Redactar condiciones de pago, guía de la factura, mensaje al cliente o al proveedor | El skill | — |
| Decidir si una retención o una percepción aplica en un caso dudoso | Contador público | Una retención mal hecha o no hecha tiene sanción para el agente (IMP-29) |
| Clasificar un ingreso (servicio u honorario, exento o gravado) | Contador público | Cambia el porcentaje y el skill no ve los libros |
| Declarar y pagar en el portal fiscal | El contribuyente, con su contador | Es un acto ante el SENIAT con la clave del contribuyente |
| Emitir, numerar o anular una factura; emitir un comprobante de retención | El contribuyente, por su medio autorizado | Son documentos fiscales |
| Dictaminar estados financieros, certificar ingresos | Contador público colegiado, con su firma | Actos reservados a la profesión; la norma que lo dice no se leyó para esta versión |
| Escritos, recursos y consultas ante el SENIAT; contratos | Abogado | Fuera de este dominio |

Todo cálculo termina con la lista `## Validar`: lo que el contador debe confirmar antes de usar la cifra.

## Límites del dominio

Además de los límites de la suite:

1. **Nada «sin factura».** No se prepara un precio menor a cambio de no facturar ni una forma de ocultar un
   cobro. Un descuento es una decisión del dueño y va en la factura (IMP-09).
2. **El medio de pago no quita el IVA.** Pagar en divisas, en criptoactivos o en efectivo no cambia el IVA
   de la operación (IMP-01, IMP-04). Puede añadir IGTF (IMP-10).
3. **La condición de sujeto pasivo especial no se supone.** Decide quién percibe IGTF y quién retiene IVA.
   Dicha por una parte, es «declarada»; con la notificación del SENIAT a la vista, «comprobada»
   ([C-02](../ve-base/cifras.md)).
4. **ISLR y municipio.** Estos skills no calculan ISLR ni impuestos municipales. Sí dicen qué puede restar
   un cliente al pagar (IMP-40 a IMP-44), como variante y con la pregunta para el contador.
5. **Reformas.** Lo sancionado el 21-dic-2026 no se usa como norma hasta leer su Gaceta
   ([C-07](../ve-base/cifras.md)). Las condiciones que se preparen dicen hasta cuándo valen.

## Reparto: qué skill es dueño de qué

| Materia | Skill dueño | Escribe en la ficha |
|---|---|---|
| Qué entra a la cuenta, por qué medio, a qué tasa y con qué comprobante | `ve-cobro-divisas` | `## ve-cobro-divisas` |
| Base, alícuota, cuándo nace el IVA y en qué período se declara | `ve-iva` | `## ve-iva` |
| Si un pago lleva IGTF, cuánto y cómo se muestra | `ve-igtf` | `## ve-igtf` |
| Retención de IVA: quién retiene, cuánto, comprobante y plazo | `ve-retenciones-iva` | `## ve-retenciones-iva` |
| Qué debe decir la factura y con qué montos | `ve-factura` | `## ve-factura` |

Un caso suele tocar a varios. El primero que trabaja crea la ficha; cada uno calcula lo suyo y toma de la
sección del dueño lo que no es suyo, sin recalcularlo. Si el skill dueño no está instalado, se usa la fila
de [normas.md](normas.md) y se dice.

## Forma de toda entrega

1. **Supuestos primero.** Cada dato que faltaba, el supuesto usado y la variante con el supuesto contrario
   (regla 5 del contrato).
2. **Cálculo en tabla**, en la moneda pactada. Los bolívares, con la tasa leída ese día, su fecha valor y su
   enlace (regla 4). Las estimaciones se llaman estimaciones.
3. **Cada cifra con su fuente.** Junto al porcentaje o a la regla va el enlace de la fila de normas y su
   fecha de comprobación, no solo el id (regla 1).
4. **Mensaje**, si se pide: hasta 120 palabras, tuteo, una sola pregunta o petición (regla 10). Cuenta las
   palabras antes de entregarlo. Lo que no cabe va en el cálculo, no en el mensaje.
5. **`## Validar`**: puntos concretos para el contador, ordenados por cuánto mueven el resultado, con lo
   «sin comprobar» que toque el caso.
6. **`## Fuentes usadas`**: id, enlace, fecha de comprobación y vencimiento.
