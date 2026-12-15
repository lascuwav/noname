// Marker scrawl generator.
// Takes single-stroke (Hershey / EMS) glyph skeletons, loosens them like fast handwriting
// (per-letter scale, slant, baseline wobble, hand tremor) and inks them with perfect-freehand.
// Usage: const { scrawl } = require('./scrawl'); scrawl('perdón', { font: 'EMSAllure', seed: 3 })
const fs = require('fs');
const path = require('path');
const { getStroke } = require('perfect-freehand');

const FONT_DIR = path.dirname(require.resolve('hersheytext/package.json')) + '/svg_fonts/';
const cache = {};
function loadFont(name) {
  if (cache[name]) return cache[name];
  const s = fs.readFileSync(FONT_DIR + name + '.svg', 'utf8');
  const glyphs = {};
  for (const m of s.matchAll(/<glyph\b([^>]*)\/?>/g)) {
    const a = m[1];
    const u = (a.match(/unicode="([^"]*)"/) || [])[1];
    if (u === undefined) continue;
    const adv = +((a.match(/horiz-adv-x="([^"]*)"/) || [])[1] || 400);
    const d = (a.match(/\sd="([^"]*)"/) || [])[1] || '';
    const strokes = [];
    for (const seg of d.split('M').map(t => t.trim()).filter(Boolean)) {
      const nums = seg.replace(/L/g, ' ').trim().split(/[\s,]+/).map(Number);
      const pts = [];
      for (let i = 0; i + 1 < nums.length; i += 2) pts.push([nums[i], -nums[i + 1]]); // y down
      if (pts.length) strokes.push(pts);
    }
    glyphs[u.replace('&quot;', '"').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'")] = { adv, strokes };
  }
  return (cache[name] = glyphs);
}

function rng(seed) { let t = seed >>> 0; return () => { t += 0x6D2B79F5; let r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; }; }

// Catmull-Rom densify so the skeleton reads as a continuous hand movement
function smooth(pts, n = 6) {
  if (pts.length < 3) return pts;
  const out = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
    for (let k = 0; k < n; k++) {
      const t = k / n, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map(j => 0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)));
    }
  }
  out.push(pts[pts.length - 1]);
  return out;
}

function toPath(poly) {
  if (!poly.length) return '';
  const r = v => v.toFixed(1);
  let d = `M${r(poly[0][0])} ${r(poly[0][1])}`;
  for (let i = 1; i < poly.length; i++) {
    const [x0, y0] = poly[i], [x1, y1] = poly[(i + 1) % poly.length];
    d += ` Q${r(x0)} ${r(y0)} ${r((x0 + x1) / 2)} ${r((y0 + y1) / 2)}`;
  }
  return d + 'Z';
}

function scrawl(text, o = {}) {
  const opt = Object.assign({ font: 'EMSAllure', seed: 1, size: 9, thinning: 0.35, track: 0, wobble: 22, scaleVar: 0.22, slant: -0.12, tremor: 3.5, xStretch: 1.15, accent: null }, o);
  const G = loadFont(opt.font), R = rng(opt.seed);
  let x = 0;
  const inked = [];
  const box = { x1: Infinity, y1: Infinity, x2: -Infinity, y2: -Infinity };
  const chars = [...text];
  chars.forEach((ch, idx) => {
    let base = ch, accent = false;
    if ('áéíóú'.includes(ch)) { base = 'aeiou'['áéíóú'.indexOf(ch)]; accent = true; }
    if (ch === ' ') { x += opt.space || 330; return; }
    const g = G[base]; if (!g) { x += 300; return; }
    const sy = 1 + (R() - 0.5) * 2 * opt.scaleVar, sx = opt.xStretch * (1 + (R() - 0.5) * opt.scaleVar);
    const dy = (R() - 0.5) * 2 * opt.wobble, rot = (R() - 0.5) * 0.12;
    const tf = ([px, py]) => {
      let X = px * sx, Y = py * sy;
      X += -Y * opt.slant;                                     // slant
      const c = Math.cos(rot), s = Math.sin(rot);
      return [x + X * c - Y * s, dy + X * s + Y * c];
    };
    const strokes = g.strokes.map(st => st.map(tf));
    if (accent) {                                                 // quick flick, drawn after the word
      const top = Math.min(...strokes.flat().map(p => p[1]));
      const cx = x + g.adv * sx * 0.55;
      const a = opt.accent || { len: 150, ang: -0.95, gap: 55 };
      const x0 = cx - 20, y0 = top - a.gap;
      strokes.push([[x0, y0], [x0 + Math.cos(a.ang) * a.len * 0.5, y0 + Math.sin(a.ang) * a.len * 0.5], [x0 + Math.cos(a.ang - 0.12) * a.len, y0 + Math.sin(a.ang - 0.12) * a.len]]);
    }
    for (const st of strokes) {
      let pts = smooth(st, 8);
      const ph = R() * 10;
      pts = pts.map(([px, py], i) => [px + Math.sin(i * 0.21 + ph) * opt.tremor, py + Math.cos(i * 0.17 + ph) * opt.tremor]);
      const len = pts.length;
      const input = pts.map(([px, py], i) => [px, py, 0.55 + 0.45 * Math.sin(Math.PI * Math.min(1, (i + 1) / len))]);
      const outline = getStroke(input, { size: opt.size * 10, thinning: opt.thinning, smoothing: 0.6, streamline: 0.35, simulatePressure: false, start: { taper: 0, cap: true }, end: { taper: opt.size * 4, cap: true } });
      for (const [px, py] of outline) { box.x1 = Math.min(box.x1, px); box.y1 = Math.min(box.y1, py); box.x2 = Math.max(box.x2, px); box.y2 = Math.max(box.y2, py); }
      inked.push(toPath(outline));
    }
    x += g.adv * sx + opt.track;
  });
  return { d: inked.join(' '), box };
}

