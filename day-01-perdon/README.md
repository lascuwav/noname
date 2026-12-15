# DAY 01 — PERDÓN®

Floristería abierta 24 horas en Madrid para los que la han cagado. Concepto de identidad, ronda 2. La ronda 1 se descartó entera.

## La idea

**La cinta de corona.** En España las floristerías imprimen frases en cintas de raso para las coronas: "Tu familia no te olvida". PERDÓN® usa ese mismo formato para otro tipo de duelo: "Quien te quiere no te olvida — Casi nunca". Toda la identidad sale de ahí: el lenguaje del luto (cinta, recordatorio) aplicado a pedir perdón.

## Referencias y qué decisión toma cada una

| Referencia | Detalle que se estudia | Decisión en PERDÓN® |
|---|---|---|
| Estúdio 017 · Garde | Campo rojo a sangre, una foto pequeña en blanco y negro, mínima información en las esquinas | Cartel "ventana" y portada del logo |
| Estúdio 017 · Altar | Wordmark enorme cortado por los bordes, a una tinta | Papel de envolver |
| Estúdio 017 · 1591 | La identidad sale de los papeles de la calle (tickets, sellos, etiquetas) | Ticket térmico y sello de goma "Pendiente de perdón" |
| T.O.T · Casa Axis | Un rasgo concreto del sujeto se convierte en sistema | La cinta de corona como recurso gráfico |
| T.O.T · Milfshakes | Hojas de etiquetas densas, con cruces de corte y cabeceras técnicas | Hoja de etiquetas del ramo |
| Moodboard (Hotel Astor 1906, InterDance 92) | Banderola con texto sobre un corazón, una sola tinta roja | Forma de la cinta con cola de golondrina |

## Sistema

- **Wordmark:** PERDÓN® en Bodoni Moda Black, corte óptico 96, con tracking cerrado para que las serifas casi se toquen. Por debajo de unos 40 mm se usa el corte óptico 11 (`perdon-small-*.svg`).
- **Cinta:** banda con cola de golondrina en los dos extremos y texto en Bodoni de corte 11, en mayúsculas espaciadas.
- **Color:** cereza `#C8102E` como campo principal, negro `#0E0B0B` y blanco roto `#F4EFE6`.
- **Texto informativo:** Helvetica Neue. En la maqueta se usa TeX Gyre Heros, un clon libre.
- **Foto:** flash duro en blanco y negro con filtro rojo, para que la rosa quede blanca y el fondo se vaya a negro.

## Piezas (`export/`, a 2x)

1. `01-logo.png`: wordmark a sangre sobre cereza
2. `02-sistema.png`: tamaños, cinta y color
3. `03-papel-envolver.png`: papel de seda a una tinta con la cinta
4. `04-etiquetas.png`: hoja de etiquetas del ramo
5. `05-tarjeta-recordatorio.png`: tarjeta de disculpas en formato recordatorio, "En memoria de mi orgullo"
6. `06-ticket-0347.png`: ticket térmico del 15/02/2027 a las 03:47
7. `07-cartel-ventana.png`: MUPI "Para los que la han cagado."
8. `08-cartel-cinta.png`: MUPI con la cinta "Quien te quiere no te olvida — Casi nunca"

## Producción

- **Fotos:** son de stock de Unsplash, tratadas para la maqueta. Para la versión final hay que hacer una sesión propia con flash directo.
- **Datos:** la dirección, el NIF, el teléfono y el dominio son ficticios.
- **Wordmark:** `node src/build-wordmark.js` genera la versión grande y `node src/build-wordmark.js small` la pequeña. Necesitan `opentype.js`.
- **Renderizado:** `node src/render.js src/<pieza>.html export/<pieza>.png <ancho> <alto> 2`.
