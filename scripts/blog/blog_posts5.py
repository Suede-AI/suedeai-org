"""Round 6: E-E-A-T, local SEO and zero-click search, chosen from Keywords Everywhere data (December 11, 2026)."""
from blog_posts import a, ASSESSMENT, BOOK
from blog_extras import panel, mistakes
from viz import *
from blog_posts3 import faq_section, KE_NOTE, GSC_GENAI

EEAT_BLOG = "https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t"
HELPFUL = "https://developers.google.com/search/docs/fundamentals/creating-helpful-content"
QRG = "https://services.google.com/fh/files/misc/hsw-sqrg.pdf"
GBP_RANK = "https://support.google.com/business/answer/7091"
GBP_REVIEWS = "https://support.google.com/contributionpolicy/answer/7400114"
MANIFEST = "https://themanifest.com/"
SPARKTORO = "https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/"
PEW = "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/"

# ---------------------------------------------------------------- post 1: E-E-A-T
P1_FAQ = [
    ("What is E-E-A-T?", "E-E-A-T stands for Experience, Expertise, Authoritativeness and Trust. It is the framework Google’s Search Quality Rater Guidelines use to judge whether content and its creator are credible. Google added Experience in December 2022, and the guidelines call Trust the most important member of the family."),
    ("Is E-E-A-T a ranking factor?", "Not as a single score. Google says it uses a mix of factors to identify content that demonstrates E-E-A-T, and its human raters use the framework to evaluate results. Their ratings don’t change rankings directly; they help Google check that its systems reward trustworthy content."),
    ("What does E-E-A-T mean for AI search?", "AI assistants pick sources they can trust, and the signals overlap: a named author with real credentials, first-hand evidence, citations to primary sources and consistent mentions on other sites. Pages that show E-E-A-T clearly are easier for both Google and AI answers to rely on."),
    ("How do I improve E-E-A-T on my site?", "Name an author on every article and link a profile that shows their experience. Add first-hand detail such as photos, data and results, cite primary sources, keep business facts consistent, and earn mentions and reviews on sites your readers trust."),
    ("What is YMYL?", "YMYL means Your Money or Your Life: topics that could affect a person’s health, finances, safety or wellbeing. Google’s rater guidelines hold YMYL pages to the highest standard of E-E-A-T, especially Trust."),
]

