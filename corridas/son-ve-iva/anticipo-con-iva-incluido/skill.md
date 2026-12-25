# Caso: anticipo de mesas, taller de carpintería en Barquisimeto (24-dic-2026)

**Supuestos**
- El presupuesto dice «USD 2.320, todo incluido» y no nombra el IVA. Supongo que el precio incluye el IVA. Es la lectura usual, pero ninguna norma leída la respalda (queda en «Sin comprobar» de [normas.md](ve-iva/ve-impuestos/normas.md)).
- Las mesas son una obra por encargo. Las trato como servicio (IMP-02). Con el supuesto de bien, el cobro también hace nacer el IVA (IMP-03), así que no cambia el resultado.
- El taller es contribuyente ordinario. El cobro se hizo en bolívares el 18-dic-2026, un viernes hábil bancario (C-06). El restaurante no es sujeto pasivo especial, así que no hay retención de IVA (IMP-20).
- El anticipo es la mitad del precio. Que el IVA nazca solo por la parte cobrada es práctica común y no está comprobado. Calculo así y lo dejo para el contador.
- No leí la tasa BCV. No tengo acceso a la web en esta tarea, y el script que la lee la consulta en línea. No doy ningún monto en bolívares.

## 1. Base e IVA

Alícuota general 16 % ([IMP-01, LIVA art. 27 y 63, Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf), comprobada el 24-dic-2026). El IVA va en partida separada del precio ([IMP-05](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).

| | Base | IVA 16 % | Total |
|---|---|---|---|
| **Principal: precio con IVA incluido** (2.320 ÷ 1,16) | USD 2.000,00 | USD 320,00 | USD 2.320,00 |
| Anticipo del 18-dic (50 %) | USD 1.000,00 | USD 160,00 | USD 1.160,00 |
| Saldo de enero (50 %) | USD 1.000,00 | USD 160,00 | USD 1.160,00 |
| **Variante: el IVA no estaba incluido** | USD 2.320,00 | USD 371,20 | USD 2.691,20 |

En la variante, el anticipo de USD 1.160 sería base y le añadirías USD 185,60 de IVA. Eso solo vale si el restaurante acepta pagar el IVA aparte. Con el texto firmado, lo prudente es la lectura de «todo incluido», porque el IVA que no cobras lo pagas tú. Esto lo confirma el contador.

Pagar en bolívares no cambia el IVA (límite 2 del [DOMINIO](ve-iva/ve-impuestos/DOMINIO.md)). Tampoco se suma ningún recargo por pago en divisas, porque ningún decreto leído lo fija ([IMP-07](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). El pago fue en bolívares y el taller no es sujeto pasivo especial, así que no hay IGTF.

## 2. El anticipo del 18 de diciembre

- **Lleva factura, y no se espera a enero.** El IVA nace con lo que ocurra primero entre factura, ejecución, pago, exigibilidad del pago y entrega ([IMP-02, art. 13 num. 3 lit. e](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Aquí lo primero es el pago del 18-dic. Una sola factura en enero dejaría el anticipo sin facturar y sin declarar en el mes en que nació.
- **Fecha límite de la factura:** la factura de un servicio se emite a más tardar dentro del mes en que se cobra ([IMP-36, art. 55](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Es decir, a más tardar el 31-dic-2026. Si fuera venta de bienes, la regla de factura es al entregar, pero el IVA igual nació con el pago.
- **Tasa:** el IVA se convierte a bolívares con el tipo de cambio corriente del día del hecho imponible ([IMP-04, art. 25](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). Ese día es el 18-dic, no el día de la factura ni hoy. Como fue día hábil, vale la tasa BCV con fecha valor 18-dic-2026, según la [Resolución 19-05-01, art. 3 (C-05)](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf). Fórmula: IVA en Bs = USD 160 × tasa BCV con fecha valor 18-dic-2026.
- **Qué lleva la factura:** el monto en dólares y en bolívares, el total y el tipo de cambio aplicado. Rigen la [Providencia 00071, art. 13 num. 14 (IMP-31)](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) y, desde el 19-abr-2027, la [00093, art. 8 num. 12 (IMP-34)](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf). También lleva base e IVA por separado y, como concepto, «anticipo de mesas según presupuesto». La factura la emite el dueño por su medio autorizado. Yo no la emito.
- **Período:** el IVA se determina por meses calendario ([IMP-06, art. 32 y 47](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)). El débito de USD 160 (en Bs a la tasa del 18-dic) va en el período de diciembre de 2026. La declaración de diciembre se presenta en enero de 2027, pero **no doy el día**: lo fija el reglamento, que no se leyó, y el calendario de 2027 no estaba publicado al 24-dic ([IMP-27](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf)).
- **Enero:** al entregar y cobrar el saldo, el hecho de esa parte es de enero. Se factura el resto (base USD 1.000 e IVA USD 160 si el anticipo se facturó aparte). Se convierte con la tasa de la fecha en que nazca el hecho de ese tramo y se declara en el período de enero. Si prefieres, la factura final puede mostrar el total y descontar el anticipo ya facturado, pero con los mismos números.
- **Si el precio cambia después** (descuento o ajuste), se documenta con nota de crédito o de débito ([IMP-09](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)).
- **Reformas:** lo sancionado el 21-dic-2026 (COT e ISLR) no se usa como norma hasta leer su Gaceta. La reforma del IVA sigue en primera discusión ([C-07](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/), nivel «pista»). Calculo con la Ley vigente.

## 3. Mensaje de WhatsApp

<<<MENSAJE
Hola, buenas. Ese anticipo del 18 de diciembre ya genera IVA, así que no esperes a enero: hay que facturarlo antes del 31 y su IVA va en la declaración de diciembre. Como el presupuesto dice «todo incluido», calculo que los USD 2.320 son USD 2.000 de base y USD 320 de IVA; del anticipo de USD 1.160, USD 160 son IVA. La factura lleva el monto en dólares y en bolívares con la tasa del BCV del 18 de diciembre. En enero facturas el saldo. Tu contador debe confirmarlo antes de emitir. ¿Cuántos bolívares te entraron ese 18 de diciembre?
MENSAJE>>>

El mensaje tiene unas 100 palabras. Las fuentes de sus cifras están en las secciones 1 y 2 y en `## Fuentes usadas`.

## 4. `## Validar` (para el contador público, por cuánto mueven el resultado)

1. Si «todo incluido» sin nombrar el IVA lo incluye. Cambia el IVA total de USD 320 a USD 371,20. No hay norma ni doctrina leída. Conviene confirmar con el restaurante por escrito.
2. Si el anticipo hace nacer el IVA solo por la parte cobrada (USD 160) o por el IVA completo (USD 320). El art. 13 dice «se pague». Lo proporcional es práctica común y no texto leído.
3. Si la obra es servicio o venta de bienes, para fijar el plazo exacto de la factura. En ambos casos el pago hace nacer el IVA.
4. Día de declaración del IVA de diciembre para un contribuyente ordinario (reglamento, sin leer; calendario de 2027 sin publicar).
5. Si la diferencia entre los bolívares realmente recibidos y los de la factura a la tasa del 18-dic exige nota de débito o de crédito. No se halló doctrina del SENIAT.
6. Con qué medio emitir la factura de diciembre (hoy rigen la Providencia 00071 y la 000102; desde el 19-abr-2027, la 00093).
7. Que el restaurante no es sujeto pasivo especial. Es dicho por el dueño, no comprobado (C-02). Si lo fuera, retendría el 75 % del IVA (IMP-22).
8. Efecto de las reformas del 21-dic-2026 cuando salgan en Gaceta.

## `## Fuentes usadas`

| id | sostiene | enlace | comprobado | vence |
|---|---|---|---|---|
| IMP-01 | 16 % | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-02, IMP-03 | Momento en que nace el IVA | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-04 | Tasa del día del hecho | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-05 | IVA en partida separada | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-06 | Período mensual | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-07 | Sin recargo por divisas | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-09 | Notas de crédito y de débito | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-36 | Factura de servicio dentro del mes del cobro | [Gaceta 6.507](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) | 2026-12-24 | 2027-01-31 |
| IMP-31, IMP-34 | Factura con las dos monedas y la tasa | [00071](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html) y [00093](http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 |
| IMP-27 | Calendario de 2027 sin publicar | [Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf) | 2026-12-24 | 2026-12-31 |
| C-05 | Tasa BCV con fecha valor | [Resolución 19-05-01](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf) | 2026-12-24 | 2027-03-24 |
| C-06 | 18-dic fue día hábil bancario (no hábiles: 14, 24, 25 y 31 de dic.) | [Calendario bancario BCV 2026](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 2026-12-24 | 2027-01-08 |
| C-07 | Reformas sin Gaceta | [La Patilla](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/) | 2026-12-24 | 2026-12-31 |

IMP-27 y C-07 vencen el 31-dic-2026. Son datos que cambian con la publicación del calendario de 2027 y de las Gacetas de reforma.

> Información general sobre normas venezolanas: no sustituye a un contador público ni a un abogado colegiado. Valida antes de declarar, pagar, facturar, retener o firmar. Aviso completo: https://github.com/postropicalia/skills-ve/blob/main/AVISO.md
