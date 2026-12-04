// Local snapshot: updates require editing content/accomplishments.json.
// Entry dates stay in the JSON as provenance; no surface publishes them.
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const data = JSON.parse(read('content/accomplishments.json'));
const targets = JSON.parse(read('content/accomplishments-targets.json'));
const esc = value => value.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const start = '<!-- accomplishments:start -->';
const end = '<!-- accomplishments:end -->';

const partners = `<ul class="accomplishments-partners">${data.visuals.partners.map(p => `<li><a class="accomplishments-partner" href="${esc(p.url)}"><img src="${esc(p.image)}" alt="" width="42" height="42" loading="lazy"><span><strong>${esc(p.name)}</strong><span>${esc(p.label)}</span></span></a></li>`).join('')}</ul>`;
const gallery = `<div class="accomplishments-gallery">${data.visuals.screenshots.map(s => `<figure class="accomplishments-capture"><a href="${esc(s.image)}" aria-label="Open full-size image: ${esc(s.title)}"><img src="${esc(s.image)}" alt="${esc(s.alt)}" width="${s.width}" height="${s.height}" loading="lazy"></a><figcaption><strong>${esc(s.title)}</strong><p>${esc(s.caption)}</p><span class="accomplishments-capture-links"><a href="${esc(s.url)}">${esc(s.linkLabel)}</a><a href="https://suedeai.ai/seo/evidence#directory">View the archive</a></span></figcaption></figure>`).join('')}</div>`;
const bookCover = (record, link) => {
 if (record.id !== 'books') return '';
 const slugs = {'B0HHTMJWB4':'claude-code-bible','B0HHTF3LG1':'codex-in-production','B0GMB2VLXQ':'proof-as-infrastructure','B0GRG8LGQQ':'stake-your-claim','B0GD5FX6N6':'human-authenticity-layer'};
 let slug = Object.entries(slugs).find(([key]) => link.url.includes(key))?.[1];
 if (['https://suedeai.ai/seo/book','https://github.com/JasonColapietro/suede-geo-book'].includes(link.url.replace(/\/$/, ''))) slug = 'the-screenshot';
 if (['https://guitar.solutions','https://strumly.suedeai.ai/book'].includes(link.url.replace(/\/$/, ''))) slug = 'the-signal-chain';
 if (!slug) return '';
 return `<img src="https://suedeai.ai/books/${slug}-cover.${slug === 'the-signal-chain' ? 'webp' : 'jpg'}" alt="Cover of ${esc(link.label)}" width="80" height="128" loading="lazy" style="display:block;object-fit:contain;max-width:100%;margin-bottom:0.75rem">`;
};
// A target may set "bodyLinks": { "<record id>": [{ "text", "url" }] }. On that page only, the first
// occurrence of each text in that record's body becomes a link. The body in accomplishments.json
// stays plain text, because it also feeds llms-full.txt and the other targets.
const bodyHtml = (record, links = []) => {
 let html = '', pos = 0;
 for (const link of links.map(l => ({ ...l, at: record.body.indexOf(l.text) })).sort((a, b) => a.at - b.at)) {
  if (!link.text || link.at < pos) throw new Error(`bodyLinks: "${link.text}" is missing from the body of ${record.id} or overlaps another link`);
  html += esc(record.body.slice(pos, link.at)) + `<a href="${esc(link.url)}">${esc(link.text)}</a>`;
  pos = link.at + link.text.length;
 }
 return html + esc(record.body.slice(pos));
};

// A target may set "rewrites": a JSON file whose "records" give that page its own wording of a
// record: { "<record id>": { "source", "title", "body" } }. The facts stay those of
// accomplishments.json, which still feeds llms-full.txt and every other target. "source" is the
// fingerprint of the record the rewrite was written from, so a change to the record stops the
// build until its rewrite is redone (tests/accomplishments_rewrites.test.js checks the facts).
const fingerprint = record => createHash('sha256').update(JSON.stringify([record.title, record.body])).digest('hex').slice(0, 16);
const applyRewrites = (records, target) => {
 if (!target.rewrites) return records;
 const rewrites = JSON.parse(read(target.rewrites)).records;
 for (const [id, rewrite] of Object.entries(rewrites)) {
  const record = records.find(r => r.id === id);
  if (!record) throw new Error(`rewrites: no record "${id}" on ${target.file}`);
  if (rewrite.source !== fingerprint(record)) throw new Error(`rewrites: "${id}" changed in content/accomplishments.json (fingerprint now ${fingerprint(record)}); rewrite its ${target.file} wording from the new record, then update "source"`);
 }
 return records.map(r => rewrites[r.id] ? { ...r, title: rewrites[r.id].title, body: rewrites[r.id].body } : r);
};

