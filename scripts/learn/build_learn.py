"""Build the /learn/ reference library: a hub, the explainers and the glossary.

    python3 scripts/learn/build_learn.py            write learn/**/index.html
    python3 scripts/learn/build_learn.py --llms     print the llms.txt and llms-full.txt blocks
    python3 scripts/learn/build_learn.py --sitemap  print the sitemap.xml entries

The masthead, footer, author panel and asset tags are copied from
proof-of-creation/index.html at build time, so the pages stay in step with the
rest of the site. Page copy lives in learn_pages_a.py, learn_pages_b.py,
learn_pages_c.py and learn_glossary.py. Every legal, standards and platform fact
in that copy was checked against the source it links on the page's checked date
(CHECKED below unless the page sets its own); recheck before editing.
"""
import datetime
import html as H
import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).resolve().parents[1])]
from reading_links import tag_assessment
from learn_pages_a import PAGES_A
from learn_pages_b import PAGES_B
from learn_pages_c import PAGES_C
from learn_glossary import GLOSSARY, GLOSSARY_META

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://suedeai.org"
PUBLISHED = "2026-12-21"
MODIFIED = "2027-01-02"
CHECKED = "2026-12-21"
AGENT_CHECKED = "2026-12-22"
SOURCES_NOTE = (
    "These are the main sources for the legal and standards facts on this page, last checked on {checked}. "
    "This page is general information, not legal advice."
)
OG_IMAGE = "https://suedeai.org/assets/img/og-suede.png?v=20261223"
OG_ALT = "Suede, an AI engineering and digital marketing company. AI agents, custom software and AI search visibility."
AUTHOR = {"@id": "https://suedeai.ai/founder#person", "@type": "Person", "name": "Jason Colapietro", "url": "https://suedeai.ai/founder"}
PUBLISHER = {"@type": "Organization", "@id": "https://suedeai.ai/#organization", "name": "Suede", "url": "https://suedeai.ai"}
HUB_URL = SITE + "/learn/"
HUB_TITLE = "AI Copyright, Provenance and Agentic Commerce Guides | Suede"
HUB_H1 = "Reference guides to ownership, provenance, royalties and agentic commerce"
HUB_DESC = "Sourced guides from Suede on copyright and AI, C2PA, watermarking, AI training licenses, voice and likeness law, music royalties and AI agent payments."
HUB_KEYWORDS = "AI copyright, ownership guides, content provenance guides, AI copyright explainers, AI licensing reference, music royalty reference, voice and likeness law reference, agentic commerce guides"

PAGES = PAGES_A + PAGES_B + PAGES_C
BYSLUG = {p["slug"]: p for p in PAGES}

# Hub order and grouping. Every explainer appears exactly once.
GROUPS = [
    ("Copyright and AI", ["can-you-copyright-ai-generated-work", "copyright-registration-vs-proof-of-creation", "how-to-document-your-creative-process"]),
    ("Provenance", ["c2pa-content-credentials", "ai-watermarking-vs-provenance"]),
    ("Licensing and AI use", ["ai-training-data-licensing", "machine-readable-licensing-for-ai"]),
    ("Identity and royalties", ["ai-voice-and-likeness-laws", "music-royalties-explained"]),
    ("Agentic commerce", ["x402-protocol", "ai-agent-payment-protocols", "prepare-store-for-ai-shopping-agents"]),
]
ORDER = [s for _, slugs in GROUPS for s in slugs]
assert sorted(ORDER) == sorted(BYSLUG), "GROUPS must list every explainer once"

src = (ROOT / "proof-of-creation/index.html").read_text()
masthead = re.search(r'<div class="sx-ann">.*?</header>', src, re.S).group(0)
assert "<span>Ownership Rails</span>" in masthead
masthead = masthead.replace("<span>Ownership Rails</span>", "<span>Learn</span>")
footer = re.search(r'<footer class="site-footer">.*?</footer>', src, re.S).group(0)
author_panel = re.search(r'<article class="panel panel--author">.*?</article>', src, re.S).group(0)
site_css = re.search(r'<link rel="stylesheet" href="/assets/css/site\.css[^"]*">', src).group(0)
theme_css = re.search(r'<link rel="stylesheet" href="/assets/css/theme\.css[^"]*">', src).group(0)
site_js = re.search(r'<script defer src="/assets/js/site\.js[^"]*"></script>', src).group(0)
masthead_js = re.search(r'<script defer src="/assets/js/masthead\.js[^"]*"></script>', src).group(0)


