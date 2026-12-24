// Files each accepted form lead in the Suede Agent Studio CRM as it arrives.
// On when SUEDE_LEAD_INTAKE_SECRET is set (the same value as Studio's
// INTAKE_SEO_SOURCE_SECRET, shared with the other Suede lead forms). The
// Supabase row and the team email stay as the other two copies, so a CRM
// outage never loses a lead or changes what the visitor sees. Studio cuts
// over-long fields and redacts credentials before it stores anything.
//
// The book form does not use this: a reader who asks for the preview has
// asked for the preview, not for a sales call.
const { createHash, createHmac } = require("node:crypto");

const HUB = "https://agents.suedeai.ai/api/intake/events";
const SOURCE = "seo-site";
const MIN_SECRET_BYTES = 32;
const TIMEOUT_MS = 4000;
const MESSAGE_MAX = 2000;
const CUT = "\n[Cut short. The full message is in the team email.]";

function getSecret() {
  const secret = String(process.env.SUEDE_LEAD_INTAKE_SECRET || "").trim();
  return Buffer.byteLength(secret) >= MIN_SECRET_BYTES ? secret : "";
}

/** "Label: value" lines for the fields that were filled in, then the visitor's own words. */
function buildMessage(facts, message) {
  const lines = Object.entries(facts)
    .filter(([, value]) => value)
    .map(([label, value]) => `${label}: ${value}`);
  const text = [lines.join("\n"), message].filter(Boolean).join("\n\n");
  return text.length <= MESSAGE_MAX ? text : text.slice(0, MESSAGE_MAX - CUT.length) + CUT;
}

/** Scheme and host only: a path or query can carry personal data. A profile link stays in the message. */
function siteOrigin(value) {
  try {
    const url = new URL(/^[a-z][a-z0-9+.-]*:/i.test(value) ? value : `https://${value}`);
    const web = ["http:", "https:"].includes(url.protocol) && url.hostname.includes(".");
    return web && !/(^|\.)linkedin\.com$/i.test(url.hostname) ? `${url.origin}/` : "";
  } catch {
    return "";
  }
}

/**
 * The browser asked not to be tracked (Global Privacy Control or Do Not
 * Track). Studio keeps such a lead and never reports it to an ad platform.
 */
function trackingDisabled(headers) {
  return ["sec-gpc", "dnt"].some((name) => String((headers && headers[name]) || "").trim() === "1");
}

function buildEvent({ property, service, name, email, message = "", facts = {}, website = "", attribution = {}, gate, headers }, at = new Date()) {
  const occurredAt = at.toISOString();
  const text = buildMessage(facts, message);
  const site = website ? siteOrigin(website) : "";
  const utm = Object.entries(attribution).filter(([, value]) => value);
  // The same form sent twice in a day is one lead; a different message is a new one.
  const id = createHash("sha256")
    .update(JSON.stringify([property, email.toLowerCase(), text, occurredAt.slice(0, 10)]))
    .digest("hex");
  return {
    id: `org:${id}`,
    kind: "lead",
    property,
    occurredAt,
    summary: service,
    person: { name, email },
    details: { service, ...(text ? { message: text } : {}), ...(site ? { website: site } : {}) },
    ...(utm.length ? { attribution: Object.fromEntries(utm) } : {}),
    ...(trackingDisabled(headers) ? { trackingDisabled: true } : {}),
    // A borderline submission waits in Studio's daily digest for a person to
    // look at, instead of opening a contact and a call task.
    ...(gate && gate.verdict === "review" ? { suspectedSpam: { reason: gate.reasons.join(", ").slice(0, 120) || "review" } } : {}),
  };
}

async function post(body, secret) {
  const timestamp = String(Math.floor(Date.now() / 1000));
  const signature = createHmac("sha256", secret).update(`${timestamp}.${body}`).digest("hex");
  try {
    const response = await fetch(HUB, {
      method: "POST",
      redirect: "error",
      signal: AbortSignal.timeout(TIMEOUT_MS),
      headers: {
        "Content-Type": "application/json",
        "x-suede-intake-source": SOURCE,
        "x-suede-intake-timestamp": timestamp,
        "x-suede-intake-signature": `v1=${signature}`,
      },
      body,
    });
    return response.status;
  } catch {
    return 0;
  }
}

/**
 * True when Studio stored the lead. Never throws. One retry after a network
 * failure or a 5xx; the event id is stable, so a repeat is the same lead.
 */
async function fileLead(lead) {
  const secret = getSecret();
  if (!secret) {
    return false;
  }
  const body = JSON.stringify(buildEvent(lead));
  let status = await post(body, secret);
  if (status === 0 || status >= 500) {
    status = await post(body, secret);
  }
  if (status !== 202) {
    console.error(JSON.stringify({ event: "crm_lead_failed", form: lead.property, status }));
  }
  return status === 202;
}

module.exports = { buildEvent, fileLead };
