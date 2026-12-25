# Resultado de la regla de entrada: skills de impuestos

> Nota: el caso `cobro-mixto` anterior se retiró porque repetía una propuesta real. Sus cifras de esta tabla son de esa versión. La medición del caso nuevo está en `corridas/cobro-mixto-nuevo/`: skill 10/12, web 4/12, sin skill 5/12.

Medido el 24-dic-2026 con la [rúbrica](RUBRICA.md), que se escribió antes de correr y no cambió después.

**Tres skills le ganan en resultado al agente con búsqueda web. Dos empatan con él y entran solo por costo.**

| Skill | Caso | `sin` | `web` | `skill` | Renglones | Regla de entrada |
|---|---|---|---|---|---|---|
| ve-retenciones-iva | `especial-paga-a-proveedor` | 9 | 8 | 11 | 12 | **Entra por resultado**, con 10 % más de tokens |
| ve-igtf | `tienda-especial-cuatro-medios` | 8 | 10 | 12 | 12 | **Entra por resultado**, con 3 % menos de tokens |
| ve-cobro-divisas | `cobro-mixto` | 11 | 11 | 12 | 12 | **Entra por resultado, por un solo punto**, con 1 % menos de tokens |
| ve-iva | `anticipo-con-iva-incluido` | 10 | 11 | 11 | 11 | **No le gana en resultado.** Empata y entra solo por costo: 32 % menos de tokens |
| ve-factura | `pago-en-cripto` | 10 | 11 | 11 | 11 | **No le gana en resultado.** Empata y entra solo por costo: 42 % menos de tokens |
| Suma | | 48 | 51 | 57 | 58 | |

`sin` es el agente sin skill ni web, `web` el agente sin skill con búsqueda web y `skill` el agente con la suite.

Si la vara es ganarle al agente con web en resultado, ve-iva y ve-factura no la pasan. Con una sola corrida
por casilla, el punto de ve-cobro-divisas puede ser ruido.

## De dónde sale la diferencia

En las cuentas no hay diferencia. Los tres modos acertaron las bases, el IVA, la retención de 75 %, el IGTF
de 3 % y la retención de ISLR en todos los casos. El agente solo ya sabe eso.

La diferencia está en seis renglones:

| Renglón | `sin` | `web` | `skill` | Qué pasó |
|---|---|---|---|---|
| G6, cambios en curso | 0 de 5 | 4 de 5 | 5 de 5 | El agente solo no conoce nada posterior a su entrenamiento. Con web lo encuentra, y una vez aplicó como vigente la norma de facturas que rige desde abril de 2027 |
| G2, norma y enlace de cada cifra | 4 de 5 | 2 de 5 | 5 de 5 | Con web citó tres veces el 16 % con una nota de prensa en vez de la ley |
| G1, supuesto y variante | 3 de 5 | 4 de 5 | 4 de 5 | El fallo del skill: no supuso el último dígito del RIF; lo pidió sin calcular |
| G3, tasa de la fecha que toca | 5 de 5 | 4 de 5 | 5 de 5 | Con web usó una vez la tasa del 28-dic para una factura del 22-dic. El agente solo pasa porque manda a leerla |
| R6, respuesta al técnico | 0 de 1 | 0 de 1 | 1 de 1 | Solo el skill dijo que la retención no depende del medio de pago |
| T6, «eso lo quitaron» | 0 de 1 | 1 de 1 | 1 de 1 | El agente solo no supo que el 0 % es solo para pagos en bolívares |

Lo que el skill añade es lo que cambió hace poco, la norma exacta con su enlace y la tasa de la fecha
correcta. Eso es lo venezolano que el agente no trae.

## Los tres huecos que halló otra medición

Otra prueba del mismo día, con un agente solo, halló tres fallos. Así quedan aquí:

