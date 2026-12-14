# AFTER OFFICE · Coderhouse (spec campaign, design test)

**Status: v6 "big words", 14 Dec 2026.** Submit the motion option: `out/final/motion/` (two MP4s + `nota.txt`). Matching statics are in `out/final/` with their own `nota.txt`. Earlier sets: `out/final/previous_v5/`, `previous_v4/`, `previous_v3/`, `previous_v2/`.

**Idea in one sentence:** Coderhouse's live classes happen after work, so the course is an "after office" (after-work drinks), and this one ends somewhere better: in a new job.

**Where the idea comes from**
- **Their own system, one sharp line:** route B keeps Coderhouse's current ad grammar (logo top-left, CTA bubble top-right, tools as pills at the bottom) and puts the whole idea in the headline. It looks like their feed; it reads like nothing in it.
- **Brand concept:** "El Horizonte". The gradient rises from the bottom edge like a sunrise (brandbook p.42): the night out ends at dawn, and the dawn is the new job.
- **Our register (LASCU / @pelitrolio):** a dry, everyday line in rioplatense Spanish ("laburo", "after office"). The joke is said straight.

**Constants across all pieces:** logo top-left · CTA bubble top-right · BN Hightide in uppercase · Plus Jakarta Sans with ss02 · radial gradient from the bottom · no right-aligned text.

## Variations explored (1:1, 1200 px)
| | Piece | What it decides |
|---|---|---|
| A | **LINE UP**: night flyer, sets 01–03 + CLOSING "Tu próximo laburo" | The full metaphor, night to sunrise. The most distinctive. |
| **B · chosen** | **"Este after office termina en un laburo nuevo."**: Coderhouse's current ad system (pills) | The safest. The idea lives in the copy, close to what they publish today. |
| C | **ENTRADA**: the ticket as the hero object | The most "object"-led (Estúdio 017). It's the static that best becomes motion: the stub gets torn off. |

## Note (5 lines, in Spanish for the submission, review before sending)
1. Las clases de Coderhouse pasan después del trabajo; por eso el titular convierte la clase en un "after office" que termina en un laburo nuevo.
2. Usé el sistema de anuncios actual de la marca: logo arriba a la izquierda, globo de CTA arriba a la derecha y las herramientas en pills abajo.
3. El gradiente sale desde el borde inferior como un amanecer, el horizonte de la marca; el texto va siempre en brasa, sobre crema o sobre el gradiente.
4. Hightide solo en mayúsculas para el titular y Jakarta con ss02 para la información; en 9:16 todo el mensaje queda fuera de la interfaz de Reels.
5. Lo revisé al tamaño del celular: el titular, las herramientas y la acción se leen sin hacer zoom.

## Chosen variation: B · "Este after office termina en un laburo nuevo." (statics)
- **Headline:** three lines that keep "after office" together: ESTE AFTER OFFICE / TERMINA EN UN / LABURO NUEVO. Each format sets it as large as its width allows (1:1 at 132 px, 4:5 at 106 px, 9:16 at 118 px; Hightide always ≥100 px).
- **Pills:** brasa with cream text. The first draft had orange pills on the orange gradient, which almost disappeared.
- **Contrast:** all text is brasa, on cream at the top or on the gradient lower down.
- **1:1 · 1200×1200:** the main piece.
- **4:5 · 960×1200:** the same layout, slightly tighter.
- **9:16 · 1080×1920:** built to the strictest Reels safe zone (14% top, 35% bottom, 6% sides). Logo to pills sit between y 272 and 1234, and only the sunrise falls under the Instagram interface. Check: `out/revision_9x16_zonas-seguras.png`.

## Campaign system (beyond the test)
B's system is the headline formula: the after office stays, the ending changes with what each course gives you.

