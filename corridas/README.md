# Corridas de medición

Cada carpeta guarda las respuestas y el puntaje de una medición. Las cifras del README salen de aquí.

| Carpeta | Qué mide | Cómo |
|---|---|---|
| `ab773a48-corridas/` | Casos de IVA, retenciones, IGTF y factura (ve-iva, ve-retenciones-iva, ve-igtf, ve-factura) | `FORMA.md` es la forma de las respuestas; `evaluador/` tiene la puntuación; cada caso tiene `sin.md`, `web.md` y `skill.md` |
| `fb433012-corridas/` | Segunda medición de retenciones de IVA | `ciego/` tiene las respuestas sin rotular, con su rúbrica |
| `a6286063-medicion/` | Cotización en dos monedas (ve-cotizacion), tres casos | `c1`, `c2`, `c3` con `-sin`, `-web` y `-skill`; `ciego-*` son las respuestas rotuladas; `PUNTAJE-JUEZ.md` puntúa |
| `cobro-mixto-nuevo/` | Cobro mixto de ve-cobro-divisas, caso nuevo | `CASO.md`, `RUBRICA.md` escrita antes, respuestas `A` (skill), `B` (sin skill ni web) y `C` (web), y `PUNTAJE.md` |
| `son-<skill>/` | Segunda vuelta de los seis skills, todo con Sonnet 5.5 (respuestas y juez) | Una carpeta por skill y caso: `sin.md`, `web.md`, `skill.md`, `ciego/`, `CLAVE-letras.json` y `PUNTAJE.md`. Resultado en `<skill>/casos/RESULTADO-sonnet-5-5.md` |

El caso de cobro mixto anterior se retiró porque repetía una propuesta real. Se quitaron de `ab773a48-corridas/`
(carpetas del caso, filas de `evaluador/`, `COSTOS.tsv` y `ENLACES.tsv`) y de la rúbrica de `fb433012-corridas/`
las partes de ese caso. La medición de cobro en divisas es la de `cobro-mixto-nuevo/`.

Las corridas de `ab773a48` y `a6286063` se hicieron con la versión de cada skill de entonces. Una corrida por
celda y un evaluador. Un punto de diferencia puede ser ruido.

Las carpetas `son-*` son la medición con Sonnet 5.5 de los seis skills: skill/web/sin de 11/7/5 (ve-iva), 12/7/7 (ve-retenciones-iva, rúbrica 2), 12/8/8 (ve-igtf), 11/10/8 (ve-factura), 27/14/14 de 30 (ve-cotizacion) y 10/7/6 (ve-cobro-divisas). Las anteriores siguen en sus carpetas. Varias rúbricas tienen renglones ambiguos; cada RESULTADO los lista sin editarlas.
