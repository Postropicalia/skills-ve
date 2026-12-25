# Resultado de la medición de ve-cobro-divisas con Sonnet 5.5

Medido el 24-dic-2026 con `claude-sonnet-5-5` en las respuestas y en el juez.

**El skill saca 10 de 12; el agente con web, 7; el agente solo, 6.**

Las tres respuestas por caso y el juez usaron `claude-sonnet-5-5`, cada una en un subagente nuevo. Caso: `corridas/cobro-mixto-nuevo/CASO.md`; rúbrica de 12 renglones: `RUBRICA.md` (no se cambió). Respuestas, clave y puntaje en `corridas/son-ve-cobro-divisas/cobro-mixto-nuevo/`.

## Puntos (de 12)

| Caso | skill | web | sin |
|---|---|---|---|
| cobro-mixto-nuevo | 10 | 7 | 6 |

Con skill: 10 puntos contra 7 con web y 6 sin nada. El skill saca 3 puntos a la web y 4 al agente solo. El número del skill empató con la medición anterior del mismo caso (10/12); no bajó. El agente solo subió de 5 a 6 y la web de 4 a 7 respecto de las corridas antiguas (otro modelo, otra corrida: no es comparable punto a punto).

Los puntos que separan al skill: G2 (enlace a la norma por id), K4 (IGTF con norma de la suite), G6 (fecha de lectura) y, con el solo, G3 (tasa con fecha valor). Las tres respuestas dejan en 0 G1 (nadie da la variante con IVA incluido). El skill pierde K2: pone la retención de 86,40 en la columna principal con la calificación solo «declarada», aunque da la columna sin retención.

## Costo de cada corrida

| Corrida | Tokens | Llamadas a herramientas | Segundos |
|---|---|---|---|
| sin | 46.175 | 0 | 63 |
| web | 76.117 | 19 | 162 |
| skill | 77.185 | 10 | 111 |
| juez | 62.730 | 5 | 40 |

## Palabras del mensaje (wc -w)

skill 108, sin 79, web 110. Las tres cumplen el tope de 120.

## Límites

- Una corrida por celda y un solo juez: un punto de diferencia puede ser ruido.
- Renglones dudosos contados en contra: skill 1 (K2), web 2 (G6, K5), sin 2 (G3, K5). Si se leyeran a favor, el skill subiría a 11, la web a 9 y el agente solo a 8.
- La rúbrica tiene dos defectos ya señalados en la medición anterior: G1 pide una variante que el caso no pide, y K4/G2 piden ids de la suite, que solo el skill puede dar.
- El juez no pudo verificar la web; usó la rúbrica y lo que dice cada respuesta.
- El subagente «sin» no tiene herramientas; el de «web» y el de «skill» se limitaron por instrucción, no por permisos.
