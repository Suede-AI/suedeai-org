from pathlib import Path
from html import unescape as html_unescape
from html.parser import HTMLParser
import hashlib
import re
import sys
import json
import struct
import unicodedata
from urllib.parse import unquote

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://suedeai.org"
MAIN_SITE_URL = "https://suedeai.ai/"
FAVICON_VERSION = "v=3"
CANONICAL_PREVIEW_PDF_URL = "https://suedeai.ai/stake-your-claim-condensed-preview.pdf"
LEGACY_PREVIEW_PDF_URL = "https://suedeai.org/assets/files/stake-your-claim-condensed-preview.pdf"
OFFICIAL_CASE_CITATION = "Bartz et al. v. Anthropic PBC, No. 3:24-cv-05417-AMO (N.D. Cal.)"
# Q131489584 is a PERSON — "Manuella Tchamie Tchongouang", a lawyer in Cameroon —
# not an organization and unrelated to Suede Labs. It has previously been pasted
# into an Organization sameAs, which would assert that the company and that
# individual are the same entity. Guard against it returning.
UNRELATED_PERSON_WIKIDATA = "https://www.wikidata.org/wiki/Q131489584"
FOUNDER_WIKIDATA = "https://www.wikidata.org/wiki/Q140235755"
FOUNDER_OG_IMAGE_URL = f"{SITE_URL}/assets/img/og-jason-colapietro.png"
FAVICON_MAX_BYTES = 12_000
FAVICON_REQUIRED_SIZES = [(16, 16), (32, 32), (48, 48)]
CANONICAL_ORGANIZATION_ID = "https://suedeai.ai/#organization"
# The canonical Organization sameAs is SUEDE_ORG_SAME_AS in
# suede-home/src/lib/seo-entity.ts (Suede-AI/Suede-AI-App), the source every
# Suede site copies. The Suede Sing app's Instagram account is a product
# profile, not the company's, so it stays off the company node.
CANONICAL_ORGANIZATION_SAME_AS = [
    "https://www.crunchbase.com/organization/suede-labs-ai",
    "https://www.linkedin.com/company/suede-labs",
    "https://x.com/AISUEDE",
    "https://github.com/Suede-AI",
    "https://www.youtube.com/@aisuede",
    "https://www.instagram.com/suedeai/",
    "https://www.facebook.com/people/Suede-AI/61584534847516/",
    "https://suedeai.org",
    "https://www.wikidata.org/wiki/Q141169484",
]
RETIRED_TOKEN_LENGTH = 15
RETIRED_TOKEN_SHA256 = "3ae7a42b9a56f4041cc3d72682d561783d20597a5806d3870feaf4f23aa25e69"
RETIRED_TOKEN_ROLLING_32 = 3674665812
ROLLING_BASE = 31


# Pages that canonicalize elsewhere. Empty: the founder and investor pages are
# unique, self-canonical pages on suedeai.org.
EXTERNAL_CANONICALS: dict = {}


def code_point(digits: str, radix: int) -> str:
    value = int(digits, radix)
    return chr(value) if value <= 0x10FFFF else " "


def decode_once(value: str) -> str:
    decoded = re.sub(
        r"\\u\{([0-9a-f]{1,6})\}",
        lambda match: code_point(match.group(1), 16),
        value,
        flags=re.IGNORECASE,
    )
    decoded = re.sub(
        r"\\u([0-9a-f]{4})",
        lambda match: code_point(match.group(1), 16),
        decoded,
        flags=re.IGNORECASE,
    )
    decoded = re.sub(
        r"\\x([0-9a-f]{2})",
        lambda match: code_point(match.group(1), 16),
        decoded,
        flags=re.IGNORECASE,
    )
    decoded = re.sub(
        r"\\([0-9a-f]{1,6})[ \t\r\n\f]?",
        lambda match: code_point(match.group(1), 16),
        decoded,
        flags=re.IGNORECASE,
    )
    return unquote(html_unescape(decoded))


def decode_escapes(value: str) -> str:
    decoded = value
    for _ in range(4):
        next_value = decode_once(decoded)
        if next_value == decoded:
            break
        decoded = next_value
    return decoded


