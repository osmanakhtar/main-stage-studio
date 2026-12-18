/* Stage frame (launch asset plan section 5, item 1): any 16:10 cue film into a 4:5 feed post.

   The film runs full width in the middle of a Stage Black frame. Above it: the cue line
   (Cue Red dot, "CUE 04 · AYESHA JOHAR") and the title. Below it: one caption and the address.
   The 16:10 sting closes every post and carries the mark, so the frame itself has no Tungsten:
   the film supplies the view's one accent. Type is drawn once as a still; ffmpeg lays the film into it.

     node stage-frame.js <spec.json> <cue-id> [<cue-id> ...]

   spec.json: { "outDir": "...", "cues": { "01": { "label", "title", "caption", "film", "poster" } } }
   film is a file in ../out-v6; poster is the second of the film to use for the cover image.
   Writes <outDir>/cue-<id>-4x5.mp4 (1080x1350, H.264, silent) and cue-<id>-cover.png. */
const { chromium } = require('/Users/osmanakhtar/workspace/scripts/node_modules/playwright');
const path = require('path');
const fs = require('fs');
const { execFileSync } = require('child_process');

const W = 1080, H = 1350, FILM_H = 675, FILM_Y = 340;
const OUT_V6 = path.join(__dirname, '..', 'out-v6');
const STING = path.join(OUT_V6, 'sting-16x10.mp4');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

const page = c => `<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Geist+Mono:wght@400;500&display=block" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;background:#12110F;color:#F3F1EC;overflow:hidden}
.cue{position:absolute;left:64px;top:72px;display:flex;align-items:center;gap:16px;font:500 24px/1 'Geist Mono',monospace;letter-spacing:.16em;text-transform:uppercase}
.cue i{width:14px;height:14px;border-radius:50%;background:#E5402A;flex:none}
h1{position:absolute;left:64px;right:64px;top:128px;height:${FILM_Y - 128 - 28}px;display:flex;align-items:flex-end;
   font-family:Archivo;font-variation-settings:"wdth" 125;font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-.01em}
.film{position:absolute;left:0;top:${FILM_Y}px;width:${W}px;height:${FILM_H}px;background:#1F1D1A}
.cap{position:absolute;left:64px;right:64px;top:${FILM_Y + FILM_H + 44}px;font:400 34px/1.3 Archivo;color:#F3F1EC;text-wrap:balance}
.foot{position:absolute;left:64px;right:64px;bottom:60px;font:500 20px/1 'Geist Mono',monospace;letter-spacing:.14em;color:#8C8981}
</style></head><body>
<div class="cue"><i></i><span>${esc(c.label)}</span></div>
<h1>${esc(c.title)}</h1>
<div class="film"></div>
<p class="cap">${esc(c.caption)}</p>
<div class="foot">mainstagestudio.co.uk</div>
</body></html>`;

(async () => {
  const [specPath, ...ids] = process.argv.slice(2);
  if (!specPath || !ids.length) throw new Error('usage: node stage-frame.js <spec.json> <cue-id> [...]');
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  const outDir = path.resolve(path.dirname(specPath), spec.outDir || '.');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  for (const id of ids) {
    const c = spec.cues[id];
    if (!c) throw new Error(`no cue ${id} in ${specPath}`);
    const film = path.join(OUT_V6, c.film);
    const frame = path.join(outDir, `.frame-${id}.png`);
    const p = await browser.newPage({ viewport: { width: W, height: H } });
    await p.setContent(page(c), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    // the title must sit above the film: fail loudly rather than ship type under the picture
    const over = await p.evaluate(() => { const h = document.querySelector('h1'); return h.scrollHeight > h.clientHeight + 2; });
    if (over) throw new Error(`cue ${id}: title is too long for the space above the film`);
    const capBottom = await p.evaluate(() => document.querySelector('.cap').getBoundingClientRect().bottom);
    if (capBottom > H - 100) throw new Error(`cue ${id}: caption runs into the footer`);
    await p.screenshot({ path: frame });
    await p.close();

    const out = path.join(outDir, `cue-${id}-4x5.mp4`);
    // film then sting, both scaled to the 1080x675 window, laid onto the still frame
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-loop', '1', '-i', frame, '-i', film, '-i', STING,
      '-filter_complex',
      `[1:v]scale=${W}:${FILM_H}:flags=lanczos,setsar=1,fps=30[a];[2:v]scale=${W}:${FILM_H}:flags=lanczos,setsar=1,fps=30[b];` +
      `[a][b]concat=n=2:v=1:a=0[f];[0:v][f]overlay=0:${FILM_Y}:shortest=1,scale=out_range=tv,format=yuv420p[v]`,
      '-map', '[v]', '-c:v', 'libx264', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-crf', '18', '-preset', 'slow', '-movflags', '+faststart', '-r', '30', out]);
    const cover = path.join(outDir, `cue-${id}-cover.png`);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(c.poster || 1), '-i', out, '-frames:v', '1', cover]);
    fs.unlinkSync(frame);
    console.log(`cue ${id}: ${path.relative(process.cwd(), out)}`);
  }
  await browser.close();
})().catch(e => { console.error(e.message); process.exit(1); });
