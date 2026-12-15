// PERDÓN® wordmark → outlined SVG (Bodoni Moda, opsz 96, Black). Requires opentype.js.
const o = require('opentype.js'), fs = require('fs'), path = require('path');
const A = p => path.join(__dirname, '..', 'assets', p);
const SMALL = process.argv[2] === 'small';   // opsz 11 cut for sizes under ~40 mm
const F = o.loadSync(A(SMALL ? 'fonts/BodoniModa-11-Black.ttf' : 'fonts/BodoniModa-96-Black.ttf'));
const k = 1000 / F.unitsPerEm;            // draw at 1000 units per em
const track = SMALL ? 10 : -18;                        // tight: serifs almost kiss
const paths = [];
let x = 0, prev = null;
for (const ch of 'PERDÓN') {
  const g = F.charToGlyph(ch);
  if (prev) x += F.getKerningValue(prev, g) * k + track;
  paths.push(g.getPath(x, 0, 1000));
  x += g.advanceWidth * k; prev = g;
}
// small ® top-aligned to the cap height
const FR = o.loadSync(A('fonts/BodoniModa-11-Black.ttf')); // ® always from the sturdy cut
const cap = F.tables.os2.sCapHeight * k, R = FR.charToGlyph('®'), rs = 240;
const rb = R.getPath(0, 0, rs).getBoundingBox();
const rPath = R.getPath(x + 16 - rb.x1, -cap - rb.y1, rs);
paths.push(rPath);
const box = { x1: Infinity, y1: Infinity, x2: -Infinity, y2: -Infinity };
for (const p of paths) { const b = p.getBoundingBox(); box.x1 = Math.min(box.x1, b.x1); box.y1 = Math.min(box.y1, b.y1); box.x2 = Math.max(box.x2, b.x2); box.y2 = Math.max(box.y2, b.y2); }
const vb = [box.x1, box.y1, box.x2 - box.x1, box.y2 - box.y1].map(v => Math.round(v)).join(' ');
const d = paths.map(p => p.toPathData(2)).join('');
for (const [n, c] of [['cereza', '#C8102E'], ['negro', '#0E0B0B'], ['roto', '#F4EFE6']])
  fs.writeFileSync(A(`logo/perdon${SMALL ? '-small' : ''}-${n}.svg`), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" fill="${c}"><path d="${d}"/></svg>\n`);
console.log('viewBox', vb);
