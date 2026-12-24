"""Visuals, takeaways, mistakes and extra depth for each Suede blog post."""
from viz import *

def panel(h2, inner):
    return f'''
        <article class="panel">
          <h2>{h2}</h2>
          {inner}
        </article>'''

def mistakes(items):
    li = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in items)
    return f'''
        <article class="panel panel--mistakes">
          <h2>Common mistakes</h2>
          <ul class="mistakes">{li}</ul>
        </article>'''

INDEX = "https://suedeai.ai/blog/ai-crawler-access-index"
INDEX_A = f'<a href="{INDEX}" target="_blank" rel="noopener">Suede’s AI Crawler Access Index</a>'

EXTRAS = {
  "what-is-suede-seo": {
    "takeaways": [
      "Suede SEO is the GEO, AEO and SEO practice of Suede, at suedeai.agency.",
      "It measures the AI answers buyers see, and Suede’s engineers ship the fixes into the client’s site.",
      "Every engagement starts with a free assessment, returned within three business days.",
      "#1 among Palm Beach County companies in The Manifest’s AI Deployment directory (October 31, 2026).",
    ],
    "cover": ["practice    suedeai.agency", "scope       GEO · AEO · SEO", "layers      8, crawler → follow-up", "baseline    3 business days"],
    "after": {
      "What Suede SEO works on": stack("Full-stack GEO, layer by layer", [
          ("Access", [("Crawler access", "Access record and corrected robots rules, live")]),
          ("Identity", [("Entity and schema", "Entity record and validated JSON-LD on live pages")]),
          ("Evidence", [("Citable pages", "Published pages mapped to the questions they answer"), ("Digital PR", "Pitch material, outlet list, earned or corrected records")]),
          ("Delivery", [("Technical SEO", "Shipped fixes with a live readback"), ("Implementation", "Source change and production URL for every fix")]),
          ("Proof", [("Measurement", "Dated Google, ChatGPT and Perplexity answers, before and after")]),
          ("Follow-up", [("Lead follow-up", "Every inquiry captured with an owner and a next step")]),
        ], 'The eight layers and their deliverables, as listed on <a href="https://suedeai.agency/full-stack-geo" target="_blank" rel="noopener">Suede SEO’s full-stack GEO page</a>.'),
      "How an engagement starts": flow("How a Suede SEO engagement runs", [
          ("Step 1", "Free assessment", "A dated baseline of the answers buyers see, the competitors named and a prioritized fix list, within three business days."),
          ("Step 2", "30-day implementation sprint", "A defined set of repairs, shipped to production by Suede’s engineers."),
          ("Step 3", "Monthly retainer", "Ongoing measurement and delivery on the same buyer questions."),
        ], "Clients choose the sprint or the retainer after the assessment.", loop="Measure the answer, ship the fix, measure the same question again."),
      "Rankings, reviews and coverage": tiles("Suede SEO’s record", [
          ("The Manifest, AI deployment", "#1", "Palm Beach County · Oct 31, 2026"),
          ("The Manifest, AI deployment", "Top 25", "Florida · Oct 31, 2026"),
          ("Clutch, AI consultants", "Top 30", "Florida; Top 50 nationwide · Nov 2026"),
          ("Clutch review", "5.0/5", "StoryBeam founder Kat Fantom · Sep 24, 2026"),
        ], "Sources: The Manifest and Clutch directory pages linked above."),
    },
    "before_faq": panel("Questions to put to any GEO provider", f'''<p>Suede SEO’s buying guide suggests giving every provider one representative URL and one buyer question, then asking three things:</p>
          {checklist(["<strong>Tracking:</strong> can we see the exact prompt, answer, source and date?", "<strong>Implementation:</strong> who changes the service page and corrects a conflicting listing?", "<strong>Verification:</strong> who reruns the same prompt and sends the release record?"])}
          <p>Compare the full operating cost, including the internal time your team spends on approvals and implementation. The answers separate a reporting tool from a service that ships the work.</p>'''),
    "related": ["geo-vs-aeo-vs-seo", "how-to-get-cited-by-chatgpt-and-perplexity", "digital-pr-for-geo"],
  },
  "geo-vs-aeo-vs-seo": {
    "takeaways": [
      "SEO earns the ranking, AEO earns the extracted answer, GEO earns a mention inside an AI-written answer.",
      "GEO and AEO stand on technical SEO: an engine can only quote a page it can reach and read.",
      "Measure each differently: rankings and clicks, answer ownership, and dated answers to fixed buyer questions.",
    ],
    "takeaway_links": {"rankings and clicks": "/blog/zero-click-search/"},
    "cover": ["SEO   → the ranking and the click", "AEO   → the extracted answer", "GEO   → named in the AI answer", "base  → technical SEO"],
    "after": {
      "The short version": foundation("How the three stack", [
          ("GEO · named in the generated answer", "Crawler access for answer-time fetchers, one clear entity, third-party evidence, dated measurement"),
          ("AEO · chosen as the answer", "Question headings, a direct answer in the first sentences, lists, tables and FAQs"),
          ("SEO · found, read and ranked", "Crawlability, indexing, canonicals, rendering, relevance, links and page experience"),
        ], "Each layer depends on the one beneath it. A page that fails the SEO layer cannot be extracted or cited."),
    },
    "before_faq": panel("One question, three results", f'''<p>Take one buyer query, “restaurant bookkeeping in Tampa”, and a fictional firm, Example Co. The same page can win three different ways:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Illustrative example: one query, three outcomes</caption>
            <thead><tr><th scope="col">Discipline</th><th scope="col">What winning looks like</th><th scope="col">What made it happen</th></tr></thead>
            <tbody>
              <tr><th scope="row">SEO</th><td>The pricing page ranks third on Google and earns the click</td><td>Indexable URL, clear title, links from local directories</td></tr>
              <tr><th scope="row">AEO</th><td>A featured snippet quotes its first sentence: “Example Co does restaurant bookkeeping in Tampa from $300 a month”</td><td>Question heading and a direct, specific answer</td></tr>
              <tr><th scope="row">GEO</th><td>ChatGPT and Perplexity name Example Co among three providers and link its page</td><td>Answer-time crawlers allowed, consistent listings, two directory reviews</td></tr>
            </tbody>
          </table></div>
          <p>The work overlaps, and so does the evidence: the same specific sentence that wins the snippet is the one an assistant quotes.</p>''') + mistakes([
        ("Running GEO as a separate content program.", "The same pages and the same facts serve all three; a second set of “AI pages” splits your authority."),
        ("Writing for the robot.", "Keyword-stuffed Q&amp;A blocks read badly to people and give a system nothing specific to quote."),
        ("Calling a file or a markup change “GEO”.", "llms.txt and schema help clarity; citation still depends on access, pages and outside evidence."),
        ("Measuring with one screenshot.", "AI answers vary from run to run. Track fixed questions on a schedule."),
      ]),
    "related": ["how-to-write-answer-first-content", "technical-seo-for-ai-search", "what-is-suede-seo"],
  },
  "how-to-get-cited-by-chatgpt-and-perplexity": {
    "takeaways": [
      "A citation follows a chain: the crawler fetches, the engine identifies you, the page answers, outside sources agree.",
      "Allow OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User and Googlebot, at robots.txt and at the firewall.",
      "Engines quote answer-first pages and lean on directories, reviews and coverage.",
      "Measure fixed buyer questions before and after each change.",
    ],
    "cover": ["1 crawler access   OAI-SearchBot  ok", "2 one entity       same name      ok", "3 answer-first     page           ok", "4 evidence         directories    ok", "6 measure          dated          ok"],
    "top": timeline("The citation chain", [
          ("Fetch", "An answer-time crawler requests the page and gets a 200 with readable HTML.", "robots.txt or a firewall blocks the agent, or the text only appears after JavaScript runs"),
          ("Identify", "The engine matches the page to one business with consistent facts.", "the name, address or services differ between your site and your listings"),
          ("Answer", "A passage answers the buyer’s question directly and specifically.", "the answer is buried under a brand story or hidden in a PDF"),
          ("Corroborate", "Directories, reviews and coverage describe the same business.", "no third party mentions you, or an outdated listing contradicts you"),
          ("Cite", "The assistant names you and links the page.", None),
          ("Measure", "You save the dated answer and its sources, then repeat after each change.", "nobody records a baseline, so no change can be judged"),
        ], "Steps 1 to 6 below follow this chain in order."),
    "after": {
      "1. Let the answer-time crawlers in": f'''
        <div class="cmp-scroll"><table class="cmp">
          <caption>Which agent to allow, by assistant</caption>
          <thead><tr><th scope="col">Assistant</th><th scope="col">Fetches for answers</th><th scope="col">Training or usage token</th></tr></thead>
          <tbody>
            <tr><th scope="row">ChatGPT</th><td>OAI-SearchBot, ChatGPT-User</td><td>GPTBot</td></tr>
            <tr><th scope="row">Perplexity</th><td>PerplexityBot, Perplexity-User</td><td>None separate</td></tr>
            <tr><th scope="row">Google AI Overviews and AI Mode</th><td>Googlebot</td><td>Google-Extended (usage control, not Search)</td></tr>
            <tr><th scope="row">Microsoft Copilot</th><td>Bingbot</td><td>None separate</td></tr>
          </tbody>
        </table></div>''',
    },
    "before_faq": panel("A 30-day plan", timeline("Thirty days from baseline to first re-measure", [
          ("Week 1: baseline and access", "Run ten to twenty buyer questions in each engine and save the answers. Fix robots.txt and firewall rules for the answer-time agents.", None),
          ("Week 2: one entity", "Write the fact sheet, align the About page and Organization schema, and correct Google Business Profile and the top directories.", None),
          ("Week 3: answer-first pages", "Rewrite the three pages that answer the most valuable questions, with the answer in the first two sentences.", None),
          ("Week 4: evidence and re-measure", "Pitch or update the sources the answers cite, then rerun the same questions and compare.", None),
        ], "A starting cadence for a small site; larger sites run the same loop on more pages.")) + mistakes([
        ("Blocking OAI-SearchBot along with GPTBot.", "A blanket AI block removes you from ChatGPT search, not just from training."),
        ("Forgetting the firewall.", "Bot protection that answers 403 to fetchers overrides a permissive robots.txt."),
        ("Putting the answer in a PDF or an image.", "Prices, locations and hours need to be text on an HTML page."),
        ("Changing everything at once with no baseline.", "Without dated before-and-after answers, nobody can tell which change worked."),
      ]),
    "related": ["should-you-block-ai-crawlers", "how-to-measure-ai-visibility", "how-to-write-answer-first-content"],
  },
  "should-you-block-ai-crawlers": {
    "takeaways": [
      "Training crawlers and answer-time fetchers are different user agents, and robots.txt can treat them separately.",
      "On December 3, 2026, 135 of 497 evaluable robots.txt files among the top 1,000 domains (27.2%) blocked at least one of five AI tokens.",
      "New blocks went to training tokens; blocks on the fetchers that answer users did not grow.",
      "To stay citable, keep OAI-SearchBot, ChatGPT-User and PerplexityBot open, whatever you decide about training.",
    ],
    "cover": ["User-agent: GPTBot", "Disallow: /", "User-agent: OAI-SearchBot", "Allow: /", "# 135 of 497 block ≥ 1 AI token"],
    "after": {
      "Two kinds of AI crawler": decision("Two decisions, made separately", [
          ("Do you want to be named and cited in AI answers?", "Allow OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User and Googlebot.", "Disallow those agents, knowing the assistants then cannot fetch your pages to answer."),
          ("Do you want your content used to train models?", "Leave GPTBot, ClaudeBot, CCBot and the other training tokens open.", "Disallow the training tokens by name. Your answer-time access is unaffected."),
        ], "The two answers are independent: most sites that block training still want to be cited."),
      "What the biggest sites do": bars("Share of evaluable robots.txt files disallowing the root, by token", [
            ("CCBot", 23.9, "23.9%", "CCBot: 119 of 497 (23.9%)"),
            ("ClaudeBot", 21.7, "21.7%", "ClaudeBot: 108 of 497 (21.7%)"),
            ("GPTBot", 20.7, "20.7%", "GPTBot: 103 of 497 (20.7%)"),
            ("Google-Extended", 18.5, "18.5%", "Google-Extended: 92 of 497 (18.5%)"),
            ("PerplexityBot", 16.3, "16.3%", "PerplexityBot: 81 of 497 (16.3%)"),
          ], f"Top 1,000 domains of Tranco list PY96J, requested December 3, 2026; denominator 497 evaluable responses. Source: {INDEX_A}.", maxv=30,
          note="Any of the five: 135 of 497 (27.2%). All five: 53 of 497 (10.7%).") + diverging("Change in domains blocking each token, September to December 2026", [
            ("Training and data collection", [("Bytespider", 7), ("ClaudeBot", 6), ("Applebot-Extended", 6), ("meta-externalagent", 5), ("GPTBot", 4), ("anthropic-ai", 3), ("CCBot", 1), ("Google-Extended", 1)]),
            ("Search and user-triggered fetching", [("PerplexityBot", 0), ("OAI-SearchBot", -1), ("ChatGPT-User", -4)]),
          ], f"480 domains readable in both runs. Source: {INDEX_A}.", "More domains blocking", "Fewer domains blocking"),
    },
    "before_faq": mistakes([
        ("One <code>User-agent: *</code> rule for everything.", "It cannot separate training from answering; name each token you mean to control."),
        ("Treating Google-Extended as the AI Overviews switch.", "Googlebot controls Search, including AI Overviews and AI Mode."),
        ("Blocking at the CDN and forgetting it.", "A 403 from bot protection overrides an Allow line in robots.txt."),
        ("Checking only the homepage.", "Rules apply per path; test the service and product pages you want quoted."),
      ]),
    "related": ["how-to-get-cited-by-chatgpt-and-perplexity", "technical-seo-for-ai-search", "what-is-llms-txt"],
  },
  "what-is-llms-txt": {
    "takeaways": [
      "llms.txt is a Markdown map of a site for language models, served at /llms.txt.",
      "95 of the top 1,000 domains published a candidate on December 3, 2026, up from 78 in September.",
      "Google says new AI text files are not required for AI Overviews or AI Mode.",
      "Publish one if you can keep it accurate; it is one small part of GEO.",
    ],
    "cover": ["# Example Company", "> Scheduling software for dental clinics", "## Product", "- [Pricing](/pricing): plans and prices", "# 95 of 1,000 top domains"],
    "after": {
      "What the file is": anatomy("Anatomy of an llms.txt file", [
          (1, "# Example Company"), (None, ""),
          (2, "> Example Company builds scheduling software for dental"), (None, "> clinics in Ohio."), (None, ""),
          (3, "## Product"),
          (4, "- [Features](https://example.com/features): what it does"),
          (None, "- [Pricing](https://example.com/pricing): plans and prices"), (None, ""),
          (3, "## Company"),
          (4, "- [About](https://example.com/about): founders and history"),
        ], [
          (1, "Level-one heading", "The site or business name. The index’s format check requires it."),
          (2, "Summary", "One or two sentences that match the homepage word for word."),
          (3, "Sections", "Level-two headings that group the pages a model should read."),
          (4, "Links with descriptions", "Markdown links to absolute URLs, each with a short note on what the page answers."),
        ], "An optional llms-full.txt carries the full text of the linked pages in one file."),
      "How many top sites publish one": tiles("llms.txt adoption among the top 1,000 domains", [
          ("Candidates, Dec 3, 2026", "95", "9.5% of the 1,000-domain sample"),
          ("Candidates, Sep 20, 2026", "78", "7.8% of the same sample"),
          ("Change", "+17", "23 new candidates, 6 no longer passing"),
          ("Unresolved", "12", "possible candidates with an unresolved control check"),
        ], f"Same pinned Tranco list and method in both runs. Source: {INDEX_A}."),
    },
    "before_faq": mistakes([
        ("Adding claims the pages leave out.", "The file should restate your site, so every fact in it is checkable on a page."),
        ("Letting it go stale.", "A retired service or old price in llms.txt is a wrong fact you published yourself."),
        ("Serving it as HTML or behind a redirect.", "Serve plain text with a 200 at the root path."),
        ("Treating it as a substitute for crawlable pages.", "Models and engines still need the pages themselves to cite."),
      ]),
    "related": ["schema-markup-for-ai-search", "should-you-block-ai-crawlers", "technical-seo-for-ai-search"],
  },
  "schema-markup-for-ai-search": {
    "takeaways": [
      "Schema states a page’s facts in machine-readable form; it adds clarity, and the page still has to earn the citation.",
      "Give each entity one @id and reuse it on every page and every site you run.",
      "Mark up only what the page shows.",
      "Google requires no special markup for AI Overviews or AI Mode.",
    ],
    "cover": ['"@type": "Organization",', '"@id": "https://example.com/#organization",', '"founder": { "@type": "Person" },', '"sameAs": [ "linkedin…", "wikidata…" ]'],
    "after": {
      "An Organization block worth copying": hub("One entity, referenced everywhere", "Organization", "@id https://example.com/#organization", [
          ("Person", "the founder, via founder and worksFor"),
          ("Service", "what you sell, via provider"),
          ("Article and BlogPosting", "via publisher and author"),
          ("WebPage and BreadcrumbList", "every page, linked to the same @id"),
          ("LinkedIn", "via sameAs"),
          ("Crunchbase", "via sameAs"),
          ("Wikidata", "via sameAs, when the business qualifies"),
          ("Google Business Profile", "the same name, address and phone"),
        ], "Each node points back to one identifier, so every page tells the same story about the same business."),
    },
    "before_faq": mistakes([
        ("A different @id or name on different pages.", "Systems then see several businesses instead of one."),
        ("FAQ markup for questions the page leaves out.", "Markup that says more than the page invites systems to ignore it."),
        ("A dateModified that changes on every deploy.", "Dates should move when the content does."),
        ("sameAs links to pages about something else.", "List only profiles that describe this exact entity."),
      ]),
    "related": ["entity-seo-for-small-businesses", "what-is-llms-txt", "technical-seo-for-ai-search"],
  },
  "how-to-measure-ai-visibility": {
    "takeaways": [
      "Fixed questions, fixed engines, fixed columns, dated runs.",
      "Ask each question three times per engine and record how often you are named.",
      "The cited sources tell you what to fix next.",
      "Tie it to referrals from chatgpt.com and perplexity.ai and to new inquiries.",
    ],
    "cover": ["date         2026-12-10", "engine       Perplexity", "named        2 of 3 runs", "sources      4 cited", "competitors  3 named"],
    "top": flow("The measurement loop", [
          ("1", "Fixed questions", "Ten to twenty buyer questions, worded the same every time."),
          ("2", "Run and record", "Three runs per engine; log mentions, accuracy and sources."),
          ("3", "Read the sources", "Find the pages behind each answer."),
          ("4", "Ship one change", "Fix a page, a listing or a crawler rule."),
        ], "Repeat monthly and after every release.", loop="Rerun the same questions and compare with the last dated run."),
    "after": {
      "4. Run each question more than once": runs("Mention rate for one question, three runs per engine (illustrative)", [
          ("ChatGPT", [True, True, False]), ("Perplexity", [True, False, False]), ("Google AI Overviews", [False, False, False]),
        ], "Illustrative data for one fictional business. Record the share of runs that name you, not a single yes or no."),
    },
    "before_faq": panel("A sample monthly summary", '''<p>Roll the sheet up into one view per month so changes stand out:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Illustrative example: monthly roll-up for 15 questions</caption>
            <thead><tr><th scope="col">Engine</th><th scope="col">Named (share of runs)</th><th scope="col">Described correctly</th><th scope="col">Top cited source</th></tr></thead>
            <tbody>
              <tr><th scope="row">ChatGPT</th><td>18 of 45</td><td>15 of 18</td><td>A regional directory</td></tr>
              <tr><th scope="row">Perplexity</th><td>12 of 45</td><td>12 of 12</td><td>Your pricing page</td></tr>
              <tr><th scope="row">Google AI Overviews</th><td>6 of 45</td><td>4 of 6</td><td>A 2024 comparison article</td></tr>
            </tbody>
          </table></div>
          <p>Read it from right to left: the source column tells you where to act, the accuracy column tells you what to correct, and the mention column tells you whether last month’s change moved anything.</p>''') + mistakes([
        ("Rewording questions between runs.", "Small wording changes produce different answers; keep the set fixed."),
        ("Running while signed in.", "Personal history and memory shape answers; use a fresh session."),
        ("Calling one mention a trend.", "Count mentions across several runs and several weeks."),
        ("Tracking mentions and ignoring sources.", "The cited pages are where the fixes are."),
      ]),
    "related": ["how-to-get-cited-by-chatgpt-and-perplexity", "digital-pr-for-geo", "what-is-suede-seo"],
  },
  "entity-seo-for-small-businesses": {
    "takeaways": [
      "AI answers are built around entities; conflicting facts make them hedge, merge you with someone else or leave you out.",
      "Write one fact sheet, then make every profile match it.",
      "Your website and its Organization schema are the source of truth.",
      "Retire old names through alternateName and by updating every listing you control.",
    ],
    "cover": ["name        Example Co", "category    Restaurant bookkeeping", "area        Tampa, FL", "founder     Alex Rivera", "sameAs      7 profiles"],
    "after": {
      "1. Write the fact sheet first": hub("One fact sheet, every profile", "Fact sheet", "name · description · services · area · founders", [
          ("Website and About page", "states every fact in plain text"),
          ("Organization schema", "the same facts, with @id and sameAs"),
          ("Google Business Profile", "exact name, category, hours, website"),
          ("Apple Business Connect and Bing Places", "the same name, address and phone"),
          ("Industry directories", "Clutch, Yelp, BBB or your category’s lists"),
          ("LinkedIn and Crunchbase", "company and founder profiles"),
          ("Wikidata", "when the business meets notability rules"),
          ("AI answers", "describe you the way the sheet does"),
        ], "Every outer record copies the center. When one changes, the sheet changes first."),
    },
    "before_faq": panel("Fact sheet template", '''<p>Copy this into a shared document and fill it once. Every profile update starts here.</p>
          <dl class="factsheet">
            <dt>Name</dt><dd>Exactly as you use it in public</dd>
            <dt>Legal name</dt><dd>If different, for invoices and filings</dd>
            <dt>One-line description</dt><dd>One sentence, repeated word for word everywhere</dd>
            <dt>Services</dt><dd>The list in the order you sell them</dd>
            <dt>Service area</dt><dd>Cities, regions or “remote, US-wide”</dd>
            <dt>Address and phone</dt><dd>One format, used on every listing</dd>
            <dt>Founders</dt><dd>Names, roles and one-line bios</dd>
            <dt>Founded</dt><dd>Year and place</dd>
            <dt>Profiles</dt><dd>Every URL that describes the business, for sameAs</dd>
            <dt>Former names</dt><dd>For alternateName only</dd>
          </dl>''') + mistakes([
        ("Keywords in the Business Profile name.", "Google’s guidelines prohibit it, and it splits the entity from your website."),
        ("Different phone numbers or address formats.", "Each variant reads as a possible second business."),
        ("Old names left on profiles you control.", "Systems keep quoting them; update the profile and keep the old name only in alternateName."),
        ("Founders described differently on each site.", "Use one bio, the same title and the same spelling everywhere."),
      ]),
    "related": ["schema-markup-for-ai-search", "digital-pr-for-geo", "how-to-measure-ai-visibility"],
  },
  "how-to-write-answer-first-content": {
    "takeaways": [
      "The heading names the question; the first 40 to 60 words answer it completely.",
      "Name the business instead of “we”, and include who, where, price and how to start.",
      "Use lists for steps, tables for options and an FAQ for follow-ups.",
      "Keep the facts current: an outdated answer is quoted as readily as a current one.",
    ],
    "cover": ["## How much does it cost?", "Example Co charges $300 a month…", "→ who · where · price · start", "→ list · table · FAQ"],
    "top": pyramid("Anatomy of an answer-first section", [
          ("The answer", "40 to 60 words that answer the heading completely, naming the business"),
          ("The specifics", "who you serve, where, price or pricing model, how to start"),
          ("The structure", "a numbered list for steps, a table for options"),
          ("The evidence", "dates, numbers, sources and examples"),
          ("The follow-ups", "an FAQ for the next three questions"),
        ], "Most important first, like an inverted pyramid: a system that quotes only the top still gets a complete answer."),
    "before_faq": panel("Rewrite checklist", checklist([
          "The heading is the question or its plain topic.",
          "The first sentence answers it, with the business named.",
          "The answer survives being quoted alone: no “as mentioned above”, no “this”.",
          "Who, where, price and how to start are on the page as text.",
          "Steps are a numbered list; options are a table.",
          "Every number has a date or a source beside it.",
          "An FAQ covers the next three questions, marked up only as written.",
        ])) + mistakes([
        ("Burying the answer under a brand story.", "Systems quote the first passage that answers; make it the first passage."),
        ("Clever headings.", "“Our secret sauce” tells a retriever nothing; “How pricing works” does."),
        ("Pronouns that break when quoted.", "“We”, “it” and “this” lose their meaning outside the page."),
        ("One page for twenty questions.", "Give each valuable question its own heading, and its own page when it is a buying decision."),
      ]),
    "related": ["geo-vs-aeo-vs-seo", "schema-markup-for-ai-search", "how-to-get-cited-by-chatgpt-and-perplexity"],
  },
  "technical-seo-for-ai-search": {
    "takeaways": [
      "Check the response the crawler actually receives, firewalls and CDNs included.",
      "Major AI crawlers read raw HTML; server-render what you want cited.",
      "One URL per page, honest sitemap dates and fast mobile pages.",
      "Keep machine files noindexed and every page linked.",
    ],
    "cover": ["$ curl -A OAI-SearchBot https://…", "HTTP/2 200", "content in HTML       ok", "canonical  ok   lastmod  ok", "LCP 692–1,636 ms   CLS 0"],
    "top": timeline("The path from crawler to citation", [
          ("Edge: DNS, CDN and firewall", "The request reaches your server.", "bot protection answers 403 or a challenge page"),
          ("robots.txt", "The agent is allowed on the path.", "a blanket Disallow or a wildcard rule catches the agent"),
          ("HTTP response", "The page answers 200, in one hop.", "a redirect chain, a 404 or a soft error page"),
          ("HTML content", "The text, prices and links are in the server-rendered HTML.", "content appears only after client-side JavaScript"),
          ("Canonical URL", "The page names itself as the one version to index.", "the canonical points elsewhere or variants compete"),
          ("Indexed and citable", "The page is found through links and the sitemap, and can be quoted.", "the page is orphaned or noindexed by mistake"),
        ], "Checks 1 to 8 below map onto this path."),
    "after": {
      "5. Fast and stable on a phone": bars("Largest Contentful Paint on suedeai.org, throttled mobile", [
            ("/about/", 692, "692 ms", "/about/: LCP 692 ms"),
            ("/book/", 768, "768 ms", "/book/: LCP 768 ms"),
            ("/jason-colapietro/", 796, "796 ms", "/jason-colapietro/: LCP 796 ms"),
            ("/proof-of-creation/", 844, "844 ms", "/proof-of-creation/: LCP 844 ms"),
            ("/ (home)", 1276, "1,276 ms", "Homepage: LCP 1,276 ms"),
            ("/investors/", 1636, "1,636 ms", "/investors/: LCP 1,636 ms"),
          ], "Measured December 10, 2026 on an emulated Pixel 7 at 1.6 Mbps, 150 ms latency and 4× CPU slowdown. CLS was 0 on every page.", maxv=3000,
          ref=(2500, "2,500 ms “good” threshold")),
    },
    "before_faq": mistakes([
        ("Testing only in a browser.", "Request the page with each bot’s user agent; a browser is often allowed where a bot is not."),
        ("Client-side rendered prices and FAQs.", "Text that needs JavaScript is invisible to crawlers that read raw HTML."),
        ("Redirect chains.", "http → www → https → trailing slash is four hops; collapse them into one."),
        ("Setting lastmod to today on every build.", "Dates that always move tell crawlers nothing."),
      ]),
    "related": ["should-you-block-ai-crawlers", "schema-markup-for-ai-search", "what-is-llms-txt"],
  },
  "digital-pr-for-geo": {
    "takeaways": [
      "Assistants recommend the businesses other people write about.",
      "Start from the domains AI answers already cite in your category.",
      "Directory rankings, comparison articles, original data and real news each earn citations.",
      "Correct wrong records; never fake reviews or buy links.",
    ],
    "cover": ["cited  clutch.co", "cited  themanifest.com", "cited  comparison article", "cited  original research", "→ the AI answer names you"],
    "after": {
      "1. Find the sources the engines already cite": hub("Where an AI answer’s evidence comes from", "The AI answer", "names, describes and links a business", [
          ("Directories and rankings", "Suede: The Manifest #1 Palm Beach County; Clutch Top 30 Florida"),
          ("Reviews", "Suede: a 5.0/5 Clutch review from Kat Fantom"),
          ("Comparison articles", "Suede: Gigawatt Group’s comparison with Profound"),
          ("Original research", "Suede: the AI Crawler Access Index"),
          ("Peer citations", "Suede: NeuralAdX citing the tools comparison"),
          ("News coverage", "Suede: Business Insider, MSN and TechBullion"),
          ("Your own pages", "the facts every source should match"),
          ("Forums and video", "where your category’s buyers ask questions"),
        ], "Suede’s own record, sorted by source type. Your category’s mix comes from the cited URLs in your tracking sheet."),
    },
    "before_faq": panel("Outreach tracker", '''<p>Track each source like a sales lead, tied to the question it influences:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Template: one row per source</caption>
            <thead><tr><th scope="col">Column</th><th scope="col">What to write</th></tr></thead>
            <tbody>
              <tr><th scope="row">Source</th><td>The cited domain and page</td></tr>
              <tr><th scope="row">Type</th><td>Directory, review site, comparison, news, forum</td></tr>
              <tr><th scope="row">Cited for</th><td>The buyer questions where an engine cited it</td></tr>
              <tr><th scope="row">Your status</th><td>Absent, listed, listed wrongly, featured</td></tr>
              <tr><th scope="row">Next step and owner</th><td>Claim profile, request review, pitch author, request correction</td></tr>
              <tr><th scope="row">Result</th><td>Date it changed, and the next measurement run</td></tr>
            </tbody>
          </table></div>''') + mistakes([
        ("Pitching outlets the engines never cite.", "Start from the cited-source list, not from a generic media list."),
        ("Press releases with no news.", "A launch, a ranking or a dataset is news; an announcement of being great is not."),
        ("A different company description in every placement.", "Send the fact sheet with every pitch."),
        ("Buying reviews or links.", "It risks penalties from search engines and regulators, and it is easy to spot."),
      ]),
    "related": ["entity-seo-for-small-businesses", "how-to-measure-ai-visibility", "what-is-suede-seo"],
  },
}

