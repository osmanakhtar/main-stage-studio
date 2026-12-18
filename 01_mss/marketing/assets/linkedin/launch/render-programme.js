/* Cue 03, the programme: a 9-slide 4:5 document post (cover, Review, six products, close).
   Reads cue-03-programme.md (the only place the copy and prices live) and writes
   cue-03-programme.pdf for LinkedIn plus cue-03-slide-<n>.png for checking and Instagram.

     node render-programme.js */
const { chromium } = require('/Users/osmanakhtar/workspace/scripts/node_modules/playwright');
const path = require('path');
const fs = require('fs');

const W = 1080, H = 1350;
const src = fs.readFileSync(path.join(__dirname, 'cue-03-programme.md'), 'utf8');
const meta = k => { const m = src.match(new RegExp('^' + k + ': (.+)$', 'm')); if (!m) throw new Error('missing ' + k); return m[1].trim(); };
const rows = src.split('\n').filter(l => /^\| \d\d \|/.test(l)).map(l => {
  const [no, name, line, price, terms] = l.split('|').slice(1, -1).map(s => s.trim());
  const p = price.match(/^(£[\d,.]+) ~~(£[\d,.]+)~~$/);
  if (!p) throw new Error('price not in "£founding ~~£target~~" form: ' + price);
  return { no, name, line, founding: p[1], target: p[2], terms };
});
if (rows.length !== 7) throw new Error(`expected 7 products, found ${rows.length}`);
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const total = rows.length + 2;

const SPIKE = `<svg class="spike" viewBox="0 0 40 40" fill="none"><path d="M5 17V5H17" stroke="#FFB21A" stroke-width="5" stroke-linecap="square"/><path d="M35 23V35H23" stroke="#FFB21A" stroke-width="5" stroke-linecap="square"/></svg>`;
const foot = n => `<div class="foot"><span>mainstagestudio.co.uk</span><span>${String(n).padStart(2, '0')} / ${String(total).padStart(2, '0')}</span></div>`;
const cue = `<div class="cue"><i></i><span>${esc(meta('cover-label'))}</span></div>`;

const slides = [
  `<section class="cover">${cue}${SPIKE}<h1>${esc(meta('cover-title'))}</h1>${foot(1)}</section>`,
  ...rows.map((r, i) => `<section>${cue}
    <p class="no">${r.no}${r.no === '01' ? ' · The way in' : ''}</p>
    <h2>${esc(r.name)}</h2>
    <p class="line">${esc(r.line)}</p>
    <div class="price"><span class="now">${r.founding}</span><s>${r.target}</s></div>
    <p class="terms">${esc(r.terms)}</p>${foot(i + 2)}</section>`),
  `<section class="close">${cue}<h3>${esc(meta('close-title'))}</h3><p class="cta">${esc(meta('close-cta'))}</p><p class="url">${esc(meta('close-url'))}</p>${foot(total)}</section>`,
];

const html = `<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Geist+Mono:wght@400;500&display=block" rel="stylesheet">
<style>
@page{size:${W}px ${H}px;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#12110F;color:#F3F1EC}
section{position:relative;width:${W}px;height:${H}px;overflow:hidden;page-break-after:always;background:#12110F}
.cue{position:absolute;left:72px;top:80px;display:flex;align-items:center;gap:16px;font:500 24px/1 'Geist Mono',monospace;letter-spacing:.16em;text-transform:uppercase}
.cue i{width:14px;height:14px;border-radius:50%;background:#E5402A;flex:none}
.foot{position:absolute;left:72px;right:72px;bottom:72px;display:flex;justify-content:space-between;font:500 20px/1 'Geist Mono',monospace;letter-spacing:.14em;color:#8C8981}
.display{font-family:Archivo;font-variation-settings:"wdth" 125;font-weight:800;letter-spacing:-.01em}
.cover h1{position:absolute;left:72px;right:72px;bottom:200px;font-family:Archivo;font-variation-settings:"wdth" 125;font-weight:800;font-size:88px;line-height:1.02;letter-spacing:-.01em;text-wrap:balance}
.cover .spike{position:absolute;left:72px;top:200px;width:120px;height:120px}
.no{position:absolute;left:72px;top:250px;font:500 28px/1 'Geist Mono',monospace;letter-spacing:.14em;color:#8C8981;text-transform:uppercase}
h2{position:absolute;left:72px;right:72px;top:310px;font-family:Archivo;font-variation-settings:"wdth" 125;font-weight:800;font-size:132px;line-height:1;letter-spacing:-.015em}
.line{position:absolute;left:72px;right:120px;top:500px;font:400 46px/1.25 Archivo;text-wrap:balance}
.price{position:absolute;left:72px;bottom:300px;display:flex;align-items:baseline;gap:28px;font-family:'Geist Mono',monospace;font-weight:500}
.price .now{font-size:96px;letter-spacing:-.02em}
.price s{font-size:44px;color:#8C8981;text-decoration-thickness:3px}
.terms{position:absolute;left:72px;right:72px;bottom:220px;font:500 26px/1.3 'Geist Mono',monospace;letter-spacing:.1em;color:#8C8981;text-transform:uppercase}
.close h3{position:absolute;left:72px;right:72px;top:260px;font:400 50px/1.25 Archivo;text-wrap:balance}
.close .cta{position:absolute;left:72px;right:72px;bottom:300px;font-family:Archivo;font-variation-settings:"wdth" 125;font-weight:800;font-size:72px;line-height:1.05;text-wrap:balance}
.close .url{position:absolute;left:72px;bottom:220px;font:500 30px/1 'Geist Mono',monospace;letter-spacing:.1em;color:#FFB21A}
</style></head><body>${slides.join('\n')}</body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  // nothing may overflow its slide or run into the footer
  const bad = await p.evaluate(() => [...document.querySelectorAll('section')].flatMap((s, i) => {
    const sb = s.getBoundingClientRect(), fb = s.querySelector('.foot').getBoundingClientRect();
    return [...s.querySelectorAll('h1,h2,h3,.line,.price,.terms,.cta,.url')].filter(e => {
      const r = e.getBoundingClientRect(); return r.right > sb.right - 60 || r.bottom > fb.top - 24;
    }).map(e => `slide ${i + 1}: ${e.className || e.tagName}`);
  }));
  const overlap = await p.evaluate(() => [...document.querySelectorAll('section')].flatMap((s, i) => {
    const l = s.querySelector('.line'), pr = s.querySelector('.price');
    return l && pr && l.getBoundingClientRect().bottom > pr.getBoundingClientRect().top - 40 ? [`slide ${i + 1}: line runs into price`] : [];
  }));
  if (bad.length || overlap.length) throw new Error('layout: ' + [...bad, ...overlap].join('; '));
  const secs = await p.$$('section');
  for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: path.join(__dirname, `cue-03-slide-${i + 1}.png`) });
  await p.pdf({ path: path.join(__dirname, 'cue-03-programme.pdf'), width: `${W}px`, height: `${H}px`, printBackground: true });
  await b.close();
  console.log(`cue 03: ${secs.length} slides, cue-03-programme.pdf`);
})().catch(e => { console.error(e.message); process.exit(1); });
