# Contrato común de la suite ve-

Lo que todo skill `ve-*` recibe, entrega y respeta. Sirve para usar varios en un mismo caso sin que
repitan contexto ni se contradigan.

## La ficha del caso: `CASO-VE.md`

Un solo archivo o bloque por caso. El primer skill que trabaja lo crea; los demás leen lo que hay y
añaden o actualizan **solo su sección**. Nadie borra ni reescribe la sección de otro.

```
# CASO-VE: <nombre corto del caso>

## Caso
Qué pasa, quién pide qué, montos, moneda de cuenta, municipio y fecha de hoy.

## Partes
De cada parte: persona natural o jurídica, si es sujeto pasivo especial (dicho o comprobado),
si pide factura.

## ve-iva
(una sección por skill, con su nombre; la escribe solo su dueño)

## Supuestos
Acumulado. Dato que faltaba | supuesto usado | qué cambia si es al revés (la variante).

## Validar
Acumulado. Qué debe confirmar o firmar un profesional colegiado, cuál (contador público,
abogado) y por qué.

## Fuentes usadas
Acumulado. id | qué sostiene | enlace | comprobado | vence.
```

Los datos de una persona o de una empresa real viven en la ficha del caso, nunca en los archivos de la suite.

## Reglas

1. **Una cifra, una fuente, un enlace.** Toda cifra o regla local sale de [cifras.md](cifras.md) (ids `C-`) o
   de `normas.md` de su dominio (ids con el prefijo del dominio, como `IMP-`). En lo que se entrega, la cifra va con su enlace y
   su fecha de comprobación, no solo con el id: quien lee debe poder abrir la fuente. Lo que no está en esos
   archivos no se afirma: va a `## Validar` como pregunta.
2. **Orden de las fuentes.** Gaceta Oficial; después el organismo (SENIAT, BCV, alcaldía); después el boletín
   de una firma; después un libro, citado y nunca copiado. La columna `confianza` dice cuál se leyó: `gaceta`,
   `organismo`, `firma` o `pista`.
3. **Lo vencido no se usa como cierto.** Antes de usar una fila se compara `vence` con la fecha de hoy
   ([vencidos.py](scripts/vencidos.py) lo hace para todas). Vencida: con acceso a la web se vuelve a leer la
   fuente y se dice la fecha nueva; sin acceso se escribe «vencida el …, recomprobar» y el cálculo queda como
   estimación.
4. **La tasa se lee el día.** La tasa oficial del BCV no se guarda en la suite ni se cita de memoria. Se lee
   con [tasa_bcv.py](scripts/tasa_bcv.py) o en la portada del BCV, y se escribe con su **fecha valor** y la
   hora de lectura. Vale la tasa cuya fecha valor es el día del pago. Sin lectura no hay monto en bolívares:
   se deja la fórmula (`USD × tasa BCV del día del pago`).
5. **Un dato faltante no detiene el trabajo.** Se calcula con el supuesto más probable, dicho en la primera
   línea del cálculo, y se da la variante con el supuesto contrario. Se anota en `## Supuestos`. Al final se
   hace **una sola pregunta**: la del dato que más mueve el resultado.
6. **«Pista» y «sin comprobar» no sostienen un cálculo.** Se nombran como pregunta para el profesional. Si
   mueven el monto, van como variante, nunca dentro de la cifra principal.
7. **Lo fiscal y lo legal se valida.** Cada dominio dice qué preparan sus skills y qué valida o firma un
   profesional colegiado. Lo que una fila marca en `valida` se copia a `## Validar`.
8. **Manda el dueño de la sección.** Si dos skills chocan, vale lo que dice el dueño de la materia (la
   tabla de reparto del `DOMINIO.md` de cada dominio) y el choque se anota en `## Validar`.
9. **Con skills de método** (negociación, oferta, redacción): el método pone el cómo; el `ve-*` pone los
   hechos y los límites. El método no cambia una cifra, no alarga el mensaje y no añade preguntas.
10. **Mensajes para terceros.** Hasta 120 palabras, en español venezolano con tuteo, con una sola pregunta o
    petición. El skill los redacta; no los envía.

## Límites de toda la suite

Ningún skill envía mensajes, cobra, paga, declara ante un organismo, emite o numera facturas, firma
ni instala nada. Prepara cálculos, borradores y preguntas para quien sí puede hacerlo.
