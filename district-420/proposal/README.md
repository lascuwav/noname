# District 420 — client proposal

Spanish proposal page: the idea, why this identity, before/after Instagram, the club pieces and what the client receives. No prices.

- `src/prop.js` — flat proofs of the deliverables (needs `../../instagram/src/assets.js`).
- `src/prop-render.html` + `src/prop-shoot.cjs` — render them at 2x into `site/img/` (`node src/prop-shoot.cjs`).
- `site/index.html` — the proposal.
- `src/pdf.cjs` — PDF, one page per section: serve `site/` (`python3 -m http.server 8766`) then
  `node src/pdf.cjs http://127.0.0.1:8766/index.html ../deliver/District420_Identidad.pdf`.

`site/img/ig`, `site/img/phone.png` and `site/media/` are copied from the Instagram work (`../instagram/site/img`, `../deliver/…mp4`); images are gitignored.
Knolling layouts (knollPrint, knollObj), poster wall and the transparent monogram are PA entries in `src/prop.js`. `site/img/before.jpg` is the client's current profile (not in git); `site/img/after.png` is captured from the Instagram site.