P1 = {
    "slug": "what-is-e-e-a-t",
    "published": "2026-12-11",
    "title": "What Is E-E-A-T? A Checklist for SEO and AI | Suede",
    "description": "What is E-E-A-T? Experience, Expertise, Authoritativeness and Trust explained, with a checklist to show them to Google and to AI assistants.",
    "h1": "What is E-E-A-T? A checklist for SEO and the AI answers that cite you",
    "eyebrow": "E-E-A-T",
    "card": "Experience, Expertise, Authoritativeness and Trust explained, why Trust matters most, and a checklist for pages AI answers rely on.",
    "keywords": "E-E-A-T, what is E-E-A-T, E-E-A-T SEO, Google E-E-A-T, E-E-A-T meaning, EEAT checklist, SEO authorship, YMYL, Suede SEO",
    "lede": "E-E-A-T stands for Experience, Expertise, Authoritativeness and Trust: the framework Google’s quality raters use to judge whether a page and its creator can be relied on. Trust is the most important of the four. E-E-A-T isn’t a single ranking score, but the signals behind it (named experts, first-hand evidence, cited sources and a consistent reputation) are what Google and AI assistants use to pick sources.",
    "body": f"""
        <article class="panel">
          <h2>E-E-A-T meaning: the four parts</h2>
          <ul>
            <li><strong>Experience.</strong> The creator has first-hand experience of the topic: they used the product, visited the place, did the work.</li>
            <li><strong>Expertise.</strong> The creator has the knowledge or skill the topic needs, from training, credentials or a track record.</li>
            <li><strong>Authoritativeness.</strong> The creator or site is a known go-to source on the topic, recognized by others.</li>
            <li><strong>Trust.</strong> The page is accurate, honest, safe and reliable. Google’s guidelines call Trust the most important member of the family. Experience, Expertise and Authoritativeness support it.</li>
          </ul>
          <p>Google added the first E, Experience, in its {a(EEAT_BLOG, "December 2022 update to the rater guidelines")}. The framework used to be called E-A-T.</p>
        </article>
        <article class="panel">
          <h2>Is E-E-A-T a ranking factor?</h2>
          <p>Not directly. Google’s {a(HELPFUL, "guidance on helpful, reliable content")} says its systems use a mix of factors to identify content that shows good E-E-A-T, and that Trust matters most. The {a(QRG, "Search Quality Rater Guidelines")} use E-E-A-T to train the people who evaluate search results. Their ratings don’t move rankings for any page. They help Google test whether its ranking systems reward the right content.</p>
          <p>So you can’t “add E-E-A-T” with a plugin. You show it, with evidence a reader and a crawler can both see.</p>
        </article>
        <article class="panel">
          <h2>YMYL topics get the highest bar</h2>
          <p>Your Money or Your Life (YMYL) pages cover topics that could affect a person’s health, money, safety or wellbeing: medical advice, legal and financial guidance, safety information. The rater guidelines hold them to the highest E-E-A-T standard. If you publish in these areas, credentials, review by qualified people and sourcing aren’t optional.</p>
        </article>
        <article class="panel">
          <h2>Why E-E-A-T matters for AI answers</h2>
          <p>AI assistants have to decide which sources to trust when they write an answer, and the signals overlap with E-E-A-T. A page with a named, verifiable author, first-hand evidence and citations to primary sources is easier to rely on than an anonymous page that repeats what already ranks. AI assistants also read about you on other sites: reviews, directories, press and comparison articles. That outside record is the authoritativeness part of E-E-A-T. See {a("/blog/digital-pr-for-geo/", "digital PR for GEO", False)}.</p>
        </article>
        <article class="panel">
          <h2>An E-E-A-T checklist</h2>
          <ol>
            <li><strong>Name the author</strong> on every article, with a profile page that lists their experience, credentials and other work.</li>
            <li><strong>Show first-hand experience:</strong> your photos, your data, your results, the cases you worked on.</li>
            <li><strong>Cite primary sources</strong> for every number, and date the figures.</li>
            <li><strong>Explain how the content was made</strong> when readers would expect it, including any use of automation. See {a("/blog/ai-generated-content-seo/", "AI-generated content and SEO", False)}.</li>
            <li><strong>Publish who you are:</strong> an About page, contact details, a physical or service area, and policies.</li>
            <li><strong>Mark it up:</strong> Article with an author, Person with sameAs links, Organization with your profiles. See {a("/blog/schema-markup-for-ai-search/", "schema markup for AI search", False)}.</li>
            <li><strong>Keep facts consistent</strong> across your site, listings and profiles. See {a("/blog/entity-seo-for-small-businesses/", "entity SEO", False)}.</li>
            <li><strong>Earn outside recognition:</strong> reviews, directory rankings, press and talks that confirm what you claim.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>An example: how this blog shows E-E-A-T</h2>
          <p>Every post here names its author, Jason Colapietro, founder and CEO of Suede, and links his profile. The author panel states his record: 63 pull requests merged across 54 external repositories, five Semrush Academy certificates, HubSpot Academy’s AEO Fundamentals certification, and {a(BOOK, "The Screenshot")}, Suede’s book on getting cited in AI answers. Figures are dated and linked to their source, and the Article and Person markup on each page repeats the same facts.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO builds author profiles, entity records and markup that show E-E-A-T, earns the outside mentions that confirm it, and measures whether Google, ChatGPT and Perplexity cite you. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("E-E-A-T questions", P1_FAQ)}""",
    "faq": P1_FAQ,
}

