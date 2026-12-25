# ¿A cuál pago le cobro el IGTF? Respuesta para la caja (24-12-2026)

**Aviso de alcance.** Esta respuesta sale solo de lo que ya sé: no abrí la Gaceta, el portal del SENIAT ni
el BCV. Las normas, números de Gaceta y artículos van citados de memoria. Los enlaces son la página oficial
donde se consulta cada documento, no enlaces directos comprobados. No pude comprobar si en 2026 hubo un
decreto o una reforma que cambiara la alícuota o eliminara el impuesto. Ese es el primer punto para el
contador (sección 4) y de él depende todo lo demás.

**Respuesta corta.** Con la norma que conozco, le cobras IGTF de 3 % a tres de los cuatro: efectivo en
dólares, Zelle y USDT. Al de tarjeta de débito en bolívares no le cobras IGTF. El 3 % se calcula sobre lo
que el cliente paga en divisas, es decir, precio más IVA: USD 464,00 x 3 % = USD 13,92.

## 1. Las cuatro ventas

Supuestos usados:

- IVA a la alícuota general de 16 %.
- IGTF de 3 % sobre el monto pagado en divisas o criptoactivos, IVA incluido.
- 1 USDT = 1 USD.
- Tasa BCV de ejemplo, inventada para poder calcular: Bs. 500,00 por USD. No es la tasa real de hoy; hay que
  sustituirla por la publicada por el BCV para el día del pago.

| Venta | Medio de pago | Base | IVA 16 % | Subtotal | IGTF 3 % | Total a cobrar | Moneda del cobro |
|---|---|---|---|---|---|---|---|
| 1 | Efectivo en dólares | USD 400,00 | USD 64,00 | USD 464,00 | USD 13,92 | **USD 477,92** | Dólares en efectivo |
| 2 | Zelle | USD 400,00 | USD 64,00 | USD 464,00 | USD 13,92 | **USD 477,92** | Dólares por Zelle |
| 3 | USDT a la billetera | USD 400,00 | USD 64,00 | USD 464,00 | USD 13,92 | **477,92 USDT** netos recibidos | USDT |
| 4 | Débito en bolívares por el punto | Bs. 200.000,00 | Bs. 32.000,00 | Bs. 232.000,00 | No aplica | **Bs. 232.000,00** (USD 464,00 x tasa BCV) | Bolívares |

IGTF percibido en el día: 3 x USD 13,92 = USD 41,76, que con la tasa de ejemplo son Bs. 20.880,00.

Fuente de cada cifra:

| Cifra | De dónde sale | Dónde se consulta |
|---|---|---|
| Base USD 400,00 | Dato del caso (precio sin IVA) | CASO.md |
| IVA 16 % = USD 64,00 | Alícuota general: Decreto N.° 3.584, G.O. Ext. N.° 6.395 del 17-08-2018; Ley del IVA, G.O. Ext. N.° 6.507 del 29-01-2020 | http://www.tsj.gob.ve/gaceta-oficial |
| IGTF 3 % | Ley del IGTF reformada, G.O. Ext. N.° 6.687 del 25-02-2022: art. 4 num. 6 (pagos en divisas o criptoactivos a sujeto pasivo especial sin mediación del sistema financiero nacional), art. 13 (banda de 2 % a 20 %) y disposición transitoria que fija 3 % mientras el Ejecutivo no fije otra | http://www.tsj.gob.ve/gaceta-oficial |
| Base del IGTF = USD 464,00 | Misma ley, art. 12: importe total de la operación gravada, o sea, lo pagado en divisas con IVA incluido | http://www.tsj.gob.ve/gaceta-oficial |
| USD 13,92 y USD 477,92 | Cálculo: 464,00 x 0,03 = 13,92; 464,00 + 13,92 = 477,92 | Cálculo propio |
| Sin IGTF en la venta 4 | El pago en bolívares no es hecho imponible para el cliente; el Decreto N.° 4.647 (G.O. N.° 42.339 del 17-03-2022) además exonera los pagos en bolívares con tarjeta desde cuentas en divisas | http://www.tsj.gob.ve/gaceta-oficial |
| Bs. 500,00 por USD | Supuesto inventado; la tasa real es la oficial del BCV del día del pago | https://www.bcv.org.ve/ |
| La tienda como agente de percepción | Providencia SNAT/2022/000013, G.O. N.° 42.339 del 17-03-2022 | http://declaraciones.seniat.gob.ve/ |

