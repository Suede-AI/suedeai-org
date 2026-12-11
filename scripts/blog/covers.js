// node covers.js covers.json outdir
const { chromium } = require('playwright');
const fs = require('fs');
const [jsonPath, outDir] = process.argv.slice(2);
const items = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const mark = 'data:image/png;base64,' + fs.readFileSync(require('path').join(__dirname, '../../assets/img/suede-mark-96.png')).toString('base64');
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const page = (it) => `<!doctype html><html><head>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..800&family=JetBrains+Mono:wght@400..600&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;font-family:Inter,system-ui,sans-serif;background:#fafbfd;color:#17142f;overflow:hidden;position:relative}
.glow{position:absolute;width:760px;height:760px;right:-160px;top:-260px;background:radial-gradient(circle,rgba(196,188,255,.75),rgba(250,251,253,0) 68%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ecebf3 1px,transparent 1px),linear-gradient(90deg,#ecebf3 1px,transparent 1px);background-size:40px 40px;mask-image:linear-gradient(90deg,rgba(0,0,0,.55),transparent 60%)}
.wrap{position:absolute;inset:0;padding:64px 64px 56px;display:grid;grid-template-columns:1fr 430px;gap:48px}
.left{display:flex;flex-direction:column;min-width:0}
.pill{align-self:flex-start;padding:8px 16px;border-radius:999px;background:#fff;border:1px solid #dedde7;color:#4b4288;font-weight:600;font-size:22px}
h1{margin-top:28px;font-size:${it.size}px;line-height:1.04;letter-spacing:-0.045em;font-weight:620}
.foot{margin-top:auto;display:flex;align-items:center;gap:14px;font-size:22px;color:#4d4866}
.foot img{width:44px;height:44px}
.foot b{color:#17142f;font-weight:650}
.card{align-self:center;background:#17142f;border-radius:18px;padding:26px 28px 30px;box-shadow:0 30px 60px -20px rgba(23,20,47,.45)}
.dots{display:flex;gap:8px;margin-bottom:22px}.dots i{width:12px;height:12px;border-radius:50%;background:#4a4566}
.line{font-family:'JetBrains Mono',monospace;font-size:19px;line-height:1.75;color:#d9d6f5;white-space:pre;overflow:hidden;text-overflow:ellipsis}
.line:last-child{color:#c4bcff}
</style></head><body><div class="glow"></div><div class="grid"></div>
<div class="wrap"><div class="left"><span class="pill">${esc(it.eyebrow)}</span><h1>${esc(it.h1)}</h1>
<div class="foot"><img src="${mark}" alt=""><span><b>Suede</b> blog · suedeai.org</span></div></div>
<div class="card"><div class="dots"><i></i><i></i><i></i></div>${it.lines.map(l=>`<div class="line">${esc(l)}</div>`).join('')}</div></div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const it of items) {
    await p.setContent(page(it), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const h = await p.$eval('h1', el => el.getBoundingClientRect().bottom);
    const f = await p.$eval('.foot', el => el.getBoundingClientRect().top);
    if (h > f - 20) console.log('TIGHT', it.slug, h, f);
    await p.screenshot({ path: `${outDir}/${it.slug}.png` });
  }
  await b.close();
})();
