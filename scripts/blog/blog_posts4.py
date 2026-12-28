"""Round 5: three posts on low-competition opportunities found with Keywords Everywhere (December 11, 2026)."""
from blog_posts import a, ASSESSMENT, FULLSTACK, INDEX
from blog_extras import panel, mistakes
from viz import *
from blog_posts3 import faq_section, GOOGLE_AI, KE_NOTE

OAI_MERCHANTS = "https://chatgpt.com/merchants/"
OAI_SHOP_HELP = "https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search"
OAI_FEEDS = "https://developers.openai.com/commerce/guides/submit-product-feeds"
UCP = "https://developers.google.com/merchant/ucp"
UCP_HELP = "https://support.google.com/merchants/answer/16837055"
PPLX_PAYPAL = "https://newsroom.paypal-corp.com/2025-11-PayPal-and-Perplexity-Launch-Instant-Buy"
GOOGLE_AI_CONTENT = "https://developers.google.com/search/blog/2023/02/google-search-and-ai-content"
GOOGLE_GENAI_GUIDE = "https://developers.google.com/search/docs/fundamentals/using-gen-ai-content"
GOOGLE_SPAM = "https://developers.google.com/search/docs/essentials/spam-policies"
GOOGLE_HELPFUL = "https://developers.google.com/search/docs/fundamentals/creating-helpful-content"

# ---------------------------------------------------------------- post 1: ChatGPT shopping
P1_FAQ = [
    ("What is ChatGPT shopping?", "ChatGPT shopping is the product-results feature in ChatGPT search. When someone asks for a product, ChatGPT can show options with images, prices and reviews, and links to the merchants that sell them. OpenAI says the results are chosen independently and are not ads."),
    ("How do I get my products into ChatGPT shopping?", "Make your product pages crawlable by OAI-SearchBot, mark them up with Product and Offer schema, and keep price and availability current. Shopify and Etsy catalogs are already integrated; other merchants can apply to share a product feed through OpenAI’s merchant program."),
    ("What is agentic commerce?", "Agentic commerce is shopping in which an AI agent finds, compares and sometimes buys a product on a person’s behalf. It depends on machine-readable catalogs, and on protocols that let agents and merchants exchange product, checkout and payment data."),
    ("What is the Agentic Commerce Protocol (ACP)?", "The Agentic Commerce Protocol is an open standard from OpenAI and Stripe for exchanging product and checkout data between AI agents and merchants. It is a different protocol from the Agent Commerce Protocol on Virtuals, which registers hireable AI agents that other agents can pay."),
    ("What is the Universal Commerce Protocol?", "The Universal Commerce Protocol (UCP) is Google’s open standard for agent-led shopping. Google uses it to power checkout on eligible product listings in AI Mode and the Gemini app, and the retailer stays the merchant of record."),
]

