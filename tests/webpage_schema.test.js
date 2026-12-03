const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(__dirname, "..");
const routes = [
  ["index.html", "https://suedeai.org/", "https://suedeai.org/assets/img/og-suede.png?v=20261121"],
  ["ai-instructions/index.html", "https://suedeai.org/ai-instructions/", "https://suedeai.org/assets/img/og-suede.png?v=20261121"],
  ["jason-colapietro/index.html", "https://suedeai.org/jason-colapietro/", "https://suedeai.org/assets/img/founder-jason.png"],
];

function pageAt(file, url) {
  const html = fs.readFileSync(path.join(root, file), "utf8");
  const graph = [...html.matchAll(/<script[^>]+type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)]
    .flatMap((match) => {
      const payload = JSON.parse(match[1]);
      return (Array.isArray(payload) ? payload : [payload]).flatMap((node) => node["@graph"] ?? [node]);
    });
  const page = graph.find((node) => node["@type"] === "WebPage" && node.url === url);
  assert.ok(page, `${file} must describe its canonical WebPage`);
  return { page, html };
}

test("the foundation pages describe their primary image with an ImageObject", () => {
  for (const [file, url, image] of routes) {
    const { page } = pageAt(file, url);
    assert.equal(page.primaryImageOfPage?.["@type"], "ImageObject", file);
    assert.equal(page.primaryImageOfPage.url, image, file);
    assert.ok(fs.existsSync(path.join(root, new URL(image).pathname)), file);
  }
});

test("the homepage schema matches its own title and does not use founding year as publication date", () => {
  const { page, html } = pageAt(...routes[0]);
  assert.equal(page.name, html.match(/<title>([^<]+)<\/title>/)[1].replaceAll("&amp;", "&"));
  assert.notEqual(page.datePublished, "2024-01-01");
});
