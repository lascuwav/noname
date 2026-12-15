// Builds PERDÓN® wordmark as outlined SVG. Accent of Ó is drawn as a rose thorn.
const o = require('opentype.js');
const fs = require('fs');
const F = o.loadSync(__dirname + '/../assets/fonts/InstrumentSerif-Regular.ttf'); // Regular
const letters = 'PERDON';
const track = [0, -6, -4, -10, 6, 0]; // per-letter optical kerning after glyph (font units)
let x = 0, d = '', oX = 0;
for (let i = 0; i < letters.length; i++) {
  const g = F.charToGlyph(letters[i]);
  if (i > 0) x += F.getKerningValue(F.charToGlyph(letters[i - 1]), g);
  if (letters[i] === 'O') oX = x;
  d += g.getPath(x, 0, 1000).toPathData(2);
  x += g.advanceWidth + track[i];
}
const width = x;
// Thorn: sits where the acute accent would (over O, centre ~ oX+300, y 760..950 font units => svg y -760..-950)
function thorn(cx, base, h) {
  // local coords: origin at base-left, thorn rises to upper right, tip hooks slightly
  const p = (u, v) => `${(cx + u * h).toFixed(1)} ${(base - v * h).toFixed(1)}`;
  return `M${p(-0.34, 0.0)} C${p(-0.16, 0.06)} ${p(-0.02, 0.42)} ${p(0.34, 1.0)} ` + // outer edge sweeps up to a hooked tip
         `C${p(0.16, 0.70)} ${p(0.12, 0.36)} ${p(0.16, 0.0)} ` +                      // inner edge, concave
         `C${p(0.02, 0.05)} ${p(-0.20, 0.05)} ${p(-0.34, 0.0)} Z`;                    // base, cupped like a thorn torn from the stem
}
const oCenter = oX + 270;
const T = thorn(oCenter, -784, 190);
// ® small, top-aligned with cap height
const R = F.charToGlyph('®');
const rScale = 0.20;
const rx = width + 18;
const rbb = R.getPath(rx, 0, 1000 * rScale).getBoundingBox();
const dy = -720 - rbb.y1; // top-align with cap height
const rd = R.getPath(rx, dy, 1000 * rScale).toPathData(2);
const full = width + 18 + (rbb.x2 - rbb.x1) + 10;
const vb = `-10 -985 ${full + 20} 1010`;
const svg = (fill, withR = true) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" fill="${fill}"><path d="${d}"/><path d="${T}"/>${withR ? `<path d="${rd}"/>` : ''}</svg>`;
fs.writeFileSync(__dirname + '/../assets/logo/wordmark-cereza.svg', svg('#C8102E'));
fs.writeFileSync(__dirname + '/../assets/logo/wordmark-negro.svg', svg('#0E0B0B'));
fs.writeFileSync(__dirname + '/../assets/logo/wordmark-blanco.svg', svg('#F4EFE6'));
fs.writeFileSync(__dirname + '/../assets/logo/wordmark-current.svg', svg('currentColor'));
fs.writeFileSync(__dirname + '/../assets/logo/thorn.svg', `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${oCenter - 80} -990 200 240" fill="currentColor"><path d="${T}"/></svg>`);
console.log('ok', vb);