P1 = {
    "slug": "chatgpt-shopping",
    "published": "2026-12-11",
    "title": "ChatGPT Shopping: Get Your Products Recommended | Suede",
    "description": "How ChatGPT shopping, Perplexity shopping and Google AI Mode pick products, what agentic commerce protocols do, and how to get your catalog recommended.",
    "h1": "ChatGPT shopping: how to get your products recommended in AI answers",
    "eyebrow": "Agentic commerce",
    "card": "How ChatGPT, Perplexity and Google AI Mode pick products, what ACP and UCP do, and a catalog checklist for merchants.",
    "keywords": "ChatGPT shopping, agentic commerce, what is agentic commerce, Agentic Commerce Protocol, ACP protocol, Universal Commerce Protocol, Perplexity shopping, ChatGPT product feed, ChatGPT instant checkout, Suede",
    "lede": "ChatGPT shopping recommends products from the pages and feeds it can read: crawlable product pages, structured data, merchant feeds and the reviews and articles that rank for the same question. Perplexity and Google’s AI Mode work the same way. To get recommended, make your catalog readable by machines, keep prices and stock accurate, and earn the third-party mentions shoppers already trust.",
    "body": f"""
        <article class="panel">
          <h2>What ChatGPT shopping is</h2>
          <p>When someone asks ChatGPT for a product (“a waterproof hiking boot under $150 for wide feet”), ChatGPT search can answer with product results: images, prices, reviews and links to merchants that sell the item. OpenAI’s {a(OAI_SHOP_HELP, "shopping help page")} says the results are chosen independently and are not ads. Merchants are ranked on factors such as availability, price, quality and whether they are the maker or the primary seller.</p>
          <p>Shopping is live in the United States, and OpenAI says it will reach more regions over time. In September 2025 OpenAI launched Instant Checkout so people could buy some products inside the chat. It has since said it is prioritizing product discovery and checkout experiences that merchants own, so for most products the purchase happens on the merchant’s site.</p>
        </article>
        <article class="panel">
          <h2>How products get into ChatGPT</h2>
          <p>There are two routes, and most merchants should use both:</p>
          <ul>
            <li><strong>Crawling.</strong> OAI-SearchBot reads your product pages, as it reads any page ChatGPT search cites. Allow it in robots.txt and at your CDN, and put the name, price, availability and key specs in the server-rendered HTML.</li>
            <li><strong>Product feeds.</strong> Shopify and Etsy catalogs are already integrated, so no application is needed. Other merchants can apply through {a(OAI_MERCHANTS, "OpenAI’s merchant program")} and submit a feed that follows the {a(OAI_FEEDS, "product feed specification")}, as a CSV upload, hosted file or SFTP.</li>
          </ul>
          <p>A feed supplies catalog data. It doesn’t put your products at the top. The recommendation still depends on how well the product fits the question and what other sources say about it.</p>
        </article>
        <article class="panel">
          <h2>Perplexity shopping and Google AI Mode</h2>
          <p><strong>Perplexity.</strong> In November 2025 {a(PPLX_PAYPAL, "Perplexity and PayPal launched Instant Buy")}. PayPal merchants can be discovered in Perplexity, and shoppers in the United States can check out in the chat while the retailer stays the merchant of record. Perplexity’s merchant program is free to join.</p>
          <p><strong>Google AI Mode and Gemini.</strong> Google built the {a(UCP, "Universal Commerce Protocol")} (UCP) for agent-led shopping. It powers checkout on eligible product listings in AI Mode and the Gemini app, using Google Pay and PayPal. Retailers such as Nike, Sephora, Target, Ulta Beauty, Walmart and Wayfair, plus Shopify merchants, are named in Google’s {a(UCP_HELP, "Merchant Center help")}. The retailer stays the merchant of record, and onboarding runs through Merchant Center. Google’s product listings already draw on Merchant Center feeds, so an accurate feed there matters for AI Mode too.</p>
        </article>
        <article class="panel">
          <h2>ACP, UCP and the other agent protocols</h2>
          <p>Agentic commerce is shopping in which an AI agent finds, compares and sometimes buys for a person. Several open protocols carry the data between agents and merchants. Two acronyms get confused:</p>
          <ul>
            <li><strong>Agentic Commerce Protocol (ACP)</strong>, from OpenAI and Stripe: product feeds and checkout between ChatGPT and merchants.</li>
            <li><strong>Agent Commerce Protocol (ACP)</strong>, on Virtuals: registers hireable AI agents that other agents can find and pay. Suede’s Producer agent is registered there for music and video generation, and Suede runs paid x402 endpoints so agents can pay per call. See {a("/agentic-commerce/", "Suede’s agentic commerce page", False)}.</li>
          </ul>
          <p>For a retailer, the practical point is the same: the systems that pick products read structured, current, machine-readable data. For where each protocol stands, read {a("/learn/ai-agent-payment-protocols/", "AI agent payment protocols compared", False)}.</p>
        </article>
        <article class="panel">
          <h2>A catalog checklist for AI shopping</h2>
          <ol>
            <li><strong>Let the crawlers in.</strong> Allow OAI-SearchBot, PerplexityBot and Googlebot on product and category pages. Test with each user agent, as in the {a("/blog/technical-seo-for-ai-search/", "technical SEO checklist", False)}.</li>
            <li><strong>Server-render product data.</strong> Name, price, currency, availability, variants and shipping belong in the HTML, not only in JavaScript.</li>
            <li><strong>Publish Product and Offer markup.</strong> Include GTIN or MPN, brand, price, availability and review data that matches the page. See {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)}.</li>
            <li><strong>Keep feeds current.</strong> Merchant Center and any ChatGPT feed should update when price or stock changes. A stale price is a reason to rank another seller.</li>
            <li><strong>Write for the buyer’s question.</strong> Say who the product is for, what it’s good at and how it compares. “Wide fit, waterproof, 1.2 lb” is quotable; “premium quality” isn’t.</li>
            <li><strong>Earn the reviews and roundups.</strong> AI answers lean on reviews, comparison articles and “best of” lists. See {a("/blog/digital-pr-for-geo/", "digital PR for GEO", False)}.</li>
            <li><strong>Measure with shopping questions.</strong> Run ten real product questions monthly in ChatGPT, Perplexity and AI Mode, and record which products and sellers appear.</li>
          </ol>
          <p>For crawler names, firewall rules, feed fields and checkout routes, use the {a("/learn/prepare-store-for-ai-shopping-agents/", "store readiness checklist for AI shopping agents", False)}.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO measures the product answers your buyers see in ChatGPT, Perplexity and Google’s AI features, ships the crawler, markup and page fixes into your store, and measures again on the same questions. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("ChatGPT shopping questions", P1_FAQ)}""",
    "faq": P1_FAQ,
    "howto": [
        ("Let the crawlers in", "Allow OAI-SearchBot, PerplexityBot and Googlebot on product and category pages."),
        ("Server-render product data", "Put name, price, availability, variants and shipping in the HTML."),
        ("Publish Product and Offer markup", "Include identifiers, brand, price, availability and reviews that match the page."),
        ("Keep feeds current", "Update Merchant Center and any ChatGPT feed when price or stock changes."),
        ("Write for the buyer’s question", "State who the product is for, what it does well and how it compares."),
        ("Earn the reviews and roundups", "Get into the reviews and comparison articles AI answers cite."),
        ("Measure with shopping questions", "Run real product questions monthly and record which products appear."),
    ],
}

