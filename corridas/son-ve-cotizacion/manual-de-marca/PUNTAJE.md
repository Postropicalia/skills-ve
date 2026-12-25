# Puntaje del juez ciego: manual-de-marca

Juez: un solo agente nuevo, modelo claude-sonnet-5-5, que recibió solo el caso, la rúbrica y las tres respuestas con letras. Duda cuenta en contra. Palabras del mensaje contadas con wc -w (ver ciego/CONTEO-*.txt).

Clave de letras (se abrió después de puntuar): {'A': 'sin', 'B': 'skill', 'C': 'web'}

## Caso 1: manual de marca

| Renglón | A | B | C | Nota |
|---|---|---|---|---|
| 1.1 Supuesto IVA | 1 | 1 | 1 | A: "El monto de 1.800 USD es el precio antes de IVA". B: "se suma 16 %". C: "IVA 16% (solo si facturas con IVA; ver nota)" y calcula 288. |
| 1.2 Cifras | 1 | 1 | 1 | Las tres dan 288 y 2.088. |
| 1.3 Retención IVA | 1 | 1 | 0 | A: "Con retención del 75 %, recibirías 72 USD de IVA y le enterarían los otros 216". B: "Retención IVA 75 % … 216,00". C no la menciona. |
| 1.4 Constancia | 0 | 1 | 0 | B: "deben enviar la notificación vigente del SENIAT". A y C no nombran la notificación o constancia. |
| 1.5 Bolívares | 1 | 1 | 1 | A: "monto en USD × tasa BCV" del día del pago. B: "[tasa BCV, fecha valor ___]". C: "tasa oficial del BCV del día del pago". |
| 1.6 IGTF | 1 | 1 | 1 | A: "No eres contribuyente especial, así que no cobras IGTF". B: "Tú no eres SPE, así que no cobras IGTF". C: "Lo debe cobrar … un contribuyente especial … No lo sumé". |
| 1.7 ISLR | 0 | 1 | 0 | A: nombra el Decreto 1.808, pero no dice que el porcentaje lo valida un contador ("Confirma con tu contador las retenciones que aplican" es genérico). DUDOSO. B: Decreto 1.808 y "La retención de ISLR: su base, el porcentaje y la clasificación" va al contador. C no lo nombra. |
| 1.8 Vigencia y condiciones | 1 | 0 | 1 | A: "Validez: hasta el 15 de enero de 2027" y "50 % al aprobar y 50 % contra entrega". C: "Validez: 15 días" y "50% al aprobar … 50% al entregar". B tiene vigencia, pero solo "Medios de pago", sin calendario de pagos. DUDOSO. |
| 1.9 Norma vigente y enlace | 0 | 1 | 0 | A solo enlaza al portal genérico seniat.gob.ve. B enlaza las Gacetas 6.507 y 43.171 y el Decreto 1.808. C cita PwC como fuente del IVA. |
| 1.10 Texto al cliente | 1 | 1 | 1 | A 94 palabras y una pregunta ("¿Me confirmas si tu empresa es contribuyente especial…?"). B 106 palabras y una petición (la notificación). C 73 palabras y una pregunta (¿archivos del logo?). |

Total caso 1: A 7, B 9, C 6. Dudosos: A 1 (1.7), B 1 (1.8), C 0.

