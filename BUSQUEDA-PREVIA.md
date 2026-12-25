# Qué existía antes de construir (leído el 24-dic-2026)

| Candidato | Qué es | Decisión | Razón |
|---|---|---|---|
| [Eaxy Contador VE](https://www.agensi.io/skills/eaxy-contador-ve-venezuelan-invoices-to-excel-in-usd) | Skill en venta (USD 12, sin instalaciones al leerlo) que pasa facturas en PDF o foto a Excel con la tasa del BCV de cada fecha | Descartar | Extrae datos de facturas; no trae normas, IGTF ni retenciones. No se compró ni se instaló |
| [abixaiprin/tasas-ve-mcp](https://github.com/abixaiprin/tasas-ve-mcp) | Servidor de tasas (BCV, bancos, P2P), MIT | Descartar como dependencia | Devuelve la hora de la consulta y no la fecha valor: el 24-dic daría como «de hoy» la tasa del lunes 28 |
| [bcv.today](https://bcv.today/) | Tercero que republica al BCV, con fecha valor e histórico por fecha (Apache-2.0; datos CC BY 4.0) | Adoptar por HTTP, sin instalar | `tasa_bcv.py` lo usa solo para fechas que la portada del BCV ya no muestra, y lo dice en la salida |
| pyBCV, pyDolarVenezuela, bcv-api, bcv-divisas | Lectores de la portada del BCV | Descartar | Sin mantenimiento desde 2024 o antes, o con licencia GPL |
| [Dansware03/dansware-skills](https://github.com/Dansware03/dansware-skills) (`facturacion-fiscal-ve`) | Un skill para programar sistemas de facturación | Descartar | Sin licencia; apunta a programadores, no a casos |
| [Cumplida/skills-fiscales-mx](https://github.com/Cumplida/skills-fiscales-mx) | Cuatro skills de ley fiscal mexicana, MIT | Adoptar la forma | Norma vigente a la fecha del hecho, citas verificadas, casos con «debe» y «no debe» |
| [wondelai/skills](https://github.com/wondelai/skills) | 67 skills de método por dominio, MIT | Adoptar la forma | Carpetas planas, colecciones, descripción que enruta, evaluación con y sin skill |

No se halló ningún skill, servidor ni asistente de contador venezolano (IVA, IGTF, retenciones) en GitHub,
skills.sh ni agensi.io. Por eso el contenido se construyó.

El lector de la tasa se construyó con la biblioteca estándar de Python (unas cien líneas) porque ninguna
opción daba la fecha valor desde la fuente primaria sin instalar dependencias.

No se pudo abrir: los términos de agensi.io y el contenido de pago de Eaxy; pydolarve.org; dos repositorios
mexicanos por el límite de la API de GitHub sin sesión.
