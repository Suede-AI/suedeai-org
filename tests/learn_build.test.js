const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const test = require("node:test");

const root = path.resolve(__dirname, "..");

// The Learn pages copy their masthead, footer and author panel from
// proof-of-creation/index.html at build time, so editing either one without
// rebuilding publishes two versions of the same facts.
test("committed learn/ pages match what scripts/learn/build_learn.py builds", () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "learn-build-"));
  try {
    fs.cpSync(path.join(root, "scripts/learn"), path.join(tmp, "scripts/learn"), { recursive: true });
    fs.copyFileSync(path.join(root, "scripts/reading_links.py"), path.join(tmp, "scripts/reading_links.py"));
    fs.cpSync(path.join(root, "proof-of-creation"), path.join(tmp, "proof-of-creation"), { recursive: true });
    execFileSync("python3", ["-B", path.join(tmp, "scripts/learn/build_learn.py")], { stdio: "pipe" });
    const pages = fs.readdirSync(path.join(tmp, "learn"), { recursive: true }).filter((file) => file.endsWith(".html"));
    assert.ok(pages.length > 1, "the builder wrote no pages");
    for (const file of pages) {
      assert.equal(
        fs.readFileSync(path.join(root, "learn", file), "utf8"),
        fs.readFileSync(path.join(tmp, "learn", file), "utf8"),
        `learn/${file} is stale: run python3 scripts/learn/build_learn.py`,
      );
    }
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
});
