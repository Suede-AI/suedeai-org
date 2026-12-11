# Handoff: the suedeai.org blog index (2026-12-11)

## What shipped

suedeai.org/blog/ is live with 23 guides on SEO, GEO, AEO and AI search,
all written under Jason Colapietro's byline. Each guide has a 1200×630
cover, key takeaways, a table of contents, one to three diagrams or charts,
deep-dive panels, a "Common mistakes" panel, an FAQ, related guides and an
author panel. Everything is on `main` and deployed; nothing is pending.

| Commit | What it did |
|---|---|
| `96f7c65` | Launched the blog with five guides, the index, the feed and nav links |
| `29e90d8` | Redirected old WordPress archive paths (`/blog/(page\|category\|tag\|author)/…`) to `/blog/` |
| `5399ce1`, `45f0e19` | Six more guides (schema, measurement, entity, answer-first, technical, digital PR) |
| `66ce2a0` | Covers, diagrams, charts and deep sections on all 11; homepage blog section; image sitemap entries |
| `d8a51a2` | Three guides from Keywords Everywhere data; keywords and one FAQ retuned on the first 11 |
| `b400def` | Three guides: ChatGPT shopping, is SEO dead, AI-generated content |
| `e5e3c17` | Three guides: E-E-A-T, local SEO, zero-click search |
| `8174a41` | This handoff; the generator moved from a temporary scratchpad into `scripts/blog/` |
| `94e6fe2` | Claude in Chrome task for the Search Console and Bing steps |
| `19e1d46` | Three guides: SEO for small business, Google Search Console, on-page SEO checklist; `__pycache__/` untracked and ignored |

## The index

Lead keyword is the first term in each page's meta keywords. Metrics are US
average monthly searches · Google Ads competition (0 to 1) · CPC, from
Keywords Everywhere (Google Keyword Planner data), pulled 2026-12-10 and 2026-12-11 (rechecked for this handoff; raw data in
`scripts/blog/keywords/vol*.json`).
Competition measures advertiser bidding, not organic difficulty; we treated
low competition plus real volume as the opening.