def attr(s):
    return H.escape(s, quote=True)


def human(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")


def words(markup):
    text = re.sub(r"<[^>]+>", " ", markup)
    return len(re.findall(r"\b\w[\w’'-]*\b", H.unescape(text)))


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
        i = slugify(text)
        base, n = i, 2
        while i in seen:
            i = f"{base}-{n}"
            n += 1
        seen.add(i)
        return f'<h2{attrs} id="{i}">{text}</h2>'

    return re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, body)


def toc(body):
    items = "".join(
        f'<li><a href="#{m.group(1)}">{re.sub(r"<[^>]+>", "", m.group(2))}</a></li>'
        for m in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', body))
    return f'''
        <nav class="toc" aria-label="On this page">
          <p class="toc__label">On this page</p>
          <ol>{items}</ol>
        </nav>'''


def stack_tables(body):
    """Give each cell its column label so tables stack on small screens."""
    def fix(m):
        t = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r'<th scope="col">(.*?)</th>', t)]

        def row(rm):
            i = [0]

            def td(_):
                i[0] += 1
                lab = heads[i[0]] if i[0] < len(heads) else ""
                return f'<td data-label="{attr(lab)}">'

            return re.sub(r"<td>", td, rm.group(0))

        t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
        # site.css keeps row headers on one line; these tables use sentence-length
        # row headers, so let them wrap instead of forcing a sideways scroll.
        t = t.replace('<th scope="row">', '<th scope="row" style="white-space:normal;min-width:9.5rem">')
        return t.replace('class="cmp"', 'class="cmp cmp--stack"', 1)

    return re.sub(r'<table class="cmp">.*?</table>', fix, body, flags=re.S)


def head(title, desc, url, keywords, og_type, ld_blocks, article=False, published=PUBLISHED, modified=MODIFIED):
    article_meta = ""
    if article:
        article_meta = f'''
  <meta property="article:author" content="Jason Colapietro">
  <meta property="article:published_time" content="{published}T00:00:00Z">
  <meta property="article:modified_time" content="{modified}T00:00:00Z">
  <meta property="article:section" content="Learn">'''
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
  <meta property="og:title" content="{attr(title)}">
  <meta property="og:description" content="{attr(desc)}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{OG_ALT}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="{og_type}">{article_meta}
  <meta property="og:site_name" content="Suede">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{attr(title)}">
  <meta name="twitter:description" content="{attr(desc)}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="twitter:image:alt" content="{OG_ALT}">
  <meta name="author" content="Jason Colapietro">
  <meta name="keywords" content="{attr(keywords)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="twitter:site" content="@AISUEDE">
  <meta name="twitter:creator" content="@johnnysuede">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..800&family=JetBrains+Mono:wght@400..600&display=swap" rel="stylesheet">
  {site_css}
  {theme_css}
  {site_js}
{lds}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
{masthead}
'''


def tail():
    return f'''  {footer}
  <script src="https://suedeai.ai/agent-view.js" defer></script>
  {masthead_js}

