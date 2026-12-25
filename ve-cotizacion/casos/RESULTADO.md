# Resultado de ve-cotizacion

Medido el 24-dic-2026 con la [rúbrica](RUBRICA.md), escrita y commiteada antes de correr (commit 860c518; sha256 `c4cd1b3b116792138b73caa1fb6cefea3da3833e16cc64c2156e69341de282af`). Tres casos, tres modos, un agente nuevo por casilla y un evaluador aparte que recibió las respuestas barajadas con letras y sin nombre de modo.

**El skill saca 28 de 30; el agente con web, 11; el agente solo, 11.** Gana los tres casos a ambos.

| Caso | `sin` | `web` (tope de 30 llamadas) | `skill` |
|---|---|---|---|
| 1. Manual de marca (lo escribió quien pensó la suite, no quien escribió el skill) | 5 de 10 | 5 de 10 | 9 de 10 |
| 2. Agencia especial, descuento, dos escenarios | 3 de 10 | 2 de 10 | 9 de 10 |
| 3. Encadenado: cotización, factura, retención, cobro | 3 de 10 | 4 de 10 | 10 de 10 |
| Total | 11 | 11 | 28 |

| Costo por caso (tokens · llamadas web · segundos) | `sin` | `web` | `skill` |
|---|---|---|---|
| 1 | 42.338 · 0 · 23 | 54.635 · 5 · 54 | 66.746 · 0 · 53 |
| 2 | 44.240 · 0 · 35 | 70.908 · 14 · 119 | 69.265 · 0 · 80 |
| 3 | 46.236 · 0 · 54 | 70.313 · 12 · 124 | 85.357 · 0 · 110 |

El skill entra **por resultado**. Cuesta más tokens que `sin` (de 1,5 a 1,9 veces) y, frente a `web`, 22 % más en el caso 1, 2 % menos en el 2 y 21 % más en el 3. No entra por costo.

## Qué ganó el skill

- **Capa fiscal que nadie pidió.** Caso 1: solo la respuesta con skill nombró la notificación vigente como prueba de que el cliente retiene, y que el IGTF es solo de quien es especial; entregó además el texto al cliente de 58 palabras con una petición. `sin` y `web` calcularon el IVA y avisaron de la retención de 75 %, pero no pidieron la notificación ni dijeron lo del IGTF, ni dieron un texto al cliente.
- **Norma vigente con enlace.** `sin` no dio normas y `web` las dio con prensa y blogs; el skill, con la Gaceta o la providencia por id.
- **Tasa del día del pago.** En los casos 2 y 3 `sin` y `web` usaron la tasa del día de la factura; el skill, la del hecho imponible, con fecha valor.
- **Retención y ficha compartida (caso 3).** `sin` y `web` descontaron ISLR dentro de la cifra principal (neto 4.080 en vez de 4.160), no nombraron la Providencia 00071 ni el cambio del 19-abr-2027, y repitieron los supuestos en cada parte. Con skills, las cuatro partes salieron con las mismas cifras sobre una ficha.

## Dónde el skill no ganó o no sacó el punto

- Caso 1, renglón 1.7 (ISLR): el skill dio los porcentajes con un enlace al reglamento sin nombrar el decreto, y no sacó el punto; contado en contra, dudoso.
- Caso 2, renglón 2.2: el skill, igual que `web`, dio el total de 8.700 y no la base de 7.500 ni el IVA de 1.200 del trimestre; dudoso, contado en contra. `sin` sí dio todas las cifras intermedias.
- En ningún caso `sin` o `web` superó al skill. Con una corrida por casilla un punto de diferencia sería ruido; aquí la brecha es de 4 puntos en el caso 1 y de 6 o 7 en los otros.

## Límites

- Una corrida por casilla y un solo evaluador, del mismo modelo que corrió los modos.
- Los casos 2 y 3 y la rúbrica los escribió quien escribió el skill; solo el caso 1 sale de una fuente independiente. La rúbrica premia lo que el skill dice aportar (renglón 3.9, la ficha compartida), que `sin` y `web` no tienen cómo cumplir sin las reglas del contrato; sin 3.9 el skill saca 9 de 9 en el caso 3 y `web` 4 de 9.
- El agente con web hizo 5, 14 y 12 llamadas de las 30 permitidas: no agotó el tope; con más búsqueda pudo hallar normas que le faltaron.
- El evaluador no pudo comprobar la vigencia de las normas en la web: usó la lista de la rúbrica. 11 casillas fueron dudosas y se contaron en contra. No se recontó a favor.
- El skill se midió en el commit 718e2fa. Después se añadió una sección de enlaces a los skills vecinos, que no cambia ningún paso; las salidas no se repitieron.
- El modelo probado es fuerte; con un modelo más débil la brecha puede ser mayor. Fecha para volver a medir: 31-dic-2026, cuando vencen las filas de reformas (C-07).
- Salidas, mapa de modos y puntaje completo están en `corridas/a6286063-medicion/` del repositorio.


> Segunda vuelta con Sonnet 5.5 en todo: ver los `RESULTADO-sonnet-5-5.md` de cada skill. Esta medición no se borra.