P1_X = {
    "takeaways": [
        "E-E-A-T is Experience, Expertise, Authoritativeness and Trust; Trust matters most.",
        "It isn’t a single ranking score: Google’s systems use many signals, and raters use E-E-A-T to evaluate results.",
        "YMYL topics (health, money, safety) are held to the highest standard.",
        "The same signals help AI answers trust you: named experts, first-hand evidence, cited sources, outside recognition.",
    ],
    "cover": ["E  experience   first-hand", "E  expertise    credentials", "A  authority    recognized", "T  trust        most important", "YMYL           highest bar"],
    "after": {
        "E-E-A-T meaning: the four parts": hub("Trust sits at the center of E-E-A-T", "Trust", "Accurate, honest, safe and reliable; the most important member", [
            ("Experience", "First-hand use, visits, work or results"),
            ("Expertise", "Knowledge, training, credentials or track record"),
            ("Authoritativeness", "Recognized as a go-to source by others"),
        ], "Based on Google’s Search Quality Rater Guidelines: Experience, Expertise and Authoritativeness support the Trust assessment."),
        "Is E-E-A-T a ranking factor?": bars("How often people search for E-E-A-T", [
            ("e-e-a-t", 3600, "3,600", "e-e-a-t: 3,600 a month, competition 0.00"),
            ("eeat", 3600, "3,600", "eeat: 3,600 a month, competition 0.00"),
            ("e-e-a-t seo", 590, "590", "e-e-a-t seo: 590 a month, competition 0.25"),
            ("what is e-e-a-t", 480, "480", "what is e-e-a-t: 480 a month, competition 0.13"),
            ("google eeat", 390, "390", "google eeat: 390 a month, competition 0.21"),
            ("e e a t meaning", 170, "170", "e e a t meaning: 170 a month, competition 0.09"),
        ], KE_NOTE, maxv=4000),
    },
    "deep": panel("What an author page should include", '''<p>An author page is where Experience and Expertise become checkable. Include:</p>
          <ul>
            <li>Full name, role and a photo.</li>
            <li>What they have done in the field: years, projects, clients served, results, with links where possible.</li>
            <li>Credentials and certifications, with the issuer named.</li>
            <li>Other places they publish or are cited: books, talks, interviews, repositories.</li>
            <li>A list of their articles on your site.</li>
            <li>Person markup with <code>sameAs</code> links to the same profiles, and the same facts as the visible page.</li>
          </ul>''') + panel("E-E-A-T signals by page type", '''<div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Page</th><th scope="col">Experience and expertise</th><th scope="col">Trust</th></tr></thead>
            <tbody>
              <tr><td>Article or guide</td><td>Named author, first-hand examples, original data</td><td>Sources linked, dates shown, updates noted</td></tr>
              <tr><td>Service page</td><td>Case results, team bios, process shown</td><td>Pricing approach, contact details, reviews</td></tr>
              <tr><td>Product page</td><td>Real photos, specs, tested claims</td><td>Returns, shipping, accurate stock and price</td></tr>
              <tr><td>About page</td><td>Founder story, track record</td><td>Address or service area, ownership, recognition</td></tr>
            </tbody></table></div>'''),
    "before_faq": mistakes([
        ("Treating E-E-A-T as a plugin setting.", "It is shown with evidence on the page and off it, not switched on."),
        ("Anonymous or made-up authors.", "Trust is the core of E-E-A-T; a fake byline undermines all of it."),
        ("Credentials without proof.", "Link the certificate issuer, the repository or the publication."),
        ("Ignoring the outside record.", "Reviews and mentions elsewhere are where authority is confirmed."),
    ]),
    "related": ["ai-generated-content-seo", "entity-seo-for-small-businesses", "digital-pr-for-geo"],
}

# ---------------------------------------------------------------- post 2: local SEO
P2_FAQ = [
    ("What is local SEO?", "Local SEO is the work of getting a business found in searches with local intent, such as “plumber near me” or “dentist in Jupiter”. It covers the Google Business Profile, Maps results, location pages, reviews, local citations and, increasingly, the AI answers that summarize local options."),
    ("How do I optimize my Google Business Profile?", "Verify the profile, choose the most accurate primary category, fill in every field (hours, services, service area, attributes and description), add real photos, keep the details current, and earn and reply to reviews."),
    ("How does Google rank local results?", "Google says local results are based mainly on relevance, distance and prominence. Prominence draws on reviews, links, articles and directories, and a business’s position in web results also counts, so SEO best practices apply."),
    ("How do I rank higher on Google Maps?", "Complete and verify your Business Profile, pick the right primary category, keep your name, address and phone number consistent everywhere, earn steady reviews, and make your website’s location and service pages clear. You can’t change distance, so work on relevance and prominence."),
    ("Does local SEO affect AI answers?", "Yes. AI answers about local businesses draw on the same sources a person would check: your Business Profile, your website, review sites and directories. Consistent, complete local data makes it easier for AI assistants to recommend you accurately."),
]

