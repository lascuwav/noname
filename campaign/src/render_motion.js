// Render an animated page frame by frame and encode it as H.264 MP4 (no audio).
// node render_motion.js <page.html> <out.mp4> <w> <h> [outW outH] [seconds=9] [fps=30]
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const [, , page, out, w, h, ow, oh, secs = '9', fps = '30'] = process.argv;
(async () => {
  const dir = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'frames-'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h } });
  await p.goto('file://' + path.resolve(page));
  await p.waitForSelector('body[data-ready]');
  const n = Math.round(+secs * +fps);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => render(t), i / +fps);
    await p.screenshot({ path: path.join(dir, `f${String(i).padStart(4, '0')}.png`) });
  }
  await b.close();
  const scale = ow ? ['-vf', `scale=${ow}:${oh}:flags=lanczos`] : [];
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', fps, '-i', path.join(dir, 'f%04d.png'), ...scale,
    '-c:v', 'libx264', '-preset', process.env.PRESET || 'slow', '-crf', process.env.CRF || '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-movflags', '+faststart', '-an', out]);
  fs.rmSync(dir, { recursive: true });
  console.log('wrote', out, n, 'frames');
})();
