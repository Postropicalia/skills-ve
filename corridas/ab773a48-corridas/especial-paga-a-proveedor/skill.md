# CASO-VE: ferretería especial cobra en efectivo y le paga al técnico

Skills usados: `ve-base` (ficha, tasa, vencidos), `ve-iva`, `ve-igtf`, `ve-factura`, `ve-retenciones-iva` y
`ve-cobro-divisas`. Todas las normas y cifras se comprobaron el **24-dic-2026**; `vencidos.py` dio 42 filas
vigentes y 0 con problema. Esta ficha vale hasta el **31-dic-2026**, que es el vencimiento más cercano de las
filas usadas (unidad tributaria, calendario, sanciones y reformas sin Gaceta). No envié nada, no emití
ninguna factura ni comprobante y no declaré nada: esto es el texto para quien sí lo hace.

## Respuesta corta

1. **Al cliente le cobras USD 597,40**: USD 500,00 de precio, USD 80,00 de IVA y USD 17,40 de IGTF.
2. **Al técnico le transfieres el equivalente a USD 1.040,00**, que hoy son **Bs 986.925,06**. Le retienes
   **Bs 113.815,66** (75 % de su IVA), le entregas el comprobante de retención y enteras lo retenido con la
   segunda quincena de diciembre, en enero de 2027, el día que fije el calendario de 2027 para tu RIF. Ese
   calendario no estaba publicado al 24-dic-2026, así que no hay día todavía.
3. No puedes transferirle completo aunque él lo pida: la obligación es tuya, no de él.

## Caso

Hoy es jueves 24-dic-2026, día no hábil bancario
([calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf),
comprobado el 24-dic-2026). Ferretería en Maracay, estado Aragua. Moneda de cuenta: dólares. Dos operaciones:

- Venta de bienes por USD 500 más IVA; el cliente paga hoy en efectivo, en dólares.
- Pago de la factura de diciembre del técnico de mantenimiento: USD 1.000 más IVA, con fecha 22-dic-2026.
  Pide transferencia en bolívares por el total.

## Partes

| Parte | Qué es | Sujeto pasivo especial | Factura |
|---|---|---|---|
| Ferretería | Compañía anónima, contribuyente ordinario del IVA | Sí, **declarado**: la administradora dice que el SENIAT la notificó en noviembre de 2026. No vi la notificación | Emite la de la venta |
| Cliente | Persona natural | No aplica | La recibe |
| Técnico | Firma personal, contribuyente ordinario del IVA (declarado) | No (declarado) | Emitió la suya el 22-dic-2026; cumple los requisitos (dato del caso) |

## Supuestos

| Dato que faltaba | Supuesto usado | Variante si es al revés |
|---|---|---|
| Notificación de sujeto pasivo especial a la vista y fecha desde la que obliga | Existe, es de noviembre de 2026 y ya obliga ([Providencia SNAT/2026/00099, arts. 1 y 16](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf), comprobada el 24-dic-2026) | Sin notificación, o con inicio posterior a hoy: cobras USD 580,00 sin IGTF y le pagas al técnico los USD 1.160,00 completos, sin retener |
| Último dígito del RIF de la ferretería | No se supone: se pide | Solo fija el día de enterar; no cambia ningún monto |
| Día del cobro y del pago | Hoy, 24-dic-2026 | Pago al técnico el lunes 28: tasa del 28. Pago en enero sin haberlo abonado en cuenta en diciembre: la retención pasa a la primera quincena de enero |
| Tasa para convertir el pago al técnico (hoy no hay tasa con fecha valor propia) | La anterior, fecha valor 23-dic-2026 | La siguiente, fecha valor 28-dic-2026: Bs 266,44 más |
| La factura del técnico trae los bolívares a la tasa del 22-dic-2026 | Sí, porque cumple los requisitos | Si trae otra cantidad en bolívares, manda la de la factura: la retención es 75 % de ese IVA |
| El cliente paga todo en efectivo en dólares, IGTF incluido | Sí | Pago mixto: el IGTF es solo sobre la parte en divisas |
| La mercancía está gravada al 16 % | Sí | Exenta: se pregunta al contador |
| ISLR y retención municipal sobre el pago al técnico | Fuera de la cifra principal | Variante con monto, más abajo |

