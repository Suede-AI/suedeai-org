"""Learn explainers, part A: copyright and AI, registration, documentation,
C2PA Content Credentials, and watermarking. See build_learn.py."""

REGISTRY_BOUNDARY = (
    "Suede IP Registry records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. "
    "It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties."
)

PAGES_A = [
    # ------------------------------------------------------------------
    {
        "slug": "can-you-copyright-ai-generated-work",
        "title": "Can You Copyright AI-Generated Work? Art & Music | Suede",
        "description": "U.S. copyright protects human authorship. See what you can register when AI is involved, what to disclose, and how the key cases were decided.",
        "keywords": "copyright AI-generated work, AI copyright registration, human authorship requirement, Thaler v. Perlmutter, Copyright Office AI guidance, AI-assisted work",
        "eyebrow": "Copyright and AI",
        "crumb": "Can you copyright AI-generated work?",
        "h1": "Can you copyright AI-generated work?",
        "lede": "In the United States, material generated entirely by an AI system cannot be registered for copyright, because copyright protects human authorship. A work that combines your own expression with AI-generated material can be registered for the human part: the text you wrote, the edits you made, and the way you selected and arranged the pieces. The U.S. Copyright Office set out that position in its January 2025 report on copyrightability, and in March 2026 the Supreme Court declined to review the appeals court ruling that upheld the human-authorship rule.",
        "card": "U.S. copyright protects human authorship. What you can register when AI is involved, what you must disclose, and how Thaler, Zarya of the Dawn and Théâtre D’opéra Spatial were decided.",
        "llms": "U.S. rule on copyright in AI-generated and AI-assisted work, the Copyright Office's Part 2 report, disclosure on registration, and the Thaler, Zarya and Allen decisions",
        "llms_full": "In the United States, material generated entirely by AI cannot be registered for copyright because copyright protects human authorship. Human-authored text, edits, and creative selection and arrangement in an AI-assisted work can be registered, and applicants must disclose and exclude AI-generated material that is more than de minimis. Covers the U.S. Copyright Office's March 2023 registration guidance and January 2025 Part 2 report, Thaler v. Perlmutter (D.C. Cir. 2025; Supreme Court review denied March 2, 2026), Zarya of the Dawn, Théâtre D'opéra Spatial and Allen v. Perlmutter, plus the UK and EU positions.",
        "takeaways": [
            "Copyright in the United States requires a human author. Purely AI-generated material is not protected.",
            "Your own text, edits, and creative selection and arrangement in an AI-assisted work can be registered.",
            "Prompts alone do not make you the author of the output, according to the Copyright Office’s 2025 report.",
            "When you register, disclose AI-generated material that is more than de minimis and claim only the human contribution.",
        ],
        "body": """
        <article class="panel">
          <h2>What is the rule in the United States?</h2>
          <p>Copyright protects “original works of authorship,” and U.S. courts and the Copyright Office read “authorship” to mean human authorship. The Office will register a work only if a human being created the expressive elements it claims.</p>
          <p>The leading case is <em>Thaler v. Perlmutter</em>. Stephen Thaler applied to register an image and listed his AI system, the “Creativity Machine,” as the sole author. The Copyright Office refused. The U.S. Court of Appeals for the D.C. Circuit affirmed on March 18, 2025, holding that the Copyright Act requires a work to be authored in the first instance by a human being. The Supreme Court denied review on March 2, 2026, which leaves that ruling in place.</p>
          <p><em>Thaler</em> answered a narrow question: a machine cannot be the author. It left open the question most creators face, which is how much human contribution an AI-assisted work needs. The Copyright Office addressed that in <a href="https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf" target="_blank" rel="noopener">Part 2 of its report on Copyright and Artificial Intelligence</a>, published January 29, 2025.</p>
        </article>
        <article class="panel">
          <h2>What counts as human authorship when AI is involved?</h2>
          <p>The Part 2 report draws the line at control over expression. Using AI as a tool to assist your own creative work does not limit protection. Where the AI system determines the expressive elements of the output, that output is not protected, and the analysis is made case by case.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>How the Copyright Office treats common AI-assisted scenarios</caption>
              <thead>
                <tr><th scope="col">Scenario</th><th scope="col">What can be protected</th><th scope="col">What cannot</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">You type a prompt and use the output as generated</th><td>The prompt text itself, if it is original enough</td><td>The generated output</td></tr>
                <tr><th scope="row">You write lyrics, a manuscript or a melody and use AI to polish or produce part of it</th><td>Everything you authored, where it remains perceptible in the result</td><td>The purely AI-generated portions</td></tr>
                <tr><th scope="row">You feed in your own drawing, recording or text and the AI transforms it</th><td>Your original expression that is still perceptible in the output</td><td>The elements the system added</td></tr>
                <tr><th scope="row">You select, order and arrange AI-generated pieces into a larger work</th><td>The creative selection, coordination and arrangement as a compilation</td><td>Each generated piece on its own</td></tr>
                <tr><th scope="row">You edit, paint over, re-record or rewrite AI output</th><td>Your modifications, if they are creative enough to be original</td><td>The underlying generated material</td></tr>
                <tr><th scope="row">You use AI features inside a tool for cleanup, such as noise removal, stabilization or spell-check</th><td>The whole work, as with any other tool</td><td>Nothing is excluded</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>Do prompts make you the author of the output?</h2>
          <p>On their own, no. The Part 2 report concludes that, with the technology generally available at the time, prompts alone do not give a human enough control over how the system turns an instruction into expression. The Office compares prompts to instructions given to a commissioned artist: they convey ideas, and ideas are not protected.</p>
          <p>The number of prompts does not change the result. In its September 5, 2023 decision on Jason Allen’s image <em>Théâtre D’opéra Spatial</em>, the Copyright Office Review Board refused registration even though Allen described entering at least 624 prompts and revisions, because he declined to exclude the Midjourney-generated material from his claim. Allen has challenged the refusal in federal court in Colorado in <em>Allen v. Perlmutter</em>, which was still pending when this page was last checked.</p>
          <p>The Office has said it will keep watching how the tools develop. A system that gives the user direct control over individual expressive elements can lead to a different answer than a system that returns a finished result from a text instruction.</p>
        </article>
        <article class="panel">
          <h2>How do you register a work that includes AI-generated material?</h2>
          <p>The Copyright Office’s <a href="https://www.copyright.gov/ai/ai_policy_guidance.pdf" target="_blank" rel="noopener">registration guidance of March 16, 2023</a> (88 Fed. Reg. 16,190) sets the procedure. Applicants have a duty to disclose AI-generated content and to explain what the human author contributed.</p>
          <ol>
            <li><strong>Use the Standard Application.</strong> Name the human author or authors. Do not list an AI system or the company that makes it as an author.</li>
            <li><strong>Describe the human authorship.</strong> In the “Author Created” field, state what the human made, for example “text” or “selection, coordination and arrangement of text created by the author and artwork generated by artificial intelligence.”</li>
            <li><strong>Exclude the AI-generated material.</strong> AI-generated content that is more than de minimis goes in the “Limitation of the Claim” section under “Material Excluded.”</li>
            <li><strong>Correct earlier registrations.</strong> If a work you already registered contains undisclosed AI-generated material, the guidance directs you to file a supplementary registration.</li>
          </ol>
          <p>The Office applied exactly this approach to Kristina Kashtanova’s comic <em>Zarya of the Dawn</em> on February 21, 2023. The registration was narrowed to cover the text she wrote and her selection and arrangement of text and images, and it excludes the individual Midjourney-generated images. For fees and timing, see <a href="/learn/copyright-registration-vs-proof-of-creation/">copyright registration vs. proof of creation</a>.</p>
        </article>
        <article class="panel">
          <h2>How have the main test cases been decided?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>U.S. decisions on AI and copyrightability</caption>
              <thead>
                <tr><th scope="col">Matter</th><th scope="col">Decision</th><th scope="col">Takeaway</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row"><em>Thaler v. Perlmutter</em></th><td>D.C. Circuit affirmed refusal, March 18, 2025. Supreme Court denied review, March 2, 2026.</td><td>An AI system cannot be the author of a copyrighted work.</td></tr>
                <tr><th scope="row"><em>Zarya of the Dawn</em></th><td>Copyright Office letter, February 21, 2023.</td><td>Human-written text and human arrangement are registrable. Generated images are excluded.</td></tr>
                <tr><th scope="row"><em>Théâtre D’opéra Spatial</em></th><td>Review Board refusal, September 5, 2023. Court challenge pending in <em>Allen v. Perlmutter</em> (D. Colo.).</td><td>Extensive prompting did not make the output registrable. AI material must be disclaimed.</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>How do other jurisdictions treat AI-generated work?</h2>
          <p>The answer changes by country, which matters if you publish or license internationally.</p>
          <ul>
            <li><strong>United Kingdom.</strong> Section 9(3) of the Copyright, Designs and Patents Act 1988 gives copyright in a “computer-generated” literary, dramatic, musical or artistic work to “the person by whom the arrangements necessary for the creation of the work are undertaken,” and section 12(7) sets the term at 50 years from the end of the year the work was made. The UK government’s copyright and AI consultation, opened in December 2024, asked whether to keep that provision. In its report of March 18, 2026, the government proposed removing that protection while keeping protection for AI-assisted works; the law has not yet changed.</li>
            <li><strong>European Union.</strong> EU law protects a work that is the “author’s own intellectual creation,” the standard the Court of Justice set in <em>Infopaq</em> (C-5/08). That standard looks for free and creative choices made by a person.</li>
          </ul>
        </article>
        <article class="panel">
          <h2>What should you do if you create with AI tools?</h2>
          <p>Keep the human contribution identifiable. The parts you wrote, performed, drew, selected, arranged and edited are the parts you can claim, so the working files that show those decisions are worth keeping. A dated record of each milestone makes the account easier to support later. <a href="/learn/how-to-document-your-creative-process/">How to document your creative process</a> covers what to keep and how to log AI use.</p>
          <p>A creation record sits alongside copyright rather than replacing it. Suede IP Registry records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. For the wider argument about what copyright covers and where creators need more, read <a href="/why-copyright-fails/">why copyright alone falls short for AI-era creators</a> and <a href="/proof-of-creation/">proof of creation</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/proof-of-creation/">What a creation record shows</a>
          </div>
        </article>""",
        "faq_title": "AI and copyright: common questions",
        "faq": [
            ("Can I register a song, image or book I made with AI tools?", "Yes, for the parts you authored. The U.S. Copyright Office registers works that contain AI-generated material when a human contributed original expression, such as text, a melody, edits, or the creative selection and arrangement of the pieces. The registration covers that human contribution and excludes the AI-generated material."),
            ("Do I have to tell the Copyright Office that I used AI?", "Yes, when the AI-generated material is more than de minimis. The Office's March 2023 guidance requires applicants to disclose AI-generated content, describe the human author's contribution, and exclude the AI-generated material from the claim. Using AI as an ordinary assistive tool, such as spell-check or noise removal, does not need to be disclaimed."),
            ("Is a detailed prompt enough to make me the author?", "No. The Copyright Office's January 2025 report concludes that prompts alone do not give a person enough control over the output for the person to be its author, however detailed or numerous the prompts are. A prompt can be protected as a piece of text if it is original enough, but that protection does not extend to what the system generates from it."),
            ("Can an AI system be listed as the author?", "No. In Thaler v. Perlmutter the D.C. Circuit held on March 18, 2025 that the Copyright Act requires a human author, and the Supreme Court declined to review that ruling on March 2, 2026. Applications that name an AI system as the author are refused."),
            ("Does editing an AI output make the whole thing mine?", "Your edits are yours if they are creative enough to be original, and so is a creative arrangement of generated pieces. The underlying generated material stays unprotected. The more of the final expression that comes from your own decisions, the more of the work your copyright covers."),
            ("What should I keep to support a claim in AI-assisted work?", "Keep the working files that show what you made: drafts, session files, layered files, your own source material, and a log of which AI tools you used and what you changed. Dated, versioned records make it easier to describe your contribution accurately on a registration application and to support it later."),
        ],
        "sources": [
            ("U.S. Copyright Office, Copyright and Artificial Intelligence, Part 2: Copyrightability (January 29, 2025)", "https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf"),
            ("U.S. Copyright Office, Copyright Registration Guidance: Works Containing Material Generated by Artificial Intelligence, 88 Fed. Reg. 16,190 (March 16, 2023)", "https://www.copyright.gov/ai/ai_policy_guidance.pdf"),
            ("U.S. Copyright Office, Copyright and Artificial Intelligence (reports, guidance and case list)", "https://www.copyright.gov/ai/"),
            ("U.S. Copyright Office, letter on Zarya of the Dawn (February 21, 2023)", "https://www.copyright.gov/docs/zarya-of-the-dawn.pdf"),
            ("U.S. Copyright Office Review Board, decision on Théâtre D’opéra Spatial (September 5, 2023)", "https://www.copyright.gov/rulings-filings/review-board/docs/Theatre-Dopera-Spatial.pdf"),
            ("Congressional Research Service, Generative Artificial Intelligence and Copyright Law (LSB10922)", "https://www.congress.gov/crs-product/LSB10922"),
            ("UK Copyright, Designs and Patents Act 1988, section 9", "https://www.legislation.gov.uk/ukpga/1988/48/section/9"),
            ("UK government, Report on Copyright and Artificial Intelligence (March 18, 2026)", "https://www.gov.uk/government/publications/report-and-impact-assessment-on-copyright-and-artificial-intelligence/report-on-copyright-and-artificial-intelligence"),
            ("Court of Justice of the EU, Infopaq International A/S v Danske Dagblades Forening (C-5/08)", "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62008CJ0005"),
        ],
        "related": ["copyright-registration-vs-proof-of-creation", "how-to-document-your-creative-process", "ai-training-data-licensing"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "copyright-registration-vs-proof-of-creation",
        "title": "Copyright Registration vs. Proof of Creation | Suede",
        "description": "Copyright registration unlocks U.S. lawsuits and statutory damages. A creation record is dated evidence. See what each gives you, costs and timing.",
        "keywords": "copyright registration, creation record, poor man's copyright, statutory damages, copyright registration fees, timestamp evidence, when to register a copyright",
        "eyebrow": "Copyright and AI",
        "crumb": "Copyright registration vs. proof of creation",
        "h1": "Copyright registration vs. proof of creation: what does each one give you?",
        "lede": "Copyright registration gives your claim legal force, and a proof-of-creation record gives you dated evidence of a specific file. Registration with the U.S. Copyright Office is required before you can sue over a U.S. work, and timely registration unlocks statutory damages and attorney’s fees. A creation record is tamper-evident evidence that a file existed and who claimed it. Copyright itself arises when an original work is fixed, so record as you create and register what you release.",
        "card": "Registration is the key to U.S. courts and statutory damages. A creation record is dated evidence of a specific file. What each gives you, what it costs through the January 2027 fee change, and how to use both.",
        "llms": "what U.S. copyright registration provides (17 U.S.C. §§ 410, 411, 412, 504), what a creation record provides, fees before and after January 5, 2027, and how to use both",
        "llms_full": "Copyright exists from fixation; U.S. registration is required before suing over a U.S. work (17 U.S.C. § 411(a); Fourth Estate v. Wall-Street.com, 2019), creates a prima facie presumption if made within five years of publication (§ 410(c)), and unlocks statutory damages of $750 to $30,000 per work, up to $150,000 for willful infringement, plus attorney's fees when made on time (§§ 412, 504(c), 505). A creation record is dated, tamper-evident evidence that a specific file existed and who claimed it. Covers the three-month window, U.S. Copyright Office fees ($45 single and $65 standard, rising to $55 and $85 on January 5, 2027 under 91 Fed. Reg. 74,110), the 'poor man's copyright' question, and a combined workflow.",
        "takeaways": [
            "You own the copyright when you fix the work. Registration is optional for ownership and required to sue over a U.S. work.",
            "Register before infringement starts, or within three months of first publication, to keep statutory damages and attorney’s fees available.",
            "A creation record is evidence of a file, a claim and a time. It carries no statutory presumption.",
            "Electronic filing fees are $45 (Single) and $65 (Standard) through January 4, 2027, and $55 and $85 from January 5, 2027.",
        ],
        "body": """
        <article class="panel">
          <h2>What does copyright registration give you that nothing else does?</h2>
          <p>Registration is a claim examined and recorded by the U.S. Copyright Office. It is optional for ownership, since protection starts at fixation, and it carries four legal effects that no private record can supply.</p>
          <ul>
            <li><strong>Access to federal court.</strong> Under 17 U.S.C. § 411(a), no civil infringement action over a United States work can be filed until the copyright has been preregistered or registered, or the Office has refused registration. In <em>Fourth Estate Public Benefit Corp. v. Wall-Street.com</em> (2019), the Supreme Court held that this means the Office has acted on the application; filing the application is not enough.</li>
            <li><strong>Statutory damages and attorney’s fees.</strong> Section 412 makes these available only when the work was registered before the infringement began, or within three months after first publication. Statutory damages under § 504(c) run from $750 to $30,000 per work, and up to $150,000 per work for willful infringement, with no need to show your actual loss.</li>
            <li><strong>A legal presumption.</strong> Under § 410(c), a certificate from a registration made before or within five years after first publication is prima facie evidence that the copyright is valid and that the facts on the certificate are true. The other side then carries the burden of rebutting it.</li>
            <li><strong>A public record.</strong> The claim, the claimant and the date appear in the Office’s searchable catalog, which licensees and counsel consult.</li>
          </ul>
          <p>Works first published outside the United States can be enforced in U.S. courts without registration, because the Berne Convention bars formalities as a condition of protection. The § 412 limits on statutory damages and fees still apply to them.</p>
        </article>
        <article class="panel">
          <h2>What does a proof-of-creation record give you?</h2>
          <p>A proof-of-creation record is evidence about a file. It connects three things: the exact bytes of a version, a claim about who made it, and the time the record was written. Because the record is tamper-evident, anyone can later check that the file they hold matches the one that was recorded.</p>
          <p>That is useful in places registration does not reach:</p>
          <ul>
            <li><strong>Before the work is finished.</strong> You can record drafts, demos and milestones in minutes, long before there is a finished work to register.</li>
            <li><strong>For every version.</strong> A record costs little enough to make for each mix, edit or export.</li>
            <li><strong>For collaborators.</strong> A record can name contributors and roles while everyone still agrees on them.</li>
            <li><strong>Across borders.</strong> The same record is readable anywhere, whatever the local registration system.</li>
          </ul>
          <p>Courts weigh a record like this with the rest of the evidence. Federal Rules of Evidence 902(13) and 902(14) let a party authenticate records generated by an electronic process, and data copied from a file and identified by its hash value, with a written certification from a qualified person in place of live testimony. A creation record carries no statutory presumption of its own, which is the gap registration fills.</p>
          <p>Suede IP Registry is one example. It records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. <a href="/proof-of-creation/">Proof of creation</a> explains what each part of the record shows.</p>
        </article>
        <article class="panel">
          <h2>How do the two compare side by side?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Copyright registration and a proof-of-creation record</caption>
              <thead>
                <tr><th scope="col">Question</th><th scope="col">Copyright registration (U.S.)</th><th scope="col">Proof-of-creation record</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">What is it?</th><td>A government record of a copyright claim, made after examination</td><td>Dated, tamper-evident evidence that a specific file existed and who claimed it</td></tr>
                <tr><th scope="row">Who makes it?</th><td>The U.S. Copyright Office, on your application, deposit and fee</td><td>You, using a registry or timestamping service</td></tr>
                <tr><th scope="row">Legal effect</th><td>Required to sue over a U.S. work; presumption of validity; statutory damages and fees when timely</td><td>Evidence weighed with everything else in a dispute or negotiation</td></tr>
                <tr><th scope="row">What it covers</th><td>A work, or a group of works, as described in the application</td><td>The exact bytes of one file version</td></tr>
                <tr><th scope="row">When can you make it?</th><td>Once there is a fixed work to deposit</td><td>At any point, including every draft</td></tr>
                <tr><th scope="row">Effective date</th><td>The day the Office receives a complete application, deposit and fee</td><td>The time the record is written</td></tr>
                <tr><th scope="row">Cost</th><td>$45 or $65 per electronic application, rising to $55 or $85 on January 5, 2027</td><td>Depends on the service. A Suede IP Registry record takes about two minutes and about a cent in network fees as of November 2026</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>Is mailing yourself a copy, the “poor man’s copyright,” enough?</h2>
          <p>No. The Copyright Office addresses this directly in its public FAQ: “There is no provision in the copyright law regarding any such type of protection, and it is not a substitute for registration.” A sealed envelope is also weak evidence, because envelopes can be mailed empty and sealed later.</p>
          <p>The idea behind it is sound: get an independent party to fix a date on your work. Modern creation records do that with a cryptographic fingerprint of the file and a timestamp that cannot be quietly rewritten. They are stronger evidence than an envelope, and they remain evidence. The statutory benefits come only from registration.</p>
        </article>
        <article class="panel">
          <h2>When should you register, and what does it cost?</h2>
          <p>Register before you publish, or within three months after first publication. That timing keeps statutory damages and attorney’s fees available for any infringement that follows. If you register later, you can still sue for actual damages and the infringer’s profits, and an injunction, once the registration issues.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>U.S. Copyright Office registration fees</caption>
              <thead>
                <tr><th scope="col">Application</th><th scope="col">Fee through January 4, 2027</th><th scope="col">Fee from January 5, 2027</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Single Application (one author, same claimant, one work, not made for hire), electronic</th><td>$45</td><td>$55</td></tr>
                <tr><th scope="row">Standard Application, electronic</th><td>$65</td><td>$85</td></tr>
                <tr><th scope="row">Paper application</th><td>$125</td><td>$185</td></tr>
                <tr><th scope="row">Group of unpublished works</th><td>$85</td><td>$130</td></tr>
                <tr><th scope="row">Group of musical works published on the same album</th><td>$65</td><td>$85</td></tr>
                <tr><th scope="row">Group of sound recordings (with artwork and liner notes) on the same album</th><td>$65</td><td>$130</td></tr>
              </tbody>
            </table>
          </div>
          <p>The current figures are from the Copyright Office’s fee schedule. The new figures are from the Office’s final rule published on November 18, 2026 (91 Fed. Reg. 74,110), which takes effect on January 5, 2027.</p>
          <p>For smaller disputes, the Copyright Claims Board hears claims of up to $30,000 without a federal lawsuit. A claim can be filed there once an application for registration has been submitted, and the Board decides it after the registration issues.</p>
        </article>
        <article class="panel">
          <h2>How do the two work together?</h2>
          <ol>
            <li><strong>Record as you create.</strong> Make a creation record for drafts and milestones, naming contributors each time.</li>
            <li><strong>Record the release version.</strong> Fingerprint the exact file you publish, since a fingerprint identifies exact bytes.</li>
            <li><strong>Register the finished work.</strong> File with the Copyright Office before release or within three months after it.</li>
            <li><strong>Keep both together.</strong> Store the certificate, the creation records and the working files in one place. <a href="/learn/how-to-document-your-creative-process/">How to document your creative process</a> has the full checklist.</li>
          </ol>
          <p>The creation record supports the timeline behind the claim. The registration gives the claim its legal force. For AI-assisted work, the registration application also needs an accurate description of the human contribution, covered in <a href="/learn/can-you-copyright-ai-generated-work/">can you copyright AI-generated work?</a></p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/proof-of-creation/">What a record shows</a>
          </div>
        </article>""",
        "faq_title": "Registration and creation records: common questions",
        "faq": [
            ("Do I need to register my copyright to own it?", "No. Copyright protection begins automatically when an original work is fixed in a tangible form, such as a saved file or a recording. Registration is a separate, optional step that adds legal benefits, including the ability to sue over a U.S. work and access to statutory damages when it is made on time."),
            ("Can I sue for infringement without a registration?", "For a United States work, no. Under 17 U.S.C. § 411(a) and the Supreme Court's 2019 Fourth Estate decision, the Copyright Office must register the work, or refuse registration, before an infringement suit can be filed. Works first published in other countries can be enforced in U.S. courts without registration."),
            ("Is a blockchain timestamp a substitute for copyright registration?", "No. A timestamped record is evidence that a specific file existed at a certain time and who claimed it. It carries none of the statutory effects of registration, such as the presumption of validity, the right to file suit over a U.S. work, or statutory damages. Use it alongside registration."),
            ("How long do I have to register after publishing?", "Three months from first publication to keep statutory damages and attorney's fees available for infringements that begin after publication. You can register later than that, and still sue for actual damages and profits, but those two remedies are lost for infringements that started before the registration's effective date."),
            ("Does a creation record help if I registered late?", "Yes. A dated record of your drafts and release file supports your account of when the work existed and who contributed, which bears on ownership, independent creation and the timeline of copying. Those questions arise in any infringement case, whatever remedies are available."),
            ("Should I register every draft?", "No. Make a creation record for drafts and milestones, and register the finished work. Where you have several unpublished works, the Copyright Office's group option for unpublished works covers up to ten works in one application."),
        ],
        "sources": [
            ("17 U.S.C. chapter 4: copyright notice, deposit and registration (§§ 408, 410, 411, 412)", "https://www.copyright.gov/title17/92chap4.html"),
            ("17 U.S.C. chapter 5: copyright infringement and remedies (§§ 504, 505, 507)", "https://www.copyright.gov/title17/92chap5.html"),
            ("Fourth Estate Public Benefit Corp. v. Wall-Street.com, LLC, 586 U.S. 296 (2019)", "https://www.supremecourt.gov/opinions/18pdf/17-571_e29f.pdf"),
            ("U.S. Copyright Office, fee schedule", "https://www.copyright.gov/about/fees.html"),
            ("U.S. Copyright Office, Copyright Office Fees, final rule, 91 Fed. Reg. 74,110 (November 18, 2026)", "https://www.govinfo.gov/content/pkg/FR-2026-11-18/html/2026-23415.htm"),
            ("U.S. Copyright Office, Copyright in General FAQ (including “poor man’s copyright”)", "https://www.copyright.gov/help/faq/faq-general.html"),
            ("U.S. Copyright Office, Circular 1: Copyright Basics", "https://www.copyright.gov/circs/circ01.pdf"),
            ("Federal Rules of Evidence, Rule 902", "https://www.law.cornell.edu/rules/fre/rule_902"),
            ("Copyright Claims Board", "https://ccb.gov/"),
            ("Suede IP Registry, how registration works", "https://registry.suedeai.ai/docs/how-registration-works"),
        ],
        "related": ["can-you-copyright-ai-generated-work", "how-to-document-your-creative-process", "c2pa-content-credentials"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "how-to-document-your-creative-process",
        "title": "How to Document Your Creative Process | Suede",
        "description": "A practical system for documenting creative work: versions, timestamps, an AI-use log, contributor splits and licenses, so you can show what you made.",
        "keywords": "document your creative process, evidence of authorship, AI use log, split sheet, version history for creators, creative work records",
        "eyebrow": "Copyright and AI",
        "crumb": "How to document your creative process",
        "h1": "How do you document your creative process so you can show what you made?",
        "lede": "Document your creative process by keeping dated, versioned evidence of the decisions you made: drafts, session files, notes and source material, plus a log of any AI tools you used and what you did with their output. Fix each milestone with a file fingerprint and an independent timestamp, write down every contributor and split while the work is fresh, and keep copies in more than one place. That record supports copyright registration, licensing, royalty splits and any dispute about who made what.",
        "card": "A working system for creators: what to keep, how to version and timestamp it, how to log AI use for the Copyright Office, and how to record contributors and splits.",
        "llms": "a practical record-keeping system for creators: working files, versions, fingerprints and timestamps, an AI-use log, contributor splits and licenses",
        "llms_full": "A step-by-step system for documenting creative work: keep working files, save versions at milestones, fingerprint and timestamp them, log AI tool use (tool, date, input, output, what was kept and changed), record contributors and splits in writing, keep licenses for third-party material, attach provenance at export, back up, and register the finished work. Explains why the U.S. Copyright Office's AI guidance makes the human contribution the thing to document, and which records carry weight as evidence.",
        "howto": [
            ("Keep the working files", "Save the session, project and layered files, raw captures, sketches and notes that show how the work developed, alongside the finished export."),
            ("Save versions at milestones", "Save a new dated version at each milestone instead of overwriting the previous one, and use version history or version control where your tools provide it."),
            ("Fingerprint and timestamp each milestone", "Compute a SHA-256 fingerprint of the milestone file and record it with an independent timestamp, such as a registry record or a trusted timestamping service."),
            ("Log your AI use", "For each AI tool, record the tool and version, the date, what you gave it, what it returned, what you kept and what you changed."),
            ("Record contributors and splits in writing", "Write down who contributed what and the agreed ownership shares while the work is fresh, and have every contributor sign."),
            ("Keep licenses and permissions", "File the license or permission for every sample, stock asset, font, dataset or reference you used, with the date you obtained it."),
            ("Attach provenance at export", "Where your tools support Content Credentials, turn them on so the exported file carries a signed record of how it was made."),
            ("Back up in more than one place", "Keep copies of the files and the records in at least two locations, with original metadata intact."),
            ("Register the finished work", "File a copyright registration for the finished work before release or within three months after first publication."),
        ],
        "takeaways": [
            "Document decisions, not just files: what you wrote, performed, selected, arranged and changed.",
            "Save versions at milestones and fix each one with a fingerprint and an independent timestamp.",
            "Keep an AI-use log. The Copyright Office asks applicants to identify the human contribution in AI-assisted work.",
            "Put contributors and splits in writing early. Copyright transfers must be in writing and signed.",
        ],
        "body": """
        <article class="panel">
          <h2>Why does documenting your process matter more now?</h2>
          <p>Three things changed. Generative tools make finished-looking work cheap, so a polished file says less about who made it. The U.S. Copyright Office now asks applicants to identify the human-authored parts of a work that contains AI-generated material, which is hard to do from memory. And collaborations, remixes and licensing deals move faster than paperwork, so the question of who contributed what is often settled long after the session ended.</p>
          <p>Good documentation answers four questions with dated evidence: what did you make, when did each version exist, who else contributed, and what did you use that belongs to someone else.</p>
        </article>
        <article class="panel">
          <h2>What should you keep?</h2>
          <p>Keep the files that show the work developing, alongside the finished export. The working files carry the decisions.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>What to keep, by discipline</caption>
              <thead>
                <tr><th scope="col">Discipline</th><th scope="col">Working files</th><th scope="col">Supporting records</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Music</th><td>Session and project files, stems, voice memos, demo bounces, lyric drafts</td><td>Split sheet, sample licenses, session dates and personnel</td></tr>
                <tr><th scope="row">Writing</th><td>Drafts with version history, outlines, notes, research files</td><td>Editor correspondence, permissions for quoted material</td></tr>
                <tr><th scope="row">Visual art and design</th><td>Layered source files, sketches, reference boards, process captures</td><td>Stock and font licenses, client briefs, commission agreements</td></tr>
                <tr><th scope="row">Photography and video</th><td>Original camera files, project files, edit decision lists</td><td>Model and location releases, music licenses</td></tr>
                <tr><th scope="row">Software and interactive work</th><td>Version control history, design documents, asset sources</td><td>Open-source license notices, contributor agreements</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>How do you document a project step by step?</h2>
          <ol>
            <li><strong>Keep the working files.</strong> Save the session, project and layered files, raw captures, sketches and notes with the finished export.</li>
            <li><strong>Save versions at milestones.</strong> Save a new dated version at each milestone instead of overwriting the last one. Use version history or version control where your tools provide it.</li>
            <li><strong>Fingerprint and timestamp each milestone.</strong> A SHA-256 fingerprint identifies the exact bytes of a file. Recording that fingerprint with an independent timestamp, through a registry record or a trusted timestamping service, fixes the point in time by which that version existed.</li>
            <li><strong>Log your AI use.</strong> Note each tool, what you gave it, what it returned, and what you kept and changed. The next section has a template.</li>
            <li><strong>Record contributors and splits in writing.</strong> Agree shares while the work is fresh and have everyone sign.</li>
            <li><strong>Keep licenses and permissions.</strong> File the terms for every sample, stock asset, font, dataset or reference you used.</li>
            <li><strong>Attach provenance at export.</strong> Where your tools support <a href="/learn/c2pa-content-credentials/">Content Credentials</a>, turn them on so the file carries a signed record of how it was made.</li>
            <li><strong>Back up in more than one place.</strong> Keep the files and the records in at least two locations, with original metadata intact.</li>
            <li><strong>Register the finished work.</strong> File a copyright registration before release or within three months after first publication.</li>
          </ol>
        </article>
        <article class="panel">
          <h2>How should you log AI use?</h2>
          <p>Keep one entry per tool per session. The aim is to be able to say, accurately and later, which expressive elements came from you and which came from a system. That is the description the Copyright Office’s registration guidance asks for when a work contains AI-generated material that is more than de minimis.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Fields for an AI-use log</caption>
              <thead>
                <tr><th scope="col">Field</th><th scope="col">What to record</th><th scope="col">Example</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Tool</th><td>Product, model or version, and the account used</td><td>Image generator, version noted on the export screen</td></tr>
                <tr><th scope="row">Date</th><td>When the session took place</td><td>2026-12-14</td></tr>
                <tr><th scope="row">Input</th><td>Prompts, reference files, your own material you supplied</td><td>My pencil sketch, three text prompts (saved)</td></tr>
                <tr><th scope="row">Output</th><td>What the tool returned, saved unedited</td><td>Four candidate images, files retained</td></tr>
                <tr><th scope="row">Kept</th><td>Which output, or which part of it, went into the work</td><td>Background of candidate 2</td></tr>
                <tr><th scope="row">Changed</th><td>Your edits, additions and arrangement decisions</td><td>Repainted figures by hand, recomposed layout</td></tr>
                <tr><th scope="row">Terms</th><td>The tool’s license terms for outputs on that date</td><td>Saved copy of the terms page</td></tr>
              </tbody>
            </table>
          </div>
          <p>For how the Office treats each kind of contribution, see <a href="/learn/can-you-copyright-ai-generated-work/">can you copyright AI-generated work?</a></p>
        </article>
        <article class="panel">
          <h2>How do you record contributors and splits?</h2>
          <p>Write it down before release. Under U.S. law, the authors of a joint work are co-owners of the copyright, and a transfer of copyright ownership is valid only if it is in writing and signed by the owner of the rights conveyed (17 U.S.C. §§ 201(a), 204(a)). A commissioned work is a work made for hire only if it falls within the categories listed in the statute and the parties agree to that in a signed writing.</p>
          <p>A split sheet for a song lists each writer and producer, their role, their ownership percentage for the composition and the recording, their publisher and performing rights organization, and a signature and date. The same idea works for any collaboration: names, roles, shares, signatures, date. Record the agreed list with the milestone it applies to, so the contributor data and the file version stay connected. <a href="/learn/music-royalties-explained/">Music royalty types explained</a> shows where each of those shares gets paid.</p>
        </article>
        <article class="panel">
          <h2>Which records carry the most weight?</h2>
          <ul>
            <li><strong>Records made at the time.</strong> Notes and versions created during the work are more persuasive than a reconstruction made after a dispute starts.</li>
            <li><strong>Records someone else holds.</strong> A timestamp from an independent service, a registry entry or a dated message to a collaborator is harder to challenge than a file on your own drive.</li>
            <li><strong>Records that agree with each other.</strong> File metadata can be changed, so it is strongest when it matches fingerprints, timestamps, correspondence and session notes.</li>
            <li><strong>Records that can be authenticated simply.</strong> Federal Rule of Evidence 902(14) allows data copied from a file to be authenticated by a process of digital identification, such as a matching hash value, with a written certification.</li>
          </ul>
          <p>A registry record fits the second and fourth points. Suede IP Registry records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. It preserves the facts your documentation relies on. See <a href="/proof-of-creation/">proof of creation</a> for what the record shows, and <a href="/learn/copyright-registration-vs-proof-of-creation/">copyright registration vs. proof of creation</a> for how it sits next to a registration.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/proof-of-creation/">What a record shows</a>
          </div>
        </article>""",
        "faq_title": "Documenting creative work: common questions",
        "faq": [
            ("What counts as evidence that I created something?", "Anything dated that shows the work developing in your hands: drafts, session and project files, sketches, voice memos, notes, correspondence with collaborators, and independent timestamps or registry records of specific file versions. Records made during the work and held by an independent party are the most persuasive."),
            ("How detailed should an AI-use log be?", "Detailed enough to say which expressive elements came from you and which came from a tool. For each session, record the tool, the date, what you supplied, what it returned, what you kept and what you changed. Save the prompts and the unedited outputs with the entry."),
            ("Do I need to keep every draft?", "Keep a version at each milestone, such as the first complete draft, each major revision, the approved master and the release export. Milestone versions show the work developing without burying you in files."),
            ("When should collaborators agree on splits?", "Before the work is released, and ideally at the end of the session in which it was created. Agreeing while everyone remembers the contributions avoids disputes later, and a signed, dated split sheet gives distributors, publishers and collection societies the data they need to pay each person."),
            ("Is file metadata reliable on its own?", "File metadata such as creation dates can be edited and is often rewritten when files are copied or exported, so treat it as one supporting detail. Pair it with a cryptographic fingerprint of the file and a timestamp held by an independent party."),
        ],
        "sources": [
            ("U.S. Copyright Office, Copyright Registration Guidance: Works Containing Material Generated by Artificial Intelligence (March 16, 2023)", "https://www.copyright.gov/ai/ai_policy_guidance.pdf"),
            ("U.S. Copyright Office, Copyright and Artificial Intelligence, Part 2: Copyrightability (January 29, 2025)", "https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf"),
            ("17 U.S.C. chapter 2: copyright ownership and transfer (§§ 201, 204)", "https://www.copyright.gov/title17/92chap2.html"),
            ("U.S. Copyright Office, Circular 30: Works Made for Hire", "https://www.copyright.gov/circs/circ30.pdf"),
            ("Federal Rules of Evidence, Rule 902", "https://www.law.cornell.edu/rules/fre/rule_902"),
            ("NIST, FIPS 180-4: Secure Hash Standard (SHA-256)", "https://csrc.nist.gov/pubs/fips/180-4/upd1/final"),
            ("IETF, RFC 3161: Internet X.509 Public Key Infrastructure Time-Stamp Protocol", "https://www.rfc-editor.org/rfc/rfc3161"),
            ("Suede IP Registry, how registration works", "https://registry.suedeai.ai/docs/how-registration-works"),
        ],
        "related": ["copyright-registration-vs-proof-of-creation", "can-you-copyright-ai-generated-work", "c2pa-content-credentials"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "c2pa-content-credentials",
        "title": "What Is C2PA? Content Credentials Explained | Suede",
        "description": "C2PA Content Credentials are signed, tamper-evident metadata showing where media came from and how it was edited. How they work, as of December 2026.",
        "keywords": "C2PA Content Credentials, what is C2PA, C2PA manifest, C2PA specification 2.5, durable Content Credentials, C2PA trust list, AI content labeling standard",
        "eyebrow": "Provenance",
        "crumb": "C2PA Content Credentials",
        "h1": "What are C2PA Content Credentials, and how do they work?",
        "lede": "C2PA Content Credentials are tamper-evident metadata that record where a piece of media came from and what was done to it. They follow the open specification published by the Coalition for Content Provenance and Authenticity (C2PA): a digitally signed manifest, bound to the file by a cryptographic hash, that lists statements such as the capture device, the edits made, and whether generative AI was used. A Content Credential tells you who signed those statements and whether the file has changed since. Judging the statements themselves is left to you, based on who signed them.",
        "card": "How the C2PA standard works: manifests, assertions, signatures, the trust list and durable credentials, what a Content Credential tells you, and where the specification stands at version 2.5.",
        "llms": "how C2PA manifests, assertions, signatures, trust lists and durable credentials work, what a Content Credential shows, the specification history through version 2.5 (October 2026), and related legal duties",
        "llms_full": "C2PA Content Credentials are digitally signed, tamper-evident manifests that record the origin and edit history of media under the open C2PA specification (version 2.5, October 2026). Explains assertions, claims, claim signatures, manifests, ingredients, hard and soft bindings, validation states and the C2PA Trust List; what a credential tells a reader (who signed which statements, and whether the file changed) and what it leaves to other records (truth of the content, copyright ownership, license terms); adoption in cameras, phones and AI tools; and the marking duties in Article 50 of the EU AI Act and the California AI Transparency Act that apply from August 2026.",
        "takeaways": [
            "“Content Credential” is the plain-language name for a C2PA manifest: signed statements about a file, bound to it by a hash.",
            "A credential shows who signed the statements and whether the file changed afterward. It makes no judgment about whether the statements are true.",
            "Metadata can be stripped. Durable Content Credentials add a watermark or fingerprint so the manifest can be recovered.",
            "The specification is at version 2.5 (October 2026). EU and California marking duties for AI output began applying in August 2026.",
        ],
        "body": """
        <article class="panel">
          <h2>What is a Content Credential made of?</h2>
          <p>The C2PA explainer calls a Content Credential “the preferred non-technical term for a C2PA Manifest.” A manifest is a small, structured package that travels with a file, or sits in a repository the file points to. It has a fixed anatomy.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>The parts of a C2PA manifest</caption>
              <thead>
                <tr><th scope="col">Part</th><th scope="col">What it is</th><th scope="col">Example</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Assertion</th><td>A statement about the asset</td><td>“Captured by this camera model,” “cropped,” “created by a trained algorithmic model”</td></tr>
                <tr><th scope="row">Claim</th><td>The list of assertions the signer is making, with a hash of each</td><td>One claim per manifest, produced by the “claim generator” software</td></tr>
                <tr><th scope="row">Claim signature</th><td>A digital signature over the claim, made with the signer’s certificate</td><td>A camera maker, an editing application or an AI service signs</td></tr>
                <tr><th scope="row">Hard binding</th><td>A cryptographic hash that ties the manifest to the exact content</td><td>Any change to the pixels or samples breaks the match</td></tr>
                <tr><th scope="row">Ingredient</th><td>A reference to a source asset used to make this one, with its own manifest</td><td>The original photo inside an edited composite</td></tr>
                <tr><th scope="row">Manifest store</th><td>The full chain of manifests for the asset and its ingredients</td><td>Capture, then edit, then export</td></tr>
              </tbody>
            </table>
          </div>
          <p>Because each edit adds a new manifest that references the previous one as an ingredient, the store reads as a history: what the file started as and what each tool did to it.</p>
        </article>
        <article class="panel">
          <h2>How do signing and validation work?</h2>
          <p>Signing uses the same public-key cryptography that secures websites. The software or device that creates the manifest signs the claim with a private key, and an X.509 certificate identifies the signer. A trusted timestamp can be added so the signature can still be checked after the certificate expires.</p>
          <p>When a validator reads the file, it reports one of three states defined by the specification:</p>
          <ul>
            <li><strong>Well-formed.</strong> The manifest is structured correctly.</li>
            <li><strong>Valid.</strong> The signature checks out and the content matches the hard binding, so nothing has changed since signing.</li>
            <li><strong>Trusted.</strong> The manifest is valid and the signer’s certificate chains to an entry on a trust list the validator accepts, such as the C2PA Trust List.</li>
          </ul>
          <p>The C2PA Conformance Program, launched in 2025, certifies products that generate and validate credentials and governs which signers appear on the C2PA Trust List. The specification is deliberate about the limit of all this. In the explainer’s words, Content Credentials “do not provide value judgments about whether a given set of provenance data is ‘true’.” They establish who is vouching for it.</p>
        </article>
        <article class="panel">
          <h2>What happens when the metadata is stripped?</h2>
          <p>A manifest embedded in a file is metadata, and metadata is removed all the time: by screenshots, by messaging apps, and by platforms that re-encode uploads. A missing credential therefore tells you nothing about a file. Plenty of authentic media has none.</p>
          <p>The answer in the specification is the <strong>soft binding</strong>. Alongside the hash, a signer can add an invisible watermark or compute a perceptual fingerprint. If the embedded manifest is lost, the watermark or fingerprint can be used to look up a copy of the manifest in a repository. The C2PA calls the combination of hard binding, soft binding and a stored manifest “durable Content Credentials.” <a href="/learn/ai-watermarking-vs-provenance/">AI watermarking vs. provenance vs. fingerprinting</a> explains why the layers are combined.</p>
        </article>
        <article class="panel">
          <h2>What does a Content Credential tell you, and what does it leave to other records?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Reading a Content Credential</caption>
              <thead>
                <tr><th scope="col">Question</th><th scope="col">Answered by the credential?</th><th scope="col">Where the answer comes from</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Who signed these statements?</th><td>Yes</td><td>The signer’s certificate</td></tr>
                <tr><th scope="row">Has the file changed since signing?</th><td>Yes</td><td>The hard binding</td></tr>
                <tr><th scope="row">Which tools and edits were recorded?</th><td>Yes, as far as the tools recorded them</td><td>Action assertions and ingredients</td></tr>
                <tr><th scope="row">Was generative AI used?</th><td>Yes, when the generator declares it</td><td>The digital source type, for example “trainedAlgorithmicMedia”</td></tr>
                <tr><th scope="row">Is what the image shows true?</th><td>Left to the reader</td><td>Your judgment of the signer and the context</td></tr>
                <tr><th scope="row">Who owns the copyright?</th><td>Left to other records</td><td>Copyright law, registration, contracts</td></tr>
                <tr><th scope="row">What may I do with this file?</th><td>Left to other records</td><td>A license from the rights holder</td></tr>
              </tbody>
            </table>
          </div>
          <p>Identity is handled outside the core specification. Since version 2.0, statements about the person or organization behind a work are made through the identity assertion maintained by the Creator Assertions Working Group, which a creator can sign with their own credential.</p>
        </article>
        <article class="panel">
          <h2>Who supports Content Credentials in 2026?</h2>
          <p>Support now runs from capture to distribution. Leica shipped the first camera with built-in Content Credentials, the M11-P, in 2023. The Content Authenticity Initiative’s January 2026 review of the field names the Google Pixel 10 phone and Sony’s PXW-Z300 camcorder among devices that sign at capture, and reports more than 6,000 members in the initiative. Generative AI services attach credentials that declare AI origin; OpenAI began adding them to DALL·E 3 images in February 2024.</p>
          <p>Detection is converging too. On December 10, 2026, Google announced that its SynthID Detector checks uploaded images, video and audio for C2PA Content Credentials alongside SynthID watermarks. Anyone can inspect a file with the Content Authenticity Initiative’s public Verify tool, and developers can read and write manifests with the open-source C2PA SDKs.</p>
        </article>
        <article class="panel">
          <h2>How has the specification changed?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>C2PA technical specification releases</caption>
              <thead>
                <tr><th scope="col">Version</th><th scope="col">Released</th><th scope="col">Notable change</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">1.0</th><td>December 2021</td><td>First release of the specification</td></tr>
                <tr><th scope="row">1.1 to 1.4</th><td>September 2022 to November 2023</td><td>Incremental updates</td></tr>
                <tr><th scope="row">2.0</th><td>January 2024</td><td>Reworked trust model with trust lists; identity of people and organizations moved out of the core specification</td></tr>
                <tr><th scope="row">2.1</th><td>September 2024</td><td>Strengthened support for durable credentials using watermarks and fingerprints</td></tr>
                <tr><th scope="row">2.2</th><td>May 2025</td><td>Update to the 2.x line</td></tr>
                <tr><th scope="row">2.3</th><td>December 2025</td><td>Live video, plain text and further audio and video formats</td></tr>
                <tr><th scope="row">2.4</th><td>April 2026</td><td>Update to the 2.x line</td></tr>
                <tr><th scope="row">2.5</th><td>October 2026</td><td>Current version when this page was last checked</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>Does the law require Content Credentials?</h2>
          <p>No law names C2PA as the required method. Two laws that began applying in August 2026 require the kind of marking it provides:</p>
          <ul>
            <li><strong>EU AI Act, Article 50(2).</strong> Providers of AI systems that generate synthetic audio, image, video or text must ensure the outputs are “marked in a machine-readable format and detectable as artificially generated or manipulated.” The transparency duties in Article 50 apply from August 2, 2026, and generative systems already on the market before that date had until December 2, 2026 to meet the marking duty.</li>
            <li><strong>California AI Transparency Act.</strong> Operative August 2, 2026, it requires covered generative AI providers to include a latent disclosure in AI-generated image, video and audio content and to offer a free disclosure verification tool.</li>
          </ul>
          <p>Signed metadata and watermarks are the usual ways providers meet those duties, which is one reason the two are increasingly shipped together.</p>
        </article>
        <article class="panel">
          <h2>Where do Content Credentials fit in an ownership record?</h2>
          <p>A Content Credential documents the history of a file: which device or tool produced it and what happened next. An ownership record documents a claim: who says they made the work, with whom, and when. A license documents permission. Each answers a different question, and a serious record keeps all three.</p>
          <p>Suede IP Registry covers the claim layer. It records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. For the full picture of how provenance supports ownership, continue to <a href="/content-provenance/">content provenance</a> and <a href="/proof-of-creation/">proof of creation</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/content-provenance/">Read the provenance pillar</a>
          </div>
        </article>""",
        "faq_title": "C2PA and Content Credentials: common questions",
        "faq": [
            ("Is C2PA the same thing as Content Credentials?", "C2PA is the coalition and the technical specification. Content Credentials is the public-facing name for what the specification produces: the C2PA explainer describes a Content Credential as the preferred non-technical term for a C2PA manifest."),
            ("Are Content Credentials a watermark?", "No. A Content Credential is signed metadata attached to a file or stored in a repository. A watermark is a signal hidden inside the content itself. The C2PA specification lets the two work together: a watermark can act as a soft binding that helps recover the credential when the metadata has been removed."),
            ("Can Content Credentials be removed or faked?", "They can be removed, because embedded metadata is lost in screenshots and many uploads. Altering a signed credential is detectable: any change to the content or the manifest breaks the signature check. A validator also shows who signed, so a credential from an unknown signer can be told apart from one on a recognized trust list."),
            ("Do Content Credentials show whether an image is AI-generated?", "They show it when the generating tool declares it. AI services that support C2PA record a digital source type such as trainedAlgorithmicMedia in the credential. A file with no credential carries no information either way, so the absence of a credential says nothing about how the file was made."),
            ("Does a Content Credential show who owns the copyright?", "No. A credential records who signed statements about a file's origin and edits. Copyright ownership is decided by copyright law, and is evidenced by registration, contracts and creation records. A creator can add an identity assertion to a credential, which is a signed statement of association with the work."),
            ("Is C2PA free to use?", "Yes. The specification is published openly at spec.c2pa.org, and open-source software development kits and command-line tools are available for reading and writing manifests. Appearing on the C2PA Trust List requires going through the C2PA Conformance Program."),
        ],
        "sources": [
            ("C2PA Technical Specification, version 2.5 (October 2026)", "https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html"),
            ("C2PA Explainer, version 2.4", "https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html"),
            ("Coalition for Content Provenance and Authenticity (C2PA)", "https://c2pa.org/"),
            ("Content Authenticity Initiative, The state of content authenticity in 2026 (January 18, 2026)", "https://contentauthenticity.org/blog/the-state-of-content-authenticity-in-2026"),
            ("Google, New updates to SynthID Detector (December 10, 2026)", "https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector"),
            ("Regulation (EU) 2024/1689 (AI Act), Article 50", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
            ("Regulation (EU) 2026/1744 (transitional period for the Article 50(2) marking duty)", "https://eur-lex.europa.eu/eli/reg/2026/1744/oj"),
            ("California Business and Professions Code § 22757 et seq. (California AI Transparency Act, SB 942)", "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240SB942"),
            ("Morrison Foerster, California revamps AI transparency requirements (SB 1000, October 2026)", "https://www.mofo.com/resources/insights/261001-california-revamps-ai-transparency-requirements"),
            ("Content Authenticity Initiative, Verify tool", "https://contentcredentials.org/verify"),
            ("Content Authenticity Initiative, open-source C2PA SDK (c2pa-rs)", "https://github.com/contentauth/c2pa-rs"),
        ],
        "related": ["ai-watermarking-vs-provenance", "how-to-document-your-creative-process", "machine-readable-licensing-for-ai"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "ai-watermarking-vs-provenance",
        "title": "AI Watermarking vs. Provenance vs. Fingerprinting | Suede",
        "description": "Watermarks hide a signal in content, provenance attaches a signed record, fingerprints match content to a database. What each survives and answers.",
        "keywords": "AI watermarking, provenance metadata, content fingerprinting, SynthID, perceptual hash, cryptographic hash, AI content detection",
        "eyebrow": "Provenance",
        "crumb": "AI watermarking vs. provenance vs. fingerprinting",
        "h1": "AI watermarking vs. provenance vs. fingerprinting: what is the difference?",
        "lede": "Watermarking, provenance metadata and fingerprinting are three different ways to connect a piece of content to information about it. A watermark hides a signal inside the content itself. Provenance metadata, such as C2PA Content Credentials, attaches a signed record to the file. A fingerprint is computed from the content and matched against a database. Each survives different handling and answers a different question, which is why standards bodies and regulators treat them as layers to combine.",
        "card": "Three techniques that get confused: a signal hidden in the content, a signed record attached to the file, and a match against a database. What each survives, what each answers, and what the EU and California now require.",
        "llms": "the difference between invisible watermarks (such as SynthID), signed provenance metadata (C2PA), cryptographic hashes and perceptual fingerprints, what each survives, and the EU and California marking rules",
        "llms_full": "Compares invisible watermarking (for example Google's SynthID), signed provenance metadata (C2PA Content Credentials), cryptographic hashes (SHA-256), perceptual fingerprints and AI-detection classifiers: where the information lives, what handling each survives, and which question each answers. Explains why NIST's AI 100-4 report and the C2PA's durable-credential design combine them, and summarizes the machine-readable marking duty in Article 50(2) of the EU AI Act and the latent-disclosure duty in the California AI Transparency Act, both applying from August 2, 2026.",
        "takeaways": [
            "A watermark lives inside the content and tends to survive re-encoding. It needs its maker’s detector to read.",
            "Provenance metadata is a signed record with rich detail. It is lost when metadata is stripped.",
            "A cryptographic hash matches exact bytes only. A perceptual fingerprint matches content that looks or sounds the same.",
            "No single technique covers every case, so current systems combine them.",
        ],
        "body": """
        <article class="panel">
          <h2>How do the techniques compare in one table?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Five ways to connect content to information about it</caption>
              <thead>
                <tr><th scope="col">Technique</th><th scope="col">Lives in</th><th scope="col">Survives</th><th scope="col">Lost when</th><th scope="col">Answers</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Invisible watermark</th><td>The pixels, audio samples or word choices</td><td>Compression, resizing, format changes, often screenshots</td><td>Heavy editing, regeneration or paraphrasing</td><td>Did a participating tool produce or mark this?</td></tr>
                <tr><th scope="row">Signed provenance metadata (C2PA)</th><td>A manifest attached to the file or held in a repository</td><td>Any handling that keeps metadata intact</td><td>Screenshots and uploads that strip metadata</td><td>Who signed which statements about this file’s history?</td></tr>
                <tr><th scope="row">Cryptographic hash</th><td>A value computed from the file and stored in a record</td><td>Exact copies only</td><td>Any change, even one byte</td><td>Is this exactly the file that was recorded?</td></tr>
                <tr><th scope="row">Perceptual fingerprint</th><td>A value computed from how the content looks or sounds, stored in a database</td><td>Re-encoding, cropping, moderate edits</td><td>Substantial transformation; content missing from the database</td><td>Does this match a known work?</td></tr>
                <tr><th scope="row">AI-detection classifier</th><td>Nowhere. A model estimates from the content</td><td>Not applicable</td><td>Not applicable</td><td>Does this look machine-made? (a probability)</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>How does AI watermarking work?</h2>
          <p>An AI watermark is a pattern added during or just after generation that people cannot perceive and software can detect. In images, video and audio, the pattern is spread across the pixels or samples. In text, the generator nudges its word choices in a statistically detectable way.</p>
          <p>Google DeepMind’s SynthID is the best-known example. It launched for images in August 2023 and now covers text, audio and video from Google’s models. The text watermarking method was published in <em>Nature</em> and open-sourced in October 2024. Open-source watermarks exist as well, including Meta’s AudioSeal for speech and Adobe’s TrustMark for images.</p>
          <p>Two properties define what a watermark can do. It usually survives the routine handling that destroys metadata, because it is part of the content. And it is readable only with the matching detector, so each watermark answers a narrow question: whether a tool that uses this scheme marked the content. Unmarked content from another generator reads as clean.</p>
        </article>
        <article class="panel">
          <h2>How is provenance metadata different?</h2>
          <p>Provenance metadata is a signed record about a file. Under the C2PA standard, the record lists statements such as the capture device, the edits and whether generative AI was used, and it is signed so that any later change is detectable. It carries far more information than a watermark, it names who is vouching for that information, and anyone can verify it with open tools.</p>
          <p>Its weakness is the reverse of a watermark’s strength. The record sits beside the content and is easily left behind. <a href="/learn/c2pa-content-credentials/">C2PA Content Credentials explained</a> covers how manifests, signatures and trust lists work.</p>
        </article>
        <article class="panel">
          <h2>What is fingerprinting, and why are there two kinds?</h2>
          <p>A fingerprint is computed from content that already exists. Nothing is added to the file. The two kinds behave in opposite ways.</p>
          <ul>
            <li><strong>A cryptographic hash</strong>, such as SHA-256, turns a file into a fixed-length value. Identical files give the same value, and changing a single byte gives a completely different one. It is exact evidence that a file is the one that was recorded, and it tells you nothing about a re-encoded or edited copy.</li>
            <li><strong>A perceptual fingerprint</strong> is built from features people perceive, such as the shape of a melody or the structure of an image. Similar content gives similar fingerprints, so a re-encoded song still matches. Matching depends on a reference database: the system recognizes only works that someone registered with it. Platform content-matching systems for music and video work this way.</li>
          </ul>
          <p>The difference matters when you record your own work. A registry entry based on a cryptographic hash identifies exact bytes. Record the specific file you release, and record again when you publish a new master or export.</p>
        </article>
        <article class="panel">
          <h2>Which technique survives which kind of handling?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>What survives common handling: watermark, signed metadata, cryptographic hash, perceptual fingerprint</caption>
              <thead>
                <tr><th scope="col">Handling</th><th scope="col">Watermark</th><th scope="col">Metadata</th><th scope="col">Hash</th><th scope="col">Fingerprint</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Exact copy</th><td>Survives</td><td>Survives</td><td>Matches</td><td>Matches</td></tr>
                <tr><th scope="row">Re-compress or change format</th><td>Usually survives</td><td>Survives only if the tool carries it over</td><td>No match</td><td>Matches</td></tr>
                <tr><th scope="row">Screenshot or screen recording</th><td>Often survives</td><td>Lost</td><td>No match</td><td>Usually matches</td></tr>
                <tr><th scope="row">Upload to a platform that strips metadata</th><td>Usually survives</td><td>Lost unless the platform preserves it</td><td>No match after re-encoding</td><td>Matches</td></tr>
                <tr><th scope="row">Heavy edit, regeneration or paraphrase</th><td>May be lost</td><td>Lost, or shows the edit if tools record it</td><td>No match</td><td>May stop matching</td></tr>
              </tbody>
            </table>
          </div>
          <p>The pattern is why current systems layer the techniques. The C2PA’s durable Content Credentials pair a signed manifest with a watermark or fingerprint, so the detailed record can be recovered after the metadata is stripped. NIST’s report on reducing risks from synthetic content (AI 100-4) surveys the same methods and their limits and describes them as complementary. In December 2026, Google’s SynthID Detector began checking for C2PA Content Credentials alongside SynthID watermarks in one place.</p>
        </article>
        <article class="panel">
          <h2>What do the laws require?</h2>
          <ul>
            <li><strong>EU AI Act, Article 50(2).</strong> From August 2, 2026, providers of AI systems that generate synthetic audio, image, video or text must ensure outputs are “marked in a machine-readable format and detectable as artificially generated or manipulated,” using solutions that are effective, interoperable, robust and reliable as far as technically feasible. Recital 133 lists watermarks, metadata identifications, cryptographic methods, logging methods and fingerprints as techniques that can be used. Generative systems already on the market before August 2, 2026 had until December 2, 2026 to comply.</li>
            <li><strong>California AI Transparency Act.</strong> Operative August 2, 2026 and amended on September 30, 2026 by SB 1000, it requires covered providers to embed a latent disclosure in AI-generated image, video and audio content and to make a free disclosure verification tool available. SB 1000 removed the earlier requirement to offer a visible disclosure.</li>
          </ul>
          <p>Both laws describe outcomes and leave the choice of technique to the provider.</p>
        </article>
        <article class="panel">
          <h2>Which should a creator rely on?</h2>
          <p>Use each for its own job. Turn on Content Credentials where your tools support them, so the file carries its history. Record a cryptographic fingerprint of each release with a timestamp, so you can show exactly which file existed when. Register your catalog with the content-matching systems of the platforms you distribute through, so copies are recognized after re-encoding. Treat AI-detection scores as a signal to investigate, since a classifier gives a probability.</p>
          <p>None of these techniques decides ownership. They supply facts that an ownership claim rests on. Suede IP Registry records a file fingerprint, a wallet-signed creator claim, contributor metadata and a timestamp. It does not independently establish authorship or legal ownership, issue or verify licenses, or route royalties. <a href="/content-provenance/">Content provenance</a> explains how these facts fit together, and <a href="/proof-of-creation/">proof of creation</a> explains the claim record.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://registry.suedeai.ai/" rel="noopener">Register a work</a>
            <a class="button button--secondary" href="/content-provenance/">Read the provenance pillar</a>
          </div>
        </article>""",
        "faq_title": "Watermarks, provenance and fingerprints: common questions",
        "faq": [
            ("Can AI watermarks be removed?", "Sometimes. Watermarks are designed to survive compression, resizing and format changes, and they can be weakened or lost through heavy editing, regenerating the content with another model, or, for text, paraphrasing. Robustness varies by scheme and by media type, which is why watermarks are paired with other signals."),
            ("Is SynthID the same as C2PA?", "No. SynthID is Google's invisible watermark, embedded in the content itself and read with Google's detector. C2PA is an open standard for signed provenance metadata attached to a file. They are complementary, and since December 2026 Google's SynthID Detector checks for C2PA Content Credentials as well as SynthID watermarks."),
            ("Does a watermark identify who owns a work?", "No. An AI watermark indicates that a particular tool generated or marked the content. Ownership is a legal question answered by copyright law, contracts and records of creation."),
            ("Can I watermark my own human-made work?", "Yes. Open-source and commercial watermarking tools let creators embed an identifier in images and audio, and many creative applications can attach Content Credentials at export. Combining a watermark with a signed credential makes the credential recoverable when metadata is stripped."),
            ("Do AI detectors work without watermarks?", "AI-detection classifiers estimate whether content looks machine-made from its statistical patterns, with no embedded signal to read. Their output is a probability, with false positives and false negatives, so it works best as a prompt for a closer look."),
            ("What is the difference between a hash and a perceptual fingerprint?", "A cryptographic hash matches only an exact copy of a file; changing one byte produces a different value. A perceptual fingerprint is built from how content looks or sounds, so it still matches after re-encoding or cropping. Hashes suit exact records of a specific file. Perceptual fingerprints suit finding copies."),
        ],
        "sources": [
            ("NIST AI 100-4, Reducing Risks Posed by Synthetic Content: An Overview of Technical Approaches to Digital Content Transparency", "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf"),
            ("C2PA Explainer, version 2.4 (durable Content Credentials, hard and soft bindings)", "https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html"),
            ("Google DeepMind, SynthID", "https://deepmind.google/models/synthid/"),
            ("Dathathri et al., Scalable watermarking for identifying large language model outputs, Nature (October 2024)", "https://www.nature.com/articles/s41586-024-08025-4"),
            ("Google, New updates to SynthID Detector (December 10, 2026)", "https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector"),
            ("Regulation (EU) 2024/1689 (AI Act), Article 50 and Recital 133", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
            ("Regulation (EU) 2026/1744 (transitional period for the Article 50(2) marking duty)", "https://eur-lex.europa.eu/eli/reg/2026/1744/oj"),
            ("California Business and Professions Code § 22757 et seq. (California AI Transparency Act, SB 942)", "https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240SB942"),
            ("Morrison Foerster, California revamps AI transparency requirements (SB 1000, October 2026)", "https://www.mofo.com/resources/insights/261001-california-revamps-ai-transparency-requirements"),
            ("NIST, FIPS 180-4: Secure Hash Standard (SHA-256)", "https://csrc.nist.gov/pubs/fips/180-4/upd1/final"),
        ],
        "related": ["c2pa-content-credentials", "how-to-document-your-creative-process", "machine-readable-licensing-for-ai"],
    },
]
