"""Blog post content for suedeai.org/blog/. Each body is HTML that sits inside .content-stack."""

AGENCY = "https://suedeai.agency/"
ASSESSMENT = "https://suedeai.agency/assessment#request"
FULLSTACK = "https://suedeai.agency/full-stack-geo"
GIGAWATT_TRADE_GUIDE = "https://gigawattgroup.com/generative-engine-optimization/suede-ai-vs-profound-trade-associations/"
GIGAWATT = "https://suedeai.agency/suede-vs-gigawatt-group"
MONITOR = "https://suedeai.agency/compare/monitoring-tools"
INDEX = "https://suedeai.ai/blog/ai-crawler-access-index"
SEOLIB = "https://suedeai.agency/resources"
BOOK = "https://suedeai.ai/seo/book"

def a(href, text, ext=True):
    if ext:
        return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'
    return f'<a href="{href}">{text}</a>'

POSTS = [
  {
    "slug": "what-is-suede-seo",
    "title": "What Is Suede SEO? GEO, AEO and SEO by Suede",
    "description": "Suede SEO is the GEO, AEO and SEO practice of Suede at suedeai.agency. See what it works on, how an engagement starts and who runs it.",
    "h1": "What is Suede SEO?",
    "eyebrow": "Suede SEO",
    "card": "The search practice of Suede: what it works on, how an engagement starts, and the rankings and research behind it.",
    "keywords": "Suede SEO, Suede, Suede GEO, Suede AEO, GEO agency, AEO agency, AI search visibility, generative engine optimization",
    "lede": "Suede SEO is the search practice of Suede, the AI engineering and digital marketing company Jason Colapietro founded in 2024 in West Palm Beach, Florida. It runs generative engine optimization (GEO), answer engine optimization (AEO) and classic SEO from " + a(AGENCY, "suedeai.agency") + ", and Suede’s engineers ship the fixes into the client’s site.",
    "body": f"""
        <article class="panel">
          <h2>Suede SEO in one paragraph</h2>
          <p>When a buyer asks ChatGPT, Perplexity or Google’s AI results for a recommendation, Suede SEO works to get the business named and described correctly in the answer. The team that measures the answer is the team that changes the site, so each finding becomes a change on the live site and a dated record the client can open. Suede calls this {a(FULLSTACK, "full-stack GEO")}.</p>
        </article>
        <article class="panel">
          <h2>What Suede SEO works on</h2>
          <p>An engagement covers the whole chain that produces an AI answer, from the crawler that reads a page to the call that follows the recommendation:</p>
          <ol>
            <li><strong>Crawler access.</strong> Opens the pages that sell to the agents that fetch pages for answers, and records the rules as set.</li>
            <li><strong>Entity and schema.</strong> One business name, service list, location and founder across the site, listings and profiles, with JSON-LD that matches the visible page.</li>
            <li><strong>Citable pages.</strong> Answer-first service pages, comparison pages and FAQs written from the questions buyers ask on sales calls.</li>
            <li><strong>Digital PR and off-site evidence.</strong> The coverage, directories, reviews and profiles assistants lean on, earned or corrected.</li>
            <li><strong>Technical SEO.</strong> Indexing, canonicals, redirects, rendering and internal links.</li>
            <li><strong>Measurement.</strong> Google, ChatGPT and Perplexity answers captured on fixed buyer questions, before and after each release.</li>
            <li><strong>Implementation.</strong> Engineers ship each approved change to production, with the source change and production URL for every fix.</li>
            <li><strong>Lead follow-up.</strong> Suede Agent Studio answers the calls and inquiries the visibility brings in.</li>
          </ol>
          <p>The differences between those three disciplines are set out in {a("/blog/geo-vs-aeo-vs-seo/", "GEO vs AEO vs SEO", False)}.</p>
        </article>
        <article class="panel">
          <h2>How an engagement starts</h2>
          <p>It starts with a free assessment. Send the site and the service you want to grow, and within three business days Suede SEO returns a dated baseline of the answers buyers see, the competitors those answers name and a prioritized fix list. From there a client chooses a thirty-day implementation sprint for a defined set of repairs or a monthly retainer for ongoing measurement and delivery. {a(ASSESSMENT, "Request the assessment on suedeai.agency")}.</p>
        </article>
        <article class="panel">
          <h2>A managed service, beside the tools</h2>
          <p>Profound, Peec AI, Otterly.AI and Scrunch are software for tracking how a brand appears in AI answers; the client’s team acts on what they report. Suede SEO is a founder-run managed GEO service: it runs the measurement, makes the changes in the client’s repository or CMS, handles the third-party record and measures again on the same prompts. Suede SEO’s {a(MONITOR, "comparison of AI visibility tools and a managed GEO service")} sets the four tools beside the service, and Paul Rowe, founder of NeuralAdX Ltd, cites it in {a("https://neuraladx.com/the-three-pillars-of-ai-platform-visibility/", "The Three Pillars of AI Visibility")}.</p>
          <p>Choosing between service firms? The {a(GIGAWATT, "Suede vs. Gigawatt Group comparison")} shows which services each firm offers and who handles changes to your site.</p>
        </article>
        <article class="panel">
          <h2>Rankings, reviews and coverage</h2>
          <ul>
            <li>#1 among Palm Beach County companies and Top 25 in Florida in {a("https://themanifest.com/artificial-intelligence/consulting/deployment/companies/florida", "The Manifest’s AI Deployment directory")}, October 31, 2026.</li>
            <li>Top 30 AI Consultants in Florida and Top 50 nationwide on {a("https://clutch.co/consulting/ai/florida", "Clutch")}, November 2026.</li>
            <li>A 5.0/5 review on {a("https://clutch.co/profile/suede-seo", "Clutch")} from StoryBeam founder Kat Fantom, published September 24, 2026.</li>
            <li>{a(GIGAWATT_TRADE_GUIDE, "Gigawatt Group’s September 2026 comparison")} of Suede’s managed GEO practice with Profound.</li>
            <li>The opening of Suede’s SEO, AEO and GEO cohort, carried by {a("https://markets.businessinsider.com/news/currencies/award-winning-developer-jason-colapietro-opens-suede-labs-ai-s-long-awaited-seo-cohort-1036549662", "Business Insider")} and MSN in September 2026.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Who runs Suede SEO</h2>
          <p>{a("/jason-colapietro/", "Jason Colapietro", False)}, Suede’s founder, runs the practice with Suede’s engineers and AI agents. He has 63 pull requests merged across 54 external repositories, including work in Jest, React Spectrum and Backstage, holds five Semrush Academy certificates and HubSpot Academy’s AEO Fundamentals certification, and wrote {a(BOOK, "The Screenshot")}, the book that sets out Suede’s GEO method, free to read on the web.</p>
        </article>
        <article class="panel">
          <h2>Research Suede SEO publishes</h2>
          <p>The {a(INDEX, "AI Crawler Access Index")} measures how the top 1,000 domains treat AI crawlers in robots.txt and how many publish an llms.txt; two posts here work from its December 2026 figures: {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)} and {a("/blog/what-is-llms-txt/", "what is llms.txt?", False)} The full library of guides and research is at {a(SEOLIB, "suedeai.agency/resources")}.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Suede SEO questions</h2>
          <h3>Is Suede SEO part of Suede?</h3>
          <p>Yes. Suede SEO is Suede’s GEO, AEO and SEO practice. The company home is suedeai.ai and the practice lives at suedeai.agency.</p>
          <h3>Where is Suede SEO based?</h3>
          <p>Suede SEO is part of Suede, which Jason Colapietro founded in 2024 in West Palm Beach, Florida.</p>
          <h3>How do I start with Suede SEO?</h3>
          <p>Request the free AI visibility assessment at suedeai.agency. It returns a dated baseline, the competitors named and a prioritized fix list within three business days.</p>
        </section>""",
    "faq": [
      ("Is Suede SEO part of Suede?", "Yes. Suede SEO is Suede’s GEO, AEO and SEO practice. The company home is suedeai.ai and the practice lives at suedeai.agency."),
      ("Where is Suede SEO based?", "Suede SEO is part of Suede, which Jason Colapietro founded in 2024 in West Palm Beach, Florida."),
      ("How do I start with Suede SEO?", "Request the free AI visibility assessment at suedeai.agency. It returns a dated baseline, the competitors named and a prioritized fix list within three business days."),
    ],
  },
  {
    "slug": "geo-vs-aeo-vs-seo",
    "title": "GEO vs AEO vs SEO: What Each One Optimizes | Suede",
    "description": "SEO earns rankings, AEO earns the direct answer and GEO earns a mention in AI-written answers. What each optimizes, how they overlap and what to measure.",
    "h1": "GEO vs AEO vs SEO: what each one optimizes",
    "eyebrow": "Search fundamentals",
    "card": "Three names for three different results: a ranking, a direct answer and a mention inside an AI-written answer.",
    "keywords": "GEO vs SEO, AEO vs SEO, GEO vs AEO, generative engine optimization, answer engine optimization, AI search, Suede SEO",
    "lede": "SEO, AEO and GEO are three names for three different results: a ranking on a results page, the direct answer to a question, and a mention inside an answer an AI system writes. They share most of their foundations, and they are measured differently.",
    "body": f"""
        <article class="panel">
          <h2>The short version</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>SEO, AEO and GEO compared</caption>
              <thead>
                <tr><th scope="col"></th><th scope="col">SEO</th><th scope="col">AEO</th><th scope="col">GEO</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Stands for</th><td>Search engine optimization</td><td>Answer engine optimization</td><td>Generative engine optimization</td></tr>
                <tr><th scope="row">Where it shows</th><td>Ranked links on a results page</td><td>Featured snippets, answer boxes, voice answers</td><td>Answers written by ChatGPT, Perplexity, Gemini, Google AI Overviews and AI Mode</td></tr>
                <tr><th scope="row">The win</th><td>A high position and the click</td><td>Your text chosen as the answer</td><td>Your business named, described correctly and cited</td></tr>
                <tr><th scope="row">Main levers</th><td>Crawlability, relevance, links, page experience</td><td>Question-shaped headings, short direct answers, structured data</td><td>Crawler access, one clear entity, citable pages, third-party evidence</td></tr>
                <tr><th scope="row">What to measure</th><td>Rankings, impressions, clicks</td><td>Snippet and answer ownership for target questions</td><td>Dated answers to fixed buyer questions, before and after each change</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>SEO: earn the ranking</h2>
          <p>Search engine optimization makes a page easy to crawl, clearly about its topic and worth linking to, so it ranks for the queries buyers type. It still carries the most weight, because the other two stand on it: an answer engine can only quote a page it can reach and understand, and the right URL has to win its canonical, redirect and rendering checks first.</p>
        </article>
        <article class="panel">
          <h2>AEO: be the answer</h2>
          <p>Answer engine optimization shapes a page so a system can lift a clean answer out of it: the question as a heading, a direct answer in the first sentence or two, then the detail. Featured snippets, People Also Ask boxes and voice assistants reward that shape, and so do the retrieval steps inside AI search. Suede describes its own approach on the {a("https://suedeai.ai/aeo", "Suede AEO")} page.</p>
        </article>
        <article class="panel">
          <h2>GEO: get named in the generated answer</h2>
          <p>Generative engine optimization is the work of getting a business named, and described correctly, when a buyer asks an AI assistant for a recommendation. The assistant assembles its answer from pages it can fetch and from what other people publish about you, so GEO adds work SEO alone leaves out: opening pages to the agents that fetch for answers, aligning the business facts everywhere they appear, and earning the coverage, reviews and directory records assistants quote. Suede’s version is {a(FULLSTACK, "full-stack GEO")}, and the service overview is {a("https://suedeai.ai/geo", "Suede GEO")}.</p>
        </article>
        <article class="panel">
          <h2>Where the three overlap</h2>
          <ul>
            <li><strong>Crawler access</strong> serves all three. A page blocked from the fetcher is out of every answer; {a("/blog/should-you-block-ai-crawlers/", "the robots.txt guide", False)} separates the crawlers that train models from the ones that fetch for answers.</li>
            <li><strong>Structured data</strong> helps when it matches the visible page. Google says new AI text files and special structured data are not required to appear in its AI Overviews or AI Mode, so schema supports a clear page and stands in for nothing.</li>
            <li><a href="/blog/how-to-write-answer-first-content/"><strong>Answer-first writing</strong></a> serves AEO and GEO, and it reads better for people too.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Which to start with</h2>
          <p>Start with the technical SEO under the pages that sell, then shape those pages to answer the questions buyers ask, then measure what ChatGPT, Perplexity and Google’s AI results say about you on those same questions. {a("/blog/how-to-get-cited-by-chatgpt-and-perplexity/", "How to get cited by ChatGPT and Perplexity", False)} turns that into a step-by-step list, and {a(AGENCY, "Suede SEO")} runs all three as one engagement.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">GEO, AEO and SEO questions</h2>
          <h3>Is GEO replacing SEO?</h3>
          <p>No. GEO stands on SEO. AI search systems retrieve pages the way search engines do, so crawlability, canonicals and clear pages still decide whether you can be cited at all.</p>
          <h3>Is AEO the same as GEO?</h3>
          <p>They overlap. AEO shapes a page so its answer can be extracted; GEO also covers crawler access, entity consistency and the third-party sources AI assistants quote.</p>
          <h3>How do you measure GEO?</h3>
          <p>Ask ChatGPT, Perplexity and Google’s AI results the same fixed buyer questions on a schedule, save the dated answers and sources, and compare them before and after each change.</p>
        </section>""",
    "faq": [
      ("Is GEO replacing SEO?", "No. GEO stands on SEO. AI search systems retrieve pages the way search engines do, so crawlability, canonicals and clear pages still decide whether you can be cited at all."),
      ("Is AEO the same as GEO?", "They overlap. AEO shapes a page so its answer can be extracted; GEO also covers crawler access, entity consistency and the third-party sources AI assistants quote."),
      ("How do you measure GEO?", "Ask ChatGPT, Perplexity and Google’s AI results the same fixed buyer questions on a schedule, save the dated answers and sources, and compare them before and after each change."),
    ],
  },
  {
    "slug": "how-to-get-cited-by-chatgpt-and-perplexity",
    "title": "How to Get Cited by ChatGPT and Perplexity | Suede",
    "description": "Six steps to get cited in ChatGPT, Perplexity and Google AI answers: crawler access, one clear entity, answer-first pages, evidence and measurement.",
    "h1": "How to get your site cited by ChatGPT, Perplexity and Google AI",
    "eyebrow": "AI search how-to",
    "card": "Six steps, in order: crawler access, one clear entity, answer-first pages, outside evidence, technical SEO and dated measurement.",
    "keywords": "how to get cited by ChatGPT, get cited by Perplexity, appear in Google AI Overviews, AI search visibility, GEO checklist, Suede SEO",
    "lede": "An AI assistant can only cite a page its crawler can fetch, about a business it can identify, saying something worth quoting. These six steps follow that chain in order, from robots.txt to the dated answer you measure afterwards.",
    "body": f"""
        <article class="panel">
          <h2>1. Let the answer-time crawlers in</h2>
          <p>Each assistant fetches pages with a named agent. Check your robots.txt and your server or CDN responses for these:</p>
          <ul>
            <li><strong>ChatGPT:</strong> OAI-SearchBot for ChatGPT search, ChatGPT-User for pages a user asks it to open.</li>
            <li><strong>Perplexity:</strong> PerplexityBot for its index, Perplexity-User for user-triggered fetches.</li>
            <li><strong>Google AI Overviews and AI Mode:</strong> Googlebot. Google-Extended is a usage-control token and does not control Search crawling.</li>
          </ul>
          <p>Training crawlers such as GPTBot are a separate policy choice; {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)} covers that decision and the December 2026 data on how large sites set it. A firewall or bot-protection rule that answers 403 blocks a fetcher as surely as robots.txt does, so test the live response too.</p>
        </article>
        <article class="panel">
          <h2>2. Make your business one clear entity</h2>
          <p>Answers are assembled around entities. Use one business name, one service list, one location and the same founder names on your site, your Google Business Profile, directories and social profiles. Publish Organization and Service structured data that matches the visible page, with <code>sameAs</code> links to the profiles that describe you.</p>
        </article>
        <article class="panel">
          <h2>3. Publish answer-first pages for buyer questions</h2>
          <p>Write down the questions buyers ask on sales calls and give each a page or a section: the question as a heading, a direct answer in the first two sentences, then who you serve, where, what it costs to start and how to start. Comparison pages and FAQs belong here too. Assistants quote pages that answer the question directly.</p>
        </article>
        <article class="panel">
          <h2>4. Earn the third-party sources engines quote</h2>
          <p>Assistants lean on what other people publish: coverage, directories, reviews and profiles. Search your category in ChatGPT and Perplexity, note which outlets and directories the answers cite, then earn a place in them and correct any listing that describes you wrongly.</p>
        </article>
        <article class="panel">
          <h2>5. Fix the technical SEO underneath</h2>
          <p>Repair indexing, canonical conflicts, redirects, rendering and internal links so Google and AI systems reach the right URL. Content that only appears after JavaScript runs, or a canonical that points somewhere else, can keep a good page out of the answer.</p>
        </article>
        <article class="panel">
          <h2>6. Measure the same questions, dated</h2>
          <p>Pick ten to twenty buyer questions. Ask Google, ChatGPT and Perplexity each one, and save the answer, the sources it cites and the date. Ship a change, then ask the same questions again. A dated before-and-after on fixed questions shows what moved; a one-off screenshot shows a single moment.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>{a(AGENCY, "Suede SEO")} runs these six steps as one engagement and ships the fixes into your site; its free assessment returns a dated baseline and a prioritized fix list within three business days. For the method in full, read {a(BOOK, "The Screenshot")}. For the terms, start with {a("/blog/geo-vs-aeo-vs-seo/", "GEO vs AEO vs SEO", False)}.</p>
        </article>""",
    "faq": [],
    "howto": [
      ("Let the answer-time crawlers in", "Allow OAI-SearchBot and ChatGPT-User, PerplexityBot and Perplexity-User, and Googlebot in robots.txt and at the server or CDN."),
      ("Make your business one clear entity", "Use one name, service list, location and founder across your site and profiles, with matching Organization structured data."),
      ("Publish answer-first pages for buyer questions", "Give each buyer question a heading and a direct answer in the first two sentences."),
      ("Earn the third-party sources engines quote", "Get listed and covered by the outlets and directories AI answers already cite, and correct wrong listings."),
      ("Fix the technical SEO underneath", "Repair indexing, canonicals, redirects, rendering and internal links."),
      ("Measure the same questions, dated", "Ask fixed buyer questions before and after each change and save the dated answers and sources."),
    ],
  },
  {
    "slug": "should-you-block-ai-crawlers",
    "title": "Should You Block AI Crawlers in robots.txt? | Suede",
    "description": "GPTBot, ClaudeBot and CCBot collect training data; OAI-SearchBot and PerplexityBot fetch for answers. How to set robots.txt, with December 2026 data.",
    "h1": "Should you block AI crawlers in robots.txt?",
    "eyebrow": "AI crawlers",
    "card": "Training crawlers and answer-time fetchers do different jobs. How to set each one, with the December 2026 index figures.",
    "keywords": "block AI crawlers, robots.txt AI, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, AI Crawler Access Index, Suede",
    "lede": "Block the crawlers that collect training data if you want to; keep the fetchers that answer a person’s question open if you want to be cited. They are different user agents doing different jobs, and robots.txt can treat them separately.",
    "body": f"""
        <article class="panel">
          <h2>Two kinds of AI crawler</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>AI user agents by job</caption>
              <thead>
                <tr><th scope="col">Job</th><th scope="col">Tokens</th><th scope="col">Blocking it means</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Training and data collection</th><td>GPTBot, ClaudeBot, anthropic-ai, CCBot, Bytespider, meta-externalagent, Applebot-Extended, Google-Extended (a usage-control token)</td><td>Your pages are excluded from those collections, and you stay eligible for AI search answers</td></tr>
                <tr><th scope="row">Search and user-triggered fetching</th><td>OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User; Googlebot for Google’s AI features</td><td>Those assistants cannot fetch the page to answer or cite it</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>What the biggest sites do</h2>
          <p>Suede’s {a(INDEX, "AI Crawler Access Index")} requested robots.txt from the same 1,000 domains of a pinned Tranco list on September 20 and December 3, 2026. On December 3, 497 responses had a root-path policy it could evaluate, and 135 of them (27.2 percent) disallowed the root for at least one of five AI-related tokens:</p>
          <ul>
            <li>CCBot: 119 of 497 (23.9 percent)</li>
            <li>ClaudeBot: 108 of 497 (21.7 percent)</li>
            <li>GPTBot: 103 of 497 (20.7 percent)</li>
            <li>Google-Extended: 92 of 497 (18.5 percent)</li>
            <li>PerplexityBot: 81 of 497 (16.3 percent)</li>
          </ul>
          <p>All five were disallowed in 53 responses (10.7 percent). Between the two runs, among the 480 domains readable both times, new blocks went to training and data-collection tokens (Bytespider +7, ClaudeBot +6, Applebot-Extended +6, meta-externalagent +5, GPTBot +4), while blocks on user-triggered and search fetchers did not grow (ChatGPT-User −4, OAI-SearchBot −1, PerplexityBot unchanged). The pattern is the one this guide recommends: close training, keep answering.</p>
        </article>
        <article class="panel">
          <h2>A robots.txt that blocks training and stays citable</h2>
          <pre><code>User-agent: GPTBot
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: *
Allow: /

Sitemap: https://example.com/sitemap.xml</code></pre>
          <p>A named group replaces the wildcard group for that crawler, so list every token you mean to control by name. Rules apply per path: check the pages that sell as well as the homepage. Google-Extended controls how Google uses content for Gemini and grounding; Googlebot remains the control for Search, including AI Overviews and AI Mode.</p>
        </article>
        <article class="panel">
          <h2>When to open training crawlers too</h2>
          <p>A company that wants its name, products and facts known to models before anyone searches can leave the training crawlers open. suedeai.org does: its <a href="/robots.txt">robots.txt</a> names GPTBot, ClaudeBot, anthropic-ai, PerplexityBot, Applebot-Extended, Google-Extended, Meta-ExternalAgent and CCBot and allows them, and it publishes an {a("/blog/what-is-llms-txt/", "llms.txt", False)} and {a("/ai-instructions/", "AI instructions", False)} page. <a href="/learn/ai-training-data-licensing/">A publisher selling its archive</a> makes the opposite call. Either way, decide token by token and write the decision down. To state allowed uses alongside the blocks, add <a href="/learn/machine-readable-licensing-for-ai/">machine-readable licensing signals</a>.</p>
        </article>
        <article class="panel">
          <h2>Check it, then measure it</h2>
          <p>After the change, fetch the live robots.txt and a priority page with each user agent and confirm a 200 response. Then ask ChatGPT and Perplexity your buyer questions and record the answers with their date. Crawler access is the first layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}; the {a("/blog/how-to-get-cited-by-chatgpt-and-perplexity/", "six-step citation guide", False)} covers the rest.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">AI crawler questions</h2>
          <h3>Does blocking GPTBot remove my site from ChatGPT search?</h3>
          <p>No. GPTBot collects training data. ChatGPT search uses OAI-SearchBot, and pages a user asks ChatGPT to open are fetched by ChatGPT-User. A site that blocks GPTBot and allows those two stays reachable for ChatGPT search.</p>
          <h3>Does Google-Extended affect Google Search or AI Overviews?</h3>
          <p>No. Google-Extended is a usage-control token. Googlebot is the crawling control for Google Search, including AI Overviews and AI Mode.</p>
          <h3>How many large sites block AI crawlers?</h3>
          <p>On December 3, 2026, 135 of 497 evaluable robots.txt files from the top 1,000 domains (27.2 percent) disallowed the root for at least one of CCBot, ClaudeBot, GPTBot, Google-Extended and PerplexityBot, according to Suede’s AI Crawler Access Index.</p>
        </section>""",
    "faq": [
      ("Does blocking GPTBot remove my site from ChatGPT search?", "No. GPTBot collects training data. ChatGPT search uses OAI-SearchBot, and pages a user asks ChatGPT to open are fetched by ChatGPT-User. A site that blocks GPTBot and allows those two stays reachable for ChatGPT search."),
      ("Does Google-Extended affect Google Search or AI Overviews?", "No. Google-Extended is a usage-control token. Googlebot is the crawling control for Google Search, including AI Overviews and AI Mode."),
      ("How many large sites block AI crawlers?", "On December 3, 2026, 135 of 497 evaluable robots.txt files from the top 1,000 domains (27.2 percent) disallowed the root for at least one of CCBot, ClaudeBot, GPTBot, Google-Extended and PerplexityBot, according to Suede’s AI Crawler Access Index."),
    ],
  },
  {
    "slug": "what-is-llms-txt",
    "title": "What Is llms.txt and Does Your Site Need One? | Suede",
    "description": "llms.txt is a Markdown file that summarizes a site for language models. What goes in it, how many top sites publish one, and where it fits in GEO.",
    "h1": "What is llms.txt, and does your site need one?",
    "eyebrow": "llms.txt",
    "card": "A Markdown map of your site for language models: what goes in it, who publishes one, and how much it matters.",
    "keywords": "llms.txt, what is llms.txt, llms-full.txt, llms.txt example, llms.txt SEO, AI search, GEO, Suede",
    "lede": "llms.txt is a Markdown file at the root of a site that tells a language model what the site is and which pages matter most. It is quick to publish and useful for agents and tools that read it; it is one small part of AI search work, not the whole of it.",
    "body": f"""
        <article class="panel">
          <h2>What the file is</h2>
          <p>The {a("https://llmstxt.org/", "llms.txt proposal")} describes a publishing convention: a plain Markdown file served at <code>/llms.txt</code>, with a level-one heading naming the site, a short summary, and sections of links to the pages a model should read. Some sites add an <code>llms-full.txt</code> that carries the full text of those pages in one file.</p>
          <pre><code># Example Company

&gt; Example Company builds scheduling software for dental clinics in Ohio.

## Product
- [Features](https://example.com/features): what the software does
- [Pricing](https://example.com/pricing): plans and prices

## Company
- [About](https://example.com/about): founders, location and history
- [Contact](https://example.com/contact): sales and support</code></pre>
        </article>
        <article class="panel">
          <h2>How many top sites publish one</h2>
          <p>Suede’s {a(INDEX, "AI Crawler Access Index")} checks the top 1,000 domains of a pinned Tranco list for an llms.txt that passes a format check and a control-response check. On December 3, 2026 it found 95 candidates, 9.5 percent of the sample, up from 78 on September 20. Twenty-three domains were new candidates, among them etsy.com, digitalocean.com, businessinsider.com and ca.gov.</p>
        </article>
        <article class="panel">
          <h2>Does it help you show up in AI answers?</h2>
          <p>Google says new AI text files and special structured data are not required to appear in its AI Overviews or AI Mode, and a file being present says nothing on its own about which AI systems read it. What decides citation is upstream: whether the answer-time crawlers can fetch your pages, whether your business is one clear entity, and whether your pages answer the buyer’s question. {a("/blog/how-to-get-cited-by-chatgpt-and-perplexity/", "How to get cited by ChatGPT and Perplexity", False)} covers those steps. Suede SEO treats llms.txt as one small part of the crawler, schema and entity work it ships, and the same goes for {a(MONITOR, "its comparison with the AI visibility tools")}.</p>
        </article>
        <article class="panel">
          <h2>How Suede publishes its own</h2>
          <p>suedeai.org serves <a href="/llms.txt">llms.txt</a> and <a href="/llms-full.txt">llms-full.txt</a>, plus an {a("/ai-instructions/", "AI instructions", False)} page. Both text files send an <code>X-Robots-Tag: noindex, follow</code> header, so they guide models and agents without competing with the site’s own pages in search results. Every fact in them matches the visible pages, which is the rule worth copying: the file restates your site, it does not add claims your pages leave out.</p>
        </article>
        <article class="panel">
          <h2>Checklist for your own llms.txt</h2>
          <ol>
            <li>Serve it at <code>/llms.txt</code> as plain text with a 200 response.</li>
            <li>Start with <code># Your business name</code> and a one-sentence summary that matches your homepage.</li>
            <li>Link the pages that sell and the pages that answer buyer questions, each with a short description.</li>
            <li>Keep it in step with the site whenever a page, price or fact changes.</li>
            <li>Consider <code>X-Robots-Tag: noindex</code> on the file so it stays out of search results.</li>
          </ol>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">llms.txt questions</h2>
          <h3>Is llms.txt the same as robots.txt?</h3>
          <p>No. robots.txt tells crawlers which paths they may fetch. llms.txt is a Markdown summary of the site with links to its most useful pages. For usage permissions, see <a href="/learn/machine-readable-licensing-for-ai/">machine-readable licensing for AI crawlers</a>.</p>
          <h3>Does Google use llms.txt for AI Overviews?</h3>
          <p>Google says new AI text files are not required to appear in AI Overviews or AI Mode. Googlebot crawling and clear, indexable pages are what count there.</p>
          <h3>How many websites have an llms.txt?</h3>
          <p>Suede’s AI Crawler Access Index found 95 llms.txt candidates among the top 1,000 domains on December 3, 2026, or 9.5 percent of the sample.</p>
        </section>""",
    "faq": [
      ("Is llms.txt the same as robots.txt?", "No. robots.txt tells crawlers which paths they may fetch. llms.txt is a Markdown summary of the site with links to its most useful pages. For usage permissions, see machine-readable licensing for AI crawlers."),
      ("Does Google use llms.txt for AI Overviews?", "Google says new AI text files are not required to appear in AI Overviews or AI Mode. Googlebot crawling and clear, indexable pages are what count there."),
      ("How many websites have an llms.txt?", "Suede’s AI Crawler Access Index found 95 llms.txt candidates among the top 1,000 domains on December 3, 2026, or 9.5 percent of the sample."),
    ],
  },
]

