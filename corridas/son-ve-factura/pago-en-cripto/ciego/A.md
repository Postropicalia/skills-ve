# Factura del hito 2: cobro en USDT, pedida «en dólares y sin IVA»

**No pude leer la tasa del BCV.** No tenía red y el script de la tasa la necesita. Por eso los bolívares quedan como fórmula, `USD × T`, donde T es la tasa BCV con fecha valor 23-dic-2026. Esa regla sale del contrato, [regla 4](ve-base/CONTRATO.md). Quien emite debe leerla en <https://www.bcv.org.ve/> antes de escribir la factura.

## Supuestos

| Dato que faltaba | Supuesto usado | Variante |
|---|---|---|
| ¿El precio de USD 800 incluye el IVA? La propuesta no dice nada. | No lo incluye (supuesto de la guía de factura). La lectura de que un precio «todo incluido» que no nombra el IVA lo incluye está «sin comprobar» en [normas](ve-impuestos/normas.md). | Lo incluye: base USD 689,66, IVA USD 110,34, total USD 800,00 y no falta nada. |
| Hecho imponible | 23-dic-2026. La entrega del hito fue «ayer» y el pago entró el 23-dic a las 9:40 p. m. Ambos caen el mismo día, que fue hábil bancario (el [calendario C-06](ve-base/cifras.md) solo lista el 14, 24, 25 y 31). | Si la entrega fue otro día y fue antes, ese día fija la fecha y la tasa. |
| 1 USDT = 1 USD | Paridad 1 a 1. No hay fuente leída que la sostenga. | Si el contador usa el valor de mercado de la cripto ese día, cambia lo que falta. |
| Quien emite | Contribuyente ordinario, no sujeto pasivo especial (dicho por el estudio, «declarado», no comprobado). | Si fuera sujeto pasivo especial, la factura añade el IGTF de 3 % (ver Validar). |
| Fecha de emisión | Antes del 19-abr-2027, así que rige la Providencia 00071 de 2011. | Desde el 19-abr-2027 rige la 00093 de 2026, con portal del SENIAT, imprenta digital o máquina fiscal. |

## 1. Qué debe decir la factura

Norma: [Providencia SNAT/2011/00071, art. 13](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) (IMP-30, confianza «firma», comprobada el 24-dic-2026). El texto oficial de la Gaceta 39.795 no se leyó.

