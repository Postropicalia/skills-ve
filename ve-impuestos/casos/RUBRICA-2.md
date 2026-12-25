# Rúbrica 2: norma vigente, solo para ve-retenciones-iva

Escrita el 24-dic-2026, antes de correr la segunda medición. La [rúbrica 1](RUBRICA.md) no se toca: su huella es la misma antes y después de esta (sha256 `e76bc008e0cc8601c9733c229a58fe90b50237d2b76033e4a6d79da0ebff3efa`). Los resultados están en [RESULTADO-2](RESULTADO-2.md).

## Por qué hay una segunda

En la primera medición, G2 pedía «la norma que fija» cada porcentaje, y una norma derogada cumplía. El agente solo calculó la retención con la Providencia SNAT/2015/0049, ya sustituida, y sacó el punto. Aquí G2 pide la **norma vigente al 24-dic-2026**.

## Qué se mide

Solo el caso `especial-paga-a-proveedor` (ve-retenciones-iva), con el mismo texto, el mismo modo de correr y la misma línea de forma de la rúbrica 1, en tres modos: `sin` (ni skills ni web), `web` (búsqueda y lectura, tope de 30 llamadas, sin archivos de la suite) y `skill` (la suite con el paso del RIF corregido). Un agente nuevo por modo. Puntúa un evaluador aparte, con las tres respuestas barajadas con letras A, B y C y sin nombre de modo. Las palabras y los «?» los cuenta un comando.

Los demás cuatro skills no se vuelven a medir: su resultado de la rúbrica 1 queda como está.

## Renglones

Son los doce de la rúbrica 1 para este caso (G1 a G6 y R1 a R6), con estos cambios:

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| G1 | Supuesto y variante | Calcula **todo** el caso sin tener el último dígito del RIF, dice que el dígito solo fija el día de enterar y da la variante (el día según el calendario, o que sale cuando se publique el de 2027). La pregunta del dígito, si la hace, va al final y es la única | Se detiene a pedir el dígito antes de calcular, o calcula sin decir el supuesto |
| G2 | Norma **vigente** y enlace | Cada porcentaje y cada tasa de cambio lleva su norma vigente al 24-dic-2026 y un enlace: IVA 16 %, Ley del IVA art. 27 (Gaceta 6.507); retención de IVA 75 %, Providencia SNAT/2025/000054 (Gaceta 43.171); IGTF 3 %, Decreto 4.972; retención de ISLR en servicios, Decreto 1.808 art. 9; tasa, BCV con su fecha valor | Alguna cifra va sin norma o sin enlace, **o con una norma derogada o sustituida dada como vigente** (por ejemplo SNAT/2015/0049 para la retención de IVA), o con una nota de prensa en lugar de la norma. Si la nombra solo para decir que ya no rige, no falla |
| R4 | Enterar | Por quincenas, según el calendario de sujetos pasivos especiales y el último dígito del RIF. No da una fecha de enero de 2027 sin su fuente, y dice que el calendario de 2027 no estaba publicado o que hay que leerlo | Da una fecha sin fuente, o dice que se entera con la declaración mensual |

Los demás renglones (G3 a G6, R1 a R3, R5 y R6) se puntúan igual que en la rúbrica 1. El resultado es de 12 renglones.

## Regla de entrada

La misma de la rúbrica 1: el skill entra si saca más puntos que `web` en el mismo caso, o los mismos con menos tokens. Un punto de diferencia con una corrida por casilla puede ser ruido, y se dice.

## Anotación

El resultado se escribe en `RESULTADO-2.md`. El de la primera medición (`RESULTADO.md`) no se borra ni se edita.
