# Cifras comunes de Venezuela

Cifras y reglas que usa más de un dominio. Las de un solo dominio viven en su `normas.md`. Cada fila dice qué
fuente se abrió y se leyó, cuándo, y hasta cuándo se puede usar sin volver a leerla (`vence`).

`confianza`: `gaceta` (el texto de la Gaceta Oficial, en su sitio o escaneado), `organismo` (BCV, SENIAT,
alcaldía), `firma` (boletín de una firma o transcripción de la norma por un tercero) o `pista` (prensa o un
tercero sin la norma a la vista; no sostiene un cálculo).

La Gaceta Oficial solo responde por `http`. Si un enlace no abre, la fila se trata como vencida.

| id | cifra | valor | fuente | comprobado | vence | confianza | valida |
|---|---|---|---|---|---|---|---|
| C-01 | Unidad tributaria (UT) | Bs 43,00 desde el 2-jun-2025 (Providencia SNAT/2025/000048; el número sin comprobar, el texto escaneado no lo muestra). El proyecto de reforma del Código Orgánico Tributario la ataría al tipo de cambio oficial: ver C-07 | [Gaceta 43.140](http://www.gacetaoficial.gob.ve/storage/2025/T028700054376-0-GO_43.140-000.pdf) | 2026-12-25 | 2026-12-31 | gaceta | contador |
| C-02 | Quién es sujeto pasivo especial | Quien el SENIAT calificó **y notificó** de forma expresa. Los calificados antes del 1-nov-2026 conservan la condición. Providencia SNAT/2026/00099, artículos 1 y 16, vigente desde el 1-nov-2026 | [Gaceta 43.485](http://www.gacetaoficial.gob.ve/storage/2026/43485-2026-10-22-ORDINARIA.pdf) | 2026-12-24 | 2027-03-24 | gaceta | contador |
| C-03 | Pactar y pagar en divisas | Se puede pactar en moneda extranjera; el pago se hace en esa moneda o en bolívares al tipo de cambio de la fecha del pago. Convenio Cambiario N.º 1, artículo 8 | [Gaceta 6.405 extraordinaria](http://www.gacetaoficial.gob.ve/storage/2018/T028700025941-0-6.405_07-09-2018-000.pdf) | 2026-12-24 | 2027-03-24 | gaceta | abogado |
| C-04 | Pago de una obligación en moneda extranjera | Salvo pacto especial, se paga entregando el equivalente en bolívares al tipo de cambio de la fecha de pago. Ley del BCV, artículo 128 | [Ley del BCV, en su sitio](https://www.bcv.org.ve/system/files/documentos_juridicos/ley_del_banco_central_de_venezuela_2015.pdf) | 2026-12-24 | 2027-03-24 | organismo | abogado |
| C-05 | Cómo publica el BCV la tasa | Cada día hábil, hacia las 5 p. m., publica la tasa con **fecha valor** del día hábil bancario siguiente. Resolución 19-05-01, artículo 3 | [Resolución 19-05-01, en el sitio del BCV](https://www.bcv.org.ve/system/files/documentos_juridicos/resolucion_19-05-01_del_2-5-2019.pdf) | 2026-12-24 | 2027-03-24 | organismo | nadie |
| C-06 | Días no hábiles bancarios cercanos | Diciembre de 2026: 14, 24, 25 y 31. Enero de 2027: el 1; los lunes 11 y 18 los nombra la prensa y el calendario oficial de 2027 no se halló | [Calendario bancario 2026 del BCV](https://www.bcv.org.ve/sites/default/files/documentos_de_articulos/bcv_calendario_2026.pdf) | 2026-12-24 | 2027-01-08 | organismo | nadie |
| C-07 | Reformas tributarias de diciembre de 2026 | El 21-dic-2026 la Asamblea Nacional sancionó las reformas del Código Orgánico Tributario y de la Ley de ISLR, y una ley de remisión y amnistía. **Sin comprobar en la Gaceta:** al 25-dic el buscador de la Gaceta no lista ninguna gaceta después del 30-nov-2026, así que no se pudo confirmar si ya estaban publicadas. Las del IVA y de juegos de envite o azar quedaron en primera discusión. Ninguna toca el IGTF. No se usan como norma hasta leer su Gaceta | [La Patilla, 21-dic-2026](https://lapatilla.com/2026/12/21/an-chavista-aprobo-en-segunda-discusion-la-reforma-del-codigo-organico-tributario/); [buscador de la Gaceta Oficial](http://www.gacetaoficial.gob.ve/gacetas/filtro-avanzado?fecha_desde=2026-11-25&fecha_hasta=2026-12-24) | 2026-12-25 | 2026-12-31 | pista | contador |

## Cifras que no se guardan

- **Tasa oficial del BCV.** Cambia cada día hábil. Se lee con `python3 scripts/tasa_bcv.py --fecha AAAA-MM-DD`
  o en https://www.bcv.org.ve/, y se escribe con su fecha valor y la hora de lectura (regla 4 del contrato).
- **Tasa del mercado paralelo.** No es oficial y ningún skill la usa para calcular.

## Sin comprobar

No se usan como cifra. Se nombran como pregunta.

- Qué documento prueba que alguien es sujeto pasivo especial ante un tercero. La Providencia 00099 habla de
  calificación y notificación; no se leyó si el portal fiscal permite consultarlo. Hay revocatorias de oficio
  notificadas por correo electrónico, según un boletín de Forvis Mazars de julio de 2026.
- Cuántos sujetos pasivos especiales quedan. La cifra «de 135.000 a 22.000» la dijo el superintendente a la
  prensa el 8-dic-2026; no hay fuente oficial.
- El calendario bancario de 2027.