AG = "https://suedeai.agency/"
def ext(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'

DEEP = {
  "what-is-suede-seo":
    panel("What the free assessment contains", f'''<p>The assessment is a working document rather than a pitch deck. It records:</p>
          <ul>
            <li><strong>The answers buyers see today.</strong> Google, ChatGPT and Perplexity answers to your buyer questions, each saved with its date and the sources it cites.</li>
            <li><strong>The competitors named.</strong> Who appears instead of you, or beside you, and which sources put them there.</li>
            <li><strong>A prioritized fix list.</strong> Crawler rules, entity conflicts, missing pages, third-party records and technical faults, ordered by the questions they affect.</li>
          </ul>
          <p>Because the baseline is dated, the same questions can be asked again after each fix, and the before-and-after becomes the record of what the work changed.</p>''') +
    panel("How Suede SEO differs from a traditional SEO agency", '''<div class="cmp-scroll"><table class="cmp">
            <caption>Where the work lands</caption>
            <thead><tr><th scope="col">Question</th><th scope="col">Typical agency report</th><th scope="col">Suede SEO</th></tr></thead>
            <tbody>
              <tr><th scope="row">What is measured?</th><td>Rankings and traffic</td><td>Rankings plus the dated AI answers to fixed buyer questions</td></tr>
              <tr><th scope="row">Who ships the fix?</th><td>Your developers, from a recommendation</td><td>Suede’s engineers, in your repository or CMS</td></tr>
              <tr><th scope="row">What proves it?</th><td>A monthly chart</td><td>A source change, a production URL and the same question asked again</td></tr>
              <tr><th scope="row">What happens to the lead?</th><td>Outside the scope</td><td>Suede Agent Studio answers calls and inquiries and assigns the next step</td></tr>
            </tbody>
          </table></div>''') +
    panel("Tools, books and open-source work behind the practice", f'''<ul>
            <li>{ext("https://suedeai.ai/seo/book", "The Screenshot")}: the book that sets out Suede’s GEO method, free to read on the web, with its source edition on GitHub.</li>
            <li>The Founder’s Checklist, published alongside it in the {ext("https://suedeai.agency/resources", "Suede SEO library")}.</li>
            <li>The {ext("https://chromewebstore.google.com/detail/suede-ai-visibility-%E2%80%94-seo/hekigfiohpacglhcaiidnbphejpihaki", "Suede AI Visibility")} Chrome extension, an SEO and AEO audit in the browser.</li>
            <li>{ext("https://skills.suedeai.ai/", "Suede Creator Skills")}: 76 installable agent skills on GitHub, including SEO, AEO and GEO visibility grading.</li>
            <li>The {ext(INDEX, "AI Crawler Access Index")}: a repeatable measurement of AI crawler rules and llms.txt adoption across the top 1,000 domains.</li>
          </ul>'''),

  "geo-vs-aeo-vs-seo":
    panel("How AI search picks its sources", f'''<p>AI search systems answer in two stages. First they retrieve: they run one or more searches against an index, and Google describes its AI Mode as fanning a question out into several related searches at once. Then they generate: a model writes the answer from the passages it retrieved and links some of them as sources.</p>
          <p>Each stage rewards a different discipline. Retrieval is SEO’s home ground: the page has to be indexed, relevant and trusted to be fetched at all. Generation is where AEO and GEO pay off: the passage has to answer cleanly enough to be used, and the business has to be described consistently enough, on your site and elsewhere, to be named with confidence. A page can win retrieval and still lose generation if its answer is vague, and it cannot win generation without retrieval.</p>''') +
    panel("Who owns what on a small team", '''<div class="cmp-scroll"><table class="cmp">
            <caption>A division of the work</caption>
            <thead><tr><th scope="col">Owner</th><th scope="col">Discipline</th><th scope="col">Recurring tasks</th></tr></thead>
            <tbody>
              <tr><th scope="row">Developer</th><td>SEO foundation</td><td>Crawler access, rendering, canonicals, redirects, sitemaps, speed</td></tr>
              <tr><th scope="row">Writer or marketer</th><td>AEO</td><td>Answer-first pages, FAQs, comparison pages, updates when facts change</td></tr>
              <tr><th scope="row">Owner or PR lead</th><td>GEO evidence</td><td>Directory profiles, reviews, coverage, corrections to third-party records</td></tr>
              <tr><th scope="row">Whoever owns the numbers</th><td>Measurement</td><td>Monthly fixed-question runs, Search Console, AI referral traffic</td></tr>
            </tbody>
          </table></div>
          <p>One person can hold every row on a small site. What matters is that each row has a name beside it.</p>'''),

  "how-to-get-cited-by-chatgpt-and-perplexity":
    panel("Local businesses and national brands", '''<p>The six steps hold for both, but the weight shifts:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Where to spend effort first</caption>
            <thead><tr><th scope="col">Step</th><th scope="col">Local business</th><th scope="col">National brand</th></tr></thead>
            <tbody>
              <tr><th scope="row">Entity</th><td>Google Business Profile, Apple Business Connect, Bing Places and local directories, all matching</td><td>One name and description across the site, LinkedIn, Crunchbase and Wikidata</td></tr>
              <tr><th scope="row">Pages</th><td>A page per service and area, with prices or price ranges</td><td>Comparison and category pages for each buying decision</td></tr>
              <tr><th scope="row">Evidence</th><td>Reviews and local rankings</td><td>Industry comparisons, analyst lists and trade coverage</td></tr>
              <tr><th scope="row">Questions to track</th><td>“best [service] in [city]”</td><td>“[brand] vs [competitor]”, “best [category] for [use]”</td></tr>
            </tbody>
          </table></div>''') +
    panel("How long changes take to show", f'''<p>Crawler and page fixes reach an assistant when its crawler next fetches the page and its index refreshes; third-party evidence takes as long as the publisher takes. That is why the loop is monthly. Submit changed URLs through Google Search Console and Bing Webmaster Tools, or IndexNow for Bing, so they are recrawled sooner, then run the same questions at the next scheduled check and compare dated answers rather than impressions of progress. {ext(AG, "Suede SEO")} sends a release record with the source change and the re-measured answers for each fix.</p>'''),

  "should-you-block-ai-crawlers":
    panel("Check your own robots.txt in five minutes", f'''<ol>
            <li>Open <code>https://yourdomain.com/robots.txt</code> and list every <code>User-agent</code> group.</li>
            <li>For each AI token in the table above, find the group that applies: its own named group if one exists, otherwise <code>*</code>.</li>
            <li>Read the rules for <code>/</code> and for one service page in that group. Allow wins a tie with Disallow of the same length.</li>
            <li>Request the service page with the answer-time agents’ user agents and confirm a 200, as shown in {ext("/blog/technical-seo-for-ai-search/", "technical SEO for AI search")}.</li>
            <li>Write the decision down: token, rule, date and reason.</li>
          </ol>''') +
    panel("How the index measured it", f'''<p>The figures on this page come from a pinned sample so the two runs compare directly:</p>
          <ul>
            <li><strong>Sample:</strong> ranks 1 to 1,000 of Tranco list PY96J, a domain ranking that includes infrastructure domains.</li>
            <li><strong>Evaluable:</strong> a robots.txt that returned HTTP 200, was not HTML, stayed within the size limit and contained a user-agent directive the parser could use. 497 responses met that definition on December 3, 2026.</li>
            <li><strong>Unclassified:</strong> the remaining domains are counted neither as allowing nor as blocking.</li>
            <li><strong>Rule matching:</strong> named groups first, the wildcard group only when no named group matches, the most specific root rule wins, and Allow wins ties.</li>
          </ul>
          <p>The observations, the September baseline and the version-two script are downloadable from {INDEX_A}, so anyone can rerun it.</p>'''),

  "what-is-llms-txt":
    panel("llms.txt, robots.txt and sitemap.xml", '''<div class="cmp-scroll"><table class="cmp">
            <caption>Three root files, three jobs</caption>
            <thead><tr><th scope="col">File</th><th scope="col">Job</th><th scope="col">Format</th><th scope="col">Read by</th></tr></thead>
            <tbody>
              <tr><th scope="row">robots.txt</th><td>Which paths each crawler may fetch</td><td>Plain-text rules per user agent</td><td>Search and AI crawlers</td></tr>
              <tr><th scope="row">sitemap.xml</th><td>Which URLs exist and when they changed</td><td>XML list with lastmod dates</td><td>Search engines</td></tr>
              <tr><th scope="row">llms.txt</th><td>What the site is and which pages matter most</td><td>Markdown summary and links</td><td>Language-model tools and agents that look for it</td></tr>
            </tbody>
          </table></div>
          <p>They work together: robots.txt lets the crawler in, the sitemap lists the pages, and llms.txt explains them.</p>''') +
    panel("What counted as an llms.txt in the index", '''<p>To separate real files from error pages that answer 200, the index required a candidate to:</p>
          <ul>
            <li>return HTTP 200 without HTML or truncation;</li>
            <li>contain a Markdown level-one heading and at least one HTTP or HTTPS Markdown link;</li>
            <li>differ from the response to a fixed nonexistent control path, whose own answer had to be 200, 404 or 410.</li>
          </ul>
          <p>A file that passes is a candidate under that procedure. Use the same checks on your own file before you publish it.</p>'''),

  "schema-markup-for-ai-search":
    panel("Schema for local businesses", '''<p>A business that serves customers at a place, or in an area, should use the most specific LocalBusiness subtype Schema.org offers, such as <code>Dentist</code>, <code>AccountingService</code> or <code>Plumber</code>, and add the properties a local answer needs:</p>
          <ul>
            <li><code>address</code> and <code>geo</code> for a storefront, or <code>areaServed</code> for a service-area business;</li>
            <li><code>telephone</code> in the same format as Google Business Profile;</li>
            <li><code>openingHoursSpecification</code> that matches the hours on the page;</li>
            <li><code>priceRange</code> or Offers when prices are published.</li>
          </ul>''') +
    panel("Validate, deploy, monitor", '''<ol>
            <li><strong>Validate</strong> every template in the Rich Results Test and the Schema.org validator before release.</li>
            <li><strong>Compare</strong> the JSON-LD with the visible page: every value should be readable there.</li>
            <li><strong>Deploy</strong> through templates, not by hand, so the same entity block appears everywhere.</li>
            <li><strong>Monitor</strong> Search Console’s enhancement reports for errors after each release.</li>
            <li><strong>Test in CI</strong> if you can: this site fails a build when markup and page disagree.</li>
          </ol>'''),

  "how-to-measure-ai-visibility":
    panel("Worked example: a question set for one business", '''<p>For a fictional firm, Example Co, a restaurant bookkeeping service in Tampa, a balanced set of twelve looks like this:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Illustrative question set</caption>
            <thead><tr><th scope="col">Type</th><th scope="col">Questions</th></tr></thead>
            <tbody>
              <tr><th scope="row">Category</th><td>best restaurant bookkeeper in Tampa · restaurant accounting firms in Florida · who does bookkeeping for food trucks in Tampa</td></tr>
              <tr><th scope="row">Problem</th><td>how do I file Florida sales tax for a restaurant · how to set up payroll for tipped staff · what does restaurant bookkeeping cost</td></tr>
              <tr><th scope="row">Comparison</th><td>Example Co vs Rival Co · outsourced bookkeeper vs in-house for a restaurant · QuickBooks or a bookkeeper for a café</td></tr>
              <tr><th scope="row">Brand</th><td>what is Example Co · is Example Co good for restaurants · who founded Example Co</td></tr>
            </tbody>
          </table></div>
          <p>Twelve questions across three engines at three runs each is 108 answers a month, about two hours of work with a template.</p>''') +
    panel("Reading the numbers", '''<ul>
            <li><strong>Mention rate</strong> moves slowly. Look at three months before calling a trend.</li>
            <li><strong>Accuracy</strong> is the fastest win: a wrong fact usually traces to one source you can correct.</li>
            <li><strong>Cited sources</strong> tell you where competitors earn their mentions.</li>
            <li><strong>Referrals and inquiries</strong> tell you whether any of it reaches the business.</li>
          </ul>'''),

  "entity-seo-for-small-businesses":
    panel("Moving, renaming or merging", '''<p>The events that split an entity most often are a move, a rename and a merger. Handle each as a project:</p>
          <div class="cmp-scroll"><table class="cmp">
            <caption>Checklist by event</caption>
            <thead><tr><th scope="col">Event</th><th scope="col">Update first</th><th scope="col">Then</th></tr></thead>
            <tbody>
              <tr><th scope="row">Move</th><td>Fact sheet, website, schema address, Google Business Profile</td><td>Apple, Bing, Yelp and every directory with the old address</td></tr>
              <tr><th scope="row">Rename</th><td>Fact sheet, website, schema name with the old name in alternateName</td><td>Every profile you control; request corrections on the ones you do not</td></tr>
              <tr><th scope="row">Merger</th><td>Decide which entity survives; redirect the retired site to it</td><td>Point the retired profiles to the surviving one or close them</td></tr>
            </tbody>
          </table></div>''') +
    panel("Founders are entities too", f'''<p>Assistants answer “who runs this business?” from the same kind of evidence. Give each founder a page with a consistent bio, Person markup that links back to the Organization, and a sameAs list of their own verified profiles. Suede’s founder has a {ext("/jason-colapietro/", "page on this site")} and one on suedeai.ai, both pointing to the same Person identifier and the same list of profiles.</p>'''),

  "how-to-write-answer-first-content":
    panel("Worked example: restructuring a service page", '''<div class="cmp-scroll"><table class="cmp">
            <caption>Illustrative example: the headings before and after</caption>
            <thead><tr><th scope="col">Before</th><th scope="col">After</th></tr></thead>
            <tbody>
              <tr><td>Welcome to Example Co</td><td>Restaurant bookkeeping in Tampa</td></tr>
              <tr><td>Our story</td><td>How much does restaurant bookkeeping cost?</td></tr>
              <tr><td>Why choose us</td><td>What is included each month?</td></tr>
              <tr><td>Our services</td><td>How do you handle sales tax and tipped payroll?</td></tr>
              <tr><td>Contact us</td><td>How do I switch bookkeepers mid-year?</td></tr>
              <tr><td></td><td>Questions restaurant owners ask</td></tr>
            </tbody>
          </table></div>
          <p>The story and the reasons to choose the firm do not disappear; they move under the questions they answer, as evidence.</p>''') +
    panel("Length, tone and evidence", '''<ul>
            <li><strong>Length:</strong> long enough to answer the question and the next two. Depth earns rankings; the opening answer earns the quote.</li>
            <li><strong>Tone:</strong> plain and specific. Write the sentence you would say to a buyer on the phone.</li>
            <li><strong>Evidence:</strong> dated numbers, named clients where permitted, links to the source of every claim.</li>
            <li><strong>Freshness:</strong> put a visible “updated” date on pages whose facts change.</li>
          </ul>'''),

  "technical-seo-for-ai-search":
    panel("A 15-minute audit you can run today", '''<pre><code># 1. Does the answer-time crawler get a 200?
curl -s -o /dev/null -w "%{http_code}\\n" -A "OAI-SearchBot/1.0" https://example.com/services/

# 2. Is the content in the raw HTML?
curl -s https://example.com/services/ | grep -c "your price or key phrase"

# 3. Which canonical does the page declare?
curl -s https://example.com/services/ | grep -o '&lt;link rel="canonical"[^&gt;]*&gt;'

# 4. How many hops from http://www?
curl -sIL http://www.example.com/services | grep -iE "^(HTTP|location)"

# 5. Is the page in the sitemap?
curl -s https://example.com/sitemap.xml | grep -c "/services/"</code></pre>
          <p>Five checks, five answers. Anything other than a 200, a non-zero count, the right canonical and one redirect hop is the first thing to fix.</p>''') +
    panel("Rendering strategies compared", '''<div class="cmp-scroll"><table class="cmp">
            <caption>What a non-rendering crawler receives</caption>
            <thead><tr><th scope="col">Strategy</th><th scope="col">Content in the first HTML?</th><th scope="col">Fit for pages you want cited</th></tr></thead>
            <tbody>
              <tr><th scope="row">Static HTML</th><td>Yes</td><td>Best</td></tr>
              <tr><th scope="row">Server-side rendering</th><td>Yes</td><td>Good</td></tr>
              <tr><th scope="row">Static generation or pre-rendering</th><td>Yes</td><td>Good</td></tr>
              <tr><th scope="row">Client-side rendering only</th><td>No, an empty shell</td><td>Poor</td></tr>
            </tbody>
          </table></div>'''),

  "digital-pr-for-geo":
    panel("A pitch that earns coverage", '''<p>Editors answer pitches that make their job easy. Keep it to five parts:</p>
          <ol>
            <li><strong>Subject line:</strong> the fact, not the adjective. “1,000-domain study: 27.2% of top sites block an AI crawler.”</li>
            <li><strong>The news:</strong> what happened, when, in one sentence.</li>
            <li><strong>Why their readers care:</strong> one sentence tied to the outlet’s beat.</li>
            <li><strong>The evidence:</strong> a link to the data, the method and a named spokesperson.</li>
            <li><strong>The facts block:</strong> your one-line description, founder, location and website, word for word from the fact sheet.</li>
          </ol>''') +
    panel("What comparison authors need from you", '''<ul>
            <li>Pricing, or a pricing page they can cite.</li>
            <li>Scope: who you serve, what is included and what is not.</li>
            <li>A screenshot or demo they are allowed to publish.</li>
            <li>A contact who answers within a day.</li>
            <li>The date your facts were last checked, so they can date theirs.</li>
          </ul>
          <p>Authors who can verify you quickly describe you accurately, and accurate descriptions are what assistants repeat.</p>'''),
}

for _slug, _html in DEEP.items():
    EXTRAS[_slug]["deep"] = _html