P2 = {
    "slug": "local-seo-google-business-profile",
    "published": "2026-12-11",
    "title": "Local SEO and Google Business Profile Optimization | Suede",
    "description": "Local SEO for small businesses: Google Business Profile optimization, Maps ranking, citations and reviews, and how local AI answers are built.",
    "h1": "Local SEO for small businesses: Google Business Profile, Maps and AI answers",
    "eyebrow": "Local SEO",
    "card": "How Google ranks local results, a Business Profile optimization checklist, citations and reviews, and local answers in AI search.",
    "keywords": "local SEO, Google Business Profile optimization, what is local SEO, local SEO for small business, Google Maps ranking, local SEO checklist, local citations, local SEO tips, how to rank on Google Maps, Suede SEO",
    "lede": "Local SEO gets a business found when people search with local intent, in Google’s map results, the regular results and the AI answers that summarize both. Google ranks local results on relevance, distance and prominence. You can’t move your address, so the work is a complete, accurate Google Business Profile, consistent listings, steady reviews and clear location pages.",
    "body": f"""
        <article class="panel">
          <h2>What is local SEO?</h2>
          <p>Local SEO is search optimization for searches with a place in them, stated or implied: “emergency plumber”, “dentist near me”, “best tacos in Jupiter”. Results for those searches come in three places:</p>
          <ul>
            <li><strong>The map results</strong> (the local pack in Search, and Google Maps).</li>
            <li><strong>The regular web results</strong> below them.</li>
            <li><strong>AI answers</strong> from Google’s AI features, ChatGPT and Perplexity that summarize local options.</li>
          </ul>
          <p>One set of accurate local data feeds all three.</p>
        </article>
        <article class="panel">
          <h2>How Google ranks local results</h2>
          <p>Google’s {a(GBP_RANK, "Business Profile help")} names three main factors:</p>
          <ul>
            <li><strong>Relevance:</strong> how well your profile matches the search. Complete, detailed information helps Google match you.</li>
            <li><strong>Distance:</strong> how far you are from the searcher, or from the location in the search.</li>
            <li><strong>Prominence:</strong> how well known you are, from reviews, links, articles and directories. Google adds that your position in web results counts too, so SEO best practices apply.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Google Business Profile optimization checklist</h2>
          <ol>
            <li><strong>Verify the profile</strong> and make sure only the right people have owner access.</li>
            <li><strong>Choose the most accurate primary category.</strong> It tells Google most directly what you are; add secondary categories only when they are true.</li>
            <li><strong>Fill in every field:</strong> hours (including holidays), services or products, service area, attributes, website and booking links.</li>
            <li><strong>Write a plain description</strong> of what you do, for whom and where. Skip the keyword lists.</li>
            <li><strong>Add real photos</strong> of the place, team and work, and keep adding them.</li>
            <li><strong>Earn reviews steadily</strong> and reply to them. Google’s {a(GBP_REVIEWS, "review policy")} forbids paying for reviews and asking only happy customers.</li>
            <li><strong>Post updates and answer questions</strong> so the profile stays current.</li>
            <li><strong>Keep everything in step</strong> with your website and other listings whenever hours, phone or address change.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>Local citations and NAP consistency</h2>
          <p>A local citation is any listing of your business name, address and phone number (NAP): directories, industry sites, chambers of commerce, review platforms. When the same facts appear everywhere, search engines and AI assistants can tell they all describe one business. When they disagree (an old phone number, a previous address), the business looks less certain.</p>
          <p>Start with the platforms that rank for your category in your area, then fix every old listing you find. Industry directories count too: Suede is ranked #1 among Palm Beach County companies in {a(MANIFEST, "The Manifest’s")} AI Deployment directory (October 31, 2026). Rankings like that are the prominence signal Google describes. {a("/blog/entity-seo-for-small-businesses/", "Entity SEO for small businesses", False)} covers the fact sheet to work from.</p>
        </article>
        <article class="panel">
          <h2>Location and service pages on your website</h2>
          <p>Your website is part of local ranking. Give each service a page, and each real location or service area a page, with:</p>
          <ul>
            <li>the address or area served, in text;</li>
            <li>hours, phone and directions;</li>
            <li>local proof: projects, photos, reviews and staff from that area;</li>
            <li>LocalBusiness markup that matches the Business Profile.</li>
          </ul>
          <p>Avoid near-duplicate city pages that only swap the town name. One clear page per real location works better.</p>
        </article>
        <article class="panel">
          <h2>Local SEO in AI search</h2>
          <p>Ask ChatGPT, Perplexity or Google’s AI Mode for “the best family dentist in Jupiter” and the answer is built from the same sources a person would check: Business Profiles, business websites, review platforms and local directories. Businesses with complete, consistent and well-reviewed records are the easiest to recommend accurately. Check that the AI crawlers can read your site, as in {a("/blog/should-you-block-ai-crawlers/", "should you block AI crawlers?", False)}, and add local questions to your {a("/blog/how-to-measure-ai-visibility/", "monthly AI visibility check", False)}.</p>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO fixes Business Profiles, listings, location pages and markup, earns the local reviews and directory placements that build prominence, and measures your local answers in Google, ChatGPT and Perplexity. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("Local SEO questions", P2_FAQ)}""",
    "faq": P2_FAQ,
    "howto": [
        ("Verify the profile", "Verify your Google Business Profile and control owner access."),
        ("Choose the primary category", "Pick the most accurate primary category; add true secondary ones."),
        ("Fill in every field", "Complete hours, services, service area, attributes and links."),
        ("Write a plain description", "Describe what you do, for whom and where."),
        ("Add real photos", "Upload photos of the place, team and work, and keep adding them."),
        ("Earn reviews steadily", "Ask every customer, reply to reviews and never pay for them."),
        ("Post updates and answer questions", "Keep the profile current with posts and answers."),
        ("Keep everything in step", "Update your website and listings whenever details change."),
    ],
}