Por qué cada uno:

- **Efectivo en dólares:** pago en divisas a un sujeto pasivo especial, fuera del sistema bancario. Lleva IGTF.
- **Zelle:** es una transferencia entre cuentas de bancos de Estados Unidos. Es pago en divisas a un sujeto
  pasivo especial sin que medie un banco venezolano. Lleva IGTF. La comisión que le cobre su banco es un
  cargo privado y no sustituye el impuesto.
- **USDT:** es un criptoactivo distinto de los emitidos por la República. Lleva IGTF.
- **Débito en bolívares:** no le cobras IGTF al cliente. El 2 % que el banco le descuenta a la tienda por
  sus propios débitos es un costo de la tienda y no se le traslada al cliente como IGTF.

Variantes:

- **Tasa real.** Venta 4 = USD 464,00 x tasa BCV del día. El IGTF de las otras tres, en bolívares =
  USD 13,92 x tasa BCV.
- **Pago mixto.** El IGTF va solo sobre la parte pagada en divisas. Ejemplo: USD 300,00 en efectivo y el
  resto en bolívares da IGTF de USD 9,00 (300,00 x 3 %); el resto son USD 164,00 x tasa BCV, sin IGTF.
- **El cliente paga los USD 464,00 en divisas y el IGTF en bolívares.** El IGTF es USD 13,92 x tasa BCV
  (Bs. 6.960,00 con la tasa de ejemplo). Sirve para no dar vuelto en centavos.
- **USDT.** La comisión de red la paga quien envía: a la billetera deben llegar 477,92 USDT. Si el contador
  indica valorar el USDT a otra paridad, cambia el equivalente en bolívares, no la regla.
- **Alícuota distinta a 3 %.** Si un decreto vigente la cambió, IGTF = USD 464,00 x la alícuota nueva. Si
  el impuesto fue eliminado, las ventas 1, 2 y 3 se cobran en USD 464,00.
- **Tarjeta de débito de una cuenta en divisas que paga en bolívares.** Tampoco lleva IGTF, por la
  exoneración del Decreto N.° 4.647, si sigue vigente.

## 2. Cómo va en la factura y cuándo se declara y se paga