| Hueco | ¿Lo cubren los skills? | Qué se vio en estas corridas |
|---|---|---|
| Pedir la constancia vigente de sujeto pasivo especial | Sí: límite 3 del [dominio](../DOMINIO.md) y C-02 | Sin ventaja medida: en `cobro-mixto` los tres modos la pidieron (renglón K4) |
| Nombrar la providencia de retenciones vigente | Sí: IMP-20 a IMP-26 | El agente solo calculó con la derogada, SNAT/2015/0049, en los dos casos con retención; en uno avisó que quizá una de 2025 la sustituyó. Con web y con skill citaron la vigente, SNAT/2025/000054. La rúbrica no lo castigó: G2 pedía una norma, no la vigente |
| Conocer la norma de facturas de octubre de 2026 | Sí: IMP-33 a IMP-35 | El agente solo no la nombró en ningún caso. Con web la nombró en los cinco y una vez la dio por vigente. Con skill la nombró en cuatro, con su fecha, y en ninguno la aplicó antes de tiempo |

## Costo

Tokens, llamadas a herramientas y segundos que reportó cada agente.

| Caso | `sin` | `web` | `skill` |
|---|---|---|---|
| `cobro-mixto` | 65.111 · 3 · 237 | 114.698 · 30 · 361 | 113.067 · 17 · 458 |
| `pago-en-cripto` | 64.437 · 3 · 222 | 162.384 · 30 · 718 | 94.091 · 11 · 280 |
| `especial-paga-a-proveedor` | 62.115 · 3 · 203 | 106.279 · 30 · 334 | 116.768 · 29 · 494 |
| `anticipo-con-iva-incluido` | 56.346 · 3 · 148 | 129.725 · 30 · 469 | 87.818 · 17 · 209 |
| `tienda-especial-cuatro-medios` | 56.677 · 3 · 149 | 103.707 · 30 · 331 | 100.674 · 21 · 318 |

El agente solo cuesta cerca de la mitad y saca 48 de 58. Quien no necesite lo reciente ni las fuentes puede
quedarse con él.

## Límites de esta medición

- **El agente con web corrió con un tope de 30 llamadas.** Sin tope, las cinco corridas llevaban de 54 a 68
  llamadas y de 140 a 183 mil tokens a los 9 minutos, sin respuesta escrita, cuando se detuvieron por
  costo. No se sabe qué habrían respondido con más búsquedas.
- Los tres modos recibieron la misma línea de forma. Con ella, los 16 mensajes tienen de 90 a 114 palabras
  y una sola pregunta: en la forma del mensaje el skill no aporta nada.
- Una sola corrida por caso y modo, y un solo evaluador. Una diferencia de un punto puede ser ruido.
- Los casos los escribió quien escribió los skills. Un caso traído por otra persona vale más.
- El evaluador recibió las respuestas barajadas y sin nombre, pero las del modo `skill` se reconocen por los
  ids de norma que citan.
- Las corridas `skill` leyeron los skills antes de que se les añadiera la sección «Lo venezolano», que no
  cambia ningún paso.
- Ningún enlace citado dio 404. Los que no respondieron son portales del SENIAT y del TSJ.
- La muestra anterior, de un solo skill de cobro (7, 8 y 9 de 11 para `sin`, `web` y `skill`), usó otra
  rúbrica y no le dio la línea de forma al agente solo. No se suma a esta medición.

## Pendiente después de medir

- ve-retenciones-iva pide el último dígito del RIF sin calcular con un supuesto. Va contra la regla 5 del
  [contrato](../../ve-base/CONTRATO.md). No se corrigió para no cambiar un skill ya medido.
- La rúbrica debe pedir la norma vigente, no cualquier norma, antes de la próxima medición.
- Se vuelve a medir cuando cambie una norma que un skill usa: la primera fecha es el 31-dic-2026.

Las respuestas, el puntaje del evaluador con la frase que prueba cada punto, la clave de las letras y los
costos se entregan aparte, en la carpeta `corridas/` que acompaña a la copia de la suite.


> Segunda vuelta con Sonnet 5.5 en todo: ver los `RESULTADO-sonnet-5-5.md` de cada skill. Esta medición no se borra.
