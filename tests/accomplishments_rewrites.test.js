const { test } = require('node:test');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const { createHash } = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');

// The founder page words some accomplishment records its own way, around Jason's
// ownership research (content/accomplishments-founder-page.json, applied by
// scripts/build-accomplishments.mjs). The facts are the record's: a rewrite may
// reorder and reword, never drop a number, a name, a date or a quotation.
const root = path.resolve(__dirname, '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const data = JSON.parse(read('content/accomplishments.json'));
const targets = JSON.parse(read('content/accomplishments-targets.json'));
const founder = targets.find(t => t.file === 'jason-colapietro/index.html');
const rewrites = JSON.parse(read(founder.rewrites)).records;
const byId = Object.fromEntries(data.records.map(r => [r.id, r]));
const fingerprint = r => createHash('sha256').update(JSON.stringify([r.title, r.body])).digest('hex').slice(0, 16);
const esc = value => value.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const NUMBER_WORDS = {
  one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10,
  eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17,
  eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, hundred: 100, million: 1e6, millions: 1e6,
  first: 1, second: 2, third: 3,
};

// The facts a text states: every figure, every quotation, every number word, and
// every capitalized word that is not merely opening a sentence (names, products,
// programs, months, outlets).
function facts(text) {
  const out = new Set();
  for (const m of text.matchAll(/[#$]?\d[\d,./:%]*/g)) out.add(m[0].replace(/[.,/:]+$/, ''));
  for (const m of text.matchAll(/“[^”]+”/g)) out.add(m[0]);
  const words = [...text.matchAll(/[A-Za-z][A-Za-z0-9&-]*/g)];
  for (const m of words) {
    const word = m[0];
    if (NUMBER_WORDS[word.toLowerCase()]) { out.add(`#word:${word.toLowerCase()}`); continue; }
    if (!/^[A-Z]/.test(word)) continue;
    const opensSentence = /(^|[.:;!?]\s+|\n\s*)$/.test(text.slice(0, m.index));
    if (!opensSentence) out.add(word);
  }
  return out;
}

function states(text, fact) {
  if (!fact.startsWith('#word:')) return text.includes(fact);
  const word = fact.slice(6);
  const n = NUMBER_WORDS[word];
  return new RegExp(`\\b${word}\\b`, 'i').test(text) || new RegExp(`(^|[^\\d.,])${n}([^\\d.,]|$)`).test(text);
}

test('the generated pages and llms-full.txt are current', () => {
  execFileSync(process.execPath, [path.join(root, 'scripts/build-accomplishments.mjs'), '--check'], { cwd: root, stdio: 'pipe' });
});

test('every founder-page rewrite was written from the current record', () => {
  for (const [id, rewrite] of Object.entries(rewrites)) {
    assert.ok(byId[id], `no record "${id}" in accomplishments.json`);
    assert.equal(rewrite.source, fingerprint(byId[id]), `"${id}" changed since its founder-page wording was written`);
  }
});

test('every founder-page rewrite keeps each figure, name, date and quotation of its record', () => {
  const dropped = [];
  for (const [id, rewrite] of Object.entries(rewrites)) {
    const source = `${byId[id].title}\n${byId[id].body}`;
    const reworded = `${rewrite.title}\n${rewrite.body}`;
    const missing = [...facts(source)].filter(f => !states(reworded, f));
    if (missing.length) dropped.push(`${id}: ${missing.join(', ')}`);
  }
  assert.deepEqual(dropped, [], 'founder-page wording drops facts of its record');
});

test('the rewrites reach the founder page only', () => {
  const founderHtml = read('jason-colapietro/index.html');
  const homeHtml = read('index.html');
  const feed = read('llms-full.txt');
  for (const [id, rewrite] of Object.entries(rewrites)) {
    const plain = esc(rewrite.body).replace(/<[^>]+>/g, '');
    assert.ok(founderHtml.replace(/<a href="[^"]*">|<\/a>/g, '').includes(plain), `founder page shows the rewrite of "${id}"`);
    assert.ok(feed.includes(byId[id].body), `llms-full.txt keeps the record text of "${id}"`);
    assert.ok(!homeHtml.includes(esc(rewrite.body)), `homepage carries the founder-page wording of "${id}"`);
  }
  assert.ok(homeHtml.includes(esc(byId['open-source'].body)), 'homepage keeps the record text');
});

test('the Bedrock completion record links directly to its JPEG across reading surfaces', () => {
  for (const file of ['content/accomplishments.json', 'index.html', 'jason-colapietro/index.html', 'llms-full.txt']) {
    const source = read(file);
    assert.ok(source.includes('https://suedeai.ai/seo/assets/credentials/aws-bedrock-completion.jpg'), file);
    assert.ok(!source.includes('aws-bedrock-completion.png'), file);
  }
});
