// Writes every hand-made mark of the identity to assets/hand/. Seeds are fixed so the marks are stable.
const { scrawl, svg, ink, loop, strike, arrow } = require('./scrawl');
const fs = require('fs'), path = require('path');
// stretch: the circle may be squashed to fit whatever it rings
const out = (n, r, fill, stretch) => fs.writeFileSync(path.join(__dirname, '../assets/hand', n + '.svg'), stretch ? svg(r, fill).replace('<svg ', '<svg preserveAspectRatio="none" ') : svg(r, fill));
const W = { font: 'EMSFelix', size: 3.1, thinning: 0.3, track: 30, xStretch: 1.25, scaleVar: 0.3, wobble: 34, tremor: 4.5 };
const C = { cereza: '#C8102E', negro: '#0E0B0B', roto: '#F4EFE6' };
const mark = scrawl('perdón', { ...W, seed: 14 });                       // the wordmark
for (const [k, v] of Object.entries(C)) out('perdon-' + k, mark, v);
const notes = { 'hora-0347': ['03:47', 3], 'lo-siento': ['lo siento.', 5], 'de-verdad': ['de verdad.', 8], 'pero': ['pero', 4], 'otra-vez': ['otra vez', 6], 'para-ti': ['para ti', 9], 'urgente': ['urgente', 2], 'ya': ['ya!', 7] };
for (const [n, [t, s]] of Object.entries(notes)) for (const [k, v] of Object.entries(C)) out(n + '-' + k, scrawl(t, { ...W, seed: s, track: /\d/.test(t) ? -110 : W.track }), v);
for (const [k, v] of Object.entries(C)) {
  out('circulo-' + k, ink(loop(1700, 760, 4), { seed: 4 }), v, true);
  out('tachon-' + k, ink(strike(1100, 240, 5, 6), { seed: 5 }), v);
  out('flecha-' + k, ink(arrow(1000, 3), { seed: 3 }), v);
}
// 100 veces: 20 lines × 5, every perdón with its own seed. The hand gets worse as the punishment goes on.
const rows = [];
let y = 0;
for (let i = 0; i < 20; i++) {
  let x = (i % 3) * 90, drift = (i % 2 ? 1 : -1) * 14;          // lines are not quite straight
  for (let j = 0; j < 5; j++) {
    const r = scrawl('perdón', { ...W, seed: 100 + i * 5 + j, scaleVar: 0.24 + i * 0.012, wobble: 28 + i * 2.2, slant: -0.12 - i * 0.006, tremor: 4 + i * 0.12 });
    rows.push(`<path transform="translate(${(x - r.box.x1).toFixed(0)} ${(y + j * drift).toFixed(0)})" d="${r.d}"/>`);
    x += r.box.x2 - r.box.x1 + 380 + (i * 7 + j * 13) % 160;
  }
  y += 1180;
}
for (const k of ['cereza', 'negro'])
  fs.writeFileSync(path.join(__dirname, '../assets/hand', 'cien-veces-' + k + '.svg'),
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -900 17200 ${y + 240}"><g fill="${C[k]}">${rows.join('')}</g></svg>`);
console.log('ok');