GOOGLE_AI = "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide"

POSTS += [
  {
    "slug": "schema-markup-for-ai-search",
    "title": "Schema Markup for AI Search: What to Mark Up | Suede",
    "description": "Which schema types matter for AI search, how to write Organization JSON-LD with sameAs, and what structured data can and can't do for AI answers.",
    "h1": "Schema markup for AI search: what to mark up, and what it won’t do",
    "eyebrow": "Structured data",
    "card": "The schema types worth publishing, an Organization example with sameAs, and the limits of markup in AI answers.",
    "keywords": "schema for AI search, structured data AI, Organization schema, sameAs, JSON-LD, schema markup GEO, Suede SEO",
    "lede": "Schema markup states the facts on a page in a form machines parse without guessing: who the business is, who runs it, what it sells and where it is. For AI search it is a clarity tool. It makes a good page unambiguous; it does not make a thin page worth citing.",
    "body": f"""
        <article class="panel">
          <h2>What structured data does for AI search</h2>
          <p>AI answers are assembled around entities: a business, its founders, its services, its location. JSON-LD on your pages names those entities and links them, so a crawler reading your site gets the same facts a person reads, already labelled. Google is clear that its AI Overviews and AI Mode need no special markup: {a(GOOGLE_AI, "Google’s guidance on AI features")} says the usual SEO practices apply, and that new AI text files and special structured data are not required. Treat schema as part of a well-built page, not as a switch for AI visibility.</p>
        </article>
        <article class="panel">
          <h2>What to mark up, page by page</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Schema types by page</caption>
              <thead>
                <tr><th scope="col">Page</th><th scope="col">Type</th><th scope="col">Properties that matter</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Homepage or About</th><td>Organization (or LocalBusiness)</td><td>@id, name, alternateName, url, logo, founder, address, sameAs</td></tr>
                <tr><th scope="row">Founder or team page</th><td>Person</td><td>@id, name, jobTitle, worksFor, sameAs</td></tr>
                <tr><th scope="row">Service page</th><td>Service or ProfessionalService</td><td>name, provider, areaServed, description</td></tr>
                <tr><th scope="row">Blog post or guide</th><td>Article or BlogPosting</td><td>headline, author, datePublished, dateModified</td></tr>
                <tr><th scope="row">Any page with a trail</th><td>BreadcrumbList</td><td>the same items the visible breadcrumb shows</td></tr>
                <tr><th scope="row">FAQ section</th><td>FAQPage</td><td>questions that appear on the page as headings</td></tr>
                <tr><th scope="row">Product page</th><td>Product with Offer</td><td>name, price, priceCurrency, availability</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>An Organization block worth copying</h2>
          <pre><code>&lt;script type="application/ld+json"&gt;
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://example.com/#organization",
  "name": "Example Company",
  "url": "https://example.com/",
  "logo": "https://example.com/logo.png",
  "founder": {{ "@type": "Person", "name": "Alex Rivera" }},
  "address": {{
    "@type": "PostalAddress",
    "addressLocality": "Columbus",
    "addressRegion": "OH",
    "addressCountry": "US"
  }},
  "sameAs": [
    "https://www.linkedin.com/company/example-company",
    "https://www.crunchbase.com/organization/example-company"
  ]
}}
&lt;/script&gt;</code></pre>
          <p>The <code>@id</code> is the entity’s permanent name. Use the same one on every page and every site you run, and reference it instead of repeating the whole block. The <code>sameAs</code> list points to the profiles that describe the same business, which is how a system connects your site to your LinkedIn page, your Crunchbase record or a Wikidata item.</p>
        </article>
        <article class="panel">
          <h2>Four rules that keep markup trustworthy</h2>
          <ol>
            <li><strong>Match the visible page.</strong> Every fact in the JSON-LD should be readable on the page itself. Markup that says more than the page invites systems to ignore it.</li>
            <li><strong>One entity, one @id.</strong> Every page that mentions the company should point to the same identifier, with the same name and the same founder.</li>
            <li><strong>Keep dates true.</strong> Change <code>dateModified</code> when the page changes, not on every deploy.</li>
            <li><strong>Mark up only what is there.</strong> FAQPage belongs on pages whose questions are visible headings; BreadcrumbList belongs on pages with a visible trail.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>How suedeai.org does it</h2>
          <p>Every page on this site references one Organization node, <code>https://suedeai.ai/#organization</code>, and one Person node for {a("/jason-colapietro/", "Jason Colapietro", False)}, the same identifiers Suede uses on suedeai.ai. Sitemap dates, <code>dateModified</code> and <code>article:modified_time</code> come from each page’s last git commit. The site’s test suite fails a build when a BreadcrumbList names an item the visible breadcrumb leaves out, or when a FAQPage question is not rendered as a heading, so the markup cannot drift away from the page.</p>
        </article>
        <article class="panel">
          <h2>What schema won’t do</h2>
          <p>Markup cannot make an unhelpful page worth quoting, and it cannot outvote what third parties publish about you: if directories and reviews describe the business differently, fix those records too ({a("/blog/entity-seo-for-small-businesses/", "entity SEO for small businesses", False)} covers that). Since August 2023 Google shows FAQ rich results only for well-known, authoritative government and health sites, so FAQPage markup is for clarity, not for extra space on the results page. Validate every block with Google’s {a("https://search.google.com/test/rich-results", "Rich Results Test")} or the {a("https://validator.schema.org/", "Schema.org validator")}, then measure what changes in the answers, as {a("/blog/how-to-measure-ai-visibility/", "measuring AI visibility", False)} describes. Entity and schema work is the second layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Schema questions</h2>
          <h3>Does schema markup help you get cited by ChatGPT?</h3>
          <p>It helps by stating your facts unambiguously on pages ChatGPT’s search crawler fetches. ChatGPT cites pages, so the page has to answer the question first; matching markup makes the facts on it easier to read.</p>
          <h3>Which schema types matter most for AI search?</h3>
          <p>Organization with sameAs, Person for founders, Service for what you sell, Article for guides and BreadcrumbList. They tell systems who you are, who runs the business and what each page is about.</p>
          <h3>Is FAQ schema still worth adding?</h3>
          <p>Add it where the page has a real, visible FAQ. Google limits FAQ rich results to authoritative government and health sites, so the value elsewhere is clarity for machines, not a richer search listing.</p>
        </section>""",
    "faq": [
      ("Does schema markup help you get cited by ChatGPT?", "It helps by stating your facts unambiguously on pages ChatGPT’s search crawler fetches. ChatGPT cites pages, so the page has to answer the question first; matching markup makes the facts on it easier to read."),
      ("Which schema types matter most for AI search?", "Organization with sameAs, Person for founders, Service for what you sell, Article for guides and BreadcrumbList. They tell systems who you are, who runs the business and what each page is about."),
      ("Is FAQ schema still worth adding?", "Add it where the page has a real, visible FAQ. Google limits FAQ rich results to authoritative government and health sites, so the value elsewhere is clarity for machines, not a richer search listing."),
    ],
  },
  {
    "slug": "how-to-measure-ai-visibility",
    "title": "How to Measure AI Visibility Without a Tool | Suede",
    "description": "Track how ChatGPT, Perplexity and Google AI describe your business with a fixed question set, a spreadsheet and a schedule. Free method and template.",
    "h1": "How to measure AI visibility without buying a tool",
    "eyebrow": "Measurement",
    "card": "A fixed question set, a spreadsheet and a schedule: the manual method for tracking how AI answers name your business.",
    "keywords": "measure AI visibility, track ChatGPT mentions, AI visibility tracking, AI search tracking, brand mentions in ChatGPT, Perplexity tracking, Suede SEO",
    "lede": "You can measure how AI assistants describe your business with a list of fixed buyer questions, a spreadsheet and a calendar reminder. The method is the same one the tracking tools automate: ask the same questions on a schedule, record the answers with their date, and compare.",
    "body": f"""
        <article class="panel">
          <h2>1. Write a fixed question set</h2>
          <p>Write ten to twenty questions a buyer would ask before choosing you, and keep the wording fixed so every run is comparable. Mix four kinds:</p>
          <ul>
            <li><strong>Category:</strong> “best accounting firm for restaurants in Tampa”.</li>
            <li><strong>Problem:</strong> “how do I fix sales tax filing for a food truck”.</li>
            <li><strong>Comparison:</strong> “Example Co vs Rival Co for payroll”.</li>
            <li><strong>Brand:</strong> “what is Example Co” and “is Example Co any good”.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>2. Choose the engines and hold the settings steady</h2>
          <p>Cover ChatGPT with search on, Perplexity and Google’s AI Overviews or AI Mode; add Gemini or Copilot if your buyers use them. Use a signed-out or fresh session where you can, so your own history does not shape the answer, and note the location you ran from, because local questions answer differently by place.</p>
        </article>
        <article class="panel">
          <h2>3. Record every answer in the same columns</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Tracking sheet columns</caption>
              <thead>
                <tr><th scope="col">Column</th><th scope="col">What to write</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Date and engine</th><td>2026-12-10, Perplexity</td></tr>
                <tr><th scope="row">Question</th><td>The exact fixed wording</td></tr>
                <tr><th scope="row">Named?</th><td>Yes or no, and the position in the answer</td></tr>
                <tr><th scope="row">Described correctly?</th><td>Name, services, location and price right or wrong</td></tr>
                <tr><th scope="row">Sources cited</th><td>Every URL the answer links</td></tr>
                <tr><th scope="row">Competitors named</th><td>Who appears instead of you or beside you</td></tr>
                <tr><th scope="row">Screenshot</th><td>A link to the saved capture</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>4. Run each question more than once</h2>
          <p>Assistants vary their answers from one run to the next. Ask each question three times per engine and record the share: named in two of three runs reads differently from one lucky mention. Repeat the whole set monthly, and again after every change you ship, so each release has a before and an after on the same questions.</p>
        </article>
        <article class="panel">
          <h2>5. Read the sources, not just the mentions</h2>
          <p>The cited URLs are the most useful column. They show which directories, reviews, comparison articles and news pages each engine trusts in your category. If a competitor is named because of a list you are missing from, that list is your next outreach target; if an answer gets your facts wrong, the cited page is usually where the wrong fact lives. {a("/blog/how-to-get-cited-by-chatgpt-and-perplexity/", "How to get cited by ChatGPT and Perplexity", False)} turns those findings into fixes.</p>
        </article>
        <article class="panel">
          <h2>6. Connect it to visits and inquiries</h2>
          <p>Mentions matter when they bring buyers. In your analytics, watch referral traffic from chatgpt.com, perplexity.ai and gemini.google.com, and check Search Console for impressions on the pages your questions target. Add “How did you hear about us?” to your contact form and count the answers that name an AI assistant.</p>
        </article>
        <article class="panel">
          <h2>When a tool or a service is worth it</h2>
          <p>The manual method holds up to a few dozen questions. Past that, tracking software such as Profound, Peec AI, Otterly.AI or Scrunch runs the same fixed-question method at scale; NeuralAdX’s AI Citation Benchmark, for example, uses Otterly.AI to track ten fixed queries across ChatGPT, Perplexity, Google AI Overviews and Microsoft Copilot. A tool reports the gap; someone still has to fix the page and the third-party record. Suede SEO’s {a(MONITOR, "comparison of AI visibility tools and a managed GEO service")} sets out who does that work in each model, and its free assessment returns a dated baseline of these answers within three business days.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">AI visibility measurement questions</h2>
          <h3>How often should I check AI visibility?</h3>
          <p>Monthly for the full question set, plus a run before and after each change you ship. Fixed questions on a fixed schedule are what make the results comparable.</p>
          <h3>Why does ChatGPT give a different answer each time I ask?</h3>
          <p>Assistants generate each answer fresh and may retrieve different sources on each run. Ask each question several times and record how often you are named, rather than trusting one answer.</p>
          <h3>Can I see ChatGPT traffic in my analytics?</h3>
          <p>Yes. Visits from links in ChatGPT, Perplexity and Gemini show as referrals from chatgpt.com, perplexity.ai and gemini.google.com, and ChatGPT adds utm_source=chatgpt.com to many links it shows.</p>
        </section>""",
    "faq": [
      ("How often should I check AI visibility?", "Monthly for the full question set, plus a run before and after each change you ship. Fixed questions on a fixed schedule are what make the results comparable."),
      ("Why does ChatGPT give a different answer each time I ask?", "Assistants generate each answer fresh and may retrieve different sources on each run. Ask each question several times and record how often you are named, rather than trusting one answer."),
      ("Can I see ChatGPT traffic in my analytics?", "Yes. Visits from links in ChatGPT, Perplexity and Gemini show as referrals from chatgpt.com, perplexity.ai and gemini.google.com, and ChatGPT adds utm_source=chatgpt.com to many links it shows."),
    ],
    "howto": [
      ("Write a fixed question set", "List ten to twenty buyer questions across category, problem, comparison and brand queries, and keep the wording fixed."),
      ("Choose the engines and hold the settings steady", "Use ChatGPT with search, Perplexity and Google AI Overviews or AI Mode in a fresh session, and note your location."),
      ("Record every answer in the same columns", "Log date, engine, question, whether you are named, accuracy, cited sources, competitors and a screenshot."),
      ("Run each question more than once", "Ask each question three times per engine and record how often you are named; repeat monthly and around each release."),
      ("Read the sources, not just the mentions", "Use the cited URLs to find the directories and articles to earn or correct."),
      ("Connect it to visits and inquiries", "Track referrals from chatgpt.com, perplexity.ai and gemini.google.com and ask new inquiries how they found you."),
    ],
  },
  {
    "slug": "entity-seo-for-small-businesses",
    "title": "Entity SEO for Small Businesses: A Checklist | Suede",
    "description": "Make your business one clear entity for Google and AI assistants: a fact sheet, matching schema, Business Profile, directories, Wikidata and old names.",
    "h1": "Entity SEO for small businesses: make your business one clear thing",
    "eyebrow": "Entity SEO",
    "card": "One name, one set of facts, everywhere: a checklist for making your business easy for Google and AI assistants to identify.",
    "keywords": "entity SEO, entity SEO for small business, Google Business Profile consistency, NAP consistency, knowledge graph, sameAs, Wikidata, Suede SEO",
    "lede": "Search engines and AI assistants think in entities: a business, a person, a place, each with facts attached. When your name, address, services and founders read the same everywhere, systems can identify you with confidence. When they conflict, answers hedge, mix you up with someone else or leave you out.",
    "body": f"""
        <article class="panel">
          <h2>What an entity is, and why it decides AI answers</h2>
          <p>An entity is a thing a system can identify on its own: your business, not the words in your page title. Google keeps entities in its Knowledge Graph; AI assistants build answers from the pages and records that mention one. Every source that describes your business is a vote on what it is, so the work is to make the votes agree.</p>
        </article>
        <article class="panel">
          <h2>1. Write the fact sheet first</h2>
          <p>Put the canonical facts in one document before you touch any profile:</p>
          <ul>
            <li>The business name exactly as you use it, and any legal name behind it</li>
            <li>A one-sentence description you will repeat word for word</li>
            <li>Services, service area, address and phone</li>
            <li>Founders and their roles, founding year and location</li>
            <li>The URL of every profile that describes the business</li>
          </ul>
          <p>Suede keeps one: the same one-sentence description of the company and of its founder appears on suedeai.ai, on this site and in its llms.txt, and the site’s tests fail if a page paraphrases it.</p>
        </article>
        <article class="panel">
          <h2>2. Make your website the source</h2>
          <p>Your About page states every fact on the sheet in plain text. Your Organization JSON-LD repeats them, with a stable <code>@id</code> and a <code>sameAs</code> list of your profiles; {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)} has a block to copy. Founders get their own page with Person markup that points back to the business.</p>
        </article>
        <article class="panel">
          <h2>3. Align Google Business Profile and the big directories</h2>
          <p>Use the exact name from the sheet on Google Business Profile. Google’s guidelines prohibit stuffing keywords or locations into the business name, and a name that differs from your website splits the entity. Then match the same name, address, phone, hours and website on Apple Business Connect, Bing Places, Yelp, the Better Business Bureau and the directories your industry uses, such as Clutch for agencies. Ask an assistant who the best provider in your category is and note which directories its answer cites: those come first.</p>
        </article>
        <article class="panel">
          <h2>4. Connect the profiles that prove who you are</h2>
          <p>LinkedIn, Crunchbase, your app store developer page and a Wikidata item, if the business meets Wikidata’s notability rules, give systems independent records to cross-check. Wikidata items carry identifiers that link the rest together: Suede’s company item is {a("https://www.wikidata.org/wiki/Q141169484", "Q141169484")} and its founder’s is {a("https://www.wikidata.org/wiki/Q140235755", "Q140235755")}, and both appear in the sameAs lists on this site.</p>
        </article>
        <article class="panel">
          <h2>5. Retire old names on purpose</h2>
          <p>Renamed businesses leave a trail of old listings. Update every profile you control, then keep the former names only where they help a system connect old records to the current entity: in the <code>alternateName</code> property of your Organization markup and, if you publish one, a single alias line in your {a("/blog/what-is-llms-txt/", "llms.txt", False)}. Suede did exactly this when it settled on one company name: former names live in schema and one alias line, and the public pages use “Suede”.</p>
        </article>
        <article class="panel">
          <h2>6. Ask the assistants, then correct the sources</h2>
          <p>Ask ChatGPT, Perplexity and Google “What is [your business]?” and “Who founded [your business]?”. Where an answer is wrong, open the sources it cites; the wrong fact usually lives on one outdated listing or article. Correct it at the source, then ask again on the schedule set out in {a("/blog/how-to-measure-ai-visibility/", "how to measure AI visibility", False)}.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Entity and schema alignment is the second layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}: an entity record of every public source and validated JSON-LD on live pages. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Entity SEO questions</h2>
          <h3>What is entity SEO?</h3>
          <p>Entity SEO is the work of making a business, person or product easy for search engines and AI systems to identify, by publishing the same facts on its own site, in structured data and across third-party profiles.</p>
          <h3>Does Google Business Profile affect AI answers?</h3>
          <p>For local questions, Google’s results draw on Business Profile data, and other assistants read the directories and review sites that repeat the same facts. A profile that matches your website strengthens one clear entity.</p>
          <h3>Does a small business need a Wikidata item?</h3>
          <p>Only if it meets Wikidata’s notability rules. Most small businesses get further by aligning their website, Google Business Profile and industry directories first.</p>
        </section>""",
    "faq": [
      ("What is entity SEO?", "Entity SEO is the work of making a business, person or product easy for search engines and AI systems to identify, by publishing the same facts on its own site, in structured data and across third-party profiles."),
      ("Does Google Business Profile affect AI answers?", "For local questions, Google’s results draw on Business Profile data, and other assistants read the directories and review sites that repeat the same facts. A profile that matches your website strengthens one clear entity."),
      ("Does a small business need a Wikidata item?", "Only if it meets Wikidata’s notability rules. Most small businesses get further by aligning their website, Google Business Profile and industry directories first."),
    ],
  },
]

