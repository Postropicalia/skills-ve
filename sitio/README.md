# Sitio de skills.postropicalia.com

Sitio estático que se genera desde la suite. Ningún número se escribe a mano: salen de los `SKILL.md`,
`normas.md`, `cifras.md`, los `casos/RESULTADO*.md`, `corridas/cobro-mixto-nuevo/PUNTAJE.md` (la medición
de cobro en divisas) y la tabla de colecciones del `README.md` (el modelo de cada medición). Si el número del
README y el del resultado difieren, o un archivo cambia de forma, la construcción falla y dice cuál.

```
python3 sitio/generar.py                    # escribe sitio/dist/
python3 sitio/generar.py --hoy 2027-01-01   # como se vería en esa fecha: las filas vencidas salen vencidas
python3 -m unittest discover -s sitio/pruebas
```

Páginas: portada por cargo, una ficha por skill, `normas/` (las filas con su vencimiento y el registro de
cambios), `como-medimos/` y `aviso/`. También `llms.txt`, `.well-known/agent-skills/index.json`, un zip por skill
y el texto para pegar de cada uno. Las tres formas de instalar dicen cuál se midió; zip y texto dicen
«Sin medir» hasta que alguien los mida.

Diseño: el sistema de Postropicalia. `tokens.css` es una copia, sin cambios, de `diseno/tokens.css` del
repositorio postropicalia (este sitio vive en otro repositorio y no puede leerlo); `estilo.css` solo lee sus
tokens `--rol-*` y `--comp-*`. Tarjeta con franja, botón primario de 52 px con flecha, segmento de dos
mitades, aviso en caja de tinta. Las tipografías van en `fuentes/` con su licencia OFL. Una sola columna, sin
tablas, hecha para leerse a 340 px. Sin rastreadores, sin scripts de terceros, sin recursos de otro servidor
(una prueba lo comprueba).

La portada es una mesa con seis libros de tela. Al tocar uno, su jardín se levanta en tres capas que siguen al
dedo; sin JavaScript, la tela lleva a la ficha, que trae el libro ya abierto. Las capas son dibujos
provisionales por código (`mundos.py`) y se cambian por imágenes dejándolas en `ilustraciones/`; ver su
README.

## Por qué un generador de biblioteca estándar y no Astro

Búsqueda previa (el 24-dic-2026):

| Opción | Veredicto | Razón |
|---|---|---|
| [Astro](https://astro.build/) 6 | No | Pide Node 22.12 o más y un árbol de paquetes de npm para unas diez páginas. Esta suite no tiene Node; sus scripts son Python sin dependencias |
| Generador propio de Python, solo biblioteca estándar (unas 600 líneas) | **Sí** | Reutiliza `vencidos.py` para decidir qué fila está vencida; cero dependencias que auditar o actualizar; la salida es HTML plano sin scripts de terceros |

Se acepta el costo: sin plantillas ni componentes de un framework, y quien quiera cambiar el diseño edita
`estilo.css` y las funciones de `generar.py`.

## Flujo de GitHub Actions

`flujo-sitio.yml` construye el sitio al fusionar en `main` y cada día, corre las pruebas y `vencidos.py`, y
publica la carpeta construida en GitHub Pages solo desde `main`. Para activarlo, cópialo a
`.github/workflows/sitio.yml`. En el repositorio, Pages debe usar «GitHub Actions» como fuente.

## Notas

- El índice de agentes sigue el borrador 0.2.0 del descubrimiento de skills (`$schema`, `skills[]` con
  `name`, `type`, `description`, `url`, `digest`). Se tomó de índices publicados por otros sitios, no del
  texto del borrador, que no se pudo abrir; los skills van como `archive` porque cada uno trae su carpeta
  de `ve-base` y `ve-impuestos`.
- Una medición cuyo texto no dice «Medido el D-mmm-AAAA» toma la fecha de su último cambio en git.

## Medir instalaciones y visitas a los 30 días

GitHub guarda las visitas y los clones del repositorio solo 14 días, así que la lectura se hace en dos
cortes: a los 14 días y a los 30. Cada corte se anota en una fila con la fecha.

- **Visitas al sitio y al repositorio**: en el repositorio, Insights → Traffic muestra visitas únicas y clones
  de los últimos 14 días. Anota los totales y el día del corte.
- **Clones**: suben con `git clone` y con las instalaciones que usan el repositorio. No separan `npx skills add`
  del plugin de Claude Code.
- **Descargas de los zips**: GitHub Pages no cuenta descargas por archivo. Para saberlas hay que mirar los
  registros del servidor de Pages, que este proyecto no guarda.
- **Estrellas y bifurcaciones**: se leen en la portada del repositorio a los 30 días.

Una instalación `npx skills add` o `/plugin install` no deja rastro propio; la cifra de instalaciones es una
estimación a partir de los clones y no una cuenta exacta. Si hace falta una cuenta exacta, hay que añadir
un contador explícito, con su aviso de privacidad, en otra decisión.
