# AFTER OFFICE · Coderhouse (spec campaign, design test)

**Status: submitting the motion option (14 Dec 2026).** Send `out/final/motion/`: the two MP4s and `nota.txt`. The B statics in `out/final/` stay locked as the alternative. Route B is final. The submission is in `out/final/` (kept local): the three PNGs (1200×1200, 960×1200, 1080×1920, sRGB, no transparency), `nota.txt` with the five lines, and `SHA256SUMS`. Don't re-run `build.py` into these files; any change starts a new version.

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

## Motion version (option B of the test)
Made from the locked B statics, in `out/final/motion/` (kept local): `apellido_coderhouse_afteroffice_9x16.mp4` (1080×1920, main) and `_1x1.mp4` (1080×1080), H.264 High, 30 fps, 9.0 s, no audio track, plus `nota.txt`.

- **Rhythm:** a 120 bpm grid (0.5 s per beat), like an after. ESTE / AFTER / OFFICE land on beats 1–3 at 0.5, 1.0 and 1.5 s. TERMINA / EN / UN / LABURO / NUEVO. land at 2.0, 2.5, 2.75, 3.0 and 3.5 s.
- **Sunrise:** the gradient rises from the bottom edge from 2.0 to 4.6 s, behind the second half of the headline.
- **Close:** the line of copy at 4.0 s, the pills at 4.5, 4.75 and 5.0 s, and "Sacá tu lugar" at 5.5 s. The full frame holds from 5.8 to 9 s (more than the 2 s required).
- **Silent by design:** every message is on screen; nothing depends on sound.
- **How it's made:** `src/motion.py` turns the B pages into animated pages, and `src/render_motion.js` steps the timeline frame by frame and encodes with ffmpeg.

### Note for the motion option (5 lines, Spanish)
1. Las clases de Coderhouse pasan después del trabajo; por eso el titular convierte la clase en un "after office" que termina en un laburo nuevo.
2. El montaje va a 120 bpm, como un after: cada palabra entra en un tiempo y el sol sale desde el borde inferior detrás de "termina en un laburo nuevo".
3. Funciona sin sonido: todo el mensaje está escrito y el cuadro final, con las herramientas y el CTA, queda fijo más de 3 segundos.
4. Usé el sistema de anuncios actual de la marca: logo arriba a la izquierda, globo de CTA arriba a la derecha y las herramientas en pills abajo.
5. En 9:16 todo el mensaje queda fuera de la interfaz de Reels; el 1:1 usa el mismo montaje y los mismos tiempos.

### Route A, kept for the interview
The line-up route was developed further before B was chosen: 1:1, 4:5, 9:16, AI and UX/UI line-ups, "SQL b2b Python" and a five-slide carousel. Those files carry `A-lineup` in their names.

## Open items
- Course name, data and CTA are invented for the test: confirm them against the brief.
- Replace "apellido" in the file names with your surname.
- Send only the three B files (`apellido_coderhouse_afteroffice_1x1/4x5/9x16.png`) unless the brief asks for more.
