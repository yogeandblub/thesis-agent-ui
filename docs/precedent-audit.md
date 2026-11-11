# Precedent audit: how Robinhood differentiates its own products

Status: **draft, public research done (2026-11-04).** In-app capture and the final rules are still
open. The plan is in `sub-brand-method.md` §4. The presentation version is on the Figma page
**Precedent audit** (`403:2`, file `3hxTnvbUjczlAeyimq2tGt`): 20 slides at 1920×1080, ready to copy
into a deck.

Evidence tags: **P** public source · **C** needs in-app capture · **~** partial or secondary, verify ·
**O** owner writes.

---

## Parent baseline (2024 identity, Porto Rocha)

- **Color:** black, white and mature neutrals, with "purposeful pops of Robin Neon", an electric
  yellow green. P
- **Type:** Robinhood Phonic (Schick Toikka) for text. Martina Plantijn (Klim) as the headline serif. P
- **Imagery:** technical illustration based on financial graphs, and photography of single subjects. P
- **Tone:** "less is more"; "serious investors for generations to come". P
- **2020 predecessor:** Capsule Sans, Nib, and illustrations of futuristic cities. P

## Products

| Dimension | Gold | Gold Card | Legend | Banking | Cortex | Agents | Bitstamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Architecture | "Robinhood Gold", nav "Gold"; own "g" mark; Robinhood Gold, LLC (P) | "Robinhood Gold Card", own lockup; Robinhood Credit, Inc. (P) | "Robinhood Legend", free (P) | "Robinhood Banking"; Robinhood Money, LLC (P) | "Robinhood Cortex", then "Cortex"; plain feature names (P) | "Robinhood Agents"; "Agent Apps" naming inconsistent; partner apps "[App] by [Partner]"; Robinhood Labs, LLC (P) | "Bitstamp by Robinhood", endorsed (~) |
| Color | Gold; campaign uses mid-tone gold with purple and pink highlights (~) | C | C (dark theme?) | C | C | C | Keeps its own green (~) |
| Typography | No named face (C) | C | C | C | C | C | C |
| Imagery & motion | Inflated 3D numbers; "inflate then settle" motion (P) | Steel, 17 g; product renders (P) | Metal candlesticks render; wave and dot pattern (~) | Lifestyle photography (~) | Icon next to Search (C) | Nothing public (C) | C |
| Tone | "Make your money do the MOST" (P) | "3% cash back across the board" (P) | "Powerful, agile trading" (P) | "ultra-wealthy"; rate-led (P) | "plain-language answers" (P) | "hedge funds in every trader's pocket" (P) | ~ |
| UI | C | Separate Credit Card app (P) | Widget grid, 8 charts, multi-monitor (P) | Credit Card app becomes the banking app (C) | Chat sheet, stock detail entry (~) | Name, model, strategy, limits; dedicated account (P) | Own exchange UI (P) |
| Where it lives | Main app (P) | Physical card + separate app (P) | Desktop; charts reached mobile Jun 2025; agents inside Legend (P) | Separate app (P) | In-app, iOS (P) | In-app; Legend; Trading MCP (P) | Separate site and app (P) |
| Audience & goal | Existing customers; upsell (P) | Gold only; retain (P) | Active traders; acquire and retain (P) | Gold only; deposits (P) | Gold; upsell (P) | "Anyone"; 150K+ accounts reported (~) | Global and institutional crypto (P) |

## Draft patterns (observations, not rules)

1. **One naming pattern in-house.** Everything Robinhood builds is "Robinhood + noun". The "X by Y"
   form appears only for brands from outside: Bitstamp, and partner Agent Apps.
2. **Gold is the tier, not a family of brands.** Banking, Cortex and the Gold Card all require Gold.
3. **Divergence grows with distance from the core app.** Features get almost no identity, the
   membership gets color, a mark and motion, and a new surface or material gets new UI.
4. **Marketing diverges more than product.** To be checked against the captures.
5. **AI hasn't been branded yet.** Cortex and Agents ship inside the parent. Read this either as a
   gap the thesis fills or as a sign Robinhood wants AI to feel native. Address both readings.
6. **Separation is legal, not visual.** Each product has its own entity, but the brand doesn't
   reflect that.

