# Resultado de ve-igtf medido con Sonnet 5.5

Medido el 24-dic-2026 con `claude-sonnet-5-5` en las respuestas y en el juez.

**El skill saca 12 de 12; el agente con web, 8; el agente solo, 8.**

Medido el 24-dic-2026 con `claude-sonnet-5-5` en las tres respuestas por caso y en el juez. Rúbrica: [RUBRICA](../../ve-impuestos/casos/RUBRICA.md), renglones G1-G6 y T1-T6, sin cambios. Respuestas y puntaje en `corridas/son-ve-igtf/tienda-especial-cuatro-medios/`.

| Caso | Renglones | `skill` | `web` | `sin` |
|---|---|---|---|---|
| `tienda-especial-cuatro-medios` | 12 | 12 | 8 | 8 |

| Modo | Tokens | Llamadas a herramientas | Segundos |
|---|---|---|---|
| `skill` | 64.258 | 5 | 41 |
| `web` | 66.109 | 14 | 131 |
| `sin` | 42.913 | 0 | 37 |

## Qué cambió frente a la medición anterior

La medición anterior dio `sin` 8, `web` 10, `skill` 12 en este caso. Ahora:

- `skill` empata: 12, igual que antes.
- `sin` empata: 8, igual que antes.
- `web` bajó de 10 a 8. Falló G2 (IVA y tasa apoyados en prensa, no en norma), G3 (da la tasa del 22-dic como la que vale) y T6 (dudoso), y G6 quedó dudoso.

`skill` le gana a `web` por 4 puntos y con 3 % menos de tokens.

## Límites

- Una corrida por celda y un solo juez, así que un punto o dos pueden ser ruido.
- El juez puso 4 renglones en duda y los contó en contra (A G3, A T6, C G6, C T6). Ninguno cambia el orden: `skill` queda primero con 12 y sin dudas.
- La respuesta `skill` cita ids internos de la suite (IMP-10, C-02), así que el ciego no es total.
- El agente `sin` no usó herramientas; el `web` tenía tope de 30 llamadas y usó 14.
- Problemas de la rúbrica (G2, G3, G6, T3-T6) en `corridas/son-ve-igtf/tienda-especial-cuatro-medios/PUNTAJE.md`; no se editó.