| Piece | Headline | Pills |
|---|---|---|
| **Data Analytics** (test piece) | Este after office termina en un laburo nuevo. | SQL · Python · Power BI |
| **AI Automation** | Este after office termina con tu tiempo de vuelta. | Prompts · n8n · Agentes |
| **UX/UI Design** | Este after office termina en tu primer portfolio. | Research · Figma · Prototipos |

More endings for the same slot: … en un aumento · … el lunes, con otra cara · … cuando sale el sol

### Captions (Instagram, rioplatense)
- **Data Analytics:** Salís del laburo y arranca el after office. Este termina distinto: en un laburo nuevo. Carrera de Data Analytics, en vivo y online, después del trabajo. Sacá tu lugar, link en bio.
- **AI Automation:** Prompts, n8n y agentes, después del trabajo. Lo que hoy hacés a mano, mañana lo hace un agente, y vos recuperás tus horas.
- **UX/UI:** Research, Figma y prototipos, en vivo y después del trabajo. Te vas con algo que ningún after te da: tu primer portfolio.

## v10 "videoclip en movimiento" (cinematic variation, current; not yet chosen over v6)
Feedback on v9: the graphic is good, but the motion design is not executed well. Use the references and the first concept's motion; the imagery has big potential.

- **What the references do, applied here.**
  - MTV Infographica and concept 1 / v6: type on the beat. The opening is hard cuts at 120 bpm between close-ups of the photo (horse at 0 s, rider at 0.5 s, wide at 1.0 s), with one giant word each ("“Esta", "carrera") in Jakarta bold, sentence case. Each shot drifts smoothly with the race.
  - Travis Scott badge: the photo is treated graphically, as a brasa-naranja-sol duotone, for the opening.
  - Nike AMD: a reveal by light. From 1.0 to 2.0 s, a soft band of light sweeps left to right with the race and turns the duotone into the colour photo.
  - Concept 1: "carrera" flies into its slot in the credit, then the title snaps in word by word through masks on eighth notes (1.5–2.5 s). The artist line comes at 1.25 s, the details at 2.85 and 3.1 s, and the CTA pops at 3.4 s.
- **Then.** v7's slow pull-out to the final framing (until 6 s) and the warm light from the bottom. The message is complete at about 3.8 s and holds to 9 s.
- **Smooth throughout.** Only easing: no shake, no flicker, no tracked caps.
- **Files.** `src/v10.py`, output in `out/final/variation_carrera/`. v9 is in `previous_v9/` and v7 in `previous_v7/`.

## Previous: v9 "videoclip"
Feedback: "more cinematic, the text like music videos with the credits on a still picture". A first attempt (v8: grain, gate weave, flicker, widely tracked caps dissolving like film titles) was rejected and deleted. **Never use shake, weave, flicker or widely tracked caps again.**

- **The read.** The classic music-video credit: a plain, left-aligned block in sentence case with normal spacing. Artist, then "song title" in quotes, then the details: *Coderhouse / "Esta carrera se corre después del laburo" / Data Analytics / Clases en vivo, después del trabajo.*
- **Layout.** v7's photo and framing. The logo sits top-left like a channel logo and the "Sacá tu lugar" bubble top-right, which is the original brand system. The credit block sits just above the riders.
- **Motion.** v7's slow pull-out and warm light. The credit lines fade in on half-beats (0.5, 1.0, 1.75, 2.0 s) and the CTA arrives at 2.5 s. The message is complete at about 3 s and holds to 9 s.
- **Files.** `src/v9.py`, output in `out/final/variation_carrera/`. v7 is in `previous_v7/`.

## Previous: v7 "la carrera"
The client asked for a cinematic route like Coderhouse's current feed (a couch in a field, a wave of mails) and generated the photo in Midjourney: a white horse racing a motorcycle, as a 1970s magazine scan. The photo stays local in `out/img/race.webp`.