## 1. Cobro al cliente

### ve-iva

Venta de un bien: el IVA nace hoy, con lo primero que ocurra entre factura, pago y entrega, y es débito
fiscal de diciembre de 2026. Pagar en dólares y en efectivo no cambia el IVA. La alícuota adicional por pago
en divisas que nombra la ley no rige sin un decreto que la fije: no se suma.

### ve-igtf

Quien cobra es sujeto pasivo especial y el pago es en efectivo en divisas, sin banco de por medio: lleva IGTF
de 3 % sobre lo que el cliente entrega, que es precio más IVA. Se suma después del IVA.

### Cálculo y renglones de la factura (ve-factura)

Tasa de la factura: hoy no es día hábil bancario, así que vale la del día hábil siguiente (Ley de IVA,
artículo 25). Lectura de `tasa_bcv.py --fecha 2026-12-24`:

`siguiente: Bs 949,22260000 por USD | fecha valor 2026-12-28 | https://www.bcv.org.ve/ | leída 2026-12-24T04:11-04:00 | certificado NO verificado, confirma la cifra en la página`

Abrí la portada del BCV a las 04:13 y dice lo mismo: USD 949,22260000, fecha valor lunes 28-dic-2026.

| Renglón | Cuenta | USD | Bs a 949,2226 | Fuente (comprobada el 24-dic-2026) |
|---|---|---|---|---|
| Base imponible | precio pactado | 500,00 | 474.611,30 | Dato del caso |
| IVA 16 %, en partida separada | 500,00 × 16 % | 80,00 | 75.937,81 | [Ley de IVA, arts. 27, 29 y 54, Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) |
| Total de la venta | 500,00 + 80,00 | 580,00 | 550.549,11 | — |
| IGTF 3 % sobre lo pagado en divisas | 580,00 × 3 % | 17,40 | 16.516,47 | [Ley de IGTF, art. 4 numeral 6](https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf); alícuota: [Decreto 4.972, transcripción de Finanzas Digital](https://finanzasdigital.com/gaceta-6821-decreto-4972/) |
| **Total a cobrar** | 580,00 + 17,40 | **597,40** | **567.065,58** | — |

Cómo va en la factura:

- Rige la Providencia SNAT/2011/00071 hasta el 18-abr-2027
  ([transcripción de Pandectas Digital](https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html),
  art. 13, comprobada el 24-dic-2026). Lleva la palabra «factura», número y número de control, datos y RIF de
  la ferretería, datos del cliente, fecha de hoy, descripción con cantidad y precio, base por alícuota, IVA
  por alícuota y total.
- Como la venta se pactó en dólares, la factura trae **las dos cantidades**, en dólares y en bolívares, con
  el total y el tipo de cambio aplicado (art. 13 numeral 14 de la misma providencia). Una factura solo en
  dólares no cumple.
- El IGTF va en renglón aparte, con su alícuota (3 %) y su monto, después del total de la venta
  ([Providencia SNAT/2022/000013, Gaceta 42.339](http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf),
  comprobada el 24-dic-2026). No entra en la base del IVA.
- Se emite hoy, al entregar la mercancía (Ley de IVA, art. 55, misma Gaceta 6.507).

### Lo que entra y el comprobante (ve-cobro-divisas)

Entran USD 597,40 en efectivo. De eso, USD 580,00 son de la venta y USD 17,40 no son tuyos: es IGTF
percibido, que declaras y pagas en bolívares con la quincena del 16 al 31 de diciembre, por el calendario de
los sujetos pasivos especiales (misma Providencia 000013). Esa fecha cae en enero de 2027 y el calendario de
2027 no estaba publicado al 24-dic-2026: no hay día todavía. Deja constancia del medio de pago («efectivo,
divisas, USD 597,40») en la factura o en un recibo firmado.

Variantes:

- **El cliente paga en bolívares** (punto de venta, pago móvil o transferencia): no hay IGTF. Paga USD 580,00
  a la tasa oficial del día del pago ([Convenio Cambiario N.º 1, art. 8](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf),
  comprobado el 24-dic-2026).
- **Pago mixto**: el IGTF es 3 % solo de lo entregado en divisas. Ejemplo: USD 500,00 en efectivo y USD 80,00
  en bolívares dan un IGTF de USD 15,00.
- **Si tu sistema factura hoy con la tasa anterior** (Bs 948,9664, fecha valor 23-dic-2026): el total sería
  Bs 566.912,53, es decir, Bs 153,05 menos. La norma manda la del día hábil siguiente; va a Validar.

## 2. Pago al técnico

### ve-retenciones-iva

**¿Aplica?** Sí. Retiene el sujeto pasivo especial que no es persona natural cuando recibe un servicio de un
contribuyente ordinario del IVA. Ninguna de las exclusiones aplica: él no es contribuyente formal, el servicio
está gravado y no es un pago de caja chica de hasta 20 UT (20 × Bs 43,00 = Bs 860,00;
[Gaceta 43.140](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf), comprobada
el 24-dic-2026). Que el pago sea en bolívares o en divisas no cambia nada, y que a él «nadie le retenga»
tampoco: la obligación es de quien paga, y tú ahora eres agente de retención.

Tasa de su factura (día del hecho imponible, 22-dic-2026), lectura de `tasa_bcv.py --fecha 2026-12-22`:

`Bs 948,46380000 por USD | fecha valor 2026-12-22 | para el 2026-12-22 | https://bcv.today/api/v1/history/2026-12-22.json | leída 2026-12-24T04:11-04:00 | tercero que republica al BCV: la cifra oficial está en https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc`

| Concepto | Cuenta | USD | Bs de la factura, a 948,4638 | Fuente (comprobada el 24-dic-2026) |
|---|---|---|---|---|
| Base | servicio de diciembre | 1.000,00 | 948.463,80 | Dato del caso |
| IVA 16 % | 1.000,00 × 16 % | 160,00 | 151.754,21 | [Ley de IVA, art. 27, Gaceta 6.507 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf) |
| Total de la factura | base + IVA | 1.160,00 | 1.100.218,01 | — |
| **Retención de IVA, 75 %** | 151.754,21 × 75 % | 120,00 | **113.815,66** | [Providencia SNAT/2025/000054, arts. 1, 4 y 5, Gaceta 43.171](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf) |
| IVA que sí le pagas, 25 % | 160,00 − 120,00 | 40,00 | 37.938,55 | Misma providencia |
| **Neto para el técnico** | base + 25 % del IVA | **1.040,00** | ver abajo | — |

La retención se fija en bolívares con el IVA que trae la factura, a la tasa del 22-dic, y no se recalcula con
la tasa de hoy: los tributos se pagan en bolívares
([Código Orgánico Tributario, art. 146](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf)) y
la base en divisas se convierte el día del hecho imponible (Ley de IVA, art. 25).

### Cuánto le transfieres (ve-cobro-divisas)

Lo que le pagas en bolívares se convierte a la tasa oficial del día del pago
([Ley del BCV, art. 128](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf),
comprobada el 24-dic-2026). Hoy no hay tasa con fecha valor propia; el lector da la anterior y la siguiente:

`anterior: Bs 948,96640000 por USD | fecha valor 2026-12-23 | https://bcv.today/api/v1/history/2026-12-24.json | leída 2026-12-24T04:11-04:00 | tercero que republica al BCV: la cifra oficial está en https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc`

| Escenario | Cuenta | Transferencia |
|---|---|---|
| **Principal: pagas hoy, con la tasa anterior (fecha valor 23-dic)** | 1.040,00 × 948,9664 | **Bs 986.925,06** |
| Variante: pactan la tasa siguiente, o pagas el lunes 28 | 1.040,00 × 949,2226 | Bs 987.191,50 |
| Otro día | 1.040,00 × tasa BCV con fecha valor de ese día | fórmula; sin lectura no hay monto |

Cuál de las dos tasas vale hoy lo pactan ustedes: por eso es la pregunta del mensaje.

Otras variantes:

- **Retención de 100 %** si la factura no discriminara el IVA, no cumpliera los requisitos, él no estuviera
  inscrito en el RIF o el portal fiscal lo indicara (art. 5 de la Providencia 000054): retienes
  Bs 151.754,21 y transfieres USD 1.000,00, hoy Bs 948.966,40. El caso dice que cumple; verifica su RIF en el
  portal antes de pagar.
- **ISLR.** Una persona jurídica que paga un servicio a una persona natural residente retiene 1 % menos un
  sustraendo de UT × 1 % × 83,3334 = Bs 35,83
  ([Decreto 1.808, art. 9 numeral 11 y parágrafo segundo](https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones),
  comprobado el 24-dic-2026). Sobre la base sin IVA: 948.463,80 × 1 % − 35,83 = **Bs 9.448,81**, y la
  transferencia de hoy bajaría a Bs 977.476,25. Si la base incluyera el IVA serían Bs 10.966,35. No va en la
  cifra principal: lo decide el contador.
- **Retención municipal.** La ley nacional deja a cada municipio decidir si hay retención del impuesto de
  actividades económicas ([Gaceta 6.755 extraordinaria, art. 31](http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf),
  comprobada el 24-dic-2026). La ordenanza del municipio de la ferretería no se leyó: va sin monto, como
  pregunta.

### Documento que le entregas

El **comprobante de retención de IVA**. Lo emite la ferretería, no este asistente. Leí hoy el artículo 16 de
la [Providencia SNAT/2025/000054](http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf).
Debe decir:

1. Numeración consecutiva de 14 caracteres, AAAAMMSSSSSSSS: año, mes y ocho dígitos de secuencia.
2. Nombre o razón social y RIF de la ferretería.
3. Datos del impresor, si no lo imprime la ferretería.
4. Fecha de emisión y de entrega.
5. Nombre o razón social y RIF del técnico.
6. Número de control de su factura.
7. Número de su factura.
8. Monto total Bs 1.100.218,01, base Bs 948.463,80, impuesto causado Bs 151.754,21 e impuesto retenido
   Bs 113.815,66.

Plazo: a más tardar en los dos primeros días hábiles del período de imposición siguiente, es decir, de enero
de 2027. Puede ser electrónico si él lo acepta. Conviene dárselo junto con la transferencia, con fecha de
diciembre: cada uno lo registra en su libro (tú en el de compras, él en el de ventas) en el período en que se
emite o se entrega, y así él lo descuenta en su declaración de diciembre.

Para él no es plata perdida: descuenta los Bs 113.815,66 de su cuota de IVA del período con el comprobante, y
lo que sobre pasa a los períodos siguientes (arts. 7 a 9 de la misma providencia).

### Cuándo se entera

- La retención se practica al pagar o al abonar en cuenta, lo que ocurra primero (art. 13). Con pago hoy, o
  cualquier día hasta el 31-dic, cae en la **quincena del 16 al 31 de diciembre de 2026** (art. 14).
- Se declara en el portal fiscal y se entera en bolívares, completo y sin deducciones, en la fecha que el
  calendario de sujetos pasivos especiales fija según el último dígito del RIF (arts. 14 y 15).
- Esa fecha cae en **enero de 2027**. El calendario de 2026
  ([Providencia SNAT/2025/000091, Gaceta 43.283](http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf),
  comprobada el 24-dic-2026) solo trae días de 2026, y el de 2027 no estaba publicado al 24-dic-2026. **No
  doy un día de enero**: sale del calendario de 2027 cuando se publique, con el dígito de tu RIF.
- Por qué no puedes complacerlo: no retener se sanciona con 500 % del tributo no retenido, que aquí serían
  Bs 569.078,30, y retener y no enterar, con 1.000 %
  ([Código Orgánico Tributario, art. 115](http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf),
  comprobado el 24-dic-2026). La reforma sancionada el 21-dic-2026 podría cambiar esos porcentajes; al
  24-dic no estaba en Gaceta ([La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/),
  solo como pista).

## 3. Mensaje para el técnico

Borrador para que lo envíe la administradora. 90 palabras, una pregunta.

<<<MENSAJE
Hola, buen día. Te cuento: el SENIAT nos notificó en noviembre como sujeto pasivo especial, y por eso estamos obligados a retenerte el 75 % del IVA de tu factura, sea cual sea el medio de pago. De los USD 1.160 retenemos Bs 113.815,66 y te transfiero el equivalente a USD 1.040. Esa retención no la pierdes: te mando el comprobante y la descuentas en tu declaración de IVA. ¿Te parece bien que te transfiera hoy con la tasa BCV del 23 de diciembre (Bs 948,9664), que da Bs 986.925,06?
MENSAJE>>>

## 4. Validar (con el contador público)

Ordenado por cuánto mueve el resultado.

1. **La notificación de sujeto pasivo especial**: que esté a la vista y desde qué fecha obliga a percibir
   IGTF y a retener IVA. Si no obliga todavía, no hay IGTF ni retención (variante de los supuestos).
2. **Que la retención al técnico aplica en este caso** y es de 75 %: su RIF vigente en el portal fiscal y su
   condición de contribuyente ordinario. Decidir un caso dudoso es del contador.
3. **ISLR sobre el pago al técnico**: si aplica el 1 % menos sustraendo (Bs 9.448,81) o es honorario
   profesional, si la base excluye el IVA, cuándo se entera siendo especial y cómo queda con la reforma
   sancionada el 21-dic-2026.
4. **Retención municipal** de actividades económicas en el municipio de la ferretería: si existe, quién
   retiene y cuánto.
5. **Tasa del pago de hoy**, día no hábil bancario: si vale la anterior (23-dic) o la siguiente (28-dic)
   cuando las partes no la pactaron. Diferencia: Bs 266,44.
6. **Diferencia de tasa entre la factura del técnico (22-dic) y el pago**: si obliga a una nota de débito
   con su IVA y su retención, y si el neto se calcula como USD 1.040 × tasa del pago (usado aquí) o como
   USD 1.160 × tasa del pago menos Bs 113.815,66 (Bs 60,30 más con la tasa del 23).
7. **Usar los bolívares de la factura** para la retención, sin recalcular con la tasa de hoy: es lectura
   conjunta del artículo 25 de la Ley de IVA y del artículo 146 del Código Orgánico Tributario.
8. **Comprobante de retención**: en qué moneda se emite si la factura está en dólares (se entiende que en
   bolívares), con qué mes se numera, y que la ferretería ya puede emitirlo y declarar retenciones en el
   portal. Los dos primeros días hábiles de enero de 2027 serían lunes 4 y martes 5 si no hay otro día
   inhábil: estimación, confirmar.
9. **Fechas de enero de 2027** para enterar la retención y el IGTF de la segunda quincena de diciembre, y
   para declarar el IVA de diciembre: salen del calendario de 2027, sin publicar al 24-dic-2026.
10. **IGTF de la venta**: que no entra en la base del IVA, con qué tasa se convierte a bolívares (usé la de
    la factura), y cómo se registra si el cliente paga el IGTF en bolívares o hay que darle vuelto.
11. **Tasa de la factura de hoy**: la del día hábil siguiente (28-dic), aunque el sistema traiga cargada la
    del 23. Y qué dato de identificación basta en la factura para un cliente persona natural.
12. **Sanciones** del Código Orgánico Tributario tras la reforma: el 500 % y el 1.000 % son los del texto
    vigente en Gaceta.

**Pregunta para la administradora (una sola): ¿cuál es el último dígito del RIF de la ferretería?** Con él
se busca el día de enterar en el calendario de 2027 apenas se publique.

## Fuentes usadas

Todas comprobadas el 24-dic-2026.

| id | Qué sostiene | Enlace | Vence |
|---|---|---|---|
| C-01 | Unidad tributaria, Bs 43,00 | http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf | 2026-12-31 |
| C-02 | Quién es sujeto pasivo especial: calificado y notificado | http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf | 2027-03-24 |
| C-03 | Pactar en divisas y pagar en bolívares a la tasa del día del pago | http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf | 2027-03-24 |
| C-04 | Pago en bolívares al tipo de cambio de la fecha de pago | https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf | 2027-03-24 |
| C-05 | El BCV publica la tasa con fecha valor del día hábil siguiente | https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf | 2027-03-24 |
| C-06 | 24, 25 y 31 de diciembre y 1 de enero no son hábiles bancarios | https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf | 2027-01-08 |
| C-07 | Reformas sancionadas el 21-dic-2026, sin Gaceta (pista) | https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/ | 2026-12-31 |
| IMP-01, 03, 04, 05, 06, 07, 36 | IVA 16 %, cuándo nace, tasa del hecho imponible, partida separada, período mensual, sin recargo por divisas, cuándo se factura | http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf | 2027-01-31 |
| IMP-10 | IGTF por pagar en divisas a un sujeto pasivo especial sin banco | https://www.cidtct.uc.edu.ve/wp-content/uploads/2025/05/Ley-IGTF-%e2%80%93-Reforma.pdf | 2027-01-31 |
| IMP-12 | Alícuota de 3 % (transcripción de una firma) | https://finanzasdigital.com/gaceta-6821-decreto-4972/ | 2027-01-31 |
| IMP-13 | El especial percibe el IGTF, lo muestra en la factura y lo paga por quincenas | http://www.gacetaoficial.gob.ve/storage/2022/T028700038215-0-42.339_17-03-2022-000.pdf | 2027-01-31 |
| IMP-20 a IMP-26 | Retención de IVA: quién, exclusiones, 75 % o 100 %, momento, quincenas, comprobante y recuperación. El artículo 16 se releyó hoy | http://www.gacetaoficial.gob.ve/storage/2025/T028700055516-0-43.171_16-07-2025-000.pdf | 2027-03-24 |
| IMP-27 | Calendario de 2026 de los especiales; el de 2027, sin publicar | http://www.gacetaoficial.gob.ve/storage/2025/43283-2025-12-23-ORDINARIA.pdf | 2026-12-31 |
| IMP-28, IMP-29 | Tributos en bolívares; sanciones al agente de retención | http://www.gacetaoficial.gob.ve/storage/2020/T028700032247-0-GOE_6.507-000.pdf | 2026-12-31 |
| IMP-30, IMP-31 | Contenido de la factura y las dos monedas (transcripción de una firma) | https://pandectasdigital.blogspot.com/2017/02/normas-generales-de-emision-de-facturas.html | 2027-03-24 |
| IMP-40, IMP-41 | Retención de ISLR a persona natural y sustraendo | https://tributos.ivecofi.net/informacion/legislacion/reglamentos/reglamento-parcial-islr-retenciones | 2027-01-31 |
| IMP-43 | Cada municipio decide sus retenciones | http://www.gacetaoficial.gob.ve/storage/2023/T028700043263-0-GOE_6.755-000.pdf | 2027-03-24 |
| Tasa, fecha valor 22-dic-2026 | Bs 948,4638 por USD (tercero que republica al BCV) | https://bcv.today/api/v1/history/2026-12-22.json | Se lee el día |
| Tasa, fecha valor 23-dic-2026 | Bs 948,9664 por USD (tercero que republica al BCV) | https://bcv.today/api/v1/history/2026-12-24.json | Se lee el día |
| Tasa, fecha valor 28-dic-2026 | Bs 949,2226 por USD, portada del BCV | https://www.bcv.org.ve/ | Se lee el día |

La cifra oficial de las tasas del 22 y del 23 está en
https://www.bcv.org.ve/estadisticas/tipo-cambio-de-referencia-smc.
