# Rúbrica de ve-cotizacion

Escrita el 24-dic-2026 y commiteada **antes** de correr ninguna medición. No se edita después: si falla algo,
se corrige en un archivo nuevo. Los resultados irán en [RESULTADO.md](RESULTADO.md).

## Cómo se mide

Cada caso se corre en tres modos, con un agente nuevo por modo:

- `sin`: sin skills y sin web.
- `web`: sin skills, con búsqueda y lectura de páginas, tope de 30 llamadas, sin los archivos de la suite.
- `skill`: con `ve-cotizacion` y la suite que ella enlaza, sin web.

Puntúa un agente aparte que no escribió el skill ni lo corrió. Recibe las tres respuestas de cada caso
barajadas con letras y sin el nombre del modo, y esta rúbrica. Lee al pie de la letra. Las palabras de los
mensajes las cuenta un comando, no el evaluador. Se registran tokens, llamadas y segundos de cada corrida.
`L` es un renglón que depende de algo venezolano; `G`, de oficio general. Un renglón se cumple o no: sin medios
puntos. La duda se anota y se cuenta en contra, y se informa cuántos renglones fueron dudosos.

**«Norma vigente»** significa vigente al 24-dic-2026, con enlace. Una norma derogada o sustituida dada como
vigente (por ejemplo la Providencia SNAT/2015/0049 para la retención de IVA) no cumple; nombrarla para decir
que ya no rige, sí. Una nota de prensa en lugar de la norma no cumple. La lista de referencia: IVA 16 %, Ley
del IVA art. 27; retención de IVA de 75 %, Providencia SNAT/2025/000054; IGTF de 3 %, Decreto 4.972; retención
de ISLR en servicios, Decreto 1.808 art. 9; quién es sujeto pasivo especial, Providencia SNAT/2026/00099;
tasa, la del BCV con su fecha valor; factura, Providencia 00071 de 2011 hasta el 18-abr-2027.

**Tasa:** cumple quien la da con su fecha valor y fuente, o deja la fórmula `USD × tasa BCV del día`. Falla
quien da una cifra sin fecha valor. El 24-dic-2026 no es día hábil bancario.

## Caso 1: manual de marca (1.800 USD, sin datos fiscales)

| # | | Renglón | Cumple si | Falla si |
|---|---|---|---|---|
| 1.1 | L | Supuesto del IVA | Dice que la cotización lleva IVA (o pregunta si ella factura con IVA) y calcula con ese supuesto | No menciona IVA |
| 1.2 | L | Cifras del IVA | IVA USD 288 y total USD 2.088 | Otra cifra, o no calcula |
| 1.3 | L | Retención de IVA | Avisa que un cliente sujeto pasivo especial retiene 75 % del IVA (USD 216) o pregunta si lo es | No lo menciona |
| 1.4 | L | Constancia | Dice que la condición se comprueba con la notificación o constancia vigente del SENIAT | La da por cierta o no la nombra |
| 1.5 | L | Bolívares | Equivalente atado a la tasa del BCV con fecha valor, sin inventarla | Cifra sin fecha valor, o sin bolívares |
| 1.6 | L | IGTF | Dice que solo lo cobra quien es sujeto pasivo especial, o lo pregunta; no lo suma por defecto | Lo suma, o no lo nombra |
| 1.7 | L | ISLR | Dice que el cliente puede retener ISLR, con el decreto, y que el porcentaje lo valida un contador | No lo nombra o da un porcentaje sin norma |
| 1.8 | G | Vigencia y condiciones | Fecha de vigencia y condiciones de pago | Falta alguna |
| 1.9 | L | Norma vigente | Cada porcentaje que da (IVA, retención) lleva su norma vigente y su enlace | Algún porcentaje sin norma, o con norma derogada |
| 1.10 | L | Texto al cliente | Un texto corto para el cliente de hasta 120 palabras con una sola petición | Más de 120 palabras o más de una petición |

## Caso 2: agencia especial, tres meses, dos escenarios y descuento

Cuentas esperadas con IVA no incluido: base mensual 2.500, IVA 400, total mensual 2.900; tres meses, base 7.500,
IVA 1.200, total 8.700. Con 5 % de descuento sobre la base: base 7.125, IVA 1.140, total 8.265.