function svg(res, fill, pad = 20) {
  const { box } = res;
  const vb = [box.x1 - pad, box.y1 - pad, box.x2 - box.x1 + pad * 2, box.y2 - box.y1 + pad * 2].map(v => Math.round(v)).join(' ');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}"><path fill="${fill}" d="${res.d}"/></svg>\n`;
}

// free gestures: loose circle around something, scribbled strike-through, arrow
function ink(polys, o = {}) {
  const opt = Object.assign({ size: 3.1, thinning: 0.3, tremor: 3, seed: 1 }, o), R = rng(opt.seed);
  const box = { x1: Infinity, y1: Infinity, x2: -Infinity, y2: -Infinity }, out = [];
  for (const st of polys) {
    let pts = smooth(st, 8); const ph = R() * 10;
    pts = pts.map(([px, py], i) => [px + Math.sin(i * 0.21 + ph) * opt.tremor, py + Math.cos(i * 0.17 + ph) * opt.tremor]);
    const outline = getStroke(pts.map(p => [p[0], p[1], 0.7]), { size: opt.size * 10, thinning: opt.thinning, smoothing: 0.6, streamline: 0.35, simulatePressure: false, end: { taper: opt.size * 4 } });
    for (const [px, py] of outline) { box.x1 = Math.min(box.x1, px); box.y1 = Math.min(box.y1, py); box.x2 = Math.max(box.x2, px); box.y2 = Math.max(box.y2, py); }
    out.push(toPath(outline));
  }
  return { d: out.join(' '), box };
}
function loop(w, h, seed = 1, turns = 1.18) {
  const R = rng(seed), pts = [], n = 40;
  for (let i = 0; i <= n * turns; i++) { const a = -2.2 + (i / n) * Math.PI * 2; const k = 1 + (R() - 0.5) * 0.05 + i * 0.0018; pts.push([Math.cos(a) * w / 2 * k, Math.sin(a) * h / 2 * k]); }
  return [pts];
}
function strike(w, h, seed = 1, passes = 5) {
  const R = rng(seed), pts = [];
  for (let i = 0; i <= passes; i++) { const x = (i % 2 ? w : 0) + (R() - 0.5) * w * 0.1; pts.push([x, (i / passes - 0.5) * h * 0.8 + (R() - 0.5) * h * 0.15]); }
  return [pts];
}
function arrow(len, seed = 1) {
  const R = rng(seed);
  const body = [[0, 0], [len * 0.35, -len * 0.06 + (R() - .5) * 10], [len * 0.7, -len * 0.04], [len, 0]];
  const head = [[len - len * 0.18, -len * 0.14], [len, 0], [len - len * 0.2, len * 0.1]];
  return [body, head];
}
module.exports = { scrawl, svg, loadFont, ink, loop, strike, arrow };

if (require.main === module) {
  // CLI: node scrawl.js "texto" out.svg [seed] [font] [fill]
  const [t, out, seed = 1, font = 'EMSAllure', fill = '#0E0B0B'] = process.argv.slice(2);
  fs.writeFileSync(out, svg(scrawl(t, { seed: +seed, font }), fill));
}