P1_X = {
    "takeaways": [
        "ChatGPT shopping recommends products from crawlable pages, merchant feeds and third-party reviews; OpenAI says results are not ads.",
        "Shopify and Etsy catalogs are already integrated; other merchants can apply to submit a product feed.",
        "Perplexity (Instant Buy with PayPal) and Google AI Mode (Universal Commerce Protocol) keep the retailer as merchant of record.",
        "Accurate prices, stock and Product markup decide whether an agent can recommend you at all.",
    ],
    "cover": ["ask   hiking boot, wide, <$150", "read  product page · feed", "check price · stock · reviews", "ACP   OpenAI + Stripe", "UCP   Google AI Mode"],
    "top": bars("What shoppers and merchants search for", [
        ("what is agentic commerce", 1600, "1,600", "what is agentic commerce: 1,600 a month, competition 0.24"),
        ("universal commerce protocol", 1300, "1,300", "universal commerce protocol: 1,300 a month, competition 0.16"),
        ("ai shopping assistant", 1300, "1,300", "ai shopping assistant: 1,300 a month, competition 0.38"),
        ("chatgpt shopping", 880, "880", "chatgpt shopping: 880 a month, competition 0.10"),
        ("acp protocol", 880, "880", "acp protocol: 880 a month, competition 0.03"),
        ("perplexity shopping", 390, "390", "perplexity shopping: 390 a month, competition 0.07"),
        ("chatgpt instant checkout", 210, "210", "chatgpt instant checkout: 210 a month, competition 0.11"),
    ], KE_NOTE + " Advertisers bid up to $17.85 a click on “chatgpt instant checkout”.", maxv=1800),
    "after": {
        "How products get into ChatGPT": flow("From catalog to recommendation", [
            ("Source", "Pages and feeds", "Crawled product pages, Shopify and Etsy catalogs, approved product feeds."),
            ("Selection", "Fit and trust", "Match to the question, price, availability, quality, reviews and the seller’s role."),
            ("Answer", "Product results", "Images, prices and links to merchants; checkout on the merchant’s site."),
        ], "Based on OpenAI’s shopping help and merchant documentation.", loop="Change the page or feed, then re-run the same shopping question."),
        "Perplexity shopping and Google AI Mode": decision("Where should your catalog be readable?", [
            ("Do you sell on Shopify or Etsy?", "Your catalog already reaches ChatGPT; check the product data is complete.", "Apply to OpenAI’s merchant program and keep crawlable product pages."),
            ("Do you take PayPal?", "You can be discovered and bought from in Perplexity.", "Make sure PerplexityBot can crawl your product pages."),
            ("Is your Merchant Center feed accurate?", "Google’s listings, AI Mode and UCP checkout can use it.", "Fix price, stock and identifiers in Merchant Center first."),
        ], "One question per AI shopping surface."),
    },
    "deep": panel("What an AI-ready product page looks like", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Element</th><th scope="col">Weak</th><th scope="col">AI-ready</th></tr></thead>
            <tbody>
              <tr><td>Title</td><td>Trail Boot Pro</td><td>Trail Boot Pro waterproof hiking boot, wide fit</td></tr>
              <tr><td>Price and stock</td><td>Loaded by JavaScript after render</td><td>In the HTML and in Offer markup, updated with stock</td></tr>
              <tr><td>Who it’s for</td><td>“Built for adventure”</td><td>“For wide feet and wet trails; 1.2 lb per boot”</td></tr>
              <tr><td>Identifiers</td><td>Missing</td><td>GTIN, MPN and brand in markup and feed</td></tr>
              <tr><td>Reviews</td><td>Image carousel</td><td>Text reviews with an AggregateRating that matches</td></tr>
              <tr><td>Comparison</td><td>None</td><td>A short table against the two models buyers compare</td></tr>
            </tbody></table></div>''') + panel("Measuring product visibility in AI answers", '''<p>Pick ten real shopping questions, from broad (“best running shoes for flat feet”) to specific (“Trail Boot Pro vs Ridge Walker”). Each month, run them in ChatGPT, Perplexity and Google AI Mode, and log:</p>
          <ul>
            <li>whether your product appears, and in what position;</li>
            <li>which seller is linked: you, a marketplace or a reseller;</li>
            <li>the price and stock shown, and whether they are right;</li>
            <li>which reviews or articles are cited.</li>
          </ul>
          <p>Wrong prices and missing stock are usually feed or markup problems, and they are the fastest wins. <a href="/blog/how-to-measure-ai-visibility/">How to measure AI visibility</a> has the full method.</p>'''),
    "before_faq": mistakes([
        ("Hiding prices behind JavaScript.", "Crawlers that read raw HTML see a product with no price."),
        ("Letting the feed go stale.", "A wrong price or out-of-stock item is easy to rank below a competitor."),
        ("Blocking OAI-SearchBot with GPTBot.", "They are separate tokens; blocking training need not block shopping."),
        ("Assuming a feed buys placement.", "Feeds supply data; fit, price and reviews decide the recommendation."),
    ]),
    "related": ["schema-markup-for-ai-search", "how-to-get-cited-by-chatgpt-and-perplexity", "digital-pr-for-geo"],
}

# ---------------------------------------------------------------- post 2: is SEO dead
P2_FAQ = [
    ("Is SEO dead?", "No. Google’s AI Overviews and AI Mode build answers from pages in Google’s index, and Google says SEO best practices still apply to them. ChatGPT and Perplexity also cite crawled web pages. What has changed is where the click happens and what you measure."),
    ("Will AI replace SEO?", "AI changes how people search, but every AI search engine still needs pages it can crawl, understand and trust. The work moves toward answer-first pages, consistent entity facts, third-party sources and measuring the answers themselves, which is SEO with a wider scope."),
    ("Is SEO still worth it for a small business?", "Yes, if it is aimed at the questions buyers ask before they choose. Local listings, a clear service page per offer, reviews and correct facts across directories feed both Google results and the AI answers that summarize them."),
    ("What is the future of SEO?", "SEO is expanding into generative engine optimization (GEO) and answer engine optimization (AEO): being found, read and cited by AI answers, not only ranked in a list of links. The technical foundation stays; the measurement and the sources you work on widen."),
]

P2 = {
    "slug": "is-seo-dead",
    "published": "2026-12-11",
    "title": "Is SEO Dead? What AI Search Really Changes | Suede",
    "description": "Is SEO dead? No: AI answers are built from crawled, indexed pages. What AI search changes, what still works and if SEO is worth it for a small business.",
    "h1": "Is SEO dead? What AI search really changes, and what still works",
    "eyebrow": "Future of SEO",
    "card": "Why AI answers still run on SEO, what changes when the answer comes first, and where a small business should spend now.",
    "keywords": "is SEO dead, future of SEO, is SEO still relevant, is SEO worth it, will AI replace SEO, is SEO dead in 2026, is SEO worth it for small business, AI search, Suede SEO",
    "lede": "SEO is not dead. Google’s AI Overviews and AI Mode build their answers from pages in Google’s index, and Google says SEO best practices still apply to them. ChatGPT and Perplexity cite crawled web pages too. What has changed is that the answer often comes before the click, so SEO now means being the source the answer is built from, and measuring the answer as well as the ranking.",
    "body": f"""
        <article class="panel">
          <h2>Why people ask whether SEO is dead</h2>
          <p>The question comes back every time search changes, and AI answers are the biggest change yet. A buyer can now get a summary from Google, ChatGPT or Perplexity without opening a single result. US searches for “ai mode” went from about 1.2 million in December 2025 to about 9.1 million in November 2026, according to Google Keyword Planner data. That shift is real. The conclusion that SEO is finished is not.</p>
        </article>
        <article class="panel">
          <h2>What AI search still depends on</h2>
          <p>Every AI answer engine needs pages it can fetch, read and trust:</p>
          <ul>
            <li><strong>Google’s AI features use Google’s index.</strong> Google’s {a(GOOGLE_AI, "guidance on AI features")} says a page must be indexed and eligible to show a snippet, and that SEO best practices remain relevant.</li>
            <li><strong>ChatGPT search and Perplexity cite crawled pages.</strong> OAI-SearchBot and PerplexityBot fetch the pages they link to. If those crawlers are blocked or the content needs JavaScript, the page can’t be cited.</li>
            <li><strong>Answers lean on third-party sources.</strong> Directories, reviews and comparison articles are themselves ranked pages, found by the same searches.</li>
          </ul>
          <p>Crawling, indexing, clear pages and trusted sources were the core of SEO before AI, and AI answers sit on top of all four.</p>
        </article>
        <article class="panel">
          <h2>What AI search really changes</h2>
          <ul>
            <li><strong>The answer comes first.</strong> Being quoted in the summary matters as much as the blue link under it. See {a("/blog/how-to-write-answer-first-content/", "answer-first content", False)}.</li>
            <li><strong>One question becomes many.</strong> Google’s AI Mode runs many searches behind a single question, so pages win by answering the sub-questions. See {a("/blog/how-to-appear-in-google-ai-overviews/", "how to appear in Google AI Overviews", False)}.</li>
            <li><strong>Consistency is a ranking input.</strong> An engine that sees one name, category and location everywhere describes you with confidence. See {a("/blog/entity-seo-for-small-businesses/", "entity SEO", False)}.</li>
            <li><strong>Crawler access is a decision.</strong> {a(INDEX, "Suede’s AI Crawler Access Index")} found that 27.2% of evaluable robots.txt files among the top 1,000 domains blocked at least one of five AI tokens in December 2026.</li>
            <li><strong>Measurement widens.</strong> Rankings and clicks still count, but you also track whether answers name you, on a fixed set of buyer questions.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>What still works</h2>
          <p>The fundamentals carry straight over:</p>
          <ol>
            <li>A crawlable, fast site with one URL per page and an honest sitemap.</li>
            <li>One page per service or product that answers the buyer’s questions directly.</li>
            <li>Structured data that matches the page.</li>
            <li>Reviews, listings and mentions on the sites your buyers already trust.</li>
            <li>Content with real experience in it: numbers, examples and named authors.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>Is SEO worth it for a small business?</h2>
          <p>Yes, aimed at the right questions. A plumber, clinic or agency doesn’t need a thousand blog posts. It needs a correct Google Business Profile, a clear page per service and area, steady reviews, consistent listings, and pages that answer the questions buyers ask before they call. The same work feeds the map pack, the blue links and the AI answer that summarizes them.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO runs SEO, AEO and GEO as one engagement: it measures the answers your buyers see, ships the fixes into your site and the sources engines cite, and measures again on the same questions. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("Is SEO dead? Questions", P2_FAQ)}""",
    "faq": P2_FAQ,
}

P2_X = {
    "takeaways": [
        "AI Overviews, AI Mode, ChatGPT search and Perplexity all build answers from crawled, indexed pages.",
        "What changes: the answer comes before the click, one question fans out into many, and measurement widens.",
        "Crawling, indexing, clear pages, structured data and trusted sources still decide who gets cited.",
        "For a small business, the same local and service-page work feeds both search results and AI answers.",
    ],
    "takeaway_links": {"For a small business": "/blog/seo-for-small-business/"},
    "cover": ["SEO        alive", "AI answers  built on the index", "crawl      ok   index   ok", "cited      answer-first pages", "measure    answers + rankings"],
    "top": bars("People are still learning SEO: US monthly searches", [
        ("seo", 74000, "74,000", "seo: 74,000 a month"),
        ("what is seo", 27100, "27,100", "what is seo: 27,100 a month"),
        ("local seo", 8100, "8,100", "local seo: 8,100 a month"),
        ("ai seo", 6600, "6,600", "ai seo: 6,600 a month"),
        ("generative engine optimization", 4400, "4,400", "generative engine optimization: 4,400 a month"),
        ("is seo dead", 590, "590", "is seo dead: 590 a month"),
    ], KE_NOTE, maxv=80000),
    "after": {
        "What AI search still depends on": foundation("AI answers sit on top of SEO", [
            ("AI answer", "Google AI Overviews and AI Mode, ChatGPT search, Perplexity"),
            ("Sources it can trust", "Your pages, reviews, directories, comparison articles"),
            ("Pages it can read", "Server-rendered text, structured data, answer-first sections"),
            ("Pages it can reach", "Crawler access, indexing, canonical URLs, sitemaps"),
        ], "Each layer depends on the one beneath it; the bottom two are classic technical SEO."),
        "What AI search really changes": stack("What matters more, and less, in AI search", [
            ("Matters more", [("Direct answers under question headings", "Quotable sections for each sub-question"), ("Consistent entity facts", "One name, category and location everywhere"), ("Third-party mentions and reviews", "The sources answers lean on"), ("Measuring the answers", "Dated captures on a fixed question set")]),
            ("Matters less", [("Thin pages for one keyword", "Near-duplicates lose to one clear page"), ("Content that needs JavaScript", "Invisible to crawlers that read raw HTML"), ("Rankings as the only metric", "A rank says nothing about what the answer says")]),
        ], "How the priorities shift when the answer comes before the click."),
    },
    "deep": panel("SEO, then and now", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Question</th><th scope="col">Classic SEO</th><th scope="col">SEO with AI search</th></tr></thead>
            <tbody>
              <tr><td>Where you win</td><td>A position in ten blue links</td><td>A link, quote or mention inside the answer, plus the links</td></tr>
              <tr><td>Unit of content</td><td>A page per keyword</td><td>A section per buyer question</td></tr>
              <tr><td>Off-site work</td><td>Links</td><td>Links, mentions, reviews and accurate listings</td></tr>
              <tr><td>Crawlers</td><td>Googlebot and Bingbot</td><td>Plus OAI-SearchBot, PerplexityBot and others</td></tr>
              <tr><td>Measurement</td><td>Rankings, clicks, conversions</td><td>Plus dated answers on a fixed question set</td></tr>
            </tbody></table></div>''') + panel("Where to spend in the next 90 days", '''<ol>
            <li><strong>Days 1–15.</strong> Check crawler access for Googlebot, OAI-SearchBot and PerplexityBot, fix indexing gaps and write your ten buyer questions.</li>
            <li><strong>Days 16–45.</strong> Rewrite your top service or product pages answer-first, and publish Organization, Service or Product markup that matches.</li>
            <li><strong>Days 46–75.</strong> Make your name, category and location identical across your site, Google Business Profile and the directories that rank for your category.</li>
            <li><strong>Days 76–90.</strong> Re-run the ten questions, compare with day one, and pick the next three pages and two outside sources to work on.</li>
          </ol>'''),
    "before_faq": mistakes([
        ("Stopping SEO because of AI.", "AI answers are built from the same index; dropping SEO drops you from both."),
        ("Blocking every AI crawler by default.", "Blocking search crawlers keeps you out of the answers that cite pages."),
        ("Publishing more, thinner pages.", "One clear page per real question beats ten near-duplicates."),
        ("Measuring rankings only.", "Add a monthly check of what the answers say about you."),
    ]),
    "related": ["geo-vs-aeo-vs-seo", "how-to-appear-in-google-ai-overviews", "generative-engine-optimization-services"],
}

