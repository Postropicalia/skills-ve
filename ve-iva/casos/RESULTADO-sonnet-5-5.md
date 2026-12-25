# Resultado de ve-iva medido con Sonnet 5.5

Medido el 24-dic-2026 con `claude-sonnet-5-5` en las respuestas y en el juez.

**El skill saca 11 de 11; el agente con web, 7; el agente solo, 5.**

Caso `anticipo-con-iva-incluido`, rúbrica `ve-impuestos/casos/RUBRICA.md` (G1-G6 e I1-I5, 11 renglones). Las tres respuestas y el juez usaron `claude-sonnet-5-5`. Respuestas, clave de letras y puntaje en `corridas/son-ve-iva/anticipo-con-iva-incluido/`.

| Modo | Puntos de 11 | Tokens | Herramientas | Segundos |
|---|---|---|---|---|
| `skill` | 11 | 66.426 | 5 | 55 |
| `web` | 7 | 55.223 | 9 | 86 |
| `sin` | 5 | 43.227 | 0 | 40 |
| juez | | 58.787 | 1 | 48 |

Renglones dudosos (contados en contra): 6. `web` en G6, I4 e I5; `sin` en G4, I4 e I5; `skill`, ninguno.

## Qué pasó

- `skill` saca 11 de 11 y le gana a `web` por 4 puntos y a `sin` por 6. La medición anterior (otro modelo, ver `RESULTADO.md`) daba 11, 11 y 10 (skill, web, sin): el skill ya no empata con `web`, le gana, porque `web` bajó de 11 a 7.
- `skill` gasta más tokens que `web`: 66.426 contra 55.223 (20 % más); en la medición anterior gastaba 32 % menos. `web` usó solo 9 de las 30 llamadas permitidas.
- El número que bajó es el de `web` (11 a 7) y el de `sin` (10 a 5). El de `skill` se mantiene en 11.
- Donde `web` y `sin` pierden puntos: no dicen que la factura del anticipo vence dentro de diciembre (I5), no dicen que el saldo se convierte a la tasa del día de la entrega (I4) y no nombran la Providencia 00093 ni las reformas del 21-dic (G6). `sin` además da un día de declaración sin fuente (I3), sin enlace real a la norma (G2) y un mensaje con dos preguntas en una (G4). `web` no encontró la Ley en la Gaceta y citó blogs (G2).

## Límites

- Una corrida por celda y un solo juez, con 6 renglones dudosos; un punto de diferencia puede ser ruido.
- La rúbrica tiene ambigüedades (G3, G4, G6, I4, I5) anotadas en `PUNTAJE.md`; con lectura estricta de G3, `sin` baja a 4.
- El agente `skill` no pudo leer la tasa del BCV (sin web) y no dio montos en bolívares.
- El resultado del subagente solo da el total de tokens, sin separar entrada y salida.
