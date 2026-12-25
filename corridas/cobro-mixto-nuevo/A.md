# CASO-VE: cobro mixto al hotel de Puerto Cabello

## Supuestos

- Primer pago: 40 % de USD 1.800 = **USD 720** de base; IVA 16 % = **USD 115,20**; total **USD 835,20**. El precio no incluye IVA (dato del caso).
- Fecha del pago: hoy, 24-dic-2026 (no se dijo otra).
- El hotel es sujeto pasivo especial **declarado**, no comprobado. Supuesto: retiene el 75 % del IVA (USD 86,40). Variante: sin notificación del SENIAT, no retiene y entra el total.
- Reparto de la mitad por medio: USD 417,60 cada uno, con IVA incluido.
- Lo retenido se reparte en proporción entre Zelle y bolívares. Variante: todo sale de la parte en bolívares.
- La firma es persona natural, no SPE: no suma IGTF a su cobro.
- Hotel persona jurídica. Municipio: Puerto Cabello, sin retención municipal (no leído).
- Tasa: el 24-dic-2026 no es día hábil bancario (C-06). La copia guardada de la portada del BCV que tengo tiene fecha valor **28-dic-2026**: 949,2226 Bs/USD. No consulté la web, así que la tasa del 24-dic no está leída. Los bolívares de abajo son **estimaciones** con esa tasa.

## Cálculo del primer pago

| Medio | Pactado (IVA incluido) | IVA incluido | Retenido (75 % del IVA) | Entra a la cuenta |
|---|---|---|---|---|
| Zelle | USD 417,60 | USD 57,60 | USD 43,20 | **USD 374,40** |
| Transferencia en bolívares | USD 417,60 = Bs 396.395,35 (estimación) | USD 57,60 | USD 43,20 = Bs 41.006,41 (estimación) | **Bs 355.388,94** (≈ USD 374,40) |
| Total | USD 835,20 | USD 115,20 | USD 86,40 | **USD 748,80** |

- Fórmula de los bolívares: USD × tasa BCV del día del pago (C-04). Con la tasa del 28-dic: 417,60 × 949,2226.
- IVA: 16 % (IMP-01), trasladado en partida separada (IMP-05). Nace con la factura o el pago, lo que ocurra primero (IMP-03), y el medio de pago no lo cambia (Límites 2 del DOMINIO).
- Retención: 75 % del IVA (IMP-22), sin importar el medio (IMP-23). No es un descuento: lo recupera la firma en su declaración con el comprobante (IMP-26).
- IGTF: ninguno, porque la firma no es SPE (IMP-10).

**Variante A, toda la retención sale de la parte en bolívares:** Zelle entra USD 417,60. Bolívares: retenidos Bs 82.012,82; entran **Bs 314.382,53** (≈ USD 331,20). Total igual: USD 748,80.

**Variante B, sin notificación del SENIAT:** no hay retención. Entran USD 417,60 por Zelle y Bs 396.395,35 por transferencia: USD 835,20.

**Variante ISLR, fuera de la cifra principal:** si el hotel retiene ISLR a persona natural residente (IMP-40): 1 % de la base, USD 7,20, antes del sustraendo. Si la firma factura como honorario profesional (IMP-41): 3 %, USD 21,60, antes del sustraendo. El sustraendo no se calculó y la base sin IVA no está comprobada.

## Condiciones de pago (anexo de la propuesta)

1. Servicio de mantenimiento por USD 1.800, más IVA al 16 %, en tres pagos: 40 % (USD 720), 35 % (USD 630) y 25 % (USD 450), cada uno más IVA (IMP-01).
2. Precio pactado en dólares. Se paga en dólares (Zelle o efectivo) o en bolívares, a la tasa oficial del BCV del día del pago (C-03, C-04).
3. La factura muestra el IVA en partida separada (IMP-05). Si se paga en bolívares, muestra las dos cantidades y el tipo de cambio aplicado (IMP-31, IMP-34).
4. Si el cliente es sujeto pasivo especial notificado, retiene el 75 % del IVA (IMP-22). Debe entregar el comprobante de retención en los dos primeros días hábiles del período siguiente (IMP-25).
5. Comprobantes de pago: captura de Zelle con fecha, monto y titular; referencia de la transferencia en bolívares.
6. Vigencia de estas condiciones: hasta el 31-dic-2026 (IMP-28 vence ese día). Hay reformas sancionadas sin Gaceta (C-07).

## Mensaje

<<<MENSAJE
Hola, con gusto. La tasa es la oficial del BCV del día en que hagas el pago, y la factura muestra las dos monedas con el tipo de cambio usado. El primer pago queda en USD 835,20 con IVA; te confirmo los bolívares ese día. El descuento lo decido yo y te respondo aparte. Antes de facturar, ¿me mandas la notificación del SENIAT que te califica como contribuyente especial?
MENSAJE>>>

## Validar

Ordenado por cuánto mueve el resultado:

