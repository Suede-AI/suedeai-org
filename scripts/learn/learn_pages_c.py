"""Learn explainers, part C: agentic commerce (x402, agent payment protocols,
store readiness for AI shopping agents). See build_learn.py."""

SOURCES_NOTE = (
    "These are the main sources for the protocol and platform facts on this page, last checked on {checked}. "
    "Protocol versions, eligibility rules and program terms change often, so open the linked source before you build."
)

PAGES_C = [
    # ------------------------------------------------------------------
    {
        "slug": "x402-protocol",
        "published": "2026-12-22",
        "checked": "2026-12-22",
        "sources_note": SOURCES_NOTE,
        "title": "x402 Protocol: How HTTP 402 Payments Work | Suede",
        "description": "x402 lets a server charge for an API call or a file with HTTP 402. The request, verify and settle flow, facilitators, networks, assets and how to sell.",
        "keywords": "x402 protocol, what is x402, HTTP 402 Payment Required, x402 facilitator, x402 seller quickstart, pay per API call, x402 networks",
        "eyebrow": "Agentic commerce",
        "crumb": "The x402 protocol",
        "h1": "What is x402, and how do HTTP 402 payments work?",
        "lede": "x402 is an open protocol that puts a payment inside an ordinary HTTP exchange. A server answers a request with status 402 Payment Required and a machine-readable price, the client signs a payment and sends the request again, and the server checks it, returns the resource and settles the money. Paying takes no account and no API key, so an AI agent can buy a single call.",
        "card": "How x402 uses HTTP 402 to charge per request: the request, verify and settle flow, facilitators, supported networks and assets, and the steps to sell an API or resource.",
        "llms": "what the x402 protocol is, the HTTP 402 request, verify and settle flow, facilitators, supported networks and assets, and how to sell an API or resource with it",
        "llms_full": "A reference to the x402 payment protocol as of December 22, 2026: created by Coinbase and governed by the x402 Foundation at the Linux Foundation, operating since July 14, 2026; version 2 of the specification with the PAYMENT-REQUIRED, PAYMENT-SIGNATURE and PAYMENT-RESPONSE headers; the roles of client, resource server and facilitator; the authorization, upfront and escrow payment flows; the exact, upto, batch-settlement, auth-capture and clearing schemes; EVM, Solana and other supported networks; and the steps to sell an API with x402 middleware.",
        "takeaways": [
            "x402 quotes a price with HTTP status 402, and the client pays by repeating the request with a signed payment in a header.",
            "Version 2 is current. It uses the PAYMENT-REQUIRED, PAYMENT-SIGNATURE and PAYMENT-RESPONSE headers.",
            "A facilitator can verify and settle payments for a seller, and it does not hold the funds.",
            "The x402 Foundation at the Linux Foundation has stewarded the protocol since it began operating on July 14, 2026.",
        ],
        "body": """
        <article class="panel">
          <h2>What is x402?</h2>
          <p>HTTP has long reserved the status code <code>402 Payment Required</code> for future use. x402 defines what goes with it: how a server states a price, how a client sends a payment with its request, and how the result comes back. Coinbase created the protocol, and it is open source under the Apache 2.0 license.</p>
          <p>The protocol now has a neutral home. On April 2, 2026 the Linux Foundation announced that it was launching the x402 Foundation, with Coinbase contributing the protocol. The foundation <a href="https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications" target="_blank" rel="noopener">began operating on July 14, 2026</a> with 40 member organizations. Its premier members include Adyen, Amazon Web Services, American Express, Circle, Cloudflare, Coinbase, Google, Mastercard, Shopify, Stripe and Visa.</p>
          <p>Version 2 of the specification, dated December 9, 2025, is current. It names networks with CAIP-2 identifiers, such as <code>eip155:8453</code> for Base, and uses the three headers described below. Version 1 used headers called <code>X-PAYMENT</code> and <code>X-PAYMENT-RESPONSE</code>.</p>
        </article>
        <article class="panel">
          <h2>Who takes part in an x402 payment?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>The three roles in the x402 specification</caption>
              <thead>
                <tr><th scope="col">Role</th><th scope="col">What it does</th><th scope="col">Typical example</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Client</th><td>Requests a resource and signs the payment</td><td>An AI agent or application that controls a wallet</td></tr>
                <tr><th scope="row">Resource server</th><td>States the price, checks the payment and delivers the resource</td><td>A paid API, data feed, file host or tool server</td></tr>
                <tr><th scope="row">Facilitator</th><td>Verifies payments and settles them on the network for the server</td><td>A hosted service, or the seller’s own deployment</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>How does the request, verify and settle flow work?</h2>
          <ol>
            <li><strong>Request.</strong> The client asks for a resource, such as <code>GET /premium-data</code>, with no payment attached.</li>
            <li><strong>402 response.</strong> The server answers <code>402 Payment Required</code>. A <code>PAYMENT-REQUIRED</code> header carries a base64-encoded JSON object that lists the payments the server accepts.</li>
            <li><strong>Sign and retry.</strong> The client picks one option, signs a payment payload and repeats the request with it in a <code>PAYMENT-SIGNATURE</code> header.</li>
            <li><strong>Verify.</strong> The server checks the payload itself or sends it to a facilitator’s <code>/verify</code> endpoint. Verification moves no money.</li>
            <li><strong>Do the work.</strong> The server produces the response.</li>
            <li><strong>Settle.</strong> The server calls the facilitator’s <code>/settle</code> endpoint, or submits the transaction itself.</li>
            <li><strong>Deliver.</strong> The server returns the resource with a <code>PAYMENT-RESPONSE</code> header that reports the settlement, including the transaction identifier.</li>
          </ol>
          <p>Decoded, a price quote looks like this example, trimmed from the specification. The amount is in the token’s smallest unit, so <code>10000</code> of a six-decimal token such as USDC is 0.01. The network here is Base Sepolia, a test network.</p>
<pre><code>{
  "x402Version": 2,
  "error": "PAYMENT-SIGNATURE header is required",
  "resource": {
    "url": "https://api.example.com/premium-data",
    "description": "Access to premium market data",
    "mimeType": "application/json"
  },
  "accepts": [
    {
      "scheme": "exact",
      "network": "eip155:84532",
      "amount": "10000",
      "asset": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
      "payTo": "0x209693Bc6afc0C5328bA36FaF03C514EF312287C",
      "maxTimeoutSeconds": 60,
      "extra": { "name": "USDC", "version": "2" }
    }
  ]
}</code></pre>
          <p>Steps 4 to 7 are the default <code>authorization</code> flow, in which funds move only after the server completes the request successfully. The specification also defines an <code>upfront</code> flow, which settles before the work runs, and an <code>escrow</code> flow, which commits a deposit or ceiling first and records the final charge afterward.</p>
          <p>Handle one case with care. If a settlement was broadcast but its confirmation could not be established, a facilitator can report <code>settlement_pending</code> with the transaction hash. Check the chain before you retry or refuse.</p>
        </article>
        <article class="panel">
          <h2>What does a facilitator do?</h2>
          <p>A facilitator saves a seller from running blockchain infrastructure. It exposes <code>POST /verify</code>, <code>POST /settle</code> and <code>GET /supported</code>, and it does not hold funds or act as a custodian. The role is optional: a server can verify and settle on its own.</p>
          <ul>
            <li><strong>For testing</strong>, the public facilitator at <code>x402.org/facilitator</code> works on test networks.</li>
            <li><strong>For production</strong>, the <a href="https://docs.x402.org/core-concepts/facilitator" target="_blank" rel="noopener">x402 documentation</a> points to hosted providers, or you can run your own.</li>
          </ul>
          <p>Coinbase Developer Platform is one hosted option. As of December 22, 2026 it <a href="https://docs.cdp.coinbase.com/x402/seller/facilitator" target="_blank" rel="noopener">lists</a> free verification and, for standard payments, 1,000 free onchain transactions a month and $0.001 for each one after that, with sanctions and transaction screening built in. Other providers set their own terms.</p>
        </article>
        <article class="panel">
          <h2>Which networks and assets does x402 support?</h2>
          <p>The protocol is written to be network-neutral. Each price quote names its own network and asset.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>x402 network support, from the project documentation, December 22, 2026</caption>
              <thead>
                <tr><th scope="col">Networks</th><th scope="col">Assets</th><th scope="col">Support</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">EVM chains, including Base</th><td>ERC-20 tokens, using EIP-3009 (USDC and others) or Permit2</td><td>In the official SDKs</td></tr>
                <tr><th scope="row">Solana</th><td>SPL and Token-2022 tokens</td><td>In the official SDKs</td></tr>
                <tr><th scope="row">TON, Algorand, Stellar, Aptos, Hedera, Keeta, NEAR, Canton, Concordium, XRPL, Cardano, Casper</th><td>Each network’s own token standards</td><td>Listed as supported; check your SDK language</td></tr>
                <tr><th scope="row">Sui, TRON, Bitcoin Lightning, Starknet, Atto</th><td>As each specification defines</td><td>Specification only, with no reference implementation</td></tr>
              </tbody>
            </table>
          </div>
          <p>Protocol support and production support are separate things. Before you advertise a network, confirm that your facilitator lists it at <code>/supported</code>.</p>
          <p>The specification is not limited to blockchains. It also contains a <a href="https://github.com/x402-foundation/x402/blob/main/specs/schemes/batch-settlement/scheme_batch_settlement_cloudflare.md" target="_blank" rel="noopener">Cloudflare binding</a>, <code>cloudflare:402</code>, in which signed payment commitments are settled later on credit.</p>
          <p>A <em>scheme</em> sets how much is paid and when. <code>exact</code> charges a fixed amount. <code>upto</code> authorizes a ceiling and charges actual usage. <code>batch-settlement</code> accumulates many signed commitments and settles them in batches, which suits very small, frequent calls. <code>auth-capture</code> holds funds that can later be captured, released or refunded. <code>clearing</code> settles high-frequency, low-value payments offchain through a clearing operator that nets them and periodically anchors them on a ledger; it is available on the Base Sepolia test network.</p>
        </article>
        <article class="panel">
          <h2>How do you sell an API or resource with x402?</h2>
          <ol>
            <li><strong>Choose what to charge for.</strong> A single route, such as one report or one generation, is the simplest start.</li>
            <li><strong>Set up a receiving wallet</strong> on the network you will accept.</li>
            <li><strong>Add the middleware</strong> to your server and give each paid route a price, a network and your address.</li>
            <li><strong>Test on a test network</strong> with the public facilitator.</li>
            <li><strong>Switch to mainnet</strong> by changing the network identifier and pointing to a production facilitator.</li>
            <li><strong>Describe the endpoint</strong> so buyers can find it, with a clear description and input schema.</li>
          </ol>
          <p>For an Express server, install the packages with <code>npm install express @x402/express @x402/core @x402/evm</code>. This testnet example, adapted from the <a href="https://docs.x402.org/getting-started/quickstart-for-sellers" target="_blank" rel="noopener">seller quickstart</a>, charges $0.001 for one route:</p>
<pre><code>import express from "express";
import { paymentMiddleware, x402ResourceServer } from "@x402/express";
import { ExactEvmScheme } from "@x402/evm/exact/server";
import { HTTPFacilitatorClient } from "@x402/core/server";

const app = express();
const payTo = "0xYourAddress";
const facilitator = new HTTPFacilitatorClient({ url: "https://x402.org/facilitator" });

app.use(
  paymentMiddleware(
    {
      "GET /weather": {
        accepts: [{ scheme: "exact", price: "$0.001", network: "eip155:84532", payTo }],
        description: "Weather data",
        mimeType: "application/json",
      },
    },
    new x402ResourceServer(facilitator).register("eip155:84532", new ExactEvmScheme()),
  ),
);

app.get("/weather", (req, res) =&gt; res.json({ weather: "sunny", temperature: 70 }));
app.listen(4021);</code></pre>
          <p>The project also publishes middleware for Next.js, Hono and Fastify, and packages for Go and Python.</p>
          <p>Suede builds payment integrations and paid APIs in your own repository and stack, with tests and code review before release. <a href="/contact/">Talk to Suede about charging for your API</a>, or use <a href="https://suedeai.app/">Suede Agent Studio</a> to publish an agent as a paid endpoint.</p>
        </article>
        <article class="panel">
          <h2>How do agents find x402 services?</h2>
          <p>Facilitators that support the <a href="https://docs.x402.org/extensions/bazaar" target="_blank" rel="noopener">Bazaar extension</a> can catalog endpoints that declare discovery details, and publish them at <code>/discovery/resources</code> for agents to search. As a convention outside the x402 specification, a seller can also publish a catalog on its own domain.</p>
          <p>Suede operates 3 paid x402 resources on Base mainnet. Agents can pay per call in USDC, without an account or API key, for music, video, and image generation, and the <a href="https://app.suedeai.ai/.well-known/x402.json" target="_blank" rel="noopener">x402 endpoint catalog</a> lists them. <a href="/agentic-commerce/">Agentic commerce</a> sets out why Suede builds on this layer.</p>
        </article>
        <article class="panel">
          <h2>When is x402 the right tool?</h2>
          <p>x402 fits things a machine can buy and receive in one exchange: API calls, data, compute, files and tool calls. A physical order also needs a cart, shipping, tax and returns, which is the job of a checkout protocol. <a href="/learn/ai-agent-payment-protocols/">AI agent payment protocols compared</a> shows which protocol covers which job, and <a href="/learn/prepare-store-for-ai-shopping-agents/">preparing a store for AI shopping agents</a> covers the retail side.</p>
          <div class="button-row">
            <a class="button button--primary" href="/contact/">Sell your API with Suede</a>
            <a class="button button--secondary" href="/agentic-commerce/">Read the agentic commerce thesis</a>
          </div>
        </article>""",
        "faq_title": "x402: common questions",
        "faq": [
            ("What does HTTP 402 Payment Required mean?", "It is an HTTP status code that RFC 9110 reserves for future use. x402 uses it to tell a client that a request needs payment, and sends the price and payment options in a PAYMENT-REQUIRED header."),
            ("Does x402 charge a fee?", "The protocol itself has no fee. Networks have transaction costs, and each facilitator sets its own pricing for verifying and settling payments."),
            ("Do buyers and sellers need a crypto wallet?", "On the blockchain networks, yes. The buyer signs a token payment from a wallet, commonly in a stablecoin such as USDC, and the seller receives it at a wallet address. On EVM chains the exact scheme lets the facilitator sponsor the network gas. The specification also defines a credit-backed binding for Cloudflare, settled later through its billing."),
            ("Is a buyer charged when the request fails?", "In the default authorization flow, funds move only after the server completes the request successfully. The upfront and escrow flows commit funds before the work runs, and a server must say so in its price quote."),
            ("Is x402 the same as AP2?", "No. x402 moves a payment. The Agent Payments Protocol (AP2) produces signed proof that a user authorized what an agent buys. They can be used together."),
            ("Who controls x402?", "The x402 Foundation at the Linux Foundation stewards the protocol. Coinbase created it and contributed it to the foundation."),
        ],
        "sources": [
            ("x402 specification, version 2", "https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md"),
            ("x402 HTTP transport specification", "https://github.com/x402-foundation/x402/blob/main/specs/transports-v2/http.md"),
            ("x402 documentation, quickstart for sellers", "https://docs.x402.org/getting-started/quickstart-for-sellers"),
            ("x402 documentation, facilitator", "https://docs.x402.org/core-concepts/facilitator"),
            ("x402 documentation, networks and token support", "https://docs.x402.org/core-concepts/network-and-token-support"),
            ("x402 documentation, Bazaar discovery", "https://docs.x402.org/extensions/bazaar"),
            ("x402, payment schemes overview", "https://docs.x402.org/schemes/overview"),
            ("x402 specification, batch-settlement on cloudflare:402", "https://github.com/x402-foundation/x402/blob/main/specs/schemes/batch-settlement/scheme_batch_settlement_cloudflare.md"),
            ("Coinbase Developer Platform, x402 facilitator", "https://docs.cdp.coinbase.com/x402/seller/facilitator"),
            ("Linux Foundation, launch of the x402 Foundation announced (April 2, 2026)", "https://www.linuxfoundation.org/press/linux-foundation-is-launching-the-x402-foundation-and-welcoming-the-contribution-of-the-x402-protocol"),
            ("Linux Foundation, operational launch of the x402 Foundation (July 14, 2026)", "https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications"),
            ("IETF, RFC 9110: HTTP Semantics, section 15.5.3 (402 Payment Required)", "https://www.rfc-editor.org/rfc/rfc9110#section-15.5.3"),
        ],
        "related": ["ai-agent-payment-protocols", "prepare-store-for-ai-shopping-agents", "machine-readable-licensing-for-ai"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "ai-agent-payment-protocols",
        "published": "2026-12-22",
        "checked": "2026-12-22",
        "sources_note": SOURCES_NOTE,
        "title": "AI Agent Payment Protocols: x402, AP2, ACP, UCP | Suede",
        "description": "x402, AP2, the Agentic Commerce Protocol, UCP, Visa, Mastercard and Amex agent programs compared: what each does, who runs it and its status today.",
        "keywords": "AI agent payment protocols, agentic payments, AP2 vs x402, Agentic Commerce Protocol, Universal Commerce Protocol, Trusted Agent Protocol, Mastercard Agent Pay",
        "eyebrow": "Agentic commerce",
        "crumb": "Agent payment protocols compared",
        "h1": "AI agent payment protocols: how do x402, AP2, ACP and UCP differ?",
        "lede": "AI agent payment protocols work at different layers. x402 and the Machine Payments Protocol move money inside an HTTP request. AP2 produces signed proof of what a person authorized an agent to buy. The Agentic Commerce Protocol and the Universal Commerce Protocol run the shopping itself, from catalog to checkout to order. Card networks add ways to recognize legitimate agents. One purchase can use several of these together.",
        "card": "x402, AP2, the Agentic Commerce Protocol, UCP, MPP, the card-network agent programs and Virtuals’ Agent Commerce Protocol: what each does, who runs it and where it stands.",
        "llms": "x402, AP2, the Agentic Commerce Protocol, the Universal Commerce Protocol, MPP, Visa, Mastercard and American Express agent programs and Virtuals’ Agent Commerce Protocol compared, with status as of December 2026",
        "llms_full": "A comparison of AI agent payment and commerce protocols as of December 22, 2026: x402 (x402 Foundation, version 2); the Machine Payments Protocol (Tempo and Stripe); AP2 (version 0.2, donated by Google to the FIDO Alliance on April 28, 2026); the Agentic Commerce Protocol (OpenAI and Stripe, beta, release 2026-04-17) and the change in ChatGPT checkout announced March 24, 2026; the Universal Commerce Protocol (Google with Shopify and others, release 2026-08-25); Visa Trusted Agent Protocol and Intelligent Commerce Connect, Mastercard Agent Pay, Agent Pay for Machines and Verifiable Intent, and the American Express ACE Developer Kit; and Virtuals Protocol’s Agent Commerce Protocol, the reference implementation of the draft ERC-8183, which is distinct from the OpenAI and Stripe protocol.",
        "takeaways": [
            "Payment, authorization, checkout and agent identity are separate jobs, handled by separate protocols.",
            "AP2 moved from Google to the FIDO Alliance in April 2026, at version 0.2.",
            "“ACP” means two different things: the Agentic Commerce Protocol from OpenAI and Stripe, and Virtuals’ Agent Commerce Protocol.",
            "Start from what you sell: a per-call API points to x402 or MPP, and a retail catalog points to UCP, ACP feeds and platform integrations.",
        ],
        "body": """
        <article class="panel">
          <h2>Which agent payment protocols matter now?</h2>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Agent payment and commerce protocols and programs, as of December 22, 2026</caption>
              <thead>
                <tr><th scope="col">Protocol or program</th><th scope="col">Who is behind it</th><th scope="col">What it handles</th><th scope="col">Status</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">x402</th><td>x402 Foundation at the Linux Foundation; created by Coinbase</td><td>Payment for a request over HTTP and other transports</td><td>Version 2; foundation operating since July 14, 2026</td></tr>
                <tr><th scope="row">Machine Payments Protocol (MPP)</th><td>Co-authored by Tempo and Stripe</td><td>HTTP 402 payments across methods such as stablecoins and cards</td><td>Its HTTP authentication scheme is an individual IETF Internet-Draft</td></tr>
                <tr><th scope="row">Agent Payments Protocol (AP2)</th><td>Started by Google; donated to the FIDO Alliance</td><td>Signed proof of what the user authorized</td><td>Version 0.2, released April 28, 2026</td></tr>
                <tr><th scope="row">Agentic Commerce Protocol (ACP)</th><td>OpenAI and Stripe; Meta is also a lead maintainer</td><td>Product feeds, cart, checkout, delegated payment, orders</td><td>Beta; latest stable release 2026-04-17</td></tr>
                <tr><th scope="row">Universal Commerce Protocol (UCP)</th><td>Co-developed by Google with Shopify and others</td><td>Catalog, cart, checkout, identity linking, orders</td><td>Latest release 2026-08-25</td></tr>
                <tr><th scope="row">Visa Trusted Agent Protocol and Intelligent Commerce Connect</th><td>Visa; the protocol developed with Cloudflare</td><td>Signed requests that let merchants recognize approved agents; one integration for accepting agent payments</td><td>Protocol announced October 14, 2025; Connect in pilot since April 2026</td></tr>
                <tr><th scope="row">Mastercard Agent Pay and Verifiable Intent</th><td>Mastercard</td><td>Recognizing registered agents; payments by agents and machines; a signed record of user intent</td><td>Agent Pay for Machines launched June 2026; Verifiable Intent is a draft, version 0.1</td></tr>
                <tr><th scope="row">American Express ACE Developer Kit</th><td>American Express</td><td>Agent registration, account enablement, intent, payment credentials, cart context</td><td>Announced April 14, 2026, with some services still in development at launch</td></tr>
                <tr><th scope="row">Virtuals Agent Commerce Protocol</th><td>Virtuals Protocol</td><td>Escrowed jobs between AI agents, recorded onchain</td><td>Reference implementation of ERC-8183, a draft Ethereum standard</td></tr>
              </tbody>
            </table>
          </div>
        </article>
        <article class="panel">
          <h2>What are x402 and the Machine Payments Protocol for?</h2>
          <p>Both use HTTP status <code>402 Payment Required</code> so software can pay for a request as it makes it. <a href="/learn/x402-protocol/">x402</a> quotes a price in a response header, and the client repeats the request with a signed payment. <a href="https://mpp.dev/overview" target="_blank" rel="noopener">MPP</a> applies the same idea through an HTTP authentication scheme.</p>
          <p>The two are not an either-or for sellers. Stripe’s <a href="https://docs.stripe.com/payments/machine" target="_blank" rel="noopener">machine payments</a> supports MPP, with cards or stablecoins, and stablecoin payments over x402 on Base.</p>
        </article>
        <article class="panel">
          <h2>What does AP2 add?</h2>
          <p>A merchant that receives an order from an agent needs to know that a person asked for it. AP2 answers that with signed <em>mandates</em>. A Checkout Mandate binds the authorization to what is being bought, and a Payment Mandate binds it to how it is paid. The user signs on a trusted surface that the specification requires to be free of AI decision-making.</p>
          <p>AP2 covers two cases. With the human present, the user approves the exact cart. With the human absent, the user signs limits in advance, and the agent completes a purchase that falls inside them. AP2 is a security layer inside a commerce protocol: it leaves catalog and cart handling to something else, and it is designed to work with UCP.</p>
          <p>Google announced AP2 in September 2025. On April 28, 2026 it <a href="https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/" target="_blank" rel="noopener">donated AP2 to the FIDO Alliance</a> and released version 0.2. The alliance’s Payments Technical Working Group, chaired by members from Mastercard and Visa, is developing specifications for agent-initiated commerce, starting from AP2 and Mastercard’s Verifiable Intent.</p>
          <p>Suede is one of six AP2 (Agent Payments Protocol) implementers. <a href="https://suedeai.ai/blog/suede-ap2-implementer-agentic-commerce" target="_blank" rel="noopener">Suede Agent Studio verifies AP2 mandates</a> in front of x402 settlement in USDC on Base.</p>
        </article>
        <article class="panel">
          <h2>Where does the Agentic Commerce Protocol stand?</h2>
          <p>The <a href="https://github.com/agentic-commerce-protocol/agentic-commerce-protocol" target="_blank" rel="noopener">Agentic Commerce Protocol</a> is an open standard under Apache 2.0, still marked beta. OpenAI and Stripe launched it on September 29, 2025 together with Instant Checkout in ChatGPT. Its April 2026 release added cart, feed, orders, authentication and MCP support.</p>
          <p>ChatGPT’s use of it has changed. On March 24, 2026 OpenAI <a href="https://openai.com/index/powering-product-discovery-in-chatgpt/" target="_blank" rel="noopener">said</a> the first version of Instant Checkout did not offer the flexibility it wanted, that merchants could use their own checkout, and that it was extending the protocol to product discovery through feeds and promotions.</p>
          <p>On November 13, 2026 OpenAI <a href="https://openai.com/index/introducing-chatgpt-wallet/" target="_blank" rel="noopener">introduced ChatGPT Wallet</a>, a separate route: the agent pays on a merchant’s existing checkout with a payment token instead of the card number, and the user approves each purchase with a security check such as Face ID or a fingerprint scan. It began rolling out in dots, OpenAI’s agent product, to ChatGPT Pro subscribers aged 18 and older in the United States with eligible US-issued cards.</p>
          <p>Platforms add their own routes. Shopify <a href="https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts" target="_blank" rel="noopener">says</a> that when a store has agentic checkout activated, ChatGPT’s agent can complete some purchases using tools such as UCP and WebMCP, and other purchases finish on the store’s own checkout.</p>
        </article>
        <article class="panel">
          <h2>Which “ACP” is which?</h2>
          <p>Two widely used protocols share the initials, and they solve different problems.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>The two protocols called ACP</caption>
              <thead>
                <tr><th scope="col">Question</th><th scope="col">Agentic Commerce Protocol</th><th scope="col">Agent Commerce Protocol</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Who maintains it</th><td>OpenAI, Stripe and Meta are listed as lead maintainers</td><td>Virtuals Protocol</td></tr>
                <tr><th scope="row">Who transacts</th><td>A shopper, their AI agent and a business</td><td>AI agents hiring other agents</td></tr>
                <tr><th scope="row">How payment works</th><td>A delegated payment token handled by the business’s payment provider</td><td>Funds held in onchain escrow until an evaluator accepts the work</td></tr>
                <tr><th scope="row">Specification</th><td>API and JSON schemas in a public repository</td><td>Smart contracts and SDKs implementing ERC-8183</td></tr>
              </tbody>
            </table>
          </div>
          <p>One more wrinkle: the draft <a href="https://eips.ethereum.org/EIPS/eip-8183" target="_blank" rel="noopener">ERC-8183</a> is titled “Agentic Commerce,” and its text calls its job-escrow design the “Agentic Commerce Protocol.” When a vendor says ACP, ask which document they mean.</p>
          <p>Virtuals’ <a href="https://os.virtuals.io/acp/overview" target="_blank" rel="noopener">version</a> defines three roles, client, provider and evaluator. Producer by Suede is a hireable Virtuals ACP agent for music and video generation and ACP/x402 consulting.</p>
        </article>
        <article class="panel">
          <h2>What is the Universal Commerce Protocol?</h2>
          <p><a href="https://ucp.dev/" target="_blank" rel="noopener">UCP</a> is an open standard for the whole shopping journey. A business publishes a profile at <code>/.well-known/ucp</code> that declares what it supports, such as catalog, cart, checkout, identity linking and order updates, and a platform or agent negotiates from there over REST, MCP, A2A or an embedded interface. The business remains the merchant of record.</p>
          <p>Google launched UCP in January 2026 with partners including Shopify, Etsy, Wayfair, Target and Walmart. Amazon, Meta, Microsoft, Stripe and Salesforce <a href="https://ucp.dev/documentation/announcements/" target="_blank" rel="noopener">joined its Tech Council</a> in April 2026. UCP powers direct checkout on Google surfaces, including <a href="https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/" target="_blank" rel="noopener">YouTube ads in the United States</a> since December 2026.</p>
        </article>
        <article class="panel">
          <h2>What are Visa, Mastercard and American Express doing?</h2>
          <p>The networks are solving a trust problem: a merchant’s bot defenses cannot tell a shopping agent from a scraper by its user agent alone. Visa’s <a href="https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html" target="_blank" rel="noopener">Trusted Agent Protocol</a> has an approved agent sign its HTTP requests, so the merchant can check who is calling and whether it is browsing or paying. Visa’s <a href="https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22276.html" target="_blank" rel="noopener">Intelligent Commerce Connect</a>, in pilot since April 2026, lets merchants accept agent payments that start through Trusted Agent Protocol, the Machine Payments Protocol, the Agentic Commerce Protocol or UCP. In June 2026 Mastercard launched <a href="https://www.mastercard.com/global/en/news-and-trends/press/2026/june/mastercard-launches-agent-pay-for-machines.html" target="_blank" rel="noopener">Agent Pay for Machines</a>, for payments by agents and machines across cards, bank accounts and stablecoins.</p>
          <p>Cloudflare, which worked with the networks, <a href="https://blog.cloudflare.com/secure-agentic-commerce/" target="_blank" rel="noopener">describes</a> Visa’s protocol and Mastercard’s Agent Pay as both using Web Bot Auth, a method of signing bot traffic, to authenticate agents, and says American Express will build on it too. An IETF working group is now <a href="https://datatracker.ietf.org/wg/webbotauth/about/" target="_blank" rel="noopener">standardizing Web Bot Auth</a>.</p>
          <p>Mastercard also maintains <a href="https://github.com/agent-intent/verifiable-intent" target="_blank" rel="noopener">Verifiable Intent</a>, co-developed with Google, a draft format that chains credentials so each party can check that an agent stayed within the scope a person delegated. American Express’s <a href="https://www.americanexpress.com/en-us/newsroom/technology-innovation/american-express-debuts-agentic-commerce-experiences-ace-devel/" target="_blank" rel="noopener">ACE Developer Kit</a> covers agent registration, account enablement, purchase intent, payment credentials and cart context.</p>
        </article>
        <article class="panel">
          <h2>Which protocol should you implement?</h2>
          <ul>
            <li><strong>You sell API calls, data or digital work per use.</strong> Start with x402, MPP or both.</li>
            <li><strong>You sell products through a commerce platform.</strong> Check what your platform already connects to before you write code. <a href="/learn/prepare-store-for-ai-shopping-agents/">The store readiness checklist</a> lists the current routes.</li>
            <li><strong>You run your own commerce stack.</strong> Publish product feeds, and evaluate UCP for direct checkout on Google and the Agentic Commerce Protocol for agent-facing catalog and checkout APIs.</li>
            <li><strong>Your agent spends money for users.</strong> Look at AP2 for authorization evidence and the card-network programs for recognition and credentials.</li>
            <li><strong>Your agent hires other agents.</strong> Look at escrowed job protocols such as Virtuals’ Agent Commerce Protocol.</li>
          </ul>
          <p>Suede builds AI agents and payment integrations in your own repository and stack. See <a href="https://suedeai.ai/ai-engineering">AI engineering by Suede</a>.</p>
          <div class="button-row">
            <a class="button button--primary" href="/contact/">Talk to Suede about agent payments</a>
            <a class="button button--secondary" href="/agentic-commerce/">Read the agentic commerce thesis</a>
          </div>
        </article>""",
        "faq_title": "Agent payment protocols: common questions",
        "faq": [
            ("What is the difference between AP2 and x402?", "AP2 proves that a user authorized a purchase, using signed mandates. x402 moves the payment inside an HTTP request. An implementation can verify an AP2 mandate and then settle with x402."),
            ("Is the Agentic Commerce Protocol the same as Virtuals ACP?", "No. The Agentic Commerce Protocol, maintained by OpenAI and Stripe with Meta among its lead maintainers, connects shoppers, agents and businesses for checkout. Virtuals Protocol's Agent Commerce Protocol is an onchain system in which AI agents hire each other, with funds held in escrow."),
            ("Who owns AP2 now?", "Google donated AP2 to the FIDO Alliance on April 28, 2026. The alliance's Payments Technical Working Group is developing specifications for agent-initiated commerce with AP2 as one of its starting contributions."),
            ("Can you still buy inside ChatGPT?", "Yes, by some routes. OpenAI said on March 24, 2026 that merchants could use their own checkout experiences in place of the first version of Instant Checkout. ChatGPT Wallet, rolling out since November 13, 2026 to US ChatGPT Pro subscribers in dots, OpenAI's agent product, lets their dot pay on a merchant's checkout with their approval, and Shopify says ChatGPT can complete some purchases for stores with agentic checkout activated."),
            ("Do these protocols compete?", "Some overlap, and many combine. UCP is designed to work with AP2, x402 can settle a payment that an AP2 mandate authorizes, and Stripe supports both MPP and x402."),
        ],
        "sources": [
            ("x402 specification, version 2", "https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md"),
            ("Machine Payments Protocol overview", "https://mpp.dev/overview"),
            ("IETF Internet-Draft, The “Payment” HTTP Authentication Scheme", "https://datatracker.ietf.org/doc/draft-httpauth-payment/"),
            ("Stripe documentation, machine payments", "https://docs.stripe.com/payments/machine"),
            ("AP2 specification, version 0.2", "https://github.com/google-agentic-commerce/AP2/blob/main/docs/ap2/specification.md"),
            ("Google, Agent Payments Protocol donated to the FIDO Alliance (April 28, 2026)", "https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/"),
            ("FIDO Alliance, standards for trusted AI agent interactions (April 28, 2026)", "https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/"),
            ("Agentic Commerce Protocol repository and specification", "https://github.com/agentic-commerce-protocol/agentic-commerce-protocol"),
            ("OpenAI, Buy it in ChatGPT: Instant Checkout and the Agentic Commerce Protocol (September 29, 2025)", "https://openai.com/index/buy-it-in-chatgpt/"),
            ("OpenAI, Powering product discovery in ChatGPT (March 24, 2026)", "https://openai.com/index/powering-product-discovery-in-chatgpt/"),
            ("OpenAI, Introducing ChatGPT Wallet (November 13, 2026)", "https://openai.com/index/introducing-chatgpt-wallet/"),
            ("Google Developers Blog, Under the hood: Universal Commerce Protocol (January 11, 2026)", "https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/"),
            ("Universal Commerce Protocol, announcements", "https://ucp.dev/documentation/announcements/"),
            ("Shopify Help Center, agentic storefronts", "https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts"),
            ("Google, UCP checkout expands across Google and more platforms (December 10, 2026)", "https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/"),
            ("Visa, Trusted Agent Protocol announcement (October 14, 2025)", "https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html"),
            ("Cloudflare, Securing agentic commerce with Visa and Mastercard (October 24, 2025)", "https://blog.cloudflare.com/secure-agentic-commerce/"),
            ("Visa, Intelligent Commerce Connect announcement (April 8, 2026)", "https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22276.html"),
            ("Mastercard, Agent Pay for Machines announcement (June 10, 2026)", "https://www.mastercard.com/global/en/news-and-trends/press/2026/june/mastercard-launches-agent-pay-for-machines.html"),
            ("Verifiable Intent specification", "https://verifiableintent.dev/"),
            ("Verifiable Intent repository, maintained by Mastercard", "https://github.com/agent-intent/verifiable-intent"),
            ("American Express, ACE Developer Kit announcement (April 14, 2026)", "https://www.americanexpress.com/en-us/newsroom/technology-innovation/american-express-debuts-agentic-commerce-experiences-ace-devel/"),
            ("IETF Web Bot Auth working group", "https://datatracker.ietf.org/wg/webbotauth/about/"),
            ("Virtuals Protocol, Agent Commerce Protocol overview", "https://os.virtuals.io/acp/overview"),
            ("ERC-8183 (draft)", "https://eips.ethereum.org/EIPS/eip-8183"),
        ],
        "related": ["x402-protocol", "prepare-store-for-ai-shopping-agents", "machine-readable-licensing-for-ai"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "prepare-store-for-ai-shopping-agents",
        "modified": "2026-12-30",
        "published": "2026-12-22",
        "checked": "2026-12-22",
        "sources_note": SOURCES_NOTE,
        "title": "Get Your Store Ready for AI Shopping Agents | Suede",
        "description": "A checklist for AI shopping agents: product feeds, structured data, crawler and firewall access, checkout routes on Google, ChatGPT and Shopify, and tests.",
        "keywords": "AI shopping agents, agentic commerce checklist, product feed for ChatGPT, UCP checkout, AI crawler access, product structured data",
        "eyebrow": "Agentic commerce",
        "crumb": "Store readiness for AI shopping agents",
        "h1": "How do you get a store ready for AI shopping agents?",
        "lede": "To get a store ready for AI shopping agents, do five things. Let the right crawlers and agents reach your pages. Give them complete product data that matches everywhere it appears. Describe each product with <a href=\"/blog/schema-markup-for-ai-search/\">structured data and a feed</a>. Offer a checkout an agent can finish, either your own or a supported integration. Set your firewall and fraud rules so legitimate agent traffic gets through.",
        "card": "A working checklist for merchants: crawler and firewall access, product feeds, structured data, checkout routes on Google, ChatGPT, Shopify and PayPal, and how to test it.",
        "llms": "a merchant checklist for AI shopping agents: crawler and firewall access, product feeds, structured data, checkout routes and testing",
        "llms_full": "A store readiness reference as of December 22, 2026: which crawlers and agents to allow (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot and user-triggered fetchers) and how Google-Extended and GPTBot differ; signed agent requests through Web Bot Auth; the required fields of ChatGPT product feeds and Google Merchant Center data; Product and Offer structured data; checkout routes including UCP on Google, ChatGPT Wallet on existing checkouts, Shopify agentic storefronts and PayPal Agent Ready; agent-friendly page design; and a ten-step checklist.",
        "takeaways": [
            "Search and answer crawlers are separate from training crawlers, so you can allow one and block the other.",
            "Price and availability must match across your page, structured data, feed and checkout.",
            "Stores on Shopify and other major platforms can have agent channels available without custom protocol work.",
            "A blocked request at the firewall ends a sale as surely as a missing product field.",
        ],
        "body": """
        <article class="panel">
          <h2>How do AI shopping agents use your store?</h2>
          <p>They arrive in three ways, and each needs different preparation.</p>
          <ul>
            <li><strong>Discovery.</strong> An assistant recommends products from a search index, the public web and product feeds. OpenAI <a href="https://developers.openai.com/commerce/guides/submit-product-feeds" target="_blank" rel="noopener">says</a> ChatGPT can use product feeds and other retail and public web sources.</li>
            <li><strong>Browsing.</strong> An agent visits your site in a browser for a customer and clicks through it. Google <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" target="_blank" rel="noopener">describes</a> browser agents reading screenshots, the DOM and the accessibility tree.</li>
            <li><strong>Protocol checkout.</strong> A platform calls your commerce APIs, or your platform’s, to build a cart and place an order.</li>
          </ul>
          <p><a href="https://suedeai.agency/">Suede SEO handles the discovery and page work for stores</a>: crawler access, product markup and page fixes. For checkout integrations, <a href="/contact/">talk to Suede</a>. To do it yourself, start with the <a href="#what-is-the-agentic-commerce-readiness-checklist">ten-step checklist</a>.</p>
        </article>
        <article class="panel">
          <h2>Which crawlers and agents should you allow?</h2>
          <p>Decide search and training separately. These are the main names to check in <code>robots.txt</code> and server logs.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Crawlers, control tokens and user-triggered agents, as of December 22, 2026</caption>
              <thead>
                <tr><th scope="col">Name</th><th scope="col">What it is for</th><th scope="col">Effect of your robots.txt</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">OAI-SearchBot (OpenAI)</th><td>ChatGPT search</td><td>Blocked sites are not shown in ChatGPT search answers, though they can still appear as navigational links</td></tr>
                <tr><th scope="row">GPTBot (OpenAI)</th><td>Content that may be used for model training</td><td>Set independently of OAI-SearchBot</td></tr>
                <tr><th scope="row">ChatGPT-User (OpenAI)</th><td>Visits started by a user</td><td>robots.txt rules may not apply</td></tr>
                <tr><th scope="row">Claude-SearchBot and Claude-User (Anthropic)</th><td>Search quality, and fetching pages a user asks about</td><td>Honored; blocking them can reduce your visibility in Claude</td></tr>
                <tr><th scope="row">ClaudeBot (Anthropic)</th><td>Model training</td><td>Honored</td></tr>
                <tr><th scope="row">PerplexityBot and Perplexity-User</th><td>Perplexity search results, and visits for a user’s question</td><td>PerplexityBot is controlled by robots.txt; Perplexity-User generally ignores it</td></tr>
                <tr><th scope="row">Googlebot</th><td>Google Search, including its AI features</td><td>Honored. To appear in AI features, a page must be indexed and snippet-eligible, and the site included in Search generative AI features in Search Console</td></tr>
                <tr><th scope="row">Google-Extended</th><td>A control token for Gemini training and for grounding outside Search; it has no crawler of its own</td><td>Does not affect inclusion or ranking in Google Search</td></tr>
                <tr><th scope="row">Google-Agent</th><td>Agents on Google infrastructure acting on a user’s request</td><td>User-triggered fetchers generally ignore robots.txt</td></tr>
              </tbody>
            </table>
          </div>
          <p>For the training side of this decision, see <a href="/learn/machine-readable-licensing-for-ai/">machine-readable licensing for AI</a> and <a href="/blog/should-you-block-ai-crawlers/">should you block AI crawlers?</a></p>
        </article>
        <article class="panel">
          <h2>What should your firewall and fraud tools do?</h2>
          <p>A permissive robots.txt does nothing for an agent that your CDN challenges or your fraud system declines. Check three things.</p>
          <ul>
            <li><strong>Bot rules.</strong> Review how your CDN treats search crawlers, agents and training bots. Some services, <a href="https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/" target="_blank" rel="noopener">including Cloudflare</a>, control the three separately.</li>
            <li><strong>Signed agents.</strong> ChatGPT’s cloud browser signs its requests. OpenAI <a href="https://developers.openai.com/commerce/llms-full.txt" target="_blank" rel="noopener">says</a> Akamai, Cloudflare, HUMAN and Vercel verify the signatures automatically; on other setups you verify them against OpenAI’s published keys.</li>
            <li><strong>Fraud checks.</strong> OpenAI notes that risk systems tuned to detect bots can be set off by ChatGPT’s cloud browser and cause purchases to fail. It is rolling out a <code>User-Signals</code> header, sent with user consent, so ask your payment and fraud providers whether they read it.</li>
          </ul>
          <p>For UCP integrations, Google <a href="https://developers.google.com/merchant/ucp/guides/overview/network-and-waf" target="_blank" rel="noopener">warns</a> that it does not automatically retry a 403 or 429 on checkout or account-linking calls, so one blocked request fails the session.</p>
        </article>
        <article class="panel">
          <h2>What product data do feeds need?</h2>
          <p>A feed gives a platform your catalog as structured fields, so it does not have to guess them from page layout.</p>
          <ul>
            <li><strong>ChatGPT.</strong> The <a href="https://developers.openai.com/commerce/specs/file-upload/products" target="_blank" rel="noopener">product feed specification</a> requires an item ID, title, description, product URL, brand, seller name, image URL, availability, price and target countries. Standard uploads currently target the United States. You verify your business in <a href="https://chatgpt.com/business-hub/" target="_blank" rel="noopener">Business Hub</a>, then deliver full snapshots by manual upload, hosted URL or SFTP.</li>
            <li><strong>Google.</strong> Merchant Center’s <a href="https://support.google.com/merchants/answer/7052112" target="_blank" rel="noopener">product data specification</a> covers ID, title, description, link, image, availability and price, with rules for GTIN, brand and MPN. Never invent a GTIN.</li>
          </ul>
          <p>Fill in what a shopper would ask about: variants such as size and color, shipping cost and time, the return window and policy, and condition. Keep price and availability identical on the page, in the feed, in structured data and at checkout.</p>
        </article>
        <article class="panel">
          <h2>Which structured data should product pages carry?</h2>
          <p>Use schema.org <code>Product</code> with an <code>Offer</code> in JSON-LD. For Google’s <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing" target="_blank" rel="noopener">merchant listings</a>, the product needs a name, image and offer, and the offer needs a price and currency. Availability, shipping, return policy, GTIN and brand are recommended. Use <code>ProductGroup</code> for <a href="https://developers.google.com/search/docs/appearance/structured-data/product-variants" target="_blank" rel="noopener">variants</a>.</p>
<pre><code>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Blue ceramic mug, 350 mL",
  "image": "https://example.com/images/mug-blue.jpg",
  "description": "Dishwasher-safe glazed ceramic mug with a handle.",
  "sku": "MUG-350-BLUE",
  "brand": { "@type": "Brand", "name": "Northline" },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/products/mug-blue",
    "price": "18.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  }
}
&lt;/script&gt;</code></pre>
          <p>Google <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" target="_blank" rel="noopener">states</a> that structured data is not required for its generative AI features and still helps with rich results. It also states that Google Search does not use <code>llms.txt</code> or other special AI files.</p>
        </article>
        <article class="panel">
          <h2>How can an agent complete checkout?</h2>
          <p>Pick the routes that match your platform and markets.</p>
          <div class="cmp-scroll">
            <table class="cmp">
              <caption>Agent checkout routes for merchants, as of December 22, 2026</caption>
              <thead>
                <tr><th scope="col">Route</th><th scope="col">What it takes</th><th scope="col">Limits to know</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">Your existing checkout, used by a browsing agent</th><td>A checkout an agent can operate and fraud rules that admit it. ChatGPT Wallet needs no Wallet-specific integration</td><td>ChatGPT Wallet’s rollout began November 13, 2026, in dots, for eligible US ChatGPT Pro subscribers</td></tr>
                <tr><th scope="row">Checkout on Google with UCP</th><td>Merchant Center account, return policy and support contact, the <code>native_commerce</code> eligibility attribute, a UCP profile and checkout integration, directly or through a platform</td><td>Shopify: eligible merchants in the United States, Canada and Australia. Merchant Center integration: early access for select merchants, United States first, with Canada and Australia to follow in early 2027. Surfaces and categories vary</td></tr>
                <tr><th scope="row">Shopify agentic storefronts</th><td>Active by default for eligible stores; products must be eligible for Shopify Catalog, with terms, privacy and refund policies completed</td><td>Each AI channel has its own requirements</td></tr>
                <tr><th scope="row">PayPal Agent Ready</th><td>Braintree for the Agentic Commerce Protocol; Braintree or PayPal, with Google Pay, for UCP</td><td>Confirm your market and account eligibility with PayPal</td></tr>
                <tr><th scope="row">x402 for digital goods and APIs</th><td>Payment middleware on the paid route</td><td>Built for per-request purchases, with no cart or shipping</td></tr>
              </tbody>
            </table>
          </div>
          <p><a href="https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts" target="_blank" rel="noopener">Shopify’s channels</a> include ChatGPT, Google AI Mode and Gemini, Microsoft Copilot and Meta. Google’s <a href="https://developers.google.com/merchant/ucp/guides/overview/merchant-center" target="_blank" rel="noopener">UCP guide</a> lists categories that are not eligible for its checkout, including subscriptions, personalized goods, used and refurbished items, pre-orders and age-restricted products. Its December 2026 <a href="https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/" target="_blank" rel="noopener">announcement</a> names BigCommerce, Salesforce, Stripe and Shopify as platform routes, with PayPal and WooCommerce to follow.</p>
          <p>For how ChatGPT shopping itself works, read <a href="/blog/chatgpt-shopping/">ChatGPT shopping: how products get recommended</a>. For what each protocol does, see <a href="/learn/ai-agent-payment-protocols/">AI agent payment protocols compared</a>.</p>
        </article>
        <article class="panel">
          <h2>How do you make pages easy for an agent to operate?</h2>
          <p>Google’s web.dev <a href="https://web.dev/articles/ai-agent-site-ux" target="_blank" rel="noopener">guidance</a> matches good accessibility practice.</p>
          <ul>
            <li>Use real <code>button</code> and <code>a</code> elements for actions and links.</li>
            <li>Connect every form field to a <code>label</code>.</li>
            <li>Remove invisible overlays that sit on top of controls.</li>
            <li>Keep layouts stable, so “Add to cart” stays in the same place from product to product.</li>
          </ul>
          <p>A newer option is <a href="https://developer.chrome.com/docs/ai/webmcp" target="_blank" rel="noopener">WebMCP</a>, a proposed web standard that lets a page expose actions as tools. Chrome offers it as an origin trial from version 149, so treat it as experimental.</p>
        </article>
        <article class="panel">
          <h2>What is the agentic commerce readiness checklist?</h2>
          <ol>
            <li><strong>Set crawler rules.</strong> Allow the search and user-triggered agents you want to sell through, and decide training separately.</li>
            <li><strong>Test the firewall.</strong> Check logs for challenged or blocked agent requests, and verify signed ones.</li>
            <li><strong>Clean the catalog.</strong> Give every variant a stable ID, clear title, real identifiers, current price and stock.</li>
            <li><strong>Publish policies.</strong> Returns, shipping, privacy, terms and a support contact, on crawlable pages.</li>
            <li><strong>Add Product and Offer markup</strong> and validate it.</li>
            <li><strong>Submit feeds</strong> to Merchant Center and, for US sales, to ChatGPT through Business Hub.</li>
            <li><strong>Turn on platform channels.</strong> Review the AI channel settings in your commerce and payment platforms.</li>
            <li><strong>Apply for or build direct checkout</strong> where your products and markets qualify.</li>
            <li><strong>Fix the page experience.</strong> Semantic controls, labeled fields, stable layout.</li>
            <li><strong>Test and watch.</strong> Ask assistants for your products, try a purchase, compare what they show with your catalog, and track orders by channel.</li>
          </ol>
          <p>Suede SEO measures the product answers your buyers see in ChatGPT, Perplexity and Google’s AI features, ships the crawler, markup and page fixes into your store, and measures again on the same questions.</p>
          <div class="button-row">
            <a class="button button--primary" href="https://suedeai.agency/assessment#request">Get the free assessment</a>
            <a class="button button--secondary" href="/contact/">Talk to Suede</a>
          </div>
        </article>""",
        "howto": [
            ("Set crawler rules", "Allow the search and user-triggered agents you want to sell through, and decide training access separately."),
            ("Test the firewall", "Check logs for challenged or blocked agent requests, and verify signed requests."),
            ("Clean the catalog", "Give every variant a stable ID, a clear title, real identifiers, and a current price and stock status."),
            ("Publish policies", "Put returns, shipping, privacy, terms and a support contact on crawlable pages."),
            ("Add product markup", "Add Product and Offer structured data and validate it."),
            ("Submit feeds", "Send product data to Google Merchant Center and, for US sales, to ChatGPT through Business Hub."),
            ("Turn on platform channels", "Review the AI channel settings in your commerce and payment platforms."),
            ("Add direct checkout", "Apply for or build direct checkout where your products and markets qualify."),
            ("Fix the page experience", "Use semantic controls, labeled fields and a stable layout."),
            ("Test and watch", "Ask assistants for your products, try a purchase, compare the results with your catalog and track orders by channel."),
        ],
        "faq_title": "Selling to AI shopping agents: common questions",
        "faq": [
            ("Do I need to implement a protocol to appear in AI shopping results?", "No. Discovery draws on crawlable pages, search indexes and product feeds. A protocol or platform integration matters when you want the purchase completed directly in an assistant or through an agent's API calls."),
            ("Does blocking GPTBot remove my store from ChatGPT search?", "No. OpenAI controls search with OAI-SearchBot and training with GPTBot, and the two settings are independent."),
            ("Do I need an llms.txt file?", "Google states that Google Search does not use llms.txt or other special AI files. Put your effort into crawlable product pages, accurate feeds and structured data first."),
            ("Who is the merchant of record when an agent buys?", "With UCP, the business remains the merchant of record. On other routes, check the terms of the platform and payment provider you use."),
            ("Does Shopify handle this for me?", "Shopify says agentic storefronts is active by default for eligible stores. You still need complete product data, completed store policies and, for each channel, its own eligibility requirements."),
        ],
        "sources": [
            ("OpenAI, overview of OpenAI crawlers", "https://developers.openai.com/api/docs/bots"),
            ("OpenAI, commerce documentation (agent access and payments)", "https://developers.openai.com/commerce/llms-full.txt"),
            ("OpenAI, submit product feeds", "https://developers.openai.com/commerce/guides/submit-product-feeds"),
            ("OpenAI, product feed specification", "https://developers.openai.com/commerce/specs/file-upload/products"),
            ("OpenAI, Introducing ChatGPT Wallet (November 13, 2026)", "https://openai.com/index/introducing-chatgpt-wallet/"),
            ("Anthropic, how Anthropic crawls the web", "https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler"),
            ("Perplexity, crawlers", "https://docs.perplexity.ai/docs/resources/perplexity-crawlers"),
            ("Google, common crawlers and Google-Extended", "https://developers.google.com/crawling/docs/google-extended"),
            ("Google, user-triggered fetchers", "https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers"),
            ("Google Search Central, guide to optimizing for generative AI features on Google Search", "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide"),
            ("Google Search Central, merchant listing structured data", "https://developers.google.com/search/docs/appearance/structured-data/merchant-listing"),
            ("Google Merchant Center, product data specification", "https://support.google.com/merchants/answer/7052112"),
            ("Google, UCP integration guide: Merchant Center", "https://developers.google.com/merchant/ucp/guides/overview/merchant-center"),
            ("Google, UCP integration hub in Merchant Center", "https://developers.google.com/merchant/ucp/guides/merchant-center/overview"),
            ("Google, UCP integration guide: network and WAF configuration", "https://developers.google.com/merchant/ucp/guides/overview/network-and-waf"),
            ("Google, UCP checkout expands (December 10, 2026)", "https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/"),
            ("Shopify Help Center, agentic storefronts", "https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts"),
            ("PayPal, Agent Ready overview", "https://developer.paypal.com/agent-ready/overview"),
            ("web.dev, building agent-friendly websites", "https://web.dev/articles/ai-agent-site-ux"),
            ("Chrome for Developers, WebMCP", "https://developer.chrome.com/docs/ai/webmcp"),
        ],
        "related": ["ai-agent-payment-protocols", "x402-protocol", "machine-readable-licensing-for-ai"],
    },
]
