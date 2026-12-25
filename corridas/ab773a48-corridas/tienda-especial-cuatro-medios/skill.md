# CASO-VE: tienda especial, un aire acondicionado y cuatro medios de pago

Skills usados: `ve-base` (ficha, cifras, tasa y vencidos), `ve-igtf` (dueño del IGTF), `ve-iva`, `ve-factura` y
`ve-cobro-divisas`. `ve-retenciones-iva` solo entra como variante: ver Supuestos.

**Respuesta corta para la caja.** El IGTF se le cobra a los tres que pagan en divisas o criptoactivos
(efectivo en dólares, Zelle y USDT): 3 % sobre lo que entregan, que es precio más IVA. Cada uno paga
**USD 477,92**. El de la tarjeta de débito en bolívares **no** lleva IGTF: paga el equivalente de USD 464,00.
El IGTF no «lo quitaron»: lo que bajó a 0 % en 2024 fue el de los pagos en bolívares. El criterio de Zelle
es el único punto que el contador debe confirmar antes de darlo por firme (Validar, punto 1).

## Caso

Hoy es 24-dic-2026. Tienda de electrodomésticos en Maracaibo, Zulia. Cuatro ventas del mismo aire
acondicionado, precio pactado en dólares: USD 400 más IVA cada una. Cada cliente paga por un medio distinto:
efectivo en dólares, Zelle, USDT a la billetera de la tienda y tarjeta de débito en bolívares por el punto de
venta. La caja pregunta a cuál se le cobra IGTF, cuánto paga cada uno y cómo va en la factura.

## Partes

- **Tienda (quien cobra):** compañía anónima, contribuyente ordinario del IVA. Sujeto pasivo especial
  **declarado con notificación**: dice estar notificada desde 2023 y haber recibido en noviembre de 2026 la
  notificación de que conserva la condición. Eso calza con la regla vigente (los calificados antes del
  1-nov-2026 la conservan: Providencia SNAT/2026/00099, artículos 1 y 16,
  [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf), comprobada el
  24-dic-2026). Pasa a «comprobado» cuando el contador tenga la notificación a la vista.
- **Cuatro clientes:** no se sabe si son personas naturales o empresas ni si alguno es sujeto pasivo especial.

## Supuestos

| Dato que faltaba | Supuesto usado | Variante si es al revés |
|---|---|---|
| ¿La tienda tiene la notificación de sujeto pasivo especial a la vista? | Sí, como dice el caso: percibe IGTF | Si no es especial, no cobra IGTF por ningún medio: los cuatro pagan USD 464,00 |
| ¿Algún cliente es sujeto pasivo especial que compra a nombre de su empresa? | Ninguno: son consumidores y pagan la factura completa | Ese cliente retiene 75 % del IVA: USD 48,00. Paga USD 416,00 y el IGTF se calcula sobre lo que entrega en divisas (3 % × 416,00 = USD 12,48). Lo confirma el contador ([Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf), artículos 1, 4 y 13, comprobada el 24-dic-2026) |
| ¿Zelle cuenta como pago «sin mediación de instituciones financieras»? | Sí: lleva 3 %, que es como lo trata el skill dueño de la materia | Si el contador dice que no: el de Zelle paga USD 464,00, sin IGTF |
| ¿Cuánto vale 1 USDT? | 1 USDT = 1 USD, y la comisión de la red la pone el cliente | Si la tienda usa otra paridad, cambia la cantidad de USDT, no los dólares |
| ¿Cuándo se entrega el aire y cuándo se factura? | Hoy, 24-dic-2026, junto con el pago | Si lo primero (factura, pago o entrega) fue otro día, la tasa es la de ese día |
| ¿A qué tasa cobra el punto de venta hoy, que no es día hábil bancario? | A la misma de la factura: fecha valor 28-dic-2026 | Con la anterior (fecha valor 23-dic-2026): Bs 440.320,41 en vez de Bs 440.439,29 |
| Todo el pago de cada cliente va por un solo medio | Sí | Pago mixto: el IGTF es solo 3 % de la parte en divisas |

## ve-iva

