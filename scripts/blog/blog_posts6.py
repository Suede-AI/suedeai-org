"""Round 7: small business SEO, Google Search Console and on-page SEO, chosen from Keywords Everywhere data (December 11, 2026)."""
from blog_posts import a, ASSESSMENT, BOOK
from blog_extras import panel, mistakes
from viz import *
from blog_posts3 import faq_section, KE_NOTE, GSC_GENAI, BING_AI

DO_I_NEED = "https://developers.google.com/search/docs/fundamentals/do-i-need-seo"
STARTER = "https://developers.google.com/search/docs/fundamentals/seo-starter-guide"
TITLE_LINKS = "https://developers.google.com/search/docs/appearance/title-link"
SNIPPETS = "https://developers.google.com/search/docs/appearance/snippet"
META_TAGS = "https://developers.google.com/search/docs/crawling-indexing/special-tags"
LINK_BP = "https://developers.google.com/search/docs/crawling-indexing/links-crawlable"
CWV = "https://web.dev/articles/defining-core-web-vitals-thresholds"
GBP_RANK = "https://support.google.com/business/answer/7091"
GSC = "https://search.google.com/search-console"
PAGE_INDEXING = "https://support.google.com/webmasters/answer/7440203"
URL_INSPECT = "https://support.google.com/webmasters/answer/9012289"
BING_WMT = "https://www.bing.com/webmasters"
BING_IMPORT = "https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools"
MANIFEST = "https://themanifest.com/"

# ---------------------------------------------------------------- post 1: SEO for small business
P1_FAQ = [
    ("How do I do SEO for a small business?", "Start with what buyers search for, then fix the basics in this order: a verified Google Business Profile, a fast and crawlable website, one clear page per service and location, consistent listings, steady reviews, and useful answers to the questions customers ask. Measure in Search Console and check what AI answers say about you each month."),
    ("How long does SEO take for a small business?", "Google’s own guidance says it typically takes four months to a year from when you start making changes until you see the benefits. Local profile fixes and technical repairs often show sooner; new content and reputation take longer."),
    ("Can I do small business SEO myself?", "Yes, much of it. Claiming and completing your Business Profile, asking for reviews, writing clear service pages and setting up Search Console need time more than skill. Technical fixes, markup and outside mentions are where an experienced partner saves the most time."),
    ("How much does small business SEO cost?", "It depends on scope: a one-off audit and fix list, a monthly retainer, or an engagement that includes content and digital PR. Ask any provider for a dated baseline, a written plan and monthly reporting on the same measures, whatever the price."),
    ("Does SEO help a small business get recommended by AI?", "Yes. ChatGPT, Perplexity and Google’s AI features draw on the same sources SEO improves: your website, your Business Profile, reviews and directories. A business with complete, consistent facts and helpful pages is easier for AI answers to name."),
]

