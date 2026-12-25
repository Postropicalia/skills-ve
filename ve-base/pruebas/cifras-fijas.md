# Copia fija para la prueba de vencidos.py

No es fuente de cifras: las vigentes están en [cifras.md](../cifras.md). Estas filas se copiaron el 24-dic-2026
de la muestra que dio origen a la suite, con dos dañadas a propósito (C-05 sin enlace y C-11 con la fecha al
revés) y una partida por una barra dentro de la celda (C-12).

| id | cifra | valor | fuente | comprobado | vence | confianza | valida |
|---|---|---|---|---|---|---|---|
| C-03 | IVA, alícuota general | 16 % | https://finanzasdigital.com/reforma-iva-elimina-recargo-pagos-divisas-criptoactivos/ | 2026-12-24 | 2027-01-31 | firma | contador |
| C-05 | IGTF, alícuota en divisas | 3 % | dicho por un tercero, sin enlace | 2026-12-24 | 2027-01-31 | pista | contador |
| C-08 | Norma de facturas | Providencia SNAT/2026/00093, Gaceta 43.484 | https://assets.kpmg.com/content/dam/kpmgsites/ve/pdf/2026/11/Nuevas%20normas%20para%20la%20emisi%C3%B3n%20de%20facturas%20y%20otros%20documentos%20fiscales.pdf.coredownload.inline.pdf | 2026-12-24 | 2027-04-19 | firma | contador |
| C-09 | Reforma tributaria en trámite | Cinco proyectos presentados el 9-dic-2026 | https://finanzasdigital.com/que-cambia-para-el-contribuyente-paquete-reformas-tributarias/ | 2026-12-24 | 2027-01-15 | firma | contador |
| C-11 | Pagos en comercios | Pago móvil 42 %, tarjetas 52 % | https://finanzasdigital.com/cavecom-e-reporta-expansion-del-ecosistema-de-pagos-digitales-en-venezuela/ | 24-12-2026 | 2027-03-31 | firma | nadie |
| C-12 | Retención de IVA | 75 % | 100 % sin requisitos | https://finanzasdigital.com/gaceta-oficial-43171-seniat-agentes-retencion-iva-2025/ | 2026-12-24 | 2027-01-31 | firma | contador |

Esta tabla no tiene las columnas de una cifra y vencidos.py la salta:

| estado | qué significa |
|---|---|
| VENCIDO | pasó la fecha de la columna vence |