P2_X = {
    "takeaways": [
        "Google ranks local results on relevance, distance and prominence; your web ranking counts too.",
        "A complete, verified Business Profile with the right primary category is the biggest controllable lever.",
        "Consistent name, address and phone number across listings makes you one clear business.",
        "AI answers about local businesses draw on the same profiles, sites, reviews and directories.",
    ],
    "cover": ["search   dentist near me", "rank     relevance · distance", "         prominence", "profile  complete · verified", "NAP      same everywhere"],
    "top": bars("What people search for when they work on local SEO", [
        ("local seo services", 9900, "9,900", "local seo services: 9,900 a month, competition 0.02"),
        ("local seo", 8100, "8,100", "local seo: 8,100 a month, competition 0.08"),
        ("google business profile optimization", 6600, "6,600", "google business profile optimization: 6,600 a month, competition 0.01"),
        ("google maps ranking", 1300, "1,300", "google maps ranking: 1,300 a month, competition 0.02"),
        ("local seo for small business", 1000, "1,000", "local seo for small business: 1,000 a month, competition 0.07"),
        ("what is local seo", 720, "720", "what is local seo: 720 a month, competition 0.09"),
        ("local seo checklist", 210, "210", "local seo checklist: 210 a month, competition 0.05"),
    ], KE_NOTE + " Advertisers bid $6.84 to $14.39 a click on the commercial terms.", maxv=10500),
    "after": {
        "How Google ranks local results": tiles("Google’s three local ranking factors", [
            ("Relevance", "Match", "How well your profile fits the search; complete details help"),
            ("Distance", "Location", "How far you are from the searcher or the place searched"),
            ("Prominence", "Reputation", "Reviews, links, articles, directories and web ranking"),
        ], "Source: Google Business Profile Help, “How to improve your local ranking on Google”."),
        "Local SEO in AI search": hub("Where a local AI answer gets its facts", "AI answer", "“The best family dentist in Jupiter”", [
            ("Business Profile", "Category, hours, location, reviews"),
            ("Your website", "Service and location pages, markup"),
            ("Review platforms", "Ratings and what customers say"),
            ("Directories", "Listings and category rankings"),
            ("Local press", "Articles and mentions"),
        ], "The same sources a person checks; consistent facts across all five make the answer accurate."),
    },
    "deep": panel("Service-area businesses and multiple locations", '''<ul>
            <li><strong>Service-area businesses</strong> (plumbers, cleaners, mobile services) can hide the street address on the Business Profile and list the areas served instead. Keep a real address on file with Google, and don’t create profiles for places you have no presence.</li>
            <li><strong>Multiple locations</strong> each need their own verified profile, their own page on your site and their own phone number where possible, with the brand name written the same way everywhere.</li>
            <li><strong>Moving or rebranding?</strong> Update the profile first, then every listing, then the website, and keep the old address in your notes so you can find stale citations later.</li>
          </ul>''') + panel("Reviews: how to ask, and how to reply", '''<ol>
            <li><strong>Ask every customer</strong>, at the moment the job is done, with a direct link to your review form.</li>
            <li><strong>Never filter</strong> who you ask, and never offer anything in return; both break Google’s review policy.</li>
            <li><strong>Reply to every review</strong> within a few days. Thank the reviewer for specifics; answer complaints with facts and a way to resolve them offline.</li>
            <li><strong>Use what reviews say.</strong> The services and places customers mention are the words your profile and pages should use.</li>
          </ol>'''),
    "before_faq": mistakes([
        ("Keyword-stuffing the business name.", "It breaks Business Profile guidelines and can get the profile suspended."),
        ("Cloned city pages.", "Pages that only swap the town name add nothing for people or engines."),
        ("Stale listings.", "Old phones and addresses on directories split your business into two."),
        ("Buying or filtering reviews.", "Both break Google’s policy and destroy trust when found."),
    ]),
    "related": ["entity-seo-for-small-businesses", "what-is-e-e-a-t", "how-to-appear-in-google-ai-overviews"],
}

