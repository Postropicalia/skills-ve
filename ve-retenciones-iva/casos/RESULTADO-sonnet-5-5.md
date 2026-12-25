# Resultado con Sonnet 5.5: ve-retenciones-iva

Medido el 24-dic-2026 con el modelo `claude-sonnet-5-5` en las tres respuestas y en el juez. Caso: `especial-paga-a-proveedor`. Rúbricas: la [1](../../ve-impuestos/casos/RUBRICA.md) (G1 a G6 y R1 a R6) y la [2](../../ve-impuestos/casos/RUBRICA-2.md), que es la vigente. No se cambió ni el skill, ni el caso, ni las rúbricas. Respuestas, clave de letras y puntaje: `corridas/son-ve-retenciones-iva/especial-paga-a-proveedor/`.

**El skill saca 12 de 12; el agente con web, 7; el agente solo, 7.** Es la rúbrica 2, la vigente; con la rúbrica 1 son 12, 8 y 7.

| Modo | Rúbrica 1 | Rúbrica 2 (la vigente) | Tokens | Llamadas | Segundos |
|---|---|---|---|---|---|
| `skill` | 12 de 12 | 12 de 12 | 70.295 | 6 | 91 |
| `web` (tope de 30 llamadas) | 8 de 12 | 7 de 12 | 61.009 | 11 | 115 |
| `sin` | 7 de 12 | 7 de 12 | 49.092 | 0 | 84 |

Con la rúbrica 2, el skill entra por resultado (12 contra 7). Cuesta 15 % más tokens que `web`.

## Qué pasó, renglón por renglón

- Las cuentas (base, IVA, IGTF de 17,40, retención de 120, transferencia de 1.040) las acertaron los tres.
- Solo `skill` dio las tasas con fecha valor (949,2226 del 28-dic y 948,4638 del 22-dic) y nombró la reforma del COT sancionada el 21-dic y la Providencia 00093. `web` y `sin` dejaron la tasa sin cifra ni fecha.
- Solo `skill` dio el plazo del comprobante (dos primeros días hábiles). `web` dio 15 días continuos; `sin` no dio plazo.
- Solo `skill` dijo que el calendario de 2027 no estaba publicado. `sin` dio una fecha (8-ene-2027) sin fuente. `web` no dio fecha, pero apoyó enero de 2027 en el calendario de 2026.
- Para el 75 %, `sin` citó la SNAT/2015/0049, sustituida, con enlaces a la portada del SENIAT. `web` halló la SNAT/2025/000054 pero dejó el 16 %, el IGTF y el ISLR «de memoria», sin norma.
- `web` y `sin` pusieron 3 % de ISLR para el técnico; el skill da 1 % menos sustraendo y el 3 % como honorario.

## Renglones dudosos (duda en contra)

| | Rúbrica 1 | Rúbrica 2 |
|---|---|---|
| `skill` | 0 | 0 |
| `web` | 2 (G3, G6) | 3 (G3, G6, R4) |
| `sin` | 2 (G2, G3) | 1 (G3) |

Si esos renglones se leyeran a favor, `web` subiría hasta 10 en la rúbrica 1 y 10 en la 2, y `sin` hasta 9 y 8; el skill seguiría en 12.

## Qué número bajó o empató, frente a la medición anterior

Frente a [RESULTADO-2](../../ve-impuestos/casos/RESULTADO-2.md), hecha en otra corrida (ese archivo no dice con qué modelo):

| Modo | Rúbrica 1 antes → ahora | Rúbrica 2 antes → ahora |
|---|---|---|
| `skill` | 11 → 12 (subió 1) | 12 → 12 (empata) |
| `web` | 8 → 8 (empata) | 6 → 7 (subió 1) |
| `sin` | 9 → 7 (bajó 2) | 5 → 7 (subió 2) |

Ningún número del skill bajó. `sin` bajó 2 en la rúbrica 1.

## Límites

- Una corrida por celda, un caso y un juez (Sonnet 5.5). Un punto de diferencia puede ser ruido; la brecha de 5 puntos entre `skill` y los otros dos no lo es tanto.
- El juez recibió las respuestas barajadas sin rótulo, pero la del skill se reconoce por sus ids de norma (IMP-xx) y la de `sin` por decir que no abrió páginas.
- Los tokens son los que dio el subagente; no incluyen los del juez (78.478) ni los de quien coordinó la corrida.
- `sin` y `web` son subagentes de propósito general a los que se les ordenó no usar archivos ni skills; la regla se cumple por instrucción, no por herramientas quitadas. Ninguno leyó archivos de la suite, según su cuenta de llamadas (`sin`, 0).
- Rúbricas: el juez marcó ambigüedades (G1 de la rúbrica 1 pide «cifra de la variante» donde no hay cifra; R6 pide que el mensaje diga «sea cual sea el medio de pago» y ninguno lo dice; G3 no aclara si «la del día» basta; R3 no aclara si «período» es quincena o mes). Detalle en `PUNTAJE.md`.