# ---------------------------------------------------------------- post 3: AI-generated content
P3_FAQ = [
    ("What is AI-generated content?", "AI-generated content is text, images, audio or video produced fully or partly by a generative AI model, such as a large language model writing an article or product description. In practice most published content sits on a range from AI-assisted to fully automated."),
    ("Does Google penalize AI content?", "Not for being AI-generated. Google’s 2023 guidance says it rewards high-quality content however it is produced. Using automation, including AI, mainly to manipulate rankings violates its spam policies, and the scaled content abuse policy covers mass-produced pages with little value whether people or AI made them."),
    ("Is AI-generated content good for SEO?", "It can be, when a person with real knowledge directs it, checks it and adds what only they know: data, examples, experience and a clear point of view. Unedited AI text that repeats what already ranks adds little, and it is the kind of content Google’s systems and raters are told to rate low."),
    ("Can Google detect AI content?", "Google’s stated focus is the quality and purpose of the content, not the tool used to write it. Whether or not a page is identified as AI-written, pages produced at scale with little originality fall under the same spam and quality rules."),
    ("Should I disclose that content used AI?", "Google suggests explaining how content was made where readers would reasonably expect it, for example when automation produced a significant part of it. Merchant Center goes further: AI-generated product titles and descriptions must be labeled as such."),
]

