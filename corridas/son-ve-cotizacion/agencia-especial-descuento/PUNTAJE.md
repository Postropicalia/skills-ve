# Puntaje del juez ciego: agencia-especial-descuento

Juez: un solo agente nuevo, modelo claude-sonnet-5-5, que recibió solo el caso, la rúbrica y las tres respuestas con letras. Duda cuenta en contra. Palabras del mensaje contadas con wc -w (ver ciego/CONTEO-*.txt).

Clave de letras (se abrió después de puntuar): {'A': 'web', 'B': 'skill', 'C': 'sin'}

## Caso 2: agencia especial y descuento

| Renglón | A | B | C | Nota |
|---|---|---|---|---|
| 2.1 Supuesto y variante | 0 | 1 | 0 | B: "no incluye IVA … la base sería 2.500 ÷ 1,16 = 2.155,17". A y C no dicen el supuesto ni dan la variante. |
| 2.2 Cifras IVA | 1 | 1 | 1 | Las tres dan 400/2.900/1.200/8.700 y 7.125/1.140/8.265. |
| 2.3 IGTF solo en divisas | 1 | 1 | 1 | Las tres dan 247,95 sobre 8.265 y 0 en bolívares. |
| 2.4 Descuento | 0 | 1 | 0 | B: "El descuento es decisión de la agencia, va en la factura y no es a cambio de no facturar", y el trato fiscal va al contador. A: "Ese orden es mi criterio". C: "Descuento… se aplica a la base". Ni A ni C dicen que va en factura ni lo remiten al contador. |
| 2.5 Retención del cliente | 0 | 1 | 0 | B: "con notificación a la vista", 855, y el mensaje pide la notificación. A y C dan la variante con monto (900/855), pero no piden la notificación. C: "Supongo una retención del 75 %". DUDOSO en C. |
| 2.6 Tasa | 0 | 1 | 0 | B: "La tasa de cada factura es la del día del hecho imponible" y usa 949,2226 con fecha valor. A usa 888,89 del 29-oct de un medio secundario y dice "tasa BCV de su fecha de emisión". DUDOSO. C usa 500 sin fecha valor. |
| 2.7 ISLR | 0 | 1 | 0 | B: "puede retener 2 % ([IMP-40] Decreto 1.808)" y lo valida el contador. A: "No pude confirmar el porcentaje", sin norma. C: 2 % y Decreto 1.808 con enlace genérico y "Confirma el porcentaje". DUDOSO. |
| 2.8 Norma vigente y enlace | 0 | 1 | 0 | A cita vLex, PwC y prensa. B enlaza Gacetas. C da la Providencia 0049 de 2015 para el 75 % ("o la que la haya sustituido") y enlaces genéricos. |
| 2.9 Vigencia y condiciones | 0 | 1 | 1 | B: "Vigencia: hasta el 8-ene-2027" y "2.900 USD al mes". C: "La cotización vale 15 días" y "US$ 2.900 por mes". A solo sugiere una validez ("por ejemplo hasta el 15 de enero") fuera del mensaje. DUDOSO. |
| 2.10 Texto al cliente | 1 | 1 | 1 | A 85 palabras y una pregunta (¿con cuál escenario?). B 117 palabras y una petición (la notificación). C 101 palabras y una pregunta. |

Total caso 2: A 3, B 10, C 4. Dudosos: A 2 (2.6, 2.9), B 0, C 2 (2.5, 2.7).