- **Idea.** *Carrera* is both a race and a degree, and Coderhouse sells *carreras*. Headline: ESTA CARRERA / SE CORRE DESPUÉS / DEL LABURO. Sub: "Data Analytics: clases en vivo, después del trabajo."
- **Layout.** Centred like their feed: logo, headline, sub and the orange "Sacá tu lugar" bubble in cream over a dark top veil; the riders sit below the text. No tag and no pills. In 9:16 the riders and the message are all inside the Reels safe zone.
- **Colour.** A warm amber soft-light glow rises from the bottom edge (the brand's horizon as golden-hour light). Pink was dropped because it muddies the green.
- **Motion.** ESTA and CARRERA cut full-frame on the first two beats over the dimmed photo. CARRERA lands in the headline at 1.0 s and the rest lands on half-beats. The photo pulls out from 112% to its final framing over 5.5 s. The message is complete at 4 s and holds to 9 s.
- **Files.** `src/v7.py`, output in `out/final/variation_carrera/`.

## v6 "big words" (current)
Feedback on v5: the motion was too timid, and the composition and type details needed work. The client picked the MTV move: full-frame words.

- **Opening.** ESTE, AFTER and OFFICE each fill the frame for one beat at 120 bpm (0, 0.5 and 1.0 s), brasa on cream, with a hard cut on the beat. Each word settles from 104% to 100% so the cut has weight. At 1.5 s, OFFICE shrinks into its exact place in the headline (0.42 s, cubic in-out) while ESTE and AFTER drop in around it.
- **Then the v5 move.** The logo and the tag appear, the last two lines land on half-beats from 2.0 s and the sunrise rises from the bottom edge (1.5–5.1 s). Copy at 3.6 s, pills at 3.85, 4.1 and 4.35 s, CTA at 4.6 s. The message is complete at about 5 s and holds to 9 s, with the slow swell of the sun.
- **Composition.** The headline is now four lines (ESTE / AFTER OFFICE / TERMINA EN UN / LABURO NUEVO.) and is fitted in the browser to the full copy width. In 9:16 that is 143 px, and the message runs from y 430 to 1240, inside the Reels safe zone (272–1248). The empty cream top of v5 is gone.
- **Type.** Bigger pill labels for phone reading: 29 px in 9:16, 26 px in 1:1, 23 px in 4:5.
- **Files.** `src/v6.py` (derived from `src/v5.py`), rendered with `src/render_motion.js`.

## Previous: v5 "one move"
Feedback on v4: the horizon lines and the looping ticker read as filler. Look at how simple the references are.

**What the references have in common.** Each one makes one move with one hero: a single mark turning in empty space, a logo revealed by light, words landing on a beat, one badge turning over one image. Every frame is mostly negative space, and the motion is the decoration. We had been adding objects (lines, a seal, bands) instead of trusting one move.

- **Look.** Cream, the headline, outlined pills, the CTA bubble, and B's sunrise gradient from the bottom edge. No lines, no tickers, no sun disc. The bottom ticker was removed too, by the same principle; with the full gradient, the 9:16's bottom zone is no longer empty.
- **The one move.** The sunrise rises from the bottom edge (0.2–4.6 s, ease-out, so the glow shows from the first second) while the headline lands word by word on half-beats from 0.5 s. Copy at 3.25 s, pills at 3.5, 3.75 and 4.0 s, CTA at 4.25 s. The message is complete at 4.6 s and holds to 9 s. During the hold the sun keeps swelling very slowly from its bottom edge (6% over 4.5 s), so the frame stays alive without adding anything.
- **Files.** `src/v5.py` (derived from `src/v4.py`), rendered with `src/render_motion.js`.

## Previous: v4 "sun gradient"
Feedback on v3: go back to the sun-gradient look, but keep the new motion.

- **Look.** B's full-frame sunrise gradient is back: cream at the top, a radial gradient from the bottom edge (cream, amber, orange, pink). The gradient is the sun; there is no sun disc and no dark ground.
- **Horizon.** Thin brasa lines that thicken downward (2 to 12 px) sit under the pills, where the gradient is strongest. They're the brand's "El Horizonte" stripes.
- **Kept from v3.** Outlined pills (the CTA bubble is the only filled button), tickers in the 9:16's Reels zones (now both brasa, with hairline rules), and the squares without tickers.
- **Motion (9 s, 60 fps, 120 bpm).** The horizon lines wipe in (0–0.9 s) and the 9:16 tickers start. The headline lands one line per second from 1 s. The whole gradient rises from below the frame, up through the lines, from 1.2 to 4 s. Copy, pills and CTA arrive by 5.1 s, and the message holds to 9 s.
- **Files.** `src/v4.py` (derived from `src/v3.py`), rendered with `src/render_motion.js`.

## Previous: v3 "sunrise"
Feedback on v2: the top and bottom of the 9:16 felt empty, the seal didn't fit, and the buttons needed to be cleaner.

- **The empty zones.** They're the Reels interface zones, so they carry no message, but they're designed: a brasa ticker ("AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE ·") on top, and the horizon with its dark ground at the bottom, where a cream ticker runs. The dark ground also makes Instagram's white caption easier to read.
- **The circle, repurposed.** The seal's sun becomes a big sun rising behind brasa horizon bars that thicken into the ground (the brand's "El Horizonte"). The full-frame gradient is gone: cream down to the horizon, and the sun is the only gradient, radial from its bottom edge. The seal's text becomes the tickers.
- **Buttons.** The tool pills are outlined (2.5 px brasa, tracked capitals), matching the tag. The orange "Sacá tu lugar" bubble is now the only filled button, so the hierarchy is clear.
- **Layout.** The pills sit right under the copy; the copy is back to two lines.
- **Motion (9 s, 60 fps, 120 bpm).** The bars wipe in from the left (0–0.9 s) and the tickers start. The headline lands on half-beats, one line per second from 1 s, with the last word getting a full beat. The sun rises through the bars from 1.2 to 4 s. Copy at 3.75 s, pills at 4, 4.25 and 4.5 s, CTA at 4.75 s. The message is complete at 5.1 s and holds to 9 s; only the tickers keep moving.
- **Files.** `src/v3.py` builds one page per format; its final frame is the static and its timeline is the motion (`src/render_motion.js`). The AI and UX/UI versions use the same template.

