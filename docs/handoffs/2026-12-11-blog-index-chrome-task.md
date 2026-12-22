# Handoff: blog indexing task for Claude in Chrome (2026-12-11)

The Search Console and Bing Webmaster Tools steps from
`2026-12-11-blog-index.md` need a signed-in browser, so they go to Claude in
Chrome. Open Chrome signed in to the Google account that owns the
suedeai.org property, open the Claude extension, and paste the prompt below.
Paste the report it returns into the "Results" section of this file.

## Prompt to paste

```text
Get the new suedeai.org blog pages indexed in Google Search Console and Bing
Webmaster Tools. I'm already signed in to both. Work in a new tab.

Rules:
- Only submit sitemaps, inspect URLs and click "Request indexing". Don't
  change settings, users, ownership, verification, removals or anything else.
- If a sign-in, verification or 2-step prompt appears, stop and ask me.
- If Google says the daily indexing request quota is reached, stop requesting,
  finish the read-only checks, and list which URLs are still waiting.

1. Google Search Console (https://search.google.com/search-console)
   a. Pick the suedeai.org property. Use the Domain property
      (sc-domain:suedeai.org) if there is one, otherwise https://suedeai.org/.
   b. Sitemaps: submit "sitemap.xml" (https://suedeai.org/sitemap.xml), even
      if it is already listed, so Google re-reads it. Then submit
      "blog/feed.xml" too. Note each one's status, last read date and
      discovered pages count.
   c. URL Inspection: inspect each URL below, in this order. If it says
      "URL is not on Google", click "Request indexing" and wait for the
      confirmation. If it says "URL is on Google", don't request anything,
      just note it.
        https://suedeai.org/blog/
        https://suedeai.org/blog/seo-for-small-business/
        https://suedeai.org/blog/google-search-console-guide/
        https://suedeai.org/blog/on-page-seo-checklist/
        https://suedeai.org/blog/zero-click-search/
        https://suedeai.org/blog/local-seo-google-business-profile/
        https://suedeai.org/blog/what-is-e-e-a-t/
        https://suedeai.org/blog/ai-generated-content-seo/
        https://suedeai.org/blog/is-seo-dead/
        https://suedeai.org/blog/chatgpt-shopping/
        https://suedeai.org/blog/generative-engine-optimization-services/
        https://suedeai.org/blog/generative-engine-optimization-tools/
        https://suedeai.org/blog/how-to-appear-in-google-ai-overviews/
      If quota is left after those, continue with:
        https://suedeai.org/blog/what-is-suede-seo/
        https://suedeai.org/blog/geo-vs-aeo-vs-seo/
        https://suedeai.org/blog/how-to-get-cited-by-chatgpt-and-perplexity/
        https://suedeai.org/blog/should-you-block-ai-crawlers/
        https://suedeai.org/blog/what-is-llms-txt/
        https://suedeai.org/blog/schema-markup-for-ai-search/
        https://suedeai.org/blog/how-to-measure-ai-visibility/
        https://suedeai.org/blog/entity-seo-for-small-businesses/
        https://suedeai.org/blog/how-to-write-answer-first-content/
        https://suedeai.org/blog/technical-seo-for-ai-search/
        https://suedeai.org/blog/digital-pr-for-geo/
      For each URL also note the "Page indexing" line, the Google-selected
      canonical if shown, and whether the live test reports a problem.
   d. Pages report (Indexing > Pages): note any /blog/ URL listed under
      "Discovered - currently not indexed", "Crawled - currently not
      indexed", "Duplicate" or any error reason.

2. Bing Webmaster Tools (https://www.bing.com/webmasters)
   a. Pick the suedeai.org site.
   b. Sitemaps: make sure https://suedeai.org/sitemap.xml is listed; if not,
      submit it. Note its status and last crawled date.
   c. URL Submission: if there is quota, submit the URLs from list 1c's
      first block. (IndexNow already sent them; this is a backup.)

When done, give me one table: URL | Google status before | action taken |
Bing submitted (yes/no) | notes. Under it list the sitemap statuses, any
/blog/ URLs from the Pages report, and every URL still waiting because of
quota.
```

## Follow-up

- URLs left over because of quota: paste the second block into the same
  prompt tomorrow (Google sets a daily limit on indexing requests per
  property and doesn't publish the number).
- In two to three weeks, run step 1d again by itself.

## Results

_Not run yet._