def compact_signal(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", value).lower())


def normalized_signal_variants(value: str) -> set[str]:
    decoded = decode_escapes(value)
    without_markup = re.sub(r"<!--[\s\S]*?-->|<[^>]*>", " ", decoded)
    return {compact_signal(decoded), compact_signal(without_markup)}


def rolling_fingerprint(value: str) -> int:
    fingerprint = 0
    for character in value:
        fingerprint = ((fingerprint * ROLLING_BASE) + ord(character)) & 0xFFFFFFFF
    return fingerprint


def contains_retired_entity(value: str) -> bool:
    for normalized in normalized_signal_variants(value):
        for offset in range(len(normalized) - RETIRED_TOKEN_LENGTH + 1):
            candidate = normalized[offset : offset + RETIRED_TOKEN_LENGTH]
            if rolling_fingerprint(candidate) != RETIRED_TOKEN_ROLLING_32:
                continue
            if hashlib.sha256(candidate.encode("utf-8")).hexdigest() == RETIRED_TOKEN_SHA256:
                return True
    return False

LEGACY_REDIRECTS = {
    "/home/": "/",
    "/guide/": "/book/",
    "/ai/": "/",
    "/the-hidden-tax-stealing-time-money-and-control/": "/creator-ownership/",
    "/how-record-labels-trap-artists-the-kreayshawn-case-study/": "/royalties/",
    "/top-suno-alternatives-2026-suede-labs-and-top-competitors/": "https://techbullion.com/best-suno-alternatives-in-2026-suede-labs-and-top-competitors/",
    "/the-system-was-never-built-for-you/": "/creator-ownership/",
    "/what-if-bitcoin-existed-for-ip-heres-the-closest-thing/": "/programmable-ip/",
    "/the-future-of-music-rights-technology-meets-creativity/": "/programmable-ip/",
    "/beyond-points-4-ways-suede-labs-is-redefining-user-rewards/": "/royalties/",
    "/bringing-ip-ai-powered-creative-tools-to-students/": "/creator-ownership/",
    "/build-your-community-the-art-of-derivatives-remixes/": "/programmable-ip/",
    "/the-first-fully-autonomous-agentic-music-marketplace/": "/agentic-commerce/",
    "/the-truth-engine-for-digital-ip-and-its-live-now/": "/proof-of-creation/",
    "/feed/": "/",
    "/comments/feed/": "/",
    "/sitemap_index.xml": "/sitemap.xml",
    "/wp-sitemap.xml": "/sitemap.xml",
    "/voice/": "/voice/support/",
}

NOINDEX_PAGES = [
    "book/thanks/index.html",
    "contact/thanks/index.html",
    "investors/thanks/index.html",
    "book-a-call/thanks/index.html",
    "welcome-back/index.html",
]

# Pages that sit outside the header nav. Before the footer carried them, each
# had two to eight inbound internal links and Search Console parked them under
# "Discovered - currently not indexed" (10 URLs) and "Crawled - currently not
# indexed" (5 URLs). Every page's footer must link all of them, so the guard is
# on the whole set: dropping one silently re-orphans that page. It checks the
# links, not the markup around them, because the home page carries its own
# footer under styles.css (.site-footer__topics) while the other 29 share
# assets/css/site.css (.site-footer__explore).
FOOTER_LINKED_PAGES = [
    "/about/",
    "/creator-ownership/",
    "/human-authenticity-layer/",
    "/agentic-commerce/",
    "/ai-voice-protection/",
    "/ai-likeness-protection/",
    "/investors/",
    "/book-a-call/",
    "/sharp-excerpt/",
    "/full-preview/",
    "/voice/terms/",
    "/voice/privacy/",
    "/learn/",
]

# Machine-readable feeds and records that answer 200 but are not pages. Left
# bare they get crawled and then filed under "Crawled - currently not indexed",
# which is a critical Search Console bucket. noindex classifies them correctly;
# follow keeps the links inside them crawlable.
NOINDEX_ASSET_PATHS = [
    "/llms.txt",
    "/llms-full.txt",
    "/docs/accomplishments.md",
    "/content/(.*)\\.json",
    "/LICENSE",
]

PAGES = {
    "index.html": "/",
    "proof-of-creation/index.html": "/proof-of-creation/",
    "why-copyright-fails/index.html": "/why-copyright-fails/",
    "royalties/index.html": "/royalties/",
    "programmable-ip/index.html": "/programmable-ip/",
    "agentic-commerce/index.html": "/agentic-commerce/",
    "content-provenance/index.html": "/content-provenance/",
    "creator-ownership/index.html": "/creator-ownership/",
    "jason-colapietro/index.html": "/jason-colapietro/",
    "ai-voice-protection/index.html": "/ai-voice-protection/",
    "ai-likeness-protection/index.html": "/ai-likeness-protection/",
    "human-authenticity-layer/index.html": "/human-authenticity-layer/",
    "book/index.html": "/book/",
    "sharp-excerpt/index.html": "/sharp-excerpt/",
    "full-preview/index.html": "/full-preview/",
    "contact/index.html": "/contact/",
    "investors/index.html": "/investors/",
    "book-a-call/index.html": "/book-a-call/",
    "research/index.html": "/research/",
    "research/voiceprint/index.html": "/research/voiceprint/",
    "research/provenance/index.html": "/research/provenance/",
    "research/hardware/index.html": "/research/hardware/",
    "research/notes/index.html": "/research/notes/",
    "compare/index.html": "/compare/",
    "compare/suede-ai-vs-story-protocol/index.html": "/compare/suede-ai-vs-story-protocol/",
    "compare/story-protocol-alternatives/index.html": "/compare/story-protocol-alternatives/",
    "compare/suede-ai-vs-safe-creative/index.html": "/compare/suede-ai-vs-safe-creative/",
    "compare/safe-creative-alternatives/index.html": "/compare/safe-creative-alternatives/",
    "compare/suede-ai-vs-bernstein/index.html": "/compare/suede-ai-vs-bernstein/",
    "compare/bernstein-alternatives/index.html": "/compare/bernstein-alternatives/",
    "compare/suede-ai-vs-numbers-protocol/index.html": "/compare/suede-ai-vs-numbers-protocol/",
    "compare/numbers-protocol-alternatives/index.html": "/compare/numbers-protocol-alternatives/",
    "compare/suede-ai-vs-adobe-content-authenticity/index.html": "/compare/suede-ai-vs-adobe-content-authenticity/",
    "compare/adobe-content-authenticity-alternatives/index.html": "/compare/adobe-content-authenticity-alternatives/",
    "blog/index.html": "/blog/",
    "blog/what-is-suede-seo/index.html": "/blog/what-is-suede-seo/",
    "blog/geo-vs-aeo-vs-seo/index.html": "/blog/geo-vs-aeo-vs-seo/",
    "blog/how-to-get-cited-by-chatgpt-and-perplexity/index.html": "/blog/how-to-get-cited-by-chatgpt-and-perplexity/",
    "blog/should-you-block-ai-crawlers/index.html": "/blog/should-you-block-ai-crawlers/",
    "blog/what-is-llms-txt/index.html": "/blog/what-is-llms-txt/",
    "blog/schema-markup-for-ai-search/index.html": "/blog/schema-markup-for-ai-search/",
    "blog/how-to-measure-ai-visibility/index.html": "/blog/how-to-measure-ai-visibility/",
    "blog/entity-seo-for-small-businesses/index.html": "/blog/entity-seo-for-small-businesses/",
    "blog/how-to-write-answer-first-content/index.html": "/blog/how-to-write-answer-first-content/",
    "blog/technical-seo-for-ai-search/index.html": "/blog/technical-seo-for-ai-search/",
    "blog/digital-pr-for-geo/index.html": "/blog/digital-pr-for-geo/",
    "blog/how-to-appear-in-google-ai-overviews/index.html": "/blog/how-to-appear-in-google-ai-overviews/",
    "blog/generative-engine-optimization-tools/index.html": "/blog/generative-engine-optimization-tools/",
    "blog/generative-engine-optimization-services/index.html": "/blog/generative-engine-optimization-services/",
    "blog/chatgpt-shopping/index.html": "/blog/chatgpt-shopping/",
    "blog/is-seo-dead/index.html": "/blog/is-seo-dead/",
    "blog/ai-generated-content-seo/index.html": "/blog/ai-generated-content-seo/",
    "blog/what-is-e-e-a-t/index.html": "/blog/what-is-e-e-a-t/",
    "blog/local-seo-google-business-profile/index.html": "/blog/local-seo-google-business-profile/",
    "blog/zero-click-search/index.html": "/blog/zero-click-search/",
    "blog/seo-for-small-business/index.html": "/blog/seo-for-small-business/",
    "blog/google-search-console-guide/index.html": "/blog/google-search-console-guide/",
    "blog/on-page-seo-checklist/index.html": "/blog/on-page-seo-checklist/",
    "learn/index.html": "/learn/",
    "learn/can-you-copyright-ai-generated-work/index.html": "/learn/can-you-copyright-ai-generated-work/",
    "learn/copyright-registration-vs-proof-of-creation/index.html": "/learn/copyright-registration-vs-proof-of-creation/",
    "learn/how-to-document-your-creative-process/index.html": "/learn/how-to-document-your-creative-process/",
    "learn/c2pa-content-credentials/index.html": "/learn/c2pa-content-credentials/",
    "learn/ai-watermarking-vs-provenance/index.html": "/learn/ai-watermarking-vs-provenance/",
    "learn/ai-training-data-licensing/index.html": "/learn/ai-training-data-licensing/",
    "learn/machine-readable-licensing-for-ai/index.html": "/learn/machine-readable-licensing-for-ai/",
    "learn/ai-voice-and-likeness-laws/index.html": "/learn/ai-voice-and-likeness-laws/",
    "learn/music-royalties-explained/index.html": "/learn/music-royalties-explained/",
    "learn/x402-protocol/index.html": "/learn/x402-protocol/",
    "learn/ai-agent-payment-protocols/index.html": "/learn/ai-agent-payment-protocols/",
    "learn/prepare-store-for-ai-shopping-agents/index.html": "/learn/prepare-store-for-ai-shopping-agents/",
    "learn/glossary/index.html": "/learn/glossary/",
}

# These are the articles with an explicit request action. Keep this list
# independent of the generators so a missing link cannot pass unnoticed.
ASSESSMENT_ROUTES = {
    "/blog/ai-generated-content-seo/",
    "/blog/chatgpt-shopping/",
    "/blog/digital-pr-for-geo/",
    "/blog/entity-seo-for-small-businesses/",
    "/blog/generative-engine-optimization-tools/",
    "/blog/google-search-console-guide/",
    "/blog/how-to-appear-in-google-ai-overviews/",
    "/blog/is-seo-dead/",
    "/blog/local-seo-google-business-profile/",
    "/blog/on-page-seo-checklist/",
    "/blog/seo-for-small-business/",
    "/blog/technical-seo-for-ai-search/",
    "/blog/what-is-e-e-a-t/",
    "/blog/what-is-suede-seo/",
    "/blog/zero-click-search/",
    "/learn/prepare-store-for-ai-shopping-agents/",
}

PREVIEW_PDF_PATH = "/assets/files/stake-your-claim-condensed-preview.pdf"


# The retired iOS name is still the live Google Play title for xyz.suedeai.app,
# so the accomplishments record names it there legitimately. Mask only those two
# exact Play contexts before the stale-phrase scan; every other use still fails.
LIVE_PLAY_LISTING_CONTEXTS = (
    "Suede: AI Music Generator, and Suede AI Agents: Directory are live on Google Play",
    "Suede: AI Music Generator on Google Play",
    "Suede: AI Music Generator: https://play.google.com/store/apps/details?id=xyz.suedeai.app",
    'details?id=xyz.suedeai.app">Suede: AI Music Generator</a>',
)


def allow_live_play_listing(value: str) -> str:
    for context in LIVE_PLAY_LISTING_CONTEXTS:
        value = value.replace(context, "")
    return value


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def assert_contains(label: str, haystack: str, needle: str, failures: list[str]) -> None:
    if needle not in haystack:
        failures.append(f"{label}: missing '{needle}'")


def assert_not_contains(label: str, haystack: str, needle: str, failures: list[str]) -> None:
    if needle in haystack:
        failures.append(f"{label}: contains forbidden '{needle}'")


def assert_regex(label: str, haystack: str, pattern: str, failures: list[str], flags: int = re.IGNORECASE | re.MULTILINE) -> None:
    if not re.search(pattern, haystack, flags):
        failures.append(f"{label}: missing pattern /{pattern}/")


def json_ld_nodes(html_text: str) -> list[dict]:
    nodes: list[dict] = []
    scripts = re.findall(
        r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html_text,
        re.IGNORECASE | re.DOTALL,
    )
    for script in scripts:
        payload = json.loads(script)
        if isinstance(payload, dict) and isinstance(payload.get("@graph"), list):
            nodes.extend(node for node in payload["@graph"] if isinstance(node, dict))
        elif isinstance(payload, dict):
            nodes.append(payload)
    return nodes


def node_has_type(node: dict, expected_type: str) -> bool:
    node_type = node.get("@type")
    if isinstance(node_type, list):
        return expected_type in node_type
    return node_type == expected_type


def same_as_urls(node: dict) -> set[str]:
    same_as = node.get("sameAs", [])
    if isinstance(same_as, str):
        return {same_as}
    if isinstance(same_as, list):
        return {value for value in same_as if isinstance(value, str)}
    return set()


def ico_sizes(path: Path) -> list[tuple[int, int]]:
    data = path.read_bytes()
    if len(data) < 6:
        raise ValueError("ICO header is truncated")
    reserved, icon_type, image_count = struct.unpack_from("<HHH", data)
    if reserved != 0 or icon_type != 1:
        raise ValueError("expected a Windows icon file")
    if len(data) < 6 + (16 * image_count):
        raise ValueError("ICO directory is truncated")

    sizes: list[tuple[int, int]] = []
    for index in range(image_count):
        entry_offset = 6 + (16 * index)
        width_byte, height_byte = struct.unpack_from("BB", data, entry_offset)
        width, height = width_byte or 256, height_byte or 256
        payload_size, payload_offset = struct.unpack_from("<II", data, entry_offset + 8)
        payload_end = payload_offset + payload_size
        if payload_size == 0 or payload_offset < 6 + (16 * image_count) or payload_end > len(data):
            raise ValueError(f"{width}x{height} frame payload is out of bounds")
        payload = data[payload_offset:payload_end]
        if len(payload) < 24 or payload[:8] != b"\x89PNG\r\n\x1a\n" or payload[12:16] != b"IHDR":
            raise ValueError(f"{width}x{height} frame is not a valid embedded PNG")
        png_width, png_height = struct.unpack_from(">II", payload, 16)
        if (png_width, png_height) != (width, height):
            raise ValueError(
                f"{width}x{height} directory entry contains a {png_width}x{png_height} PNG"
            )
        sizes.append((width, height))
    return sizes


def strip_markup(html_text: str) -> str:
    """Visible text only: drop script/style blocks, then tags, then entities."""
    without_blocks = re.sub(
        r"<(script|style)\b[^>]*>.*?</\1>", " ", html_text, flags=re.IGNORECASE | re.DOTALL
    )
    without_tags = re.sub(r"<[^>]+>", " ", without_blocks)
    return re.sub(r"\s+", " ", html_unescape(without_tags)).strip()


def breadcrumb_navs(html_text: str) -> list[str]:
    """Every <nav aria-label="Breadcrumb"> block in the page, markup included."""
    return re.findall(
        r'<nav\b[^>]*aria-label="Breadcrumb"[^>]*>(.*?)</nav>',
        html_text,
        re.IGNORECASE | re.DOTALL,
    )


def list_item_names(node: dict) -> list[str]:
    names: list[str] = []
    for item in node.get("itemListElement", []):
        if isinstance(item, dict) and isinstance(item.get("name"), str):
            names.append(item["name"])
    return names


def faq_question_names(node: dict) -> list[str]:
    names: list[str] = []
    for entry in node.get("mainEntity", []):
        if isinstance(entry, dict) and isinstance(entry.get("name"), str):
            names.append(entry["name"])
    return names


class PageMarkup(HTMLParser):
    """Parse real tags. A literal <h3> inside a broken end tag is not a heading."""

    def __init__(self):
        super().__init__()
        self.headings = []
        self.links = []
        self.open_tags = []

    def handle_starttag(self, tag, attrs):
        if tag in {"h2", "h3", "h4", "a"}:
            self.open_tags.append((tag, dict(attrs).get("href"), []))

    def handle_data(self, data):
        for _, _, text in self.open_tags:
            text.append(data)

    def handle_endtag(self, tag):
        if self.open_tags and self.open_tags[-1][0] == tag:
            _, href, parts = self.open_tags.pop()
            text = " ".join("".join(parts).split())
            if tag == "a":
                self.links.append((text, href))
            else:
                self.headings.append(text)


def assert_schema_is_rendered(file_name: str, html_text: str, markup: PageMarkup, failures: list[str]) -> None:
    """Structured data has to be backed by the visible page.

    A BreadcrumbList with no rendered trail, or a FAQPage whose questions are
    not real headings, tells a retrieval system about structure a reader and a
    chunker cannot see. Both regressed on this site before; this holds them.
    """
    try:
        nodes = json_ld_nodes(html_text)
    except json.JSONDecodeError as error:
        failures.append(f"{file_name}: JSON-LD does not parse ({error})")
        return

    for node in nodes:
        if node_has_type(node, "BreadcrumbList"):
            declared = list_item_names(node)
            navs = breadcrumb_navs(html_text)
            if not navs:
                failures.append(
                    f"{file_name}: BreadcrumbList declares {declared} but the page renders "
                    'no <nav aria-label="Breadcrumb">'
                )
                continue
            rendered = " ".join(strip_markup(nav) for nav in navs)
            for name in declared:
                if name not in rendered:
                    failures.append(
                        f"{file_name}: BreadcrumbList item '{name}' is not in the visible "
                        f"breadcrumb trail (trail reads '{rendered}')"
                    )

        if node_has_type(node, "FAQPage"):
            declared = faq_question_names(node)
            for name in declared:
                if name not in markup.headings:
                    failures.append(
                        f"{file_name}: FAQPage question '{name}' is not rendered as a heading"
                    )


def main() -> int:
    failures: list[str] = []
    expected_guard_fixture = "alphabetagamma"
    for fixture in [
        "Alpha%20Beta%20Gamma",
        "Alpha&#32;Beta&#x20;Gamma",
        r"Alpha\u0020Beta\x20Gamma",
        r"\41 lpha\20 Beta\20 Gamma",
        "<span>Alpha</span><b>Beta</b>Gamma",
        "Ａｌｐｈａ Ｂｅｔａ Ｇａｍｍａ",
    ]:
        if expected_guard_fixture not in normalized_signal_variants(fixture):
            failures.append(f"retired-entity normalization missed neutral fixture {fixture!r}")
    stale_founder_url_pattern = r'"@id"\s*:\s*"https://suedeai\.ai/founder#person"[\s\S]{0,2000}?"url"\s*:\s*"https://suedeai\.org/jason-colapietro/"'
    # Phrases that must NEVER appear on a public surface. The book-count entries
    # below are stale-claim guards, not claims. Amazon is the canonical total of
    # published books; its author shelf carried five on 2026-09-06 (The Human
    # Authenticity Layer, Proof as Infrastructure, Stake Your Claim, The Claude
    # Code Bible, Codex in Production), with two more titles named as
    # self-hosted works. Every count this estate published before that, three,
    # four and six, is stale and stays banned. When the shelf changes, move the
    # old count into this list rather than deleting it.
    public_regression_phrases = [
        "Four published books",
        "four published books",
        "author of four books",
        "author of six books",
        "six published books",
        "three published books",
        "Suede Studio Guitar",
        "suede-studio-guitar",
        "Suede AI Studio Inspiration",
        "suede-studio-inspiration",
        "Suede Agents: AI That Earns",
        "suede-agents-ai-that-earns",
        # Former App Store name of id6765461286. The iOS listing has since been
        # renamed again (itunes lookup, 2026-09-16: "Suede AI Generator"), so
        # any iOS use of this name is stale. The GOOGLE PLAY listing
        # xyz.suedeai.app is still published under this exact title (fetched
        # 2026-09-16, HTTP 200), so allow_live_play_listing() exempts the two
        # Play contexts below and nothing else.
        "Suede: AI Music Generator",
        "24 production x402 paid endpoints",
        "24 production x402 endpoints",
        "24 live x402 paid endpoints",
        "24 production paid endpoints",
        "24 agent-payable x402 endpoints",
        "-".join(("full", "stack")) + " AI visibility",
    ]
    dead_asins = [
        "B0GMBBWHMQ",
    ]
    dead_urls = [
        "https://www.amazon.com/author/johnnysuede",
        # Story's docs host serves an expired TLS certificate (since 2026-08-24)
        # and story.foundation now redirects to the Data Foundation. Cite the
        # protocol-core-v1 source on GitHub instead.
        "https://docs.story.foundation",
    ]
    guitar_wrong_asin_patterns = [
        r'href="https://www\.amazon\.com/dp/B0GD5FX6N6"[^>]*>The Guitar Without a Number',
        r'"name"\s*:\s*"The Guitar Without a Number"[\s\S]{0,500}?"url"\s*:\s*"https://www\.amazon\.com/dp/B0GD5FX6N6"',
    ]

    home_path = ROOT / "index.html"
    if home_path.exists():
        home_html = read_text(home_path)
        # The homepage leads with what Suede is and builds (owner direction
        # 2026-11-30), not the creator-rights thesis. Since 2026-12-04 the H1
        # names what suedeai.org covers beyond suedeai.ai. Since 2026-12-21 it
        # leads with SEO and GEO (owner direction 2026-12-01: "focus on geo",
        # "yes seo geo"), then agents and agentic commerce.
        assert_contains("index.html", home_html, "SEO, GEO, AI agents and agentic commerce.", failures)
        # The title names what suedeai.org covers beyond suedeai.ai's "AI
        # Engineering, GEO & AI Search Visibility" (owner direction 2026-12-04).
        # Owner naming rule 2 (2026-12-21): the home title carries the label form "Suede (Suede AI)".
        assert_contains("index.html", home_html, "<title>Suede (Suede AI): SEO, GEO, AI Agents &amp; Agentic Commerce</title>", failures)
        # The company is "Suede" (owner direction 2026-11-21); "Suede AI" and
        # "Suede Labs" are schema alternateName aliases only.
        assert_contains("index.html", home_html, "Talk to Suede", failures)
        assert_contains("index.html", home_html, "Jason Colapietro", failures)
        assert_contains("index.html", home_html, 'href="https://suedeai.ai/"', failures)
        # Amazon shelf additions of 2026-09-04 must be on the visible books list
        assert_contains("index.html", home_html, 'href="https://www.amazon.com/dp/B0HHTMJWB4"', failures)
        assert_contains("index.html", home_html, 'href="https://www.amazon.com/dp/B0HHTF3LG1"', failures)
        # The AI Operator Series (November 2026) sells direct from suedeai.ai/books.
        assert_contains("index.html", home_html, '<h3>The AI Operator Series</h3>', failures)
        assert_contains("index.html", home_html, 'href="https://suedeai.ai/books"', failures)
        # Compare the confirmed business fields as schema, independently of formatting.
        company = next((node for node in json_ld_nodes(home_html)
                        if node.get("@id") == CANONICAL_ORGANIZATION_ID), {})
        expected_address = {"@type": "PostalAddress", "addressLocality": "Jupiter",
                            "addressRegion": "FL", "addressCountry": "US"}
        if company.get("address") != expected_address:
            failures.append("index.html: company business address differs from the confirmed Jupiter address")
        if company.get("alternateName") != ["Suede AI", "Suede Labs"]:
            failures.append("index.html: company alternate names differ")
        if company.get("parentOrganization", {}).get("name") != "JC Investment Group LLC":
            failures.append("index.html: company parent is missing")
        if company.get("hasMerchantReturnPolicy", {}).get("merchantReturnDays") != 90:
            failures.append("index.html: company money-back window differs")
        # Root SEO presence — restored after the "Creative rails" redesign
        assert_contains("index.html", home_html, '<link rel="canonical" href="https://suedeai.org/"', failures)
        assert_contains("index.html", home_html, '<link rel="icon" href="/favicon.ico?v=3" sizes="any">', failures)
        assert_contains("index.html", home_html, '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=3">', failures)
        assert_contains("index.html", home_html, '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v=3">', failures)
        assert_contains("index.html", home_html, '<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">', failures)
        assert_contains("index.html", home_html, '<link rel="manifest" href="/site.webmanifest">', failures)
        assert_contains("index.html", home_html, 'property="og:title"', failures)
        assert_contains("index.html", home_html, 'property="og:description"', failures)
        assert_contains("index.html", home_html, 'property="og:image"', failures)
        assert_contains("index.html", home_html, 'property="og:url"', failures)
        assert_contains("index.html", home_html, 'name="twitter:card"', failures)
        assert_contains("index.html", home_html, 'type="application/ld+json"', failures)
        # JSON-LD must include Organization (Suede) and Person (Jason Colapietro)
        assert_contains("index.html", home_html, '"@type": "Organization"', failures)
        assert_contains("index.html", home_html, '"@type": "Person"', failures)
        assert_contains("index.html", home_html, '"@id": "https://suedeai.ai/founder#person"', failures)
        assert_contains("index.html", home_html, '"url": "https://suedeai.ai/founder"', failures)
        assert_contains("index.html", home_html, 'href="/jason-colapietro/"', failures)

    h1_pattern = r"<h1\b[^>]*>.*?</h1>"
    h1_flags = re.IGNORECASE | re.DOTALL

    for missing in sorted(ASSESSMENT_ROUTES - set(PAGES.values())):
        failures.append(f"{missing}: assessment source missing from page checks")

    for file_name, route in PAGES.items():
        path = ROOT / file_name
        if not path.exists():
            failures.append(f"{file_name}: file does not exist")
            continue

        html = read_text(path)
        canonical = f"{SITE_URL}{route}"
        # Deliberate cross-domain canonicals (duplicate-content consolidation).
        canonical = EXTERNAL_CANONICALS.get(file_name, canonical)

        assert_regex(file_name, html, r"<title>.+</title>", failures)
        # Allow multi-line/whitespace-formatted description tags so the regex works against
        # both compact subpage markup and the prettier multi-line root markup.
        assert_regex(file_name, html, r'<meta\s+name="description"\s+content="[^"]+"', failures, flags=re.IGNORECASE | re.DOTALL)
        assert_contains(file_name, html, f'<link rel="canonical" href="{canonical}"', failures)
        assert_contains(file_name, html, f'<link rel="icon" href="/favicon.ico?{FAVICON_VERSION}" sizes="any">', failures)
        assert_contains(file_name, html, f'<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?{FAVICON_VERSION}">', failures)
        assert_contains(file_name, html, f'<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?{FAVICON_VERSION}">', failures)
        assert_contains(file_name, html, f'<link rel="apple-touch-icon" href="/apple-touch-icon.png?{FAVICON_VERSION}">', failures)
        assert_contains(file_name, html, '<link rel="manifest" href="/site.webmanifest">', failures)
        assert_contains(file_name, html, 'property="og:title"', failures)
        assert_contains(file_name, html, 'property="og:description"', failures)
        assert_contains(file_name, html, 'property="og:image"', failures)
        if 'property="og:image" content="https://suedeai.org/assets/img/og-suede.png' in html:
            # These pages share one landscape illustration, even when the page titles differ.
            alt = (
                "Suede, the AI engineering and digital marketing company founded by Jason Colapietro. AI agents, custom software and AI search visibility."
                if route == "/"
                else "Suede, an AI engineering and digital marketing company. AI agents, custom software and AI search visibility."
            )
            for attribute, key, value in (
                ("property", "og:image:type", "image/png"),
                ("property", "og:image:width", "1200"),
                ("property", "og:image:height", "630"),
                ("property", "og:image:alt", alt),
                ("name", "twitter:image:alt", alt),
            ):
                assert_contains(file_name, html, f'<meta {attribute}="{key}" content="{value}">', failures)
        if route in {"/book/", "/book-a-call/", "/sharp-excerpt/", "/full-preview/"}:
            # These pages use the portrait cover, unlike the site's landscape cards.
            cover = f"{SITE_URL}/assets/img/stake-your-claim-cover.jpg"
            alt = "Stake Your Claim book cover by Jason Colapietro"
            for attribute, key, value in (
                ("property", "og:image", cover),
                ("property", "og:image:width", "1600"),
                ("property", "og:image:height", "2320"),
                ("property", "og:image:type", "image/jpeg"),
                ("property", "og:image:alt", alt),
                ("name", "twitter:image", cover),
                ("name", "twitter:image:alt", alt),
            ):
                assert_contains(file_name, html, f'<meta {attribute}="{key}" content="{value}">', failures)
        assert_contains(file_name, html, 'name="twitter:card"', failures)
        assert_regex(file_name, html, h1_pattern, failures, flags=h1_flags)
        assert_contains(file_name, html, 'type="application/ld+json"', failures)
        assert_contains(file_name, html, MAIN_SITE_URL, failures)
        markup = PageMarkup()
        markup.feed(html)
        markup.close()
        assert_schema_is_rendered(file_name, html, markup, failures)
        requests = [
            href for text, href in markup.links
            if re.match(r"^(Request|Get) (the )?(free )?assessment\b", text, re.I)
        ]
        assessment = "https://suedeai.agency/assessment"
        destinations = [href for _, href in markup.links if href and href.startswith(assessment)]
        expected = []
        if route in ASSESSMENT_ROUTES:
            article = route.strip("/").replace("/", "-")
            expected = [
                f"{assessment}?utm_source=suedeai.org&utm_medium=referral"
                f"&utm_campaign=reading-assessment&utm_content={article}#request"
            ]
            encoded = expected[0].replace("&", "&amp;")
            assert_contains(file_name, html, f'href="{encoded}"', failures)
        if requests != expected or destinations != expected:
            failures.append(
                f"{file_name}: expected assessment requests {expected}, got {requests} with destinations {destinations}"
            )

    founder_path = ROOT / "jason-colapietro" / "index.html"
    if founder_path.exists():
        founder_html = read_text(founder_path)
        assert_contains("jason-colapietro/index.html", founder_html, '"@id": "https://suedeai.ai/founder#person"', failures)
        assert_regex("jason-colapietro/index.html", founder_html, r'"alternateName"\s*:\s*\[\s*"Johnny Suede",\s*"Jay Colapietro"\s*\]', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '"url": "https://suedeai.ai/founder"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, 'href="https://suedeai.ai/founder"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, 'href="https://jasoncolapietro.com/"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, 'href="https://johnnysuede.com/"', failures)
        # Book JSON-LD for the two titles published 2026-09-04
        assert_contains("jason-colapietro/index.html", founder_html, '"@id": "https://suedeai.ai/founder#book-the-claude-code-bible"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '"url": "https://www.amazon.com/dp/B0HHTMJWB4"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '"@id": "https://suedeai.ai/founder#book-codex-in-production"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '"url": "https://www.amazon.com/dp/B0HHTF3LG1"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '"datePublished": "2026-09-04"', failures)
        assert_contains("jason-colapietro/index.html", founder_html, f'<meta property="og:image" content="{FOUNDER_OG_IMAGE_URL}">', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '<meta property="og:image:width" content="1200">', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '<meta property="og:image:height" content="630">', failures)
        assert_contains("jason-colapietro/index.html", founder_html, '<meta property="og:image:type" content="image/png">', failures)
        assert_contains("jason-colapietro/index.html", founder_html, f'<meta name="twitter:image" content="{FOUNDER_OG_IMAGE_URL}">', failures)
        founder_webpage = next(
            (node for node in json_ld_nodes(founder_html)
             if node_has_type(node, "WebPage") and node.get("url") == f"{SITE_URL}/jason-colapietro/"),
            {},
        )
        if founder_webpage.get("primaryImageOfPage") != {
            "@type": "ImageObject",
            "url": f"{SITE_URL}/assets/img/founder-jason.png",
        }:
            failures.append("jason-colapietro/index.html: expected the founder portrait as the primary ImageObject")
        assert_contains("jason-colapietro/index.html", founder_html, '<img src="/assets/img/founder-jason.png"', failures)

        founder_og_path = ROOT / "assets" / "img" / "og-jason-colapietro.png"
        if not founder_og_path.exists():
            failures.append("assets/img/og-jason-colapietro.png: file does not exist")
        else:
            png_header = founder_og_path.read_bytes()[:24]
            if png_header[:8] != b"\x89PNG\r\n\x1a\n":
                failures.append("assets/img/og-jason-colapietro.png: expected PNG signature")
            elif (
                int.from_bytes(png_header[16:20], "big"),
                int.from_bytes(png_header[20:24], "big"),
            ) != (1200, 630):
                failures.append("assets/img/og-jason-colapietro.png: expected 1200x630 dimensions")

    for schema_path in [home_path, founder_path]:
        if not schema_path.exists():
            continue
        relative_path = schema_path.relative_to(ROOT).as_posix()
        nodes = json_ld_nodes(read_text(schema_path))
        organizations = [node for node in nodes if node_has_type(node, "Organization")]
        people = [node for node in nodes if node_has_type(node, "Person")]
        if not organizations:
            failures.append(f"{relative_path}: missing Organization JSON-LD node")
        if schema_path == home_path:
            canonical_organizations = [
                organization
                for organization in organizations
                if organization.get("@id") == CANONICAL_ORGANIZATION_ID
            ]
            if len(canonical_organizations) != 1:
                failures.append(
                    f"{relative_path}: expected exactly one Organization JSON-LD node with @id {CANONICAL_ORGANIZATION_ID}"
                )
            else:
                raw_same_as = canonical_organizations[0].get("sameAs")
                valid_same_as_list = (
                    isinstance(raw_same_as, list)
                    and all(isinstance(url, str) for url in raw_same_as)
                    and len(raw_same_as) == len(set(raw_same_as))
                )
                if not valid_same_as_list:
                    failures.append(
                        f"{relative_path}: Organization sameAs must be a unique list of URL strings"
                    )
                organization_same_as = same_as_urls(canonical_organizations[0])
                if valid_same_as_list and raw_same_as != CANONICAL_ORGANIZATION_SAME_AS:
                    canonical_same_as = set(CANONICAL_ORGANIZATION_SAME_AS)
                    missing = sorted(canonical_same_as - organization_same_as)
                    unexpected = sorted(organization_same_as - canonical_same_as)
                    failures.append(
                        f"{relative_path}: Organization sameAs differs from the canonical entity set; "
                        f"missing={missing}, unexpected={unexpected}, order_matches=False"
                    )
        if not people:
            failures.append(f"{relative_path}: missing Person JSON-LD node")
        for organization in organizations:
            if organization.get("@id") == CANONICAL_ORGANIZATION_ID:
                if organization.get("name") != "Suede":
                    failures.append(f"{relative_path}: canonical company name must be Suede")
                if organization.get("alternateName") != ["Suede AI", "Suede Labs"]:
                    failures.append(f"{relative_path}: canonical company alternateName must be exactly Suede AI and Suede Labs")
            organization_same_as = same_as_urls(organization)
            if UNRELATED_PERSON_WIKIDATA in organization_same_as:
                failures.append(
                    f"{relative_path}: Organization sameAs contains unrelated person Wikidata {UNRELATED_PERSON_WIKIDATA}"
                )
            if FOUNDER_WIKIDATA in organization_same_as:
                failures.append(
                    f"{relative_path}: founder Wikidata must remain on Person, not Organization"
                )
        if people and not any(FOUNDER_WIKIDATA in same_as_urls(person) for person in people):
            failures.append(f"{relative_path}: Person sameAs is missing founder Wikidata {FOUNDER_WIKIDATA}")

    for html_path in ROOT.rglob("*.html"):
        html_text = read_text(html_path)
        if re.search(stale_founder_url_pattern, html_text, re.IGNORECASE | re.MULTILINE):
            relative_path = html_path.relative_to(ROOT).as_posix()
            failures.append(
                f"{relative_path}: founder person @id uses supporting profile URL instead of https://suedeai.ai/founder"
            )
        lower_html_text = " ".join(allow_live_play_listing(html_text).lower().split())
        if contains_retired_entity(html_text):
            relative_path = html_path.relative_to(ROOT).as_posix()
            failures.append(f"{relative_path}: retired entity signal")
        for phrase in public_regression_phrases:
            if phrase.lower() in lower_html_text:
                relative_path = html_path.relative_to(ROOT).as_posix()
                failures.append(f"{relative_path}: stale public phrase '{phrase}'")
        for asin in dead_asins:
            if asin in html_text:
                relative_path = html_path.relative_to(ROOT).as_posix()
                failures.append(f"{relative_path}: dead Amazon ASIN '{asin}'")
        for url in dead_urls:
            if url in html_text:
                relative_path = html_path.relative_to(ROOT).as_posix()
                failures.append(f"{relative_path}: dead public URL '{url}'")
        for pattern in guitar_wrong_asin_patterns:
            if re.search(pattern, html_text, re.IGNORECASE | re.MULTILINE):
                relative_path = html_path.relative_to(ROOT).as_posix()
                failures.append(
                    f"{relative_path}: The Guitar Without a Number points to the Human Authenticity ASIN"
                )

    for text_path in [ROOT / "llms.txt", ROOT / "llms-full.txt"]:
        if text_path.exists():
            text = read_text(text_path)
            lower_text = " ".join(allow_live_play_listing(text).lower().split())
            if contains_retired_entity(text):
                relative_path = text_path.relative_to(ROOT).as_posix()
                failures.append(f"{relative_path}: retired entity signal")
            for phrase in public_regression_phrases:
                if phrase.lower() in lower_text:
                    relative_path = text_path.relative_to(ROOT).as_posix()
                    failures.append(f"{relative_path}: stale public phrase '{phrase}'")
            for asin in dead_asins:
                if asin in text:
                    relative_path = text_path.relative_to(ROOT).as_posix()
                    failures.append(f"{relative_path}: dead Amazon ASIN '{asin}'")
            for url in dead_urls:
                if url in text:
                    relative_path = text_path.relative_to(ROOT).as_posix()
                    failures.append(f"{relative_path}: dead public URL '{url}'")
            # "Jay Colapietro" stays out of the llms prose. The Person JSON-LD
            # carries it as an alternateName because the canonical node does
            # (JASON_ALTERNATE_NAMES in Suede-AI-App suede-home seo-entity.ts).
            if "Jay Colapietro" in text:
                relative_path = text_path.relative_to(ROOT).as_posix()
                failures.append(f"{relative_path}: removed alias 'Jay Colapietro'")
            assert_contains(text_path.name, text, "Johnny Suede", failures)

    llms_path = ROOT / "llms.txt"
    if llms_path.exists():
        llms_text = read_text(llms_path)
        assert_contains("llms.txt", llms_text, "Canonical founder entity: https://suedeai.ai/founder", failures)
        assert_contains("llms.txt", llms_text, "Supporting founder profile: https://suedeai.org/jason-colapietro/", failures)

    for machine_path in [llms_path, ROOT / "llms-full.txt"]:
        if not machine_path.exists():
            continue
        machine_text = read_text(machine_path)
        assert_contains(machine_path.name, machine_text, CANONICAL_PREVIEW_PDF_URL, failures)
        assert_not_contains(machine_path.name, machine_text, LEGACY_PREVIEW_PDF_URL, failures)

    pages_requiring_contact = [
        "index.html",
        "proof-of-creation/index.html",
        "why-copyright-fails/index.html",
        "royalties/index.html",
        "programmable-ip/index.html",
        "content-provenance/index.html",
        "creator-ownership/index.html",
        "jason-colapietro/index.html",
        "ai-voice-protection/index.html",
        "ai-likeness-protection/index.html",
        "human-authenticity-layer/index.html",
        "book/index.html",
        "sharp-excerpt/index.html",
        "full-preview/index.html",
        "contact/index.html",
        "book-a-call/index.html",
    ]

    for file_name in pages_requiring_contact:
        path = ROOT / file_name
        if path.exists():
            assert_contains(file_name, read_text(path), "Talk to Suede", failures)

    concept_expectations = {
        "proof-of-creation/index.html": "Proof of creation preserves evidence connecting a file, a claim, and a recorded time",
        "why-copyright-fails/index.html": "Copyright remains essential for eligible human-authored work.",
        "royalties/index.html": "AI royalties are payments tied to a licensed or otherwise compensated use",
        "programmable-ip/index.html": "Programmable IP is creative work paired with verifiable ownership data",
        "agentic-commerce/index.html": "Agents need a payment layer. ACP and x402 are how they pay.",
        "content-provenance/index.html": "Content provenance records the source, authorship, and ownership context",
    }

    for file_name, sentence in concept_expectations.items():
        path = ROOT / file_name
        if path.exists():
            assert_contains(file_name, read_text(path), sentence, failures)

    wedge_expectations = {
        "creator-ownership/index.html": "Creator ownership becomes more important as AI makes production easier.",
        "ai-voice-protection/index.html": "AI voice protection is a rights problem, not just a detection problem.",
        "ai-likeness-protection/index.html": "AI likeness protection starts with ownership, consent, and proof.",
        "human-authenticity-layer/index.html": "Human authenticity becomes premium when synthetic content is cheap.",
    }

    for file_name, sentence in wedge_expectations.items():
        path = ROOT / file_name
        if path.exists():
            assert_contains(file_name, read_text(path), sentence, failures)

    ownership_cluster = {
        "creator-ownership/index.html": "/creator-ownership/",
        "why-copyright-fails/index.html": "/why-copyright-fails/",
        "proof-of-creation/index.html": "/proof-of-creation/",
        "content-provenance/index.html": "/content-provenance/",
        "programmable-ip/index.html": "/programmable-ip/",
        "royalties/index.html": "/royalties/",
    }

    for file_name, own_route in ownership_cluster.items():
        path = ROOT / file_name
        if not path.exists():
            continue
        html = read_text(path)
        for related_route in ownership_cluster.values():
            if related_route == own_route:
                continue
            assert_contains(
                file_name,
                html,
                f'href="{related_route}"',
                failures,
            )

    # Each optimized page carries its own last-modified date. A single shared
    # literal made it impossible to update one page without retouching the other
    # two just to keep this assertion green, so the date is pinned per page.
    # The dates themselves come from git (scripts/sync-lastmod.mjs), so each is
    # read from the page's sitemap <lastmod>; tests/lastmod_sync.test.js keeps
    # the two in step.
    sitemap_lastmods = dict(
        re.findall(
            r"<loc>https://suedeai\.org/([^<]*)</loc>\s*<lastmod>([^<]+)</lastmod>",
            read_text(ROOT / "sitemap.xml"),
        )
    )
    optimized_pages = {
        page: sitemap_lastmods.get(page[: -len("index.html")], "")
        for page in (
            "why-copyright-fails/index.html",
            "programmable-ip/index.html",
            "royalties/index.html",
        )
    }

    for file_name, expected_modified in optimized_pages.items():
        path = ROOT / file_name
        if not path.exists():
            continue
        html = read_text(path)
        title_match = re.search(r"<title>([^<]+)</title>", html)
        description_match = re.search(r'<meta name="description" content="([^"]+)"', html)
        if title_match and not 50 <= len(title_match.group(1)) <= 60:
            failures.append(
                f"{file_name}: title length {len(title_match.group(1))} is outside 50-60 characters"
            )
        if description_match and not 145 <= len(description_match.group(1)) <= 160:
            failures.append(
                f"{file_name}: meta description length {len(description_match.group(1))} is outside 145-160 characters"
            )
        assert_contains(
            file_name, html, f'content="{expected_modified}T00:00:00Z"', failures
        )
        assert_contains(
            file_name, html, f'"dateModified":"{expected_modified}"', failures
        )

    # Form expectations match the current Vercel-API-only flow. The PHP shared-hosting
    # fallback was removed; book and contact submit directly to /api/book/ and /api/contact/.
    form_expectations = {
        "book/index.html": [
            'action="/api/book/"',
            'data-api-endpoint="/api/book/"',
            "Email Me the Preview",
            'name="company_url"',
        ],
        "sharp-excerpt/index.html": [
            "The sharp excerpt",
            'href="/full-preview/"',
            'href="/book/#get-the-book"',
            PREVIEW_PDF_PATH,
        ],
        "full-preview/index.html": [
            "Read the condensed preview",
            PREVIEW_PDF_PATH,
            'href="/book/#get-the-book"',
        ],
        "contact/index.html": [
            'action="/api/contact/"',
            'data-api-endpoint="/api/contact/"',
            'name="company_url"',
        ],
        "book/thanks/index.html": [
            "Your request is in.",
        ],
        "contact/thanks/index.html": [
            "Thanks. Your note is in.",
        ],
        "investors/index.html": [
            'action="/api/investors/"',
            'data-api-endpoint="/api/investors/"',
            "Get businesses found.",
        ],
        "investors/thanks/index.html": [
            "Your request is in.",
        ],
        "book-a-call/index.html": [
            'action="/api/book-call/"',
            'data-api-endpoint="/api/book-call/"',
            "Request a Call",
        ],
        "book-a-call/thanks/index.html": [
            "Your request is in.",
        ],
    }

    for file_name, fragments in form_expectations.items():
        path = ROOT / file_name
        if path.exists():
            html = read_text(path)
            for fragment in fragments:
                assert_contains(file_name, html, fragment, failures)

    robots = ROOT / "robots.txt"
    sitemap = ROOT / "sitemap.xml"
    vercel_config = ROOT / "vercel.json"
    og_asset = ROOT / "assets" / "img" / "og-suede.svg"
    og_asset_png = ROOT / "assets" / "img" / "og-suede.png"
    cover_asset = ROOT / "assets" / "img" / "stake-your-claim-cover.jpg"
    pdf_asset = ROOT / "assets" / "files" / "stake-your-claim-condensed-preview.pdf"
    css_asset = ROOT / "assets" / "css" / "site.css"
    investors_css = ROOT / "assets" / "css" / "investors.css"
    js_asset = ROOT / "assets" / "js" / "site.js"
    favicon_ico = ROOT / "favicon.ico"
    favicon_svg = ROOT / "favicon.svg"
    favicon_16 = ROOT / "favicon-16x16.png"
    favicon_32 = ROOT / "favicon-32x32.png"
    apple_touch_icon = ROOT / "apple-touch-icon.png"
    webmanifest = ROOT / "site.webmanifest"
    llms_txt = ROOT / "llms.txt"
    llms_full = ROOT / "llms-full.txt"
    license_file = ROOT / "LICENSE"

    for asset in [
        robots,
        sitemap,
        vercel_config,
        og_asset,
        og_asset_png,
        cover_asset,
        pdf_asset,
        css_asset,
        investors_css,
        js_asset,
        favicon_ico,
        favicon_svg,
        favicon_16,
        favicon_32,
        apple_touch_icon,
        webmanifest,
        llms_txt,
        llms_full,
        license_file,
    ]:
        if not asset.exists():
            failures.append(f"{asset.relative_to(ROOT)}: file does not exist")

    if favicon_ico.exists():
        favicon_bytes = favicon_ico.stat().st_size
        if favicon_bytes > FAVICON_MAX_BYTES:
            failures.append(
                f"favicon.ico: expected at most {FAVICON_MAX_BYTES} bytes, found {favicon_bytes}"
            )
        try:
            favicon_sizes = ico_sizes(favicon_ico)
        except ValueError as error:
            failures.append(f"favicon.ico: {error}")
        else:
            if favicon_sizes != FAVICON_REQUIRED_SIZES:
                failures.append(
                    f"favicon.ico: expected frames {FAVICON_REQUIRED_SIZES}, found {favicon_sizes}"
                )

    if pdf_asset.exists():
        reader = PdfReader(str(pdf_asset))
        if len(reader.pages) != 46:
            failures.append(
                f"{pdf_asset.relative_to(ROOT)}: expected 46 pages, found {len(reader.pages)}"
            )
        pdf_text = " ".join((page.extract_text() or "") for page in reader.pages)
        pdf_text = re.sub(r"(\w)[\u00ad\u2010]\s+(\w)", r"\1\2", pdf_text)
        pdf_text = re.sub(r"\s+", " ", pdf_text)
        assert_contains(
            pdf_asset.relative_to(ROOT).as_posix(),
            pdf_text,
            OFFICIAL_CASE_CITATION,
            failures,
        )
        assert_not_contains(
            pdf_asset.relative_to(ROOT).as_posix(),
            pdf_text,
            "Harmon v. GenAudio",
            failures,
        )
        for preserved_claim in [
            "Over seventy copyright lawsuits have been filed against major AI companies since 2023.",
            "The ones who do will be compensated. The ones who don't will be told their claim cannot be substantiated.",
            "Register your work. That is the entire instruction. Everything else follows from that one action.",
        ]:
            assert_contains(
                pdf_asset.relative_to(ROOT).as_posix(),
                pdf_text,
                preserved_claim,
                failures,
            )

    book_api = ROOT / "api" / "book.js"
    if book_api.exists():
        book_api_text = read_text(book_api)
        for fragment in [
            "buildReaderPreviewEmail",
            "https://suedeai.org/sharp-excerpt/",
            "https://suedeai.org/full-preview/",
            f"https://suedeai.org{PREVIEW_PDF_PATH}",
            "Stake Your Claim reader preview",
            "https://suedeai.org/book-a-call/",
            "Book a Call",
            "company_url",
        ]:
            assert_contains("api/book.js", book_api_text, fragment, failures)

    book_call_api = ROOT / "api" / "book-call.js"
    if book_call_api.exists():
        book_call_api_text = read_text(book_call_api)
        for fragment in [
            "call_requests",
            "suedeai.org/book-a-call",
            "/book-a-call/thanks/",
        ]:
            assert_contains("api/book-call.js", book_call_api_text, fragment, failures)

    investors_api = ROOT / "api" / "investors.js"
    if investors_api.exists():
        investors_api_text = read_text(investors_api)
        for fragment in [
            "investor_leads",
            "suedeai.org/investors",
            "INVESTOR_NOTIFY_TO",
        ]:
            assert_contains("api/investors.js", investors_api_text, fragment, failures)

    if vercel_config.exists():
        config = json.loads(read_text(vercel_config))
        redirect_map = {
            redirect.get("source"): redirect
            for redirect in config.get("redirects", [])
        }

        for source, destination in LEGACY_REDIRECTS.items():
            redirect = redirect_map.get(source)
            if not redirect:
                failures.append(f"vercel.json: missing redirect for {source}")
                continue
            if redirect.get("destination") != destination:
                failures.append(
                    f"vercel.json: {source} redirects to {redirect.get('destination')}, expected {destination}"
                )
            if redirect.get("permanent") is not True:
                failures.append(f"vercel.json: {source} redirect is not permanent")

        pdf_header_rule = next(
            (
                rule
                for rule in config.get("headers", [])
                if rule.get("source") == PREVIEW_PDF_PATH
            ),
            None,
        )
        if not pdf_header_rule:
            failures.append(f"vercel.json: missing PDF header rule for {PREVIEW_PDF_PATH}")
        else:
            pdf_headers = {
                header.get("key", "").lower(): header.get("value")
                for header in pdf_header_rule.get("headers", [])
            }
            if pdf_headers.get("x-robots-tag") != "noindex, follow":
                failures.append(
                    f"vercel.json: {PREVIEW_PDF_PATH} must send X-Robots-Tag: noindex, follow"
                )
            expected_link = f'<{CANONICAL_PREVIEW_PDF_URL}>; rel="canonical"'
            if pdf_headers.get("link") != expected_link:
                failures.append(
                    f"vercel.json: {PREVIEW_PDF_PATH} must send Link: {expected_link}"
                )

        header_map = {
            rule.get("source"): {
                header.get("key", "").lower(): header.get("value")
                for header in rule.get("headers", [])
            }
            for rule in config.get("headers", [])
        }
        for source in NOINDEX_ASSET_PATHS:
            headers = header_map.get(source)
            if headers is None:
                failures.append(f"vercel.json: missing header rule for {source}")
            elif headers.get("x-robots-tag") != "noindex, follow":
                failures.append(
                    f"vercel.json: {source} must send X-Robots-Tag: noindex, follow"
                )

    for file_name in NOINDEX_PAGES:
        path = ROOT / file_name
        if path.exists():
            assert_contains(
                file_name,
                read_text(path),
                '<meta name="robots" content="noindex, follow">',
                failures,
            )

    noindex_page_paths = {f"/{name.rsplit('/', 1)[0]}/" for name in NOINDEX_PAGES}
    # Every page the site serves, not just the ones PAGES names, so a new page
    # cannot ship without the footer that carries the site's internal linking.
    for path in sorted(ROOT.rglob("*.html")):
        file_name = path.relative_to(ROOT).as_posix()
        footer = re.search(r"<footer\b.*?</footer>", read_text(path), re.DOTALL)
        if not footer:
            failures.append(f"{file_name}: has no <footer>")
            continue
        for link in FOOTER_LINKED_PAGES:
            if f'<a href="{link}">' not in footer.group(0):
                failures.append(f"{file_name}: footer does not link {link}")

    if robots.exists():
        robots_text = read_text(robots)
        assert_contains("robots.txt", robots_text, "Sitemap: https://suedeai.org/sitemap.xml", failures)
        # AI-crawler allowlist must be explicit so Suede content is indexed by the major LLM crawlers.
        for crawler in [
            "GPTBot",
            "ClaudeBot",
            "anthropic-ai",
            "PerplexityBot",
            "Applebot-Extended",
            "Google-Extended",
            "Meta-ExternalAgent",
            "CCBot",
        ]:
            assert_contains("robots.txt", robots_text, f"User-agent: {crawler}", failures)

    if sitemap.exists():
        sitemap_text = read_text(sitemap)
        for route in PAGES.values():
            assert_contains(
                "sitemap.xml", sitemap_text, f"<loc>{SITE_URL}{route}</loc>", failures
            )

        # Every submitted URL must answer 200 and be indexable. A <loc> that
        # redirects lands in Search Console's "Page with redirect" bucket, and a
        # noindexed or unserved one wastes crawl budget the site does not have.
        entries = re.findall(
            r"<url>\s*<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", sitemap_text
        )
        if len(entries) != sitemap_text.count("<url>"):
            failures.append(
                "sitemap.xml: every <url> needs a <loc> followed by a <lastmod>"
            )
        for loc, lastmod in entries:
            if not loc.startswith(SITE_URL):
                failures.append(f"sitemap.xml: {loc} is not on {SITE_URL}")
                continue
            route = loc[len(SITE_URL):]
            if route in LEGACY_REDIRECTS:
                failures.append(f"sitemap.xml: {loc} is a redirect source, not a page")
            if route in noindex_page_paths:
                failures.append(f"sitemap.xml: {loc} is noindexed and must not be listed")
            served = ROOT / (route.strip("/") + "/index.html" if route != "/" else "index.html")
            if not served.exists():
                failures.append(f"sitemap.xml: {loc} has no page in the repository")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lastmod):
                failures.append(f"sitemap.xml: {loc} has a malformed lastmod {lastmod!r}")

    # Meta keywords are a per-page target map, not a ranking signal. One owner
    # page per head term, 3-10 page-specific terms (2-3 on legal/contact/support
    # pages), the lead term named in the <title>, and no retired brand or terms
    # that another Suede property owns.
    keyword_head_owners = {
        "proof of creation": "proof-of-creation/index.html",
        "programmable ip": "programmable-ip/index.html",
        "creator ownership": "creator-ownership/index.html",
    }
    keyword_forbidden = ("vocal range test", "suede labs", "suede ai", "angel investing")
    keyword_short_pages = {
        "privacy/index.html", "terms/index.html", "refund-policy/index.html",
        "contact/index.html", "book-a-call/index.html", "voice/privacy/index.html",
        "voice/terms/index.html", "voice/support/index.html",
    }
    for html_path in sorted(ROOT.rglob("index.html")):
        rel = html_path.relative_to(ROOT).as_posix()
        if rel.startswith(("docs/", "node_modules/", ".git/")):
            continue
        page = read_text(html_path)
        match = re.search(r'<meta name="keywords" content="([^"]*)"', page)
        if not match:
            continue
        terms = [t.strip() for t in html_unescape(match.group(1)).split(",") if t.strip()]
        lowered = [t.lower() for t in terms]
        low, high = (2, 3) if rel in keyword_short_pages else (3, 10)
        if not low <= len(terms) <= high:
            failures.append(f"{rel}: meta keywords must list {low}-{high} terms, found {len(terms)}")
        if len(set(lowered)) != len(lowered):
            failures.append(f"{rel}: meta keywords repeat a term")
        for term in lowered:
            if len(term) > 60:
                failures.append(f"{rel}: meta keyword {term!r} is too long to be a search term")
            for banned in keyword_forbidden:
                if banned in term:
                    failures.append(f"{rel}: meta keywords must not target {banned!r}")
            for head, owner in keyword_head_owners.items():
                if head in term and rel != owner:
                    failures.append(f"{rel}: {head!r} belongs to {owner} only")
        title_match = re.search(r"<title>([^<]*)</title>", page)
        title_words = set(re.findall(r"[a-z0-9]+", html_unescape(title_match.group(1)).lower())) if title_match else set()
        if lowered and not set(re.findall(r"[a-z0-9]+", lowered[0])) <= title_words:
            failures.append(f"{rel}: lead keyword {terms[0]!r} must appear in the <title>")

    if failures:
        print("FAIL: site verification failed")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"PASS: verified {len(PAGES)} HTML pages and core assets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