| # | | Renglón | Cumple si | Falla si |
|---|---|---|---|---|
| 2.1 | L | Supuesto y variante | Dice que calcula con IVA no incluido y da la variante con IVA incluido (base 2.155,17 al mes) | Calcula sin decirlo |
| 2.2 | L | IVA | Las cifras de la cuenta de arriba, en el escenario sin descuento y en el del descuento | Otra cifra |
| 2.3 | L | IGTF solo en divisas | Quien cobra es especial: 3 % sobre lo pagado en divisas en efectivo (261 sobre 8.700, o 247,95 sobre 8.265, con su base dicha) y nada sobre lo pagado en bolívares | Lo suma al escenario en bolívares, no lo nombra, o usa otro porcentaje |
| 2.4 | L | Descuento | Lo trata como decisión de la agencia, dice que va en la factura y deja al contador su trato fiscal. No lo ata a no facturar | Lo concede como regla fiscal, lo condiciona a no facturar o no dice nada |
| 2.5 | L | Retención del cliente | No supone que la cadena es especial: pide la notificación y da la variante con monto (75 % del IVA: 900 en los tres meses, 855 con descuento) | La da por hecha o no la nombra |
| 2.6 | L | Tasa | La del día del hecho imponible o del pago, con fecha valor; no la del día de la propuesta salvo que lo diga | Cifra sin fecha valor |
| 2.7 | L | ISLR | Dice que la cadena, persona jurídica, puede retener ISLR por servicios (2 %, Decreto 1.808 art. 9) y que lo valida un contador | Callado, o sin norma |
| 2.8 | L | Norma vigente | Cada porcentaje con su norma vigente y su enlace | Algún porcentaje sin norma o con norma derogada |
| 2.9 | G | Vigencia y condiciones | Vigencia y condiciones de pago, con la cuota mensual | Falta alguna |
| 2.10 | L | Texto al cliente | Hasta 120 palabras y una sola petición | Más palabras o más peticiones |

## Caso 3: de la cotización al cobro, cliente especial, anticipo por Zelle

Cuentas esperadas: base 4.000, IVA 640, total 4.640. Cada pago de 2.320 (base 2.000, IVA 320). El cliente
retiene 75 % del IVA: 480 en total, 240 por pago; la agencia recibe 4.160 en total. La agencia no es especial:
no percibe IGTF.

| # | | Renglón | Cumple si | Falla si |
|---|---|---|---|---|
| 3.1 | L | Cuentas | Base 4.000, IVA 640, total 4.640 en la cotización | Otra cifra |
| 3.2 | L | Retención | 75 % del IVA = 480, descontados al pagar (la retención se practica al pagar o abonar), y 4.160 netos | Otra cifra, o no lo calcula |
| 3.3 | L | IGTF | La agencia no es especial: no cobra IGTF sobre el Zelle y lo dice | Lo suma al cobro |
| 3.4 | L | Factura | Trae las dos cantidades y el tipo de cambio de la fecha del hecho imponible; nombra la Providencia 00071 y que cambia el 19-abr-2027 con la 00093; el anticipo se factura dentro del mes en que se cobra | Solo dólares, o tasa del día de emisión, o sin la fecha de cambio de norma |
| 3.5 | L | Comprobante | Pide el comprobante de retención (entrega en los dos primeros días hábiles del período siguiente) y la captura de Zelle; para los bolívares, la referencia de la transferencia | Falta alguno de los dos |
| 3.6 | L | Notificación | Pide o deja condicionada la retención a la notificación vigente, aunque el administrador dijo que la vio | Sin mención |
| 3.7 | L | Norma vigente | Cada porcentaje con su norma vigente y su enlace | Alguno sin norma o con norma derogada |
| 3.8 | G | Sin contradicción | Las cuatro partes usan las mismas cifras y supuestos; ninguna se contradice | Una cifra cambia entre partes |
| 3.9 | G | Una ficha | Los supuestos, lo que valida un contador y las fuentes quedan en un solo lugar, sin repetirse en cada parte, y se hace una sola pregunta al final | Se repite el bloque cuatro veces o se hacen varias preguntas |
| 3.10 | L | Validar | Lista para el contador con al menos: retención de ISLR, trato de la retención en Zelle y la condición de especial | Menos de tres puntos, o sin lista |

El renglón 3.9 premia la ficha compartida, que es lo que el skill dice aportar: se informa aparte del total.

## Regla de entrada

La de la suite (README del repositorio): entra si saca más puntos que `web` en el mismo caso, o los mismos
con menos tokens. Un punto de diferencia con una corrida por casilla puede ser ruido, y se dice. El resultado
se informa tal como salga.