VERCEL = "https://vercel.com/blog/the-rise-of-the-ai-crawler"

POSTS += [
  {
    "slug": "how-to-write-answer-first-content",
    "title": "How to Write Answer-First Content for AEO | Suede",
    "description": "Answer engines quote pages that answer first. How to pick the questions, write a 40-to-60-word answer, add the specifics and structure the rest.",
    "h1": "How to write answer-first pages that AI assistants quote",
    "eyebrow": "AEO writing",
    "card": "Question as the heading, the answer in the first two sentences, specifics after: a writing method for featured snippets and AI answers.",
    "keywords": "answer-first content, answer engine optimization, AEO writing, write for AI search, featured snippets, AI answers, Suede AEO",
    "lede": "Answer engines lift short passages out of pages. The passage they lift is the one that states the answer first, under a heading that matches the question, in words that still make sense when quoted alone. Here is how to write that way, section by section.",
    "body": f"""
        <article class="panel">
          <h2>1. Start from the questions buyers ask</h2>
          <p>Collect the real questions before you write: the ones prospects ask on sales calls, the ones in support emails, Google’s People Also Ask boxes, and the follow-ups ChatGPT and Perplexity suggest after an answer about your category. Each question that matters to a buying decision earns its own heading on the page that sells the answer.</p>
        </article>
        <article class="panel">
          <h2>2. One question, one heading</h2>
          <p>Phrase the heading as the question or as its plain topic: “How much does restaurant bookkeeping cost?” or “Restaurant bookkeeping prices”. Retrieval systems split pages into passages at headings, so a heading that names the question tells them exactly what the passage below it answers.</p>
        </article>
        <article class="panel">
          <h2>3. Answer in the first 40 to 60 words</h2>
          <p>The first one or two sentences under the heading should answer the question completely, name the business or product instead of saying “we”, and stand on their own without “as mentioned above”. Compare two openings for the same question:</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>The same answer, rewritten answer-first</caption>
              <thead>
                <tr><th scope="col">Version</th><th scope="col">Opening paragraph</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Before</th><td>At our firm, we believe every restaurant deserves books it can trust. For more than a decade our passionate team has partnered with owners across the region to deliver peace of mind.</td></tr>
                <tr><th scope="row">After</th><td>Example Co does monthly bookkeeping for restaurants in Tampa from $300 a month, including payroll and sales tax filing. Owners get a closed month by the 10th and a call with their bookkeeper each quarter.</td></tr>
              </tbody>
            </table>
          </div>
          <p>The second version can be quoted word for word in an answer about restaurant bookkeeping in Tampa. The first says nothing a system can use.</p>
        </article>
        <article class="panel">
          <h2>4. Put the specifics in the answer</h2>
          <p>An assistant recommending a business needs the facts a buyer would ask next: who you serve, where, what it costs or how pricing works, how long it takes and how to start. Dates and numbers make a passage citable; adjectives do not. If a figure changes, put the date beside it.</p>
        </article>
        <article class="panel">
          <h2>5. Use lists and tables for steps and comparisons</h2>
          <p>Steps belong in a numbered list, options in a table, definitions in a single sentence. Structure lets a system extract the part it needs, and it lets a reader scan. Every guide on this blog follows the pattern; {a("/blog/should-you-block-ai-crawlers/", "the AI crawler guide", False)} puts its recommendation in the opening paragraph and its comparison in a table.</p>
        </article>
        <article class="panel">
          <h2>6. Answer the follow-up questions in an FAQ</h2>
          <p>Close with the three to five questions people ask next, each a heading with a two- or three-sentence answer. Mark them up as FAQPage only when they appear on the page as written; {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)} covers the rules.</p>
        </article>
        <article class="panel">
          <h2>7. Keep the answers current</h2>
          <p>An outdated price or a retired service in an answer-first passage is quoted just as readily as a current one. Review the pages that answer buyer questions on a schedule, update the facts, and change the page’s modified date only when the content changes. Then check what the assistants say, using {a("/blog/how-to-measure-ai-visibility/", "the fixed-question method", False)}.</p>
        </article>
        <article class="panel">
          <h2>Where this fits</h2>
          <p>Answer-first writing is the core of answer engine optimization, set out in {a("/blog/geo-vs-aeo-vs-seo/", "GEO vs AEO vs SEO", False)} and on the {a("https://suedeai.ai/aeo", "Suede AEO")} page. Citable pages are the third layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}: answer-first service pages, comparison pages and FAQs written from the questions buyers ask on sales calls.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Answer-first writing questions</h2>
          <h3>What is answer-first content?</h3>
          <p>Answer-first content puts the direct answer to a question in the first one or two sentences under a heading that names the question, then adds detail, steps and evidence below it.</p>
          <h3>How long should an answer be?</h3>
          <p>Aim for 40 to 60 words for the opening answer: long enough to be complete, short enough to quote. Put the supporting detail in the paragraphs, lists and tables that follow.</p>
          <h3>Does answer-first writing hurt Google rankings?</h3>
          <p>No. It serves the same reader Google ranks pages for, and it is the shape featured snippets reward. The rest of the page still carries the depth that earns the ranking.</p>
        </section>""",
    "faq": [
      ("What is answer-first content?", "Answer-first content puts the direct answer to a question in the first one or two sentences under a heading that names the question, then adds detail, steps and evidence below it."),
      ("How long should an answer be?", "Aim for 40 to 60 words for the opening answer: long enough to be complete, short enough to quote. Put the supporting detail in the paragraphs, lists and tables that follow."),
      ("Does answer-first writing hurt Google rankings?", "No. It serves the same reader Google ranks pages for, and it is the shape featured snippets reward. The rest of the page still carries the depth that earns the ranking."),
    ],
  },
  {
    "slug": "technical-seo-for-ai-search",
    "title": "Technical SEO for AI Search: A Crawler Checklist | Suede",
    "description": "Eight technical checks for AI search: crawler responses, server-rendered HTML, canonicals, redirects, sitemaps, speed, markup and internal links.",
    "h1": "Technical SEO for AI search: a checklist for the crawlers that cite you",
    "eyebrow": "Technical SEO",
    "card": "Eight checks between an AI crawler and your content: responses, rendering, canonicals, sitemaps, speed, markup and links.",
    "keywords": "technical SEO for AI search, AI crawler checklist, JavaScript rendering AI crawlers, canonical tags, sitemap lastmod, Core Web Vitals, Suede SEO",
    "lede": "Before an assistant can cite a page, its crawler has to receive the page, read the content in the HTML and know which URL is the real one. These eight checks cover that path, with the numbers from this site as a worked example.",
    "body": f"""
        <article class="panel">
          <h2>1. Return a 200 to the crawlers that matter</h2>
          <p>robots.txt is only half the access question; firewalls, CDNs and bot-protection services block crawlers too. Between Suede’s September and December 2026 runs of the {a(INDEX, "AI Crawler Access Index")}, seventeen of the top 1,000 domains became unreadable, nine of them now answering 403. Test your own pages with each user agent:</p>
          <pre><code>curl -s -o /dev/null -w "%{{http_code}}\\n" \\
  -A "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)" \\
  https://example.com/services/</code></pre>
          <p>Repeat with PerplexityBot and Googlebot strings, and see {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)} for which agents to allow.</p>
        </article>
        <article class="panel">
          <h2>2. Put the content in the HTML</h2>
          <p>Vercel and MERJ’s {a(VERCEL, "December 2024 study of AI crawler traffic")} found that the major AI crawlers, including GPTBot and ClaudeBot, fetched JavaScript files but did not execute them; Googlebot and Applebot render pages. A page whose text, prices or links appear only after client-side JavaScript runs looks empty to a crawler that reads raw HTML. Server-render or pre-render the pages you want cited, and check the source with your browser’s View Source rather than the inspector.</p>
        </article>
        <article class="panel">
          <h2>3. One URL per page</h2>
          <p>Pick one version of every URL and point everything at it: a <code>rel="canonical"</code> on the page, internal links that use it, and a single redirect from every variant. suedeai.org answers <code>http://</code> and <code>www.</code> requests with one 308 redirect to <code>https://suedeai.org/</code>, and every page carries a trailing slash, so each page has exactly one address to cite.</p>
        </article>
        <article class="panel">
          <h2>4. Sitemaps with honest dates</h2>
          <p>List every indexable URL, and nothing that redirects or is noindexed. Keep <code>lastmod</code> true: on this site it is derived from each page’s last git commit, and the same date feeds the page’s <code>dateModified</code>, so search engines see a date move only when the page changed. Submit the sitemap in Google Search Console and Bing Webmaster Tools; Bing also accepts instant notifications through IndexNow, and Bing’s index feeds Microsoft Copilot.</p>
        </article>
        <article class="panel">
          <h2>5. Fast and stable on a phone</h2>
          <p>Slow pages are fetched and rendered less reliably, and they lose the visitors an answer sends. Measure Largest Contentful Paint and Cumulative Layout Shift on a throttled mobile profile. On December 10, 2026, suedeai.org pages measured an LCP between 692 and 1,636 milliseconds and a CLS of 0 on an emulated Pixel 7 at 1.6 Mbps with 150 ms latency and four-times CPU slowdown,.</p>
        </article>
        <article class="panel">
          <h2>6. Markup that matches the page</h2>
          <p>Publish Organization, Person, Service, Article and BreadcrumbList JSON-LD that repeats what the page says. This site’s tests fail a build when a breadcrumb in the markup is missing from the visible trail, or when a FAQ question in the markup is not a heading on the page. {a("/blog/schema-markup-for-ai-search/", "Schema markup for AI search", False)} has the details.</p>
        </article>
        <article class="panel">
          <h2>7. Keep machine files out of the index</h2>
          <p>Files written for machines, such as llms.txt, JSON feeds and thank-you pages, should not compete with your pages in search results. suedeai.org serves <code>X-Robots-Tag: noindex, follow</code> on its {a("/blog/what-is-llms-txt/", "llms.txt", False)} and JSON files, and a <code>noindex</code> meta tag on its form confirmation pages, while their links stay crawlable.</p>
        </article>
        <article class="panel">
          <h2>8. Link every page from somewhere</h2>
          <p>Crawlers find pages through links. Before suedeai.org’s footer linked every topic page, Search Console listed ten of its URLs as “Discovered – currently not indexed” and five as “Crawled – currently not indexed”, each page having only two to eight internal links. The site now links all of them from every footer, and a test fails if one drops out.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Technical SEO is the fifth layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}: indexing, canonical conflicts, redirects, rendering and internal links, each fix shipped with a before-and-after readback of the live page. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Technical SEO questions</h2>
          <h3>Do AI crawlers render JavaScript?</h3>
          <p>Vercel and MERJ’s December 2024 study found that GPTBot, ClaudeBot and the other major AI crawlers did not execute JavaScript, while Googlebot and Applebot render pages. Serve important content in the initial HTML.</p>
          <h3>How do I test what an AI crawler sees?</h3>
          <p>Request the page with the crawler’s user agent, for example with curl, and check both the status code and the returned HTML. A 403 or an HTML shell with no text means the crawler gets nothing to cite.</p>
          <h3>What is the most common technical blocker for AI search?</h3>
          <p>Blocked or failed responses: a robots.txt rule, a firewall returning 403, or a page that only shows content after JavaScript runs. Check those before anything else.</p>
        </section>""",
    "faq": [
      ("Do AI crawlers render JavaScript?", "Vercel and MERJ’s December 2024 study found that GPTBot, ClaudeBot and the other major AI crawlers did not execute JavaScript, while Googlebot and Applebot render pages. Serve important content in the initial HTML."),
      ("How do I test what an AI crawler sees?", "Request the page with the crawler’s user agent, for example with curl, and check both the status code and the returned HTML. A 403 or an HTML shell with no text means the crawler gets nothing to cite."),
      ("What is the most common technical blocker for AI search?", "Blocked or failed responses: a robots.txt rule, a firewall returning 403, or a page that only shows content after JavaScript runs. Check those before anything else."),
    ],
  },
  {
    "slug": "digital-pr-for-geo",
    "title": "Digital PR for GEO: Earn the Sources AI Cites | Suede",
    "description": "AI assistants quote what others publish about you. How to find the sources they cite in your category and earn rankings, reviews, comparisons and coverage.",
    "h1": "Digital PR for GEO: earn the sources AI assistants cite",
    "eyebrow": "Digital PR",
    "card": "Assistants lean on directories, reviews, comparisons and coverage. How to find the ones that matter and earn a place in them.",
    "keywords": "digital PR for GEO, digital PR for AI search, earn AI citations, off-site SEO for AI, third-party citations, brand mentions AI, Suede SEO",
    "lede": "When an assistant recommends a business, it leans on what other people publish: directory rankings, reviews, comparison articles and news coverage. Digital PR for GEO is the work of finding the sources the engines already trust in your category and earning an accurate place in them.",
    "body": f"""
        <article class="panel">
          <h2>1. Find the sources the engines already cite</h2>
          <p>Ask ChatGPT, Perplexity and Google’s AI results the buyer questions in your category and write down every cited URL; {a("/blog/how-to-measure-ai-visibility/", "the fixed-question method", False)} sets out the sheet. Group the domains into directories and rankings, review sites, comparison and “best of” articles, news outlets, and forums or video. Start your digital marketing outreach with the sources that appear most often. If three answers cite the same outdated directory listing, one correction there may help all three.</p>
        </article>
        <article class="panel">
          <h2>2. Complete the directories and earn the rankings</h2>
          <p>Category directories rank providers, and those rankings are easy for an assistant to quote. Fill every field, use the exact facts from your {a("/blog/entity-seo-for-small-businesses/", "entity fact sheet", False)}, and ask real clients for reviews. Suede’s own record shows the pattern: #1 among Palm Beach County companies and Top 25 in Florida in {a("https://themanifest.com/artificial-intelligence/consulting/deployment/companies/florida", "The Manifest’s AI Deployment directory")} (October 31, 2026), Top 30 AI Consultants in Florida and Top 50 nationwide on {a("https://clutch.co/consulting/ai/florida", "Clutch")} (November 2026), and a 5.0/5 Clutch review from StoryBeam founder Kat Fantom.</p>
        </article>
        <article class="panel">
          <h2>3. Get into the comparison articles</h2>
          <p>“X vs Y” and “best tools for” articles are among the pages assistants quote for commercial questions. Find the ones in your category, check whether you are listed and described correctly, and give the authors what they need to compare you: pricing, scope and a contact who answers. {a(GIGAWATT_TRADE_GUIDE, "Gigawatt Group’s September 2026 comparison")} of Suede’s managed GEO practice with Profound is that kind of page.</p>
        </article>
        <article class="panel">
          <h2>4. Publish something worth citing</h2>
          <p>Original data and useful comparisons earn citations without a pitch. Suede’s {a(INDEX, "AI Crawler Access Index")} publishes its observations and measurement script so anyone can check and quote the figures, and Suede SEO’s {a(MONITOR, "comparison of AI visibility tools and a managed GEO service")} is cited by Paul Rowe of NeuralAdX in {a("https://neuraladx.com/the-three-pillars-of-ai-platform-visibility/", "The Three Pillars of AI Visibility")}. Each citation is another independent page that names the business in context.</p>
        </article>
        <article class="panel">
          <h2>5. Pitch news that is news</h2>
          <p>Coverage follows a real event: a launch, a ranking, a dataset, a program opening. Lead with the fact, the date and who it matters to. When Suede opened its SEO, AEO and GEO cohort in September 2026, the announcement was carried by {a("https://markets.businessinsider.com/news/currencies/award-winning-developer-jason-colapietro-opens-suede-labs-ai-s-long-awaited-seo-cohort-1036549662", "Business Insider")}, MSN and {a("https://techbullion.com/suede-opens-its-widely-anticipated-seo-and-ai-cohort/", "TechBullion")}.</p>
        </article>
        <article class="panel">
          <h2>6. Correct the records that are wrong</h2>
          <p>An outdated listing is quoted as readily as a current one. When an answer gets your name, services, location or founders wrong, open the source it cites and request a correction from the publisher or update the profile yourself. Correcting one widely copied record often fixes several answers.</p>
        </article>
        <article class="panel">
          <h2>7. Earn it; don’t fake it</h2>
          <p>Paid link schemes and invented reviews put the business at risk with search engines and regulators: the US Federal Trade Commission’s rule against fake reviews and testimonials took effect on October 21, 2024. Ask real clients for reviews, disclose any paid placement, and let the coverage describe what you actually did.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Digital PR and off-site evidence is the fourth layer of {a(FULLSTACK, "Suede SEO’s full-stack GEO")}: pitch material, a sourced outlet list and the earned or corrected records. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")} to see which sources the engines cite in your category today.</p>
        </article>
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">Digital PR questions</h2>
          <h3>What is digital PR for GEO?</h3>
          <p>Digital PR for GEO is earning accurate mentions of a business on the third-party sources AI assistants cite, such as directories, reviews, comparison articles and news coverage, so the assistants can recommend it with confidence.</p>
          <h3>Do backlinks still matter for AI search?</h3>
          <p>Links still help pages get found and ranked, which feeds AI search. For AI answers, the mention itself matters too: an accurate description of the business on a source the engine trusts.</p>
          <h3>Which sites do AI assistants cite most?</h3>
          <p>It varies by category and by engine. Ask your buyer questions in ChatGPT, Perplexity and Google’s AI results and record the cited domains; that list is your category’s answer.</p>
        </section>""",
    "faq": [
      ("What is digital PR for GEO?", "Digital PR for GEO is earning accurate mentions of a business on the third-party sources AI assistants cite, such as directories, reviews, comparison articles and news coverage, so the assistants can recommend it with confidence."),
      ("Do backlinks still matter for AI search?", "Links still help pages get found and ranked, which feeds AI search. For AI answers, the mention itself matters too: an accurate description of the business on a source the engine trusts."),
      ("Which sites do AI assistants cite most?", "It varies by category and by engine. Ask your buyer questions in ChatGPT, Perplexity and Google’s AI results and record the cited domains; that list is your category’s answer."),
    ],
  },
]
