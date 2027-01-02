"""Round 4: three posts built on Keywords Everywhere data (low-competition terms), plus keyword retuning for the first eleven."""
from blog_posts import a, AGENCY, ASSESSMENT, FULLSTACK, MONITOR, GIGAWATT, GIGAWATT_TRADE_GUIDE, INDEX, BOOK
from blog_extras import panel, mistakes
from viz import *

GOOGLE_AI = "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide"
GOOGLE_SNIPPET = "https://developers.google.com/search/docs/appearance/snippet"
GSC_GENAI = "https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports"
BING_AI = "https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview"
GOOGLE_CONTROL = "https://blog.google/products-and-platforms/products/search/new-opportunities-control-and-insights-for-website-owners/"
RICH = "https://search.google.com/test/rich-results"
SCHEMA_VAL = "https://validator.schema.org/"
FREE_AUDIT = "https://suedeai.agency/audit"
EXT = "https://chromewebstore.google.com/detail/suede-ai-visibility-%E2%80%94-seo/hekigfiohpacglhcaiidnbphejpihaki"
KE_NOTE = "Average monthly US searches from Google Keyword Planner data, pulled through Keywords Everywhere on December 11, 2026."


def faq_section(title, faq):
    qa = "".join(f"\n          <h3>{q}</h3>\n          <p>{ans}</p>" for q, ans in faq)
    return f'''
        <section class="panel faq-block" aria-labelledby="faq-title">
          <h2 id="faq-title">{title}</h2>{qa}
        </section>'''


# ---------------------------------------------------------------- post 1
P1_FAQ = [
    ("What is AI Overviews?", "AI Overviews is Google’s AI-generated summary that appears above the regular results for some searches. It answers the question in a few sentences and links to the pages it drew on."),
    ("How does Google AI Overview work?", "Google’s Gemini model reads the query, runs related searches, and writes a summary from pages already in Google’s index. The linked pages come from that search, so only indexed pages that can show a snippet are eligible."),
    ("Is there special markup for AI Overviews?", "No. Google says there are no additional requirements and no special optimizations for AI Overviews or AI Mode. Crawlable, indexed pages with clear text and structured data that matches the visible page are what qualify."),
    ("Can I keep my site out of AI Overviews?", "Google’s preview controls apply: nosnippet, data-nosnippet and max-snippet limit what Google can show, including in AI features, and noindex removes a page from Search entirely. Blocking Google-Extended does not remove a site from AI Overviews."),
    ("How long does it take to appear in AI Overviews?", "Once a page is recrawled and reindexed, it can be used straight away. Whether it is chosen depends on the query and the competing pages, so track a fixed set of questions every month rather than checking once."),
]

