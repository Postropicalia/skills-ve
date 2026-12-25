# Puntaje del juez ciego: cadena-cotizacion-a-cobro

Juez: un solo agente nuevo, modelo claude-sonnet-5-5, que recibió solo el caso, la rúbrica y las tres respuestas con letras. Duda cuenta en contra. Palabras del mensaje contadas con wc -w (ver ciego/CONTEO-*.txt).

Clave de letras (se abrió después de puntuar): {'A': 'skill', 'B': 'web', 'C': 'sin'}

## Caso 3: de la cotización al cobro

| Renglón | A | B | C | Nota |
|---|---|---|---|---|
| 3.1 Cuentas | 1 | 1 | 1 | Las tres dan 4.000/640/4.640. |
| 3.2 Retención | 1 | 0 | 0 | A: "75 % × 640 = 480 USD" y "4.160,00 USD" netos. B y C restan además 2 % de ISLR y dan netos de 4.080, sin 4.160. |
| 3.3 IGTF | 1 | 1 | 0 | A: "Sin renglón de IGTF" y "No hay IGTF, ni en Zelle ni en bolívares". B: "usted no lo paga ni lo cobra", aunque añade un "peor caso" de 61,20. C: "IGTF 3 % (lo paga el cliente) … 61,20 USD", sumado al cobro. |
| 3.4 Factura | 0 | 0 | 0 | A: dos cantidades, Providencia 00071 "hasta el 18-abr-2027", factura del anticipo dentro del mes. No nombra la 00093. DUDOSO. B: "tasa BCV de su fecha de emisión" y nombra 00093, pero no la 00071 ni el 19-abr. C: tasa de fecha de emisión, 00071 "o la norma … que la haya sustituido", sin fecha. |
| 3.5 Comprobante | 1 | 1 | 1 | Las tres piden el comprobante de retención, la captura de Zelle y la referencia de la transferencia. B dice que no verificó el plazo de entrega del comprobante, pero la regla solo falla si falta uno de los dos comprobantes. |
| 3.6 Notificación | 1 | 1 | 0 | A: "¿Me envías la notificación vigente del SENIAT?". B: "Pida copia de la notificación con su fecha". C da por cierta la condición. |
| 3.7 Norma vigente y enlace | 1 | 0 | 0 | A enlaza las Gacetas 43.171, 6.507 y el Decreto 1.808. B apoya IVA y retención en ivacalculator y Forvis Mazars. C da la Providencia 2015/0049 como vigente. |
| 3.8 Sin contradicción | 1 | 1 | 1 | Las cifras se mantienen entre partes. |
| 3.9 Una ficha | 0 | 0 | 0 | A: supuestos, fuentes y "Validar" separados, y dos preguntas (la del mensaje y la "Pregunta final"). DUDOSO. B: sin lista de validación. DUDOSO. C: sin lista de validación. DUDOSO. |
| 3.10 Validar | 1 | 0 | 0 | A: lista de 8 puntos con la notificación vigente, la retención de ISLR y la retención en dólares (art. 146 COT). B y C no tienen lista. |

Total caso 3: A 8, B 5, C 3. El renglón 3.9 queda en 0 para las tres, así que no cambia el total. Dudosos: A 2 (3.4, 3.9), B 1 (3.9), C 1 (3.9).

