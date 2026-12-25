# skills-ve

Skills para agentes sobre el mercado venezolano. Cada skill enseña a un agente un tema local (un impuesto,
un trámite, una venta en dólares) con las normas citadas por artículo, cada una con su fuente, la fecha en
que se leyó y la fecha en que hay que volver a leerla.

Son información general, no asesoría. Lo que valida o firma un contador público o un abogado colegiado no lo
reemplaza ninguna skill: el [aviso legal](AVISO.md) lo dice completo.

## Colecciones

| Colección | Skill | Qué hace | Medición |
|---|---|---|---|
| `ve-administracion` | [ve-iva](ve-iva/SKILL.md) | Base, IVA, cuándo nace y en qué período se declara | 11/7/5 de 11 · Sonnet 5.5 |
| `ve-administracion` | [ve-retenciones-iva](ve-retenciones-iva/SKILL.md) | Retención de IVA, del lado de quien retiene y de quien cobra | 12/7/7 de 12 · Sonnet 5.5 |
| `ve-administracion` | [ve-igtf](ve-igtf/SKILL.md) | A qué pago se le cobra IGTF, cuánto y cómo se muestra | 12/8/8 de 12 · Sonnet 5.5 |
| `ve-administracion` | [ve-factura](ve-factura/SKILL.md) | Qué debe decir una factura y con qué montos, sin emitirla | 11/10/8 de 11 · Sonnet 5.5 |
| `ve-ventas` | [ve-cotizacion](ve-cotizacion/SKILL.md) | Cotización en dos monedas con IVA, retención, IGTF, aviso de ISLR y vigencia | 27/14/14 de 30 · Sonnet 5.5 |
| `ve-ventas` | [ve-cobro-divisas](ve-cobro-divisas/SKILL.md) | Cobrar una venta pactada en dólares: tasa del día, lo que entra por cada medio | 10/7/6 de 12 · Sonnet 5.5 |

Cada celda es «con el skill / con web / sin skill ni web», con una corrida por celda y un
evaluador que puntúa a ciegas con una rúbrica escrita antes. Las corridas están en [corridas/](corridas/).
Un punto de diferencia puede ser ruido.

Los seis números salen de una misma medición: las tres respuestas por caso y el juez ciego son de Sonnet 5.5, con los mismos casos y rúbricas de antes, así que las cifras sí se comparan entre sí (aun así, una corrida por celda y un juez: un punto puede ser ruido). El detalle y los límites están en el `RESULTADO-sonnet-5-5.md` de cada skill y en [corridas/](corridas/).

### Mediciones anteriores

No se borraron; se hicieron con modelos distintos y no se comparan entre sí: ve-iva 11/11/10 de 11 (Fable 5.2), ve-retenciones-iva 12/6/5 de 12 (Sonnet 5.5, rúbrica 2), ve-igtf 12/10/8 de 12 (Fable 5.2), ve-factura 11/11/10 de 11 (Fable 5.2), ve-cotizacion 28/11/11 de 30 (Sonnet 5.5), ve-cobro-divisas 10/4/5 de 12 (Haiku 5.5). Con Sonnet 5.5 ahora el skill sigue primero en los seis; el agente con web baja en ve-iva, ve-igtf y ve-factura, sube en ve-retenciones-iva y ve-cobro-divisas, y en ve-cotizacion el skill baja un punto (28 a 27).

## Instalar

Cada skill es una carpeta autocontenida: lleva dentro copias de lo que usa de `ve-base` y de `ve-impuestos`.
Puedes instalar un skill suelto o una colección completa.

Con cualquier agente que lea carpetas de skills, copia la carpeta del skill completa:

```
npx skills add postropicalia/skills-ve
```

Con el plugin de Claude Code:

```
/plugin marketplace add postropicalia/skills-ve
/plugin install ve-administracion@skills-ve
/plugin install ve-ventas@skills-ve
```

## Mantenerlas al día

Las cifras y normas tienen fecha de lectura y de vencimiento. Antes de usar una que venció, el skill vuelve a
leer la fuente o dice que está vencida. Para revisar la suite:

```
python3 ve-base/scripts/comprobar.py                                # la suite entera
python3 ve-base/scripts/vencidos.py ve-base/cifras.md ve-*/normas.md  # qué hay que volver a leer
python3 -m unittest discover -s ve-base/pruebas                    # las pruebas
python3 ve-base/scripts/copiar.py                                  # copia otra vez lo compartido
```

## Cómo se combinan

Varios skills pueden trabajar sobre una misma ficha del caso, `CASO-VE.md`. Cada uno escribe solo su sección;
los supuestos, lo que hay que validar y las fuentes usadas se acumulan. Las reglas están en el
[contrato común](ve-base/CONTRATO.md).

## Licencia y avisos

Licencia MIT ([LICENSE](LICENSE)). Una excepción: `ve-base/pruebas/portada-bcv-2026-12-24.html` no está bajo
esa licencia; ver [AVISO.md](AVISO.md).

Contribuir: [CONTRIBUTING.md](CONTRIBUTING.md). Cambios: [CHANGELOG.md](CHANGELOG.md).
