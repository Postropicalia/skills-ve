# Resultado de ve-cotizacion con Sonnet 5.5

Medido el 24-dic-2026 con la [rúbrica](RUBRICA.md) sin cambios, los mismos tres casos y el modelo `claude-sonnet-5-5` en las nueve respuestas y en el juez. Un agente nuevo por casilla y un juez ciego que recibió el caso, la rúbrica y las tres respuestas con letras barajadas (orden fijado con un hash del nombre del caso). Las palabras del mensaje al cliente las contó `wc -w`.

**El skill saca 27 de 30; el agente con web, 14; el agente solo, 14.** El skill gana los tres casos, pero en el caso 3 por menos que en la medición anterior.

| Caso | `sin` | `web` (tope de 30 llamadas) | `skill` |
|---|---|---|---|
| 1. Manual de marca | 7 de 10 | 6 de 10 | 9 de 10 |
| 2. Agencia especial, descuento, dos escenarios | 4 de 10 | 3 de 10 | 10 de 10 |
| 3. Encadenado: cotización, factura, retención, cobro | 3 de 10 | 5 de 10 | 8 de 10 |
| Total | 14 | 14 | 27 |

| Costo (tokens totales del subagente · llamadas a herramientas · segundos) | `sin` | `web` | `skill` |
|---|---|---|---|
| 1 | 40.305 · 0 · 20 | 52.280 · 9 · 57 | 79.524 · 7 · 44 |
| 2 | 42.900 · 0 · 38 | 74.811 · 21 · 156 | 81.636 · 7 · 87 |
| 3 | 50.313 · 0 · 94 | 81.689 · 23 · 228 | 86.773 · 7 · 98 |

## Frente a la medición anterior (Sonnet de entonces: skill 28, web 11, sin 11)

- **Bajó:** el skill, de 28 a 27. En el caso 3 bajó de 10 a 8; en el caso 1 empató (9) y en el caso 2 subió de 9 a 10.
- **Subió:** `web`, de 11 a 14 (un punto más en cada caso), y `sin`, de 11 a 14 (2 más en el caso 1, 1 más en el 2, empate en el 3).
- **Brecha:** skill menos web pasó de 17 a 13 puntos; skill menos sin, de 17 a 13. Sigue habiendo ventaja del skill en los tres casos (3, 7 y 3 puntos sobre `web`; 2, 6 y 5 sobre `sin`).
- Ningún modo sin skill supera al skill en ningún caso.

## Qué puntos perdió el skill

- Caso 1: no sacó 1.8 (dudoso: da vigencia pero no un calendario de pagos; la rúbrica no define «condiciones de pago»).
- Caso 3, renglón 3.4 (factura): nombró la Providencia 00071 y su fin el 18-abr-2027 pero no la 00093; dudoso, contado en contra.
- Caso 3, renglón 3.9 (ficha): el juez lo dio en 0 para las tres respuestas; la del skill repartió supuestos, fuentes y «Validar» en secciones y terminó con dos preguntas. Dudoso.
- El skill sí sacó 3.2 (neto 4.160), 3.3, 3.6, 3.7 y 3.10, que `web` y `sin` fallaron: ambos descontaron además ISLR de 2 % y dieron neto 4.080.

## Dónde `sin` y `web` fallan

- `sin` dio la Providencia SNAT/2015/0049 como norma de retención en los casos 2 y 3, y enlaces genéricos al portal del SENIAT; `web` apoyó IVA y retención en prensa, blogs y guías (caso 2) o en una guía secundaria (caso 3). Solo el skill enlaza Gaceta o decreto.
- Ninguno sin skill dio la variante con IVA incluido y el supuesto dicho en el caso 2 de la forma que pide 2.1, salvo el skill.
- En el caso 1, `sin` sacó más que antes (7): nombró el Decreto 1.808 y el IGTF solo de quien es especial.

## Límites

- Una corrida por casilla y un solo juez, del mismo modelo que corrió los modos. Un punto de diferencia puede ser ruido; la bajada del skill es de un punto en total y de dos en el caso 3, y las subidas de `web` y `sin` son de tres puntos cada una. Con una sola corrida no se puede decir cuánto de eso es el modelo y cuánto ruido.
- Dudosos, contados en contra: 10 renglones (skill 3, web 3, sin 4). Si todos cayeran a favor, el skill quedaría en 30 como máximo teórico; no se recontó.
- La rúbrica la escribió quien escribió el skill (salvo el caso 1) y premia la ficha compartida (3.9), que ninguna respuesta cumplió en esta medición.
- `web` hizo 9, 21 y 23 llamadas de las 30 permitidas. Las respuestas con skill usaron 7 llamadas cada una; en los tres casos la respuesta con skill dijo haber leído la tasa del BCV con el script de la suite (`ve-base/scripts/tasa_bcv.py`) y dio Bs 949,2226 con fecha valor 28-dic-2026: es una lectura de red hecha por el script de la suite, no una búsqueda web. La fecha valor es posterior al día de hoy y no se comprobó.
- Los tokens son el total que informó cada subagente. No se separó entrada y salida.
- El juez no pudo comprobar la vigencia de las normas en la web y usó la lista de la rúbrica.
- Problemas de rúbrica que el juez anotó, sin editarla: «condiciones de pago» (1.8 y 2.9) sin definir; 1.5 choca con la regla de tasa; 3.2 ignora el ISLR de un cliente persona jurídica; 3.4 junta cuatro exigencias en un renglón; 3.9 pide «una sola pregunta» y el mensaje ya trae la suya. La lista completa está en `corridas/son-ve-cotizacion/PUNTAJE-resumen-y-rubrica.md`.
- Respuestas, clave de letras, puntaje y costos: `corridas/son-ve-cotizacion/`.