P3 = {
    "slug": "ai-generated-content-seo",
    "published": "2026-12-11",
    "title": "AI-Generated Content and SEO: What Google Allows | Suede",
    "description": "Does Google penalize AI-generated content? What its guidance, spam policies and rater guidelines say, and how to write AI content that ranks and is cited.",
    "h1": "AI-generated content and SEO: what Google allows, and what gets cited",
    "eyebrow": "Content and AI",
    "card": "What Google’s guidance, spam policies and rater guidelines say about AI content, and a workflow for AI-assisted pages that rank.",
    "keywords": "AI-generated content, does Google penalize AI content, is AI-generated content good for SEO, what is AI-generated content, scaled content abuse, Google AI content policy, can Google detect AI content, E-E-A-T, Suede SEO",
    "lede": "Google does not penalize AI-generated content for being AI-generated. Its guidance rewards helpful, original content however it is produced, and its spam policies target content made mainly to manipulate rankings, including pages mass-produced with AI. The pages that rank and <a href=\"/blog/how-to-get-cited-by-chatgpt-and-perplexity/\">get cited by AI answers</a> add something the model couldn’t: first-hand experience, original data and a named expert who checked the facts.",
    "body": f"""
        <article class="panel">
          <h2>What Google says about AI-generated content</h2>
          <p>Google’s position has stayed the same since February 2023, when it published {a(GOOGLE_AI_CONTENT, "its guidance on AI-generated content")}. It rewards high-quality content however it is produced. Appropriate use of AI or automation is not against its guidelines. Using automation, including AI, to generate content mainly to manipulate search rankings is a violation of its spam policies.</p>
          <p>Google’s current {a(GOOGLE_GENAI_GUIDE, "guidance on using generative AI content")} adds practical advice: check the accuracy of AI-written facts, give readers context on how the content was made where they would expect it, and hold AI-assisted pages to the same helpfulness standard as any other.</p>
        </article>
        <article class="panel">
          <h2>Scaled content abuse and the rater guidelines</h2>
          <p>In March 2024 Google added {a(GOOGLE_SPAM, "scaled content abuse")} to its spam policies: generating many pages mainly to manipulate rankings rather than help people. The policy is about the method and purpose, not the tool. It applies whether the pages come from AI, other automation or people. Google said that update, together with its core update, would cut low-quality, unoriginal content in results by 40%.</p>
          <p>The Search Quality Rater Guidelines say the same in rater terms. Since January 2025 they tell raters to give the Lowest rating when the main content is copied, paraphrased, auto-generated or AI-generated with little effort, originality or added value. Raters don’t change rankings directly, but their ratings show what Google’s systems are built to reward.</p>
        </article>
        <article class="panel">
          <h2>What AI answers cite</h2>
          <p>AI assistants have a further reason to skip generic AI text: they can already write it themselves. A page gets quoted when it holds something the model can’t produce on its own:</p>
          <ul>
            <li><strong>Original data.</strong> Counts, prices, test results and dated measurements. Suede’s {a(INDEX, "AI Crawler Access Index")}, for example, publishes dated counts from the top 1,000 domains that no model could invent.</li>
            <li><strong>First-hand experience.</strong> “We tested this on 40 client sites” beats “experts recommend”.</li>
            <li><strong>A named, accountable author</strong> with a profile that search engines can connect to the topic.</li>
            <li><strong>Clear answers</strong> under question headings, in the format described in {a("/blog/how-to-write-answer-first-content/", "how to write answer-first content", False)}.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>A workflow for AI-assisted pages that rank</h2>
          <ol>
            <li><strong>Start from a real question</strong> a buyer asks, not a keyword list alone.</li>
            <li><strong>Bring the inputs only you have:</strong> your data, cases, prices, photos and opinions.</li>
            <li><strong>Draft with AI</strong> from those inputs, and keep the structure answer-first.</li>
            <li><strong>Fact-check every claim, number and name.</strong> Link primary sources.</li>
            <li><strong>Edit for voice and cut filler.</strong> Remove anything that would be true of any company.</li>
            <li><strong>Sign it.</strong> Name the author, link their profile, and add Article markup with that author.</li>
            <li><strong>Publish less, update more.</strong> Refresh pages when the facts change, and keep dates honest.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>E-E-A-T for AI-assisted content</h2>
          <p>Google’s rater guidelines judge Experience, Expertise, Authoritativeness and Trust, and Trust counts most. AI can help with drafting, structure and editing. The experience and expertise have to come from people, and the page has to show it: who wrote it, what they did, and where the numbers come from. On this blog every post names its author, cites its sources and dates its figures for that reason.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO builds citable pages from your own data and expertise, ships them with matching markup, and measures whether Google, ChatGPT and Perplexity quote them. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("AI-generated content questions", P3_FAQ)}""",
    "faq": P3_FAQ,
    "howto": [
        ("Start from a real question", "Choose a question a buyer asks before they decide."),
        ("Bring the inputs only you have", "Collect your data, cases, prices, photos and opinions."),
        ("Draft with AI", "Draft from those inputs, keeping the answer first."),
        ("Fact-check every claim", "Verify each claim, number and name, and link primary sources."),
        ("Edit for voice and cut filler", "Remove anything that would be true of any company."),
        ("Sign it", "Name the author, link their profile and add Article markup."),
        ("Publish less, update more", "Refresh pages when facts change and keep dates honest."),
    ],
}

