# Registro de cambios

## 1.0.0

Primera versión pública de la suite.

- La suite está en la raíz del repositorio, con `.claude-plugin/marketplace.json`.
- Dos colecciones: `ve-administracion` (IVA, retenciones de IVA, IGTF, factura) y `ve-ventas` (cotización en
  dos monedas, cobro de divisas).
- Cada skill es autocontenido: lleva copias reales de lo que usa de `ve-base/` y `ve-impuestos/`, con
  `ve-base/scripts/copiar.py` y una prueba que falla si una copia difiere de su fuente.
- Cada respuesta de un skill termina con la línea corta del aviso legal (ver `AVISO.md`).
- Licencia MIT. Excepción: `ve-base/pruebas/portada-bcv-2026-12-24.html`, ajeno a la licencia (ver `AVISO.md`).
- Caso de cobro mixto de `ve-cobro-divisas` reescrito con otros montos y otro tipo de empresa, y medido de nuevo.
- Corridas de medición guardadas en `corridas/`, sin datos de clientes ni rutas de la máquina.