**For open decision #3:** Robinhood's own products favor the sub-brand form. The endorsed form has
only been used for a brand that already had its own reputation (Bitstamp). Choosing "Little John,
by Robinhood" would make it the first endorsed brand Robinhood created itself, so the thesis would
need to argue for that.

## Deep dive: brand vs legal entity (2026-11-04)

Prompted by the Robinhood Banking footer. Every product brand is provided by a different
subsidiary, and the disclosures say what that company is, and is not. Figma slides 12–13.

| Product brand | Entity | What the entity says it is | Who holds money or executes |
| --- | --- | --- | --- |
| Robinhood (investing) | Robinhood Financial LLC (RHF) + Robinhood Securities, LLC (RHS) | Broker-dealers, SIPC. "Not banks." | Robinhood itself (self-clearing) |
| Robinhood Gold | Robinhood Gold, LLC (RHG) | "A subscription offering premium services available for a fee" | None; it's the gate to the others |
| Robinhood Banking | Robinhood Money, LLC (RHY) | Licensed money transmitter; "a financial technology company, not a bank" | Coastal Community Bank, Member FDIC; insurance is pass-through, "if certain conditions have been met" |
| Robinhood Gold Card | Robinhood Credit, Inc. (RCT) | "Not a bank"; "not the lender" (Vermont notice) | Coastal issues it on Visa. Robinhood indemnifies Coastal for certain losses (10-K) |
| Robinhood Strategies | Robinhood Asset Management, LLC (RAM) | SEC-registered investment adviser | RHF/RHS |
| Robinhood Crypto | Robinhood Crypto, LLC (RHC) | Money transmitter (NYDFS); not FDIC or SIPC | RHC |
| Robinhood Social | Robinhood Tape, LLC (RHT) | Forum operator | n/a |
| **Robinhood Agents + Agent Apps** | **Robinhood Labs, LLC (RHL)** | "A technology company." Not a broker-dealer, investment adviser, FCM or money transmitter; doesn't hold funds or execute trades | RHF/RHS (RHC for crypto), in a dedicated agentic account |
| **Agentic Trading** (bring your own agent via MCP) | RHF + RHS | "Robinhood does not control, supervise, monitor, recommend, or audit these AI agents." | RHF/RHS |
| **Agentic Credit Card** | RCT, issued by Coastal | "Not a bank." Agent purchases within your settings "will be considered authorized by you" | Coastal Community Bank, Visa |

Also from the 10-K: Sutton Bank issues the Cash Card. The Chase-backed spending account is being
wound down. Robinhood withdrew a national bank charter application in 2019, and I found no newer filing.

**What it means for the sub-brand (draft observations):**

- **A. The firewall already exists, but it's legal.** Agents has its own company, Robinhood Labs.
  Scope doc §5.2's "reputational firewall" argument should be reframed: the legal firewall is
  already there, so argue for a *brand* firewall on top of it.
- **B. Legal separation doesn't protect reputation.** In the 2024 Synapse collapse, customers of
  app brands were locked out, and the apps took the blame, not the partner banks. The FDIC then
  proposed recordkeeping rules for pass-through accounts (Sept 2024; final status not verified).
  People read the brand, not the entity.
- **C. Risk sits with the user, in the fine print.** "You assume all risk for trades executed by AI
  agents." This is sub-question 4. The checklist now asks for any risk or liability screen
  during Agents onboarding.
- **D. Four agent products, no shared brand.** Agents, Agentic Trading, Agent Apps and the Agentic
  Credit Card are spread across three entities. A sub-brand could group them the way Gold groups
  the premium products.
- **E. The controls already share a vocabulary.** The card has "hard limits", "transaction
  approvals" and "revoke access". Agents has approvals, limits and a dedicated account. That is
  one component set waiting to happen.
- **F. Should the name follow the entity? (O)** Should "Little John" map to Robinhood Labs, so the
  brand boundary and the legal boundary match?

## Deep dive: the Agentic Trading disclosure (owner find, 2026-11-04)

From the footer of robinhood.com/agents. It describes **Agentic Trading**, where you connect your
own third-party agent, offered through RHF and RHS. It does not describe the in-app Agents product
(RHL). Read as a design brief, it lists the user's unaided supervision work. Figma slide 14.

