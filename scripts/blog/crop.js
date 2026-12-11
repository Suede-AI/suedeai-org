const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const repo=require('path').resolve(__dirname, '../..');
const types = {'.html':'text/html','.css':'text/css','.js':'application/javascript','.png':'image/png','.svg':'image/svg+xml','.webp':'image/webp','.json':'application/json'};
const jobs = JSON.parse(process.argv[2]);
(async () => {
  const b = await chromium.launch();
  for (const [pth, sel, out, w] of jobs) {
    const ctx = await b.newContext({viewport:{width:w,height:900}});
    await ctx.route('**/*', async r => {
      const u = new URL(r.request().url());
      if (u.hostname !== 'suedeai.org') { if (u.hostname.includes('fonts.g')) return r.continue(); return r.abort(); }
      let p = path.join(repo, decodeURIComponent(u.pathname));
      if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
      if (!fs.existsSync(p)) return r.fulfill({status:404, body:'nf'});
      r.fulfill({status:200, contentType: types[path.extname(p)]||'application/octet-stream', body: fs.readFileSync(p)});
    });
    const pg = await ctx.newPage();
    await pg.goto('https://suedeai.org'+pth, {waitUntil:'load'});
    await pg.evaluate(()=>document.querySelectorAll('.inv-sec,.inv-strip,.inv-nums,.inv-pipe,.inv-versus,.rv').forEach(n=>n.classList.add('in')));
    await pg.waitForTimeout(800);
    const el = pg.locator(sel).first();
    await el.scrollIntoViewIfNeeded(); await pg.waitForTimeout(400);
    await el.screenshot({path: out});
    console.log(out, await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth));
    await ctx.close();
  }
  await b.close();
})();
