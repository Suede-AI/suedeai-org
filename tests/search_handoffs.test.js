const test = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const read = file => readFileSync(join(__dirname, '..', file), 'utf8');
const studio = 'https://suedeai.app/';
const catalog = 'https://agents.suedeai.ai/.well-known/x402.json';

test('research pages link directly to Studio and Suede Social, and the x402 catalog stays on the app host', () => {
  for (const path of ['', 'hardware/', 'notes/', 'provenance/', 'voiceprint/']) {
    const file = 'research/' + path + 'index.html';
    const html = read(file);
    assert.ok(!html.includes('href="https://agents.suedeai.ai/"'), file);
    assert.ok(!html.includes('href="https://social.suedeai.ai/"'), file);
    assert.ok(html.includes('href="https://suede.social/"'), file);
    assert.ok(html.includes('href="' + studio + '"'), file);
  }
  assert.ok(read('investors/index.html').includes('href="' + catalog + '"'));
});

test('the homepage and crawler guide distinguish the public Studio from the x402 endpoint catalog', () => {
  const home = read('index.html');
  const faq = [...home.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
    .map(([, raw]) => JSON.parse(raw))
    .flatMap(node => node['@graph'] || node)
    .find(node => node['@type'] === 'FAQPage');
  const answer = faq.mainEntity.find(q => q.name === 'How can I work with Suede?').acceptedAnswer.text;
  const visible = home.match(/<h3>How can I work with Suede\?<\/h3>\s*<p>([\s\S]*?)<\/p>/)?.[1]
    .replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
  assert.equal(visible, answer);
  assert.ok(answer.includes('suedeai.app'));
  assert.ok(read('llms-full.txt').includes(answer));
  assert.ok(home.includes('href="' + catalog + '"'));
  assert.ok(!home.includes('>agents.suedeai.ai</a>'));
  assert.ok(!home.includes('class="eco-tag eco-tag--proto">agents.suedeai.ai'));
});

test('the biography and machine-readable accomplishments link to the operator section', () => {
  for (const file of ['content/accomplishments.json', 'jason-colapietro/index.html', 'llms-full.txt']) {
    const text = read(file);
    assert.ok(text.includes('https://suedeai.ai/ai-operations#who-runs-it'), file);
    assert.ok(!text.includes('https://suedeai.ai/seo#operations'), file);
  }
});

test('GEO articles, their sources and the crawler guides use the current research and audit pages', () => {
  for (const file of ['blog/generative-engine-optimization-tools/index.html', 'scripts/blog/blog_posts3.py']) {
    assert.ok(read(file).includes('https://suedeai.agency/audit'), file);
    assert.ok(!read(file).includes('https://optimize.suedeai.ai/'), file);
  }
  for (const file of ['blog/what-is-suede-seo/index.html', 'scripts/blog/blog_posts.py', 'scripts/blog/blog_extras.py', 'llms.txt', 'llms-full.txt']) {
    assert.ok(read(file).includes('https://suedeai.agency/resources'), file);
    assert.ok(!/https:\/\/suedeai\.ai\/seo(?:["\s)]|$)/.test(read(file)), file);
  }
});
