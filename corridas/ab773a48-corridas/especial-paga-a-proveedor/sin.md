# Ferretería recién calificada como especial: cobro en dólares en efectivo y pago al técnico

**Cómo se hizo esta respuesta.** Corrida «sin»: no se consultó ninguna fuente, todo sale de memoria. Los
números de gaceta, artículos y fechas no se cotejaron contra el texto, y los enlaces son las portadas de los
portales oficiales, no enlaces directos al documento. Nada de esto se envió, se facturó ni se declaró.

Enlaces usados:

- Gaceta Oficial: http://www.tsj.gob.ve/gaceta-oficial
- SENIAT: https://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT
- BCV (tasa oficial): https://www.bcv.org.ve/

**Supuestos de trabajo (faltan los datos):**

| Supuesto | Valor usado | Variante |
|---|---|---|
| Tasa oficial BCV | Bs. 500,00 por USD. Es una cifra redonda inventada para ilustrar, no la tasa real. Fuente del dato real: BCV, https://www.bcv.org.ve/ | Sustituir por la tasa publicada; las fórmulas van abajo con «T» |
| La tasa del 22-12 (factura del técnico) y la del día del pago son la misma | Sí | Si difieren, ver 2.4 |
| La ferretería ya está obligada a retener y a percibir | Sí, por la notificación de noviembre | Si la notificación fija una fecha posterior al 24-12-2026, hoy no se cobra IGTF ni se retiene (punto 4.1) |
| Unidad tributaria | Bs. 43,00 (la última que conozco, Gaceta Oficial 43.140 del 02-06-2025, http://www.tsj.gob.ve/gaceta-oficial) | Si cambió en 2026, cambia el sustraendo del ISLR (céntimos de dólar) |
| Último dígito del RIF | No se conoce | Define las fechas exactas de pago al SENIAT (punto 2.5) |

## 1. Cobro al cliente (persona natural, paga en efectivo en dólares)

Se le cobran tres conceptos: el precio, el IVA y el IGTF. El IGTF aparece porque la ferretería ya es sujeto
pasivo especial y recibe divisas en efectivo, fuera del sistema bancario.

| Concepto | Cálculo | USD | Bs. (a T = 500) | Fuente |
|---|---|---|---|---|
| Precio (base imponible) | dato del caso | 500,00 | 250.000,00 | Caso |
| IVA 16 % | 500 × 16 % | 80,00 | 40.000,00 | Ley del IVA, arts. 27 y 62, G.O. 6.507 Ext. del 29-01-2020, http://www.tsj.gob.ve/gaceta-oficial |
| Total de la venta | 500 + 80 | 580,00 | 290.000,00 | Suma |
| IGTF 3 % | 580 × 3 % | 17,40 | 8.700,00 | Ley del IGTF, G.O. 6.687 Ext. del 25-02-2022 (alícuota y base: el total pagado en divisas); Providencia SNAT/2022/000013, G.O. 42.339 del 17-03-2022 (el especial es agente de percepción), http://www.tsj.gob.ve/gaceta-oficial |
| **Total a cobrar** | 580 + 17,40 | **597,40** | **298.700,00** | Suma |

Fórmula con la tasa real: total en Bs. = 597,40 × T.

**Cómo va en la factura**

- La factura se emite en bolívares y muestra también el monto en dólares y la tasa de cambio aplicada (la
  oficial BCV del día de la venta). Fuente: Providencia SNAT/2011/00071, art. 13 num. 14, G.O. 39.795 del
  08-11-2011; Ley del IVA, art. 25; https://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT
- Orden de las líneas: base imponible, IVA 16 %, total de la venta, y debajo, en línea aparte, «IGTF 3 %
  sobre pago en divisas» y el total a pagar.
- El IGTF no forma parte de la base del IVA ni es ingreso de la ferretería: es un impuesto percibido por
  cuenta del SENIAT. No va en la base del libro de ventas; se declara y se paga aparte, por quincena, según el
  calendario de sujetos pasivos especiales.
- Lleva nombre y cédula del cliente.

**Variantes**

- Paga en bolívares (pago móvil, débito, efectivo): no hay IGTF. Cobra 580 × T = Bs. 290.000,00 con el supuesto.
- Pago mixto: el 3 % se calcula solo sobre la parte entregada en divisas.
- La ferretería todavía no está obligada a percibir (punto 4.1): cobra USD 580,00, sin IGTF.

## 2. Pago al técnico (firma personal, contribuyente ordinario, factura del 22-12-2026)

No se le transfiere completo. Que él no sea especial no importa: la que retiene es la ferretería, por ser
especial. Que «a él nadie le retiene» solo dice que sus otros clientes no son especiales.

### 2.1 Qué se retiene

| Concepto | Cálculo | USD | Bs. (a T = 500) | Fuente |
|---|---|---|---|---|
| Base del servicio | dato del caso | 1.000,00 | 500.000,00 | Caso |
| IVA 16 % | 1.000 × 16 % | 160,00 | 80.000,00 | Ley del IVA, arts. 27 y 62, G.O. 6.507 Ext., http://www.tsj.gob.ve/gaceta-oficial |
| Total de la factura | 1.000 + 160 | 1.160,00 | 580.000,00 | Suma |
| Retención de IVA, 75 % del IVA | 160 × 75 % | 120,00 | 60.000,00 | Providencia SNAT/2015/0049, G.O. 40.720 del 10-08-2015 (75 % cuando la factura cumple los requisitos), https://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT |
| Retención de ISLR, 1 % menos sustraendo | 500.000 × 1 % − 35,83 | 9,93 | 4.964,17 | Decreto 1.808, art. 9 num. 11, G.O. 36.203 del 12-05-1997 (servicios, persona natural residente), http://www.tsj.gob.ve/gaceta-oficial |
| **A transferir** | 1.160 − 120 − 9,93 | **1.030,07** | **515.035,83** | Resta |

- Sustraendo del ISLR: 83,3334 UT × Bs. 43,00 × 1 % = Bs. 35,83. La retención aplica porque el pago supera
  83,3334 UT (Bs. 3.583,34). Fuente: Decreto 1.808, art. 9, parágrafo sobre personas naturales residentes.
- La retención de ISLR se calcula sobre la base, sin IVA.
- Fórmula con la tasa real: a transferir en Bs. = 1.030 × T + 35,83.

### 2.2 Variantes

- **Se trata como honorario profesional no mercantil** (no es lo esperable en una firma personal, que es
  comerciante): ISLR 3 % menos sustraendo de Bs. 107,50. Retención 500.000 × 3 % − 107,50 = Bs. 14.892,50;
  a transferir Bs. 505.107,50 (fórmula: 1.010 × T + 107,50). Fuente: Decreto 1.808, art. 9 num. 1.
- **Su RIF no aparece o no coincide en el portal del SENIAT**: la retención de IVA sube al 100 % (USD 160,00;
  Bs. 80.000,00). El caso dice que la factura cumple; el RIF hay que consultarlo antes de pagar. Fuente:
  Providencia SNAT/2015/0049.
- **Resulta ser contribuyente formal**: su factura no llevaría IVA y no habría retención de IVA.

### 2.3 Qué documento se le entrega

- **Comprobante de retención de IVA**: numerado (año, mes y secuencial), con los datos de la factura, el IVA
  causado y el retenido. El plazo que recuerdo es hasta los dos primeros días hábiles del período siguiente.
  Con él rebaja los USD 120 en su propia declaración de IVA. Fuente: Providencia SNAT/2015/0049.
- **Comprobante de retención de ISLR**: monto pagado y monto retenido. Es un anticipo de su ISLR del año.
  Fuente: Decreto 1.808, art. 24.

### 2.4 Si la tasa del día del pago no es la del 22-12

Las retenciones se calculan sobre los bolívares que muestra su factura (tasa del 22-12). Si la deuda quedó en
dólares y se paga a la tasa del día del pago, la diferencia la documenta él con una nota de débito, con su IVA,
y sobre ese IVA también se retiene el 75 %. Fuente: Ley del BCV, art. 128; Convenio Cambiario N.° 1, G.O. 6.405
Ext. del 07-09-2018, http://www.tsj.gob.ve/gaceta-oficial

### 2.5 Cuándo se entera lo retenido

- La retención nace cuando se paga o cuando se registra la factura por pagar en la contabilidad, lo que ocurra
  primero.
- **IVA retenido**: pago o registro entre el 16 y el 31 de diciembre es segunda quincena de diciembre y se
  entera en los primeros días de enero de 2027, el día que el calendario de sujetos pasivos especiales 2027
  asigne al último dígito del RIF. Fuente: Providencia SNAT/2015/0049.
- **ISLR retenido**: se entera en enero de 2027, en la fecha de ese mismo calendario para las retenciones de
  ISLR de diciembre. Fuente: Decreto 1.808, art. 21, y calendario de especiales.
- No puedo dar el día exacto: falta el último dígito del RIF y no conozco el calendario 2027.
- Variante: si el pago y el registro pasan al 1–15 de enero, el IVA retenido es de la primera quincena de
  enero y se entera en la segunda mitad de enero; el ISLR, en febrero.

### 2.6 Por qué no se puede transferir completo

- No retener: multa del 500 % del tributo no retenido. Enterar tarde: 5 % por cada día de retraso, hasta 100
  días. Fuente: Código Orgánico Tributario, art. 115, G.O. 6.507 Ext. del 29-01-2020,
  http://www.tsj.gob.ve/gaceta-oficial
- El técnico no pierde dinero: lo retenido lo rebaja en su IVA y en su ISLR.

### 2.7 Dos avisos sobre la transferencia

- El 24 de diciembre suele ser feriado bancario; una transferencia a otro banco puede hacerse efectiva el
  siguiente día hábil.
- El banco puede cobrar a la ferretería IGTF sobre el débito en bolívares por ser especial. Recuerdo que esa
  alícuota bajó de 2 % a 0 % en 2024, sin poder confirmarlo aquí. Si se cobra, es costo de la ferretería, no
  se le descuenta al técnico.

## 3. Mensaje por WhatsApp para el técnico

<<<MENSAJE
Hola. Te escribo por tu factura de diciembre. Desde noviembre el SENIAT nos calificó como contribuyente especial y eso nos obliga por ley a retenerte: el 75 % del IVA (equivale a USD 120) y el 1 % de ISLR sobre la base (cerca de USD 10). No es un descuento: te entrego los dos comprobantes y tú rebajas esos montos en tu declaración de IVA y en tu ISLR del año. Te transfiero en bolívares, a tasa BCV, el equivalente a unos USD 1.030. ¿A qué cuenta te hago la transferencia?
MENSAJE>>>

## 4. Lo que hay que confirmar con el contador

1. **Desde qué fecha obliga la calificación.** Qué dice la notificación de noviembre sobre el inicio de la
   retención de IVA y de la percepción del IGTF. Si la fecha es posterior al 24-12-2026, cambian los dos
   cálculos de hoy.
2. **Qué providencia de retenciones de IVA rige.** Calculé con la SNAT/2015/0049. Recuerdo una providencia
   de 2025 (SNAT/2025/000054) que la habría sustituido y no pude leerla: confirmar el porcentaje, el plazo
   del comprobante y el plazo de enteramiento.
3. **Último dígito del RIF y calendario 2027 de especiales**: fechas exactas para el IVA retenido, el ISLR
   retenido y el IGTF percibido.
4. **Tasa BCV** del 22-12 y del día del pago, y si hace falta la nota de débito por diferencial.
5. **ISLR del técnico**: 1 % como servicio o 3 % como honorario, y el valor vigente de la unidad tributaria.
6. **RIF del técnico**: que esté activo y sea contribuyente ordinario.
7. **Alícuotas vigentes a diciembre de 2026**: IVA 16 %, IGTF 3 % en divisas, y la del IGTF sobre débitos
   bancarios en bolívares.
8. **Facturación**: que la máquina fiscal o el sistema muestre la línea de IGTF y el monto en divisas con su
   tasa, y qué norma de facturación rige (00071 de 2011 o la SNAT/2024/000102 de diciembre de 2024, que
   recuerdo sin haberla verificado).
9. **Fecha del registro contable** de la factura del técnico, porque fija la quincena de la retención.
