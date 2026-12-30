const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const test = require("node:test");

const root = path.resolve(__dirname, "..");
const SIGNUP_TAG = '<script defer src="/email-signup.js" data-name="Suede" data-title="Get updates from Suede" data-privacy="https://suedeai.org/privacy/"></script>';

const files = (dir) => fs.readdirSync(dir, { recursive: true })
  .filter((file) => /\.(html|xml)$/.test(file))
  .sort();

test("every blog page loads the email sign-up once, last in the body", () => {
  const pages = files(path.join(root, "blog")).filter((file) => file.endsWith(".html"));
  assert.ok(pages.length > 1, "found no blog pages");
  for (const file of pages) {
    const html = fs.readFileSync(path.join(root, "blog", file), "utf8");
    assert.equal(html.split("/email-signup.js").length - 1, 1, `blog/${file} must load /email-signup.js exactly once`);
    assert.ok(html.endsWith(`\n${SIGNUP_TAG}\n</body>\n</html>\n`), `blog/${file} must end its body with the email sign-up tag`);
  }
});

// The blog is generated, so a change made only to its HTML is lost at the next
// build. The builder reads its masthead and footer from proof-of-creation/, its
// dates from sitemap.xml and the feed's image sizes from assets/img/blog/.
test("committed blog/ files match what scripts/blog/build_blog.py builds", () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "blog-build-"));
  try {
    for (const input of ["scripts/blog", "scripts/reading_links.py", "proof-of-creation", "sitemap.xml", "assets/img/blog"]) {
      fs.cpSync(path.join(root, input), path.join(tmp, input), { recursive: true });
    }
    execFileSync("python3", ["-B", path.join(tmp, "scripts/blog/build_blog.py")], { stdio: "pipe" });
    const built = files(path.join(tmp, "blog"));
    assert.deepEqual(files(path.join(root, "blog")), built, "blog/ and the builder's output hold different files");
    for (const file of built) {
      assert.ok(
        fs.readFileSync(path.join(root, "blog", file)).equals(fs.readFileSync(path.join(tmp, "blog", file))),
        `blog/${file} differs from its source: make the change in scripts/blog/, then run python3 scripts/blog/build_blog.py`,
      );
    }
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});