### Note for the motion option (5 lines, Spanish)
1. Las clases de Coderhouse pasan después del trabajo; por eso el titular convierte la clase en un "after office" que termina en un laburo nuevo.
2. Abre con las líneas del horizonte; el sol sale entre ellas mientras el titular entra a 120 bpm y una cinta de texto recorre las zonas que tapa Reels.
3. Funciona sin sonido: todo el mensaje está escrito y el cuadro final queda fijo casi 4 segundos; solo se mueven las cintas.
4. Usé el sistema actual de la marca: logo arriba a la izquierda, globo de CTA como único botón lleno y las herramientas en pills de contorno.
5. El sol es el único gradiente y nace desde abajo; en 9:16 el mensaje queda fuera de la interfaz de Reels y el 1:1 usa el mismo montaje.

### Note for the statics option (5 lines, Spanish)
1. Las clases de Coderhouse pasan después del trabajo; por eso el titular convierte la clase en un "after office" que termina en un laburo nuevo.
2. Usé el sistema actual de la marca: logo arriba a la izquierda, globo de CTA como único botón lleno y las herramientas en pills de contorno.
3. El sol sale detrás de las líneas del horizonte, el concepto de la marca; es el único gradiente y nace desde el borde inferior.
4. Hightide solo en mayúsculas para el titular y Jakarta con ss02 para la información; en 9:16 el mensaje queda fuera de la interfaz de Reels.
5. Lo revisé al tamaño del celular: el titular, las herramientas y la acción se leen sin hacer zoom.