P3_X = {
    "takeaways": [
        "Google rewards helpful content however it is made; AI used mainly to manipulate rankings breaks its spam policies.",
        "The scaled content abuse policy (March 2024) covers mass-produced pages from AI, automation or people.",
        "Rater guidelines rate low-effort AI or auto-generated main content Lowest.",
        "Pages get cited for what a model can’t write itself: original data, experience and a named expert.",
    ],
    "cover": ["2023  quality, however made", "2024  scaled content abuse", "2025  low effort = Lowest", "cite  data · experience · author", "draft AI   check  human"],
    "top": timeline("Google and AI-generated content, in four steps", [
        ("February 2023: guidance published", "Google rewards high-quality content however it is produced; AI is allowed.", "automation is used mainly to manipulate rankings"),
        ("March 2024: scaled content abuse", "A named spam policy for mass-produced, low-value pages, by any method.", "many pages are generated with little or no added value"),
        ("January 2025: rater guidelines", "Raters give the Lowest rating to low-effort, unoriginal auto- or AI-generated main content.", "the page adds nothing beyond what it copies or paraphrases"),
        ("Today: AI answers", "Assistants quote pages with original data, experience and clear answers.", "the page says what the model could write itself"),
    ], "Sources: Google Search Central blog (2023), Google spam policies (2024), Search Quality Rater Guidelines (2025).", fail_label="Fails when"),
    "after": {
        "What AI answers cite": bars("What people ask about AI content and SEO", [
            ("ai generated content", 1300, "1,300", "ai generated content: 1,300 a month, competition 0.10"),
            ("what is ai generated content", 170, "170", "what is ai generated content: 170 a month, competition 0.08"),
            ("does google penalize ai content", 90, "90", "does google penalize ai content: 90 a month, competition 0.09"),
            ("is ai generated content good for seo", 90, "90", "is ai generated content good for seo: 90 a month, competition 0.01"),
            ("scaled content abuse", 90, "90", "scaled content abuse: 90 a month, competition 0.01"),
            ("is ai content bad for seo", 70, "70", "is ai content bad for seo: 70 a month, competition 0.01"),
        ], KE_NOTE, maxv=1400),
        "A workflow for AI-assisted pages that rank": flow("Who does what on an AI-assisted page", [
            ("Person", "Inputs", "Data, cases, prices and opinions only you have."),
            ("AI", "Draft", "Structure and first draft from those inputs."),
            ("Person", "Check and sign", "Fact-check, edit for voice, name the author."),
        ], "The model drafts; the expert supplies the substance and takes responsibility.", loop="Update the page when the facts change."),
    },
    "deep": panel("AI-assisted vs mass-produced: how to tell", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Signal</th><th scope="col">AI-assisted, helpful</th><th scope="col">Scaled, low value</th></tr></thead>
            <tbody>
              <tr><td>Why the page exists</td><td>A real question buyers ask</td><td>A keyword variant to capture traffic</td></tr>
              <tr><td>What it adds</td><td>Original data, cases or experience</td><td>A rewrite of what already ranks</td></tr>
              <tr><td>Who stands behind it</td><td>A named author with a profile</td><td>No author, or a made-up one</td></tr>
              <tr><td>Facts</td><td>Checked and sourced</td><td>Unchecked, sometimes invented</td></tr>
              <tr><td>Volume</td><td>As many pages as there are real questions</td><td>Hundreds of near-duplicates at once</td></tr>
            </tbody></table></div>''') + panel("AI content in product data and images", '''<p>Shopping data has stricter rules than articles. Google Merchant Center requires AI-generated product titles and descriptions to be submitted separately and labeled as AI-generated, and AI-generated images to carry IPTC metadata marking them as made by a trained algorithm. If you generate product copy or images at scale, label them in your feed, check every spec and price against the real product, and keep the details in step with the product page. <a href="/blog/chatgpt-shopping/">ChatGPT shopping</a> covers the catalog side.</p>'''),
    "before_faq": mistakes([
        ("Publishing unedited drafts.", "Unchecked AI text repeats errors and adds nothing a model couldn’t write."),
        ("Spinning one page into fifty city pages.", "Near-duplicates at scale are what the scaled content abuse policy targets."),
        ("Inventing authors or credentials.", "Trust is the heaviest part of E-E-A-T; fake bylines destroy it."),
        ("Relying on AI-detector scores.", "Google judges quality and purpose; fix the substance, not the detector score."),
    ]),
    "related": ["how-to-write-answer-first-content", "entity-seo-for-small-businesses", "is-seo-dead"],
}

NEW_POSTS4 = [P1, P2, P3]
NEW_EXTRAS4 = {P1["slug"]: P1_X, P2["slug"]: P2_X, P3["slug"]: P3_X}
