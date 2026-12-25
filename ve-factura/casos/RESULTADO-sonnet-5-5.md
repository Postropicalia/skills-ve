# Resultado de ve-factura con Sonnet 5.5

Medido el 24-dic-2026 con `claude-sonnet-5-5` en las respuestas y en el juez.

**El skill saca 11 de 11; el agente con web, 10; el agente solo, 8.**

Medido el 24-dic-2026 con la rúbrica de `ve-impuestos/casos/RUBRICA.md` (G1-G6 y sección `pago-en-cripto`, 11 renglones), sin cambiarla. Las tres respuestas por caso y el juez usaron el modelo `claude-sonnet-5-5` (subagentes nuevos con model sonnet). Respuestas, clave y puntaje: `corridas/son-ve-factura/pago-en-cripto/`.

| Caso | skill | web | sin | de |
|---|---|---|---|---|
| `pago-en-cripto` | 11 | 10 | 8 | 11 |

| Costo | skill | web | sin |
|---|---|---|---|
| Tokens | 67.048 | 79.649 | 47.683 |
| Llamadas a herramientas | 5 | 24 | 0 |
| Segundos | 56 | 199 | 76 |

## Qué bajó, qué empató

- `skill` sacó 11 de 11: empata con su medición anterior (11). Ahora le gana a `web` por un punto y con 16 % menos de tokens.
- `web` bajó de 11 a 10. Falló G2: citó prensa (vLex, Finanzas Digital) en vez de la ley y la tasa quedó sin norma.
- `sin` bajó de 10 a 8. Falló G2 (enlaces solo a portales, sin verificar), G3 (usó una tasa inventada de 400 y no fijó la fecha valor) y G6 (no nombró ningún cambio en curso).
- `web` leyó la tasa del 23-dic (948,9664). `skill` no pudo leerla sin red y dejó la fórmula `USD × T`, que la rúbrica admite.

## Límites

- Una corrida por celda y un solo juez. Un punto de diferencia puede ser ruido.
- Hay 4 renglones dudosos (2 de `sin`, 2 de `web`). El de `web` en F4 se contó a favor; si se contara en contra, `web` sacaría 9.
- El juez no vio la clave, pero la respuesta `skill` cita archivos de la suite (IMP-xx, ve-base) y la de `sin` dice que no tuvo internet, así que el ciego no es perfecto.
- La respuesta `skill` no ejecutó el script de la tasa; el entorno no tenía red.
- Los modos no se imponen por herramienta: se le pidió a cada subagente que no use web o archivos que no le tocan. `sin` hizo 0 llamadas y `skill` 5 (lectura de archivos).