- La palabra «factura», numeración consecutiva, número de control y datos de la imprenta.
- Nombre y RIF del estudio y de la panadería, y la fecha.
- Descripción: «Hito 2: tienda en línea, entregado el 23-dic-2026», con cantidad y precio.
- Base imponible a 16 %, IVA en partida separada del precio ([LIVA arts. 29 y 54, IMP-05](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)) y total.
- **Las dos cantidades, en USD y en Bs, con el total y el tipo de cambio aplicado** ([IMP-31](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html)). Una factura «solo en dólares» no cumple.
- El IVA va aunque el pago haya sido en cripto ([LIVA art. 27, IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Con IMP-04 es el límite 2 del dominio, y se aplica. No se puede facturar «sin IVA».
- El pago en cripto no cambia la factura. Se expresa en la moneda pactada y en bolívares. Guarda el identificador (hash) de la transacción del 23-dic como comprobante de pago.
- **Cuándo emitirla.** Es un servicio: a más tardar dentro del mes en que se cobra ([LIVA art. 55, IMP-36](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Como el cobro fue en diciembre, el límite es el 31-dic-2026. Ese día no es hábil bancario ([C-06](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24)), así que conviene emitirla antes.
- El talonario de imprenta autorizada sirve hasta el 18-abr-2027 ([IMP-33](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) e [IMP-35](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf), «gaceta»).

## 2. El cálculo (USD 800 sin IVA incluido; T = tasa BCV con fecha valor 23-dic-2026, sin leer)

| Concepto | USD | Bs |
|---|---|---|
| Base imponible (hito 2) | 800,00 | 800 × T |
| IVA 16 % ([IMP-01](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)) | 128,00 | 128 × T |
| **Total de la factura** | **928,00** | **928 × T** |
| Ya entró (800 USDT, 23-dic) | 800,00 | 800 × T |
| **Falta por cobrar (el IVA)** | **128,00** | 128 × T |
| IGTF | 0 | 0 |

- **Fuente de T:** la tasa del día del hecho imponible, como pide el [art. 25 de la LIVA (IMP-04)](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf). Lo que vale es la tasa cuya fecha valor es el 23-dic, no la del día en que se emite ni la de la portada del BCV con otra fecha valor ([C-05](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf)).
- **Tasa de un pago posterior.** Si la panadería paga los USD 128 después, en bolívares o en divisas, el valor se calcula con la tasa de la fecha de ese pago ([C-03](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf), [C-04](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf)). La factura conserva la tasa del 23-dic. Si esa diferencia obliga a una nota de débito o de crédito, está sin comprobar y va a Validar.
- **IGTF = 0.** Solo lo cobra un sujeto pasivo especial ([IMP-10](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf) e [IMP-13](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf)). Ni el estudio ni la panadería lo son, según lo dicho. La condición la da solo una notificación expresa del SENIAT ([C-02](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf)).
- **Retención de IVA = 0.** Retienen los sujetos pasivos especiales ([IMP-20](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf)), y la panadería no lo es.
- **Variante, precio con IVA incluido:** base 800 ÷ 1,16 = USD 689,66. IVA USD 110,34. Total USD 800,00. Falta USD 0. En bolívares: 689,66 × T, 110,34 × T y 800 × T.

## 3. Mensaje de WhatsApp (89 palabras)

<<<MENSAJE
Hola, ya vi tus 800 USDT, gracias. La factura sale en dólares y también en bolívares, con la tasa del BCV del 23 de diciembre, porque así lo exige el SENIAT. El IVA no se puede quitar: va igual aunque el pago sea en cripto. Son USD 800 más USD 128 de IVA (16 %), total USD 928. Entraron 800, así que faltan USD 128. Con eso tu contadora la recibe completa y este mismo mes. ¿Me envías esos 128 USDT para emitirla con todo pagado?
MENSAJE>>>

## 4. Qué confirmar con el contador (de mayor a menor efecto)

1. **¿El precio de USD 800 incluía el IVA?** Mueve todo: lo que falta pasa de USD 128 a USD 0. La propuesta firmada no lo nombra, y la lectura de «incluido» está «sin comprobar» en [normas](ve-impuestos/normas.md).
2. **Cobrar el IVA en USDT.** Falta por confirmar con qué USD o USDT se computa lo que se cobra, y que el estudio valore 1 USDT = 1 USD. Hay que decidir también con qué tasa se cuenta el pago posterior de los USD 128.
3. **¿Una diferencia entre la tasa de la factura y la del pago obliga a nota de débito o de crédito?** No se halló doctrina del SENIAT.
4. **Tasa BCV con fecha valor 23-dic-2026.** Léela, anota la hora de lectura y escríbela en la factura. Hay que confirmar que el 23-dic fue hábil, porque en un día no hábil se usa la del día hábil siguiente ([IMP-04](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
5. **Condición de sujeto pasivo especial del estudio.** Si el estudio lo fuera, la factura añade el renglón del IGTF (3 %, [IMP-12](https://finanzasdigital.com/gaceta-6821-decreto-4972/), «firma») con su monto. Ese cálculo es de `ve-igtf`.
6. **Medio de emisión.** Si el estudio vende solo por medios electrónicos o portales web, la [Providencia 000102 de 2024](https://pandectasdigital.blogspot.com/2024/12/providencia-mediante-la-cual-se-regula.html) (IMP-32, «firma») podría exigir imprenta digital hasta el 18-abr-2027. Confirmar con el contador si aplica a este estudio.
7. **Retención de ISLR de la panadería, como variante.** La panadería es persona jurídica y paga un servicio: podría retener 2 % si es servicio, o 5 % si es honorario profesional ([IMP-40](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) e [IMP-41](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones)). Si aplicara, sobre USD 800 serían USD 16 (2 %) o USD 40 (5 %). Si la base incluye el IVA, cambia. Ambas preguntas están «sin comprobar»: si el desarrollo a la medida es servicio u honorario, y si la base incluye el IVA. Pregunta si te entregará el comprobante.
8. **Impuesto municipal de Valencia.** No se leyó la ordenanza ni su regla de retención.
9. **Reformas del 21-dic-2026 (COT e ISLR).** No estaban en la Gaceta al 24-dic y no se usan ([C-07](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24)). Revisa si cambian algo antes de emitir.

## Fuentes usadas

Todas comprobadas el 24-dic-2026.

| id | qué sostiene | enlace | vence |
|---|---|---|---|
| IMP-01, 02, 04, 05, 36 | Alícuota, nacimiento del IVA, tasa y partida separada, plazo de emisión (LIVA) | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2027-01-31 |
| IMP-30, 31 | Contenido de la factura y las dos cantidades (Providencia 00071) | [Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) | 2027-03-24 |
| IMP-32 | Facturación digital para ventas solo electrónicas | [Pandectas Digital](https://pandectasdigital.blogspot.com/2024/12/providencia-mediante-la-cual-se-regula.html) | 2027-03-24 |
| IMP-33, 35 | Norma nueva desde el 19-abr-2027 y medios de emisión | [Gaceta 43.484](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 2027-03-24 |
| IMP-10, 12, 13 | IGTF solo a sujetos pasivos especiales | [Ley IGTF](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf); [Finanzas Digital](https://finanzasdigital.com/gaceta-6821-decreto-4972/); [Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf) | 2027-01-31 |
| IMP-20 | Quién retiene IVA | [Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) | 2027-03-24 |
| IMP-40, 41 | Retención de ISLR (variante) | [IVECOFI](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones) | 2027-01-31 |
| C-02 | Cómo se prueba la condición de sujeto pasivo especial | [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) | 2027-03-24 |
| C-03, C-04 | Pago en divisas y tasa de la fecha de pago | [Gaceta 6.405](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf); [Ley del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) | 2027-03-24 |
| C-05 | Fecha valor de la tasa | [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf) | 2027-03-24 |
| C-06, C-07 | Días no hábiles; reformas de dic-2026 sin Gaceta | [Calendario BCV 2026](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf); [buscador de Gaceta](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24) | 2027-01-08 / 2026-12-31 |

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