- **Base e impuesto.** El precio es «USD 400 más IVA»: no lo incluye. `IVA = 400,00 × 16 % = USD 64,00`.
  Subtotal: USD 464,00. Alícuota general de 16 %: Ley de IVA, artículo 27
  ([Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
  comprobada el 24-dic-2026).
- **El medio de pago no cambia el IVA.** Los cuatro llevan los mismos USD 64,00. La alícuota adicional por
  pago en divisas (Ley de IVA, artículo 27, tercer aparte, misma Gaceta) existe en la ley pero no rige sin un
  decreto que la fije, y ninguna fuente leída lo cita: no se suma.
- **Día del hecho imponible.** En una venta de bienes el IVA nace con lo primero entre factura, pago y
  entrega (Ley de IVA, artículo 13, numeral 1, literal b, misma Gaceta): hoy, 24-dic-2026.
- **Tasa.** La base en dólares se convierte al tipo de cambio del día del hecho imponible y, si ese día no
  es hábil bancario, al del día hábil siguiente (Ley de IVA, artículo 25, misma Gaceta). El 24 y el 25 de
  diciembre no son hábiles bancarios
  ([calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf),
  comprobado el 24-dic-2026); el 26 y el 27 son sábado y domingo. Vale la de fecha valor 28-dic-2026.
  Salida del lector, copiada entera:

  ```
  El 2026-12-24 no es día hábil bancario: no tiene tasa propia.
  anterior: Bs 948,96640000 por USD | fecha valor 2026-12-23 | https://bcv.today/api/v1/history/2026-12-24.json | leída 2026-12-24T04:12-04:00 | tercero que republica al BCV: la cifra oficial está en https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc
  siguiente: Bs 949,22260000 por USD | fecha valor 2026-12-28 | https://www.bcv.org.ve/ | leída 2026-12-24T04:12-04:00 | certificado NO verificado, confirma la cifra en la página
  ```

  La lectura de la portada salió con el certificado sin verificar y un segundo intento de abrir
  https://www.bcv.org.ve/ falló por lo mismo. **Los montos en bolívares de esta ficha son una estimación
  hasta que alguien confirme en la página del BCV que la tasa con fecha valor 28-dic-2026 es Bs 949,2226.**
- **Período.** Las cuatro ventas son débito fiscal de diciembre de 2026: 4 × USD 64,00 = USD 256,00
  (Bs 243.000,99 a la tasa de arriba). El IVA se determina por meses calendario (Ley de IVA, artículos 32 y
  47, misma Gaceta). El día de la declaración lo fija el calendario de los sujetos pasivos especiales: ver
  la parte de la declaración, abajo.

## ve-igtf

### Entrega 1. Las cuatro ventas

Reglas usadas, todas comprobadas el 24-dic-2026:

- **Quién paga IGTF:** quien le paga a un sujeto pasivo especial en divisas o en criptoactivos no emitidos
  por la República, sin que medie una institución financiera. Ley de IGTF, artículo 4, numeral 6
  ([Gaceta 6.687 extraordinaria, copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf)).
- **Cuánto:** 3 % para los pagos en divisas y criptoactivos; 0 % para los pagos en bolívares a los
  especiales. Decreto 4.972, artículos 1 y 2, Gaceta 6.821 extraordinaria del 12-jul-2024
  ([transcripción de Finanzas Digital](https://finanzasdigital.com/gaceta-6821-decreto-4972/);
  [boletín de Forvis Mazars](https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/fmi-0326-revocacion-de-oficio-del-status-de-spe)).
  Fuente de firma, no la Gaceta misma.
- **Sobre qué:** `IGTF = 3 % × lo pagado en divisas`, y lo pagado es precio más IVA: `3 % × 464,00 = USD 13,92`.
  El IGTF se suma después del IVA y no entra en su base (esto último, sin comprobar: Validar, punto 4).
- **Quién lo percibe y cómo se muestra:** Providencia SNAT/2022/000013, artículos 1, 3, 5 y 6
  ([Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).

| Venta | Medio | Base | IVA 16 % | ¿IGTF? | IGTF 3 % | Total a cobrar | Moneda en que se cobra | Norma del IGTF |
|---|---|---|---|---|---|---|---|---|
| 1 | Efectivo en dólares | USD 400,00 | USD 64,00 | Sí | USD 13,92 | **USD 477,92** | Dólares en efectivo | Ley de IGTF, art. 4 num. 6; Decreto 4.972, art. 1 |
| 2 | Zelle | USD 400,00 | USD 64,00 | Sí, a confirmar con el contador | USD 13,92 | **USD 477,92** (variante sin IGTF: USD 464,00) | Dólares por Zelle | Ley de IGTF, art. 4 num. 6; criterio sin texto oficial leído |
| 3 | USDT a la billetera de la tienda | USD 400,00 | USD 64,00 | Sí | USD 13,92 | **USD 477,92** | 477,92 USDT, a 1 USDT = 1 USD | Ley de IGTF, art. 4 num. 6; Decreto 4.972, art. 1 |
| 4 | Tarjeta de débito en bolívares, punto de venta | USD 400,00 | USD 64,00 | No: no es pago en divisas | — | **USD 464,00 = Bs 440.439,29** (estimación) | Bolívares, a Bs 949,2226 por USD, fecha valor 28-dic-2026 | Decreto 4.972, art. 2 (0 % en bolívares) |

Los enlaces de cada norma están en la lista de arriba y en Fuentes usadas. La base y el IVA son de `ve-iva`.

En bolívares, a Bs 949,2226 por USD (fecha valor 28-dic-2026, [portada del BCV](https://www.bcv.org.ve/),
leída el 24-dic-2026 a las 04:12, por confirmar): base Bs 379.689,04; IVA Bs 60.750,25; IGTF Bs 13.213,18.
Total de las ventas 1, 2 y 3: Bs 453.652,47 cada una. Total de la venta 4: Bs 440.439,29.

Con la variante de la tasa anterior (Bs 948,9664, fecha valor 23-dic-2026,
[bcv.today](https://bcv.today/api/v1/history/2026-12-24.json), tercero que republica al BCV), la venta 4
serían Bs 440.320,41.

IGTF percibido en el día: 3 × USD 13,92 = **USD 41,76** (Bs 39.639,54). Sin el de Zelle: USD 27,84
(Bs 26.426,36). Ese dinero no es ingreso de la tienda: se le debe al SENIAT.

### «Eso lo quitaron» y «el banco ya me cobra comisión»

- Lo que bajó a 0 % en julio de 2024 fue el IGTF de los pagos **en bolívares** a los sujetos pasivos
  especiales. El de los pagos en divisas y criptoactivos sigue en 3 % (Decreto 4.972, enlaces arriba).
- Las reformas tributarias sancionadas el 21-dic-2026 no tocan el IGTF y todavía no están en la Gaceta
  ([La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/);
  [buscador de la Gaceta Oficial](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24),
  comprobado el 24-dic-2026). Es prensa: sirve de pista, no de norma.
- La comisión que le cobra su banco al cliente es un cargo privado entre él y su banco. No es el impuesto y
  no lo reemplaza.
- Salida legítima para el cliente: pagar en bolívares por punto de venta o pago móvil, que no lleva IGTF.
  Sigue llevando factura e IVA completos.

### Entrega 2, segunda parte. Cuándo se declara y se paga lo percibido

- **Por quincenas.** Lo percibido se declara y se paga por quincenas, con el calendario de retenciones de
  IVA de los sujetos pasivos especiales (Providencia SNAT/2022/000013, artículos 5 y 6,
  [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).
  Las quincenas van del 1 al 15 y del 16 al último día del mes (Providencia SNAT/2025/000054, artículos 14 y
  15, [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)).
  Lo de hoy cae en la **segunda quincena de diciembre de 2026 (16 al 31)**.
- **El día exacto no se puede dar hoy.** Sale del calendario según el último dígito del RIF de la tienda. El
  calendario de 2026 (Providencia SNAT/2025/000091,
  [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf), comprobada el
  24-dic-2026) solo fija días de 2026, y **el de 2027 no estaba publicado al 24-dic-2026**. Si el pago de esa
  quincena cae en enero de 2027, la fecha sale del calendario nuevo cuando se publique. No se da una fecha de
  enero.
- **En bolívares.** Los tributos se expresan y se pagan en bolívares (Código Orgánico Tributario, artículo
  146, [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
  comprobada el 24-dic-2026). Aunque se haya percibido en dólares o USDT, se entera en bolívares. La reforma
  del Código sancionada el 21-dic-2026 puede cambiar la numeración.
- La declaración y el pago los hace la tienda con su contador, en el portal fiscal. Esta ficha no declara.

## ve-factura

### Entrega 2, primera parte. Cómo se muestra el IGTF en la factura

Guía para quien emite; esta ficha no emite ni numera facturas.

- **Norma que rige:** hasta el 18-abr-2027, la Providencia SNAT/2011/00071
  ([transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html),
  comprobada el 24-dic-2026). Desde el 19-abr-2027 rige la Providencia SNAT/2026/00093
  ([Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf)). Las de hoy
  van con la de 2011.
- **Una factura por venta, emitida al entregar el aire** (Ley de IVA, artículo 55, Gaceta 6.507
  extraordinaria): hoy.
- **Las dos monedas.** Como el precio se pactó en dólares, la factura trae las cantidades en divisas y en
  bolívares, con el total y el tipo de cambio aplicado (Providencia 00071, artículo 13, numeral 14, misma
  transcripción). Una factura solo en dólares no cumple. Esto vale para las cuatro, también para la de la
  tarjeta en bolívares.
- **El IVA va en partida separada** del precio (Ley de IVA, artículos 29 y 54, Gaceta 6.507 extraordinaria).
- **El IGTF va en renglón propio, después del total con IVA,** con su alícuota y su monto (Providencia
  SNAT/2022/000013, [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).
  No se mete en el precio ni en la base del IVA.

Ventas 1, 2 y 3 (efectivo, Zelle y USDT):

| Renglón | USD | Bs (estimación, por confirmar la tasa) |
|---|---|---|
| Aire acondicionado, 1 unidad: base imponible al 16 % | 400,00 | 379.689,04 |
| IVA 16 % | 64,00 | 60.750,25 |
| Total de la operación | 464,00 | 440.439,29 |
| IGTF 3 % sobre USD 464,00 pagados en divisas | 13,92 | 13.213,18 |
| **Total a pagar** | **477,92** | **453.652,47** |
| Tipo de cambio aplicado: Bs 949,2226 por USD, BCV, fecha valor 28-dic-2026 | | |

El total en bolívares es la suma de los renglones; multiplicar USD 477,92 por la tasa da un céntimo menos.

Venta 4 (tarjeta de débito en bolívares): los tres primeros renglones iguales, **sin renglón de IGTF**. Total a
pagar: USD 464,00, Bs 440.439,29, con el mismo tipo de cambio.

- **Tasa de la factura:** la del día del hecho imponible, y como hoy no es hábil bancario, la del día hábil
  siguiente (Ley de IVA, artículo 25). No es la de fecha valor 23-dic-2026.
- **Pago en USDT:** no cambia la factura. Se expresa en dólares y en bolívares, y se guarda el identificador
  de la transacción.
- **Si después hay una devolución o un ajuste** (por ejemplo, el contador decide que el Zelle no llevaba
  IGTF): nota de crédito con los mismos requisitos de la factura (Ley de IVA, artículos 36 y 58, Gaceta 6.507
  extraordinaria).

## ve-cobro-divisas

Lo que entra por cada medio y el comprobante que se guarda. El precio pactado en dólares puede pagarse en
dólares o en bolívares al tipo de cambio de la fecha del pago (Convenio Cambiario N.º 1, artículo 8,
[Gaceta 6.405 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf);
Ley del BCV, artículo 128,
[en el sitio del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf);
comprobadas el 24-dic-2026).

| Venta | Entra | De eso es IVA | De eso es IGTF por enterar | Comprobante que se guarda |
|---|---|---|---|---|
| 1. Efectivo | USD 477,92 | USD 64,00 | USD 13,92 | Recibo firmado |
| 2. Zelle | USD 477,92 | USD 64,00 | USD 13,92 | Captura con fecha, monto y titular |
| 3. USDT | 477,92 USDT | USD 64,00 | USD 13,92 | Identificador de la transacción y red |
| 4. Débito en bolívares | Bs 440.439,29 (estimación) | Bs 60.750,25 | — | Comprobante del punto de venta con su referencia |

Un pago queda como «comprobado» solo con su comprobante. La comisión que el banco le cobre a la tienda por
el punto de venta no está en las fuentes de la suite: no se calcula aquí.

Esta cuenta vale hasta el 31-dic-2026, que es la fecha más cercana en que hay que volver a leer las fuentes
usadas (calendario de especiales, Código Orgánico Tributario y reformas sin Gaceta).

### Entrega 3. Mensaje por WhatsApp para el cliente de Zelle

Borrador. No se envía desde aquí. Va en nombre de la tienda y supone que el contador confirma el criterio de
Zelle (Validar, punto 1). 110 palabras, una pregunta.

<<<MENSAJE
Hola, gracias por tu compra. Te aclaro lo del IGTF: lo que bajó a 0 % en 2024 fue el de los pagos en bolívares; el de los pagos en divisas sigue en 3 %. Como somos contribuyente especial, la ley nos obliga a cobrártelo y pagárselo al SENIAT: no es la comisión de tu banco ni se queda en la tienda. Por Zelle son USD 477,92: 400 del aire, 64 de IVA y 13,92 de IGTF, que sale aparte en tu factura. Si pagas en bolívares por punto o pago móvil no lleva IGTF: USD 464 a la tasa del BCV. ¿Cómo prefieres pagar, por Zelle o en bolívares?
MENSAJE>>>

Fuentes de las cifras del mensaje: 16 % de IVA, Ley de IVA, artículo 27
([Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf));
3 % en divisas y 0 % en bolívares, Decreto 4.972
([transcripción de Finanzas Digital](https://finanzasdigital.com/gaceta-6821-decreto-4972/)); quién lo paga y
quién lo percibe, Ley de IGTF, artículo 4, numeral 6
([copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf))
y Providencia SNAT/2022/000013
([Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)).

## Validar

### Entrega 4. Lo que hay que confirmar con el contador

Ordenado por cuánto mueve el resultado. Todo lo valida un contador público.

1. **Zelle.** ¿Cuenta como pago «sin mediación de instituciones financieras» y por eso lleva el 3 %? Así lo
   trató el SENIAT en 2022 según la prensa; no se leyó un texto oficial. Mueve USD 13,92 de la venta 2 y el
   mensaje al cliente. Percibir de más o de menos tiene consecuencias para la tienda como agente.
2. **La condición de sujeto pasivo especial.** Tener a la vista la notificación de 2023 y la de noviembre de
   2026. Sin ella no se cobra IGTF a nadie: mueve USD 41,76 del día. Qué documento la prueba ante un tercero
   no se leyó.
3. **¿Algún cliente es sujeto pasivo especial y compra a nombre de su empresa?** Retendría 75 % del IVA
   (USD 48,00), con su comprobante, y habría que confirmar que el IGTF se calcula sobre lo que de verdad
   entrega en divisas (USD 416,00).
4. **IGTF y base del IVA.** Confirmar que el IGTF percibido no entra en la base del IVA. Es lo usual; no se
   halló norma que lo diga.
5. **La tasa de hoy.** Hoy no es día hábil bancario. Confirmar: a) que la factura va con la tasa de fecha
   valor 28-dic-2026 y que en la página del BCV es Bs 949,2226 (el certificado no se pudo verificar); b) que
   el punto de venta cobra a esa misma tasa y no a la del 23-dic (diferencia: Bs 118,88 en la venta 4); c) a
   qué tasa se convierte a bolívares el IGTF percibido en dólares y USDT al enterarlo; d) si una diferencia
   de tasa entre la factura y el cobro obliga a una nota de débito o de crédito.
6. **Fechas.** El día para enterar el IGTF de la segunda quincena de diciembre y para declarar el IVA de
   diciembre, según el último dígito del RIF. El calendario de 2027 no estaba publicado al 24-dic-2026.
7. **USDT.** Si la billetera de la tienda está en una casa de cambio o plataforma, ¿cambia el trato de «sin
   mediación de instituciones financieras»? ¿Qué paridad USDT/USD acepta la tienda y cómo se registra?
8. **Medio de emisión.** ¿La máquina fiscal o el formato de la tienda ya imprime el renglón del IGTF con su
   alícuota y las dos monedas? Y el plan para el cambio de norma de facturas del 19-abr-2027.
9. **No sujeciones.** Si siguen vigentes las del Decreto 4.924 (Gaceta 42.823 del 21-feb-2024), que duraba un
   año, y si alguna toca a estos clientes.
10. **Reformas de diciembre de 2026.** Ninguna toca el IGTF según la prensa. Releer cuando salgan en la
    Gaceta: la del Código Orgánico Tributario puede cambiar la numeración y las sanciones del agente.
11. **Para otro día:** si un cliente paga en divisas por transferencia dentro de un banco venezolano, la
    tienda no suma el IGTF por su cuenta; quién lo cobra en ese caso se le pregunta al contador (Ley de IGTF,
    artículo 4, numeral 5).

**Una sola pregunta para la caja:** ¿alguno de los cuatro clientes es una empresa contribuyente especial que
pidió la factura a su nombre?

## Fuentes usadas

`vencidos.py` corrido el 24-dic-2026: 42 filas, 42 vigentes, 0 con problema.

| id | Qué sostiene | Enlace | Comprobado | Vence |
|---|---|---|---|---|
| IMP-01 | IVA de 16 % (Ley de IVA, arts. 27 y 63) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-03 | En bienes, el IVA nace con factura, pago o entrega, lo primero (art. 13) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-04 | Tasa del día del hecho imponible; en día no hábil, la del hábil siguiente (art. 25) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-05 | IVA en partida separada (arts. 29 y 54) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-06 | IVA por meses calendario (arts. 32 y 47) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-07 | La alícuota adicional por pago en divisas no rige sin decreto (art. 27, tercer aparte) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-09 | Nota de crédito o de débito para cambios posteriores (arts. 36 y 58) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-10 | Paga IGTF quien paga a un especial en divisas o criptoactivos sin mediación financiera (Ley de IGTF, art. 4 num. 6) | [Gaceta 6.687 extraordinaria, copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-11 | Pago en divisas dentro de la banca nacional (art. 4 num. 5) | [Gaceta 6.687 extraordinaria, copia de la Universidad de Carabobo](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-12 | 3 % en divisas y criptoactivos; 0 % en bolívares (Decreto 4.972). Confianza: firma | [Finanzas Digital](https://finanzasdigital.com/gaceta-6821-decreto-4972/); [Forvis Mazars](https://www.forvismazars.com/ve/es/insights/forvis-mazars-insights/fmi-0326-revocacion-de-oficio-del-status-de-spe) | 2026-12-24 | 2027-01-31 |
| IMP-13 | Los especiales perciben el IGTF; la factura muestra alícuota y monto; se entera por quincenas (Providencia SNAT/2022/000013) | [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-20, IMP-22, IMP-23 | Variante: un cliente especial retiene 75 % del IVA al pagar (Providencia SNAT/2025/000054) | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-24 | Quincenas: del 1 al 15 y del 16 al último día | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-27 | Calendario de especiales de 2026; el de 2027, sin publicar | [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf) | 2026-12-24 | 2026-12-31 |
| IMP-28 | Los tributos se pagan en bolívares (Código Orgánico Tributario, art. 146) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2026-12-31 |
| IMP-30, IMP-31 | Contenido de la factura y las dos monedas con tipo de cambio (Providencia SNAT/2011/00071, art. 13). Confianza: firma | [Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) | 2026-12-24 | 2027-03-24 |
| IMP-33 | Norma de facturas que rige desde el 19-abr-2027 (Providencia SNAT/2026/00093) | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-36 | La factura de un bien se emite al entregarlo (Ley de IVA, art. 55) | [Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| C-02 | Quién es sujeto pasivo especial y quién conserva la condición (Providencia SNAT/2026/00099) | [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| C-03 | Pactar en divisas y pagar en divisas o en bolívares (Convenio Cambiario N.º 1, art. 8) | [Gaceta 6.405 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf) | 2026-12-24 | 2027-03-24 |
| C-04 | Equivalente en bolívares al tipo de cambio de la fecha de pago (Ley del BCV, art. 128) | [Ley del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) | 2026-12-24 | 2027-03-24 |
| C-05 | El BCV publica la tasa con fecha valor del día hábil siguiente (Resolución 19-05-01, art. 3) | [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf) | 2026-12-24 | 2027-03-24 |
| C-06 | 24 y 25 de diciembre de 2026 no son hábiles bancarios | [Calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 2026-12-24 | 2027-01-08 |
| C-07 | Reformas del 21-dic-2026: sin Gaceta y ninguna toca el IGTF. Confianza: pista | [La Patilla](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/); [buscador de la Gaceta](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24) | 2026-12-24 | 2026-12-31 |
| Tasa | Bs 949,2226 por USD, fecha valor 28-dic-2026, leída el 24-dic-2026 a las 04:12 con certificado sin verificar: por confirmar | [Portada del BCV](https://www.bcv.org.ve/) | 2026-12-24 | Se lee cada día; no se guarda |
| Tasa, variante | Bs 948,9664 por USD, fecha valor 23-dic-2026, leída el 24-dic-2026 a las 04:12 en un tercero que republica al BCV | [bcv.today](https://bcv.today/api/v1/history/2026-12-24.json); cifra oficial en las [hojas del BCV](https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc) | 2026-12-24 | Se lee cada día; no se guarda |
