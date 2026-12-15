# DAY 01 — PERDÓN®

Floristería abierta las 24 horas en Madrid para quien la ha cagado. Identidad, ronda 3. Sale de `ANALISIS-REFERENCIAS.md`; las rondas 1 y 2 se descartaron.

## La idea

**Un perdón escrito a mano a las 03:47.** La marca no es una tipografía: es el gesto de alguien que escribe «perdón» con rotulador, de noche y con prisa. Al lado, información técnica pequeña y exacta en Helvetica. La mano pide perdón; la tipografía da los datos.

## Qué toma cada pieza de las referencias

| Pieza | Referencia | Qué se toma |
|---|---|---|
| 01 Logo | Garde (Estúdio 017) | Firma a mano grande, campo rojo, datos diminutos en las esquinas |
| 02 Usos | Garde / 1591 | Una tinta por pieza; el ® y los datos siempre en Helvetica |
| 03 Papel «100 veces» | Altar (escala) + castigo escolar | 100 «perdón» a mano; la letra empeora línea a línea |
| 04 Etiquetas | Milfshakes (T.O.T) | Hoja densa: cinta, etiqueta con casillas, pegatina, precinto, envío |
| 05 Tarjeta | 1591 | Formulario impreso + rotulador encima: «pero» tachado |
| 06 Ticket 03:47 | 1591 | Ticket térmico real con el círculo y el «otra vez» a rotulador |
| 07 Cartel rojo | Garde | Vacío rojo, foto pequeña en blanco y negro, firma enorme |
| 08 Cartel foto | Garde / 1591 | Foto con flash a sangre, texto rojo encima, 03:47 rodeado |

## Mockups (`src/mockups/`, `export/mockups/`)

Fachada de noche, ramo envuelto, tote, portátil cerrado con pegatinas, tres móviles (pedido y perfil), hoja de pegatinas y camiseta. Las pegatinas son componentes (`stickers.css`, `stickers.js`) y se reutilizan.

Fotos base de Pexels (licencia Pexels), tratadas: `assets/photo/base/`.
portátil 434346 · camiseta 12039633 · tote 4068314 · fachada 32561585 · ramo 36121826. Sobre ellas se imprime la marca (multiplicar) y, en el ramo y la fachada, se retoca el color con `fachada.py` y `ramo.py` (en `src/tools/`; los resultados están en `fachada-perdon.jpg` y `ramo-perdon.jpg`).

## Sistema

- **Tinta:** cereza `#C8102E`. Blanco roto `#F4EFE6` como papel, negro `#0E0B0B` como rotulador.
- **Mano:** wordmark «perdón» y notas (`assets/hand/`), en cereza, negro y blanco roto.
- **Tipografía:** Helvetica Neue para todo el texto (aquí con TeX Gyre Heros, sustituto libre), cuerpo 11–12 px en los tableros. Bodoni Moda solo en frases de «registro oficial», en dosis mínimas. Courier (TeX Gyre Cursor) solo en el ticket y en los precintos.
- **Foto:** blanco y negro, flash directo, de noche.

## Ojo: esto es una maqueta

- **La letra es una simulación.** `src/scrawl.js` traza las letras de una fuente de un solo trazo (Hershey/EMS Felix) con un rotulador simulado (`perfect-freehand`), y varía tamaño, inclinación y temblor en cada letra. Sirve para validar la dirección. La versión final debería ser un «perdón» real: escrito por Juan o por alguien del equipo con rotulador, escaneado y vectorizado.
- **Las fotos son de stock** (Unsplash, tratadas en B/N con flash y grano): `rosa-vaso.jpg` (1518895949257) y `rosas-masa.jpg` (1494972308805). Hay que sustituirlas por una sesión propia de noche con flash directo: ramos en mostrador, manos, el ticket, la tienda a las 03:47.
- **Helvetica Neue** necesita licencia. Aquí se usa TeX Gyre Heros.
- Los datos del ticket (precios, códigos, coordenadas) son inventados.

## Archivos

```
ANALISIS-REFERENCIAS.md   análisis que fija la dirección
assets/hand/              marcas a mano (SVG): perdon, 03:47, lo siento, pero, de verdad, otra vez, círculo, tachón, flecha…
assets/photo/             fotos tratadas (stock, provisionales)
assets/fonts/             Heros, Heros Cn, Cursor, Bodoni Moda 11
src/0X-*.html             piezas
src/scrawl.js             motor de escritura a mano
src/build-hand.js         genera assets/hand/ (semillas fijas)
src/render.js             exporta HTML → PNG (Playwright)
export/                   PNG a 2x
```

Regenerar: `cd src && npm i && node build-hand.js && node render.js 01-logo.html ../export/01-logo.png 1600 1000 2`.
