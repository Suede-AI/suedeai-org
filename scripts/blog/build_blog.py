import json, re, sys, html as H
from pathlib import Path
sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).resolve().parents[1])]
from reading_links import tag_assessment
from blog_posts import POSTS
from blog_extras import EXTRAS, panel

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://suedeai.org"
DATE = "2026-12-10"       # first published
MODIFIED = "2026-12-11"   # visuals and depth added
CSSV = "20261211"
DEFAULT_OG = "https://suedeai.org/assets/img/og-suede.png?v=20261223"
DEFAULT_OG_ALT = "Suede, an AI engineering and digital marketing company. AI agents, custom software and AI search visibility."
# Keep the dates scripts/sync-lastmod.mjs assigned to each post after link
# changes. Bylines and cards keep the original editorial update date.
POST_MODIFIED = dict(re.findall(
    r"<loc>https://suedeai\.org/blog/([^/]+)/</loc>\s*<lastmod>([^<]+)</lastmod>",
    (ROOT / "sitemap.xml").read_text(),
))
from blog_posts3 import NEW_POSTS, NEW_EXTRAS, RETUNE
for _p in POSTS:
    _r = RETUNE.get(_p["slug"])
    if _r:
        _p["keywords"] = _r["keywords"]
        q, ans = _r["faq"]
        if q not in [f[0] for f in _p["faq"]]:
            _p["faq"] = list(_p["faq"]) + [(q, ans)]
            body = _p["body"]
            start = body.find('<section class="panel faq-block"')
            if start == -1:
                _p["body"] += panel(q, f"<p>{ans}</p>")
            else:
                i = body.index("</section>", start)
                _p["body"] = body[:i] + f"  <h3>{q}</h3>\n          <p>{ans}</p>\n        " + body[i:]
    _p["body"] = _p["body"].replace("CPU slowdown,.", "CPU slowdown.")
from blog_posts4 import NEW_POSTS4, NEW_EXTRAS4
from blog_posts5 import NEW_POSTS5, NEW_EXTRAS5
from blog_posts6 import NEW_POSTS6, NEW_EXTRAS6
POSTS = POSTS + NEW_POSTS + NEW_POSTS4 + NEW_POSTS5 + NEW_POSTS6
EXTRAS.update(NEW_EXTRAS6)
EXTRAS.update(NEW_EXTRAS5)
EXTRAS.update(NEW_EXTRAS)
EXTRAS.update(NEW_EXTRAS4)
for _s, _rel in {
    "how-to-get-cited-by-chatgpt-and-perplexity": ["how-to-appear-in-google-ai-overviews", "how-to-write-answer-first-content", "digital-pr-for-geo"],
    "how-to-measure-ai-visibility": ["generative-engine-optimization-tools", "how-to-get-cited-by-chatgpt-and-perplexity", "should-you-block-ai-crawlers"],
    "what-is-suede-seo": ["generative-engine-optimization-services", "geo-vs-aeo-vs-seo", "how-to-appear-in-google-ai-overviews"],
    "geo-vs-aeo-vs-seo": ["generative-engine-optimization-services", "is-seo-dead", "how-to-appear-in-google-ai-overviews"],
    "how-to-write-answer-first-content": ["ai-generated-content-seo", "how-to-appear-in-google-ai-overviews", "schema-markup-for-ai-search"],
    "entity-seo-for-small-businesses": ["local-seo-google-business-profile", "what-is-e-e-a-t", "schema-markup-for-ai-search"],
    "ai-generated-content-seo": ["what-is-e-e-a-t", "how-to-write-answer-first-content", "is-seo-dead"],
    "is-seo-dead": ["zero-click-search", "geo-vs-aeo-vs-seo", "how-to-appear-in-google-ai-overviews"],
    "schema-markup-for-ai-search": ["chatgpt-shopping", "entity-seo-for-small-businesses", "technical-seo-for-ai-search"],
}.items():
    EXTRAS[_s]["related"] = _rel