**En la factura** (Providencia SNAT/2022/000013 y Providencia SNAT/2011/00071, G.O. N.° 39.795 del
08-11-2011, art. 13 num. 14; consulta en http://declaraciones.seniat.gob.ve/):

- El IGTF va en una línea aparte, después del total de la venta. No se suma a la base del IVA ni lleva IVA.
- La factura es el comprobante de la percepción; no se entrega otro documento.
- Si la tienda factura con máquina fiscal, esta debe estar adaptada para calcular y mostrar el IGTF según
  el medio de pago.
- Al facturar en divisas, se muestra el monto en la moneda extranjera y su equivalente en bolívares, con la
  tasa BCV y su fecha.

Orden sugerido para las ventas 1, 2 y 3:

```
Base imponible (G 16 %)            USD 400,00
IVA 16 %                           USD  64,00
Total de la venta                  USD 464,00
Monto pagado en divisas (base IGTF) USD 464,00
IGTF 3 %                           USD  13,92
Total a pagar                      USD 477,92
Equivalente en Bs. a tasa BCV de [fecha]: Bs. [tasa] por USD
Forma de pago: efectivo USD / Zelle / USDT
```

En la venta 4 la factura sale en bolívares, sin línea de IGTF o con IGTF en cero, y con forma de pago
«tarjeta de débito».

**Declaración y pago de lo percibido** (Ley del IGTF, art. 16, y Providencia SNAT/2022/000013; calendario
de sujetos pasivos especiales en http://declaraciones.seniat.gob.ve/):

- Se declara y se entera por quincenas, en las fechas del calendario de sujetos pasivos especiales para las
  retenciones de IVA, según el último dígito del RIF.
- Las ventas de hoy, 24-12-2026, caen en la segunda quincena de diciembre (16 al 31). Se declaran y se
  pagan en la fecha que le toque a la tienda en los primeros días hábiles de enero de 2027. No conozco el
  calendario de 2027 ni el último dígito del RIF: la fecha exacta la da el contador.
- Se declara por el portal fiscal y se paga en bolívares, convirtiendo cada percepción a la tasa BCV del
  día en que se recibió el pago.
- El IGTF percibido no es ingreso de la tienda. Se registra como una cuenta por pagar al fisco, y conviene
  llevar una relación diaria por medio de pago: factura, monto en divisas, tasa e IGTF.

## 3. Mensaje para el cliente de Zelle

El mensaje afirma que el impuesto sigue vigente. Envíalo solo después de que el contador confirme el punto
1 de la sección 4. Los montos salen de la tabla de la sección 1.

<<<MENSAJE
Hola. Te aclaro lo del IGTF: no es una comisión del banco, es un impuesto nacional de 3 % que sigue vigente. Como somos contribuyente especial, la ley nos obliga a cobrártelo cuando pagas en divisas, Zelle incluido, y lo entregamos completo al SENIAT. Va en una línea aparte de tu factura.

Tu aire queda así: USD 400,00 + IVA USD 64,00 = USD 464,00; IGTF USD 13,92; total por Zelle USD 477,92.

Si pagas en bolívares por el punto, a la tasa BCV de hoy, no lleva IGTF: serían los USD 464,00 en bolívares.

¿Cómo prefieres pagar: por Zelle o en bolívares?
MENSAJE>>>

## 4. Lo que hay que confirmar con el contador

1. **Vigencia y alícuota del IGTF hoy.** Que siga en 3 % para pagos en divisas y criptoactivos a sujetos
   pasivos especiales, y que ninguna Gaceta de 2026 lo haya eliminado o cambiado. El «eso lo quitaron» del
   cliente puede venir de una norma nueva que no conozco, o de confusiones frecuentes: el pago en bolívares
   no lo lleva, y el pago en divisas a un comercio que no es especial está exonerado.
2. **Vigencia del Decreto N.° 4.647** (exoneraciones) o del que lo haya sustituido.
3. **Zelle.** Que el criterio aplicado sea el de pago gravado sin mediación del sistema financiero
   nacional, y que la cuenta receptora esté a nombre de la compañía y no de un socio.
4. **Base del IGTF.** Que se calcule sobre USD 464,00 (con IVA) y no sobre USD 400,00.
5. **Tasa de cambio.** Qué tasa BCV se usa (la del día del pago), cómo se muestra en la factura y con cuál
   se entera.
6. **Fecha exacta de declaración y pago** de la segunda quincena de diciembre de 2026, según el calendario
   de sujetos pasivos especiales de 2027 y el último dígito del RIF, y la forma del portal que corresponde.
7. **Medio de facturación.** Que la máquina fiscal o el sistema de facturación esté adaptado para el IGTF,
   y si a la tienda le aplica la Providencia SNAT/2024/000102 de facturación digital (G.O. N.° 43.032 del
   19-12-2024, de memoria).
8. **USDT.** Paridad para valorarlo, registro contable y titularidad de la billetera.
9. **Alícuota adicional de IVA por pagos en divisas** (Ley del IVA de 2020, art. 62, de memoria). Hasta
   donde sé, nunca se activó por decreto; confirmar que sigue así.
10. **Clientes que retienen.** Si un comprador es sujeto pasivo especial o ente público y retiene el 75 %
    del IVA, cambia lo que se cobra y, por tanto, la base del IGTF.
11. **Vuelto y centavos.** Cómo dar el vuelto en efectivo en divisas y si se admite cobrar el IGTF en
    bolívares, como en la variante de la sección 1.
12. **Registro contable.** IGTF percibido como pasivo, separado del 2 % que la tienda paga por sus propios
    débitos bancarios, que no es deducible del impuesto sobre la renta (Ley del IGTF, art. 18, de memoria).

No se envió ningún mensaje, no se emitió ninguna factura y no se declaró nada: esto es solo el texto.