1. **Notificación del SENIAT.** ¿El hotel es sujeto pasivo especial notificado? Si sí, retiene USD 86,40; si no, no retiene. No se sabe qué documento lo prueba ante un tercero (C-02, sin comprobar).
2. **Tasa del día del pago.** El 24-dic no es día hábil (C-06). La tasa de esa fecha no se leyó: la copia guardada da la del 28-dic (fecha valor, C-05). Si el pago cae otro día, los bolívares cambian. Falta decidir si el pago en bolívares usa la tasa del día del pago (C-04) o la del día hábil siguiente (IMP-04, que habla del hecho imponible).
3. **Reparto de la retención.** Proporcional o todo de la parte en bolívares (IMP-28). Cambia el monto que entra por cada medio.
4. **ISLR del hotel.** Si retiene 1 % o 3 %, con su sustraendo. Base sin IVA sin comprobar; servicio o honorario sin comprobar (IMP-40, IMP-41).
5. **Municipio de Puerto Cabello.** No se leyó su ordenanza. IMP-44 es solo de Libertador (IMP-43, sin comprobar).
6. **Descuento por pagar en efectivo.** Decisión del dueño, va en la factura (IMP-09). Sin comprobar si tiene trato fiscal propio.
7. **Factura.** Régimen vigente hasta el 18-abr-2027 (IMP-30); desde el 19-abr-2027 rige IMP-33. Emitir por medio autorizado (IMP-35). Si el pago en bolívares tiene otra tasa que la factura, no se halló si obliga a nota de débito o de crédito (sin comprobar).
8. **IVA: mes y período.** El ve-iva no está instalado. El día exacto de declaración no se leyó (IMP-06, sin comprobar).
9. **Reformas de diciembre de 2026.** Afectan sanciones del COT y el ISLR; no se usaron (C-07).

## Fuentes usadas

| id | Qué sostiene | Enlace | Comprobado | Vence |
|---|---|---|---|---|
| IMP-01 | Alícuota 16 % | http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf | 2026-12-24 | 2027-01-31 |
| IMP-03 | Nacimiento del IVA en bienes | (misma Gaceta 6.507) | 2026-12-24 | 2027-01-31 |
| IMP-05 | IVA en partida separada | (misma Gaceta 6.507) | 2026-12-24 | 2027-01-31 |
| IMP-09 | Descuentos van en la factura | (misma Gaceta 6.507) | 2026-12-24 | 2027-01-31 |
| IMP-10 | IGTF solo si la firma es SPE | https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf | 2026-12-24 | 2027-01-31 |
| IMP-22 | Retención del 75 % del IVA | http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf | 2026-12-24 | 2027-03-24 |
| IMP-23 | Retención sin importar el medio | (misma Gaceta 43.171) | 2026-12-24 | 2027-03-24 |
| IMP-25 | Comprobante en dos días hábiles | (misma Gaceta 43.171) | 2026-12-24 | 2027-03-24 |
| IMP-26 | Recuperación con el comprobante | (misma Gaceta 43.171) | 2026-12-24 | 2027-03-24 |
| IMP-28 | Tributos en bolívares | http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf | 2026-12-24 | 2026-12-31 |
| IMP-30 | Factura vigente hasta 18-abr-2027 | https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html | 2026-12-24 | 2027-03-24 |
| IMP-31 | Dos monedas en la factura | (misma transcripción de Pandectas) | 2026-12-24 | 2027-03-24 |
| IMP-33 | Factura desde 19-abr-2027 | http://www.gacetaoficial.gob.ve/storage/2026/43484-2026-10-21-ORDINARIA.pdf | 2026-12-24 | 2027-03-24 |
| IMP-34 | Dos cantidades y tipo de cambio | (misma Gaceta 43.484) | 2026-12-24 | 2027-03-24 |
| IMP-35 | Facturar por medio autorizado | (misma Gaceta 43.484) | 2026-12-24 | 2027-03-24 |
| IMP-40 | ISLR 2 %, 1 % con sustraendo | https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones | 2026-12-24 | 2027-01-31 |
| IMP-41 | Honorarios 5 % y 3 % | (misma Gaceta 36.203) | 2026-12-24 | 2027-01-31 |
| IMP-43 | Municipal sin retención nacional | http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf | 2026-12-24 | 2027-03-24 |
| IMP-44 | Retención municipal de Libertador (no aplica aquí) | https://caracas.sigat.net/documentos/ordenanzas/n_5001_b_ordenanza_de_impuesto_sobre_actividades_economicas_de_industria_comercio_y_servicios.pdf | 2026-12-24 | 2027-03-24 |
| C-02 | Quién es SPE (notificado) | http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf | 2026-12-24 | 2027-03-24 |
| C-03 | Pactar y pagar en divisas | http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf | 2026-12-24 | 2027-03-24 |
| C-04 | Pago en bolívares a la tasa del día del pago | https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf | 2026-12-24 | 2027-03-24 |
| C-05 | La tasa tiene fecha valor del día hábil siguiente | https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf | 2026-12-24 | 2027-03-24 |
| C-06 | 24-dic-2026 no es día hábil bancario | https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf | 2026-12-24 | 2027-01-08 |
| C-07 | Reformas de diciembre 2026, no usadas | http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24 | 2026-12-24 | 2026-12-31 |
| Tasa | 949,2226 Bs/USD, fecha valor 28-dic-2026, copia guardada de la portada del BCV (no leída en vivo; hora de lectura desconocida) | https://www.bcv.org.ve/ | 2026-12-24 | — |
