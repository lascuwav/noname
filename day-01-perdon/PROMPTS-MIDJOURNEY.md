# PERDÓN® — Prompts para Midjourney

Escenario: **un puesto pequeño que vende rosas en la calle, en Madrid, de madrugada.** Solo manos y cuerpos, nunca caras. Foto final en blanco y negro con solo el rojo de las rosas y de la marca.

## Las 5 principales (Midjourney v9)

Solo bases para mockups. Copiar y pegar tal cual.

1. **El puesto**
```
a tiny street stall selling red roses at night in Madrid, plain blank red awning facing the camera, metal buckets full of dark red roses, wet asphalt, closed shop shutters behind, one streetlight, direct on-camera flash, harsh shadows, 35mm film, grain, documentary --ar 3:2 --style raw --v 9 --s 50 --no text, letters, logo, watermark, faces
```
2. **El ramo en la mano**
```
pov of a hand holding a bouquet of dark red roses wrapped in plain white paper, empty Madrid street at night, direct on-camera flash, harsh shadows, 35mm film, grain, candid --ar 4:5 --style raw --v 9 --s 50 --no text, letters, logo, watermark, faces, pink roses
```
3. **La entrega**
```
close-up of two hands passing a bouquet of dark red roses wrapped in plain white paper across a small street stall counter at night, buckets of roses behind, direct on-camera flash, harsh shadows, 35mm film, grain --ar 4:5 --style raw --v 9 --s 50 --no text, letters, logo, watermark, faces
```
4. **El felpudo**
```
a bouquet of dark red roses wrapped in plain white paper lying on a doormat in front of a closed apartment door, Madrid building hallway at night, direct flash from above, harsh shadow, 35mm film, grain --ar 4:5 --style raw --v 9 --s 50 --no text, letters, logo, watermark, people
```
5. **El ticket**
```
a hand holding a long blank thermal paper receipt at night next to metal buckets of dark red roses at a street stall, direct on-camera flash, harsh shadows, 35mm film, grain --ar 4:5 --style raw --v 9 --s 50 --no text, letters, numbers, logo, watermark, faces
```

## Cómo trabajamos

- **Genera en color.** Midjourney no controla bien el «B/N con un solo color». El paso a B/N con el rojo lo hago yo después, como en la fachada.
- **Objetos en blanco.** Toldo, papel, tote, camiseta, tarjeta, ticket y tapa del portátil van sin texto ni logos: la firma «perdón» la pongo yo encima.
- **Parámetros fijos:** `--style raw --v 7 --s 50 --no text, letters, logo, watermark`. El `--s` bajo da más realismo y menos «foto bonita».
- **Variaciones:** lanza cada prompt 2 o 3 veces. Si todo sale igual, añade `--chaos 15`.

## Qué funciona y qué no

| Sí | No |
|---|---|
| Flash directo, sombras duras, fondo negro | Luz bonita de estudio o de atardecer |
| Manos haciendo algo: pagar, sujetar, esconder el ramo | Caras, sonrisas, modelos posando |
| Rosas rojas oscuras, de verdad, algo imperfectas | Rosas rosas, ramos de boda, flores mezcladas |
| Calle real: asfalto mojado, persianas bajadas, farola | Escaparates bonitos y tiendas «instagrameables» |
| Encuadre torpe, de móvil, documental | Simetría perfecta, composición de catálogo |
| Un objeto de marca en blanco y bien visible | Texto, logos o carteles inventados por la IA |

## A · Bases para mockups (en blanco)

