const { getEnv } = require("./_shared.js");

function page(title, body) {
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">`
    + `<meta name="viewport" content="width=device-width, initial-scale=1">`
    + `<meta name="robots" content="noindex, nofollow"><title>${title} | Suede</title>`
    + `<link rel="stylesheet" href="/assets/css/site.css"></head>`
    + `<body><main class="site-shell"><section class="section"><article class="panel">`
    + `<h1>${title}</h1><p>${body}</p><p><a class="button button--secondary" href="https://suedeai.org/">Back to Suede</a></p>`
    + `</article></section></main></body></html>`;
}

function sendHtml(res, status, title, body) {
  res.statusCode = status;
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.end(page(title, body));
}

const UUID_TOKEN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

function getToken(req) {
  try {
    const u = new URL(req.url, "https://suedeai.org");
    const q = u.searchParams.get("token");
    if (q) return q.trim();
  } catch (_) {}
  if (req.body && typeof req.body === "object" && req.body.token) return String(req.body.token).trim();
  if (typeof req.body === "string") {
    const m = req.body.match(/(?:^|&)token=([^&\s]+)/);
    if (m) {
      try { return decodeURIComponent(m[1].replace(/\+/g, " ")); }
      catch (_) { return ""; }
    }
  }
  return "";
}

module.exports = async (req, res) => {
  if (req.method !== "GET" && req.method !== "POST") {
    res.statusCode = 405; res.end("Method not allowed."); return;
  }
  const token = getToken(req);
  if (!UUID_TOKEN.test(token)) {
    sendHtml(res, 400, "Invalid unsubscribe link",
      "This unsubscribe link is missing or invalid. Use the link from the email you received.");
    return;
  }
  const url = getEnv("SUPABASE_URL");
  const key = getEnv("SUPABASE_PUBLISHABLE_KEY") || getEnv("SUPABASE_ANON_KEY");

  // A token supplied to an unconfigured endpoint was not processed. Keep the
  // same generic message regardless of token contents so configuration state
  // cannot become a token-validity oracle.
  if (token && (!url || !key)) {
    sendHtml(res, 503, "Unsubscribe not complete",
      "We could not process this request right now. Please open this unsubscribe link again in a few minutes.");
    return;
  }

  if (token && url && key) {
    try {
      const response = await fetch(`${url}/rest/v1/rpc/marketing_unsubscribe`, {
        method: "POST",
        headers: { apikey: key, Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
        body: JSON.stringify({ p_token: token }),
        signal: AbortSignal.timeout(5000),
      });
      // The RPC deliberately returns true for both known and unknown tokens.
      // Requiring its boolean acknowledgment detects missing grants/schema and
      // provider errors without revealing whether a token matched a subscriber.
      if (!response.ok || (await response.text()).trim() !== "true") {
        sendHtml(res, 503, "Unsubscribe not complete",
          "We could not process this request right now. Please open this unsubscribe link again in a few minutes.");
        return;
      }
    } catch (_) {
      // Keep the URL token and provider response out of logs and the page.
      sendHtml(res, 503, "Unsubscribe not complete",
        "We could not process this request right now. Please open this unsubscribe link again in a few minutes.");
      return;
    }
  }

  sendHtml(res, 200, "You&rsquo;re unsubscribed",
    "You won&rsquo;t receive further re-engagement emails from Suede. If this was a mistake, just reply to any Suede email and we&rsquo;ll sort it out.");
};
