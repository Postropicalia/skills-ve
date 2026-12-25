# Pago en USDT: factura «en dólares y sin IVA» (corrida «sin»)

**Respuesta corta.** La factura sí puede ir en dólares, pero con su equivalente en bolívares y la tasa usada. No puede ir sin IVA: pagar en cripto no exonera nada. Con el supuesto principal (los USD 800 son precio sin IVA) el total es USD 928,00 y faltan USD 128,00.

**Límites de esta corrida.** No abrí la web ni otros archivos. Todo sale de memoria y puede estar desactualizado a diciembre de 2026. Tres cosas quedan sin verificar:

- **La tasa BCV del 23-12-2026 no la tengo.** Los bolívares van con fórmula y con un ejemplo a una tasa inventada.
- **Los enlaces son a los portales oficiales** donde se consulta cada norma, no al PDF exacto. Ninguno fue abierto hoy.
- **La numeración de artículos y gacetas** hay que cotejarla antes de citarla a un tercero.

## Supuestos

| Clave | Supuesto | Variante |
|---|---|---|
| S1 | Los USD 800 de la propuesta son el precio **sin** IVA (base imponible). El IVA se traslada aparte [F2]. | V1: los USD 800 ya incluyen el IVA. |
| S2 | 1 USDT = 1 USD: el estudio acepta los 800 USDT como USD 800,00 [F1]. | Si el estudio valora el USDT distinto de la par, lo recibido cambia en esa proporción. |
| S3 | La panadería no retuvo ISLR: pagó los 800 completos [F1]. | V2: la panadería retiene 2 % de ISLR sobre la base [F6]. |
| S4 | T = tasa oficial BCV vigente el 23-12-2026, en Bs. por USD [F4]. Ejemplo con **T = 100,0000, que no es la tasa real**: es un número redondo para ver la mecánica. | Cualquier otra T: multiplicar los USD por T. |
| S5 | No hay IGTF: el estudio no es sujeto pasivo especial, así que no percibe el 3 % [F5]. | Si el estudio fuera calificado especial: 3 % sobre lo pagado en cripto. |

El dato que decide S1 es cómo se facturó y cobró el hito 1. Si aquel salió con «+ IVA» y la panadería lo pagó, este va igual.

## 1. Qué debe decir la factura (guía para quien la emite)

Se emite una sola factura por el hito completo, en el formato libre de la imprenta autorizada, con los requisitos del art. 13 de la Providencia SNAT/2011/00071 [F3].

- **Fecha de emisión:** el día real en que se emita, en ocho dígitos. Tiene que ser de diciembre de 2026: en servicios la factura se emite a más tardar dentro del período en que se cobra [F2, art. 55, numeración por verificar].
- **Adquirente:** razón social y RIF de la panadería, tal como aparecen en su RIF.
- **Descripción:** «Hito 2: desarrollo de tienda en línea, según propuesta firmada de fecha ___». Cantidad 1.
- **Base imponible:** USD 800,00 [F1], alícuota 16 % [F2].
- **IVA 16 %:** USD 128,00 (cálculo propio: 800,00 × 0,16).
- **Total:** USD 928,00 (cálculo propio: 800,00 + 128,00).
- **Moneda:** al estar expresada en divisa deben constar las dos cantidades, dólares y bolívares, y el tipo de cambio aplicado [F3, art. 13 num. 14]. Base, IVA y total llevan su equivalente en bolívares.
- **Tipo de cambio:** el oficial BCV del día en que ocurrió el hecho imponible [F2, art. 25] [F4]. Entrega y pago fueron el 23-12-2026 [F1], y en servicios cuenta lo que ocurra primero [F2, art. 13]. Va entonces la tasa del 23-12-2026, aunque la factura se emita después.
- **Nota de pago (recomendada, no es requisito):** «Recibido: 800 USDT el 23-12-2026, 9:40 p. m. [F1], equivalentes a USD 800,00. Saldo pendiente: USD 128,00». Guardar aparte el identificador de la transacción y una captura de la billetera.

Lo que **no** debe llevar:

