---
name: ve-base
description: 'Base común de los skills ve- sobre dominios venezolanos: la ficha del caso CASO-VE.md, las reglas para combinar skills, las cifras comunes con fuente y vencimiento, el lector de la tasa oficial del BCV y el avisador de cifras vencidas. Usar cuando un caso toca a más de un skill ve-, cuando se pide "la tasa del BCV de hoy" o "¿qué cifras están vencidas?", o al escribir un skill nuevo. No resuelve un tema: eso es de cada ve-*.'
metadata:
  version: "0.2.0"
---

# ve-base: lo que comparten los skills

No resuelve un tema. Es lo que todos los skills `ve-*` leen antes de trabajar.

| Archivo | Para qué |
|---|---|
| [CONTRATO.md](CONTRATO.md) | La ficha `CASO-VE.md`, las diez reglas y los límites de la suite |
| [cifras.md](cifras.md) | Cifras que usa más de un dominio, con fuente, fecha y vencimiento |
| [scripts/tasa_bcv.py](scripts/tasa_bcv.py) | Lee la tasa oficial que vale para una fecha, con su fecha valor. No la guarda |
| [scripts/vencidos.py](scripts/vencidos.py) | Dice qué cifras y normas hay que volver a comprobar |
| [scripts/comprobar.py](scripts/comprobar.py) | Comprueba nombres, colección, lo venezolano de cada skill, enlaces, ids citados y vencidos de toda la suite |
| [scripts/renombrar.py](scripts/renombrar.py) | Cambia el nombre de un skill en toda la suite |
| [PLANTILLA-SKILL.md](PLANTILLA-SKILL.md) | Las partes de un dominio y de un skill, y la regla de entrada |

Los scripts usan solo la biblioteca estándar de Python 3. No instalan nada.

## Cuándo se usa

1. **Al empezar un caso.** Si no hay `CASO-VE.md`, créalo con la forma del contrato y llena `## Caso` y
   `## Partes` con lo que ya se sabe. Lo que falte va a `## Supuestos` (regla 5).
2. **Antes de escribir un monto en bolívares.** Corre `python3 scripts/tasa_bcv.py --fecha AAAA-MM-DD` con
   el día del pago o del hecho que se factura, y copia la línea entera, con su fecha valor y su hora de
   lectura. Si el script no puede leer, abre https://www.bcv.org.ve/ y mira la fecha valor; si tampoco, deja
   la fórmula y dilo.
3. **Antes de usar una cifra o una norma.** Mira su columna `vence`. Para todas a la vez:
   `python3 scripts/vencidos.py cifras.md ../ve-*/normas.md`.
4. **Al combinar skills.** Cada uno escribe su sección; `## Supuestos`, `## Validar` y `## Fuentes usadas`
   se acumulan. Si dos chocan, regla 8.

## La tasa y su fecha valor

El BCV publica cada tarde la tasa del día hábil bancario siguiente ([C-05](cifras.md)). Por eso la portada
puede mostrar una fecha valor posterior a hoy, y copiarla como «la de hoy» es un error. El lector lo resuelve:

- Si la fecha pedida tiene tasa propia, la da.
- Si la fecha pedida no es día hábil bancario, da la anterior y la siguiente. Para la base del IVA de una
  factura vale la siguiente (Ley de IVA, artículo 25). Para convertir un pago, la que las partes pactaron.
- Si la fecha pedida es posterior a la última publicada, da la última y dice que es una estimación.

Las tasas de días anteriores salen de bcv.today, un tercero que republica al BCV; la salida lo dice. La
cifra oficial de esos días está en las hojas de
https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc.
