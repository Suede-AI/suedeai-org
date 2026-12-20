const test = require("node:test");
const assert = require("node:assert/strict");

const handler = require("../api/unsubscribe.js");
const TOKEN = "00000000-0000-4000-8000-000000000000";

function makeReq(url = `/api/unsubscribe?token=${TOKEN}`, body) {
  return { method: "GET", url, body };
}

function makeRes() {
  return {
    statusCode: 0,
    headers: {},
    body: "",
    setHeader(k, v) { this.headers[k] = v; },
    end(payload) { this.body = payload || ""; },
  };
}

function setConfig(configured = true) {
  if (configured) {
    process.env.SUPABASE_URL = "https://example.supabase.co";
    process.env.SUPABASE_PUBLISHABLE_KEY = "synthetic-test-key";
  } else {
    delete process.env.SUPABASE_URL;
    delete process.env.SUPABASE_PUBLISHABLE_KEY;
    delete process.env.SUPABASE_ANON_KEY;
  }
}

test("unsubscribe succeeds only after the generic-true RPC acknowledgment", async () => {
  setConfig();
  let call;
  global.fetch = async (url, init) => {
    call = { url: String(url), init };
    return { ok: true, status: 200, text: async () => "true" };
  };
  const res = makeRes();
  await handler(makeReq(), res);
  assert.equal(res.statusCode, 200);
  assert.match(res.body, /You&rsquo;re unsubscribed/);
  assert.match(call.url, /\/rpc\/marketing_unsubscribe$/);
  assert.equal(JSON.parse(call.init.body).p_token, TOKEN);
  assert.doesNotMatch(call.init.body, /email|subscriber/i);
});

test("unknown tokens retain the RPC's generic success response", async () => {
  setConfig();
  global.fetch = async () => ({ ok: true, status: 200, text: async () => "true" });
  const res = makeRes();
  await handler(makeReq(`/api/unsubscribe?token=11111111-1111-4111-8111-111111111111`), res);
  assert.equal(res.statusCode, 200);
  assert.match(res.body, /You&rsquo;re unsubscribed/);
});

test("RPC errors and network failures return a generic retryable error", async () => {
  setConfig();
  for (const fetcher of [
    async () => ({ ok: false, status: 500, text: async () => "private backend detail" }),
    async () => ({ ok: true, status: 200, text: async () => "false" }),
    async () => { throw new Error("private network detail"); },
  ]) {
    global.fetch = fetcher;
    const res = makeRes();
    await handler(makeReq(), res);
    assert.equal(res.statusCode, 503);
    assert.match(res.body, /Unsubscribe not complete/);
    assert.match(res.body, /open this unsubscribe link again/);
    assert.doesNotMatch(res.body, /private|00000000|11111111/);
  }
});

test("missing Supabase configuration does not claim that a supplied token was processed", async () => {
  setConfig(false);
  global.fetch = async () => { throw new Error("fetch should not run"); };
  const res = makeRes();
  await handler(makeReq(), res);
  assert.equal(res.statusCode, 503);
  assert.match(res.body, /Unsubscribe not complete/);
});

test("malformed form encoding does not crash the generic response", async () => {
  setConfig();
  let requests = 0;
  global.fetch = async () => { requests += 1; return { ok: true, status: 200, text: async () => "true" }; };
  const res = makeRes();
  await handler(makeReq("/api/unsubscribe", "token=%E0%A4%A"), res);
  assert.equal(res.statusCode, 400);
  assert.match(res.body, /Invalid unsubscribe link/);
  assert.equal(requests, 0);
});

test("missing and syntactically invalid tokens receive one generic invalid-link response", async () => {
  setConfig();
  let requests = 0;
  global.fetch = async () => { requests += 1; throw new Error("fetch should not run"); };
  for (const req of [
    makeReq("/api/unsubscribe"),
    makeReq("/api/unsubscribe?token=not-a-uuid"),
    makeReq("/api/unsubscribe", "token=bad%ZZ"),
  ]) {
    const res = makeRes();
    await handler(req, res);
    assert.equal(res.statusCode, 400);
    assert.match(res.body, /Invalid unsubscribe link/);
  }
  assert.equal(requests, 0);
});