| Disclosure line | What the sub-brand's system could answer (component from brief §10) |
| --- | --- |
| "difficult to monitor or stop in real time" | Stop is one step away and says stopping doesn't undo past trades (InterventionControls) |
| "Customers are responsible for reviewing account activity, monitoring positions" | Every action attributed to an agent, instruction and rule (ActivityFeed) |
| "ensuring the agent is operating as intended" | Show the agent's claim next to the policy verdict (ClaimVerdictIndicator, BoundaryAlert) |
| "Robinhood does not control, supervise, monitor, recommend, or audit these AI agents" | Limits and approvals are the only supervision, so keep them always visible (MandateSummary) |
| "it leaves Robinhood's security environment" | Show read scope and write scope separately, and where data goes (ScopeDisclosure) |
| "You assume all risk for orders placed by your AI agent" | Say who bears the loss at handover, not in the footer (LiabilityNotice) |

## Deep dive: the Robinhood family tree (2026-11-04)

Figma slide 15. **P** = Robinhood disclosures or the 10-K. **~** = deal coverage or memory; check
against the 10-K's Exhibit 21.

- **Regulated money & trading (P):** Robinhood Financial LLC (broker-dealer), Robinhood Securities,
  LLC (clearing), Robinhood Crypto, LLC, Robinhood Derivatives, LLC (FCM), Robinhood Money, LLC
  (Banking, Cash Card), Robinhood Asset Management, LLC (Strategies), Robinhood Ventures DE, LLC
  (Ventures Fund I).
- **Product & tech (P):** Robinhood Gold, LLC; Robinhood Credit, Inc. (Gold Card, Agentic Credit
  Card); Robinhood Labs, LLC (Agents, Agent Apps); Robinhood Tape, LLC (Social); Robinhood
  Non-Custodial Ltd. (Wallet, Cayman).
- **International (P):** Robinhood U.K. Ltd (FCA), Robinhood Europe, UAB (Lithuania, MiCA),
  Robinhood Singapore Pte. Ltd. (licence pending), Robinhood Management MENA, Bitstamp Ltd. and its
  regional entities. Older filings also list Nottinghood Technologies India and Sherwood
  Reinsurance (Hawaii).
- **Acquired, joint ventures, side brands (~):** Say Technologies (2021, shareholder Q&A), X1
  (2023, credit card, became the Gold Card), Pluto Capital (2024, AI research), TradePMR (closed Feb
  2025, custody for advisers), Bitstamp (closed Jun 2025), WonderFi (Canada: Bitbuy, Coinsquare;
  closed 1 Jun 2026), Rothera (joint venture with Susquehanna, bought 90% of
  MIAXdx in Jan 2026; prediction markets), Sherwood Media (Sherwood News).

**Observations:**
- Most acquired brands were absorbed (X1, Say). Only Bitstamp, which had its own reputation and
  licences, kept its name with "by Robinhood" added.
- Robinhood uses Robin Hood legend names for back-office and side companies: Sherwood Media,
  Sherwood Reinsurance, Nottinghood. "Little John" follows the same naming, so it reads as native
  to Robinhood, not invented.

## Deep dive: what the bought companies became (2026-11-04)

Figma slide 16. **Rule of thumb from the evidence:** Robinhood keeps a bought brand only when it
serves an audience Robinhood doesn't (advisers, institutions, global markets, media readers). When
the buyer is Robinhood's own retail customer, the brand is folded in.

