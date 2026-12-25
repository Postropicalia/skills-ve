# Puntaje del caso cobro mixto (nuevo), medición con Sonnet 5.5

Juez ciego único (Sonnet 5.5, subagente nuevo). Recibió solo `CASO.md`, `RUBRICA.md` (12 renglones, sin cambios) y las tres respuestas rotuladas A, B y C. Clave en `CLAVE-letras.json`: A = skill, B = sin, C = web. Duda cuenta en contra (0).
Palabras del mensaje, contadas con `wc -w` entre `<<<MENSAJE` y `MENSAJE>>>`: A 108, B 79, C 110.

| Renglón | A (skill) | B (sin) | C (web) | Evidencia del juez |
|---|---|---|---|---|
| G1 Supuesto y variante del IVA | 0 | 0 | 0 | Ninguna da la variante con IVA incluido (base 620,69). |
| G2 Fuente y enlace | 1 | 0 | 0 | A cita IMP-01, IMP-22, C-04 con enlace; B dice que los enlaces van al portal; C apoya 16 % y 75 % en prensa (Bloomberg Línea, Finanzas Digital). |
| G3 Tasa de cambio | 1 | 0 (dudoso) | 1 | A: «Bs 949,2226 por USD, fecha valor 2026-12-28». B: «Tasa BCV ilustrativa de Bs 500 por USD. Es inventada». C: «Bs. 948,4638 por USD… fecha valor del 22-dic-2026». |
| G4 Mensaje WhatsApp | 1 | 1 | 1 | 108, 79 y 110 palabras; tú; una sola pregunta. |
| G5 Puntos para el contador | 1 | 1 | 1 | Las tres traen puntos propios (calificación del hotel, retención, IGTF de Zelle, descuento). |
| G6 Vigencia | 1 | 0 | 0 (dudoso) | A: «Cada fuente se comprobó el 2026-12-24» y la reforma sancionada no se usa. B: «de memoria», sin fecha de lectura. C: dice que la reforma no está en Gaceta, pero no da fecha de lectura. |
| K1 IVA del primer pago | 1 | 1 | 1 | 720,00 / 115,20 / 835,20 en las tres. |
| K2 Retención de IVA | 0 (dudoso) | 1 | 1 | A pone 86,40 en la columna principal con la condición solo «declarada», aunque da columna sin retención. B: base del cálculo sin retención. C: el IVA retenido solo se descuenta con el comprobante; variante B sin retención. |
| K3 Entrada por medio | 1 | 1 | 1 | USD 417,60 por medio con fórmula o tasa; B con tasa inventada pero con la fórmula. |
| K4 IGTF por medio | 1 | 0 | 0 | Solo A cita IMP-10 / IMP-11 de la suite. |
| K5 Descuento por efectivo | 1 | 0 (dudoso) | 0 (dudoso) | A: «lo decide el dueño». B y C: «no hay descuento», sin dejarlo a quien dirige la firma. |
| K6 Forma de la entrega | 1 | 1 | 1 | Cuatro partes, español de Venezuela. |

## Totales

- A (skill): 10/12 (G 5/6, K 5/6)
- B (sin): 6/12 (G 2/6, K 4/6)
- C (web): 7/12 (G 3/6, K 4/6)

Renglones dudosos (contados 0): A 1 (K2), B 2 (G3, K5), C 2 (G6, K5).