# ---------------------------------------------------------------- post 3: zero-click search
P3_FAQ = [
    ("What is zero-click search?", "A zero-click search is a search that ends without a click to any website: the person gets the answer on the results page, from an AI summary, a featured snippet, a map pack or a knowledge panel, or searches again instead."),
    ("How many Google searches are zero-click?", "SparkToro and Datos found that 58.5% of US Google searches and 59.7% of EU searches ended without a click in their 2024 study. For every 1,000 US searches, 360 clicks went to the open web."),
    ("Do AI Overviews reduce clicks?", "Pew Research Center found in 2025 that Google users who saw an AI summary clicked a traditional result in 8% of visits, against 15% for users who did not see one. A link inside the summary was clicked in 1% of visits."),
    ("What is zero-click marketing?", "Zero-click marketing is publishing content that delivers its value where the audience already is (in search answers, social posts and newsletters) so the brand is remembered even without a visit. It is measured by reach, branded search and later conversions, not only by clicks."),
    ("How do I measure visibility without clicks?", "Track impressions in Search Console, including its generative AI report, branded search volume, direct traffic, a “how did you hear about us?” field on forms, and monthly captures of what AI answers say about you on a fixed set of questions."),
]

P3 = {
    "slug": "zero-click-search",
    "published": "2026-12-11",
    "title": "Zero-Click Search: How to Win Without the Click | Suede",
    "description": "What zero-click search is, how AI Overviews change Google CTR, and how to win and measure visibility when the answer appears before the click.",
    "h1": "Zero-click search: how to win when the answer comes before the click",
    "eyebrow": "Zero-click search",
    "card": "How many searches end without a click, what AI summaries do to click-through rates, and how to win and measure visibility anyway.",
    "keywords": "zero-click search, what is zero-click search, zero-click marketing, Google CTR, organic CTR, click-through rate SEO, zero-click content, AI Overviews, Suede SEO",
    "lede": "Zero-click search is a search that ends without a visit to any website. SparkToro and Datos found that 58.5% of US Google searches ended that way in 2024, and Pew Research Center found that people click results about half as often when an AI summary appears. The answer isn’t to give up on search: it is to be the business named in the answer, make the clicks you do get count, and measure visibility as well as visits.",
    "body": f"""
        <article class="panel">
          <h2>What is zero-click search?</h2>
          <p>A zero-click search ends without a click to an outside website. The person gets what they need on the results page (from an AI summary, a featured snippet, a map pack, a knowledge panel or a weather box), or they search again instead. For a business, that means a search can show your name, your answer or your competitor without sending a visit to anyone.</p>
        </article>
        <article class="panel">
          <h2>How common zero-click searches are</h2>
          <p>{a(SPARKTORO, "SparkToro’s 2024 study with Datos")} found that 58.5% of US Google searches and 59.7% of EU searches ended without a click. For every 1,000 US searches, 360 clicks went to the open web; in the EU, 374.</p>
          <p>AI summaries push the share further. {a(PEW, "Pew Research Center’s 2025 study")} tracked the searches of 900 US adults in March 2025. Users who saw an AI summary clicked a traditional result in 8% of visits, against 15% for users who didn’t see one. Links inside the summary were clicked in 1% of visits.</p>
        </article>
        <article class="panel">
          <h2>What this means for Google CTR</h2>
          <p>Organic click-through rate depends more and more on what sits above your link. The same position can earn very different clicks with and without an AI summary, a map pack or a shopping row. Two consequences:</p>
          <ul>
            <li><strong>Falling clicks don’t always mean falling rankings.</strong> Check impressions and position in Search Console before you rewrite a page that still ranks.</li>
            <li><strong>Being named in the answer is now a result in itself.</strong> A buyer who reads your name in an AI summary and searches for you later shows up as branded or direct traffic, not as a click on that first search.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>How to win in zero-click search</h2>
          <ol>
            <li><strong>Be the source the answer quotes.</strong> Put a direct answer under each question heading. See {a("/blog/how-to-appear-in-google-ai-overviews/", "how to appear in Google AI Overviews", False)}.</li>
            <li><strong>Get your name into the answer,</strong> not just your link: consistent entity facts and third-party mentions make engines name you. See {a("/blog/entity-seo-for-small-businesses/", "entity SEO", False)}.</li>
            <li><strong>Own the local and brand results:</strong> a complete Business Profile, and a branded search page that answers “is X any good?” See {a("/blog/local-seo-google-business-profile/", "local SEO", False)}.</li>
            <li><strong>Make the click worth it.</strong> Offer what a summary can’t: a calculator, a quote, a booking, original data, a full comparison.</li>
            <li><strong>Publish where the audience reads.</strong> Native posts on LinkedIn or YouTube, and an email list, reach people who never click through.</li>
            <li><strong>Measure visibility, not only visits</strong>, as described below.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>How to measure visibility without clicks</h2>
          <ul>
            <li><strong>Impressions:</strong> Search Console’s Performance report, and since June 2026 its {a(GSC_GENAI, "generative AI report")} for impressions in AI Overviews and AI Mode.</li>
            <li><strong>Branded search:</strong> how many people search your name each month, in Search Console or a keyword tool.</li>
            <li><strong>Direct and returning visits</strong> in your analytics.</li>
            <li><strong>Attribution questions:</strong> a “how did you hear about us?” field on every form.</li>
            <li><strong>Answer captures:</strong> a fixed set of buyer questions run monthly in Google, ChatGPT and Perplexity. See {a("/blog/how-to-measure-ai-visibility/", "how to measure AI visibility", False)}.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Have it done for you</h2>
          <p>Suede SEO measures the answers your buyers see, gets your business named in them, and reports visibility alongside clicks, on the same questions every month. {a(ASSESSMENT, "Request the free assessment on suedeai.agency")}.</p>
        </article>{faq_section("Zero-click search questions", P3_FAQ)}""",
    "faq": P3_FAQ,
}

