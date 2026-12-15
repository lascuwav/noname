# District 420 — client proposal

Spanish proposal page: what the client receives, examples, prices, process.

- `src/prop.js` — flat proofs of the deliverables (needs `../../instagram/src/assets.js`).
- `src/prop-render.html` + `src/prop-shoot.cjs` — render them at 2x into `site/img/` (`node src/prop-shoot.cjs`).
- `site/index.html` — the proposal. **Prices, studio, contact and terms live in the `CONFIG` block at the top.**
- `src/pdf.cjs` — PDF, one page per section: serve `site/` (`python3 -m http.server 8766`) then
  `node src/pdf.cjs http://127.0.0.1:8766/index.html ../deliver/District420_Propuesta.pdf`.

`site/img/ig`, `site/img/phone.png` and `site/media/` are copied from the Instagram work (`../instagram/site/img`, `../deliver/…mp4`); images are gitignored.