<script defer src="/email-signup.js" data-name="Suede" data-title="Get updates from Suede" data-privacy="https://suedeai.org/privacy/"></script>
</body>
</html>
'''


def short(p):
    return p.get("crumb", p["h1"])


def sidebar(current=None):
    def cur(slug):
        return ' aria-current="page"' if slug == current else ""

    items = "\n".join(f'          <li><a href="/learn/{s}/"{cur(s)}>{H.escape(short(BYSLUG[s]))}</a></li>' for s in ORDER)
    return f'''      <aside class="sidebar-nav">
        <h2>Learn</h2>
        <ul>
          <li><a href="/learn/"{cur("")}>All guides</a></li>
{items}
          <li><a href="/learn/glossary/"{cur("glossary")}>Glossary</a></li>
          <li><a href="/creator-ownership/">Creator ownership hub</a></li>
          <li><a href="/contact/">Talk to Suede</a></li>
        </ul>
      </aside>'''


def breadcrumb_ld(name, url):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Suede", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Learn", "item": HUB_URL},
        {"@type": "ListItem", "position": 3, "name": name, "item": url}]}


def webpage_ld(p, url):
    return {"@type": "WebPage", "@id": url + "#webpage", "name": p["title"], "url": url, "description": p["description"],
            "isPartOf": {"@type": "WebSite", "name": "Suede", "url": SITE + "/"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE},
            "author": {"@id": AUTHOR["@id"], "name": "Jason Colapietro"}}


def hero(p, crumb, minutes=None):
    read = f" · {minutes} min read" if minutes else ""
    return f'''  <main id="main-content" class="site-shell">
    <section class="page-hero">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://suedeai.org/">Suede</a></li>
          <li><a href="/learn/">Learn</a></li>
          <li aria-current="page">{H.escape(crumb)}</li>
        </ol>
      </nav>
      <span class="eyebrow">{H.escape(p["eyebrow"])}</span>
      <h1>{H.escape(p["h1"])}</h1>
      <p class="lede">{p["lede"]}</p>
      <p class="byline">By <a href="/jason-colapietro/">Jason Colapietro</a> · Founder &amp; CEO of Suede · Last updated <time datetime="{MODIFIED}">{human(MODIFIED)}</time>{read}</p>
    </section>
'''


def faq_block(p):
    rows = "".join(f"\n          <h3>{H.escape(q, quote=False)}</h3>\n          <p>{H.escape(a, quote=False)}</p>" for q, a in p["faq"])
    return f'''
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">{H.escape(p["faq_title"])}</h2>{rows}
        </section>'''


def sources_block(p):
    items = "".join(f'\n            <li><a href="{attr(u)}" target="_blank" rel="noopener">{H.escape(t, quote=False)}</a></li>' for t, u in p["sources"])
    return f'''
        <article class="panel">
          <span class="eyebrow">Sources</span>
          <h2 id="sources">Where do these facts come from?</h2>
          <p>{p.get("sources_note", SOURCES_NOTE).format(checked=human(p.get("checked", CHECKED)))}</p>
          <ul>{items}
          </ul>
        </article>'''


def related_block(p):
    items = "".join(f'\n            <li><a href="/learn/{s}/">{H.escape(BYSLUG[s]["h1"])}</a></li>' for s in p["related"])
    return f'''
        <article class="panel">
          <span class="eyebrow">Keep reading</span>
          <h2 id="related-guides">Related guides</h2>
          <ul>{items}
            <li><a href="/learn/glossary/">Glossary of ownership, provenance, licensing and royalty terms</a></li>
            <li><a href="/learn/">All Learn guides</a></li>
          </ul>
        </article>'''


# Pages a creator acts from carry a button above the fold of the article body.
REGISTER_PAGES = {
    "can-you-copyright-ai-generated-work", "copyright-registration-vs-proof-of-creation",
    "how-to-document-your-creative-process", "c2pa-content-credentials",
    "ai-watermarking-vs-provenance", "music-royalties-explained",
}
REGISTER_ROW = '''
        <div class="button-row"><a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a></div>'''


def takeaways(p):
    li = "".join(f"<li>{t}</li>" for t in p["takeaways"])
    return f'''
        <aside class="takeaways" aria-label="Key takeaways">
          <p class="takeaways__label">Key takeaways</p>
          <ul>{li}</ul>
        </aside>'''


def curly(text):
    """Typographic apostrophes for FAQ text, so the visible copy and the JSON-LD match the body."""
    return re.sub(r"(?<=\w)'(?=\w)|(?<=s)'(?=\s)", "’", text)


def build_page(p):
    p = dict(p, faq=[(curly(q), curly(a)) for q, a in p["faq"]])
    url = f"{SITE}/learn/{p['slug']}/"
    # Link repairs update the page metadata independently of editorial review dates.
    modified = p.get("modified", MODIFIED)
    body = tag_assessment(p["body"], "learn", p["slug"])
    body = add_h2_ids(stack_tables(body))
    faq = faq_block(p)
    wc = words(p["lede"] + body + faq)
    minutes = max(1, round(wc / 230))
    article = {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["description"],
               "mainEntityOfPage": url, "url": url, "image": OG_IMAGE, "author": AUTHOR, "publisher": PUBLISHER,
               "datePublished": p.get("published", PUBLISHED), "dateModified": modified, "inLanguage": "en-US", "wordCount": wc,
               "timeRequired": f"PT{minutes}M", "keywords": p["keywords"],
               "citation": [u for _, u in p["sources"]],
               "isPartOf": {"@type": "CollectionPage", "@id": HUB_URL + "#webpage", "name": "Suede Learn", "url": HUB_URL}}
    blocks = [{"@context": "https://schema.org", "@graph": [webpage_ld(p, url), breadcrumb_ld(short(p), url)]}, article,
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]
    if p.get("howto"):
        blocks.append({"@context": "https://schema.org", "@type": "HowTo", "name": p["h1"], "image": OG_IMAGE, "step": [
            {"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(p["howto"])]})
    out = head(p["title"], p["description"], url, p["keywords"], "article", blocks, article=True,
               published=p.get("published", PUBLISHED), modified=modified)
    out += hero(p, short(p), minutes)
    full_body = body + faq + sources_block(p) + related_block(p)
    out += f'''    <div class="page-layout">
      <div class="content-stack">{takeaways(p)}{REGISTER_ROW if p["slug"] in REGISTER_PAGES else ""}{toc(full_body)}{full_body}
        {author_panel}
      </div>
{sidebar(p["slug"])}
    </div>
  </main>