| Published | Guide | Lead keyword | Volume · comp · CPC |
|---|---|---|---|
| 2026-12-10 | [What is Suede SEO?](https://suedeai.org/blog/what-is-suede-seo/) | Suede SEO | brand term (no measurable volume yet) |
| 2026-12-10 | [GEO vs AEO vs SEO](https://suedeai.org/blog/geo-vs-aeo-vs-seo/) | GEO vs SEO | 2,900 · 0.36 · $2.02 |
| 2026-12-10 | [How to get cited by ChatGPT, Perplexity and Google AI](https://suedeai.org/blog/how-to-get-cited-by-chatgpt-and-perplexity/) | how to get cited by ChatGPT | 320 · 0.02 · $4.12 |
| 2026-12-10 | [Should you block AI crawlers?](https://suedeai.org/blog/should-you-block-ai-crawlers/) | block AI crawlers robots.txt | 10 · 0.04 · $0.00 |
| 2026-12-10 | [What is llms.txt?](https://suedeai.org/blog/what-is-llms-txt/) | what is llms.txt | 480 · 0.22 · $0.47 (llms.txt: 4,400 · 0.09 · $0.48) |
| 2026-12-10 | [Schema markup for AI search](https://suedeai.org/blog/schema-markup-for-ai-search/) | schema markup for AI search | 50 · 0.14 · $2.88 (schema markup for SEO: 260 · 0.14 · $1.20) |
| 2026-12-10 | [How to measure AI visibility](https://suedeai.org/blog/how-to-measure-ai-visibility/) | how to measure AI visibility | 70 · 0.08 · $8.25 |
| 2026-12-10 | [Entity SEO for small businesses](https://suedeai.org/blog/entity-seo-for-small-businesses/) | entity SEO | 210 · 0.12 · $2.65 |
| 2026-12-10 | [How to write answer-first pages](https://suedeai.org/blog/how-to-write-answer-first-content/) | answer-first content | 30 · 0.04 · $15.66 |
| 2026-12-10 | [Technical SEO for AI search](https://suedeai.org/blog/technical-seo-for-ai-search/) | technical SEO checklist | 320 · 0.06 · $2.95 |
| 2026-12-10 | [Digital PR for GEO](https://suedeai.org/blog/digital-pr-for-geo/) | digital PR for GEO | digital PR: 590 · 0.27 · $6.18 |
| 2026-12-11 | [How to appear in Google AI Overviews and AI Mode](https://suedeai.org/blog/how-to-appear-in-google-ai-overviews/) | how to appear in Google AI Overviews | 320 · 0.01 · $4.78 |
| 2026-12-11 | [Generative engine optimization tools](https://suedeai.org/blog/generative-engine-optimization-tools/) | generative engine optimization tools | 880 · 0.02 · $13.20 |
| 2026-12-11 | [Generative engine optimization services](https://suedeai.org/blog/generative-engine-optimization-services/) | generative engine optimization services | 720 · 0.08 · $14.01 |
| 2026-12-11 | [ChatGPT shopping](https://suedeai.org/blog/chatgpt-shopping/) | ChatGPT shopping | 880 · 0.10 · $1.82 |
| 2026-12-11 | [Is SEO dead?](https://suedeai.org/blog/is-seo-dead/) | is SEO dead | 590 · 0.09 · $2.75 |
| 2026-12-11 | [AI-generated content and SEO](https://suedeai.org/blog/ai-generated-content-seo/) | AI-generated content | 1,300 · 0.10 · $1.80 |
| 2026-12-11 | [What is E-E-A-T?](https://suedeai.org/blog/what-is-e-e-a-t/) | E-E-A-T | 3,600 · 0.00 · $0.00 |
| 2026-12-11 | [Local SEO and Google Business Profile](https://suedeai.org/blog/local-seo-google-business-profile/) | local SEO | 8,100 · 0.08 · $6.84 (google business profile optimization: 6,600 · 0.01 · $7.27) |
| 2026-12-11 | [Zero-click search](https://suedeai.org/blog/zero-click-search/) | zero-click search | 590 · 0.10 · $5.00 |
| 2026-12-11 | [SEO for small business](https://suedeai.org/blog/seo-for-small-business/) | SEO for small business | 2,900 · 0.15 · $9.00 (small business SEO services: 2,900 · 0.12 · $10.50) |
| 2026-12-11 | [How to use Google Search Console](https://suedeai.org/blog/google-search-console-guide/) | Google Search Console | 450,000 · 0.03 · $3.61 (Bing Webmaster Tools: 22,200 · 0.04) |
| 2026-12-11 | [On-page SEO checklist](https://suedeai.org/blog/on-page-seo-checklist/) | on-page SEO checklist | 390 · 0.03 · $2.76 (on page SEO: 2,400 · 0.15 · $4.75) |

The blog index groups them in four topics: Start here (small business SEO
went here); Get cited; Technical (on-page SEO went here); Local, entity and
measurement (Search Console went here). The homepage `#blog` section
features six (currently small business SEO, Search Console, on-page SEO,
E-E-A-T, local SEO and What is Suede SEO) and links "Read all 23 guides".
When featuring new guides, swap out the oldest cards and update the count.

## Indexing status

Done:

- **Sitemap:** every guide and `/blog/` in `sitemap.xml`, each guide with an
  `<image:image>` entry for its cover. `lastmod` comes from git via
  `scripts/sync-lastmod.mjs`.
- **AI files:** every guide listed in `llms.txt` (Blog section) and
  summarized in `llms-full.txt`.
- **Feed:** `/blog/feed.xml`, RSS 2.0, newest first, with a cover
  `<enclosure>` per item.
- **Internal links:** masthead and mobile nav "Blog" link, homepage blog
  section, research hub sidebar, topic nav, sidebar on every post, related
  guides on every post.
- **IndexNow:** five submissions on 2026-12-11 (16, 19, 11, 11 and 9
  URLs) to api.indexnow.org, bing.com and yandex.com, all accepted (200;
  Yandex 202 once). The last one covered the three round 7 guides, `/blog/`,
  the homepage, the feed, the sitemap and both llms files. Key `4c265a375effa42521f5b88bb3c28501`, key file at the site
  root. This covers Bing (and so Copilot), Yandex, Seznam, Naver and the
  other IndexNow engines.

Left for Jason (needs a Search Console login). Steps 1 to 3 are written up
as a paste-ready Claude in Chrome task in
`2026-12-11-blog-index-chrome-task.md`:

1. Google Search Console → Sitemaps → resubmit `https://suedeai.org/sitemap.xml`.
2. URL Inspection → Request indexing for `/blog/` and the twelve guides
   published 2026-12-11, newest first (13 URLs), then the eleven from
   2026-12-10 as quota allows. Google sets a daily limit per property and
   doesn't publish the number, so this may take two days.
3. In two to three weeks, check Pages → "Discovered – currently not indexed"
   and "Crawled – currently not indexed" for any `/blog/` URL. The blog is
   linked from the masthead on every page, which helps crawl discovery.
4. Check Performance → Search results, filtered to pages containing
   `/blog/`, for impressions and clicks once data arrives.

## How the blog is built

The pages are static HTML generated by `scripts/blog/build_blog.py`
(excluded from the Vercel upload with the rest of `scripts/`).

| File | Holds |
|---|---|
| `blog_posts.py` | The first 11 guides: title, description, h1, keywords, lede, body HTML, FAQ, HowTo |
| `blog_posts3.py` | Round 4 (AI Overviews, GEO tools, GEO services), `faq_section()`, and `RETUNE` (keywords and one FAQ added to each of the first 11) |
| `blog_posts4.py` | Round 5 (ChatGPT shopping, is SEO dead, AI content) |
| `blog_posts5.py` | Round 6 (E-E-A-T, local SEO, zero-click) |
| `blog_posts6.py` | Round 7 (small business SEO, Search Console, on-page SEO) |
| `blog_extras.py` | Takeaways, cover lines, figures, deep panels, mistakes and related guides for the first 11 |
| `viz.py` | Figure components: timeline, flow, stack, pyramid, foundation, hub, bars, diverging, tiles, anatomy, decision, runs |
| `covers.js` | Renders 1200×630 covers with Playwright from a JSON list |
| `save_covers.py` | Writes `{slug}.png`, `-1200.webp`, `-600.webp` into `assets/img/blog/` |
| `crop.js`, `wideprobe.js` | Screenshot one element; list elements wider than a 390px phone |
| `keywords/ke.py`, `keywords/vol*.json` | Keywords Everywhere client (reads `KEYWORDS_EVERYWHERE_API_KEY`) and every volume pull from this work (`vol7.json` is round 7) |
| `keywords/related.json` | Related and "people also search for" terms from the last `ke.py` run; each run overwrites it |

The builder takes the masthead, footer and ProfessionalService JSON-LD from
`proof-of-creation/index.html`, so nav changes there flow into the blog on
the next build. Figure CSS is at the end of `assets/css/theme.css`.

### Adding a guide

1. Research: `cd scripts/blog/keywords && python3 -c "from ke import post; …"`
   (`get_related_keywords`, `get_pasf_keywords`, `get_keyword_data` with
   `country=us`, `dataSource=gkp`). Check the topic is not already covered.
2. Add a post dict and its extras to a new `blog_posts7.py` (copy the shape of
   `blog_posts6.py`), import it in `build_blog.py` next to the other rounds,
   and add the slug to a `topics` group in `build_index()`.
3. `python3 scripts/blog/build_blog.py --covers-json /tmp/covers.json`, filter
   the JSON to the new slugs, `node scripts/blog/covers.js <json> <outdir>`,
   then `python3 scripts/blog/save_covers.py <outdir>`.
4. `python3 scripts/blog/build_blog.py`.
5. Register the URL: a `<url>` block with `<image:image>` in `sitemap.xml`,
   an entry in `PAGES` in `tests/verify_site.py`, a line in `llms.txt`, a
   summary in `llms-full.txt`, and the homepage count and cards if featuring it.
6. `node scripts/sync-lastmod.mjs`, then `python3 tests/verify_site.py` and
   `node --test tests/*.test.js`. Check phone width with `wideprobe.js`.
7. Commit (no AI attribution, per AGENTS.md), push to `main`, check the URL
   and cover return 200, submit to IndexNow.

### Contracts the tests enforce

- Title at most 60 characters and containing "Suede"; description 1 to 155
  characters; exactly one H1.
- Meta keywords: 3 to 10 terms, and every word of the lead keyword must be
  in the title.
- Every FAQPage question is a visible heading; every BreadcrumbList item is
  in the visible breadcrumb.
- `dateModified`, `article:modified_time` and sitemap `lastmod` agree.
  Bumping the theme.css `?v=` on every page moves every page's date, so bump
  it only on pages that change.
- Banned hedging phrases and the "Suede" name rule (AGENTS.md) apply to all
  post copy, captions and JSON-LD.
- The homepage title stays "Suede: AI Agents, Agentic Commerce & Programmable IP".

## Things to know

- Two guides use illustrative example data, labeled as such on the page:
  the outcome table in "GEO vs AEO vs SEO" and the run dots and monthly
  roll-up in "How to measure AI visibility". Real client numbers would make
  them stronger.
- ChatGPT Instant Checkout status was inconsistent across sources in
  December 2026; the shopping guide states only what OpenAI's own pages say
  (launched September 2025, OpenAI now prioritizes merchant-owned checkout).
  Recheck before a refresh.
- The shopping guide separates OpenAI and Stripe's Agentic Commerce Protocol
  from the Agent Commerce Protocol on Virtuals, which Suede's Producer agent
  uses; both are called ACP.
- The on-page SEO guide's annotated page and before-and-after table use an
  imaginary business ("Acme", water heater repair in Jupiter), labeled as
  an example on the page.
- The small business guide carries Jason's figure that across iOS and
  Android, ChatGPT drove 47% of all Suede's app downloads; it is also in
  `llms-full.txt`.
- Third-party figures are dated and linked on the page: SparkToro/Datos
  2024, Pew Research Center July 2025, Vercel/MERJ December 2024, Google
  Search Central and Business Profile help, Google's "Do you need an SEO?"
  (four months to a year), web.dev's Core Web Vitals thresholds, the Bing
  Webmaster blog, and Suede SEO's tools comparison (checked October 2026).

## Verification at handoff (after `19e1d46`)

- `python3 tests/verify_site.py`: PASS, 58 HTML pages.
- `node --test tests/*.test.js`: 224 pass, 0 fail.
- `node scripts/sync-lastmod.mjs`: nothing to update.
- `wideprobe.js` at 390px: no overflow on the blog index or any new guide.
  The homepage reports five wide code and map elements that predate the
  blog work.
- Live: all three new guides, their PNG and WebP covers, `/blog/feed.xml`
  and `sitemap.xml` return 200; the homepage reads "Read all 23 guides".
- `scripts/` and `docs/handoffs/` return 404 on suedeai.org, as intended.

## Next openings from the keyword data

- "local seo services" (9,900 · 0.02 · $11.32) and "local seo company"
  (3,600 · 0.02 · $14.39): service-page intent, better on suedeai.agency
  than as a blog post.
- "seo local citations" (390 · 0.06 · $9.31): a guide of its own.
- "seo strategy" (3,600 · 0.11 · $2.68) and "what is seo" (27,100 · 0.05):
  pillar candidates, in `keywords/vol7.json`.
- Re-pull the lead keywords in about 60 days to see which guides rank.
