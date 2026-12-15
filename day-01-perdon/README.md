# DAY 01 — PERDÓN®

Floristería abierta 24 horas en Madrid para quien la ha cagado. Concepto de identidad, ronda 1.

## La idea en una frase

**La disculpa como documento.** PERDÓN® trata pedir perdón como un trámite romántico: todo lo que vende va numerado, sellado y con la hora exacta en la que lo intentaste.

## Qué viene del moodboard

| Referencia | Qué se toma | Dónde aparece |
|---|---|---|
| Menú Valentine del Woman's Press Club, Hotel Astor, 1906 | La lista de platos dentro de un corazón, una sola tinta roja sobre papel claro y el sello de la biblioteca encima | Cartel "Carta de disculpas" y sello de goma "Floristería de guardia" |
| Tarjeta "Nothing phoney about this!" | El humor de juego de palabras dentro de algo tierno | El tono de toda la letra pequeña |
| Camiseta de *William Eggleston's Guide* (MoMA, 1976) | La información fría (fechas, horas, precios) usada como gráfica | El ticket de las 03:47 y el formulario de la tarjeta |
| Flyers de InterDance 92 y Raindance 2010 | Noche, fondo negro, corazón solo, mucha información apretada | Cartel de noche y franja informativa superior |

## Decisiones

- **Wordmark:** PERDÓN® en Instrument Serif, con espaciado ajustado a mano. **La tilde de la Ó es una espina de rosa.** De lejos se lee como un acento normal y de cerca es una pequeña herida. La espina también funciona sola como símbolo (pegatina, cierre o favicon).
- **®:** convierte la disculpa en algo oficial, un *perdón registrado*.
- **Color:** cereza `#C8102E` como tinta única (la disculpa), blanco roto `#F4EFE6` (papel, día) y negro `#0E0B0B` (noche, flash).
- **Tipografía:** la serif habla (disculpas, nombres de ramos, titulares) y la Helvetica Neue informa (horas, precios, direcciones). Lo que va escrito a mano se marca en cursiva cereza.
- **La hora como recurso:** todas las piezas llevan la hora. 03:47 es la hora de la campaña.
- **Carta de ramos** (en orden de gravedad): Se me olvidó · Llegué tarde · Lo dije sin pensar · Lo dije pensándolo · No era lo que parecía · Era lo que parecía · Sin palabras (99 rosas).

## Piezas

| Archivo | Pieza |
|---|---|
| `export/01-identidad.png` | Wordmark, símbolo, color, tipografía y reglas |
| `export/02-packaging.png` | Papel de seda, fajín del ramo, pegatina de cierre, etiqueta de cuidados y cinta |
| `export/03-tarjeta.png` | Tarjeta de disculpas A6: "Lo siento." delante y formulario detrás |
| `export/04-ticket-0347.png` | Ticket térmico del 15/02 a las 03:47, con sello de goma |
| `export/05-cartel-noche.png` | MUPI de noche: "Son las 03:47. Todavía estás a tiempo." |
| `export/06-cartel-carta.png` | MUPI de día: "Carta de disculpas" |

`assets/logo/` contiene el wordmark y la espina en SVG con los contornos ya convertidos (cereza, negro y blanco). El SVG se genera con `src/build-wordmark.js`, que necesita `opentype.js`.

## Notas de producción

- **Fotografía:** las fotos son de stock de Unsplash, solo para la maqueta (ver `assets/photo/`). La dirección pide una sesión propia con flash directo, de noche, en la tienda o en la calle, sin estilismo.
- **Helvetica Neue:** en la maqueta se usa TeX Gyre Heros (un clon libre) porque Helvetica Neue necesita licencia. Para la versión final hay que sustituirla.
- **Datos:** la dirección (C/ de la Luna, 24), el teléfono y el dominio son ficticios.
- **Renderizado:** `node src/render.js src/<pieza>.html export/<pieza>.png <ancho> <alto> 2` (Playwright).

## Preguntas abiertas (ronda 2)

1. ¿Qué nivel de ironía queremos? ¿El de ahora, más guiñado ("Era lo que parecía", "Tu madre"), o más elegante, que solo se note en la letra pequeña?
2. ¿Hay que dar más peso a la espina como símbolo (pin, neón de la fachada) o la dejamos como un detalle que se descubre?
3. ¿Hacemos la sesión de fotos con flash o probamos ilustración de una sola tinta, como el cupido de 1906?
4. ¿Llevamos los nombres de los ramos a la tienda online, con un selector de "gravedad"?
