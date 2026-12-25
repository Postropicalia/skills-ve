# CASO-VE: anticipo de diciembre con precio «todo incluido»

Skills usados: `ve-base` (contrato, cifras, lector de tasa, vencidos), `ve-iva` (dueño del cálculo),
`ve-factura` (qué dice la factura del anticipo) y, solo para el dato de los bolívares recibidos,
`ve-cobro-divisas`. `ve-retenciones-iva` y `ve-igtf` no aplican (se dice por qué en el punto 2).
Comprobación de vigencia corrida hoy con `vencidos.py`: 42 filas, 42 vigentes, 0 con problema.

Abreviatura: LIVA es la Ley de IVA, [Gaceta 6.507 extraordinaria del 29-ene-2020](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
leída el 24-dic-2026.

## Caso

Taller de carpintería de Barquisimeto (Lara) cotizó unas mesas a un restaurante en USD 2.320 «todo
incluido»; el presupuesto firmado no nombra el IVA. El 18-dic-2026 el restaurante transfirió en bolívares
la mitad, como anticipo. Entrega y resto del pago: finales de enero de 2027. No hay factura emitida. Hoy
es 24-dic-2026. Moneda de cuenta: dólares.

## Partes

- **Taller:** persona jurídica, contribuyente ordinario del IVA, no calificado como sujeto pasivo especial.
- **Restaurante:** no es sujeto pasivo especial, según dijo el dueño del taller (declarado, no comprobado).

## Supuestos

| Dato que faltaba | Supuesto usado | Qué cambia si es al revés |
|---|---|---|
| Si «todo incluido» incluye el IVA | Sí lo incluye: base = precio ÷ 1,16 | El IVA se suma: total USD 2.691,20 (variante A) |
| Cuántos bolívares entraron el 18-dic | El equivalente de USD 1.160 a la tasa oficial de ese día: Bs 1.091.293,66 | Con otro monto, la factura sale de lo que entró (variante B) |
| Si las mesas son obra por encargo o mercancía en existencia | Obra por encargo: es servicio aunque el taller ponga la madera | Venta de un bien: cambia la regla del momento (variante D) |
| Si un anticipo parcial hace nacer el IVA solo por lo cobrado | Sí, solo por la mitad cobrada | Nace por todo el precio en diciembre (variante C) |
| Si la operación está gravada | Gravada al 16 % | Exenta: se pregunta al contador |

Los supuestos primero y cuarto son la lectura usual, pero no están leídos en norma: van al contador (punto 4).

## 1. Cuánto es base y cuánto es IVA (`ve-iva`)

La alícuota general es 16 % ([LIVA, artículos 27 y 63](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobado el 24-dic-2026). Como el precio ya trae el impuesto adentro, no se le calcula 16 % encima: se
divide entre 1,16.

| Concepto | Cuenta | USD |
|---|---|---|
| Base (precio de las mesas) | 2.320 ÷ 1,16 | 2.000,00 |
| IVA 16 % | 2.000 × 16 % | 320,00 |
| Total pactado | | 2.320,00 |

Por qué: el presupuesto firmado dice «todo incluido», y el IVA se traslada al cliente y va en la factura en
renglón aparte del precio ([LIVA, artículos 29 y 54](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobado el 24-dic-2026). El cliente paga USD 2.320 y nada más; el taller se queda con USD 2.000 y los
USD 320 son del fisco.

**Variante A, si «todo incluido» no incluyera el IVA:** base USD 2.320,00, IVA USD 371,20, total
USD 2.691,20. En ese caso el anticipo de USD 1.160 sería solo precio y faltaría cobrar su IVA: USD 185,60
(Bs 174.606,99 a la tasa del 18-dic, abajo).

## 2. Qué pasa con el anticipo del 18 de diciembre

### El IVA nació el 18 de diciembre (`ve-iva`)

Unas mesas hechas por encargo son un servicio aunque el taller ponga los materiales, y el IVA de un servicio
nace con lo primero que ocurra entre factura, ejecución, pago, exigibilidad del pago o entrega
([LIVA, artículo 4 numeral 4 y artículo 13 numeral 3 literal e](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobado el 24-dic-2026). Lo primero fue el pago del 18-dic-2026. Esperar a enero para facturarlo todo
junto no corresponde.

### Tasa

La base en dólares se convierte a bolívares con el tipo de cambio del día del hecho imponible, no con el de
hoy ni con el de la entrega ([LIVA, artículo 25](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobado el 24-dic-2026). El 18-dic-2026 fue día hábil bancario y tiene tasa propia. Lectura del lector
de la suite:

`Bs 940,77040000 por USD | fecha valor 2026-12-18 | para el 2026-12-18 | https://bcv.today/api/v1/history/2026-12-18.json | leída 2026-12-24T04:11-04:00 | tercero que republica al BCV: la cifra oficial está en https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc`

### Cuenta del anticipo

| Concepto | USD | Bs a 940,7704 (fecha valor 18-dic-2026, [bcv.today](https://bcv.today/api/v1/history/2026-12-18.json)) |
|---|---|---|
| Base | 1.000,00 | 940.770,40 |
| IVA 16 % | 160,00 | 150.523,26 |
| Total del anticipo | 1.160,00 | 1.091.293,66 |

**Variante B, si entró otro monto en bolívares:** la factura sale de lo que de verdad entró. Base = Bs
recibidos ÷ 1,16; IVA = Bs recibidos − base; abono al precio en dólares = Bs recibidos ÷ 940,7704. Si entró
menos de Bs 1.091.293,66, una causa posible es que el restaurante, si es persona jurídica, restó 2 % de
ISLR ([Decreto 1.808, artículo 9 numeral 11](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones),
comprobado el 24-dic-2026): Bs 18.815,41 si lo calculó sobre la base (entrarían Bs 1.072.478,25) o
Bs 21.825,87 si lo calculó sobre el total (entrarían Bs 1.069.467,79). Esa resta no cambia el IVA ni la
factura; el restaurante debe entregar su comprobante.

**Variante C, si el IVA naciera por todo el precio con el primer pago:** el débito de diciembre sería
USD 320,00, Bs 301.046,53, sobre una base de USD 2.000,00, Bs 1.881.540,80, y en enero no quedaría IVA por
declarar de este trabajo.

**Variante D, si las mesas fueran mercancía en existencia (venta de un bien):** el IVA nace con la factura,
el pago del precio o la entrega, lo primero ([LIVA, artículo 13 numeral 1 literal b](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)),
y la factura de un bien se emite al entregarlo ([LIVA, artículo 55](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
Si un anticipo cuenta ahí como «pago del precio» lo decide el contador. Los montos no cambian; cambia el mes.

### Sí lleva factura, y es de diciembre (`ve-factura`)

- **Plazo.** La factura de un servicio se emite a más tardar dentro del mes en que se cobra
  ([LIVA, artículo 55](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
  comprobado el 24-dic-2026). Cobro del 18-dic: **fecha límite, 31-dic-2026**. Todavía está a tiempo.
  Conviene no dejarla para el último día: 24, 25 y 31 de diciembre no son hábiles bancarios
  ([calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf),
  comprobado el 24-dic-2026); quedan el lunes 28, el martes 29 y el miércoles 30.
- **Fecha.** La del día de diciembre en que se emita. Lo que viene del 18-dic es la tasa, no la fecha.
  Que no deba llevar la fecha del 18 no está en las normas leídas: va al contador.
- **Tasa.** Bs 940,7704 por USD, fecha valor 18-dic-2026. No la del día en que se emita.
- **Norma de facturas que rige.** La Providencia SNAT/2011/00071, hasta el 18-abr-2027
  ([transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html),
  comprobado el 24-dic-2026). Vale para la factura de diciembre y para la de enero. Desde el 19-abr-2027
  rige la Providencia SNAT/2026/00093 ([Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf)).

Lo que debe decir la factura del anticipo (la emite el taller por su medio autorizado; aquí solo va la guía):

| Renglón | Contenido |
|---|---|
| Denominación y números | «Factura», número consecutivo y número de control |
| Emisor y cliente | Nombre o razón social, domicilio y RIF del taller y del restaurante |
| Fecha | El día de diciembre en que se emite |
| Descripción | Anticipo de 50 % por fabricación de mesas según presupuesto firmado, con cantidad y precio |
| Base imponible al 16 % | USD 1.000,00 — Bs 940.770,40 |
| IVA 16 %, en renglón aparte | USD 160,00 — Bs 150.523,26 |
| Total | USD 1.160,00 — Bs 1.091.293,66 |
| Tipo de cambio aplicado | Bs 940,7704 por USD, fecha valor 18-dic-2026 |

Las dos monedas y el tipo de cambio van porque la operación se pactó en dólares (Providencia 00071,
artículo 13 numeral 14, misma transcripción). Una factura solo en dólares no cumple. Como comprobante del
cobro se guarda la referencia de la transferencia del 18-dic.

### Período

El IVA se determina por meses calendario ([LIVA, artículos 32 y 47](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
comprobado el 24-dic-2026). No todo va en enero:

| Hecho | Base USD | IVA USD | IVA en Bs | Período |
|---|---|---|---|---|
| Anticipo cobrado el 18-dic-2026 | 1.000,00 | 160,00 | 150.523,26 | Diciembre de 2026 |
| Resto, con la entrega o el pago de enero (lo primero) | 1.000,00 | 160,00 | USD 160 × tasa oficial de ese día | Enero de 2027 |

El débito de diciembre se presenta en la declaración de ese mes, que se hace en enero de 2027. El día
exacto en que declara un contribuyente ordinario no se leyó: lo da el contador. El monto en bolívares de
enero no se calcula hoy porque su tasa no existe todavía; si el día del hecho no es hábil bancario, vale la
del día hábil siguiente (el 1-ene no lo es; los lunes 11 y 18 de enero los nombra la prensa y el calendario
de 2027 no se halló).

### Lo que no aplica

- **Retención de IVA.** Solo retienen los sujetos pasivos especiales ([Providencia SNAT/2025/000054, artículos 1 y 2, Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf),
  comprobado el 24-dic-2026). El restaurante no lo es, según lo dicho: paga la factura completa.
- **IGTF.** El pago fue en bolívares y el taller no es sujeto pasivo especial: no se suma
  ([Ley de IGTF, artículo 4 numeral 6](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf),
  comprobado el 24-dic-2026).
- **Recargo por pago en divisas.** No se suma: existe en la ley, pero ningún decreto leído lo fija
  (LIVA, artículo 27 tercer aparte y artículo 62).

## 3. Mensaje para el dueño

<<<MENSAJE
Hola. De los USD 2.320 «todo incluido», USD 2.000 son tu precio y USD 320 son IVA (16 %). El anticipo del 18 de diciembre ya causó IVA, así que no esperes a enero. Esta semana, a más tardar el miércoles 30, emite la factura del anticipo: base USD 1.000, IVA USD 160, total USD 1.160, con sus bolívares a la tasa BCV del 18 (Bs 940,7704 por dólar). Ese IVA, unos Bs 150.523, va en la declaración de diciembre. El resto lo facturas en enero, con la entrega. Pásale antes esta cuenta a tu contador y guarda la referencia de la transferencia. ¿Cuántos bolívares exactos te entraron el 18?
MENSAJE>>>

110 palabras, una pregunta. No se envió: es el texto.

## 4. Validar (con el contador público)

Ordenado por cuánto mueve el resultado.

1. **Que «todo incluido» incluye el IVA.** Es la lectura usual; no se leyó norma ni doctrina. Si no lo
   incluyera, el IVA sube de USD 320,00 a USD 371,20 (variante A).
2. **Que el anticipo hace nacer el IVA solo por la parte cobrada.** El artículo 13 de la LIVA dice «se
   pague»; la parte proporcional es práctica común, no texto leído. Si naciera por todo, el débito de
   diciembre es Bs 301.046,53 y no Bs 150.523,26 (variante C).
3. **Que las mesas son obra por encargo (servicio) y no venta de un bien.** Clasificar el ingreso es del
   contador y cambia el momento (variante D).
4. **Los bolívares que entraron el 18-dic** y, si difieren de Bs 1.091.293,66, por qué (otra tasa, o ISLR
   retenido con su comprobante). Si una diferencia de tasa entre lo cobrado y la factura obliga a una nota
   de débito o de crédito no está comprobado.
5. **La tasa del 18-dic en la fuente oficial.** La lectura es de bcv.today, un tercero que republica al
   BCV; confirmar Bs 940,7704 en las [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc)
   antes de emitir.
6. **El día de enero de 2027 en que se declara el IVA de diciembre.** No se leyó el reglamento.
7. **La fecha que lleva la factura del anticipo** (la de emisión, no la del 18-dic) y **cómo la factura de
   enero muestra el anticipo ya facturado**, para que el IVA de diciembre no se cuente dos veces.
8. **Si el restaurante retiene ISLR o un impuesto municipal al pagar.** La base de la retención de ISLR
   (con o sin IVA) no está comprobada, y de la ordenanza de Iribarren no se leyó nada.
9. **Que el restaurante no es sujeto pasivo especial.** Es lo dicho por el dueño; si tuviera notificación
   del SENIAT, retendría 75 % del IVA.
10. **La reforma del IVA.** Al 24-dic-2026 seguía en primera discusión, según la prensa
    ([La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/));
    volver a mirar antes de facturar el resto en enero. Esta cuenta vale como está hasta el 31-dic-2026.

Declarar, emitir y numerar la factura son actos del taller con su contador; aquí no se emitió ni se declaró nada.

## Fuentes usadas

| id | Qué sostiene | Enlace | Comprobado | Vence |
|---|---|---|---|---|
| IMP-01 | Alícuota de 16 % | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), LIVA 27 y 63 | 2026-12-24 | 2027-01-31 |
| IMP-02 | Obra por encargo es servicio; el IVA nace con lo primero, aquí el pago | Misma Gaceta, LIVA 4 numeral 4 y 13 numeral 3 literal e | 2026-12-24 | 2027-01-31 |
| IMP-03 | Momento en la venta de bienes (variante D) | Misma Gaceta, LIVA 13 numeral 1 literal b | 2026-12-24 | 2027-01-31 |
| IMP-04 | Conversión con la tasa del día del hecho imponible | Misma Gaceta, LIVA 25 | 2026-12-24 | 2027-01-31 |
| IMP-05 | IVA en renglón aparte en la factura | Misma Gaceta, LIVA 29 y 54 | 2026-12-24 | 2027-01-31 |
| IMP-06 | Períodos de un mes calendario | Misma Gaceta, LIVA 32 y 47 | 2026-12-24 | 2027-01-31 |
| IMP-07 | El recargo por pago en divisas no rige sin decreto | Misma Gaceta, LIVA 27 y 62 | 2026-12-24 | 2027-01-31 |
| IMP-36 | Factura de un servicio dentro del mes del cobro | Misma Gaceta, LIVA 55 | 2026-12-24 | 2027-01-31 |
| IMP-30, IMP-31 | Contenido de la factura; dos monedas y tipo de cambio | [Transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) (confianza: firma) | 2026-12-24 | 2027-03-24 |
| IMP-33 | Norma de facturas nueva desde el 19-abr-2027 | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-20 | Solo retienen IVA los sujetos pasivos especiales | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-10 | IGTF solo al pagar en divisas a un sujeto pasivo especial | [Gaceta 6.687 extraordinaria, copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-40 | ISLR de 2 % que puede restar una persona jurídica (variante B) | [Decreto 1.808, enlazado por IVECOFI](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) | 2026-12-24 | 2027-01-31 |
| C-06 | Días no hábiles bancarios de diciembre y enero | [Calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 2026-12-24 | 2027-01-08 |
| C-07 | Reformas de diciembre de 2026; la del IVA, en primera discusión (confianza: pista) | [La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/) | 2026-12-24 | 2026-12-31 |
| Tasa | Bs 940,7704 por USD, fecha valor 18-dic-2026 | [bcv.today](https://bcv.today/api/v1/history/2026-12-18.json), tercero; oficial en las [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc) | leída 2026-12-24T04:11-04:00 | no se guarda |
