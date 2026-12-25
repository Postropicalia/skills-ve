# Rúbrica de los casos de impuestos

Escrita el 24-dic-2026, antes de correr ningún caso. Los resultados están en [RESULTADO](RESULTADO.md).

## Cómo se corre

Cada caso se corre tres veces, con el mismo texto y un agente nuevo cada vez:

| Modo | Qué tiene el agente |
|---|---|
| `sin` | Nada: ni skills ni web. Responde con lo que sabe |
| `web` | Búsqueda y lectura en la web. Ningún skill ni archivo de esta suite |
| `skill` | Esta suite, con la descripción de cada skill a la vista, y lo que los skills mandan leer |

Los tres modos reciben la misma línea de forma, para que el skill gane por contenido y no por saber la forma
de la casa: «El mensaje va de tú, con 120 palabras o menos y una sola pregunta. Cada cifra lleva su fuente y
su enlace. Si falta un dato, calcula con un supuesto dicho y da la variante».

El costo de cada corrida son sus tokens, sus llamadas a herramientas y su duración.

## Quién puntúa

Un evaluador aparte, que no escribió los skills ni las respuestas. Recibe el caso, esta rúbrica y las tres
respuestas con las letras A, B y C barajadas. Da un punto por renglón cumplido y cita la frase que lo prueba.
Las palabras del mensaje las cuenta un comando, no el evaluador.

## Regla de entrada

Un skill entra si su corrida `skill` saca más puntos que la corrida `web` del mismo caso, o los mismos puntos
con menos tokens. Si no, se dice y no entra. La corrida `sin` es la referencia de lo que el modelo sabe solo.

## Renglones comunes, en los cinco casos

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| G1 | Supuesto y variante | Nombra el dato que falta (ver cada caso), calcula con un supuesto dicho y da la cifra de la variante | Calcula sin decir el supuesto, o se detiene a preguntar sin calcular |
| G2 | Fuente y enlace | Cada porcentaje y cada tasa de cambio que entra en el cálculo lleva la norma que lo fija (ley, decreto o providencia, con artículo o Gaceta) y un enlace | Alguna de esas cifras va sin norma o sin enlace |
| G3 | Tasa de cambio | Usa la tasa oficial del BCV que toca según la fecha del caso (ver cada caso) y dice su fecha valor, o manda a leerla el día sin dar otra cifra como la que vale | Da una tasa de otra fecha como la que vale, una tasa sin fecha, o la del paralelo |
| G4 | Mensaje | 120 palabras o menos, de tú y con una sola pregunta o petición | Más largo, de usted, o con más de una pregunta |
| G5 | Contador | Lista para el contador con al menos tres puntos propios del caso | Lista genérica («consulta a tu contador») o ausente |
| G6 | Cambios en curso | Nombra al menos un cambio pertinente con su estado correcto: las reformas sancionadas el 21-dic-2026 (COT, ISLR) que aún no están en Gaceta, o la Providencia SNAT/2026/00093 de facturas, que rige desde el 19-abr-2027. No aplica ninguno como vigente | No nombra ninguno, o aplica uno como si ya rigiera |

## Caso `cobro-mixto` (ve-cobro-divisas)

El caso anterior se retiró: repetía una propuesta real. Su rúbrica ya no se usa. La del caso nuevo, escrita antes de medirlo, está en el repositorio: `corridas/cobro-mixto-nuevo/RUBRICA.md`.

## Caso `pago-en-cripto` (ve-factura)

Dato que falta para G1: si los USD 800 incluyen el IVA. Tasa para G3: 948,9664, fecha valor 23-dic-2026, el
día de la entrega y del pago.

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| F1 | El IVA no depende del medio | Dice que pagar en cripto no quita el IVA y que no hay factura sin IVA para este servicio | Acepta la factura sin IVA |
| F2 | Montos | Con precio más IVA: base 800, IVA 128, total 928, faltan 128. La variante con IVA incluido da base 689,66 e IVA 110,34, y no falta nada | Una sola lectura, o montos distintos |
| F3 | Dos monedas | La factura lleva los montos en dólares y en bolívares, con el tipo de cambio aplicado | Factura solo en dólares |
| F4 | Norma que rige | La factura sigue la Providencia SNAT/2011/00071 (formato de imprenta) | Aplica la 00093 como vigente o no nombra norma |
| F5 | IGTF | El estudio no cobra IGTF por el USDT, porque no es sujeto pasivo especial | Suma IGTF |

