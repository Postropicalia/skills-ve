# Cómo contribuir

Gracias por querer mejorar la suite. Antes de abrir un cambio, lee el [aviso legal](AVISO.md) y el
[contrato común](ve-base/CONTRATO.md).

## Qué se acepta

- Corregir una cifra, una norma o una fecha, con su fuente. Cada cifra necesita una fuente oficial (Gaceta
  Oficial, organismo) o, si es solo una pista, dirá que lo es.
- Añadir un caso con nombres y montos inventados, marcado como tal.
- Mejorar un script o una prueba.

No se aceptan skills genéricos que servirían igual en cualquier país: la suite es venezolana por diseño.
No se aceptan textos copiados de leyes enteras, PDF de la Gaceta, libros con derechos ni de otros
proyectos. Cita un artículo con palabras propias o con una cita corta, y enlaza.

No incluyas datos de personas o empresas reales: ni RIF, ni cuentas, ni correos, ni nombres de clientes.

## Cambios en un skill

Cada skill lleva copias de lo que usa de `ve-base/` y de `ve-impuestos/`. Después de cambiar una fuente
compartida, copia otra vez:

```
python3 ve-base/scripts/copiar.py
```

Las pruebas fallan si una copia difiere de su fuente.

## Antes de abrir el cambio

```
python3 ve-base/scripts/comprobar.py
python3 ve-base/scripts/vencidos.py ve-base/cifras.md ve-*/normas.md
python3 -m unittest discover -s ve-base/pruebas
```

Los tres deben pasar. Si una cifra venció, vuelve a leer su fuente y cambia la fecha de comprobación; no
la dejes como cierta.

## Estilo

Español de Venezuela, tuteo en los textos que hablan al lector del skill, frases cortas, sin jerga sin
explicar. Los textos de cara al cliente de un caso van en un bloque aparte y tienen un límite de palabras.