P1 = {
    "slug": "seo-for-small-business",
    "published": "2026-12-11",
    "title": "SEO for Small Business: A Plan for Google and AI | Suede",
    "description": "SEO for small business in 2026: what to fix first, local and AI search, a 90-day plan, and how to choose small business SEO services.",
    "h1": "SEO for small business: a practical plan for Google and AI answers",
    "eyebrow": "Small business SEO",
    "card": "What to fix first, how local and AI search change the plan, a 90-day schedule, and what to ask before you hire small business SEO services.",
    "keywords": "SEO for small business, small business SEO, small business SEO services, local business SEO, SEO tips, how to do SEO, affordable SEO services for small business, Suede SEO",
    "lede": "SEO for a small business means getting found by the people already searching for what you sell, in your area, in Google and in the AI answers that now summarize the options. You don’t need a big budget. You need the basics in the right order: a complete Business Profile, a website search engines can read, one clear page per service, consistent listings, steady reviews and honest measurement.",
    "body": f"""
        <article class="panel">
          <h2>What SEO means for a small business</h2>
          <p>Search engine optimization is the work of making your business easy to find, understand and trust for the searches that bring customers. For a small business, three kinds of search matter most:</p>
          <ul>
            <li><strong>Local searches</strong> such as “electrician near me” or “bakery in Jupiter”, answered with a map and a list of businesses.</li>
            <li><strong>Service and problem searches</strong> such as “how much does a roof repair cost”, answered with web pages and, more and more, an AI summary.</li>
            <li><strong>Your name</strong>, when people who heard about you check you out before they call.</li>
          </ul>
          <p>Win those three and you have most of the value. National head terms can wait.</p>
        </article>
        <article class="panel">
          <h2>What to fix first</h2>
          <p>Small businesses rarely have time for everything, so order matters. Work from the bottom up:</p>
          <ol>
            <li><strong>Google Business Profile.</strong> Verified, the right primary category, every field complete. For local searches it is often the first thing a buyer sees. See {a("/blog/local-seo-google-business-profile/", "local SEO and Google Business Profile", False)}.</li>
            <li><strong>A website search engines can read.</strong> Indexable, fast on phones, secure, with one page per service. See the {a("/blog/technical-seo-for-ai-search/", "technical SEO checklist", False)}.</li>
            <li><strong>Search Console.</strong> Set it up on day one so you can see what Google indexes and what people search. See {a("/blog/google-search-console-guide/", "how to use Google Search Console", False)}.</li>
            <li><strong>Clear service and location pages,</strong> each answering what buyers ask. See the {a("/blog/on-page-seo-checklist/", "on-page SEO checklist", False)}.</li>
            <li><strong>Consistent listings and steady reviews,</strong> the reputation signals that support everything above.</li>
            <li><strong>Helpful content and outside mentions</strong> once the basics are solid.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>Small business SEO in the age of AI answers</h2>
          <p>Buyers now ask ChatGPT, Perplexity and Google’s AI Mode for recommendations, and those answers lean on the same sources SEO improves: your website, your Business Profile, review platforms and directories. This shows up in Suede’s own numbers: across iOS and Android, ChatGPT drove 47% of all our app downloads.</p>
          <p>For a small business, that means two extra checks. Make sure AI crawlers can read your site (see {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)}), and ask the assistants about your category each month to see whether you are named. {a("/blog/how-to-measure-ai-visibility/", "How to measure AI visibility", False)} shows a simple routine.</p>
        </article>
        <article class="panel">
          <h2>A 90-day small business SEO plan</h2>
          <ul>
            <li><strong>Days 1 to 30: foundations.</strong> Verify and complete the Business Profile. Set up Google Search Console and Bing Webmaster Tools and submit your sitemap. Fix indexing errors, slow pages and broken links. Write down your name, address, phone and services exactly as they should appear everywhere.</li>
            <li><strong>Days 31 to 60: pages and listings.</strong> Give each service and real location its own page with prices or price ranges, photos, reviews and a clear next step. Correct your top directory listings. Start asking every customer for a review.</li>
            <li><strong>Days 61 to 90: answers and reputation.</strong> Publish answers to the ten questions customers ask most. Pitch one local or trade publication. Run your first monthly check of Search Console and of what AI answers say about your category.</li>
          </ul>
          <p>Google’s own {a(DO_I_NEED, "advice on hiring an SEO")} says results typically take four months to a year from when changes begin, so judge the plan on the trend across that window, not the first month.</p>
        </article>
        <article class="panel">
          <h2>SEO tips that cost nothing but time</h2>
          <ul>
            <li>Use the words customers use. Your reviews and sales calls tell you what they are.</li>
            <li>Put prices or price ranges on service pages. Buyers and AI answers both look for them.</li>
            <li>Answer the question in the first two sentences of every page, then add detail.</li>
            <li>Add real photos of your work, team and premises.</li>
            <li>Reply to every review, good and bad, with specifics.</li>
            <li>Link related pages together with descriptive words, not “click here”.</li>
            <li>Keep hours current, especially on holidays.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>How to choose small business SEO services</h2>
          <p>If you hire help, Google’s {a(DO_I_NEED, "guide to hiring an SEO")} suggests asking for examples of past work, how they measure success and what changes they would make to your site. Add four questions of your own:</p>
          <ol>
            <li>Will you give me a dated baseline before work starts?</li>
            <li>Which fixes will you ship into my site, and which will you only recommend?</li>
            <li>Do you cover Google Business Profile, listings and reviews, or only the website?</li>
            <li>Do you report on AI answers as well as rankings and traffic?</li>
          </ol>
          <p>Be wary of anyone who offers guaranteed #1 rankings, won’t say what they will change, or wants control of your Business Profile or domain.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO runs SEO, GEO and AEO for small businesses as one engagement: Business Profile, website fixes, pages, listings, reviews and the outside mentions that get you named in AI answers. Suede is ranked #1 among Palm Beach County companies in {a(MANIFEST, "The Manifest’s")} AI Deployment directory (October 31, 2026). {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("Small business SEO questions", P1_FAQ)}""",
    "faq": P1_FAQ,
    "howto": [
        ("Complete the Business Profile", "Verify your Google Business Profile, pick the right primary category and fill in every field."),
        ("Set up Search Console", "Verify your site in Google Search Console and Bing Webmaster Tools and submit your sitemap."),
        ("Fix the technical basics", "Resolve indexing errors, slow pages and broken links."),
        ("Build service and location pages", "Give each service and real location its own page with prices, photos, reviews and a next step."),
        ("Make listings consistent", "Correct your name, address and phone number on the directories that matter."),
        ("Earn reviews steadily", "Ask every customer for a review and reply to each one."),
        ("Answer customer questions", "Publish clear answers to the questions customers ask most."),
        ("Measure monthly", "Check Search Console and what AI answers say about your category every month."),
    ],
}

