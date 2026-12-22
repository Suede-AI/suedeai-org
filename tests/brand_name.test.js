const { test } = require('node:test');
const assert = require('node:assert/strict');
const guard = require('./brand-name-guard');

// Guard: public copy names the company "Suede" (owner direction 2026-11-21).
// See tests/brand-name-guard.js for the allowed alias spots.

test('public copy names the company Suede, never Suede AI or Suede Labs', () => {
  const findings = guard.scanSite();
  const report = findings.map(guard.format).join('\n');
  assert.equal(findings.length, 0, `Old company names in public copy (write "Suede"):\n${report}`);
});

test('the old names are caught in page text, titles and JSON-LD names', () => {
  for (const sample of ['<p>Suede AI builds rails.</p>', '<title>About Suede Labs</title>', '{"name": "Suede Labs AI"}', '<p>SUEDE&nbsp;AI</p>', "<p>Suede AI's thesis</p>"]) {
    assert.equal(guard.scanText(`<p>Intro.</p>\n${sample}`, 'about/index.html').length, 1, sample);
  }
});

test('allowed: schema alternateName, one alias line, quotes and listed literals', () => {
  assert.deepEqual(guard.scanText('"alternateName": ["Suede AI", "Suede Labs"]', 'index.html'), []);
  assert.deepEqual(guard.scanText('Suede is also known as Suede AI and Suede Labs.', 'llms.txt'), []);
  assert.equal(guard.scanText('Suede is also known as Suede AI.\nFormerly Suede Labs.', 'llms.txt').length, 1, 'only one alias line per file');
  assert.equal(guard.scanText('Suede is also known as Suede AI.', 'about/index.html').length, 1, 'alias lines belong to the discovery files only');
  assert.deepEqual(guard.scanText('<blockquote cite="https://example.com">Suede AI is great</blockquote>', 'index.html'), []);
  assert.deepEqual(guard.scanText('<a href="#">Suede AI Agents: Directory</a>', 'index.html'), []);
  assert.deepEqual(guard.scanText('<!-- Suede AI -->', 'index.html'), []);
});

test('the alternate names are exactly Suede AI and Suede Labs, never called former (owner naming rules, 2026-12-21)', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const root = path.resolve(__dirname, '..');
  const hits = [];
  for (const rel of guard.publicFiles()) {
    const text = fs.readFileSync(path.join(root, rel), 'utf8');
    for (const match of text.matchAll(/"alternateName"\s*:\s*(\[[^\]]*\])/g)) {
      if (!/Suede (AI|Labs)/.test(match[1])) continue;
      if (JSON.stringify(JSON.parse(match[1])) !== JSON.stringify(['Suede AI', 'Suede Labs'])) hits.push(`${rel}: ${match[1].replace(/\s+/g, ' ')}`);
    }
    for (const sentence of text.match(/[^.\n]*\b(formerly|former names?|previously)\b[^.\n]*/gi) ?? []) {
      if (/Suede (AI|Labs)/i.test(sentence)) hits.push(`${rel}: ${sentence.trim().slice(0, 120)}`);
    }
    if (/Suede AI SEO/.test(text)) hits.push(`${rel}: Suede AI SEO`);
  }
  assert.deepEqual(hits, []);
});

test('owner naming rule 2: only the two exact forms, never as a name field (2026-12-21)', () => {
  assert.deepEqual(guard.scanText('<title>Suede (Suede AI): SEO, GEO, AI Agents &amp; Agentic Commerce</title>', 'index.html'), []);
  assert.deepEqual(guard.scanText('<p>Suede (also known as Suede AI), founded in 2024, is an AI company.</p>', 'index.html'), []);
  assert.deepEqual(guard.scanText('<span>Built by <a href="#">Jason Colapietro</a>, founder of Suede (Suede AI).</span>', 'about/index.html'), []);
  for (const sample of ['<span>© Suede AI (Suede)</span>', '<span>Suede / Suede AI</span>', '<span>Suede, aka Suede AI</span>', '{"name": "Suede (Suede AI)"}', '{"legalName": "Suede (also known as Suede AI)"}', '<p>Suede (Suede AI) runs Suede AI SEO.</p>', '<p>Suede (Suede AI), formerly Suede Labs.</p>']) {
    assert.ok(guard.scanText(`<p>Intro.</p>\n${sample}`, 'about/index.html').length >= 1, sample);
  }
});

test('owner naming rule 2 placements: home title, first company FAQ and every footer credit', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const root = path.resolve(__dirname, '..');
  const home = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const title = 'Suede (Suede AI): SEO, GEO, AI Agents &amp; Agentic Commerce';
  assert.ok(home.includes(`<title>${title}</title>`));
  assert.ok(home.includes(`<meta property="og:title" content="${title}">`));
  assert.ok(home.includes(`<meta name="twitter:title" content="${title}">`));
  const faq = [...home.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
    .flatMap(([, json]) => { const data = JSON.parse(json); return data['@graph'] || [data]; })
    .find(node => node['@type'] === 'FAQPage');
  const first = faq.mainEntity[0];
  assert.equal(first.name, 'What is Suede?');
  assert.ok(first.acceptedAnswer.text.startsWith('Suede (also known as Suede AI), founded in 2024 by Jason Colapietro'));
  assert.ok(home.replace(/\s+/g, ' ').includes(`<h3>What is Suede?</h3> <p> ${first.acceptedAnswer.text} </p>`), 'visible FAQ answer matches its JSON-LD');
  let credits = 0;
  for (const rel of guard.publicFiles().filter(file => file.endsWith('.html'))) {
    const footer = (fs.readFileSync(path.join(root, rel), 'utf8').match(/<footer[\s\S]*?<\/footer>/) || [''])[0];
    assert.ok(!/founder of Suede\.</.test(footer), `${rel}: footer credit must read "founder of Suede (Suede AI)."`);
    if (footer.includes('Jason Colapietro</a>, founder of Suede (Suede AI).</span>')) credits += 1;
  }
  assert.ok(credits >= 85, `footer credits in the label form: ${credits}`);
});

test('URLs, slugs and domains are not names', () => {
  assert.deepEqual(guard.scanText('<a href="/compare/suede-ai-vs-bernstein/">suedeai.ai</a>', 'index.html'), []);
});

test('every allowed literal carries a reason', () => {
  for (const entry of guard.ALLOWED_LITERALS) assert.ok(entry.reason, entry.text);
});
