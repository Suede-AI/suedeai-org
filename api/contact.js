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

module.exports = async (req, res) => {
  if (!allowPostOnly(req, res)) {
    return;
  }

  const fields = getRequestFields(req);

  // Honeypot: a hidden field humans never fill. Everything else is scored by
  // the spam gate. Either way a bot gets the same success answer a person
  // gets, and nothing is stored or emailed.
  const honeypot = Boolean(normalizeText(fields.company_url));
  const gate = assessSubmission({ form: "contact", fields, headers: req.headers });
  if (honeypot || gate.verdict === "drop") {
    logDrop(honeypot ? { ...gate, reasons: ["honeypot", ...gate.reasons] } : gate, fields);
    if (wantsJson(req)) {
      sendJson(res, 200, { ok: true, redirectTo: "/contact/thanks/" });
      return;
    }
    redirect(res, "/contact/thanks/");
    return;
  }

  const name = normalizeText(fields.name);
  const email = normalizeText(fields.email);
  const topic = normalizeText(fields.topic);
  const message = normalizeText(fields.message);

  if (!name || !message || !email || !isValidEmail(email)) {
    if (wantsJson(req)) {
      sendJson(res, 400, { error: "Name, email, and message are required." });
      return;
    }

    res.statusCode = 400;
    res.setHeader("Content-Type", "text/plain; charset=utf-8");
    res.end("Name, email, and message are required.");
    return;
  }

  const table = process.env.SUPABASE_CONTACT_TABLE || "contact_inquiries";
  const crm = fileLead({
    property: "suedeai.org/contact",
    service: "Contact form",
    name,
    email,
    message,
    facts: { Topic: topic },
    gate,
    headers: req.headers,
  });
  const result = await insertRow(table, {
    name,
    email,
    topic,
    message,
    source: "suedeai.org",
    submitted_at: new Date().toISOString(),
  });

  if (!result.ok) {
    logInsertFailure("contact", result);
  }
  const filed = await crm;

  const notifyTo = getEnv("CONTACT_NOTIFY_TO");
  const sender = getEnv("CONTACT_EMAIL_FROM");
  let notified = false;

  if (notifyTo && sender) {
    const emailResult = await sendEmail({
      from: sender,
      to: [notifyTo],
      subject: `${reviewPrefix(gate)}New suedeai.org contact${topic ? `: ${topic}` : ""}`,
      text: `Name: ${name}\nEmail: ${email}\nTopic: ${topic || "(none)"}\n\n${message}${!result.ok ? `\n\nCapture status: Supabase storage failed (HTTP ${result.status || "unknown"}); this email is the recovery copy.` : ""}${reviewNote(gate)}`,
      reply_to: email,
    });

    notified = Boolean(emailResult && emailResult.ok);
    if (!notified) {
      console.error("[contact] email notification failed", {
        status: emailResult && emailResult.status,
      });
    }
  }

  // The database row, the notification email and the CRM contact are three
  // copies of the same lead. Report success when any one landed.
  if (!result.ok && !notified && !filed) {
    sendLeadLost(req, res);
    return;
  }

  if (wantsJson(req)) {
    sendJson(res, 200, { ok: true, redirectTo: "/contact/thanks/" });
    return;
  }

  redirect(res, "/contact/thanks/");
};