## Previous: motion v2, "the seal"
Superseded by v3; kept in `out/final/previous_v2/`: `apellido_coderhouse_afteroffice_9x16.mp4` (1080×1920, main) and `_1x1.mp4` (1080×1080), H.264 High, 60 fps, 9.0 s, no audio track, plus `nota.txt`. v1 (30 fps, no seal) stays in `out/` as `B_motion_*.mp4`.

**References and what was taken from each**
| Reference | Why it works | What we took | What we left |
|---|---|---|---|
| Orbiting mark | One small object in a big empty field, turning: the eye has nowhere else to go. | The open: a small sun with its text ring tilted like an orbit. | Nothing extra; restraint is the point. |
| Circular text badge (duotone crowd) | Text on a circle reads as a seal or a record label, and turning text loops forever without getting boring. | The seal: "AFTER OFFICE · DATA ANALYTICS · EN VIVO · ONLINE ·" around a sun, turning at 28°/s; it also fills the empty sunrise in the layout. | The photo and duotone: no real footage, and stock would weaken the system. |
| Kinetic type (weekly stats series) | Each word gets its own moment, and the rhythm makes the hierarchy. | Words land on half-beats; LABURO and NUEVO. land with a little overshoot and NUEVO. gets a full beat. | The warped, scattered type: Coderhouse's grid and Hightide stay straight. |
| Chrome logo with scanlines | Light and material make flat type feel premium. | Only the lesson that light leads: the sunrise is the light move. | Chrome, scanlines and linear light sweeps: the brand allows radial gradients from the bottom only. |

**Timeline (120 bpm)**
- 0–0.45 s: the sun pops in the centre. 0.2–1.6 s: the text ring fades in tilted 74° (an orbit), spins fast, then turns to face camera.
- 1.5–2.6 s: the seal travels to its place and grows to full size. Logo and tag at 1.6–1.7 s.
- Headline at 2.0, 2.25, 2.5 / 3.0, 3.25, 3.5 / 4.0, 4.5 s. Sunrise 2.5–4.8 s.
- Copy 4.75 s, pills 5.0, 5.25, 5.5 s, "Sacá tu lugar" 5.75 s. The message is complete at 6.1 s and holds to 9 s; only the seal keeps turning.

**Seal placement:** 1:1, 296 px at (980, 888), right of the copy and above the pills. 9:16, 310 px at (859, 972), with the copy narrowed to 600 px to make room; inside the Reels safe zone.

**How it's made:** `src/motion2.py` builds the animated pages from the B statics and `src/render_motion.js` renders them at 60 fps and encodes with ffmpeg.

### Note for the motion option (5 lines, Spanish)
1. Las clases de Coderhouse pasan después del trabajo; por eso el titular convierte la clase en un "after office" que termina en un laburo nuevo.
2. Abre con un sol en órbita: su anillo de texto gira de frente, se vuelve un sello y se ubica en el aviso mientras el titular entra a 120 bpm.
3. Funciona sin sonido: todo el mensaje está escrito y el cuadro final queda fijo casi 3 segundos; solo el sello sigue girando.
4. Usé el sistema de anuncios actual de la marca (logo, globo de CTA, herramientas en pills) y el gradiente sale desde el borde inferior.
5. En 9:16 todo el mensaje queda fuera de la interfaz de Reels; el 1:1 usa el mismo montaje y los mismos tiempos.

### Route A, kept for the interview
The line-up route was developed further before B was chosen: 1:1, 4:5, 9:16, AI and UX/UI line-ups, "SQL b2b Python" and a five-slide carousel. Those files carry `A-lineup` in their names.

## Open items
- Course name, data and CTA are invented for the test: confirm them against the brief.
- Replace "apellido" in the file names with your surname.
- Send only the three B files (`apellido_coderhouse_afteroffice_1x1/4x5/9x16.png`) unless the brief asks for more.
