const test = require("node:test");
const assert = require("node:assert/strict");
const { createHmac } = require("node:crypto");

const SECRET = "x".repeat(40);
const HUB = "https://agents.suedeai.ai/api/intake/events";
Object.assign(process.env, {
  SUPABASE_URL: "https://example.supabase.co",
  SUPABASE_PUBLISHABLE_KEY: "test-key",
  RESEND_API_KEY: "re_test",
  CONTACT_NOTIFY_TO: "team@example.com",
  CONTACT_EMAIL_FROM: "site@example.com",
  INVESTOR_NOTIFY_TO: "team@example.com",
  INVESTOR_EMAIL_FROM: "site@example.com",
});

const forms = {
  contact: { body: { name: "Pat Lee", email: "pat@acme.co", topic: "Partnership", message: "Do you work with podcasters?" }, property: "suedeai.org/contact", service: "Contact form", keeps: ["Topic: Partnership", "Do you work with podcasters?"] },
  "book-call": { body: { name: "Pat Lee", email: "pat@acme.co", topic: "Investing", company: "Acme", timeframe: "This week", message: "Talk about the book" }, property: "suedeai.org/book-a-call", service: "Call request", keeps: ["Company: Acme", "Timeframe: This week", "Talk about the book"] },
  investors: { body: { name: "Pat Lee", email: "pat@acme.co", firm: "Acme Ventures", check_size: "$1M+", website: "https://acme.co/team?id=7", intent_deck: "yes", utm_source: "x" }, property: "suedeai.org/investors", service: "Investor inquiry", keeps: ["Firm: Acme Ventures", "Check size: $1M+", "Asked for: deck", "Okay to send updates: no"] },
};

async function submit(name, { headers = {}, body = {}, crm = [202], stored = true, mailed = true, secret = SECRET } = {}) {
  if (secret) process.env.SUEDE_LEAD_INTAKE_SECRET = secret; else delete process.env.SUEDE_LEAD_INTAKE_SECRET;
  const answers = [...crm];
  const sent = [];
  global.fetch = async (url, options) => {
    if (String(url) === HUB) {
      sent.push(options);
      const answer = answers.length > 1 ? answers.shift() : answers[0];
      if (answer === "throw") throw new TypeError("fetch failed");
      return { ok: answer < 300, status: answer, text: async () => "" };
    }
    const ok = String(url).includes("supabase") ? stored : mailed;
    return { ok, status: ok ? 200 : 500, text: async () => "" };
  };
  const logged = [];
  const saved = { error: console.error, warn: console.warn };
  console.error = console.warn = (...parts) => logged.push(parts.map(String).join(" "));
  const res = { setHeader() {}, end(text) { this.body = text; } };
  try {
    await require(`../api/${name}.js`)({
      method: "POST",
      headers: { accept: "application/json", origin: "https://suedeai.org", ...headers },
      body: { form_ts: (Date.now() - 30_000).toString(36), ...(forms[name] || {}).body, ...body },
    }, res);
  } finally {
    Object.assign(console, saved);
  }
  return { res, sent, events: sent.map((options) => JSON.parse(options.body)), logged: logged.join("\n") };
}

for (const [name, { property, service, keeps }] of Object.entries(forms)) {
  test(`${name}: files one signed lead with what the visitor wrote`, async () => {
    const { res, sent, events } = await submit(name);
    assert.equal(res.statusCode, 200);
    assert.equal(events.length, 1);
    const [event] = events;
    assert.equal(event.kind, "lead");
    assert.equal(event.property, property);
    assert.equal(event.details.service, service);
    assert.deepEqual(event.person, { name: "Pat Lee", email: "pat@acme.co" });
    assert.match(event.id, /^[A-Za-z0-9][A-Za-z0-9:_.-]{7,127}$/);
    assert.equal(event.suspectedSpam, undefined);
    for (const text of keeps) assert.ok(event.details.message.includes(text), text);
    const { headers, body } = sent[0];
    assert.equal(headers["x-suede-intake-source"], "seo-site");
    assert.equal(headers["x-suede-intake-signature"], `v1=${createHmac("sha256", SECRET).update(`${headers["x-suede-intake-timestamp"]}.${body}`).digest("hex")}`);
  });

  test(`${name}: a browser that asked not to be tracked is flagged, and only then`, async () => {
    for (const [headers, flag] of [[{ "sec-gpc": "1" }, true], [{ dnt: "1" }, true], [{ dnt: "0" }, undefined]]) {
      const { res, events } = await submit(name, { headers });
      assert.equal(res.statusCode, 200);
      assert.equal(events[0].trackingDisabled, flag);
    }
  });

  test(`${name}: a CRM outage changes nothing for the visitor and is logged without their details`, async () => {
    const { res, events, logged } = await submit(name, { crm: ["throw"] });
    assert.equal(res.statusCode, 200);
    assert.equal(events.length, 2, "one retry");
    assert.equal(events[0].id, events[1].id);
    assert.match(logged, /crm_lead_failed/);
    assert.doesNotMatch(logged, /pat|acme/i);
  });

  test(`${name}: the CRM copy alone keeps the lead; losing all three answers 503`, async () => {
    assert.equal((await submit(name, { stored: false, mailed: false })).res.statusCode, 200);
    assert.equal((await submit(name, { stored: false, mailed: false, crm: [500] })).res.statusCode, 503);
  });

  test(`${name}: sends nothing without the secret, for a bot, or for an incomplete form`, async () => {
    assert.equal((await submit(name, { secret: "" })).events.length, 0);
    assert.equal((await submit(name, { secret: "short" })).events.length, 0);
    assert.equal((await submit(name, { body: { company_url: "https://spam.example" } })).events.length, 0);
    assert.equal((await submit(name, { body: { email: "nope" } })).events.length, 0);
  });
}

test("a rejected lead is not retried", async () => {
  assert.equal((await submit("contact", { crm: [401] })).events.length, 1);
});

test("a submission the spam gate wants reviewed is marked, so it opens no contact", async () => {
  // Markup in a message (3) sits between the review and drop lines.
  const { events } = await submit("contact", { body: { message: "Hello, <b>we build podcasts</b> and want to talk" } });
  assert.equal(events.length, 1);
  assert.ok(events[0].suspectedSpam.reason);
});

test("the same form twice is one lead; a new message is another", async () => {
  const first = (await submit("contact")).events[0].id;
  assert.equal((await submit("contact")).events[0].id, first);
  assert.notEqual((await submit("contact", { body: { message: "A second question" } })).events[0].id, first);
});

test("investors: keeps the site's origin only, the campaign, and which site the form was on", async () => {
  const { events: [event] } = await submit("investors", { body: { source: "suedeai.ai/investors" } });
  assert.equal(event.property, "suedeai.ai/investors");
  assert.equal(event.details.website, "https://acme.co/");
  assert.deepEqual(event.attribution, { utm_source: "x" });
  const profile = (await submit("investors", { body: { website: "https://www.linkedin.com/in/pat" } })).events[0];
  assert.equal(profile.details.website, undefined);
  assert.match(profile.details.message, /linkedin\.com\/in\/pat/);
});

test("a long message is cut inside the hub's limit and says so", async () => {
  const { events: [event] } = await submit("contact", { body: { message: "word ".repeat(800) } });
  assert.ok(event.details.message.length <= 2000);
  assert.match(event.details.message, /Cut short/);
});

test("book requests are not filed as sales leads", async () => {
  const { res, events } = await submit("book", { body: { name: "Pat Lee", email: "pat@acme.co" } });
  assert.equal(res.statusCode, 200);
  assert.equal(events.length, 0);
});