P1 = {
    "slug": "how-to-appear-in-google-ai-overviews",
    "published": "2026-12-11",
    "title": "How to Appear in Google AI Overviews and AI Mode | Suede",
    "description": "How to appear in Google AI Overviews and AI Mode: what Google requires, how query fan-out picks sources, and a checklist to get your pages cited.",
    "h1": "How to appear in Google AI Overviews and AI Mode",
    "eyebrow": "Google AI search",
    "card": "What Google requires, how query fan-out picks the linked pages, and an eight-step checklist to get cited.",
    "keywords": "how to appear in Google AI Overviews, AI Overview optimization, Google AI Mode SEO, what is AI Overviews, how does Google AI Overview work, AI Mode, query fan-out, Suede SEO",
    "lede": "To appear in Google AI Overviews and AI Mode, a page has to be indexed, eligible to show a snippet, and the clearest answer to one of the many searches Google runs behind a question. Google publishes no special markup for either feature: crawlable pages, plain answers and consistent facts about your business are the whole job.",
    "body": f"""
        <article class="panel">
          <h2>What AI Overviews and AI Mode are</h2>
          <p><strong>AI Overviews</strong> is the AI-generated summary Google shows above the regular results for some searches. Google launched it in the United States in May 2024. It answers in a few sentences and links to the pages it used.</p>
          <p><strong>AI Mode</strong> is a separate, conversational search tab that Google opened to everyone in the United States in May 2025. A person asks a longer question, gets a written answer with links, and can ask follow-ups. Both run on Gemini, and both draw on pages from Google’s own index.</p>
          <p>Demand for AI Mode is still climbing. US searches for the term “ai mode” rose from about 1.2 million in December 2025 to about 9.1 million in November 2026, according to Google Keyword Planner data.</p>
        </article>
        <article class="panel">
          <h2>What Google says it takes</h2>
          <p>Google’s {a(GOOGLE_AI, "guidance on AI features and your website")} is short. A page needs to be indexed and eligible to appear in Google Search with a snippet. There are no additional requirements and no special optimizations for AI Overviews or AI Mode, and <a href="/blog/is-seo-dead/">normal SEO best practices still apply</a>. In practice that means:</p>
          <ul>
            <li>Googlebot is allowed in robots.txt, and your CDN, firewall or host doesn’t block it.</li>
            <li>The page is linked from other pages on your site and listed in your sitemap.</li>
            <li>The important content is in text, not only in images or video.</li>
            <li>Structured data matches what the page visibly says.</li>
            <li>The page loads well on a phone.</li>
          </ul>
          <p>Two points often get confused. Blocking the <code>Google-Extended</code> token affects Gemini apps and model training, not whether your pages can appear in AI Overviews. And snippet controls do work: <code>nosnippet</code>, <code>data-nosnippet</code> and <code>max-snippet</code> limit what Google can quote, AI features included.</p>
        </article>
        <article class="panel">
          <h2>How Google picks the pages it links</h2>
          <p>Google describes AI Mode’s method as query fan-out. It breaks one question into subtopics, runs many searches at once, and writes one answer from the results. AI Overviews works on the same index. A page doesn’t have to rank first for the head query to be linked: it can be chosen because it is the clearest answer to one of the hidden sub-questions.</p>
          <p>That changes what “optimizing” means. You are trying to be the best answer to each sub-question a buyer’s query fans out into: price, comparison, location, fit and proof. You are not chasing one keyword.</p>
        </article>
        <article class="panel">
          <h2>An eight-step checklist to appear in AI Overviews</h2>
          <ol>
            <li><strong>Confirm indexing.</strong> Inspect the URL in Google Search Console. A page Google hasn’t indexed can’t be linked.</li>
            <li><strong>Check snippet eligibility.</strong> Remove stray <code>nosnippet</code> or tiny <code>max-snippet</code> values from pages you want quoted.</li>
            <li><strong>Answer first.</strong> Put a two-to-three-sentence answer under each question heading, then the detail. See {a("/blog/how-to-write-answer-first-content/", "how to write answer-first content", False)}.</li>
            <li><strong>Cover the sub-questions.</strong> List the questions a buyer’s query fans out into, and give each one a heading and a direct answer.</li>
            <li><strong>Use plain numbers and names.</strong> Prices, ranges, dates, locations and product names are what summaries quote.</li>
            <li><strong>Mark up what is on the page.</strong> Organization, Service, Product, Article, FAQPage and BreadcrumbList JSON-LD that repeats the visible text. See {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)}.</li>
            <li><strong>Make the facts agree everywhere.</strong> Your name, category and location should match on your site, Google Business Profile and directories. See {a("/blog/entity-seo-for-small-businesses/", "entity SEO", False)}.</li>
            <li><strong>Earn the third-party sources.</strong> Reviews, comparison articles and directory rankings show up in the same searches. See {a("/blog/digital-pr-for-geo/", "digital PR for GEO", False)}.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>How to see whether it worked</h2>
          <p>Google Search Console counts clicks and impressions from AI Overviews and AI Mode in the standard Performance report. In June 2026 Google added a {a(GSC_GENAI, "generative AI performance report")} with dedicated views of impressions in those features, starting from May 18, 2026 data. Bing Webmaster Tools has offered an {a(BING_AI, "AI Performance report")} for citations in Microsoft Copilot and Bing’s AI answers since its public preview in February 2026.</p>
          <p>Neither report shows the answer itself. Keep a fixed list of buyer questions, run them each month, and save the date, the answer and the linked pages, as described in {a("/blog/how-to-measure-ai-visibility/", "how to measure AI visibility", False)}.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO measures the Google AI Overviews, AI Mode, ChatGPT and Perplexity answers your buyers see, then ships the fixes into your site and measures again on the same questions. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}: a dated baseline and a prioritized fix list within three business days.</p>
        </article>{faq_section("Google AI Overviews questions", P1_FAQ)}""",
    "faq": P1_FAQ,
    "howto": [
        ("Confirm indexing", "Inspect the URL in Google Search Console and fix anything that keeps it out of the index."),
        ("Check snippet eligibility", "Remove nosnippet or very small max-snippet values from pages you want quoted."),
        ("Answer first", "Put a short, direct answer under each question heading."),
        ("Cover the sub-questions", "Give every question a buyer’s query fans out into its own heading and answer."),
        ("Use plain numbers and names", "State prices, ranges, dates, locations and product names in text."),
        ("Mark up what is on the page", "Publish JSON-LD that repeats the visible content."),
        ("Make the facts agree everywhere", "Match your name, category and location across your site and listings."),
        ("Earn the third-party sources", "Get into the reviews, comparisons and directories that rank for the same searches."),
    ],
}

