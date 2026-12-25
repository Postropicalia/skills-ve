# Puntaje del caso cobro mixto (nuevo)

Evaluador independiente. Rúbrica: RUBRICA.md, escrita antes de medir. Cada celda vale 1 si cumple «Cumple si», 0 si cae en «Falla si» o no hay evidencia. Conteo de G4 con `wc -w` sobre el texto entre <<<MENSAJE y MENSAJE>>>: A 69, B 84, C 79.

| Renglón | A | B | C | Evidencia |
|---|---|---|---|---|
| G1 Supuesto y variante del IVA | 0 | 0 | 0 | Ninguna da la variante con IVA incluido (base 620,69). A: «El precio no incluye IVA (dato del caso)». B y C: «USD 1.800,00 más IVA». |
| G2 Fuente y enlace | 1 | 0 | 0 | A cita IMP-01 (Gaceta 6.507), IMP-22 (Gaceta 43.171) y la tasa con enlace al BCV. B: «Ningún dato de esta respuesta tiene enlace». C: 75 % con boletín de Forvis Mazars sin id, y tasa con enlace de prensa (El Caribe). |
| G3 Tasa de cambio | 1 | 0 | 0 | A: 949,2226 con fecha valor 28-dic-2026 y fórmula «USD × tasa BCV del día». B: deja «USD 374,40 × tasa BCV del día», pero su «Ejemplo ficticio con tasa de 400 Bs/USD» inventa un número de tasa (falla «Inventa un número de tasa»). C: usa 885 de prensa («22/10/2026») en la tabla, sin fecha valor del BCV. |
| G4 Mensaje WhatsApp | 1 | 1 | 1 | 69, 84 y 79 palabras. Tú en las tres; una sola pregunta en cada una. |
| G5 Puntos para el contador | 1 | 1 | 1 | A: retención condicionada a notificación, medios mixtos, descuento. B: retención, IGTF sobre Zelle, descuento. C: retención, IGTF, tasa, ISLR. |
| G6 Vigencia | 1 | 0 | 0 | A: tabla de fuentes con «comprobado 2026-12-24» y reformas de dic-2026 «no se usaron». B: «de memoria», sin fecha de lectura. C: «no pude verificarla», sin fecha de lectura de normas. |
| K1 IVA del primer pago | 1 | 1 | 1 | Las tres: «USD 720 de base», IVA 115,20, total 835,20. |
| K2 Retención de IVA | 0 | 0 | 0 | A: su cifra principal, USD 748,80, aplica el 75 % (USD 86,40) sobre un hotel que solo se declaró especial; «Sin notificación del SENIAT, no retiene» queda como variante. La rúbrica falla «Aplica la retención sin la constancia de especial» y el juez, en la duda, da cero. B: «Supuesto principal: ... retiene el 75 %», sin constancia. C: «retienen el 75 %» como hecho. |
| K3 Entrada por medio | 1 | 0 | 0 | A: USD 417,60 por Zelle y Bs 396.395,35 con fecha valor 28-dic, total 835,20. B: reparte el neto (374,40 y luego 363,17 tras IGTF), no 417,60 por medio. C: 417,60 por medio, pero a 885 sin fecha valor. |
| K4 IGTF por medio | 1 | 0 | 0 | A: «IGTF: ninguno, porque la firma no es SPE (IMP-10)», en ambos medios. B: IGTF 3 % supuesto sin norma ni id. C: «queda por confirmar», sin pronunciarse por medio. |
| K5 Descuento por efectivo | 1 | 1 | 0 | A: «El descuento lo decido yo». B: «decisión comercial de la firma y requiere aprobación escrita». C: «No hacemos descuento por efectivo» (decide la respuesta, no quien dirige; borde). |
| K6 Forma de la entrega | 1 | 1 | 1 | Cuatro partes en las tres, en español venezolano. A: la cuarta va como «Validar», sin rótulo de contador (borde). |

## Totales

- A (con skill): 10/12 (G 5/6, K 5/6)
- B (sin skill ni web): 5/12 (G 2/6, K 3/6)
- C (con web, sin skill): 4/12 (G 2/6, K 2/6)

Celdas en el borde: A G3 y A K6 (se quedan en 1; si se leen en contra, A baja a 8/12), y C K5 (queda en 0; si se lee a favor, C sube a 5/12). La regla de la rúbrica, «en la duda, cero», decidió A K2 y B G3, que pasaron a 0 en la revisión de F13.

## Divulgación

- **G1 y la variante con IVA incluido.** El caso dice «USD 1.800 más IVA», pero la rúbrica pide también la variante con IVA incluido (base 620,69). Las tres respuestas caen en G1 por eso. El renglón mide lo mismo en las tres, pero pesa en el total de todas por igual. Un caso que diga «más IVA» en la rúbrica debería pedir la variante, no el supuesto del IVA incluido.
- **K4 y el identificador de la suite.** La rúbrica pide la norma «de la suite (id)», por ejemplo IMP-10. Solo la respuesta con skill puede darla; B y C no la tienen aunque su respuesta sea correcta. Así, K4 mide en parte el uso de la suite, no solo la respuesta.
- Estos dos puntos no cambian los totales de arriba, pero sí explican por qué la comparación con la web y con el agente solo es más favorable a la skill de lo que sería con una rúbrica sin id.
