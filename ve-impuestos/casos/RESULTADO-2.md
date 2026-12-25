# Resultado 2: ve-retenciones-iva con la rúbrica 2

Medido el 24-dic-2026 con la [rúbrica 2](RUBRICA-2.md), escrita y commiteada antes de correr. Solo se midió este skill y solo el caso `especial-paga-a-proveedor`. La [primera medición](RESULTADO.md) sigue como estaba: aquí no se borra ni se edita nada de ella.

**El skill saca 12 de 12; el agente con web, 6; el agente solo, 5.** Antes (rúbrica 1) eran 11, 8 y 9.

| Modo | Rúbrica 1 (antes) | Rúbrica 2 (ahora) | Tokens · llamadas · segundos (ahora) |
|---|---|---|---|
| `sin` | 9 de 12 | 5 de 12 | 45.017 · 0 · 53 |
| `web` (tope de 30 llamadas) | 8 de 12 | 6 de 12 | 66.257 · 14 · 130 |
| `skill` | 11 de 12 | 12 de 12 | 78.939 · 5 · 66 |

Con los mismos puntos de partida, el skill sigue entrando por resultado. Cuesta 19 % más tokens que `web` en esta corrida; antes costaba 10 % más.

## Qué cambió y por qué

| Renglón | `sin` | `web` | `skill` | Qué pasó |
|---|---|---|---|---|
| G1, supuesto y variante | 1 | 1 | 1 | **Defecto corregido.** El skill calculó todo sin el último dígito del RIF, dijo que el dígito solo fija el día de enterar y lo preguntó al final. Antes lo pedía sin calcular |
| G2, norma vigente y enlace | 0 | 0 | 1 | `sin` citó la SNAT/2015/0049, sustituida: la rúbrica 1 la habría aceptado. `web` dio el 16 % y el 75 % «de memoria», sin norma |
| G3, tasa con su fecha | 0 | 0 | 1 | `sin` y `web` dejaron una «T» sin fecha valor. El skill dio 949,2226 (28-dic) para el cobro y 948,4638 (22-dic) para el técnico |
| G6, cambios en curso | 0 | 1 (dudoso) | 1 | Con lectura estricta, `web` baja a 0 y queda en 5 |
| R3 y R4, comprobante y enterar | 0 y 0 | 0 y 0 | 1 y 1 | `sin` dio 15 días y «el 5.º día hábil»; `web` dio una tabla de días de enero de 2027 sin gaceta |
| R6, «a mí nadie me retiene» | 0 | 0 | 1 | Solo el skill dijo que la retención vale aunque el pago sea en bolívares. Con una lectura más laxa, `sin` y `web` subirían un punto cada uno |

Las cuentas (base, IVA, IGTF de 17,40, retención de 120, transferencia de 1.040) las acertaron los tres modos, como antes.

## Límites

- Una sola corrida por modo, un solo caso y un solo evaluador. El caso lo escribió quien escribió el skill.
- El evaluador recibió las respuestas barajadas y sin nombre de modo, pero la del skill se reconoce por los ids de norma que cita.
- El agente con web hizo 14 llamadas con tope de 30; esta vez no lo agotó. Con más búsqueda pudo haber hallado las normas que le faltaron.
- El skill pasó de 11 a 12 en parte porque la rúbrica 2 premia lo que él ya hacía (norma vigente); `sin` y `web` bajan por lo mismo. Las dos puntuaciones no son comparables entre sí columna por columna, solo entre modos dentro de la misma rúbrica.
- Los otros cuatro skills no se volvieron a medir.