**A1 · El puesto (imagen principal)** `--ar 3:2`
```
a tiny street stall selling red roses at night in Madrid, plain blank red awning, metal buckets full of red roses, wet asphalt, closed shop shutters behind, one streetlight, direct on-camera flash, 35mm film, grain, documentary --ar 3:2 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A2 · Toldo de frente (para poner la firma)** `--ar 3:2`
```
front view of a small rose stall at night, flat plain red awning facing the camera, buckets of red roses below, empty Madrid street, direct flash, harsh shadows, 35mm film, grain --ar 3:2 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A3 · Ramo en la mano (vista del que lo lleva)** `--ar 4:5`
```
pov of a hand holding a bouquet of dark red roses wrapped in plain white paper, night street, direct on-camera flash, harsh shadows, 35mm film, grain, candid --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A4 · Entregando el ramo en el puesto** `--ar 4:5`
```
close-up of two hands passing a bouquet of red roses wrapped in plain white paper across a small street stall counter at night, direct flash, 35mm film, grain, no faces --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A5 · Ramo en el felpudo** `--ar 4:5`
```
a bouquet of red roses wrapped in plain white paper lying on a doormat in front of an apartment door, Madrid building hallway at night, direct flash from above, harsh shadow, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A6 · Ticket** `--ar 4:5`
```
a hand holding a long blank thermal paper receipt at night next to buckets of red roses, direct flash, harsh shadows, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, numbers, logo, watermark
```

**A7 · Escribiendo la tarjeta** `--ar 4:5`
```
a hand writing with a black marker on a small blank white card on a stall counter at night, red roses blurred behind, direct flash, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A8 · Portátil cerrado (para las pegatinas)** `--ar 3:2`
```
top view of a closed silver laptop with a plain blank lid, no logo, on a dark wooden table at night, a few red rose petals, direct flash, 35mm film, grain --ar 3:2 --style raw --v 7 --s 50 --no text, letters, logo, apple logo, watermark
```

**A9 · Móvil en la cama (para la pantalla de pedido)** `--ar 4:5`
```
a hand holding a smartphone with a plain white screen in bed at night, messy dark sheets, screen glow, direct flash, 35mm film, grain, no face --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A10 · Tote** `--ar 4:5`
```
a plain blank natural canvas tote bag carried at night with red roses sticking out of it, body only, no face, empty Madrid street, direct flash, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A11 · Camiseta (el florista de noche)** `--ar 4:5`
```
torso of a florist in a plain white t-shirt arranging red roses at a street stall at night, no face, direct flash, harsh shadows, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

**A12 · Papel en el mostrador** `--ar 4:5`
```
a roll of plain white wrapping paper and loose red roses on a small stall counter at night, scissors, string, direct flash from above, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, letters, logo, watermark
```

## B · Imagen de marca (campaña)

**B1 · El ramo escondido** `--ar 4:5` (la imagen del concepto)
```
a man's hands hiding a bouquet of red roses behind his back in front of a closed apartment door at night, body only, direct flash, harsh shadows, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B2 · Una rosa en el asfalto** `--ar 4:5`
```
a single red rose lying on wet black asphalt at night, direct on-camera flash, harsh shadow, 35mm film, heavy grain --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B3 · Pétalos en el capó** `--ar 3:2`
```
red rose petals scattered on the hood of a parked car at night, wet street, direct flash, 35mm film, grain, documentary --ar 3:2 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B4 · Pagando a las tres** `--ar 4:5`
```
close-up of a hand paying with coins at a street rose stall at night, buckets of red roses, direct flash, 35mm film, grain, no face --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B5 · El cubo en la calle vacía** `--ar 3:2`
```
a metal bucket full of red roses on an empty Madrid sidewalk at night, closed shutters, one streetlight, direct flash, 35mm film, grain --ar 3:2 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B6 · Rosa en vaso de caña** `--ar 4:5`
```
a single red rose in a beer glass on a bar counter at closing time, dirty glasses, direct flash, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B7 · El móvil en la mesilla** `--ar 4:5`
```
a smartphone lighting up face down on a bedside table at night, a red rose next to it, dark room, direct flash, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

**B8 · Bajando la calle** `--ar 4:5`
```
legs of a person walking fast down an empty Madrid street at night holding red roses, motion blur, direct flash, 35mm film, grain --ar 4:5 --style raw --v 7 --s 50 --no text, logo, watermark
```

## Qué me devuelves

Elige 2 o 3 de cada uno y súbelas a buena resolución, sin retocar. Yo las paso a B/N con solo el rojo y les pongo la firma y la marca encima. Prioridad: **A1, A3, A4, A5, B1.** Con esas cinco ya se cambia la presentación entera.
