const test = require("node:test");
const assert = require("node:assert");

const { sendEmail } = require("../api/_shared");

const RELAY_URL = "https://relay.example.test/functions/v1/site-email-relay";
const message = { from: "site@suedeai.org", to: ["team@example.com"], subject: "New lead", text: "Hello" };

function withEnv(env, fn) {
  const keys = ["RESEND_API_KEY", "EMAIL_RELAY_URL", "EMAIL_RELAY_SECRET"];
  const saved = Object.fromEntries(keys.map((k) => [k, process.env[k]]));
  for (const k of keys) delete process.env[k];
  Object.assign(process.env, env);
  const errors = console.error;
  console.error = () => {};
  return Promise.resolve(fn()).finally(() => {
    console.error = errors;
    for (const k of keys) {
      if (saved[k] === undefined) delete process.env[k];
      else process.env[k] = saved[k];
    }
  });
}

function stubFetch(resendStatus, relayStatus = 200) {
  const calls = [];
  global.fetch = async (url, opts) => {
    calls.push({ url: String(url), headers: (opts && opts.headers) || {}, body: opts && opts.body });
    const status = String(url).startsWith(RELAY_URL) ? relayStatus : resendStatus;
    if (status === "throw") throw new TypeError("fetch failed");
    return { ok: status >= 200 && status < 300, status, text: async () => "" };
  };
  return calls;
}

const relayEnv = { RESEND_API_KEY: "re_revoked", EMAIL_RELAY_URL: RELAY_URL, EMAIL_RELAY_SECRET: "s".repeat(64) };

test("a rejected Resend key falls back to the relay with the secret header", () =>
  withEnv(relayEnv, async () => {
    const calls = stubFetch(401);
    const result = await sendEmail(message);
    assert.equal(result.ok, true);
    assert.equal(calls.length, 2);
    assert.equal(calls[1].url, RELAY_URL);
    assert.equal(calls[1].headers["x-relay-secret"], "s".repeat(64));
    assert.deepEqual(JSON.parse(calls[1].body), message);
  }));

test("a missing Resend key and a network error also use the relay", () =>
  withEnv({ EMAIL_RELAY_URL: RELAY_URL, EMAIL_RELAY_SECRET: "x".repeat(64) }, async () => {
    const calls = stubFetch(200);
    assert.equal((await sendEmail(message)).ok, true);
    assert.equal(calls.length, 1);
    assert.equal(calls[0].url, RELAY_URL);
  }).then(() =>
    withEnv(relayEnv, async () => {
      stubFetch("throw");
      assert.equal((await sendEmail(message)).ok, true);
    })));

test("a Resend validation error is not retried through the relay", () =>
  withEnv(relayEnv, async () => {
    const calls = stubFetch(422);
    const result = await sendEmail(message);
    assert.equal(result.ok, false);
    assert.equal(result.status, 422);
    assert.equal(calls.length, 1);
  }));

test("without relay settings a failure is reported as before", () =>
  withEnv({ RESEND_API_KEY: "re_revoked" }, async () => {
    const calls = stubFetch(401);
    const result = await sendEmail(message);
    assert.equal(result.ok, false);
    assert.equal(result.status, 401);
    assert.equal(calls.length, 1);
  }));

test("a relay failure is reported with both statuses", () =>
  withEnv(relayEnv, async () => {
    stubFetch(401, 502);
    const result = await sendEmail(message);
    assert.equal(result.ok, false);
    assert.equal(result.status, 502);
    assert.equal(result.direct.status, 401);
  }));