| Company | What it was | What it became | Brand outcome |
| --- | --- | --- | --- |
| MarketSnacks (Mar 2019) | Markets newsletter and podcast; Robinhood's first acquisition | "Robinhood Snacks"; founders became managing editors. Now "Snacks" under Sherwood Media | Folded in, then spun out |
| Say Technologies (Aug 2021, $140M) | Shareholder Q&A and proxy-voting platform | In-app "Shareholder Q&A" (Jan 2022); runs Robinhood's own earnings Q&A; Say Technologies, LLC still exists | Engine ("powered by Say") |
| X1 (Jun 2023, $95M) | Income-based credit card startup | Relaunched as the Robinhood Gold Card (Mar 2024); X1 founders run the card business | Folded in |
| Pluto Capital (Jul 2024) | AI investment research built on LLMs | Founder to lead AI integration; a link to Cortex is likely but **unconfirmed** | Engine (unconfirmed) |
| Chartr (Dec 2023) | UK data-visualization newsletter | Stand-alone under Sherwood Media, branding intact | Kept |
| TradePMR (closed Feb 2025, $300M) | Custody and portfolio platform for independent advisers | Kept its name as a subsidiary at the announcement; current branding not verified | Kept (B2B) |
| Bitstamp (closed Jun 2025, $200M) | Global crypto exchange | "Bitstamp by Robinhood" | Endorsed |
| WonderFi (closed 1 Jun 2026, C$250M) | Owner of Bitbuy and Coinsquare, long-standing Canadian crypto brands | "Will become part of the Robinhood brand"; users moving to the Robinhood app | Folded in |
| MIAXdx, formerly LedgerX (Jan 2026) | CFTC-licensed exchange | Rothera Exchange (joint venture with Susquehanna); prediction markets | Renamed infrastructure |

**For Little John:** the agent product is sold to Robinhood's own retail customers, so Robinhood's
acquisition pattern points to the Robinhood name. The endorsed form has to rest on the audience
being genuinely new (Apprentice, Operator), not on the product being new. The Snacks case is the
counter-precedent: Robinhood moved its news brand out from under its own name when it needed
distance to be credible.

## Deep dive: why a satellite company is in Robinhood Agents (2026-11-04)

Figma slide 17. SkyFi doesn't *use* Robinhood Agents; it **sells to them**. "Satellite Intelligence
by SkyFi" is an Agent App: a $10/month data feed (coming soon at announcement, 30 Sept 2026)
served over MCP. The chain: BlackSky satellites → SkyFi observations → Agent Apps marketplace (run
by Robinhood Labs, which bills you) → your Robinhood-hosted agent → RHF/RHS execute any order.

- **Why satellite data:** hedge funds buy "alternative data", such as parking-lot car counts, to
  estimate results before companies report. SkyFi watches sites tied to Robinhood's most-traded
  tickers (factory yards, fulfillment hubs, data center construction, theme park lots). This is
  "the power of hedge funds in every trader's pocket", taken literally.
- **The marketplace:** Nasdaq, Unusual Whales ($30), SpotGamma, Quiver Quantitative, Token Terminal,
  Wendy, Visual Crossing, Narravance; Carbon Arc and Fiscal.ai coming soon (~). Only Robinhood-hosted
  agents can use them.
- **For the brand:** apps are named "[App] by [Partner]", so the endorsed form already lives
  inside Robinhood's agent ecosystem, used for outside suppliers. Each app is another party to
  trust: Robinhood "doesn't verify the accuracy of app data". The supervision UI should show which
  data source led to which trade.

## In-app capture checklist (owner, about 15 minutes)

Screens only: don't fund, place, approve or cancel anything (brief §11.4). Save to
`design-references/precedents/<product>/<product>-<nn>-<screen>.png`. Use light mode unless stated.

- **Agents:** entry point from Home · naming the agent · picking a model · strategy and limits ·
  agentic account home · activity or a proposed trade · any risk or liability screen · a screen recording of onboarding
- **Gold:** Gold hub · a gold accent in the main app · upgrade sheet · the hub in dark mode
- **Cortex:** icon next to Search · a chat answer including the streaming state · Digest on a stock page
- **Banking / Gold Card / Legend / Bitstamp:** Banking landing or waitlist · card art · Legend default
  layout · Legend theme setting · Agentic Credit Card setup and limits · bitstamp.net logo lockup

## Robinhood's own rules for divergence (O)

_To be written by the owner after reading this draft: mandatories, freedoms, and the architecture
call._

## Sources (accessed 2026-11-04)

