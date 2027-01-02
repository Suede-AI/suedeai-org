const test = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const read = file => readFileSync(join(__dirname, '..', file), 'utf8');
test('article dates and author names can move to the next line at narrow widths', () => {
  const css = read('assets/css/theme.css');
  assert.match(css, /\.page-hero \.byline\s*\{[^}]*display:\s*block/);
  assert.match(css, /\.page-hero \.byline time\s*\{[^}]*white-space:\s*nowrap/);
});

test('comparison answer headings scale with the screen and allow long words to wrap', () => {
  const css = read('assets/css/theme.css');
  assert.match(css, /\.thesis-panel h2\s*\{[^}]*font-size:\s*clamp\(2rem, 10vw, 3rem\)/);
  assert.match(css, /\.thesis-panel h2\s*\{[^}]*overflow-wrap:\s*anywhere/);
});

test('the decorative investor ring stays inside the gutters as it spins', () => {
  const css = read('assets/css/investors.css');
  assert.match(css, /\.inv-hero\s*\{[^}]*overflow-x:\s*clip/);
  assert.match(css, /\.inv-orb__ring--outer\s*\{[^}]*inset:\s*max\(-12%, calc\(1px - var\(--gutter\)\)\)/);
});

test('long inline URL examples wrap inside articles', () => {
  const css = read('assets/css/theme.css');
  assert.match(css, /\.content-stack :is\(p, li\) code\s*\{[^}]*overflow-wrap:\s*anywhere/);
});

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

test('the live project list distinguishes the IP Registry from its public records browser', () => {
  const home = read('index.html');
  const grid = home.match(/<div class="eco-grid"[^>]*>([\s\S]*?)<\/section>/)?.[1];
  assert.ok(grid, 'live project grid');
  assert.doesNotMatch(grid, /Suede NFT Studio|nft\.suedeai\.(?:ai|xyz)/i);
  const cards = [...grid.matchAll(/<a class="eco-card" href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g)];
  const registry = cards.find(([, href]) => href === 'https://registry.suedeai.ai/');
  assert.ok(registry && registry[2].includes('<h3>Suede IP Registry</h3>'));
  const browser = cards.find(([, href]) => href === 'https://registry.suedeai.ai/explore');
  assert.ok(browser, 'link directly to the public IP records');
  assert.match(browser[2], /<h3>Browse public IP records<\/h3>/);
  assert.match(browser[2], /file fingerprint/i);
  assert.match(browser[2], /on-chain timestamp/i);
  assert.ok(home.includes('href="https://suede.social/"'));
  assert.doesNotMatch(home, /href="https:\/\/social\.suedeai\.ai\/?"/);
});

test('Jupiter Social readers can choose the magazine website or the App Store', () => {
  for (const file of ['index.html', 'investors/index.html']) {
    const html = read(file);
    assert.match(html, /<a [^>]*href="https:\/\/jupitersocialfl\.com\/"[^>]*>Jupiter Social Magazine<\/a>/, file);
    assert.ok(html.includes('href="https://apps.apple.com/us/app/jupiter-social-magazine/id6836628571"'), file);
  }
});