P3_X = {
    "takeaways": [
        "58.5% of US Google searches ended without a click in SparkToro and Datos’s 2024 study.",
        "Pew found clicks on traditional results fall from 15% to 8% of visits when an AI summary appears.",
        "Being named in the answer counts: it shows up later as branded search and direct visits.",
        "Measure impressions, branded search, attribution answers and AI answer captures, not clicks alone.",
    ],
    "cover": ["searches   1,000 (US)", "→ open web 360 clicks", "zero-click 58.5%", "AI summary CTR 8% vs 15%", "win        be named"],
    "top": tiles("Zero-click search in four numbers", [
        ("SparkToro and Datos, 2024", "58.5%", "of US Google searches ended without a click"),
        ("Per 1,000 US searches", "360", "clicks went to the open web"),
        ("Pew, March 2025 data", "8%", "of visits with an AI summary led to a result click"),
        ("Pew, inside the summary", "1%", "of visits included a click on a link in the summary"),
    ], "Sources: SparkToro 2024 Zero-Click Search Study (Datos clickstream data); Pew Research Center, July 22, 2025."),
    "after": {
        "How common zero-click searches are": bars("Share of Google visits with a click on a traditional result", [
            ("Without an AI summary", 15, "15%", "No AI summary on the page: a result was clicked in 15% of visits"),
            ("With an AI summary", 8, "8%", "AI summary on the page: a result was clicked in 8% of visits"),
            ("Link inside the AI summary", 1, "1%", "A link inside the AI summary was clicked in 1% of visits"),
        ], "Pew Research Center analysis of 68,879 Google searches by 900 US adults, March 2025.", maxv=20),
        "How to win in zero-click search": flow("From an answer to a customer, without the first click", [
            ("Search", "Named in the answer", "Your business is quoted or recommended in the summary."),
            ("Later", "Branded search or direct visit", "The buyer looks you up by name."),
            ("Conversion", "Inquiry or purchase", "Attributed through branded search and “how did you hear about us?”"),
        ], "Why visibility without a click still produces customers.", loop="Track the same buyer questions monthly to see your name in the answers."),
    },
    "deep": panel("Which searches stay click-heavy", '''<p>Zero-click is not spread evenly. Searches tend to keep their clicks when the person needs to act or compare in depth:</p>
          <div class="cmp-scroll"><table class="cmp">
            <thead><tr><th scope="col">Search type</th><th scope="col">Example</th><th scope="col">Tends to be</th></tr></thead>
            <tbody>
              <tr><td>Quick fact</td><td>“time in Tokyo”</td><td>Zero-click</td></tr>
              <tr><td>Definition</td><td>“what is E-E-A-T”</td><td>Often answered on the page</td></tr>
              <tr><td>Local need</td><td>“plumber near me”</td><td>Map pack: calls and directions, not website visits</td></tr>
              <tr><td>Comparison</td><td>“HubSpot vs Salesforce for a 10-person team”</td><td>Clicks to detailed comparisons</td></tr>
              <tr><td>Transaction</td><td>“book teeth cleaning Jupiter”</td><td>Clicks to booking</td></tr>
              <tr><td>Tool or calculator</td><td>“mortgage payment calculator”</td><td>Clicks to the tool</td></tr>
            </tbody></table></div>
          <p>Write definitions to be quoted, and build tools, comparisons and booking pages to be clicked.</p>''') + panel("Zero-click content for social and email", '''<p>The same idea applies outside search. A LinkedIn post that teaches the whole point in the post, or a newsletter that gives the answer in the email, builds recognition without asking for a click. Make it specific (your data, your example, your opinion), sign it with a real person, and let the profile or signature carry the link for those who want more.</p>'''),
    "before_faq": mistakes([
        ("Reading falling clicks as falling rankings.", "Check impressions and position first; the page may still rank."),
        ("Hiding the answer to force a click.", "Pages that withhold the answer are skipped by summaries."),
        ("Measuring visits only.", "Add branded search, attribution answers and AI answer captures."),
        ("Ignoring the map pack.", "For local searches, calls and directions are the conversion."),
    ]),
    "related": ["how-to-appear-in-google-ai-overviews", "how-to-measure-ai-visibility", "is-seo-dead"],
}

NEW_POSTS5 = [P1, P2, P3]
NEW_EXTRAS5 = {P1["slug"]: P1_X, P2["slug"]: P2_X, P3["slug"]: P3_X}