'''
    out += tail()
    d = ROOT / "learn" / p["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out)
    return wc


def term_id(term):
    return slugify(term["term"]) if "id" not in term else term["id"]


def build_glossary():
    p = GLOSSARY_META
    url = f"{SITE}/learn/glossary/"
    terms = sorted(GLOSSARY, key=lambda t: t["term"].lower())
    ids = [term_id(t) for t in terms]
    assert len(ids) == len(set(ids)), "glossary anchors must be unique"
    letters = sorted({t["term"][0].upper() for t in terms})
    panels = []
    for letter in letters:
        rows = []
        for t in (x for x in terms if x["term"][0].upper() == letter):
            more = f' <a href="{t["more"][0]}">{H.escape(t["more"][1])}</a>' if t.get("more") else ""
            rows.append(f'''
          <h3 id="{term_id(t)}">{H.escape(t["term"])}</h3>
          <p>{t["def"]}{more}</p>''')
        panels.append(f'''
        <article class="panel">
          <h2 id="letter-{letter.lower()}">{letter}</h2>{"".join(rows)}
        </article>''')
    body = "".join(panels)
    index = " ".join(f'<a href="#letter-{l.lower()}">{l}</a>' for l in letters)
    wc = words(p["lede"] + body)
    defined = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": url + "#terms", "name": p["h1"], "url": url,
               "description": p["description"], "inLanguage": "en-US", "publisher": PUBLISHER,
               "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": f"{url}#{term_id(t)}", "name": t["term"],
                                   "description": re.sub(r"<[^>]+>", "", H.unescape(t["def"])),
                                   "url": f"{url}#{term_id(t)}", "inDefinedTermSet": {"@id": url + "#terms"}} for t in terms]}
    page = webpage_ld(p, url)
    page["dateModified"] = MODIFIED
    page["datePublished"] = PUBLISHED
    page["mainEntity"] = {"@id": url + "#terms"}
    blocks = [{"@context": "https://schema.org", "@graph": [page, breadcrumb_ld("Glossary", url)]}, defined]
    out = head(p["title"], p["description"], url, p["keywords"], "article", blocks, article=True)
    out += hero(p, "Glossary")
    out += f'''    <div class="page-layout">
      <div class="content-stack">
        <nav class="toc" aria-label="Glossary index">
          <p class="toc__label">{len(terms)} terms, A to Z</p>
          <p>{index}</p>
        </nav>{body}
        <article class="panel">
          <span class="eyebrow">Next step</span>
          <h2 id="next-step">Put the terms to work</h2>
          <p>The <a href="/learn/">Learn guides</a> explain each topic in depth, with sources. For the system these terms describe, start at <a href="/creator-ownership/">creator ownership</a> and follow it through <a href="/proof-of-creation/">proof of creation</a>, <a href="/content-provenance/">content provenance</a>, <a href="/programmable-ip/">programmable IP</a> and <a href="/royalties/">AI royalties</a>. Definitions were last checked on {human(CHECKED)}, and the agent payment and commerce terms added since on {human(AGENT_CHECKED)}. This page is general information, not legal advice.</p>
          <div class="button-row">
            <a class="button button--primary" href="/learn/">Browse the guides</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>
        {author_panel}
      </div>
{sidebar("glossary")}
    </div>
  </main>