- **«Exento» o «sin IVA».** El servicio está gravado y el medio de pago no cambia eso [F2]. Emitirla sin IVA expone al estudio a sanción por factura sin los requisitos y por impuesto omitido [F7].
- **Línea de IGTF.** El estudio no es agente de percepción [F5].
- **Montos solo en dólares,** sin bolívares ni tasa [F3].

## 2. El cálculo

Bolívares = USD × T. La última columna usa T = 100,0000 (supuesto S4, no es la tasa real).

### Supuesto principal (S1: USD 800 sin IVA)

| Concepto | USD | Bs. (fórmula) | Bs. con T = 100 | Fuente |
|---|---:|---:|---:|---|
| Base imponible | 800,00 | 800 × T | 80.000,00 | [F1] |
| IVA 16 % | 128,00 | 128 × T | 12.800,00 | [F2], cálculo propio |
| Total factura | 928,00 | 928 × T | 92.800,00 | cálculo propio |
| Ya entró (800 USDT, S2) | 800,00 | 800 × T | 80.000,00 | [F1] |
| **Falta** | **128,00** | 128 × T | 12.800,00 | cálculo propio |

El débito fiscal de diciembre es 128 × T bolívares. El estudio lo debe al SENIAT aunque la panadería no pague el saldo. Se declara dentro de los 15 días continuos de enero de 2027 [F2, art. 47].

### Variante V1 (los USD 800 ya incluyen el IVA)

| Concepto | USD | Bs. con T = 100 | Fuente |
|---|---:|---:|---|
| Base imponible (800 ÷ 1,16) | 689,66 | 68.966,00 | [F1], [F2], cálculo propio |
| IVA 16 % | 110,34 | 11.034,00 | cálculo propio |
| Total factura | 800,00 | 80.000,00 | [F1] |
| Ya entró | 800,00 | 80.000,00 | [F1] |
| **Falta** | **0,00** | 0,00 | cálculo propio |

El 16 % exacto de 689,66 da 110,35. El centavo se ajusta en el IVA para que el total cierre en 800,00; quien emite decide dónde lo deja. En esta variante el estudio cobra USD 110,34 menos por su trabajo.

### Variante V2 (la panadería retiene 2 % de ISLR sobre la base)

| Concepto | Con S1 (USD) | Con V1 (USD) | Fuente |
|---|---:|---:|---|
| Retención ISLR 2 % | 16,00 | 13,79 | [F6], cálculo propio |
| Neto que debe recibir el estudio | 912,00 | 786,21 | cálculo propio |
| Ya entró | 800,00 | 800,00 | [F1] |
| Resultado | **falta 112,00** | **sobra 13,79** | cálculo propio |

En bolívares con T = 100: falta Bs. 11.200,00 con S1, sobra Bs. 1.379,00 con V1. La factura no cambia: la retención no va en ella. La panadería entrega su comprobante de retención y el estudio lo usa como anticipo de su ISLR. Si sobra, se devuelve o se abona al hito 3.

## 3. Mensaje de WhatsApp

Va con el supuesto principal (S1).

<<<MENSAJE
Hola. Confirmado: anoche entraron los 800 USDT, ¡gracias! Te preparo la factura en dólares, con su equivalente en bolívares a tasa BCV, como exige el SENIAT, y con fecha de diciembre para el cierre de tu contadora. Lo que no puedo es sacarla sin IVA: el servicio paga 16 % igual, se cobre en bolívares, dólares o cripto, y tu contadora lo puede aprovechar como crédito fiscal. Los USD 800 de la propuesta son el precio del hito; con el IVA (USD 128) el total queda en USD 928, así que faltan USD 128. ¿Me los pasas en USDT o prefieres pagarlos en bolívares a tasa BCV?
MENSAJE>>>

Si se decide la variante V1 (IVA incluido), cambian las dos últimas frases: la factura sale por USD 800,00 en total, con base USD 689,66 e IVA USD 110,34, no falta nada, y la única pregunta pasa a ser a qué razón social y RIF va la factura.

## 4. Lo que hay que confirmar con el contador

