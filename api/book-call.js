const {
  allowPostOnly,
  getEnv,
  getRequestFields,
  insertRow,
  isValidEmail,
  logInsertFailure,
  normalizeText,
  redirect,
  sendEmail,
  sendJson,
  sendLeadLost,
  wantsJson,
} = require("./_shared");
const { fileLead } = require("./_crm");
const { assessSubmission, logDrop, reviewNote, reviewPrefix } = require("./_spam-gate");

const SOURCE = "suedeai.org/book-a-call";
const SUCCESS_REDIRECT = "/book-a-call/thanks/";

function buildAutoresponder({ name, topic }) {
  const hi = name ? ` ${name}` : "";
  const lines = [
    `Hi${hi},`,
    "",
    "Thanks for the call request — I read these personally.",
    "",
    topic
      ? `I'll reply from this address within 1-2 business days with times that work to talk about ${topic.toLowerCase()}.`
      : "I'll reply from this address within 1-2 business days with times that work.",
    "",
    "In the meantime, the full preview of Stake Your Claim is here: https://suedeai.org/full-preview/",
    "",
    "— Jason",
    "https://suedeai.org/",
  ];
  return { subject: "Got your call request — Suede", text: lines.join("\n") };
}

module.exports = async (req, res) => {
  if (!allowPostOnly(req, res)) {
    return;
  }

  const fields = getRequestFields(req);

  // Honeypot: a hidden field humans never fill. Everything else is scored by
  // the spam gate. Either way a bot gets the same success answer a person
  // gets, and nothing is stored or emailed.
  const honeypot = Boolean(normalizeText(fields.company_url));
  const gate = assessSubmission({ form: "book-call", fields, headers: req.headers });
  if (honeypot || gate.verdict === "drop") {
    logDrop(honeypot ? { ...gate, reasons: ["honeypot", ...gate.reasons] } : gate, fields);
    if (wantsJson(req)) {
      sendJson(res, 200, { ok: true, redirectTo: SUCCESS_REDIRECT });
      return;
    }
    redirect(res, SUCCESS_REDIRECT);
    return;
  }

  const name = normalizeText(fields.name);
  const email = normalizeText(fields.email);
  const topic = normalizeText(fields.topic);
  const company = normalizeText(fields.company);
  const message = normalizeText(fields.message);
  const timeframe = normalizeText(fields.timeframe);

  if (!name || !message || !email || !isValidEmail(email)) {
    const errorMessage = "Name, email, and message are required.";
    if (wantsJson(req)) {
      sendJson(res, 400, { error: errorMessage });
      return;
    }
    res.statusCode = 400;
    res.setHeader("Content-Type", "text/plain; charset=utf-8");
    res.end(errorMessage);
    return;
  }

  const table = process.env.SUPABASE_CALL_TABLE || "call_requests";
  const crm = fileLead({
    property: SOURCE,
    service: "Call request",
    name,
    email,
    message,
    facts: { Topic: topic, Company: company, Timeframe: timeframe },
    gate,
    headers: req.headers,
  });
  const result = await insertRow(table, {
    name,
    email,
    topic,
    company,
    message,
    timeframe,
    source: SOURCE,
    submitted_at: new Date().toISOString(),
  });

  if (!result.ok) {
    logInsertFailure("book-call", result);
  }
  const filed = await crm;

  const sender = getEnv("BOOK_EMAIL_FROM") || getEnv("CONTACT_EMAIL_FROM");
  const notifyTo = getEnv("CALL_NOTIFY_TO") || getEnv("CONTACT_NOTIFY_TO");

  let notified = false;

  if (sender && notifyTo) {
    const summary = [
      `Name: ${name}`,
      `Email: ${email}`,
      `Topic: ${topic || "(none)"}`,
      `Company: ${company || "(none)"}`,
      `Timeframe: ${timeframe || "(none)"}`,
      ...(!result.ok ? [`Storage status: Supabase insert failed (HTTP ${result.status || "unknown"}); this email is the recovery copy.`] : []),
      "",
      message,
    ].join("\n");

    const notifyResult = await sendEmail({
      from: sender,
      to: [notifyTo],
      subject: `${reviewPrefix(gate)}New call request${topic ? `: ${topic}` : ""}`,
      text: summary + reviewNote(gate),
      reply_to: email,
    });
    notified = Boolean(notifyResult && notifyResult.ok);
    if (!notified) {
      console.error("[book-call] email notification failed", {
        status: notifyResult && notifyResult.status,
      });
    }
  }

  // The row, the notification and the CRM contact are three copies of the
  // lead. Fail only when none landed, and then before the autoresponder
  // promises a reply.
  if (!result.ok && !notified && !filed) {
    sendLeadLost(req, res);
    return;
  }

  if (sender) {
    const auto = buildAutoresponder({ name, topic });
    await sendEmail({
      from: sender,
      to: [email],
      subject: auto.subject,
      text: auto.text,
      reply_to: notifyTo || sender,
    });
  }

  if (wantsJson(req)) {
    sendJson(res, 200, { ok: true, redirectTo: SUCCESS_REDIRECT });
    return;
  }

  redirect(res, SUCCESS_REDIRECT);
};