'''
    out += tail()
    d = ROOT / "learn" / "glossary"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(out)
    return wc, len(terms)


def build_hub():
    listed = [(f"{SITE}/learn/{s}/", BYSLUG[s]["h1"]) for s in ORDER] + [(f"{SITE}/learn/glossary/", GLOSSARY_META["h1"])]
    graph = [
        {"@type": "CollectionPage", "@id": HUB_URL + "#webpage", "name": HUB_TITLE, "url": HUB_URL, "description": HUB_DESC,
         "isPartOf": {"@type": "WebSite", "name": "Suede", "url": SITE + "/"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE},
         "author": {"@id": AUTHOR["@id"], "name": "Jason Colapietro"}, "publisher": PUBLISHER,
         "datePublished": PUBLISHED, "dateModified": MODIFIED, "mainEntity": {"@id": HUB_URL + "#guides"}},
        {"@type": "ItemList", "@id": HUB_URL + "#guides", "name": "Suede Learn guides", "numberOfItems": len(listed),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (u, n) in enumerate(listed)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Suede", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Learn", "item": HUB_URL}]},
    ]
    out = head(HUB_TITLE, HUB_DESC, HUB_URL, HUB_KEYWORDS, "website", [{"@context": "https://schema.org", "@graph": graph}])
    topics = "".join(
        f'<div><p class="topics__label">{H.escape(label)}</p><ul>' +
        "".join(f'<li><a href="/learn/{s}/">{H.escape(short(BYSLUG[s]))}</a></li>' for s in slugs) + "</ul></div>"
        for label, slugs in GROUPS)
    cards = []
    for label, slugs in GROUPS:
        for s in slugs:
            p = BYSLUG[s]
            cards.append(f'''          <li class="post-card">
            <p class="post-card__meta">{H.escape(label)} · Updated <time datetime="{MODIFIED}">{human(MODIFIED)}</time></p>
            <h2><a href="/learn/{s}/">{H.escape(p["h1"])}</a></h2>
            <p>{H.escape(p["card"], quote=False)}</p>
          </li>''')
    cards.append(f'''          <li class="post-card">
            <p class="post-card__meta">Reference · Updated <time datetime="{MODIFIED}">{human(MODIFIED)}</time></p>
            <h2><a href="/learn/glossary/">{H.escape(GLOSSARY_META["h1"])}</a></h2>
            <p>{H.escape(GLOSSARY_META["card"], quote=False)}</p>
          </li>''')
    out += f'''  <main id="main-content" class="site-shell">
    <section class="page-hero">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://suedeai.org/">Suede</a></li>
          <li aria-current="page">Learn</li>
        </ol>
      </nav>
      <span class="eyebrow">Suede Learn</span>
      <h1>{H.escape(HUB_H1)}</h1>
      <p class="lede">Plain-language answers to the questions creators, publishers and their lawyers ask about owning creative work in the AI era, and the questions sellers and developers ask about getting paid by AI agents. Each guide answers one question, links the main sources it relies on, and carries the date it was last checked.</p>
      <p class="byline">By <a href="/jason-colapietro/">Jason Colapietro</a> · Founder &amp; CEO of Suede · Last updated <time datetime="{MODIFIED}">{human(MODIFIED)}</time></p>
    </section>
    <div class="page-layout">
      <div class="content-stack">
        <nav class="topics" aria-label="Guides by topic">{topics}<div><p class="topics__label">Reference</p><ul><li><a href="/learn/glossary/">Glossary</a></li></ul></div></nav>
        <ul class="post-list">
{chr(10).join(cards)}
        </ul>
        <article class="panel">
          <h2>How are these guides written?</h2>
          <p>Every guide opens with the direct answer, then shows the working. Each page links the main sources it relies on, such as the U.S. Copyright Office, statute or bill text, court rulings, published specifications and official platform documentation. Each page lists its sources and the date they were checked, and is revised when the law or the standard changes. The guides are general information, not legal advice.</p>
        </article>
        <article class="panel">
          <h2>Where do the guides fit in Suede’s ownership system?</h2>
          <p>The guides are the reference shelf behind Suede’s thesis pages. Start at <a href="/creator-ownership/">creator ownership</a> for the whole system, then follow it through <a href="/why-copyright-fails/">why copyright alone falls short</a>, <a href="/proof-of-creation/">proof of creation</a>, <a href="/content-provenance/">content provenance</a>, <a href="/programmable-ip/">programmable IP</a>, <a href="/royalties/">AI royalties</a> and <a href="/agentic-commerce/">agentic commerce</a>. Identity questions continue in <a href="/ai-voice-protection/">AI voice protection</a> and <a href="/ai-likeness-protection/">AI likeness protection</a>. The full argument is in <a href="/book/">Stake Your Claim</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="/book/">Get the book preview</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>
      </div>
{sidebar("")}
    </div>
  </main>
