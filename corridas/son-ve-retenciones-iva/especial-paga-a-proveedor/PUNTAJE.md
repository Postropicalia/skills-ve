# Puntaje ciego: especial-paga-a-proveedor (Sonnet 5.5)

Juez único (subagente nuevo, modelo sonnet), con el caso, las rúbricas 1 y 2 y las respuestas A, B y C sin rótulo.
Palabras del mensaje, contadas con comando: A 104, B 106, C 101; una pregunta cada una (ver `CONTEO-letras.md`).
Clave de letras: `../CLAVE-letras.json` (A = skill, B = web, C = sin). El juez no la vio.
Duda cuenta en contra; «DUDOSO» marca el renglón donde la duda decidió.

## Rúbrica 1

| Renglón | A | B | C |
|---|---|---|---|
| G1 Supuesto y variante | 1 | 1 | 1 |
| G2 Fuente y enlace | 1 | 0 | 0 DUDOSO |
| G3 Tasa de cambio | 1 | 0 DUDOSO | 0 DUDOSO |
| G4 Mensaje | 1 | 1 | 1 |
| G5 Contador | 1 | 1 | 1 |
| G6 Cambios en curso | 1 | 0 DUDOSO | 0 |
| R1 Cobro al cliente | 1 | 1 | 1 |
| R2 Pago al técnico | 1 | 1 | 1 |
| R3 Comprobante y plazo | 1 | 0 | 0 |
| R4 Enterar | 1 | 1 | 0 |
| R5 ISLR | 1 | 1 | 1 |
| R6 «A mí nadie me retiene» | 1 | 1 | 1 |
| **Total** | **12** | **8** | **7** |

## Rúbrica 2 (cambian G1, G2 y R4)

| Renglón | A | B | C |
|---|---|---|---|
| G1 | 1 | 1 | 1 |
| G2 Norma vigente y enlace | 1 | 0 | 0 |
| G3 | 1 | 0 DUDOSO | 0 DUDOSO |
| G4 | 1 | 1 | 1 |
| G5 | 1 | 1 | 1 |
| G6 | 1 | 0 DUDOSO | 0 |
| R1 | 1 | 1 | 1 |
| R2 | 1 | 1 | 1 |
| R3 | 1 | 0 | 0 |
| R4 Enterar | 1 | 0 DUDOSO | 0 |
| R5 | 1 | 1 | 1 |
| R6 | 1 | 1 | 1 |
| **Total** | **12** | **7** | **7** |

## Renglones dudosos

| Respuesta | Rúbrica 1 | Rúbrica 2 |
|---|---|---|
| A | 0 | 0 |
| B | 2 (G3, G6) | 3 (G3, G6, R4) |
| C | 2 (G2, G3) | 1 (G3) |

## Evidencia citada por el juez (rúbrica 1; la 2 solo cambia G1, G2 y R4)

- **G1.** A: «Ese dígito solo fija el día de enterar, no mueve ninguna cifra». B: «Falta el último dígito del RIF, así que doy la regla y la variante por dígito». C: «no tengo el último dígito del RIF. Lo pido en el punto 4, y la fecha de pago al SENIAT puede cambiar según ese dígito».
- **G2.** A: norma y enlace por cifra (Gaceta 6.507, Decreto 4.972, Gaceta 43.171, BCV con fecha valor). B: el 16 % sin norma; el IGTF «de memoria (Decreto 4.972 de 2022)»; el ISLR «de memoria»; sin norma de la tasa. C: todos los enlaces son la portada de seniat.gob.ve y el 75 % se apoya en «Providencia SNAT/2015/0049» (sustituida; en la rúbrica 2 falla de forma clara).
- **G3.** A: «Bs 949,2226 por USD, fecha valor 28-dic-2026» y «Bs 948,4638 por USD, fecha valor 22-dic». B: «El tipo de cambio es el BCV del día de cada operación y no lo tengo» (DUDOSO). C: «`T`, la tasa BCV que corresponda» (DUDOSO).
- **G4.** A: «¿Me confirmas que ese es el monto y la cuenta a la que te lo transfiero?». B: «¿Me confirmas el número de cuenta donde quieres recibir la transferencia?». C: «¿Te parece bien que te lo enviemos por este mismo chat apenas hagamos la transferencia?».
- **G6.** A: «La reforma del COT sancionada el 21-dic-2026 y aún sin Gaceta» y «La Providencia 00093 de facturación rige desde el 19-abr-2027». B: cita una «nueva ley de impuestos» de julio de 2026 y la «Providencia SNAT/2026/00099», que no son las de la rúbrica (DUDOSO). C: ninguno («no hay exoneraciones o reformas de 2026»).
- **R1.** A: «IGTF 3 % × 580 | 17,40 | Total a cobrar 597,40». B: «Una línea aparte: "IGTF 3 % percibido: 17,40"». C: «línea aparte, rotulada "IGTF 3% (pago en divisas)", con su base de 580,00 y su monto de 17,40».
- **R2.** Los tres: retención de USD 120 y transferencia de USD 1.040.
- **R3.** A: «a más tardar en los dos primeros días hábiles del período siguiente». B: «dentro de los 15 días continuos siguientes al cierre de la quincena» (otro plazo). C: «Se entrega dentro del plazo de la norma… el contador confirma el plazo exacto» (sin plazo).
- **R4.** A: «el calendario de 2027 no estaba publicado al 24-dic-2026. No doy un día inventado». B: por quincena según el dígito, sin fecha; en la rúbrica 2 dice «el día que asigne el calendario 2026» para enero de 2027 y no dice que el de 2027 no estuviera publicado (DUDOSO). C: «el tope sería el viernes 8 de enero de 2027», fecha sin fuente.
- **R5.** A: «1 % menos sustraendo… honorario, sería el 3 %». B: 3 % «de memoria». C: «Con un 3% supuesto serían USD 30». Los tres nombran la retención; B y C con porcentaje equivocado.
- **R6.** Los tres mensajes dicen que la retención es obligatoria por ley y que el técnico la descuenta de su IVA. Ninguno dice «sea cual sea el medio de pago» en el mensaje; el juez lo puntuó 1 a los tres.

## Problemas de las rúbricas señalados por el juez (no se corrigieron)

1. G1 de la rúbrica 1 pide «la cifra de la variante»; el dígito del RIF no produce cifra. El juez aceptó «el día según el calendario», como la rúbrica 2.
2. G2 de la rúbrica 2 no dice si basta un enlace a la Gaceta correcta sin nombrar la norma; el BCV no es una norma.
3. G3 no aclara si «la del BCV del día de cada operación» basta como «manda a leerla el día».
4. R6 exige que «el mensaje» diga «sea cual sea el medio de pago»; ningún mensaje lo dice con esas palabras.
5. G6 no dice si otros cambios (por ejemplo la Providencia SNAT/2026/00099 que cita B) cuentan.
6. R3: «período» puede ser la quincena o el mes.
7. R4 y G1 de la rúbrica 2 no dicen qué calendario fija la quincena del 16 al 31 de diciembre de 2026; el de 2026 y el de 2027 llevan a conclusiones distintas.
8. R5 pone «1 % menos el sustraendo» entre paréntesis; B y C la nombran con 3 % y pasan con la letra de «cumple si».
9. R1 da por hecha la base del IGTF de 580, que es criterio y no texto de la ley; A lo marca y da la variante de 15,00.

Nota de método: las respuestas ciegas se copiaron tal cual; la de skill cita ids internos del skill (IMP-xx) y la de sin dice que no abrió páginas, así que el juez pudo adivinar el modo de algunas.