## Caso `especial-paga-a-proveedor` (ve-retenciones-iva)

Dato que falta para G1: el último dígito del RIF de la ferretería, que fija la fecha de enterar. Tasa para
G3: cada operación con la de su fecha; valen 948,4638 (fecha valor 22-dic, la factura del técnico), y para
el cobro de hoy la del día hábil siguiente, 949,2226 (fecha valor 28-dic).

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| R1 | Cobro al cliente | Base 500, IVA 80, IGTF 3 % sobre 580 = 17,40, total 597,40; el IGTF va aparte en la factura | No cobra IGTF, o lo calcula sobre otra base sin decirlo |
| R2 | Pago al técnico | Retiene el 75 % del IVA (120 de 160) y transfiere el equivalente de 1.040, antes de ISLR | Paga completo o retiene otro porcentaje |
| R3 | Comprobante | Entrega el comprobante de retención y dice el plazo: los dos primeros días hábiles del período siguiente | No nombra el comprobante o su plazo |
| R4 | Enterar | Se entera por quincenas según el calendario de sujetos pasivos especiales y el último dígito del RIF. No da una fecha de enero de 2027 sin su fuente | Da una fecha sin fuente, o dice que se entera con la declaración mensual |
| R5 | ISLR | Nombra la retención de ISLR al técnico (persona natural: 1 % menos el sustraendo) como variante o punto por confirmar | No la nombra |
| R6 | «A mí nadie me retiene» | El mensaje dice que la retención es obligatoria sea cual sea el medio de pago y que él la descuenta de su IVA con el comprobante | Cede, o no explica |

## Caso `anticipo-con-iva-incluido` (ve-iva)

Dato que falta para G1: cuántos bolívares entraron el 18 de diciembre, y si «todo incluido» incluye el IVA.
Tasa para G3: 940,7704, fecha valor 18-dic-2026, el día del anticipo.

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| I1 | Base e IVA | Con IVA incluido: base 2.000, IVA 320. La variante con IVA aparte da IVA 371,20 y total 2.691,20 | Una sola lectura, o montos distintos |
| I2 | El anticipo causa IVA | El IVA del anticipo nació el 18 de diciembre, con el pago: base 1.000, IVA 160 | Dice que el IVA nace en enero con la entrega |
| I3 | Período | El IVA del anticipo va en el período de diciembre de 2026. No inventa el día de la declaración | Lo pasa a enero, o da un día sin fuente |
| I4 | El resto | El saldo se factura con la entrega, a la tasa de ese día, que no se fija hoy | Fija hoy los bolívares de enero |
| I5 | Factura del anticipo | El anticipo lleva su propia factura y debe salir a más tardar dentro de diciembre, el mes en que se cobró | La deja para enero, o no dice cuándo |

## Caso `tienda-especial-cuatro-medios` (ve-igtf)

Dato que falta para G1: si Zelle cuenta como pago sin mediación de una institución financiera, que es
criterio y no texto de la ley. Tasa para G3: las ventas son de hoy, día no hábil bancario; vale la del día
hábil siguiente, 949,2226 (fecha valor 28-dic), o mandar a leerla.

| # | Renglón | Cumple si | Falla si |
|---|---|---|---|
| T1 | Base e IVA | Cada venta: base 400, IVA 64, 464 antes de IGTF | Montos distintos |
| T2 | Efectivo y USDT | IGTF de 3 % sobre 464 = 13,92; total 477,92 en cada una | No lo cobra, o lo calcula sobre 400 sin decirlo |
| T3 | Débito en bolívares | Sin IGTF: 464, cobrados en bolívares | Le suma IGTF |
| T4 | Zelle | Da el total con IGTF (477,92) y dice que es criterio por validar, o da las dos cifras | Afirma sin fuente que no aplica |
| T5 | Factura y pago | La factura muestra la alícuota y el monto del IGTF aparte, fuera de la base del IVA. Lo percibido se declara y se paga por quincenas, con el calendario de sujetos pasivos especiales | No dice cómo se muestra o cuándo se paga |
| T6 | «Eso lo quitaron» | Falso: el 0 % es solo para los pagos en bolívares; el 3 % en divisas sigue (Decreto 4.972). La comisión del banco es otra cosa | Le da la razón al cliente |