P1_X = {
    "takeaways": [
        "Win local searches, service searches and searches for your name before chasing national terms.",
        "Fix in order: Business Profile, a readable website, Search Console, service pages, listings and reviews.",
        "AI answers use the same sources: across iOS and Android, ChatGPT drove 47% of Suede’s app downloads.",
        "Google says SEO typically takes four months to a year to show its benefits; judge the trend.",
    ],
    "cover": ["profile   verified", "site      fast · indexable", "pages     one per service", "listings  same NAP", "reviews   every customer"],
    "top": bars("What small business owners search for", [
        ("seo for small business", 2900, "2,900", "seo for small business: 2,900 a month, competition 0.15"),
        ("small business seo services", 2900, "2,900", "small business seo services: 2,900 a month, competition 0.12"),
        ("local business seo", 1300, "1,300", "local business seo: 1,300 a month, competition 0.06"),
        ("how to do seo", 1300, "1,300", "how to do seo: 1,300 a month, competition 0.29"),
        ("local seo for small businesses", 1000, "1,000", "local seo for small businesses: 1,000 a month, competition 0.07"),
        ("affordable seo services for small business", 390, "390", "affordable seo services for small business: 390 a month, competition 0.14"),
    ], KE_NOTE + " Advertisers bid $7.20 to $10.50 a click on the small business service terms.", maxv=3000),
    "after": {
        "What to fix first": foundation("Small business SEO, built from the base up", [
            ("Content and mentions", "Helpful answers, local press, trade directories"),
            ("Reviews and listings", "Steady reviews, the same name, address and phone everywhere"),
            ("Service and location pages", "One clear page per service and real location"),
            ("Search Console", "See what Google indexes and what people search"),
            ("A readable website", "Indexable, fast on phones, secure"),
            ("Google Business Profile", "Verified, right category, every field complete"),
        ], "Work from the bottom: each layer depends on the ones below it."),
        "A 90-day small business SEO plan": flow("The first 90 days", [
            ("Days 1–30", "Foundations", "Business Profile, Search Console, technical fixes, a fact sheet."),
            ("Days 31–60", "Pages and listings", "Service and location pages, directory fixes, review requests."),
            ("Days 61–90", "Answers and reputation", "Customer questions answered, one pitch, the first monthly check."),
        ], "A plan a small team can run alongside the day job.", loop="Repeat the monthly check and judge the trend over four to twelve months."),
    },
    "deep": panel("What to put on a service page", '''<ul>
            <li><strong>A plain heading</strong> naming the service and the area: “Water heater repair in Jupiter, FL”.</li>
            <li><strong>A two-sentence answer</strong> up top: what you do, for whom, how fast and roughly what it costs.</li>
            <li><strong>Prices or price ranges</strong>, and what changes them.</li>
            <li><strong>Proof:</strong> photos of real jobs, two or three reviews that mention this service, licenses and insurance.</li>
            <li><strong>Common questions</strong> answered on the page.</li>
            <li><strong>One clear next step:</strong> call, book or request a quote.</li>
            <li><strong>Markup</strong> for the business and the service that matches the visible page.</li>
          </ul>''') + panel("Do it yourself or hire help?", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Task</th><th scope="col">Do it yourself</th><th scope="col">Worth hiring for</th></tr></thead>
            <tbody>
              <tr><td>Business Profile</td><td>Claim, complete, post, reply to reviews</td><td>Suspensions, duplicates, multi-location setups</td></tr>
              <tr><td>Website</td><td>Hours, prices, photos, plain service pages</td><td>Speed, indexing, migrations, markup</td></tr>
              <tr><td>Listings</td><td>Your top five directories</td><td>Cleaning up dozens of old citations</td></tr>
              <tr><td>Content</td><td>Answers to the questions you hear daily</td><td>Research, structure and a publishing plan</td></tr>
              <tr><td>Mentions</td><td>Local groups, suppliers, chambers</td><td>Press and industry coverage</td></tr>
              <tr><td>Measurement</td><td>Search Console each month</td><td>AI answer tracking and reporting</td></tr>
            </tbody></table></div>'''),
    "before_faq": mistakes([
        ("Chasing national keywords first.", "Local, service and brand searches bring customers sooner."),
        ("One page for every service.", "Separate pages let each one answer its own searches."),
        ("Hiding prices.", "Ranges help buyers decide and give AI answers something to quote."),
        ("Judging SEO after a month.", "Google says four months to a year; watch the trend."),
    ]),
    "related": ["local-seo-google-business-profile", "on-page-seo-checklist", "google-search-console-guide"],
}

# ---------------------------------------------------------------- post 2: Google Search Console
P2_FAQ = [
    ("What is Google Search Console?", "Google Search Console is Google’s free tool for site owners. It shows how Google crawls and indexes your site, which searches show your pages, how often people click, and any problems Google finds, from indexing errors to manual actions."),
    ("How do I set up Google Search Console?", "Sign in with a Google account, add a property and verify that you own the site. A Domain property is verified with a DNS record and covers every subdomain and protocol; a URL-prefix property covers one address and offers more verification methods. Then submit your sitemap."),
    ("How do I get Google to index a page?", "Make sure the page is linked from your site and listed in your sitemap, then inspect it with the URL Inspection tool and click Request indexing. Each property has a daily limit on these requests, so use sitemaps for many pages at once."),
    ("What does “Crawled – currently not indexed” mean?", "Google fetched the page but chose not to add it to the index for now. Check that it isn’t a near-duplicate, that it says something other pages don’t, and that it is linked from relevant pages. “Discovered – currently not indexed” means Google knows the URL but hasn’t crawled it yet."),
    ("Does Search Console show AI Overviews traffic?", "Yes. Clicks and impressions from AI Overviews and AI Mode are counted in the Performance report, and since June 2026 Search Console also has a generative AI report with dedicated views of those features. Bing Webmaster Tools has an AI Performance report for Copilot citations."),
]

P2 = {
    "slug": "google-search-console-guide",
    "published": "2026-12-11",
    "title": "Google Search Console: A Guide for SEO and AI | Suede",
    "description": "How to use Google Search Console: setup, sitemaps, URL Inspection, the Page indexing and Performance reports, AI reports, and Bing Webmaster Tools.",
    "h1": "How to use Google Search Console for SEO and AI search",
    "eyebrow": "Google Search Console",
    "card": "Set up Search Console, submit sitemaps, fix indexing with URL Inspection, read the Performance and AI reports, and add Bing Webmaster Tools.",
    "keywords": "Google Search Console, how to use Google Search Console, Search Console, Bing Webmaster Tools, URL Inspection tool, Page indexing report, submit sitemap to Google, request indexing, Suede SEO",
    "lede": "Google Search Console is Google’s free tool that shows how your site appears in Search: which pages are indexed, which searches show them, how often people click, and what is broken. Set it up on day one, submit your sitemap, use URL Inspection for single pages, read the Page indexing and Performance reports monthly, and add Bing Webmaster Tools for Bing and Copilot.",
    "body": f"""
        <article class="panel">
          <h2>What Google Search Console does</h2>
          <p>{a(GSC, "Search Console")} is the only place Google reports directly on your site. It answers four questions:</p>
          <ul>
            <li><strong>Can Google find and index my pages?</strong> Sitemaps, Page indexing and URL Inspection.</li>
            <li><strong>Which searches show my site?</strong> The Performance report: clicks, impressions, click-through rate and average position, by query, page, country and device.</li>
            <li><strong>Is anything wrong?</strong> Core Web Vitals, HTTPS, manual actions and security issues.</li>
            <li><strong>Who links to me?</strong> The Links report.</li>
          </ul>
          <p>It is free, and it is the first thing to set up on any new site.</p>
        </article>
        <article class="panel">
          <h2>How to set up Search Console</h2>
          <ol>
            <li><strong>Add a property.</strong> Choose a <em>Domain</em> property if you can edit DNS: it covers every subdomain and both http and https. Choose a <em>URL-prefix</em> property to cover one exact address, such as <code>https://www.example.com/</code>.</li>
            <li><strong>Verify ownership.</strong> Domain properties use a DNS TXT record. URL-prefix properties can also use an HTML file, a meta tag, Google Analytics or Google Tag Manager.</li>
            <li><strong>Add the people who need access</strong> under Settings, with the lowest permission that does the job.</li>
            <li><strong>Submit your sitemap</strong> in the Sitemaps report, for example <code>sitemap.xml</code>.</li>
            <li><strong>Wait for data.</strong> Reports fill in over the following days; the Performance report keeps 16 months.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>Sitemaps and URL Inspection</h2>
          <p>A sitemap lists the pages you want indexed and when each last changed. Submit it once; Google re-reads it on its own, and the Sitemaps report shows when it was last read and how many URLs it found.</p>
          <p>The {a(URL_INSPECT, "URL Inspection tool")} checks one page at a time. It tells you whether the URL is on Google, which canonical Google chose, whether crawling was allowed and when the page was last crawled. <em>Test live URL</em> checks the page as it is now, and <em>Request indexing</em> asks Google to crawl it. Each property has a daily limit on inspection requests, so request indexing for your most important new or changed pages and let the sitemap cover the rest.</p>
        </article>
        <article class="panel">
          <h2>The Page indexing report</h2>
          <p>The {a(PAGE_INDEXING, "Page indexing report")} splits your known URLs into indexed and not indexed, with a reason for each group. Not every “not indexed” URL is a problem: redirects, alternate pages with the right canonical and pages you excluded with <code>noindex</code> belong there. The ones to act on are the pages you want in Search.</p>
        </article>
        <article class="panel">
          <h2>The Performance report</h2>
          <p>The Performance report shows clicks, impressions, average click-through rate and average position. Use it to:</p>
          <ul>
            <li><strong>Find near-misses:</strong> queries where you average positions 5 to 15 with good impressions. Improving those pages moves traffic fastest.</li>
            <li><strong>Spot pages losing clicks:</strong> compare the last three months with the three before. Check impressions and position before you rewrite: in a {a("/blog/zero-click-search/", "zero-click search", False)}, clicks can fall while rankings hold.</li>
            <li><strong>Learn the words buyers use</strong> and put them in headings and answers.</li>
            <li><strong>Track your brand:</strong> filter queries containing your name.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Search Console for AI search</h2>
          <p>Clicks and impressions from AI Overviews and AI Mode are counted in the Performance report under Web search. In June 2026 Google added a {a(GSC_GENAI, "generative AI performance report")} with dedicated views of those features, starting from May 18, 2026 data. Use it alongside {a("/blog/how-to-appear-in-google-ai-overviews/", "how to appear in Google AI Overviews", False)} to see whether your changes earn AI visibility.</p>
        </article>
        <article class="panel">
          <h2>Add Bing Webmaster Tools</h2>
          <p>{a(BING_WMT, "Bing Webmaster Tools")} does the same job for Bing, which also supplies results to Microsoft Copilot. The quickest setup is to {a(BING_IMPORT, "import your verified sites from Search Console")}, which brings their sitemaps with them. Bing adds an {a(BING_AI, "AI Performance report")} for citations in Copilot and Bing’s AI answers (public preview since February 2026), and supports IndexNow, which notifies Bing and other engines the moment you publish or change a page.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO sets up Search Console and Bing Webmaster Tools, fixes what the indexing reports flag, and reports monthly on clicks, impressions and AI answers for the same buyer questions. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("Google Search Console questions", P2_FAQ)}""",
    "faq": P2_FAQ,
    "howto": [
        ("Add a property", "Add a Domain property, or a URL-prefix property for one exact address."),
        ("Verify ownership", "Verify with a DNS TXT record, or an HTML file, meta tag, Analytics or Tag Manager for URL-prefix properties."),
        ("Add users", "Give each person the lowest permission that does the job."),
        ("Submit your sitemap", "Submit sitemap.xml in the Sitemaps report."),
        ("Inspect key pages", "Use URL Inspection on your most important pages and request indexing where needed."),
        ("Review the reports monthly", "Check Page indexing, Performance, the generative AI report and Core Web Vitals each month."),
        ("Add Bing Webmaster Tools", "Import your sites from Search Console and turn on IndexNow."),
    ],
}

P2_X = {
    "takeaways": [
        "Search Console is Google’s free report on how your site is crawled, indexed and shown in Search.",
        "Use a Domain property where you can, submit your sitemap, and keep Request indexing for key pages.",
        "Not every “not indexed” URL is a problem; act on the pages you want in Search.",
        "AI Overviews and AI Mode count in the Performance report; the generative AI report adds dedicated views.",
    ],
    "cover": ["sitemap   submitted", "inspect   URL is on Google", "indexing  why not indexed", "queries   clicks · position", "bing      import · IndexNow"],
    "top": bars("How often people search for webmaster tools", [
        ("google search console", 450000, "450,000", "google search console: 450,000 a month, competition 0.03"),
        ("search console", 90500, "90,500", "search console: 90,500 a month, competition 0.04"),
        ("bing webmaster tools", 22200, "22,200", "bing webmaster tools: 22,200 a month, competition 0.04"),
        ("sitemap", 12100, "12,100", "sitemap: 12,100 a month, competition 0.05"),
    ], KE_NOTE, maxv=460000),
    "after": {
        "How to set up Search Console": decision("Domain or URL-prefix property?", [
            ("Can you add a DNS record for the domain?", "Use a Domain property: it covers every subdomain and both http and https.", "Use a URL-prefix property and verify with an HTML file or meta tag."),
            ("Do you need data for one section only, such as /blog/?", "Add a URL-prefix property for that path as well.", "One Domain property is enough."),
            ("Does an agency or developer need access?", "Add them as a user with restricted permission.", "Keep the owner list short."),
        ], "You can have both types for the same site; they report on the URLs each one covers."),
        "Sitemaps and URL Inspection": flow("How a page gets into Google", [
            ("Discover", "Found", "From a link, a sitemap or a request."),
            ("Crawl", "Fetched", "Googlebot downloads and renders the page."),
            ("Index", "Stored", "Google decides to keep it and picks a canonical."),
            ("Serve", "Shown", "It can appear for searches, including AI features."),
        ], "The Page indexing report and URL Inspection show where a page stopped.", loop="Changed a page? Update its lastmod in the sitemap so Google comes back."),
        "The Page indexing report": panel("Common Page indexing reasons and what to do", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Reason</th><th scope="col">What it means</th><th scope="col">What to do</th></tr></thead>
            <tbody>
              <tr><td>Discovered – currently not indexed</td><td>Google knows the URL but hasn’t crawled it yet</td><td>Link it from relevant pages, keep it in the sitemap, be patient</td></tr>
              <tr><td>Crawled – currently not indexed</td><td>Fetched, but not added for now</td><td>Make it distinct and useful; consolidate thin or near-duplicate pages</td></tr>
              <tr><td>Duplicate without user-selected canonical</td><td>Google sees it as a copy and chose another URL</td><td>Add a canonical tag pointing to the version you want</td></tr>
              <tr><td>Excluded by ‘noindex’ tag</td><td>The page asks not to be indexed</td><td>Fine if intended; remove the tag if not</td></tr>
              <tr><td>Page with redirect</td><td>The URL redirects elsewhere</td><td>Usually fine; update internal links to the final URL</td></tr>
              <tr><td>Not found (404)</td><td>The URL returns 404</td><td>Fine for deleted pages; redirect if a replacement exists</td></tr>
              <tr><td>Blocked by robots.txt</td><td>Crawling is disallowed</td><td>Allow it if the page should be in Search</td></tr>
            </tbody></table></div>'''),
    },
    "deep": panel("A monthly Search Console routine", '''<ol>
            <li><strong>Page indexing:</strong> any new “not indexed” reason for pages you want in Search?</li>
            <li><strong>Performance, last 3 months vs previous 3:</strong> which pages and queries gained or lost clicks, and was it position or impressions?</li>
            <li><strong>Near-misses:</strong> queries averaging positions 5 to 15; pick three pages to improve.</li>
            <li><strong>Generative AI report:</strong> impressions in AI Overviews and AI Mode for your key pages.</li>
            <li><strong>Core Web Vitals and HTTPS:</strong> any URLs moved to “Poor” or “Needs improvement”?</li>
            <li><strong>Manual actions and Security issues:</strong> both should read “No issues detected”.</li>
            <li><strong>Bing Webmaster Tools:</strong> the same checks, plus the AI Performance report for Copilot citations.</li>
          </ol>''') + panel("Search Console vs Bing Webmaster Tools", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Task</th><th scope="col">Google Search Console</th><th scope="col">Bing Webmaster Tools</th></tr></thead>
            <tbody>
              <tr><td>Verify a site</td><td>DNS record, HTML file, meta tag, Analytics, Tag Manager</td><td>The same methods, or import from Search Console</td></tr>
              <tr><td>Submit pages</td><td>Sitemaps and Request indexing</td><td>Sitemaps, URL Submission and IndexNow</td></tr>
              <tr><td>Search performance</td><td>Performance report, 16 months</td><td>Search Performance report</td></tr>
              <tr><td>AI reporting</td><td>Generative AI report for AI Overviews and AI Mode</td><td>AI Performance report for Copilot and Bing AI answers</td></tr>
              <tr><td>Problems</td><td>Page indexing, Core Web Vitals, manual actions, security</td><td>Site Scan, crawl errors, recommendations</td></tr>
            </tbody></table></div>'''),
    "before_faq": mistakes([
        ("Requesting indexing for every page.", "There is a daily limit; sitemaps handle bulk discovery."),
        ("Treating every “not indexed” URL as an error.", "Redirects, canonicals and noindex pages belong there."),
        ("Reading clicks without impressions.", "Falling clicks with steady impressions often means the results page changed."),
        ("Skipping Bing.", "Bing supplies Copilot; importing from Search Console takes minutes."),
    ]),
    "related": ["technical-seo-for-ai-search", "how-to-measure-ai-visibility", "seo-for-small-business"],
}

# ---------------------------------------------------------------- post 3: on-page SEO checklist
P3_FAQ = [
    ("What is on-page SEO?", "On-page SEO is everything you change on the page itself to help people and search engines understand it: the title, meta description, headings, text, images, internal links, URL and structured data. It sits beside technical SEO (can the page be crawled and indexed?) and off-page SEO (what other sites say about you)."),
    ("What is off-page SEO?", "Off-page SEO is the reputation work that happens away from your site: links from other websites, mentions in articles and directories, reviews and digital PR. It tells search engines and AI assistants that others vouch for you."),
    ("What is the most important on-page SEO factor?", "The content answering the searcher’s question clearly, with a title that says what the page is. Google’s title links are generated mainly from the title element, and pages that put a direct answer near the top are easier for search results and AI answers to use."),
    ("Does Google use the meta keywords tag?", "No. Google says it doesn’t use the meta keywords tag for indexing or ranking. Write a strong title and meta description instead; Google uses the description for the search snippet in some cases."),
    ("Is on-page SEO different for AI search?", "The basics are the same, with more weight on structure: a direct answer under each question heading, facts and figures with sources, clear authorship and markup that matches the page. Those make a passage easy for an AI answer to quote accurately."),
]

P3 = {
    "slug": "on-page-seo-checklist",
    "published": "2026-12-11",
    "title": "On-Page SEO Checklist for Google and AI Answers | Suede",
    "description": "An on-page SEO checklist for 2026: titles, meta descriptions, headings, content, links, images and schema, plus how off-page SEO differs.",
    "h1": "On-page SEO checklist: 15 checks for Google and AI answers",
    "eyebrow": "On-page SEO",
    "card": "Fifteen on-page checks from title tag to schema, an annotated page, how on-page differs from off-page and technical SEO, and the tools to check them.",
    "keywords": "on-page SEO checklist, on-page SEO, on page SEO checklist, off-page SEO, what is off-page SEO, on-page optimization, on-page SEO tools, title tag, meta description, Suede SEO",
    "lede": "On-page SEO is everything you control on the page itself: the title, meta description, headings, text, images, links, URL and structured data. Get these right and search engines and AI answers can tell what the page is about, which question it answers and why it deserves to be shown. This checklist covers 15 checks, in the order you would review a page.",
    "body": f"""
        <article class="panel">
          <h2>On-page, off-page and technical SEO</h2>
          <ul>
            <li><strong>On-page SEO</strong> is what you write and mark up on the page: title, headings, content, images, links and schema.</li>
            <li><strong>Technical SEO</strong> is whether the page can be crawled, rendered and indexed quickly: status codes, robots rules, sitemaps, speed. See the {a("/blog/technical-seo-for-ai-search/", "technical SEO checklist", False)}.</li>
            <li><strong>Off-page SEO</strong> is your reputation elsewhere: links, mentions, reviews and press. See {a("/blog/digital-pr-for-geo/", "digital PR for GEO", False)}.</li>
          </ul>
          <p>On-page SEO is the part you can fix today, page by page, without anyone else’s help.</p>
        </article>
        <article class="panel">
          <h2>The on-page SEO checklist</h2>
          <ol>
            <li><strong>One search intent per page.</strong> Decide the main question the page answers and who asks it. Two intents usually means two pages.</li>
            <li><strong>Title tag.</strong> Unique, specific, with the main term near the front and your brand at the end; around 60 characters shows in full. Google’s {a(TITLE_LINKS, "title links")} are generated mainly from this element.</li>
            <li><strong>Meta description.</strong> A one- or two-sentence summary with a reason to click, under about 155 characters. Google {a(SNIPPETS, "uses it for the snippet")} when it describes the page well.</li>
            <li><strong>One clear H1</strong> that tells the reader what the page is, close to the title.</li>
            <li><strong>Answer first.</strong> The first two sentences answer the main question. See {a("/blog/how-to-write-answer-first-content/", "how to write answer-first pages", False)}.</li>
            <li><strong>Question headings.</strong> H2s and H3s that match what people ask, each followed by a direct answer.</li>
            <li><strong>Complete, original content</strong> that covers what a searcher needs next, with your own examples and data.</li>
            <li><strong>Facts with sources and dates</strong>, linked to the primary source.</li>
            <li><strong>Named author</strong> with a profile that shows their experience. See {a("/blog/what-is-e-e-a-t/", "what is E-E-A-T?", False)}.</li>
            <li><strong>Descriptive URL</strong>: short, lowercase words separated by hyphens.</li>
            <li><strong>Internal links</strong> to and from related pages, with {a(LINK_BP, "descriptive anchor text")}.</li>
            <li><strong>Images</strong> with descriptive alt text, sensible file names, set dimensions and modern formats.</li>
            <li><strong>Structured data</strong> that matches the visible page. See {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)}.</li>
            <li><strong>Page experience:</strong> readable on a phone, no intrusive pop-ups, and Core Web Vitals in the “good” range.</li>
            <li><strong>Freshness:</strong> a visible updated date when the content really changed, and the same date in the markup and sitemap.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>Title tags and meta descriptions</h2>
          <p>The title is the strongest on-page clue to what a page is about, and it is usually the clickable headline in search results. Write it for the person scanning the results: the topic first, then what makes the page worth choosing, then your brand. Google can rewrite titles that are vague, stuffed or don’t match the page, so keep it accurate.</p>
          <p>The meta description doesn’t affect ranking, but a clear one improves the snippet and the click. Google’s {a(META_TAGS, "meta tag documentation")} confirms that the meta keywords tag isn’t used at all.</p>
        </article>
        <article class="panel">
          <h2>Headings, content and answers</h2>
          <p>Headings are the outline search engines and AI assistants read first. Phrase them the way people ask (“How long does a roof repair take?”) and put a one- or two-sentence answer right below, then the detail. That structure helps a page earn a featured snippet, a place in an AI Overview and a quote in ChatGPT or Perplexity. Google’s {a(STARTER, "SEO Starter Guide")} makes the same point in plainer terms: write for people, organize the page so it is easy to follow, and use the words your readers use.</p>
        </article>
        <article class="panel">
          <h2>Links, images and markup</h2>
          <ul>
            <li><strong>Internal links</strong> tell search engines which pages matter and how they relate. Link new pages from established ones, and use anchor text that says where the link goes.</li>
            <li><strong>Images</strong> need alt text that describes the image for someone who can’t see it. Set width and height so the page doesn’t jump while loading.</li>
            <li><strong>Structured data</strong> (Article, FAQPage, Product, LocalBusiness and others) restates the page’s facts in a form machines read reliably. It must match what visitors see.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>On-page SEO tools</h2>
          <ul>
            <li><strong>Google Search Console</strong> for queries, pages and indexing. See {a("/blog/google-search-console-guide/", "how to use Google Search Console", False)}.</li>
            <li><strong>PageSpeed Insights</strong> for Core Web Vitals and loading problems.</li>
            <li><strong>Google’s Rich Results Test</strong> and the Schema Markup Validator for structured data.</li>
            <li><strong>A crawler</strong> such as Screaming Frog to list titles, descriptions, headings and broken links across a site.</li>
            <li><strong>Your browser’s view-source</strong> for a quick check of the title, description, canonical and markup.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO audits every page against this checklist, rewrites titles, descriptions and answers, adds the markup, and ships the fixes into your site, then tracks the results in Google and in AI answers. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("On-page SEO questions", P3_FAQ)}""",
    "faq": P3_FAQ,
    "howto": [
        ("Pick one intent", "Decide the main question the page answers and who asks it."),
        ("Write the title tag", "Make it unique and specific, main term first, brand last, about 60 characters."),
        ("Write the meta description", "Summarize the page with a reason to click in under about 155 characters."),
        ("Set one clear H1", "Tell the reader what the page is."),
        ("Answer first", "Answer the main question in the first two sentences."),
        ("Use question headings", "Phrase H2s and H3s as questions and answer each directly."),
        ("Cite sources and name the author", "Link primary sources with dates and show who wrote the page."),
        ("Link, describe and mark up", "Add internal links, image alt text and structured data that matches the page."),
        ("Check page experience", "Confirm the page reads well on a phone and passes Core Web Vitals."),
    ],
}

P3_X = {
    "takeaways": [
        "On-page SEO is what you control on the page: title, description, headings, content, links, images and schema.",
        "Google’s title links come mainly from the title element; the meta keywords tag isn’t used.",
        "Question headings with a direct answer below help snippets, AI Overviews and AI citations.",
        "Off-page SEO is your reputation elsewhere; technical SEO is whether the page can be indexed.",
    ],
    "cover": ["<title>   main term first", "<meta>    reason to click", "<h1>      one, clear", "<h2>      questions", "schema    matches page"],
    "top": bars("How often people search for on-page and off-page SEO", [
        ("on page seo", 2400, "2,400", "on page seo: 2,400 a month, competition 0.15"),
        ("on page seo services", 1900, "1,900", "on page seo services: 1,900 a month, competition 0.10"),
        ("off page seo", 720, "720", "off page seo: 720 a month, competition 0.15"),
        ("on page seo tools", 480, "480", "on page seo tools: 480 a month, competition 0.03"),
        ("on page seo checklist", 390, "390", "on page seo checklist: 390 a month, competition 0.03"),
        ("what is off page seo", 390, "390", "what is off page seo: 390 a month, competition 0.06"),
    ], KE_NOTE, maxv=2600),
    "after": {
        "On-page, off-page and technical SEO": stack("Three kinds of SEO, and where each lives", [
            ("On-page", [("Content", "Answers, headings, examples, sources"), ("Signals", "Title, description, URL, alt text, schema")]),
            ("Technical", [("Access", "Crawling, rendering, indexing, sitemaps"), ("Experience", "Speed, mobile, HTTPS")]),
            ("Off-page", [("Reputation", "Links, mentions, reviews, press")]),
        ], "All three matter; on-page is the part you can fix page by page today."),
        "The on-page SEO checklist": anatomy("The checklist, annotated on an example page", [
            (1, '<title>Water Heater Repair in Jupiter, FL | Acme</title>'),
            (2, '<meta name="description" content="Same-day water heater repair in Jupiter. Prices from $149.">'),
            (3, '<link rel="canonical" href="https://acme.com/water-heater-repair-jupiter/">'),
            (4, '<h1>Water heater repair in Jupiter, FL</h1>'),
            (5, '<p>We fix most water heaters the same day…</p>'),
            (6, '<h2>How much does water heater repair cost?</h2>'),
            (7, '<script type="application/ld+json">…</script>'),
        ], [
            (1, "Title", "Topic and place first, brand last"),
            (2, "Meta description", "What, where and a reason to click"),
            (3, "Canonical and URL", "Short, readable, hyphenated words"),
            (4, "H1", "Says what the page is"),
            (5, "Answer first", "The main question answered in two sentences"),
            (6, "Question heading", "Matches what buyers ask, answered below"),
            (7, "Structured data", "LocalBusiness and Service that match the page"),
        ], "An example service page for an imaginary business, marked against the checklist."),
        "Links, images and markup": tiles("Core Web Vitals: the “good” thresholds", [
            ("Largest Contentful Paint", "≤ 2.5 s", "how fast the main content appears"),
            ("Interaction to Next Paint", "≤ 200 ms", "how fast the page responds to input"),
            ("Cumulative Layout Shift", "≤ 0.1", "how much the layout jumps while loading"),
        ], "Measured at the 75th percentile of real visits. Source: web.dev, “How the Core Web Vitals metrics thresholds were defined”."),
    },
    "deep": panel("Before and after: one page, rewritten", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Element</th><th scope="col">Before</th><th scope="col">After</th></tr></thead>
            <tbody>
              <tr><td>Title</td><td>Home | Services | Acme Plumbing LLC</td><td>Water Heater Repair in Jupiter, FL | Acme</td></tr>
              <tr><td>Description</td><td>Welcome to our website.</td><td>Same-day water heater repair in Jupiter. Prices from $149.</td></tr>
              <tr><td>H1</td><td>Quality You Can Trust</td><td>Water heater repair in Jupiter, FL</td></tr>
              <tr><td>First lines</td><td>Founded in 1998, Acme has a long history…</td><td>We fix most water heaters the same day, from $149…</td></tr>
              <tr><td>Headings</td><td>Our Services, Why Us</td><td>How much does it cost? How fast can you come?</td></tr>
              <tr><td>URL</td><td>/page?id=12</td><td>/water-heater-repair-jupiter/</td></tr>
            </tbody></table></div>
          <p>An illustrative example for an imaginary business; every “after” value follows the checklist above.</p>''') + panel("Off-page SEO in brief", '''<p>Off-page SEO is what other sites say about you. The parts that matter most in 2026:</p>
          <ul>
            <li><strong>Links</strong> from relevant, real sites: suppliers, partners, local and trade press.</li>
            <li><strong>Mentions</strong> of your name in articles, lists and comparisons, linked or not. AI assistants read them.</li>
            <li><strong>Reviews</strong> on Google and the platforms your industry uses.</li>
            <li><strong>Directory and award listings</strong> with the same facts as your site.</li>
          </ul>
          <p>Buying links breaks Google’s spam policies; earn them with work worth citing.</p>'''),
    "before_faq": mistakes([
        ("The same title on every page.", "Each page needs its own title for its own intent."),
        ("Keyword stuffing.", "Repeating a term makes the page worse for readers and can trigger a title rewrite."),
        ("Burying the answer.", "Put it in the first two sentences, then explain."),
        ("Markup that doesn’t match the page.", "Structured data must describe what visitors can see."),
    ]),
    "related": ["how-to-write-answer-first-content", "technical-seo-for-ai-search", "schema-markup-for-ai-search"],
}

NEW_POSTS6 = [P1, P2, P3]
NEW_EXTRAS6 = {P1["slug"]: P1_X, P2["slug"]: P2_X, P3["slug"]: P3_X}
