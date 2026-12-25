# Plantilla de un skill dentro de un dominio

La suite se ordena por **dominios de conocimiento**. Un dominio tiene una referencia común y varios skills
pequeños, uno por tema. Lo que es de todo el dominio se escribe una vez; cada skill trae solo lo suyo.

## Carpetas

Todas las carpetas van planas, en la raíz de la suite.

```
ve-<dominio>/           referencia común del dominio (no es un skill)
  DOMINIO.md            rol, límites, reparto entre skills y forma de la entrega
  normas.md             normas por artículo y la lista «Sin comprobar»
  casos/                rúbrica y resultado de la regla de entrada del dominio

ve-<tema>/              un skill
  SKILL.md              preguntas de entrada, procedimiento, entrega y errores
  casos/                los casos de prueba propios del skill
```

Las colecciones que se instalan se declaran en `.claude-plugin/marketplace.json`. `ve-base` y las carpetas
de referencia no entran en ninguna colección: se copian junto con los skills que las usan.

## Lo que va una vez, en la referencia del dominio

### 1. Rol y límites (`DOMINIO.md`)

- Qué profesional representa el dominio y para quién trabaja.
- Una tabla **acto | quién lo hace | por qué no lo hace el skill**, con lo que valida o firma un profesional
  colegiado (contador público, abogado).
- Los límites propios del dominio, además de los de la suite ([CONTRATO](CONTRATO.md)).
- El reparto: qué skill es dueño de qué materia y en qué sección de la ficha escribe.
- La forma de toda entrega del dominio.

### 2. Normas por artículo (`normas.md`)

Una o varias tablas revisables por [vencidos.py](scripts/vencidos.py). Columnas obligatorias: `id`,
`fuente`, `comprobado`, `vence`. Forma recomendada:

```
| id | norma | artículo | qué dice | fuente | comprobado | vence | confianza | valida |
```

- El `id` lleva un prefijo del dominio (`IMP-01`), para que no choque con otro dominio en la ficha.
- `qué dice` va con palabras propias. No se copia el texto de un libro ni de un boletín.
- `fuente` trae el enlace que se abrió y se leyó, en este orden de preferencia: Gaceta Oficial, organismo,
  boletín de una firma, libro citado. Un resumen de un buscador no cuenta.
- `vence` es la fecha en que hay que volver a leer la fuente: la de un cambio anunciado o, como máximo,
  90 días después de `comprobado`.
- Lo que no se pudo leer va debajo, en **Sin comprobar**, con lo que se cree y lo que falta leer. No se usa
  para calcular.

## Lo que trae cada skill

El `SKILL.md` empieza con el encabezado estándar: `name`, igual al nombre de la carpeta, y `description`,
que dice qué resuelve, con qué frases se activa y a qué skill vecino manda lo que no es suyo. Después, en
este orden:

### 3. Lo venezolano

Una sección `## Lo venezolano`, antes de las preguntas. Dice de cuál de estas cinco cosas depende la
respuesta correcta, y cita el id de la norma o la cifra que lo prueba:

| Qué | Ejemplo |
|---|---|
| Una norma de aquí, con artículo y fecha | La providencia que fija el 75 % de retención |
| Una cifra que cambia | La tasa del día, una alícuota, un calendario |
| Dos monedas | El mismo cálculo en dólares y en bolívares |
| Un medio o canal de pago de aquí | Zelle, pago móvil, efectivo en divisas, USDT |
| Un trámite de aquí | El comprobante de retención, la declaración en el portal fiscal |

Si la respuesta sale igual de bien sin ninguna de las cinco, el tema es genérico y no es un skill de esta
suite: un agente sin skill ya lo hace.

### 4. Preguntas de entrada

De cuatro a seis datos que deciden el resultado, en una tabla: dato, por qué importa, supuesto si falta y
variante. El skill no se detiene a preguntarlos: calcula con el supuesto dicho y da la variante (regla 5).

### 5. Procedimiento

Pasos numerados que citan cada norma por su id. Después: qué entrega y en qué sección de la ficha lo
escribe, y los errores frecuentes que evita. El skill no repite el rol, los límites ni las normas: enlaza
la referencia del dominio.

### 6. Casos de prueba

- Al menos un caso propio por skill y al menos tres en el dominio, reales o con forma real, sin nombres ni
  datos de nadie.
- Una rúbrica escrita **antes** de correrlos, en `ve-<dominio>/casos/RUBRICA.md`.
- Cada caso se corre tres veces: el agente sin skill y sin web, el agente sin skill con web, y el agente
  con los skills. Se anotan los puntos, el tiempo y los tokens de cada corrida.
- Puntúa un evaluador aparte, que no escribió el skill y lee la rúbrica al pie de la letra.
- Un caso combinado con un skill de otro dominio o de método, sobre la misma ficha.

## Regla de entrada

Un skill entra a la suite solo si cumple las dos condiciones:

1. **Es venezolano:** su sección `## Lo venezolano` nombra al menos una de las cinco cosas, con su id.
2. **Le gana al agente con búsqueda web:** supera a la corrida sin skill con web en resultado, o la iguala
   con menos costo. Cuando gana solo por costo, se dice así.

Si no las cumple, se dice en `ve-<dominio>/casos/RESULTADO.md` y no entra. Se vuelve a medir cuando cambia
una norma que el skill usa.

## Nombres fáciles de cambiar

El nombre de un skill aparece en su carpeta, en su `name`, en la colección y en los enlaces de sus vecinos.
Para cambiarlo sin dejar un cabo suelto:

```
python3 ve-base/scripts/renombrar.py ve-viejo ve-nuevo
```

## Antes de entregar

`python3 ve-base/scripts/comprobar.py` sale con 0. Comprueba que cada `name` coincide con su carpeta, que la
colección nombra carpetas que existen, que cada skill dice qué tiene de venezolano con un id, que los
enlaces entre archivos abren, que cada id citado existe y que ninguna cifra o norma está vencida.
