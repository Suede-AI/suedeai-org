"""Learn explainers, part B: AI training licenses, machine-readable licensing,
voice and likeness law, and music royalty types. See build_learn.py."""

PAGES_B = [
    # ------------------------------------------------------------------
    {
        "slug": "ai-training-data-licensing",
        "title": "AI Training Data Licensing: How It Works | Suede",
        "description": "How AI training data licensing works in 2026: what U.S. courts have decided on fair use, the EU opt-out, the deal models in use, and the terms to cover.",
        "keywords": "AI training data licensing, AI training fair use, Bartz v. Anthropic, text and data mining opt-out, AI licensing deals, license content for AI training",
        "eyebrow": "Licensing and AI use",
        "crumb": "AI training data licensing",
        "h1": "How does AI training data licensing work?",
        "lede": "AI training data licensing is the practice of granting an AI developer permission to copy and use works to train or ground a model, in return for payment, attribution or other agreed terms. In the United States no statute requires a license for training, and courts are deciding case by case whether unlicensed training is fair use. In the European Union, rights holders can reserve their rights against commercial text and data mining, which makes a license the lawful route to reserved works. A licensing market has grown up alongside the litigation, from direct publisher deals to per-crawl payments.",
        "card": "Where the law stands after Bartz, Kadrey and Thomson Reuters v. Ross, how the EU opt-out works, the deal models in use from direct licenses to per-crawl payment, and the terms a training license should cover.",
        "llms": "the state of U.S. fair use rulings on AI training (Thomson Reuters v. Ross, Bartz v. Anthropic, Kadrey v. Meta), the EU text-and-data-mining opt-out, licensing deal models, and key license terms",
        "llms_full": "Explains AI training data licensing as of December 2026. U.S. law has no statutory training license; courts apply fair use case by case: Thomson Reuters v. Ross (D. Del. 2025, affirmed by the Third Circuit on September 29, 2026) rejected fair use for a non-generative legal research tool; Bartz v. Anthropic (N.D. Cal. June 23, 2025) found training on books fair use and a permanent library of pirated copies not, followed by a $1.5 billion class settlement approved July 20, 2026; Kadrey v. Meta (N.D. Cal. June 25, 2025) found fair use on the record presented. Covers the U.S. Copyright Office's Part 3 pre-publication report, the EU rights reservation in Article 4(3) of Directive 2019/790 and Article 53 of the AI Act, deal models (direct, collective, opt-in programs, marketplaces, per-crawl payment), and the terms a training license should address.",
        "takeaways": [
            "U.S. law has no statutory license for AI training. Courts are applying fair use one case at a time, and the results differ by facts.",
            "How the copies were obtained matters. The $1.5 billion Anthropic settlement concerned pirated books, while the same court found the training itself to be fair use.",
            "In the EU, a machine-readable rights reservation takes your work out of the commercial text-and-data-mining exception.",
            "A training license should define the permitted use, the model versions covered, compensation, reporting and what happens at termination.",
        ],
        "body": """
        <article class="panel">
          <h2>Do AI companies need a license to train on your work?</h2>
          <p>It depends on where the training happens and how the copies were obtained. Training a model involves copying works, so it touches the reproduction right. Whether that copying needs permission turns on the exceptions each legal system provides.</p>
          <p>In the United States the exception is fair use, a four-factor test that judges apply to the facts of each case. No court of final authority has settled the question for generative AI, so developers face real legal risk on unlicensed material and rights holders face real uncertainty about enforcement. That uncertainty is what drives both sides toward deals.</p>
          <p>In the European Union the exception is statutory and comes with an off switch for rights holders, covered below.</p>
        </article>
        <article class="panel">
          <h2>What have U.S. courts decided so far?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Key U.S. rulings and outcomes on AI training, as of December 21, 2026</caption>
              <thead>
                <tr><th scope="col">Case</th><th scope="col">Court and date</th><th scope="col">Outcome</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row"><em>Thomson Reuters v. Ross Intelligence</em></th><td>D. Del., February 11, 2025; affirmed by the Third Circuit, September 29, 2026</td><td>Copying Westlaw headnotes to train a competing legal research tool was not fair use. The tool was not generative AI, and the appeals court left generative AI questions open.</td></tr>
                <tr><th scope="row"><em>Bartz v. Anthropic</em></th><td>N.D. Cal., June 23, 2025</td><td>Training on books was fair use, and so was scanning purchased print books. Keeping pirated copies in a permanent central library was not. A $1.5 billion class settlement received final approval on July 20, 2026.</td></tr>
                <tr><th scope="row"><em>Kadrey v. Meta Platforms</em></th><td>N.D. Cal., June 25, 2025</td><td>Summary judgment for Meta on fair use against 13 authors, on the record they presented. The judge wrote that evidence of market harm from AI output could produce a different result in another case.</td></tr>
                <tr><th scope="row"><em>In re OpenAI, Inc. Copyright Infringement Litigation</em></th><td>S.D.N.Y., MDL No. 3143</td><td>Consolidated cases brought by news publishers and authors, including The New York Times. Pending, with no fair use ruling when this page was last checked.</td></tr>
                <tr><th scope="row">Record labels v. Suno and Udio</th><td>Filed June 2024</td><td>Universal Music Group settled with Udio in October 2025, and Warner Music Group settled with Udio and with Suno in November 2025. Each settlement came with a license for new licensed products. Universal and Sony are still litigating against Suno and filed a second suit on September 18, 2026.</td></tr>
              </tbody>
            </table>
          </div>
          <p>Two lessons recur. First, the purpose of the model matters: a tool that substitutes for the works it was trained on is in a weaker position than one that does something different. Second, the source of the copies matters. The <em>Bartz</em> settlement, about $3,000 per covered book, resolved claims over pirated copies. It sets no precedent on training, which the same court had found to be fair use.</p>
        </article>
        <article class="panel">
          <h2>What does the U.S. Copyright Office say?</h2>
          <p>The Office released a pre-publication version of <a href="https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf" target="_blank" rel="noopener">Part 3 of its AI report, on generative AI training</a>, on May 9, 2025. Its main points:</p>
          <ul>
            <li>Building a training dataset and training a model involve acts of reproduction that need permission or a defense.</li>
            <li>Fair use depends on the facts. Some training uses will qualify and others will not, with weight on how transformative the use is and on harm to the market for the works, including harm from competing AI output.</li>
            <li>Voluntary licensing is developing and should be allowed to develop. The Office did not recommend a compulsory license, and it suggested extended collective licensing as an option if specific markets fail.</li>
          </ul>
          <p>A report from the Office is guidance. Courts decide the cases.</p>
        </article>
        <article class="panel">
          <h2>How is the European Union different?</h2>
          <p>The EU’s Copyright in the Digital Single Market Directive (2019/790) contains two text-and-data-mining exceptions. Article 3 covers research organizations and cultural heritage institutions. Article 4 covers everyone else, including commercial AI developers, and applies only where the use “has not been expressly reserved by their rightholders in an appropriate manner, such as machine-readable means in the case of content made publicly available online.”</p>
          <p>The AI Act builds on that. Under Article 53, providers of general-purpose AI models must have a policy to comply with EU copyright law, must identify and respect Article 4(3) rights reservations, and must publish a summary of the content used for training. Those obligations have applied since August 2, 2025.</p>
          <p>The practical effect: in the EU, reserving your rights in a machine-readable way moves your work out of the exception, and a developer that wants it needs your license. <a href="/learn/machine-readable-licensing-for-ai/">Machine-readable licensing for AI crawlers</a> shows how to publish that reservation.</p>
        </article>
        <article class="panel">
          <h2>What kinds of training licenses exist?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Licensing models in use</caption>
              <thead>
                <tr><th scope="col">Model</th><th scope="col">How it works</th><th scope="col">Examples</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Direct deal</th><td>A rights holder with a large catalog negotiates terms with one developer</td><td>Axel Springer and OpenAI (December 2023); News Corp and OpenAI (May 2024); The New York Times and Amazon (May 2025)</td></tr>
                <tr><th scope="row">Settlement plus license</th><td>Litigation ends in a forward-looking license for a new product</td><td>Universal Music Group and Udio (October 2025); Warner Music Group and Suno (November 2025)</td></tr>
                <tr><th scope="row">Collective license</th><td>An organization licenses many rights holders’ works under one agreement and distributes the fees</td><td>Copyright Clearance Center’s AI rights within its annual corporate license (2024)</td></tr>
                <tr><th scope="row">Opt-in program</th><td>A publisher, label or platform offers its creators the choice to include their works in a deal</td><td>Publisher and stock-library programs that pay contributors for included works</td></tr>
                <tr><th scope="row">Published terms and per-use payment</th><td>The site states its terms in machine-readable form and a crawler accepts and pays automatically</td><td>RSL 1.0 license files (December 2025); Cloudflare’s pay per crawl (July 2025); x402 payments</td></tr>
              </tbody>
            </table>
          </div>
          <p>The first three models suit large catalogs. The last two are how licensing reaches individual creators and small publishers, because the terms are stated once and applied to every request.</p>
        </article>
        <article class="panel">
          <h2>What should a training license cover?</h2>
          <ul>
            <li><strong>Permitted use.</strong> Training, fine-tuning, evaluation, retrieval at answer time, or display in outputs. Each is a separate permission.</li>
            <li><strong>Works covered.</strong> A defined catalog, with a process for adding and removing works.</li>
            <li><strong>Models and term.</strong> Which model versions may be trained, for how long, and what happens to trained models when the license ends.</li>
            <li><strong>Compensation.</strong> A flat fee, a per-work fee, usage-based payment, a revenue share, or a mix, with payment dates.</li>
            <li><strong>Attribution and links.</strong> Whether and how outputs credit or link to the source.</li>
            <li><strong>Output limits.</strong> Restrictions on verbatim reproduction and on outputs that imitate a named creator’s style, voice or likeness.</li>
            <li><strong>Reporting and audit.</strong> What usage data the developer reports and how you can check it.</li>
            <li><strong>Exclusivity and sublicensing.</strong> Whether you can license others, and whether the developer can pass rights on.</li>
            <li><strong>Voice and likeness.</strong> A copyright license does not cover a person’s voice or likeness. Those need their own consent. See <a href="/learn/ai-voice-and-likeness-laws/">AI voice and likeness laws</a>.</li>
          </ul>
          <p>A license is permission, and it leaves ownership where it was. Read the grant language for the words “exclusive,” “perpetual” and “irrevocable,” which change that balance.</p>
        </article>
        <article class="panel">
          <h2>What can an individual creator do today?</h2>
          <ol>
            <li><strong>State your terms where machines read them.</strong> Publish AI usage preferences and, in the EU, a rights reservation on the sites you control.</li>
            <li><strong>Check platform settings.</strong> Many platforms and distributors now offer an AI training setting for the content you upload. Set it deliberately.</li>
            <li><strong>Read the AI clauses in your contracts.</strong> Publishing, label and distribution agreements increasingly say who may license your work for AI uses and how you are paid.</li>
            <li><strong>Keep records that identify your work.</strong> Payment depends on a licensee being able to tell which works are yours. You cannot automate royalties on content you cannot verify.</li>
          </ol>
          <p>Suede’s view is that licensing only scales when ownership data, terms and payment are readable by software. <a href="/programmable-ip/">Programmable IP</a> explains that model, <a href="/royalties/">AI royalties</a> explains how licensed uses turn into payments, and <a href="/agentic-commerce/">agentic commerce</a> covers how agents pay.</p>
          <div class="button-row">
            <a class="button button--primary" href="/programmable-ip/">Read the licensing pillar</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>""",
        "faq_title": "AI training licenses: common questions",
        "faq": [
            ("Is it legal to train AI on copyrighted work without permission?", "In the United States it depends on fair use, which courts decide case by case. Two June 2025 rulings found training generative models on books to be fair use on the facts before them, while a ruling affirmed on appeal in September 2026 rejected fair use for a non-generative legal research tool. In the EU, commercial text and data mining is allowed only where the rights holder has not reserved their rights."),
            ("Did the Anthropic settlement decide that AI training is infringement?", "No. In Bartz v. Anthropic the court ruled in June 2025 that training on books was fair use and that keeping pirated copies in a permanent library was not. The $1.5 billion class settlement, approved on July 20, 2026, resolved the claims over those pirated copies. A settlement sets no legal precedent."),
            ("Can I opt out of AI training?", "In the EU, yes: Article 4(3) of the Copyright in the Digital Single Market Directive lets rights holders reserve their rights, including by machine-readable means, and the AI Act requires general-purpose model providers to respect those reservations. The United States has no statutory opt-out. You can still publish your preferences through robots.txt, Content Signals, RSL and platform settings, and enforce your copyright where a use is not fair."),
            ("How much do AI training licenses pay?", "There is no standard rate. Most direct deals are confidential, and the structures range from flat fees to per-work payments and revenue shares. The one widely reported per-work figure, about $3,000 per book in the Anthropic settlement, is a settlement of infringement claims over pirated copies, so it is a reference point for legal exposure more than a market price."),
            ("Does licensing my work for AI training transfer my copyright?", "No. A license grants permission to use the work on stated terms and leaves ownership with you. Check whether the license is exclusive, how long it lasts, and whether it can be revoked, since those terms determine how much control you keep."),
            ("What is the difference between a training license and a retrieval license?", "A training license covers using works to build or fine-tune a model, after which the works influence its outputs indefinitely. A retrieval license covers fetching works at answer time to ground or quote in a response. Current signaling standards treat them separately, for example the ai-train and ai-input categories in Content Signals and RSL."),
        ],
        "sources": [
            ("U.S. Copyright Office, Copyright and Artificial Intelligence, Part 3: Generative AI Training (pre-publication version, May 9, 2025)", "https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf"),
            ("U.S. Copyright Office fair use index, Bartz v. Anthropic PBC, 787 F. Supp. 3d 1007 (N.D. Cal. 2025)", "https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf"),
            ("U.S. Copyright Office fair use index, Kadrey v. Meta Platforms, Inc., 788 F. Supp. 3d 1028 (N.D. Cal. 2025)", "https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf"),
            ("Ballard Spahr, Third Circuit Addresses Fair Use in AI Training but Leaves Generative AI Questions Unresolved (October 2026)", "https://www.ballardspahr.com/insights/alerts-and-articles/2026/10/third-circuit-addresses-fair-use-in-ai-training-but-leaves-generative-ai-questions-unresolved"),
            ("Congressional Research Service, Generative Artificial Intelligence and Copyright Law (LSB10922)", "https://www.congress.gov/crs-product/LSB10922"),
            ("Directive (EU) 2019/790 on copyright in the Digital Single Market, Articles 3 and 4", "https://eur-lex.europa.eu/eli/dir/2019/790/oj"),
            ("Regulation (EU) 2024/1689 (AI Act), Article 53", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
            ("Music Business Worldwide, Universal and Sony sue Suno for a second time (September 18, 2026)", "https://www.musicbusinessworldwide.com/universal-and-sony-sue-suno-for-a-second-time-claiming-platforms-v6-models-are-the-fruit-of-the-same-poisoned-tree/"),
            ("RSL 1.0 specification (December 10, 2025)", "https://rslstandard.org/rsl"),
            ("Cloudflare, Introducing pay per crawl (July 1, 2025)", "https://blog.cloudflare.com/introducing-pay-per-crawl/"),
        ],
        "related": ["machine-readable-licensing-for-ai", "can-you-copyright-ai-generated-work", "ai-voice-and-likeness-laws"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "machine-readable-licensing-for-ai",
        "title": "Machine-Readable Licensing for AI Crawlers | Suede",
        "description": "How to publish license terms AI crawlers and agents can read: robots.txt, Content Signals, IETF AIPREF, TDMRep, RSL 1.0 and HTTP 402 payments.",
        "keywords": "machine-readable licensing, AI crawlers licensing, Content Signals, RSL 1.0, TDMRep, IETF AIPREF, HTTP 402, AI usage preferences",
        "eyebrow": "Licensing and AI use",
        "crumb": "Machine-readable licensing for AI",
        "h1": "How does machine-readable licensing for AI crawlers and agents work?",
        "lede": "Machine-readable licensing means publishing your usage terms in a format software can read, so an AI crawler or agent learns what it may do with your content, and on what terms, before it takes anything. In 2026 the working toolkit has five parts: robots.txt for crawl access, Content Signals and the IETF’s AI Preferences drafts for stating which AI uses you allow, TDMRep for rights reservations under EU law, RSL 1.0 for license and payment terms, and HTTP 402 payment protocols such as x402 for charging per request.",
        "card": "The 2026 toolkit for telling AI crawlers and agents what they may do and what it costs: robots.txt, Content Signals, IETF AIPREF, TDMRep, RSL 1.0 and HTTP 402 payments, with working examples.",
        "llms": "how robots.txt, Content Signals, the IETF AIPREF drafts, TDMRep, RSL 1.0 and HTTP 402 payment protocols (x402) express AI usage and license terms, with examples and their legal weight",
        "llms_full": "A reference to machine-readable licensing signals as of December 2026: the Robots Exclusion Protocol (RFC 9309) for crawl access; Cloudflare's Content Signals Policy (September 24, 2025) with search, ai-input and ai-train signals; the IETF AIPREF working group's vocabulary and attachment Internet-Drafts; the W3C community group's TDM Reservation Protocol (final report May 10, 2024) for Article 4(3) reservations under Directive (EU) 2019/790; RSL 1.0 (December 10, 2025) for XML license terms, payment types and license-server protocols; and HTTP 402 payments including x402, stewarded by the x402 Foundation at the Linux Foundation since July 14, 2026. Includes robots.txt, TDMRep and RSL examples, the legal effect of each signal in the EU and the United States, and a publishing order for site owners.",
        "takeaways": [
            "robots.txt controls whether a crawler may fetch. It says nothing about what the content may be used for afterward.",
            "Content Signals and the IETF AIPREF drafts add usage preferences: search, AI input and AI training.",
            "RSL 1.0 adds actual license terms and payment types, and TDMRep carries EU rights reservations.",
            "HTTP 402 protocols such as x402 let a crawler or agent pay per request with no account or contract negotiation.",
        ],
        "body": """
        <article class="panel">
          <h2>What problem does machine-readable licensing solve?</h2>
          <p>A human licensee reads your terms page, emails you and signs an agreement. A crawler or an AI agent does none of that. It makes an HTTP request, and whatever it can parse in the response is all it knows about your terms. If your terms exist only as prose, software treats the content as having none.</p>
          <p>Machine-readable licensing closes that gap in three steps: say who may fetch, say what uses are allowed, and say what a permitted use costs and how to pay. Different standards handle each step, and they are designed to be used together.</p>
        </article>
        <article class="panel">
          <h2>Which standards exist in 2026?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Machine-readable access, usage and licensing signals, as of December 21, 2026</caption>
              <thead>
                <tr><th scope="col">Mechanism</th><th scope="col">What it expresses</th><th scope="col">Where it lives</th><th scope="col">Status</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">robots.txt (Robots Exclusion Protocol)</th><td>Which user agents may crawl which paths</td><td><code>/robots.txt</code></td><td>IETF Proposed Standard, RFC 9309 (2022)</td></tr>
                <tr><th scope="row">Content Signals</th><td>Whether content may be used for search, AI input and AI training</td><td>A <code>Content-Signal</code> line in robots.txt</td><td>Policy published by Cloudflare on September 24, 2025, released under CC0</td></tr>
                <tr><th scope="row">IETF AI Preferences (AIPREF)</th><td>A shared vocabulary of AI usage preferences and a way to attach it to content</td><td>HTTP headers and robots.txt</td><td>Internet-Drafts in progress; not yet RFCs</td></tr>
                <tr><th scope="row">TDM Reservation Protocol (TDMRep)</th><td>Whether text-and-data-mining rights are reserved, and where the policy is</td><td><code>/.well-known/tdmrep.json</code>, HTTP headers or HTML meta tags</td><td>W3C Community Group Final Report, May 10, 2024</td></tr>
                <tr><th scope="row">RSL (Really Simple Licensing)</th><td>License terms: permitted and prohibited uses, payment type, where to obtain a license</td><td>An XML file referenced from robots.txt, HTTP headers, HTML or RSS</td><td>Version 1.0 published December 10, 2025</td></tr>
                <tr><th scope="row">HTTP 402 and x402</th><td>That payment is required for this request, and how to pay</td><td>The HTTP response itself</td><td>402 is reserved in RFC 9110; x402 is an open protocol stewarded by the x402 Foundation</td></tr>
              </tbody>
            </table>
          </div>
          <p>One more file is often mentioned alongside these. <a href="/blog/what-is-llms-txt/">llms.txt</a> is a guide that helps language models find and read your key pages. It expresses no permissions and no license.</p>
        </article>
        <article class="panel">
          <h2>How do you state AI usage preferences in robots.txt?</h2>
          <p>Classic robots.txt rules answer one question per crawler: may you fetch this path? The Content Signals Policy adds a second line that states what the fetched content may be used for. It defines three signals: <code>search</code> (building a search index and showing links and snippets), <code>ai-input</code> (feeding content into a model at answer time, as in retrieval-augmented generation) and <code>ai-train</code> (training or fine-tuning models). Each is set to <code>yes</code> or <code>no</code>, and leaving one out neither grants nor restricts permission for that use through the signal.</p>
<pre><code>User-Agent: *
Content-Signal: search=yes, ai-input=yes, ai-train=no
Allow: /</code></pre>
          <p>This example invites search engines and answer engines and declines training. The choice is yours to make in either direction. This site, for example, publishes <code>search=yes, ai-input=yes, ai-train=yes</code>. Whether to block specific crawlers at all is a separate decision, covered in <a href="/blog/should-you-block-ai-crawlers/">should you block AI crawlers?</a></p>
          <p>The IETF’s AI Preferences working group is standardizing the same idea. Its two working drafts define a vocabulary of usage categories and a method for attaching preferences to content through HTTP and robots.txt. Both were still Internet-Drafts when this page was last checked, with the vocabulary draft updated on December 14, 2026.</p>
        </article>
        <article class="panel">
          <h2>How does RSL add license and payment terms?</h2>
          <p>Usage preferences say yes or no. RSL, the Really Simple Licensing standard, says on what terms. An RSL file is XML that scopes a license to some or all of a site’s content, lists the uses it permits or prohibits, and names a payment type. The usage values in version 1.0 are <code>all</code>, <code>ai-all</code>, <code>ai-train</code>, <code>ai-input</code>, <code>ai-index</code> and <code>search</code>. The payment types are <code>purchase</code>, <code>subscription</code>, <code>training</code>, <code>crawl</code>, <code>use</code>, <code>contribution</code>, <code>attribution</code> and <code>free</code>.</p>
<pre><code>&lt;rsl xmlns="https://rslstandard.org/rsl"&gt;
  &lt;content url="/"&gt;
    &lt;license&gt;
      &lt;permits type="usage"&gt;search&lt;/permits&gt;
      &lt;prohibits type="usage"&gt;ai-train&lt;/prohibits&gt;
    &lt;/license&gt;
  &lt;/content&gt;
&lt;/rsl&gt;</code></pre>
          <p>You point crawlers to the file with one line in robots.txt:</p>
<pre><code>License: https://example.com/license.xml</code></pre>
          <p>The same reference can be sent as an HTTP <code>Link</code> header with <code>rel="license"</code>, placed in a page’s HTML, or attached to items in an RSS feed. RSL 1.0 also defines the Open License Protocol, built on OAuth 2.0, through which a crawler obtains a license token from a license server, and a way to present that token when it requests content.</p>
        </article>
        <article class="panel">
          <h2>How does TDMRep reserve rights under EU law?</h2>
          <p>Article 4(3) of the EU’s Copyright in the Digital Single Market Directive lets rights holders take their works out of the commercial text-and-data-mining exception by reserving their rights “in an appropriate manner, such as machine-readable means.” TDMRep is a protocol built for that purpose. A site declares the reservation in a well-known file, an HTTP header or an HTML meta tag, and can link to a policy that says how to obtain a license.</p>
<pre><code>[
  {
    "location": "/",
    "tdm-reservation": 1,
    "tdm-policy": "https://example.com/policies/tdm-policy.json"
  }
]</code></pre>
          <p>The file above, served at <code>/.well-known/tdmrep.json</code>, reserves text-and-data-mining rights for the whole site. The HTTP equivalent is a <code>tdm-reservation: 1</code> response header. The Content Signals Policy takes the same legal position: it states that its restrictions are express reservations of rights under Article 4 of the directive.</p>
        </article>
        <article class="panel">
          <h2>How does a crawler or agent actually pay?</h2>
          <p>HTTP has had a status code for this since the 1990s. <code>402 Payment Required</code> is reserved in the HTTP specification for future use, and several protocols now put it to work. The pattern is the same in each: the client requests a resource, the server answers 402 with a price and payment instructions, the client pays and repeats the request with proof of payment, and the server returns the content.</p>
          <ul>
            <li><strong>x402</strong> is an open protocol for payments over HTTP. The Linux Foundation announced the x402 Foundation in April 2026, and it began operating on July 14, 2026 with 40 member organizations, including payment networks, cloud providers and commerce platforms.</li>
            <li><strong>Pay per crawl</strong>, introduced by Cloudflare on July 1, 2025, lets a site set a price that participating AI crawlers pay per request, using 402 responses. On September 30, 2026 Cloudflare added Pay Per Use, a beta that pays publishers when AI uses their work.</li>
            <li><strong>RSL license servers</strong> issue tokens for paid licenses under the Open License Protocol.</li>
          </ul>
          <p>Suede works on this layer. It runs paid x402 resources on Base mainnet, where agents pay per call in USDC for music, video and image generation. <a href="/agentic-commerce/">Agentic commerce</a> explains how agents discover, authorize and settle those payments. For the full flow, read <a href="/learn/x402-protocol/">how x402 and HTTP 402 payments work</a>, and for the alternatives, <a href="/learn/ai-agent-payment-protocols/">AI agent payment protocols compared</a>.</p>
        </article>
        <article class="panel">
          <h2>Are these signals legally binding?</h2>
          <p>They are technical conventions, and their legal weight depends on where you are.</p>
          <ul>
            <li><strong>In the EU</strong>, a machine-readable rights reservation has direct legal effect. It removes the work from the Article 4 exception, and Article 53 of the AI Act requires providers of general-purpose AI models to identify and comply with such reservations.</li>
            <li><strong>In the United States</strong>, the signals work as notice. They make your terms known, support contract and copyright arguments, and inform how a court views a crawler’s conduct. Compliance with robots.txt itself is voluntary, as RFC 9309 states: the rules are not a form of access authorization.</li>
            <li><strong>Everywhere</strong>, signals are strongest when paired with enforcement at the server: bot management that blocks crawlers which ignore the stated terms, and payment or license checks before content is returned.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>What should a creator or publisher publish first?</h2>
          <ol>
            <li><strong>Decide your position.</strong> Choose yes or no for search, AI input and AI training. Visibility in AI answers and compensation for training are different goals, and the signals let you treat them differently.</li>
            <li><strong>Add Content Signals to robots.txt.</strong> One line states all three preferences.</li>
            <li><strong>Add a TDM reservation if you reserve rights in the EU.</strong> Publish <code>tdmrep.json</code> or the header.</li>
            <li><strong>Publish an RSL file when you have terms to offer.</strong> Start with permitted and prohibited uses, and add payment when you are ready to license.</li>
            <li><strong>Enforce at the edge.</strong> Configure your host or CDN to act on crawlers that ignore your terms.</li>
            <li><strong>Keep ownership records behind the terms.</strong> A license offer is only as good as your ability to show the work is yours to license.</li>
          </ol>
          <p>If you publish through platforms, your own site may not be where your work lives. Use each platform’s AI settings, and keep a record of the choices you made. For how terms, ownership data and payment combine into one system, read <a href="/programmable-ip/">programmable IP</a>. For the law behind training permissions, see <a href="/learn/ai-training-data-licensing/">AI training data licensing</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="/programmable-ip/">Read the licensing pillar</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>""",
        "faq_title": "Machine-readable licensing: common questions",
        "faq": [
            ("Is robots.txt a license?", "No. robots.txt tells crawlers which paths they may fetch. It says nothing about what fetched content may be used for, and RFC 9309 states that its rules are not a form of access authorization. Usage preferences and license terms are expressed with additional signals such as Content Signals, TDMRep and RSL."),
            ("What is the difference between Content Signals and RSL?", "Content Signals state yes-or-no preferences for three uses, search, AI input and AI training, in a single robots.txt line. RSL is a fuller license format: an XML file that lists permitted and prohibited uses, names a payment type such as subscription, per-crawl or attribution, and points to a server where a license can be obtained."),
            ("Do AI companies have to obey these signals?", "In the EU, a machine-readable rights reservation takes a work out of the commercial text-and-data-mining exception, and the AI Act requires general-purpose model providers to respect it. In the United States the signals act as notice of your terms, and compliance with robots.txt is voluntary. Server-side enforcement makes any signal more effective."),
            ("Does llms.txt control AI training?", "No. llms.txt is a guide that points language models to a site's most useful pages in a clean format. It grants and reserves nothing. Use Content Signals, TDMRep or RSL to state what AI systems may do with your content."),
            ("What is HTTP 402 used for?", "402 Payment Required is an HTTP status code reserved for payment. Protocols such as x402 and Cloudflare's pay per crawl use it so a server can quote a price for a request and a crawler or agent can pay and retry automatically, with no account setup or negotiation."),
            ("Can I use these standards if I do not run my own website?", "Partly. The signals described here are published at the site level, so they apply where you control the domain. On platforms you rely on the platform's own AI settings. For individual files, provenance metadata and registry records can carry a rights statement with the work itself."),
        ],
        "sources": [
            ("IETF, RFC 9309: Robots Exclusion Protocol", "https://www.rfc-editor.org/rfc/rfc9309"),
            ("Cloudflare, Giving users choice with Cloudflare’s new Content Signals Policy (September 24, 2025)", "https://blog.cloudflare.com/content-signals-policy/"),
            ("Content Signals", "https://contentsignals.org/"),
            ("IETF AI Preferences (aipref) working group", "https://datatracker.ietf.org/wg/aipref/about/"),
            ("IETF Internet-Draft, A Vocabulary For Expressing AI Usage Preferences (draft-ietf-aipref-vocab)", "https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/"),
            ("W3C Community Group Final Report, TDM Reservation Protocol (May 10, 2024)", "https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/"),
            ("RSL 1.0 specification (December 10, 2025)", "https://rslstandard.org/rsl"),
            ("IETF, RFC 9110: HTTP Semantics, section 15.5.3 (402 Payment Required)", "https://www.rfc-editor.org/rfc/rfc9110#section-15.5.3"),
            ("Linux Foundation, operational launch of the x402 Foundation (July 14, 2026)", "https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications"),
            ("Cloudflare, Introducing pay per crawl (July 1, 2025)", "https://blog.cloudflare.com/introducing-pay-per-crawl/"),
            ("Cloudflare, Pay Per Use (September 30, 2026)", "https://blog.cloudflare.com/pay-per-use/"),
            ("Directive (EU) 2019/790 on copyright in the Digital Single Market, Article 4", "https://eur-lex.europa.eu/eli/dir/2019/790/oj"),
            ("llms.txt proposal", "https://llmstxt.org/"),
        ],
        "related": ["ai-training-data-licensing", "c2pa-content-credentials", "music-royalties-explained"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "ai-voice-and-likeness-laws",
        "title": "Is AI Voice Cloning Legal? Voice and Likeness Laws | Suede",
        "description": "Which laws protect your voice and likeness from AI cloning in 2026: state digital replica statutes, the TAKE IT DOWN Act, the NO FAKES bill and the EU.",
        "keywords": "AI voice and likeness laws, digital replica laws, NO FAKES Act status, ELVIS Act, TAKE IT DOWN Act, right of publicity AI, deepfake laws by state",
        "eyebrow": "Identity",
        "crumb": "AI voice and likeness laws",
        "h1": "Which laws protect your voice and likeness from AI cloning?",
        "lede": "In the United States, state law does most of the work of protecting your voice and face from AI cloning: right-of-publicity law, plus digital replica statutes led by Tennessee, California, New York and Illinois. The federal TAKE IT DOWN Act covers intimate imagery, and consumer-protection and trademark law cover deception and false endorsement. As of December 21, 2026, no single federal law gives every person a right over AI copies of themselves; the NO FAKES Act cleared the Senate Judiciary Committee in June 2026 and has not been enacted. In the EU, the AI Act requires deepfakes to be disclosed.",
        "card": "A jurisdiction-by-jurisdiction reference: the ELVIS Act, California, New York and Illinois digital replica statutes, the TAKE IT DOWN Act, where the NO FAKES Act stands, and the EU deepfake disclosure duty.",
        "llms": "U.S. state digital replica statutes (Tennessee, California, New York, Illinois, Washington), the federal TAKE IT DOWN Act, the status of the NO FAKES Act, EU AI Act deepfake disclosure, and practical steps after a clone appears",
        "llms_full": "A reference to voice and likeness law as of December 21, 2026. No general federal digital-replica right exists in the United States; the NO FAKES Act of 2026 (S. 4591 / H.R. 8915) was approved by the Senate Judiciary Committee on June 18, 2026 and has not been enacted. The TAKE IT DOWN Act (Pub. L. 119-12, signed May 19, 2025) criminalizes publishing nonconsensual intimate imagery, including AI-generated forgeries, and requires covered platforms to remove it within 48 hours of a valid request, enforced by the FTC since May 19, 2026. State law covers Tennessee's ELVIS Act (effective July 1, 2024), California AB 2602 and AB 1836 (effective January 1, 2025), New York's Civil Rights Law §§ 50, 51 and 50-f and General Business Law § 396-b, Illinois Public Act 103-0836 and Washington SSB 5886 (effective June 11, 2026). Also covers Article 50(4) of the EU AI Act, why copyright does not protect a voice, and what to do when a clone appears.",
        "takeaways": [
            "There is no general federal right over digital replicas yet. The NO FAKES Act remains a bill.",
            "State law does the work: Tennessee, California, New York and Illinois have statutes aimed at AI replicas of voice and likeness.",
            "The TAKE IT DOWN Act requires covered platforms to remove nonconsensual intimate imagery, including AI-generated imagery, within 48 hours of a valid request.",
            "Copyright protects a recording of your voice. It does not protect the voice itself.",
        ],
        "body": """
        <article class="panel">
          <h2>Is there a federal law against AI voice or likeness cloning?</h2>
          <p>There is no general one. Several federal laws reach specific situations:</p>
          <ul>
            <li><strong>TAKE IT DOWN Act</strong> (Public Law 119-12, signed May 19, 2025). It makes it a federal crime to knowingly publish nonconsensual intimate imagery, including AI-generated “digital forgeries,” and it requires covered platforms to remove such imagery after a valid request.</li>
            <li><strong>Lanham Act, section 43(a)</strong>. Using someone’s identity in a way that falsely suggests they endorse a product can be false endorsement. The Ninth Circuit applied it to a sound-alike of Tom Waits in <em>Waits v. Frito-Lay</em> (1992).</li>
            <li><strong>Telephone Consumer Protection Act</strong>. The Federal Communications Commission ruled on February 8, 2024 that AI-generated voices in robocalls are “artificial” voices under the Act, so they need the called party’s prior consent.</li>
            <li><strong>FTC Act</strong>. The Federal Trade Commission treats deceptive impersonation as an unfair or deceptive practice.</li>
          </ul>
          <p>The U.S. Copyright Office examined the gaps in <a href="https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-1-Digital-Replicas-Report.pdf" target="_blank" rel="noopener">Part 1 of its AI report</a> (July 31, 2024) and recommended a new federal law covering digital replicas of all individuals, whether or not they are famous.</p>
        </article>
        <article class="panel">
          <h2>Which state laws address digital replicas?</h2>
          <p>Most U.S. states recognize a right of publicity, by statute or common law, that stops others from using your name or likeness commercially without consent. Since 2024, several states have updated those laws for AI.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>State laws aimed at AI replicas of voice and likeness</caption>
              <thead>
                <tr><th scope="col">State and law</th><th scope="col">What it does</th><th scope="col">In effect</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Tennessee: ELVIS Act (Tenn. Code Ann. § 47-25-1101 et seq.)</th><td>Adds voice to the protected name, photograph and likeness. Covers simulated voices. Reaches people who distribute a tool whose primary purpose is producing a particular, identifiable person’s voice or likeness, knowing that the use is not authorized. Civil action and a Class A misdemeanor.</td><td>July 1, 2024</td></tr>
                <tr><th scope="row">California: AB 2602 (Labor Code § 927)</th><td>Makes a contract term unenforceable when it lets a digital replica replace work the person would have done, does not describe the intended uses with reasonable specificity, and was agreed without a lawyer or union representation.</td><td>January 1, 2025</td></tr>
                <tr><th scope="row">California: AB 1836 (Civil Code § 3344.1)</th><td>Requires consent from the estate to use a digital replica of a deceased personality in an audiovisual work or sound recording. Damages are the greater of $10,000 or actual damages.</td><td>January 1, 2025</td></tr>
                <tr><th scope="row">New York: Civil Rights Law §§ 50, 51 and 50-f</th><td>Bars use of a living person’s name, portrait, picture or voice for advertising or trade without written consent. Section 50-f covers digital replicas of deceased performers and was amended by a law signed December 11, 2025.</td><td>In force; 2025 amendment effective on signing</td></tr>
                <tr><th scope="row">New York: General Business Law § 396-b</th><td>Requires a conspicuous disclosure when an advertisement uses a “synthetic performer.” Civil penalty of $1,000 for a first violation and $5,000 after that.</td><td>June 2026 (180 days after signing on December 11, 2025)</td></tr>
                <tr><th scope="row">Illinois: Public Act 103-0836 (HB 4875)</th><td>Amends the Right of Publicity Act to cover unauthorized digital replicas of a person’s voice, image or likeness.</td><td>January 1, 2025</td></tr>
                <tr><th scope="row">Illinois: Digital Voice and Likeness Protection Act (HB 4762)</th><td>Limits contract terms that would let a digital replica replace a person’s own work, with similar safeguards to California’s.</td><td>Signed August 9, 2024</td></tr>
                <tr><th scope="row">Washington: SSB 5886</th><td>Extends the state’s personality rights law to a person’s forged digital likeness.</td><td>June 11, 2026</td></tr>
              </tbody>
            </table>
          </div>
          <p>California’s long-standing publicity statute, Civil Code § 3344, also protects a living person’s name, voice, signature, photograph and likeness against commercial use without consent, with minimum damages of $750. The laws differ on who is protected, whether protection continues after death, and which uses are exempt, so the answer to any specific question depends on the state.</p>
        </article>
        <article class="panel">
          <h2>What would the NO FAKES Act change?</h2>
          <p>The Nurture Originals, Foster Art, and Keep Entertainment Safe (NO FAKES) Act would create the first federal right in a person’s voice and visual likeness against unauthorized digital replicas. It was introduced in 2025 as S. 1367 and H.R. 2794 and reintroduced in revised form on May 20, 2026 as S. 4591 and H.R. 8915. The Senate Judiciary Committee approved it on June 18, 2026. It had not received a floor vote or been enacted when this page was last checked on December 21, 2026.</p>
          <p>As revised, the bill would:</p>
          <ul>
            <li>give each individual a licensable right in digital replicas of their voice and visual likeness;</li>
            <li>set up a notice-and-takedown system for online services, with a counter-notice process for uploaders and penalties for knowing misrepresentation;</li>
            <li>exempt certain uses, including specified uses by libraries and archives;</li>
            <li>preempt state claims over digital replicas in expressive works, while keeping state statutes and common law in existence on January 2, 2025, and state laws on sexually explicit and election-related replicas.</li>
          </ul>
          <p>Until a bill like this is enacted, state law and the federal laws above are what apply.</p>
        </article>
        <article class="panel">
          <h2>What does the TAKE IT DOWN Act require of platforms?</h2>
          <p>Covered platforms, meaning public websites and apps that primarily host user-generated content, must provide a way for a person to report an intimate image published without consent. After a valid request, the platform must remove the image within 48 hours and make reasonable efforts to remove known identical copies. The law covers both real images and realistic AI-generated ones.</p>
          <p>The criminal provisions took effect when the law was signed. Platforms had one year to set up the removal process, and the Federal Trade Commission began enforcing that requirement on May 19, 2026. A failure to comply is treated as an unfair or deceptive practice under the FTC Act.</p>
        </article>
        <article class="panel">
          <h2>What applies in the European Union?</h2>
          <p>The EU approaches the problem through transparency and data protection.</p>
          <ul>
            <li><strong>AI Act, Article 50(4).</strong> Anyone who deploys an AI system to generate or manipulate image, audio or video content that is a deepfake must disclose that the content is artificially generated or manipulated. For evidently artistic, creative, satirical or fictional works, the disclosure can be made in a way that does not spoil the work. Article 50 applies from August 2, 2026, with fines of up to €15 million or 3% of worldwide annual turnover.</li>
            <li><strong>GDPR.</strong> A person’s voice and face are personal data, so collecting them and using them to build a model needs a lawful basis.</li>
            <li><strong>National law.</strong> Member states protect image and personality rights under their own laws, which vary.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Does copyright protect your voice or face?</h2>
          <p>No. Copyright protects works, such as a specific sound recording or photograph. It does not protect a voice or a face as such. The Ninth Circuit put it plainly in <em>Midler v. Ford Motor Co.</em> (1988): “A voice is not copyrightable.” Bette Midler still prevailed: the court held that deliberately imitating a widely known singer’s distinctive voice to sell a product is actionable under California common law, and a jury later awarded her $400,000 against Ford’s advertising agency, Young &amp; Rubicam.</p>
          <p>That is why voice and likeness are handled by publicity, privacy and consumer-protection law, and why a license to use your recordings does not by itself give anyone the right to clone your voice.</p>
        </article>
        <article class="panel">
          <h2>What can you do if someone clones your voice or likeness?</h2>
          <ol>
            <li><strong>Preserve the evidence.</strong> Save the content, the URL, the account, and the date and time. Keep the original files where you can.</li>
            <li><strong>Identify which law fits.</strong> Commercial use points to right of publicity and false endorsement. Intimate imagery points to the TAKE IT DOWN Act and state criminal law. Fraud points to consumer-protection law and the police.</li>
            <li><strong>Use the platform’s process.</strong> Major platforms run reporting channels for impersonation and synthetic media. For intimate imagery, covered platforms must act within 48 hours of a valid request.</li>
            <li><strong>Check your contracts.</strong> Recording, publishing, acting and influencer agreements may already address digital replicas and AI training.</li>
            <li><strong>Get advice for your state.</strong> Remedies, deadlines and exemptions differ, so a lawyer licensed where you live is the right next call for a serious case.</li>
            <li><strong>Document your authentic work.</strong> Dated records of your real recordings and images make it easier to show what is yours and what is an imitation.</li>
          </ol>
          <p>The legal tools are one half of protection. The other half is infrastructure: consent that is recorded, identity that can be verified, and licenses that state what a voice model may be used for. Suede’s approach is set out in <a href="/ai-voice-protection/">AI voice protection</a>, <a href="/ai-likeness-protection/">AI likeness protection</a> and the <a href="/human-authenticity-layer/">human authenticity layer</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="/ai-voice-protection/">Read the voice protection pillar</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>""",
        "faq_title": "Voice and likeness law: common questions",
        "faq": [
            ("Is it illegal to clone someone's voice with AI?", "It depends on the use and the place. Using a cloned voice commercially without consent violates right-of-publicity law in many U.S. states, and Tennessee, California, New York and Illinois have statutes aimed at AI replicas. Using a clone to defraud, to make robocalls without consent, or to create intimate imagery breaks other laws. No single federal statute covers every case."),
            ("Has the NO FAKES Act passed?", "No. The revised NO FAKES Act was reintroduced on May 20, 2026 as S. 4591 and H.R. 8915, and the Senate Judiciary Committee approved it on June 18, 2026. It had not received a floor vote or been signed into law as of December 21, 2026."),
            ("Does the ELVIS Act apply outside Tennessee?", "The ELVIS Act is Tennessee law. It protects individuals under Tennessee's personal rights statute, and whether it reaches a particular out-of-state use depends on the connection to Tennessee and on choice-of-law rules. Other states have their own statutes, and their terms differ."),
            ("Can a contract give a studio the right to use my digital replica?", "Yes, with limits in some states. In California and Illinois, a contract term that lets a digital replica replace work you would have performed is unenforceable if it both lacks a reasonably specific description of the intended uses and was agreed without a lawyer or union representing you. Read any digital replica or AI clause closely before signing."),
            ("Do these laws protect people who are not famous?", "Mostly yes. Tennessee's statute protects every individual, California's Civil Code § 3344 protects any person, and the TAKE IT DOWN Act protects anyone depicted in nonconsensual intimate imagery. Fame affects the size of a damages claim more than the existence of the right."),
            ("How fast must a platform remove an intimate deepfake?", "Within 48 hours of receiving a valid removal request. The TAKE IT DOWN Act requires covered platforms to remove the reported image and make reasonable efforts to remove known identical copies, and the Federal Trade Commission has enforced that requirement since May 19, 2026."),
        ],
        "sources": [
            ("U.S. Copyright Office, Copyright and Artificial Intelligence, Part 1: Digital Replicas (July 31, 2024)", "https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-1-Digital-Replicas-Report.pdf"),
            ("TAKE IT DOWN Act, Public Law 119-12 (S. 146)", "https://www.govinfo.gov/app/details/PLAW-119publ12"),
            ("Federal Trade Commission, FTC begins enforcing the TAKE IT DOWN Act (May 2026)", "https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-begins-enforcing-take-it-down-act"),
            ("NO FAKES Act of 2026, S. 4591 (introduced May 20, 2026)", "https://www.govinfo.gov/app/details/BILLS-119s4591is"),
            ("Tennessee ELVIS Act, Public Chapter 588 (2024)", "https://publications.tnsosfiles.com/acts/113/pub/pc0588.pdf"),
            ("California AB 2602 (2024), Labor Code § 927", "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB2602"),
            ("California AB 1836 (2024), Civil Code § 3344.1", "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB1836"),
            ("New York Senate Bill S8420A (2025), General Business Law § 396-b", "https://www.nysenate.gov/legislation/bills/2025/S8420/amendment/A"),
            ("Illinois Public Act 103-0836", "https://ilga.gov/Legislation/publicacts/view/103-0836"),
            ("Cooley, Washington expands its personality rights law to cover forged digital likenesses (April 2026)", "https://www.cooley.com/news/insight/2026/2026-04-06-washington-state-expands-personality-rights-law-to-cover-ai-generated-deepfakes"),
            ("Federal Communications Commission, declaratory ruling on AI-generated voices in robocalls (February 8, 2024)", "https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal"),
            ("Regulation (EU) 2024/1689 (AI Act), Articles 50 and 99", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
            ("Midler v. Ford Motor Co., 849 F.2d 460 (9th Cir. 1988)", "https://law.justia.com/cases/federal/appellate-courts/F2/849/460/37485/"),
            ("Midler v. Young & Rubicam, 944 F.2d 909 (9th Cir. 1991), recording the 1989 jury award", "https://law.resource.org/pub/us/case/reporter/F2/944/944.F2d.909.90-55028.90-55027.html"),
        ],
        "related": ["ai-training-data-licensing", "ai-watermarking-vs-provenance", "can-you-copyright-ai-generated-work"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "music-royalties-explained",
        "title": "Music Royalty Types Explained: Who Collects What | Suede",
        "description": "Every song has two copyrights and several royalty streams. See each royalty type, who collects it in the U.S., 2026 rates, and where to register.",
        "keywords": "music royalty types, mechanical royalties, performance royalties, SoundExchange, The MLC, performing rights organizations, sync licensing, music publishing royalties",
        "eyebrow": "Royalties",
        "crumb": "Music royalty types explained",
        "h1": "What are the types of music royalties, and who collects each one?",
        "lede": "Every recorded song contains two copyrights, the composition and the sound recording, and each earns its own royalties. In the United States, performance royalties for the composition are collected by performing rights organizations, mechanical royalties from streaming and downloads by The MLC, and digital performance royalties for the recording on non-interactive services by SoundExchange. Royalties for the recording on interactive streaming and sales are paid through your label or distributor. Each collector pays only the people registered with it.",
        "card": "Two copyrights, six royalty streams and four kinds of collector. Which royalty is which, who collects it in the United States, how 2026 rates are set, and the registrations that get you paid.",
        "llms": "the composition and sound recording copyrights, performance, mechanical, digital performance, master and sync royalties, who collects each in the United States, 2026 statutory rates, and where creators must register",
        "llms_full": "A reference to U.S. music royalties. Every track has two copyrights: the composition (songwriters and publishers) and the sound recording (artists and labels). Performance royalties for compositions are collected by performing rights organizations (ASCAP, BMI, SESAC, GMR); mechanical royalties for interactive streaming and downloads by The MLC under the blanket license created by the Music Modernization Act (since January 1, 2021); digital performance royalties for recordings on non-interactive services by SoundExchange, split 50% rights owner, 45% featured artist and 5% non-featured performers under 17 U.S.C. § 114(g); master royalties through labels and distributors; and sync fees by direct license. Covers 2026 statutory mechanical rates (13.1 cents per physical or download copy, rising to 13.6 cents in 2027; 15.3% headline rate for interactive streaming in 2026), the absence of a sound recording royalty on U.S. AM/FM radio, registration steps, and how licensed AI music fits.",
        "takeaways": [
            "A song has two copyrights: the composition (writers and publishers) and the sound recording (artists and labels).",
            "Performance royalties go through a PRO, streaming mechanicals through The MLC, and non-interactive digital performance royalties through SoundExchange.",
            "Your distributor pays you for the recording only. Composition royalties arrive through separate registrations.",
            "The 2026 statutory mechanical rate for physical copies and downloads is 13.1 cents per song, rising to 13.6 cents on January 1, 2027.",
        ],
        "body": """
        <article class="panel">
          <h2>What are the two copyrights in every song?</h2>
          <p>A recorded track is two works at once, and U.S. copyright law treats them separately.</p>
          <ul>
            <li><strong>The composition</strong> (the musical work) is the melody, harmony and lyrics. It belongs to the songwriters and, by contract, their publishers.</li>
            <li><strong>The sound recording</strong> (the master) is one particular recorded performance of that composition. It belongs to the performing artists or, by contract, a label.</li>
          </ul>
          <p>If you write and record your own song, you hold both. A cover version creates a new sound recording of someone else’s composition. Every royalty below attaches to one copyright or the other, which is why one stream of a track can generate several separate payments to different people.</p>
        </article>
        <article class="panel">
          <h2>What are the main types of music royalties?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Music royalty types in the United States</caption>
              <thead>
                <tr><th scope="col">Royalty</th><th scope="col">Copyright</th><th scope="col">Triggered by</th><th scope="col">Collected by</th><th scope="col">Paid to</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Performance royalty</th><td>Composition</td><td>Public performance: radio, TV, live venues, businesses, streaming</td><td>Performing rights organizations: ASCAP, BMI, SESAC, GMR</td><td>Songwriters and publishers</td></tr>
                <tr><th scope="row">Mechanical royalty (digital)</th><td>Composition</td><td>Interactive streams and downloads</td><td>The MLC, under the blanket license</td><td>Publishers and self-administered songwriters</td></tr>
                <tr><th scope="row">Mechanical royalty (physical)</th><td>Composition</td><td>CDs, vinyl and other physical copies</td><td>Paid by the label to the publisher, directly or through an agent</td><td>Publishers, who pay songwriters</td></tr>
                <tr><th scope="row">Digital performance royalty</th><td>Sound recording</td><td>Non-interactive digital services: internet radio, satellite radio, cable music channels</td><td>SoundExchange</td><td>Rights owners, featured artists and non-featured performers</td></tr>
                <tr><th scope="row">Master royalty</th><td>Sound recording</td><td>Interactive streams, downloads and physical sales</td><td>Label or distributor, under direct licenses with each service</td><td>Artists and labels, per contract</td></tr>
                <tr><th scope="row">Sync fee</th><td>Both</td><td>Use of music with picture: film, TV, ads, games, online video</td><td>Negotiated directly: a sync license for the composition and a master use license for the recording</td><td>Publishers and songwriters; labels and artists</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>Who collects each royalty in the United States?</h2>
          <ul>
            <li><strong>Performing rights organizations (PROs).</strong> ASCAP, BMI, SESAC and Global Music Rights license the public performance of compositions and pay songwriters and publishers. The writer’s share is paid directly to the writer and the publisher’s share to the publisher. A songwriter joins one PRO.</li>
            <li><strong>The Mechanical Licensing Collective (The MLC).</strong> Created under the Music Modernization Act of 2018, The MLC has administered the blanket mechanical license for U.S. interactive streaming and download services since January 1, 2021. Services pay The MLC, which matches usage to registered works and pays publishers, administrators and self-administered songwriters. Membership is free.</li>
            <li><strong>SoundExchange.</strong> It collects the statutory royalties that non-interactive digital services pay for sound recordings. Under 17 U.S.C. § 114(g), it pays 50% to the owner of the recording, 45% to the featured artist, and 5% to non-featured musicians and vocalists through a fund run by their unions.</li>
            <li><strong>Labels and distributors.</strong> They license recordings to interactive services and stores and pass on the master royalties under your contract or distribution terms.</li>
            <li><strong>Publishers and publishing administrators.</strong> They register your compositions worldwide, collect from PROs, The MLC and foreign societies, and pay you your share.</li>
          </ul>
          <p>One gap is specific to the United States. AM/FM radio pays performance royalties for the composition and pays nothing for the sound recording. The American Music Fairness Act, a bill in the 119th Congress (S. 326 and H.R. 861), would create that right. Outside the United States, radio and public performance of recordings generate “neighbouring rights” royalties collected by local societies.</p>
        </article>
        <article class="panel">
          <h2>How are the rates set?</h2>
          <ul>
            <li><strong>Mechanical royalties</strong> are set by the Copyright Royalty Board. For 2026 the rate for physical copies and permanent downloads is 13.1 cents per song, or 2.52 cents per minute of playing time for songs over five minutes, whichever is larger. For 2027 they rise to 13.6 cents and 2.62 cents per minute. For interactive streaming, the headline rate for 2026 is 15.3% of a service’s revenue, inside a formula with minimums, from which performance royalties are deducted.</li>
            <li><strong>Non-interactive digital performance royalties</strong> for recordings are also set by the Copyright Royalty Board, as per-performance or percentage-of-revenue rates depending on the type of service.</li>
            <li><strong>Performance royalties</strong> for compositions are negotiated between the PROs and licensees. ASCAP and BMI operate under long-standing consent decrees with the Department of Justice, with a federal court available to set a rate when the parties cannot agree.</li>
            <li><strong>Master royalties and sync fees</strong> are set by negotiation in the open market.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>Where do you need to be registered to get paid?</h2>
          <p>An independent artist who writes and records needs a registration for each stream. Missing one means the money for that stream is collected and held without a payee.</p>
          <ol>
            <li><strong>Join a PRO as a songwriter</strong>, and register each composition with its writers and shares. If you have no publisher, check how your PRO pays the publisher’s share: BMI pays it to the writer when a work has no publisher.</li>
            <li><strong>Join The MLC</strong> if you administer your own publishing, and register your works there. If you use a publisher or publishing administrator, they do this for you.</li>
            <li><strong>Register with SoundExchange</strong> both as the featured artist and, if you own your masters, as the rights owner.</li>
            <li><strong>Deliver through a distributor</strong> with complete metadata: writers, performers, and an ISRC for each recording.</li>
            <li><strong>Sign a split sheet for every song</strong> so the shares you register match what your collaborators register.</li>
            <li><strong>Register the copyrights.</strong> The Copyright Office accepts the composition and the recording on one application when the copyright claimant for both is the same.</li>
          </ol>
          <p>Two identifiers hold this together. The ISRC identifies a specific recording. The ISWC identifies a composition. Royalty systems match usage reports to works using those codes and the names attached to them.</p>
        </article>
        <article class="panel">
          <h2>Why do royalties go unclaimed?</h2>
          <p>Because the data does not line up. A stream is reported against a recording. To pay the songwriters, a collector has to connect that recording to the right composition and the right people. Payments stall when a work was never registered, when writers’ shares add up to more or less than 100%, when names or identifiers are entered inconsistently, or when collaborators registered conflicting splits.</p>
          <p>The fix is unglamorous: agree the splits in writing at the session, register the same data everywhere, and keep a dated record of who contributed. <a href="/learn/how-to-document-your-creative-process/">How to document your creative process</a> covers the record-keeping. Suede IP Registry adds a public record at the point of creation: a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. Royalty collection still runs through the organizations above.</p>
        </article>
        <article class="panel">
          <h2>How does AI change music royalties?</h2>
          <p>The existing streams stay as they are. What AI adds is new licensed uses, such as training a music model on a catalog or generating tracks in a named artist’s style with consent, and those are paid under negotiated licenses. The settlements and licenses that Universal Music Group reached with Udio, and Warner Music Group reached with Udio and Suno, in late 2025 are the first large examples. AI royalties are not one new statutory royalty category. They are contract terms, and they depend on the same thing every royalty depends on: knowing whose work was used.</p>
          <p>That is the subject of Suede’s <a href="/royalties/">AI royalties</a> pillar, which explains what has to be true before a royalty can be automated. For the licensing side, see <a href="/learn/ai-training-data-licensing/">AI training data licensing</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/royalties/">Read the AI royalties pillar</a>
          </div>
        </article>""",
        "faq_title": "Music royalties: common questions",
        "faq": [
            ("What is the difference between mechanical and performance royalties?", "Both are paid for the composition. A performance royalty is paid when a song is performed publicly, including on radio, in venues and on streaming services, and is collected by a performing rights organization. A mechanical royalty is paid when a song is reproduced, as a stream, download or physical copy, and for U.S. streaming and downloads it is collected by The MLC."),
            ("Does SoundExchange collect the same money as ASCAP or BMI?", "No. SoundExchange collects royalties for the sound recording when it is played on non-interactive digital services such as internet and satellite radio, and pays artists and rights owners. ASCAP and BMI collect performance royalties for the composition and pay songwriters and publishers. A performing songwriter should be registered with both kinds of organization."),
            ("Do I need The MLC if I already have a distributor?", "Yes, if you write your own songs and have no publisher or publishing administrator. A distributor pays you the master royalties for your recording. Mechanical royalties for the composition from U.S. streaming are paid through The MLC, so self-administered songwriters need to join and register their works there."),
            ("Who gets paid when a song plays on U.S. AM/FM radio?", "The songwriters and publishers, through their performing rights organizations. U.S. law provides no performance royalty for the sound recording on AM/FM radio, so the performing artist and label are not paid for that airplay. Digital and satellite radio do pay for the recording, through SoundExchange."),
            ("What is a split sheet?", "A split sheet is a signed document that lists everyone who contributed to a song, their roles, and each person's ownership percentage. Collaborators use it as the shared reference when they register the work with performing rights organizations, The MLC, publishers and distributors."),
            ("What are ISRC and ISWC codes?", "An ISRC (International Standard Recording Code) identifies one specific sound recording. An ISWC (International Standard Musical Work Code) identifies a composition. Royalty systems use the two codes to connect a played recording to the song it embodies and to the people who should be paid."),
        ],
        "sources": [
            ("U.S. Copyright Office, What Musicians Should Know about Copyright", "https://www.copyright.gov/engage/musicians/"),
            ("U.S. Copyright Office, Music Modernization Act", "https://www.copyright.gov/music-modernization/"),
            ("U.S. Copyright Office, Circular 56A: Copyright Registration of Musical Compositions and Sound Recordings", "https://www.copyright.gov/circs/circ56a.pdf"),
            ("17 U.S.C. chapter 1 (§§ 114, 115)", "https://www.copyright.gov/title17/92chap1.html"),
            ("Copyright Royalty Board, cost of living adjustment to royalty rates for making and distributing phonorecords, Federal Register (December 1, 2025)", "https://www.govinfo.gov/content/pkg/FR-2025-12-01/html/2025-21695.htm"),
            ("Copyright Royalty Board, 2027 royalty rate adjustment, Federal Register (November 27, 2026)", "https://www.govinfo.gov/content/pkg/FR-2026-11-27/html/2026-24124.htm"),
            ("BMI, how royalties are split between songwriters and publishers", "https://www.bmi.com/faq/entry/how_does_bmi_split_royalties_between_songwriters_and_publishers"),
            ("37 CFR § 385.21: royalty rates and calculations for interactive streaming", "https://www.ecfr.gov/current/title-37/chapter-III/subchapter-E/part-385/subpart-C/section-385.21"),
            ("The Mechanical Licensing Collective (The MLC)", "https://www.themlc.com/"),
            ("SoundExchange", "https://www.soundexchange.com/"),
            ("American Music Fairness Act, S. 326, 119th Congress", "https://www.govinfo.gov/app/details/BILLS-119s326is"),
        ],
        "related": ["how-to-document-your-creative-process", "ai-training-data-licensing", "copyright-registration-vs-proof-of-creation"],
    },
]
