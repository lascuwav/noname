# District 420 — Instagram redesign

- `out/` — export-ready assets: 12 posts (1080×1350 JPG), 5 stories (1080×1920 JPG), profile picture and 5 highlight covers (1080×1080 PNG).
- `src/assets.js` — every asset drawn as SVG in the v2 identity. `src/render.html` draws them; `node src/shoot.cjs out` exports them (add an asset id to export only one).
- `site/index.html` — the client presentation (published as the "District 420 Instagram" artifact). To rebuild it locally, copy `out/*` into `site/img/` and the current-profile crops into `site/img/before/` (kept out of git: they are the client's existing posts).

Photographs are generated placeholders for a shoot of the room and the artist.

- `film/` — the showcase film: `film.html` sets every frame from a timeline; serve `district-420/instagram/` on port 8765 and run `node film/film.cjs <frames-dir> <out.mp4>` (needs ffmpeg).