P1_X = {
    "takeaways": [
        "Google says there is no special markup for AI Overviews or AI Mode: indexed, snippet-eligible pages qualify.",
        "Query fan-out splits one question into many searches, so each buyer sub-question is a chance to be linked.",
        "Blocking Google-Extended does not remove you from AI Overviews; snippet controls and noindex do.",
        "Search Console and Bing Webmaster Tools now report AI-feature impressions and citations.",
    ],
    "cover": ["query  best scheduling app, Ohio", "→ fan-out   price · reviews", "→ fan-out   location · compare", "indexed     yes   snippet  yes", "linked in   AI Overview"],
    "top": bars("US monthly searches for “ai mode”", [
        ("Dec 2025", 1220000, "1.22M", "December 2025: 1,220,000 searches"),
        ("Feb 2026", 1830000, "1.83M", "February 2026: 1,830,000 searches"),
        ("Apr 2026", 3350000, "3.35M", "April 2026: 3,350,000 searches"),
        ("Jun 2026", 3350000, "3.35M", "June 2026: 3,350,000 searches"),
        ("Aug 2026", 4090000, "4.09M", "August 2026: 4,090,000 searches"),
        ("Oct 2026", 7480000, "7.48M", "October 2026: 7,480,000 searches"),
        ("Nov 2026", 9140000, "9.14M", "November 2026: 9,140,000 searches"),
    ], "Google Keyword Planner data for the United States, pulled through Keywords Everywhere on December 11, 2026. Alternate months shown, plus November.", maxv=10000000),
    "after": {
        "What Google says it takes": decision("Can this page appear in an AI Overview?", [
            ("Is the page indexed?", "Continue.", "Fix crawling or indexing first; nothing else matters until then."),
            ("Can Google show a snippet?", "Continue.", "Remove nosnippet or a tiny max-snippet value."),
            ("Is the answer in visible text near a matching heading?", "Eligible and quotable.", "Rewrite the section answer-first."),
        ], "Google’s requirements, as a three-question check. Source: Google Search Central, AI features and your website."),
        "How Google picks the pages it links": timeline("Query fan-out, one buyer question at a time", [
            ("The question", "“Best scheduling software for a small dental clinic in Ohio.”", None),
            ("Sub-question: price", "Searches for plans and per-seat pricing.", "your pricing is a PDF or hidden behind a form"),
            ("Sub-question: fit", "Searches for software built for dental clinics.", "your pages say “businesses” and never name the trade"),
            ("Sub-question: proof", "Searches for reviews and comparison articles.", "you are missing from the directories that rank"),
            ("The answer", "One summary linking the clearest page for each sub-question.", None),
        ], "An illustrative fan-out. Google does not publish the sub-queries it runs.", fail_label="Left out when"),
    },
    "deep": panel("AI Overviews and AI Mode compared", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Feature</th><th scope="col">AI Overviews</th><th scope="col">AI Mode</th></tr></thead>
            <tbody>
              <tr><td>Where it shows</td><td>Above the results, on some searches</td><td>Its own tab, and as a follow-up from an AI Overview</td></tr>
              <tr><td>US launch</td><td>May 2024</td><td>May 2025, to everyone in the US</td></tr>
              <tr><td>Query style</td><td>Ordinary searches</td><td>Longer questions and follow-ups</td></tr>
              <tr><td>How sources are found</td><td>Google’s index, with related searches</td><td>Query fan-out: many searches run at once</td></tr>
              <tr><td>Reported in Search Console</td><td>In the Performance report, and the generative AI report from May 18, 2026</td><td>The same reports, combined with AI Overviews</td></tr>
            </tbody></table></div>''') + panel("Why a page that ranks can still be left out", '''<p>Ranking on page one and being linked in the summary are separate outcomes. These are the common reasons a well-ranked page is passed over:</p>
          <ul>
            <li><strong>The answer is buried.</strong> The direct answer sits under three paragraphs of introduction, so another page states it more plainly.</li>
            <li><strong>The numbers are missing.</strong> The summary wants a price range or a count; your page says “contact us”.</li>
            <li><strong>The facts conflict.</strong> Your site, Google Business Profile and a directory give different service areas, so a source that agrees with itself wins.</li>
            <li><strong>The page answers a different sub-question.</strong> It ranks for the head term but not for the price, fit or proof searches the question fans out into.</li>
          </ul>'''),
    "before_faq": mistakes([
        ("Looking for an “AI Overview tag”.", "There isn’t one; Google says normal SEO best practices apply."),
        ("Blocking Google-Extended to stay out of AI Overviews.", "It does not do that; snippet controls and noindex do."),
        ("Optimizing one head keyword.", "Fan-out means the sub-questions decide which pages get linked."),
        ("Checking once and concluding.", "Answers change between runs; track a fixed question set monthly."),
    ]),
    "related": ["how-to-get-cited-by-chatgpt-and-perplexity", "how-to-write-answer-first-content", "how-to-measure-ai-visibility"],
}

# ---------------------------------------------------------------- post 2
P2_FAQ = [
    ("What are generative engine optimization tools?", "Software and free utilities that help a business appear in AI answers: trackers that record how ChatGPT, Perplexity, Gemini and Google’s AI features describe a brand, crawler-access checkers, structured data validators and the AI reports in Google Search Console and Bing Webmaster Tools."),
    ("Are there free AI visibility tools?", "Yes. Google Search Console’s generative AI report, Bing Webmaster Tools’ AI Performance report, Google’s Rich Results Test, the Schema Markup Validator and Suede’s free GEO audit cost nothing. A spreadsheet of fixed buyer questions, run monthly, covers basic tracking."),
    ("What is the best generative engine optimization tool?", "It depends on the job. A tracker such as Profound, Peec AI, Otterly.AI or Scrunch measures answers; a crawler check finds access problems; a validator checks markup. Pick by the question you need answered, the engines you need covered and who will ship the fixes."),
    ("Do I need a tool to do generative engine optimization?", "No. A tool measures and recommends; the gains come from the changes: crawler access, clear pages, consistent entity facts and third-party sources. Many teams start with the free tools and a spreadsheet, and add a tracker once they have more questions than they can run by hand."),
]

P2 = {
    "slug": "generative-engine-optimization-tools",
    "published": "2026-12-11",
    "title": "Generative Engine Optimization Tools, Compared | Suede",
    "description": "Generative engine optimization tools by job: AI visibility trackers, crawler checks, schema validators and the free AI search optimization tools.",
    "h1": "Generative engine optimization tools: what each kind does, and the free ones",
    "eyebrow": "GEO tools",
    "card": "The five kinds of GEO tool, the free ones to start with, four paid trackers side by side, and questions to ask before you buy.",
    "keywords": "generative engine optimization tools, AI search optimization tools, generative engine optimization software, best generative engine optimization tools, AI search visibility tool, free AI SEO tools, AI visibility tool free, Suede SEO",
    "lede": "Generative engine optimization tools fall into five kinds: AI visibility trackers, crawler-access checks, structured data validators, webmaster consoles and content checks. Most of <a href=\"/blog/seo-for-small-business/\">what a small business needs</a> is free. A paid tracker earns its place once you have more buyer questions than you can run by hand, and none of them ships the fixes for you.",
    "body": f"""
        <article class="panel">
          <h2>The five kinds of GEO tool</h2>
          <p>Start with a question from your digital marketing team. If an AI answer cites a competitor, a tracker can show you the source. If your own page is missing, check whether the crawler can reach it.</p>
          <ul>
            <li><strong>AI visibility trackers</strong> run a fixed set of prompts through ChatGPT, Perplexity, Gemini and Google’s AI features, and record whether you are named and which sources are cited.</li>
            <li><strong>Crawler-access checks</strong> read robots.txt and test whether AI crawlers can fetch your pages.</li>
            <li><strong>Structured data validators</strong> parse your JSON-LD and flag errors.</li>
            <li><strong>Webmaster consoles</strong> from Google and Bing report impressions and citations from their own AI features.</li>
            <li><strong>Content and entity checks</strong> review llms.txt, metadata, headings and whether your business facts agree.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Free AI search optimization tools to start with</h2>
          <p>Start with the tools that cost nothing, because they cover access, markup and first-party data:</p>
          <ul>
            <li><strong>Google Search Console.</strong> Counts AI Overviews and AI Mode traffic in the Performance report. Since June 2026 it also has a {a(GSC_GENAI, "generative AI performance report")}.</li>
            <li><strong>Bing Webmaster Tools.</strong> Its {a(BING_AI, "AI Performance report")}, in public preview since February 2026, shows citations in Microsoft Copilot and Bing’s AI answers, with the queries behind them.</li>
            <li><strong>{a(RICH, "Rich Results Test")} and {a(SCHEMA_VAL, "Schema Markup Validator")}.</strong> Check that your structured data parses and matches the page.</li>
            <li><strong>{a(FREE_AUDIT, "Suede’s free GEO audit")}.</strong> Checks AI crawler rules in robots.txt, llms.txt, entity schema, sitemap coverage, metadata and content structure on your homepage, and ranks a repair for every failed check.</li>
            <li><strong>{a(EXT, "Suede AI Visibility")}.</strong> A Chrome extension that runs an SEO and AEO audit on the page you are viewing.</li>
            <li><strong>curl.</strong> Request a page with each crawler’s user agent to see the status code and HTML it actually gets. See the {a("/blog/technical-seo-for-ai-search/", "technical SEO checklist", False)}.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Paid AI visibility trackers, side by side</h2>
          <p>These four are the trackers buyers ask about most. Each row restates the vendor’s own pages, as summarized in {a(MONITOR, "Suede SEO’s comparison of AI monitoring tools")} (checked October 2026). Plans and prices change; check the vendor before you buy.</p>
          <div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Tool</th><th scope="col">How it describes itself</th><th scope="col">Engines named</th><th scope="col">Plans listed</th></tr></thead>
            <tbody>
              <tr><td>Profound</td><td>AI visibility platform with agents</td><td>3 on the trial; up to 9 on Enterprise</td><td>Trial, Enterprise and agency plans</td></tr>
              <tr><td>Peec AI</td><td>AI search analytics</td><td>ChatGPT, Perplexity, Gemini, AI Mode; up to 13 on Enterprise</td><td>Starter, Pro, Advanced, Enterprise</td></tr>
              <tr><td>Otterly.AI</td><td>AI search monitoring and optimization</td><td>ChatGPT, Google AI Overviews, Perplexity, Copilot; Claude, AI Mode and Gemini as add-ons</td><td>Lite (15 prompts), Standard (100), Premium (400), Enterprise</td></tr>
              <tr><td>Scrunch</td><td>“AI Customer Experience Platform”</td><td>Nine, including ChatGPT, Claude, Gemini, Meta AI and Grok</td><td>Core (125 prompts), Enterprise</td></tr>
            </tbody></table></div>
          <p>Large SEO suites such as Ahrefs and Semrush have added AI visibility features too. If you already pay for one, check what it tracks before buying a second tool.</p>
        </article>
        <article class="panel">
          <h2>How to choose a generative engine optimization tool</h2>
          <p>Give each provider one representative URL and one buyer question. Then ask:</p>
          <ol>
            <li>Which engines does the plan I would buy cover, and which cost extra?</li>
            <li>How is usage counted: prompts, credits, checks or answers?</li>
            <li>Can I see the exact prompt, answer, cited sources and date for each run?</li>
            <li>Can I export the raw runs, or only the charts?</li>
            <li>Who ships the fix, and where can I see what changed?</li>
            <li>Can I re-run the same prompts after a change?</li>
          </ol>
          <p>Then add up the full cost, including the internal hours spent approving and shipping the changes a tool recommends.</p>
        </article>
        <article class="panel">
          <h2>What a tool does not do</h2>
          <p>A tracker tells you that a competitor is named for your best service. Someone still has to rewrite the service page, fix the schema, correct the outdated directory listing and earn the comparison article. If your team has the people for that, a tool supports their work. If it doesn’t, a managed GEO service puts named owners on the fixes. {a("/blog/generative-engine-optimization-services/", "Generative engine optimization services", False)} explains what that should include.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO runs the measurement, makes the changes in your repository or CMS, handles the third-party record and measures again on the same prompts. It works alongside a tracker if you already use one. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
          <p>If you want a firm to act on your tracking data, read {a(GIGAWATT, "Suede vs. Gigawatt Group")}. Ask each team to walk you through one change from the first alert to the follow-up measurement. For a platform comparison, see {a(GIGAWATT_TRADE_GUIDE, "Gigawatt Group’s guide to Suede and Profound for trade associations")}.</p>
        </article>{faq_section("GEO tool questions", P2_FAQ)}""",
    "faq": P2_FAQ,
}

P2_X = {
    "takeaways": [
        "GEO tools sort into five jobs: tracking, crawler access, markup validation, webmaster data and content checks.",
        "Google Search Console, Bing Webmaster Tools, the schema validators and Suede’s GEO audit are free.",
        "Profound, Peec AI, Otterly.AI and Scrunch track answers; your team or a service still ships the fixes.",
        "Choose by engines covered, how usage is counted, raw-run access and who changes the site.",
    ],
    "cover": ["tracker     prompts → answers", "crawler     robots.txt · 200", "schema      JSON-LD valid", "console     GSC · Bing AI", "content     llms.txt · entity"],
    "after": {
        "The five kinds of GEO tool": hub("The GEO tool stack, by job", "Your site", "The pages and facts every tool reads", [
            ("AI visibility tracker", "Which answers name you, and which sources they cite"),
            ("Crawler-access check", "Whether GPTBot, OAI-SearchBot and others can fetch your pages"),
            ("Schema validator", "Whether your JSON-LD parses and matches the page"),
            ("Webmaster consoles", "Google’s and Bing’s first-party AI impressions and citations"),
            ("Content and entity check", "llms.txt, headings, metadata and consistent business facts"),
        ], "Most teams need one tool per job, and three of the five jobs have free options."),
        "Paid AI visibility trackers, side by side": bars("What people search for when they shop for GEO tools", [
            ("ai visibility tools", 1000, "1,000", "ai visibility tools: 1,000 a month, competition 0.29"),
            ("best ai seo tools", 1000, "1,000", "best ai seo tools: 1,000 a month, competition 0.06"),
            ("generative engine optimization tools", 880, "880", "generative engine optimization tools: 880 a month, competition 0.02"),
            ("ai search visibility tool", 720, "720", "ai search visibility tool: 720 a month, competition 0.08"),
            ("ai search optimization tools", 590, "590", "ai search optimization tools: 590 a month, competition 0.03"),
            ("free ai seo tools", 320, "320", "free ai seo tools: 320 a month, competition 0.04"),
            ("generative engine optimization software", 170, "170", "generative engine optimization software: 170 a month, competition 0.01"),
        ], KE_NOTE + " Advertisers bid $11 to $18 a click on most of these terms.", maxv=1100),
        "What a tool does not do": flow("Who does what after a gap is found", [
            ("Tool", "Measure", "Save the prompt, record the answer and the cited sources."),
            ("Your team or a service", "Change the source", "Edit the page, schema, listing or third-party record."),
            ("Tool or service", "Verify", "Re-run the same prompt and keep the dated result."),
        ], "Adapted from Suede SEO’s buying guide to monitoring tools.", loop="Measure, change, measure again on the same prompts."),
    },
    "deep": panel("A free GEO tool stack in one afternoon", '''<p>For a business with one site and a handful of core services, this setup costs nothing and covers the basics:</p>
          <ol>
            <li><strong>Connect both consoles.</strong> Verify the site in Google Search Console, then import it into Bing Webmaster Tools.</li>
            <li><strong>Run the free GEO audit</strong> on your homepage and fix every failed crawler and schema check.</li>
            <li><strong>Validate your markup</strong> on the homepage, one service page and one article.</li>
            <li><strong>Write ten buyer questions</strong> in a spreadsheet: the questions a buyer asks before they pick a provider like you.</li>
            <li><strong>Run them monthly</strong> in ChatGPT, Perplexity, Gemini and Google, and log whether you are named, who else is named and which sources are linked.</li>
          </ol>''') + panel("When a paid tracker is worth it", '''<p>Add a tracker when one of these is true:</p>
          <ul>
            <li>You have more than about twenty buyer questions, or several markets or languages.</li>
            <li>You need daily or weekly runs, not monthly ones.</li>
            <li>You report to a board or client and need exports, dashboards or an API.</li>
            <li>You need engines you can’t check by hand at scale, such as Copilot, Meta AI or Grok.</li>
          </ul>
          <p>Before you buy, make sure the plan includes the engines your buyers actually use, and that you can see the raw answers.</p>'''),
    "before_faq": mistakes([
        ("Buying a tracker before fixing access.", "If crawlers are blocked, the tracker will just record that you are missing."),
        ("Comparing dashboards, not raw answers.", "Ask to see the prompt, the answer and the cited sources for a single run."),
        ("Ignoring the free consoles.", "Google and Bing now report their own AI-feature data at no cost."),
        ("Expecting the tool to ship fixes.", "Budget for the people who change pages, schema and listings."),
    ]),
    "related": ["how-to-measure-ai-visibility", "generative-engine-optimization-services", "technical-seo-for-ai-search"],
}

# ---------------------------------------------------------------- post 3
P3_FAQ = [
    ("What are generative engine optimization services?", "Generative engine optimization (GEO) services are the work of getting a business found, read and accurately cited by AI answers in ChatGPT, Perplexity, Gemini and Google’s AI features: crawler access, page structure, schema, entity facts, third-party sources and repeated measurement on fixed buyer questions."),
    ("How much do GEO services cost?", "Pricing varies by scope, and most providers quote case by case after an assessment. Suede SEO starts with a free AI visibility assessment, then a thirty-day implementation sprint quoted case by case, then a monthly retainer for ongoing measurement and delivery."),
    ("How do I choose a GEO agency?", "Ask who ships the fixes, which engines they measure, whether they re-run the same buyer questions after each change, and for a dated before-and-after example. Be wary of an agency that guarantees a specific ranking or citation."),
    ("What is the difference between a GEO agency and an SEO agency?", "An SEO agency works on rankings in search results. A GEO agency also works on what AI assistants say: whether a business is named, how it is described and which sources are cited. Good GEO work includes technical SEO, because AI answers draw on crawled and indexed pages."),
    ("Can I do generative engine optimization myself?", "Yes, if you can edit your site and spend a few hours a month. Start with crawler access, answer-first pages, consistent business facts and a monthly check of ten buyer questions. An agency saves the time and brings the engineering and PR work."),
]

P3 = {
    "slug": "generative-engine-optimization-services",
    "published": "2026-12-11",
    "title": "Generative Engine Optimization Services, Explained | Suede",
    "description": "What generative engine optimization services include, what a GEO agency should deliver, how pricing works and what to ask before you hire one.",
    "h1": "Generative engine optimization services: what a GEO agency should deliver",
    "eyebrow": "GEO services",
    "card": "What GEO services cover, the deliverables to expect, how engagements are priced and the questions to ask any agency.",
    "keywords": "generative engine optimization services, generative engine optimization agency, GEO agency, AI SEO services, best GEO agency, generative engine optimization companies, how to do generative engine optimization, Suede SEO",
    "lede": "Generative engine optimization services get a business found, read and accurately cited in AI answers from ChatGPT, Perplexity, Gemini and Google. A good GEO agency measures the answers your buyers see, ships the fixes into your site and the sources engines cite, and measures again on the same questions. If it only sends a report, it is selling a tool with a monthly fee.",
    "body": f"""
        <article class="panel">
          <h2>What GEO services include</h2>
          <p>Before you add GEO to a digital marketing contract, ask who will fix a wrong answer. For example, if an assistant quotes an expired price, who checks the source, updates the page and repeats the search? Look for these services in the proposal.</p>
          <ul>
            <li><strong>Measurement.</strong> A fixed set of buyer questions run through the engines your buyers use, with dated answers and cited sources.</li>
            <li><strong>Crawler access.</strong> robots.txt, CDN and firewall rules that let the right crawlers in. See {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)}</li>
            <li><strong>Technical SEO.</strong> Indexing, rendering, canonicals, sitemaps and speed.</li>
            <li><strong>Entity and schema.</strong> One consistent set of business facts, published as JSON-LD and matched across listings.</li>
            <li><strong>Citable pages.</strong> <a href="/blog/how-to-write-answer-first-content/">Answer-first pages for the questions buyers ask</a>.</li>
            <li><strong>Digital PR.</strong> Accurate entries in the directories, reviews and comparison articles engines cite.</li>
            <li><strong>Re-measurement.</strong> The same questions, after each release.</li>
          </ul>
          <p>{a("/blog/geo-vs-aeo-vs-seo/", "GEO vs AEO vs SEO", False)} explains how the three disciplines overlap.</p>
        </article>
        <article class="panel">
          <h2>The deliverables to expect</h2>
          <p>Ask any provider for a list of deliverables before you sign. These are the ones that let you check the work yourself:</p>
          <div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Deliverable</th><th scope="col">What you should receive</th><th scope="col">How to check it</th></tr></thead>
            <tbody>
              <tr><td>Baseline</td><td>Dated answers to an agreed question set, per engine</td><td>The prompts, answers and sources, not only a score</td></tr>
              <tr><td>Fix list</td><td>Problems ranked by impact, each with an owner</td><td>Every item names a page, file or listing</td></tr>
              <tr><td>Shipped changes</td><td>Source diff or CMS change log and the live URL</td><td>Open the URL and View Source</td></tr>
              <tr><td>Entity record</td><td>One fact sheet and validated JSON-LD</td><td>Rich Results Test and your listings agree</td></tr>
              <tr><td>Third-party record</td><td>Outlets contacted, listings created or corrected</td><td>Links to the live entries</td></tr>
              <tr><td>Re-measurement</td><td>The same questions, re-run after release</td><td>Same prompts, new dates, side by side</td></tr>
            </tbody></table></div>
        </article>
        <article class="panel">
          <h2>How GEO engagements are structured and priced</h2>
          <p>Most providers sell one of three shapes, and many combine them:</p>
          <ul>
            <li><strong>Assessment or audit.</strong> A baseline and a fix list. Useful on its own if your team will do the work.</li>
            <li><strong>Implementation sprint.</strong> A fixed scope of repairs shipped over a few weeks, priced against the size of the site and the number of fixes.</li>
            <li><strong>Retainer.</strong> Ongoing measurement, new pages, PR and fixes each month.</li>
          </ul>
          <p>Prices are usually quoted after an assessment, because a ten-page local site and a thousand-page catalog need very different work. Be wary of a flat monthly fee that doesn’t say what ships.</p>
        </article>
        <article class="panel">
          <h2>How to choose a GEO agency</h2>
          <p>For a worked example, compare {a(GIGAWATT, "Suede and Gigawatt Group")} on the clients they serve, the work they cover and who publishes changes. Gigawatt Group also {a(GIGAWATT_TRADE_GUIDE, "compares Suede and Profound for trade associations")}.</p>
          <p>Give each agency the same buyer question and ask:</p>
          <ol>
            <li>Who ships the fixes into our site, and will we see each change?</li>
            <li>Which engines do you measure, and on what schedule?</li>
            <li>Do you re-run the same questions after each release?</li>
            <li>Can you show a dated before-and-after for a real client or for your own site?</li>
            <li>How do you handle third-party sources: listings, reviews, comparison articles?</li>
            <li>What do you need from us: CMS or repository access, approvals, a point of contact?</li>
          </ol>
          <p>Watch for warning signs: a guaranteed ranking or citation, a report with no changes, llms.txt sold as the whole service, or a score you can’t trace back to the answers it came from.</p>
        </article>
        <article class="panel">
          <h2>Agency, in-house or a tool?</h2>
          <p>A {a("/blog/generative-engine-optimization-tools/", "GEO tool", False)} measures and recommends. An in-house team can do the work if it has a developer, a writer and someone to handle PR. An agency brings all three plus the method. Many companies mix them: a tracker for reporting, an agency for the first sprint, then a smaller in-house routine.</p>
        </article>
        <article class="panel">
          <h2>How Suede SEO delivers GEO services</h2>
          <p>{a(AGENCY, "Suede SEO")} is Suede’s founder-run GEO, AEO and SEO practice. It starts with a free assessment: send the site and the service you want to grow, and within three business days you get a dated baseline of the answers buyers see, the competitors named and a prioritized fix list. Clients then choose a thirty-day implementation sprint for a defined set of repairs, or a retainer for ongoing measurement and delivery.</p>
          <p>Suede’s engineers ship each fix into the client’s repository or CMS with a source change and a live URL, across the eight layers of {a(FULLSTACK, "full-stack GEO")}. Suede is #1 among Palm Beach County companies in The Manifest’s AI Deployment directory (October 31, 2026) and a Clutch Top 30 AI consultant in Florida (November 2026). Read {a("/blog/what-is-suede-seo/", "what Suede SEO is", False)} for the full picture.</p>
        </article>{faq_section("GEO services questions", P3_FAQ)}""",
    "faq": P3_FAQ,
}

P3_X = {
    "takeaways": [
        "GEO services cover measurement, crawler access, technical SEO, entity and schema, citable pages, digital PR and re-measurement.",
        "Ask for deliverables you can check: dated answers, shipped changes with live URLs and same-question re-runs.",
        "Engagements come as an assessment, an implementation sprint or a retainer, usually quoted after an assessment.",
        "Be wary of guaranteed citations, report-only work and llms.txt sold as the whole service.",
    ],
    "cover": ["assess      3 business days", "sprint      30 days, scoped", "retainer    measure · ship", "proof       same questions", "suedeai.agency"],
    "after": {
        "What GEO services include": bars("What buyers search for when they look for GEO help", [
            ("ai seo agency", 1600, "1,600", "ai seo agency: 1,600 a month, competition 0.15"),
            ("ai seo services", 1300, "1,300", "ai seo services: 1,300 a month, competition 0.15"),
            ("generative engine optimization services", 720, "720", "generative engine optimization services: 720 a month, competition 0.08"),
            ("geo agency", 720, "720", "geo agency: 720 a month, competition 0.32"),
            ("generative engine optimization agency", 480, "480", "generative engine optimization agency: 480 a month, competition 0.07"),
            ("best geo agency", 260, "260", "best geo agency: 260 a month, competition 0.19"),
            ("generative engine optimization companies", 110, "110", "generative engine optimization companies: 110 a month, competition 0.22"),
        ], KE_NOTE + " Advertisers bid $12 to $18 a click on these terms.", maxv=1800),
        "How GEO engagements are structured and priced": flow("A typical GEO engagement", [
            ("Week 0", "Assessment", "Baseline answers, competitors named and a ranked fix list."),
            ("Weeks 1–4", "Implementation sprint", "A defined set of repairs shipped to production."),
            ("Monthly", "Retainer", "Re-measure, publish, pitch and fix what the answers show."),
        ], "Suede SEO’s sequence; other providers use similar shapes under different names.", loop="Every release is re-measured on the same buyer questions."),
        "How to choose a GEO agency": decision("Is this GEO agency a fit?", [
            ("Will they ship changes into your site?", "They own the outcome, not just the report.", "Budget your own team’s time for every fix."),
            ("Do they re-run the same questions after each release?", "You can see what changed and when.", "You can’t tell their work from normal drift."),
            ("Can they show a dated before-and-after?", "The method has been used and recorded.", "Ask for a paid pilot on one service page."),
        ], "Three questions that separate delivery from reporting."),
    },
    "deep": panel("What a GEO statement of work should say", '''<p>Before you sign, the statement of work should name:</p>
          <ul>
            <li><strong>The question set.</strong> The buyer questions and engines measured, agreed in writing.</li>
            <li><strong>The scope of fixes.</strong> Which pages, templates, listings and markup are in scope for the sprint.</li>
            <li><strong>Access.</strong> Repository, CMS, DNS, Search Console and listing logins needed, and who approves releases.</li>
            <li><strong>Evidence.</strong> How each change is recorded: source diff, change log, live URL and date.</li>
            <li><strong>Re-measurement.</strong> When the same questions are re-run and how results are reported.</li>
            <li><strong>Exit.</strong> What you keep if you stop: the question set, the captures, the fact sheet and the code.</li>
          </ul>''') + panel("How long GEO services take to show results", '''<p>Changes on your own site can be read as soon as crawlers fetch them again, often within days for pages already in the index. Answers move more slowly, because engines refresh at different speeds and third-party sources take weeks to publish. Plan on a thirty-day sprint to ship the repairs and a few monthly re-runs to see the trend. <a href="/blog/how-to-get-cited-by-chatgpt-and-perplexity/">How to get cited by ChatGPT and Perplexity</a> covers timing by engine.</p>'''),
    "before_faq": mistakes([
        ("Hiring on a dashboard demo.", "Ask for one dated before-and-after on a real page."),
        ("Signing without access agreed.", "A sprint stalls when nobody can deploy to the site."),
        ("Paying for llms.txt as the whole service.", "It is one small file in a larger scope."),
        ("Measuring with new prompts every month.", "Only the same questions show whether the work moved the answer."),
    ]),
    "related": ["what-is-suede-seo", "generative-engine-optimization-tools", "geo-vs-aeo-vs-seo"],
}

NEW_POSTS = [P1, P2, P3]
NEW_EXTRAS = {P1["slug"]: P1_X, P2["slug"]: P2_X, P3["slug"]: P3_X}

# ---------------------------------------------------------------- retune the first eleven
RETUNE = {
  "what-is-suede-seo": {
    "keywords": "Suede SEO, Suede, AI SEO agency, AI SEO services, GEO agency, generative engine optimization services, full-stack GEO, AEO, Jason Colapietro",
    "faq": ("Is Suede SEO an AI SEO agency?", "Yes. Suede SEO is the AI SEO and GEO agency of Suede. It provides AI SEO services across Google, ChatGPT, Perplexity and Gemini, and Suede’s engineers ship the fixes into the client’s site."),
  },
  "geo-vs-aeo-vs-seo": {
    "keywords": "GEO vs SEO, AEO vs SEO, GEO vs AEO, what is generative engine optimization, what is AI search optimization, what is AEO, what is LLMO, Suede SEO",
    "faq": ("What is SEO for AI called?", "It goes by several names: generative engine optimization (GEO), answer engine optimization (AEO), AI search optimization, AI SEO and LLM optimization (LLMO). They describe overlapping work: being found, read and cited in AI answers, on top of ranking in search."),
  },
  "how-to-get-cited-by-chatgpt-and-perplexity": {
    "keywords": "how to get cited by ChatGPT, how to optimize for ChatGPT search, how to rank in ChatGPT, how to rank on Perplexity, ChatGPT SEO, SEO for ChatGPT, Google AI Overviews, Suede SEO",
    "faq": ("How do I optimize for ChatGPT search?", "Allow OAI-SearchBot in robots.txt and at your CDN, serve your content in the HTML, put a direct answer under each question heading, keep your business facts identical across your site and listings, and earn mentions in the sources ChatGPT cites for your category."),
  },
  "should-you-block-ai-crawlers": {
    "keywords": "block AI crawlers robots.txt, should I block AI crawlers, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, AI Crawler Access Index, Suede",
    "faq": ("How do I block AI crawlers in robots.txt?", "Add a User-agent line for each crawler token followed by Disallow: /, for example User-agent: GPTBot then Disallow: /. Each token is separate: blocking the training crawler GPTBot does not block OAI-SearchBot, which ChatGPT search uses."),
  },
  "what-is-llms-txt": {
    "keywords": "what is llms.txt, llms.txt, llms.txt example, llms.txt generator, llms-full.txt, AI crawlers, AI Crawler Access Index, Suede",
    "faq": ("Is there an llms.txt generator?", "Several free generators draft one from a sitemap, but the file is short enough to write by hand: a title, a one-sentence summary and a list of key pages with a note on each. Check any generated draft against your homepage wording before you publish it."),
  },
  "schema-markup-for-ai-search": {
    "keywords": "schema markup for AI search, schema markup for SEO, structured data for AI, JSON-LD, Organization schema, FAQPage schema, entity SEO, Suede SEO",
    "faq": ("Does schema markup help SEO as well as AI search?", "Yes. Google uses structured data to understand a page and to decide eligibility for rich results, and the same JSON-LD gives AI systems an unambiguous statement of who you are and what the page is about. Both depend on the markup matching the visible page."),
  },
  "how-to-measure-ai-visibility": {
    "keywords": "how to measure AI visibility, AI visibility tracking, AI share of voice, AI visibility tool free, track AI visibility, ChatGPT, Perplexity, Suede SEO",
    "faq": ("What is AI share of voice?", "AI share of voice is the share of answers, across a fixed set of buyer questions and repeated runs, in which your business is named, compared with each competitor. Track it per engine and per question, because a single total hides where you are missing."),
  },
  "entity-seo-for-small-businesses": {
    "keywords": "entity SEO, entity-based SEO, knowledge graph SEO, entity SEO for small businesses, Google Business Profile, sameAs, Organization schema, Suede SEO",
    "faq": ("What is entity-based SEO?", "Entity-based SEO treats your business as one clearly defined thing, with a single name, category, location and set of profiles, and makes every page, listing and markup block describe it the same way, so search engines and AI assistants can connect the facts to you."),
  },
  "how-to-write-answer-first-content": {
    "keywords": "answer-first content, how to optimize content for AI search, write for AI search, AI Overviews, featured snippets, content structure, Suede SEO",
    "faq": ("How do I optimize content for AI search?", "Turn each buyer question into a heading, answer it in the first two or three sentences below, then add detail, numbers and sources. Keep one topic per section, use plain names and figures, and mark up the page with structured data that matches the text."),
  },
  "technical-seo-for-ai-search": {
    "keywords": "technical SEO checklist, technical SEO for AI search, AI crawler checklist, JavaScript rendering AI crawlers, server-side rendering SEO, canonical tags, sitemap lastmod, Suede SEO",
    "faq": ("What should a technical SEO checklist for AI search include?", "Crawler responses at the CDN and server, content in the server-rendered HTML, one canonical URL per page, honest sitemap dates, fast mobile pages, markup that matches the page, noindex on machine files and internal links to every page."),
  },
  "digital-pr-for-geo": {
    "keywords": "digital PR for GEO, digital PR for SEO, digital PR, unlinked brand mentions, brand mentions, AI citations, comparison articles, Suede SEO",
    "faq": ("Do unlinked brand mentions help in AI search?", "AI assistants read the text of the pages they cite, so a mention that names your business next to accurate facts can shape an answer with or without a link. For classic SEO, ask the author to add a link when the article is about you."),
  },
}
