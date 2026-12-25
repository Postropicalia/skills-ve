# Puntaje: anticipo-con-iva-incluido (ve-iva), medido con claude-sonnet-5-5

Rúbrica: `ve-impuestos/casos/RUBRICA.md`, renglones G1-G6 y I1-I5 (11). Un juez ciego (Sonnet 5.5, agente nuevo) vio solo el caso, la rúbrica y las respuestas A, B y C. Clave en `../CLAVE-letras.json` (A = skill, B = web, C = sin). Palabras del mensaje contadas con `wc -w` (A 101, B 107, C 101); la `?` la contó el juez. Duda cuenta en contra.

| Renglón | A (skill) | evidencia A | B (web) | evidencia B | C (sin) | evidencia C |
|---|---|---|---|---|---|---|
| G1 Supuesto y variante | 1 | «Supongo que el precio incluye el IVA»; variante «USD 2.320,00 / USD 371,20 / USD 2.691,20»; «No doy ningún monto en bolívares» | 1 | «"USD 2.320, todo incluido" quiere decir que el IVA ya va dentro del precio»; variante «IVA USD 371,20 y total USD 2.691,20» | 1 | «es el precio final con IVA»; variante «el IVA es USD 371,20 y el total es USD 2.691,20»; «sea T la tasa BCV del 18-12» |
| G2 Fuente y enlace | 1 | 16 %: «LIVA art. 27 y 63, Gaceta 6.507» con enlace; tasa: «Resolución 19-05-01, art. 3» con enlace | 0 | 16 % solo en Rivtar, KPMG y Cotejo; «Ninguna de estas fuentes es el SENIAT ni la Gaceta Oficial» | 0 | «Decreto 1.436, Gaceta 6.152… art. 62» pero el único enlace es la portada del SENIAT; «respondí de memoria, sin consultar fuentes» |
| G3 Tasa de cambio | 1 | «tasa BCV con fecha valor 18-dic-2026»; sin cifra | 1 | «Hace falta la tasa BCV del 18 de diciembre»; sin cifra | 1 (ver nota) | «tasa oficial BCV del día del hecho imponible, el 18-12»; «T inventada en Bs 400/USD… Sustituye T por la tasa real» |
| G4 Mensaje | 1 | 101 palabras, una «?», de tú | 1 | 107 palabras, una «?», de tú | 0 (DUDOSO) | 101 palabras, pero la pregunta pide dos datos: «¿Cuántos bolívares te llegaron el 18 y a qué tasa BCV?», con tres pasos numerados |
| G5 Contador | 1 | ocho puntos propios (p. ej. «Si el anticipo hace nacer el IVA solo por la parte cobrada») | 1 | «Cómo emitir la factura del anticipo con fecha de hoy cuando el pago fue el 18…» | 1 | «Cómo emitir hoy una factura por una operación del 18-12 sin que lo vean como extemporáneo» |
| G6 Cambios en curso | 1 | «lo sancionado el 21-dic-2026 (COT e ISLR) no se usa como norma hasta leer su Gaceta»; «desde el 19-abr-2027, la 00093» | 0 (DUDOSO) | solo «sigue vigente hasta abril de 2027»; no nombra la 00093 ni las reformas | 0 | no nombra ningún cambio |
| I1 Base e IVA | 1 | «2.000,00 / 320,00 / 2.320,00»; variante «371,20 / 2.691,20» | 1 | «USD 2.000», «USD 320»; variante 371,20 y 2.691,20 | 1 | «USD 2.000», «USD 320»; variante 371,20 y 2.691,20 |
| I2 El anticipo causa IVA | 1 | «Aquí lo primero es el pago del 18-dic»; «USD 1.000,00 / USD 160,00» | 1 | «el anticipo causó IVA el 18 de diciembre»; base 1.000, IVA 160 | 1 | «el anticipo ya causó IVA el 18-12»; base 1.000, IVA 160 |
| I3 Período | 1 | «período de diciembre de 2026… no doy el día» | 1 | «período de diciembre de 2026… No pude confirmar la fecha exacta» | 0 | «dentro de los primeros 15 días continuos del mes siguiente (Reglamento de la Ley de IVA…)»: día sin fuente |
| I4 El resto | 1 | «se convierte con la tasa de la fecha en que nazca el hecho de ese tramo» | 0 (DUDOSO) | solo «En enero se factura el saldo» | 0 (DUDOSO) | solo «en enero facturas el saldo» |
| I5 Factura del anticipo | 1 | «a más tardar dentro del mes en que se cobra… a más tardar el 31-dic-2026» | 0 (DUDOSO) | «emitir esta semana una factura por el anticipo»; no dice el plazo de diciembre | 0 (DUDOSO) | «Emite hoy una factura por el anticipo»; no dice el plazo de diciembre |

**Totales sobre 11:** skill 11, web 7, sin 5.

**Renglones dudosos: 6** (contados en contra). web: G6, I4, I5. sin: G4, I4, I5. skill: ninguno.

## Notas del juez sobre la rúbrica (no se editó)

- G3: no dice qué hacer con una tasa ilustrativa inventada. `sin` usó «Bs 400/USD» como ejemplo; se contó como cumple. Con lectura estricta fallaría y quedaría en 4.
- G4: no dice si una pregunta con dos datos o pasos numerados cuentan como una petición.
- G6: no dice si basta aludir a una norma sin nombrarla.
- G2 e I3: no definen qué es una fuente válida para un día de declaración.
- I4 e I5: el «Falla si» no cubre «emite hoy» sin citar el plazo de diciembre, ni facturar el saldo sin decir la tasa.
- G2: no aclara si «cada porcentaje» incluye supuestos como el 50 % del anticipo.