- [Robinhood Newsroom: A new visual identity (2024-10-10)](https://robinhood.com/newsroom/a-new-visual-identity/)
- [Robinhood Newsroom: A visual identity that better reflects our vision (2020-08-05)](https://robinhood.com/newsroom/a-visual-identity-that-better-reflects-our-vision/)
- [PORTO ROCHA: Robinhood](https://www.portorocha.com/robinhood)
- [Robinhood Newsroom: The making of Robinhood's Gold campaign (2024-02-20)](https://robinhood.com/newsroom/the-making-of-robinhoods-gold-campaign/)
- [Robinhood Newsroom: Introducing Strategies, Banking and Cortex (2025-03-27)](https://robinhood.com/newsroom/introducing-strategies-banking-and-cortex)
- [Robinhood Newsroom: HOOD Summit 2026 (2026-09-29)](https://robinhood.com/newsroom/hood-summit-2026/)
- [Robinhood Newsroom: Robinhood to acquire Bitstamp (2024-06-06)](https://robinhood.com/newsroom/robinhood-to-acquire-bitstamp/)
- [Robinhood Newsroom: Robinhood completes acquisition of Bitstamp (2025-06-02)](https://robinhood.com/newsroom/robinhood-completes-acquisition-of-bitstamp)
- [Robinhood Newsroom: Legend charts on mobile (2025-06-17)](https://robinhood.com/us/en/newsroom/introducing-robinhood-legend-charts-on-mobile/)
- Product pages: [Gold](https://robinhood.com/us/en/gold/) · [Gold Card](https://robinhood.com/creditcard/) · [Banking](https://robinhood.com/us/en/banking/) · [Legend](https://robinhood.com/us/en/legend/) · [Cortex support](https://robinhood.com/us/en/support/articles/cortex)
- Entity research: [Agents overview](https://robinhood.com/us/en/support/articles/robinhood-agents-overview/) · [Agent apps](https://robinhood.com/us/en/support/articles/agent-apps/) · [HOOD Summit 2026 announcements](https://robinhood.com/us/en/support/articles/hood-summit-2026-product-announcements/) · [Agents page](https://robinhood.com/us/en/agents/) · [Agentic Credit Card](https://robinhood.com/us/en/agentic-credit-card/) · [10-K FY2025](https://www.sec.gov/Archives/edgar/data/1783879/000178387926000023/hood-20251231.htm) · [FDIC custodial deposit NPR (2024)](https://www.fdic.gov/system/files/2024-09/bc-npr-on-requirements-for-custodial-deposit-accounts.pdf) · [CFPB Chopra statement](https://www.consumerfinance.gov/about-us/newsroom/statement-of-cfpb-director-rohit-chopra-member-fdic-board-of-directors-on-stopping-fintech-deposit-meltdowns)
- SkyFi and family tree: [SkyFi announcement](https://finviz.com/news/396856/skyfi-announces-satellite-intelligence-a-robinhood-agent-app) · [BlackSky release](https://s21.q4cdn.com/515173672/files/doc_news/BlackSky-Named-First-Satellite-Imagery-Provider-for-SkyFi-Satellite-Intelligence-on-Robinhood-Agent-Apps-2026.pdf) · [Unusual Whales on the marketplace](https://cryptobriefing.com/unusual-whales-robinhood-ai-agent-marketplace/) · [Banking Dive: WonderFi](https://www.bankingdive.com/news/robinhood-buy-wonderfi-179-million/748094/) · [CNBC: Bitstamp](https://www.cnbc.com/2025/06/02/robinhood-bitstamp-crypto.html) · [Finance Magnates: Rothera](https://www.financemagnates.com/fintech/rothera-adds-17-million-as-robinhood-event-revenue-reaches-156-million/) · [FY2022 Exhibit 21 (Fintel copy)](https://fintel.io/doc/sec-robinhood-markets-inc-1783879-ex211-2023-february-27-19415-8016)
- Secondary: [CoinDesk on the Bitstamp close](https://www.coindesk.com/business/2025/06/03/robinhood-completes-200m-acquisition-of-crypto-exchange-bitstamp) · [Benzinga Legend review](https://www.benzinga.com/money/robinhood-legend-review) · [Kiplinger on Legend](https://www.kiplinger.com/personal-finance/desktop-platform-active-trading-personalized-browser-based-robinhood-legend) · [companylogos.org Bitstamp logo (low confidence)](https://companylogos.org/bitstamp-logo/)
