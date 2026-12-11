const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const repo=require('path').resolve(__dirname, '../..');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:800}});
await c.route('https://suedeai.org/**',async r=>{const u=new URL(r.request().url());let p=decodeURIComponent(u.pathname);if(p.endsWith('/'))p+='index.html';const f=path.join(repo,p);if(fs.existsSync(f)){const ext=path.extname(f);const t={'.html':'text/html','.css':'text/css','.js':'application/javascript','.png':'image/png','.webp':'image/webp'}[ext]||'application/octet-stream';r.fulfill({status:200,contentType:t,body:fs.readFileSync(f)})}else r.fulfill({status:404,body:''})});
for(const u of process.argv.slice(2)){const p=await c.newPage();await p.goto('https://suedeai.org'+u,{waitUntil:'load'});
const res=await p.evaluate(()=>{const W=document.documentElement.clientWidth;const out=[];for(const el of document.querySelectorAll('main *')){const r=el.getBoundingClientRect();if(r.right>W+1&&r.width>0){out.push((el.className||el.tagName)+' '+Math.round(r.right))}}return out.slice(0,8)});console.log(u,res);await p.close()}
await b.close()})();
