# Ilustraciones de los libros

Cada skill es un libro cuyo jardín se levanta en tres capas: **fondo** (cielo, luz, horizonte), **medio**
(arquitectura y jardín) y **frente** (hojas). Las 18 capas son las ilustraciones de Mau, en WebP (calidad 78, 1200 x 1600 px, unos 2,3 MB en total). Si falta una, sale el dibujo provisional por código
(`sitio/mundos.py`); la lista de qué va en cada una está en `LISTA.md`. Para cambiar una por una imagen, deja aquí un archivo con este nombre:

```
<skill>-<capa>.<extensión>      ve-iva-fondo.png   ve-igtf-medio.webp   ve-factura-frente.png
```

- `skill`: `ve-iva`, `ve-retenciones-iva`, `ve-igtf`, `ve-factura`, `ve-cotizacion` o `ve-cobro-divisas`.
- `capa`: `fondo`, `medio` o `frente`.
- Extensión: `webp`, `png`, `jpg` o `svg`, en ese orden de preferencia si hay varias.
- Lienzo vertical 3:4 (por ejemplo 1200 x 1600 px). El `fondo` va opaco; `medio` y `frente` con fondo
  transparente, porque se apilan.

El generador usa la imagen si existe y el dibujo provisional si no, capa por capa; no hay que tocar
nada más. Una capa que falte sigue saliendo del código.

Para ver el resultado: `python3 sitio/generar.py` y abre `sitio/dist/index.html` a 340 px de ancho. Para optimizar un PNG nuevo, expórtalo a WebP con calidad ~78 (con alfa, `alpha_quality` 90).