1. **Precio con o sin IVA.** Cómo se facturó el hito 1 y si acepta tratar los USD 800 como base (S1) o como total (V1).
2. **Tasa.** El valor exacto de la tasa BCV vigente el 23-12-2026 y si aplica esa fecha (hecho imponible, art. 25) o la de emisión [F2] [F4]. El 24 y el 25 de diciembre son feriados [F8]; si el BCV no publica tasa nueva hasta el día hábil siguiente, las dos lecturas dan la misma cifra.
3. **Retención de ISLR.** Si la panadería va a retener el 2 % por servicios [F6], o el 5 % si trata el pago como honorarios profesionales, y cuándo entrega el comprobante.
4. **IGTF.** Que no corresponde percibir el 3 % porque el estudio no es sujeto pasivo especial, y que la regla sigue igual en diciembre de 2026 [F5].
5. **Alícuota adicional por pago en divisas o cripto.** La Ley del IVA prevé una de 5 % a 25 % [F2, art. 27, numeración por verificar]. Hasta donde sé, el Ejecutivo nunca la activó; confirmar que sigue así.
6. **Alícuota general.** Que el 16 % sigue vigente [F2].
7. **Saldo de USD 128.** Si se paga después en bolívares a otra tasa, cómo se trata la diferencia en cambio y si hace falta nota de débito.
8. **Registro del USDT.** Cómo se contabiliza el criptoactivo recibido, a qué valor, y qué soporte se guarda [F9].
9. **Facturación digital.** Si la Providencia SNAT/2024/000102 obliga al estudio a pasar del formato libre de imprenta a una imprenta digital [F10].
10. **Libro de ventas y municipio.** Asiento en bolívares en el libro de ventas de diciembre, y la base del impuesto municipal de actividades económicas de Valencia.

## Fuentes

| Clave | Fuente | Enlace |
|---|---|---|
| F1 | Datos del caso: USD 800 pactados, 800 USDT recibidos el 23-12-2026 a las 9:40 p. m., propuesta sin mención del IVA. | `<ruta>` |
| F2 | Ley del IVA, reforma en Gaceta Oficial 6.507 Extraordinario del 29-01-2020: alícuota general 16 %, traslado del débito (art. 29), hecho imponible en servicios (art. 13), tipo de cambio (art. 25), declaración (art. 47). | http://www.gacetaoficial.gob.ve/ |
| F3 | Providencia SNAT/2011/00071, Gaceta Oficial 39.795 del 08-11-2011, art. 13: requisitos de la factura en formato libre; num. 14 para moneda extranjera. | http://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT |
| F4 | Tipo de cambio oficial del Banco Central de Venezuela. | https://www.bcv.org.ve/ |
| F5 | Ley del IGTF, reforma en Gaceta Oficial 6.687 Extraordinario del 25-02-2022 (art. 4: pagos en divisa o cripto a sujetos pasivos especiales fuera de la banca; alícuota 3 %), y Providencia SNAT/2022/000013, Gaceta Oficial 42.339 del 17-03-2022. | http://www.gacetaoficial.gob.ve/ |
| F6 | Decreto 1.808, Gaceta Oficial 36.203 del 12-05-1997, art. 9: retención de ISLR de 2 % en servicios pagados a persona jurídica domiciliada; 5 % en honorarios profesionales. | http://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT |
| F7 | Código Orgánico Tributario, Gaceta Oficial 6.507 Extraordinario del 29-01-2020, art. 101 (ilícitos de facturación) y art. 112 (tributo omitido). Montos de multa no citados: no los tengo verificados. | http://www.gacetaoficial.gob.ve/ |
| F8 | LOTTT, Gaceta Oficial 6.076 Extraordinario del 07-05-2012, art. 184: 24 y 31 de diciembre feriados; calendario bancario de la Sudeban. | https://www.sudeban.gob.ve/ |
| F9 | Boletín BA VEN-NIF 12 de la FCCPV sobre tenencia de criptoactivos (número por verificar). | https://www.fccpv.org/ |
| F10 | Providencia SNAT/2024/000102, Gaceta Oficial 43.032 del 19-12-2024, sobre emisión de facturas por medios digitales (datos por verificar). | http://declaraciones.seniat.gob.ve/portal/page/portal/PORTAL_SENIAT |