for (const target of targets) {
 const records = applyRewrites(target.compact ? data.records.filter(r => ['manifest-ai-deployment','clutch-ai-consultants','clutch-review','spanish-coverage','industry-citation','glama-listing','android-chrome','training-credentials','directory-recognition-current','google-cloud','open-source','books','coverage'].includes(r.id)) : data.records, target);
 for (const id of Object.keys(target.bodyLinks ?? {})) if (!records.some(r => r.id === id)) throw new Error(`bodyLinks: no record "${id}" on ${target.file}`);
 const cards = records.map(r => `<article class="accomplishment" id="accomplishment-${esc(r.id)}"><p class="accomplishment-meta">${esc(r.category)}</p><h3>${esc(r.title)}</h3><p>${bodyHtml(r, target.bodyLinks?.[r.id])}</p><ul class="accomplishment-links">${r.links.map(l => l.image ? `<li class="accomplishment-capture"><figure style="margin:0"><figcaption>${esc(l.label)}</figcaption><img src="${esc(l.image)}" alt="${esc(l.alt)}" width="${l.width}" height="${l.height}" loading="lazy" style="display:block;width:100%;max-width:700px;height:auto;margin-top:.5rem"></figure></li>` : `<li><a href="${esc(l.url)}">${bookCover(r,l)}${esc(l.label)}</a></li>`).join('')}</ul></article>`).join('\n');
 const content = `${start}\n<section id="accomplishments" class="accomplishments ${esc(target.className)}" aria-labelledby="accomplishments-title"><p class="accomplishments-kicker">Jason Colapietro / Suede</p><h2 id="accomplishments-title">${esc(target.compact ? 'A record built in public.' : data.title)}</h2><p class="accomplishments-intro">${esc(data.intro)}</p><div class="accomplishments-visuals"><h3>${target.compact ? 'Partnerships &amp; programs' : 'Directory listings &amp; partnerships'}</h3>${partners}${target.compact ? '' : gallery}</div><div class="accomplishments-list">${cards}</div>${target.compact ? `<p class="accomplishments-more"><a href="${esc(target.fullUrl)}">Explore all accomplishments and source records</a></p>` : `<p class="accomplishments-more"><a href="${esc(data.source)}">Explore the original evidence archive on Suede SEO</a></p>`}</section>\n${end}`;
 const original = read(target.file);
 if (!original.includes(start) || !original.includes(end)) throw new Error(`Missing record markers in ${target.file}`);
 const updated = original.slice(0,original.indexOf(start)) + content + original.slice(original.indexOf(end)+end.length);
 if (process.argv.includes('--check')) { if (original !== updated) throw new Error(`Regenerate ${target.file}`); }
 else writeFileSync(new URL('../'+target.file,import.meta.url),updated);
}

const feedPath = 'llms-full.txt';
const feed = read(feedPath);
const text = '\n## Accomplishments\n\n'+data.records.map(r => r.title+'\n'+r.body+'\n'+r.links.map(l => l.label+(l.image ? ' (original page removed)' : ': '+l.url)).join('\n')).join('\n\n')+'\n';
if (!feed.includes(start) || !feed.includes(end)) throw new Error(`Missing record markers in ${feedPath}`);
const updatedFeed = feed.slice(0,feed.indexOf(start)) + start + text + end + feed.slice(feed.indexOf(end)+end.length);
if (process.argv.includes('--check')) { if (feed !== updatedFeed) throw new Error(`Regenerate ${feedPath}`); }
else writeFileSync(new URL('../'+feedPath,import.meta.url),updatedFeed);
