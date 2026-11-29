const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

// Owner direction 2026-11-29: an article whose page is gone renders as a
// capture of the original page with no link. Each stays in the record, unlinked.
const root = path.resolve(__dirname, '..');
const read = (file) => fs.readFileSync(path.join(root, file), 'utf8');

const DEAD_ARTICLES = [
  { name: 'MSN', pattern: /msn\.com\/[^"\s)]*ar-AA2cBTep/ },
  { name: 'Indie Hackers', pattern: /indiehackers\.com\/post\/in-the-age-of-infinite-content-spam-is-instant-death-4ca5Qi4vTHZ8aB3muBVK/ },
  { name: 'FAU', pattern: /business\.fau\.edu\/newsroom\/press-releases\/2025\/tcu-entrepreneurship-rankings-college-business-research/ },
];

const SURFACES = ['index.html', 'jason-colapietro/index.html', 'investors/index.html', 'llms.txt', 'llms-full.txt', 'content/accomplishments.json'];

test('no public surface carries a dead article URL', () => {
  for (const file of SURFACES) {
    const text = read(file);
    for (const { name, pattern } of DEAD_ARTICLES) {
      assert.doesNotMatch(text, pattern, `${file} still carries the dead ${name} URL`);
    }
  }
});

test('dead articles render as unlinked captures', () => {
  const msnImg = /<img[^>]+src="\/accomplishment-assets\/msn-2026-09-20\.webp" alt="MSN article as published: Suede AI opens SEO cohort with optional AI integration and live agent workflows, September 20, 2026" width="1400" height="1157" loading="lazy"/;
  const fauImg = /<img src="\/accomplishment-assets\/fau-tcu-ranking-2025-12-05\.webp" alt="FAU College of Business article as published: FAU Entrepreneurship Research Rises in Latest International Rankings, December 5, 2025" width="1280" height="800" loading="lazy"/;
  for (const file of ['index.html', 'jason-colapietro/index.html', 'investors/index.html']) {
    assert.match(read(file), msnImg, `${file} shows the MSN capture`);
  }
  assert.match(read('jason-colapietro/index.html'), fauImg, 'the founder record shows the FAU capture');

  const investors = read('investors/index.html');
  const card = investors.match(/<div class="inv-press__card inv-press__card--capture">[\s\S]*?<\/div>/);
  assert.ok(card, 'the MSN press card is a non-link element');
  assert.match(card[0], /<span class="inv-press__outlet">MSN<\/span>/);
  assert.doesNotMatch(card[0], /<a\b|href=|target=|tabindex/);

  assert.match(read('llms.txt'), /- Indie Hackers · July 2026 · In the Age of Infinite Content, Spam Is Instant Death \(original page removed\):/);
  const full = read('llms-full.txt');
  assert.match(full, /Indie Hackers · July 3, 2026 · In the Age of Infinite Content, Spam Is Instant Death\n\(original page removed\)\n/);
  assert.match(full, /MSN: Suede AI opens SEO cohort with optional AI integration and live agent workflows \(original page removed\)/);
  assert.match(full, /FAU research announcement, December 5, 2025: FAU Entrepreneurship Research Rises in Latest International Rankings \(original page removed\)/);

  for (const file of ['msn-2026-09-20.webp', 'indie-hackers-2026-07-03.webp', 'fau-tcu-ranking-2025-12-05.webp']) {
    const bytes = fs.readFileSync(path.join(root, 'accomplishment-assets', file));
    assert.equal(bytes.subarray(8, 12).toString('ascii'), 'WEBP', `${file} is a WebP capture`);
  }
});