BYSLUG = {p["slug"]: p for p in POSTS}
LATEST = sorted(POSTS, key=lambda p: p.get("published", DATE), reverse=True)

def pub(p):
    return p.get("published", DATE)

def modified(p):
    return POST_MODIFIED.get(p["slug"], MODIFIED)

def human(d, short=False):
    import datetime
    dt = datetime.date.fromisoformat(d)
    return dt.strftime("%b %-d, %Y" if short else "%B %-d, %Y")

src = (ROOT / "proof-of-creation/index.html").read_text()
masthead = re.search(r'<div class="sx-ann">.*?</header>', src, re.S).group(0)
masthead = masthead.replace("<span>Ownership Rails</span>", "<span>Blog</span>")
footer = re.search(r'<footer class="site-footer">.*?</footer>', src, re.S).group(0)
pro_service = re.search(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "ProfessionalService".*?</script>', src, re.S).group(0)

def attr(s):
    return H.escape(s, quote=True)

def cover_url(slug, ext="png", w=None):
    suffix = f"-{w}" if w else ""
    return f"{SITE}/assets/img/blog/{slug}{suffix}.{ext}"

def cover_alt(p):
    return f"Cover image for “{p['h1']}”, a Suede blog guide"

def head(title, desc, url, keywords, og_type, ld_blocks, og_image, og_alt, published=None, preload=None, modified_on=MODIFIED):
    article_meta = ""
    if published:
        article_meta = f'''
  <meta property="article:author" content="Jason Colapietro">
  <meta property="article:published_time" content="{published}T00:00:00Z">
  <meta property="article:modified_time" content="{modified_on}T00:00:00Z">
  <meta property="article:section" content="AI search">'''
    pl = f'\n  <link rel="preload" as="image" href="{preload[0]}" imagesrcset="{preload[1]}" imagesizes="{preload[2]}" fetchpriority="high">' if preload else ""
    lds = "\n".join(f'  <script type="application/ld+json">\n  {json.dumps(b, ensure_ascii=False)}\n  </script>' for b in ld_blocks)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" href="/favicon.ico?v=3" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=3">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v=3">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
  <link rel="manifest" href="/site.webmanifest">
  <title>{H.escape(title)}</title>
  <meta name="description" content="{attr(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="application/rss+xml" title="Suede blog" href="{SITE}/blog/feed.xml">
  <meta property="og:title" content="{attr(title)}">
  <meta property="og:description" content="{attr(desc)}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:alt" content="{attr(og_alt)}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="{og_type}">{article_meta}
  <meta property="og:site_name" content="Suede">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{attr(title)}">
  <meta name="twitter:description" content="{attr(desc)}">
  <meta name="twitter:image" content="{og_image}">
  <meta name="twitter:image:alt" content="{attr(og_alt)}">
  <meta name="twitter:site" content="@AISUEDE">
  <meta name="twitter:creator" content="@johnnysuede">
  <meta name="author" content="Jason Colapietro">
  <meta name="keywords" content="{attr(keywords)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..800&family=JetBrains+Mono:wght@400..600&display=swap" rel="stylesheet">{pl}
  <link rel="stylesheet" href="/assets/css/site.css?v=20261017">
  <link rel="stylesheet" href="/assets/css/theme.css?v={CSSV}">
  <script defer src="/assets/js/site.js?v=20261121"></script>
{lds}
{pro_service}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
{masthead}
'''

def tail():
    return f'''  {footer}
  <script src="https://suedeai.ai/agent-view.js" defer></script>
  <script defer src="/assets/js/masthead.js?v=20261210"></script>

<script defer src="/email-signup.js" data-name="Suede" data-title="Get updates from Suede" data-privacy="https://suedeai.org/privacy/"></script>
</body>
</html>
'''

AUTHOR = {"@id": "https://suedeai.ai/founder#person", "@type": "Person", "name": "Jason Colapietro", "url": "https://suedeai.ai/founder"}
PUBLISHER = {"@id": "https://suedeai.ai/#organization"}

def sidebar(current=None):
    items = "\n".join(
        f'          <li><a href="/blog/{p["slug"]}/"{" aria-current=\"page\"" if p["slug"] == current else ""}>{H.escape(p["h1"])}</a></li>'
        for p in POSTS)
    return f'''      <aside class="sidebar-nav">
        <h2>Suede blog</h2>
        <ul>
{items}
          <li><a href="https://suedeai.agency/" target="_blank" rel="noopener">Suede SEO practice</a></li>
          <li><a href="/contact/">Talk to Suede</a></li>
        </ul>
      </aside>'''

AUTHOR_PANEL = '''        <article class="panel panel--author">
          <p class="eyebrow">About the author</p>
          <p><strong><a href="/jason-colapietro/">Jason Colapietro</a></strong> is the founder and CEO of Suede and runs Suede SEO, its GEO, AEO and SEO practice. He has 63 pull requests merged across 54 external repositories, holds five Semrush Academy certificates and HubSpot Academy’s AEO Fundamentals certification, and wrote <a href="https://suedeai.ai/seo/book" target="_blank" rel="noopener">The Screenshot</a>, Suede’s book on getting cited in AI answers.</p>
        </article>'''

def slugify(t):
    t = re.sub(r"<[^>]+>", "", H.unescape(t)).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60].rstrip("-")

def add_h2_ids(body):
    seen = set()
    def rep(m):
        attrs, text = m.group(1), m.group(2)
        if "id=" in attrs:
            return m.group(0)
        i = slugify(text); base = i; n = 2
        while i in seen:
            i = f"{base}-{n}"; n += 1
        seen.add(i)
        return f'<h2{attrs} id="{i}">{text}</h2>'
    return re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, body)

def toc(body):
    items = []
    for m in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', body):
        items.append(f'<li><a href="#{m.group(1)}">{re.sub(r"^[0-9]+[.] ", "", re.sub(r"<[^>]+>", "", m.group(2)))}</a></li>')
    return f'''
        <nav class="toc" aria-label="In this guide">
          <p class="toc__label">In this guide</p>
          <ol>{"".join(items)}</ol>
        </nav>'''

def insert_after_h2(body, h2text, html):
    i = body.find(f"<h2>{h2text}</h2>")
    assert i >= 0, h2text
    j = body.find("</article>", i)
    assert j >= 0, h2text
    j += len("</article>")
    return body[:j] + html + body[j:]

def insert_before_faq(body, html):
    for cta in ("<h2>Have it done for you</h2>", "<h2>Where this fits</h2>"):
        c = body.find(cta)
        if c >= 0:
            a = body.rfind('<article class="panel">', 0, c)
            k = body.rfind("\n", 0, a)
            return body[:k] + html + body[k:]
    i = body.find('<section class="panel faq-block"')
    if i < 0:
        return body + html
    k = body.rfind("\n", 0, i)
    return body[:k] + html + body[k:]

def stack_tables(body):
    def fix(m):
        t = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r'<th scope="col">(.*?)</th>', t)]
        def row(rm):
            r = rm.group(0); i = [0]
            def td(cm):
                i[0] += 1
                lab = heads[i[0]] if i[0] < len(heads) else ""
                return f'<td data-label="{H.escape(lab, quote=True)}">'
            return re.sub(r"<td>", td, r)
        t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
        return t.replace('class="cmp"', 'class="cmp cmp--stack"', 1)
    return re.sub(r'<table class="cmp">.*?</table>', fix, body, flags=re.S)

def words(html):
    text = re.sub(r"<[^>]+>", " ", html)
    return len(re.findall(r"\b\w[\w’'-]*\b", H.unescape(text)))

def picture(p, sizes, eager=False, cls="post-cover"):
    s = p["slug"]
    srcset = f"/assets/img/blog/{s}-600.webp 600w, /assets/img/blog/{s}-1200.webp 1200w"
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}"><img class="{cls}__img" src="/assets/img/blog/{s}.png" alt="{attr(cover_alt(p))}" width="1200" height="630" {loading}></picture>'

def related(p):
    cards = []
    for s in EXTRAS[p["slug"]]["related"]:
        r = BYSLUG[s]
        cards.append(f'''<li><a href="/blog/{s}/">{picture(r, "(max-width: 700px) 92vw, 260px", cls="related")}<span class="related__eyebrow">{H.escape(r["eyebrow"])}</span><strong>{H.escape(r["h1"])}</strong></a></li>''')
    return f'''
        <section class="related" aria-labelledby="related-title">
          <h2 id="related-title">Related guides</h2>
          <ul class="related-grid">{"".join(cards)}</ul>
        </section>'''

def compose_body(p):
    x = EXTRAS[p["slug"]]
    body = tag_assessment(p["body"], "blog", p["slug"])
    for h2text, html in x.get("after", {}).items():
        body = insert_after_h2(body, h2text, html)
    if x.get("deep"):
        body = insert_before_faq(body, x["deep"])
    if x.get("before_faq"):
        body = insert_before_faq(body, x["before_faq"])
    body = x.get("top", "") + body
    body = stack_tables(body)
    body = add_h2_ids(body)
    return body

def takeaways(p):
    extra = EXTRAS[p["slug"]]
    li = "".join(f"<li>{H.escape(t, quote=False)}</li>" for t in extra["takeaways"])
    for phrase, href in extra.get("takeaway_links", {}).items():
        li = li.replace(phrase, f'<a href="{href}">{phrase}</a>', 1)
    return f'''
        <aside class="takeaways" aria-label="Key takeaways">
          <p class="takeaways__label">Key takeaways</p>
          <ul>{li}</ul>
        </aside>'''

def build_post(p):
    url = f"{SITE}/blog/{p['slug']}/"
    x = EXTRAS[p["slug"]]
    body = compose_body(p)
    wc = words(p["lede"] + body)
    minutes = max(1, round(wc / 230))
    img = {"@type": "ImageObject", "url": cover_url(p["slug"]), "width": 1200, "height": 630, "caption": cover_alt(p)}
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "name": p["title"], "url": url, "description": p["description"],
         "isPartOf": {"@type": "WebSite", "name": "Suede", "url": SITE + "/"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": cover_url(p["slug"])},
         "author": {"@id": AUTHOR["@id"], "name": "Jason Colapietro"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Suede", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]},
    ]
    posting = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["h1"], "description": p["description"],
               "mainEntityOfPage": url, "url": url, "image": img, "author": AUTHOR, "publisher": PUBLISHER,
               "datePublished": pub(p), "dateModified": modified(p), "inLanguage": "en-US", "wordCount": wc,
               "timeRequired": f"PT{minutes}M",
               "keywords": p["keywords"], "isPartOf": {"@type": "Blog", "@id": SITE + "/blog/#blog", "name": "Suede blog", "url": SITE + "/blog/"}}
    blocks = [{"@context": "https://schema.org", "@graph": graph}, posting]
    if p.get("faq"):
        blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in p["faq"]]})
    if p.get("howto"):
        blocks.append({"@context": "https://schema.org", "@type": "HowTo", "name": p["h1"], "image": cover_url(p["slug"]), "step": [
            {"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(p["howto"])]})
    s = p["slug"]
    sizes = "(max-width: 700px) 92vw, 760px"
    preload = (f"/assets/img/blog/{s}-1200.webp", f"/assets/img/blog/{s}-600.webp 600w, /assets/img/blog/{s}-1200.webp 1200w", sizes)
    out = head(p["title"], p["description"], url, p["keywords"], "article", blocks, cover_url(s), cover_alt(p), published=pub(p), preload=preload, modified_on=modified(p))
    out += f'''  <main id="main-content" class="site-shell">
    <section class="page-hero">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://suedeai.org/">Suede</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li aria-current="page">{H.escape(p["h1"])}</li>
        </ol>
      </nav>
      <span class="eyebrow">{H.escape(p["eyebrow"])}</span>
      <h1>{H.escape(p["h1"])}</h1>
      <p class="lede">{p["lede"]}</p>
      <p class="byline">By <a href="/jason-colapietro/">Jason Colapietro</a> · Founder &amp; CEO of Suede · Published <time datetime="{pub(p)}">{human(pub(p))}</time>{"" if pub(p) == MODIFIED else f' · Updated <time datetime="{MODIFIED}">{human(MODIFIED)}</time>'} · {minutes} min read</p>
    </section>
    <div class="page-layout">
      <div class="content-stack">
        <figure class="post-cover">{picture(p, sizes, eager=True)}</figure>{takeaways(p)}{toc(body)}{body}
{related(p)}
{AUTHOR_PANEL}
      </div>
{sidebar(s)}
    </div>
  </main>
'''
    out += tail()
    d = ROOT / "blog" / s
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out)
    return wc

INDEX_TITLE = "Suede Blog: SEO, GEO, AEO and AI Search Guides"
INDEX_DESC = "The Suede blog: guides to SEO, GEO and AEO, AI crawlers, schema, llms.txt and getting cited by ChatGPT and Perplexity, from the team behind Suede SEO."

def build_index():
    url = SITE + "/blog/"
    # Listing items carry no dateModified: sync-lastmod stamps every "dateModified" on a page with
    # that page's own last commit, so an item could only repeat /blog/'s date, never its post's.
    # Each post's own page carries its date.
    graph = [
        {"@type": ["CollectionPage"], "@id": url + "#webpage", "name": INDEX_TITLE, "url": url, "description": INDEX_DESC,
         "isPartOf": {"@type": "WebSite", "name": "Suede", "url": SITE + "/"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": DEFAULT_OG}},
        # The author is defined here, nested as on each post, and every listed post names it by @id.
        # Not a top-level node: tests/discovery_entities.test.js holds top-level founder Person nodes
        # to the full canonical record.
        {"@type": "Blog", "@id": url + "#blog", "name": "Suede blog", "url": url, "publisher": PUBLISHER,
         "author": AUTHOR,
         "blogPost": [{"@type": "BlogPosting", "headline": p["h1"], "url": f"{SITE}/blog/{p['slug']}/", "datePublished": pub(p),
                       "author": {"@id": AUTHOR["@id"]}, "image": cover_url(p["slug"])} for p in LATEST]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Suede", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]},
    ]
    out = head(INDEX_TITLE, INDEX_DESC, url, "Suede blog, Suede SEO, SEO, GEO, AEO, AI search, AI crawlers, llms.txt, schema markup, entity SEO",
               "website", [{"@context": "https://schema.org", "@graph": graph}], DEFAULT_OG, DEFAULT_OG_ALT)
    cards = []
    for i, p in enumerate(LATEST):
        cards.append(f'''          <li class="post-card">
            <a class="post-card__media" href="/blog/{p["slug"]}/" tabindex="-1" aria-hidden="true">{picture(p, "(max-width: 700px) 92vw, 320px", eager=(i == 0), cls="post-card")}</a>
            <div class="post-card__body">
              <p class="post-card__meta">{H.escape(p["eyebrow"])} · {"New" if pub(p) == MODIFIED else "Updated"} <time datetime="{MODIFIED}">{human(MODIFIED, True)}</time></p>
              <h2><a href="/blog/{p["slug"]}/">{H.escape(p["h1"])}</a></h2>
              <p>{H.escape(p["card"])}</p>
            </div>
          </li>''')
    topics = [
        ("Start here", ["what-is-suede-seo", "seo-for-small-business", "geo-vs-aeo-vs-seo", "is-seo-dead", "zero-click-search", "generative-engine-optimization-services"]),
        ("Get cited", ["how-to-appear-in-google-ai-overviews", "how-to-get-cited-by-chatgpt-and-perplexity", "chatgpt-shopping", "how-to-write-answer-first-content", "ai-generated-content-seo", "what-is-e-e-a-t", "digital-pr-for-geo"]),
        ("Technical", ["should-you-block-ai-crawlers", "technical-seo-for-ai-search", "on-page-seo-checklist", "what-is-llms-txt", "schema-markup-for-ai-search"]),
        ("Local, entity and measurement", ["local-seo-google-business-profile", "entity-seo-for-small-businesses", "google-search-console-guide", "generative-engine-optimization-tools", "how-to-measure-ai-visibility"]),
    ]
    tp = "".join(f'<div><p class="topics__label">{t}</p><ul>' + "".join(f'<li><a href="/blog/{s}/">{H.escape(BYSLUG[s]["h1"])}</a></li>' for s in ss) + "</ul></div>" for t, ss in topics)
    out += f'''  <main id="main-content" class="site-shell">
    <section class="page-hero">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://suedeai.org/">Suede</a></li>
          <li aria-current="page">Blog</li>
        </ol>
      </nav>
      <span class="eyebrow">Suede blog</span>
      <h1>The Suede blog: SEO, GEO and AI search, explained</h1>
      <p class="lede">Guides to how search engines and AI assistants find, read and cite a business, written by <a href="/jason-colapietro/">Jason Colapietro</a> and the team behind <a href="https://suedeai.agency/" target="_blank" rel="noopener">Suede SEO</a>. Each one comes with diagrams, worked examples and a checklist. The original research lives on the <a href="https://suedeai.ai/blog" target="_blank" rel="noopener">company blog at suedeai.ai</a>.</p>
    </section>
    <div class="page-layout">
      <div class="content-stack">
        <nav class="topics" aria-label="Guides by topic">{tp}</nav>
        <ul class="post-list post-list--media">
{chr(10).join(cards)}
        </ul>
        <article class="panel">
          <h2>Want it done for you?</h2>
          <p><a href="https://suedeai.agency/" target="_blank" rel="noopener">Suede SEO</a> runs GEO, AEO and SEO as one engagement and ships the fixes into your site. Its free assessment returns a dated baseline of the answers buyers see and a prioritized fix list within three business days.</p>
        </article>
      </div>
{sidebar()}
    </div>
  </main>
'''
    out += tail()
    (ROOT / "blog" / "index.html").write_text(out)

def build_feed():
    items = "\n".join(f'''    <item>
      <title>{H.escape(p["h1"])}</title>
      <link>{SITE}/blog/{p["slug"]}/</link>
      <guid isPermaLink="true">{SITE}/blog/{p["slug"]}/</guid>
      <pubDate>{"Fri, 11 Dec 2026" if pub(p) == "2026-12-11" else "Thu, 10 Dec 2026"} 00:00:00 GMT</pubDate>
      <description>{H.escape(p["description"])}</description>
      <enclosure url="{cover_url(p["slug"])}" type="image/png" length="{(ROOT / "assets/img/blog" / (p["slug"] + ".png")).stat().st_size if (ROOT / "assets/img/blog" / (p["slug"] + ".png")).exists() else 0}"/>
    </item>''' for p in LATEST)
    (ROOT / "blog" / "feed.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Suede blog</title>
    <link>{SITE}/blog/</link>
    <atom:link href="{SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Guides to SEO, GEO, AEO and AI search from Suede.</description>
    <language>en-us</language>
    <lastBuildDate>Fri, 11 Dec 2026 00:00:00 GMT</lastBuildDate>
{items}
  </channel>
</rss>
''')

def covers_json(path):
    items = []
    for p in POSTS:
        n = len(p["h1"])
        size = 64 if n <= 40 else 58 if n <= 52 else 52 if n <= 62 else 46
        items.append({"slug": p["slug"], "h1": p["h1"], "eyebrow": p["eyebrow"], "lines": EXTRAS[p["slug"]]["cover"], "size": size})
    Path(path).write_text(json.dumps(items, ensure_ascii=False))

if __name__ == "__main__":
    if "--covers-json" in sys.argv:
        covers_json(sys.argv[-1]); sys.exit()
    for p in POSTS:
        print(f'{build_post(p):5d} words  {p["slug"]}')
    build_index()
    build_feed()