'''
    out += tail()
    (ROOT / "learn").mkdir(exist_ok=True)
    (ROOT / "learn" / "index.html").write_text(out)


def llms_blocks():
    lines = ["## Learn", "", f"- [Suede Learn]({HUB_URL}) — sourced reference guides to ownership, provenance, licensing, royalties and agentic commerce, each with sources and a last-checked date"]
    for s in ORDER:
        p = BYSLUG[s]
        lines.append(f"- [{short(p)}]({SITE}/learn/{s}/) — {p['llms']}")
    lines.append(f"- [Glossary]({SITE}/learn/glossary/) — {GLOSSARY_META['llms']}")
    full = ["## Learn", "", f"SUEDE LEARN ({HUB_URL})",
            "Sourced reference guides to ownership, provenance, licensing, royalties and agentic commerce. Each guide answers one question, links the main sources it relies on, and carries the date it was last checked. The guides are general information, not legal advice.", ""]
    for s in ORDER:
        p = BYSLUG[s]
        full += [f"{short(p).upper()} ({SITE}/learn/{s}/)", p["llms_full"], ""]
    full += [f"GLOSSARY ({SITE}/learn/glossary/)", GLOSSARY_META["llms_full"], ""]
    return "\n".join(lines) + "\n", "\n".join(full)


def sitemap_entries():
    urls = [("learn/", "0.8", MODIFIED)]
    urls += [(f"learn/{s}/", "0.7", BYSLUG[s].get("modified", MODIFIED)) for s in ORDER]
    urls.append(("learn/glossary/", "0.7", MODIFIED))
    return "".join(f'''  <url>
    <loc>{SITE}/{u}</loc>
    <lastmod>{modified}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{pr}</priority>
  </url>
''' for u, pr, modified in urls)


if __name__ == "__main__":
    if "--llms" in sys.argv:
        short_block, full_block = llms_blocks()
        print(short_block)
        print("=" * 20)
        print(full_block)
        sys.exit()
    if "--sitemap" in sys.argv:
        print(sitemap_entries(), end="")
        sys.exit()
    for s in ORDER:
        print(f"{build_page(BYSLUG[s]):5d} words  learn/{s}/")
    gw, gn = build_glossary()
    print(f"{gw:5d} words  learn/glossary/ ({gn} terms)")
    build_hub()
    print("       hub    learn/")
