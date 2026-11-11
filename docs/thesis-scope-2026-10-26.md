# Thesis scope (2026-10-26)

Status: **current scope.** Supersedes the framing in `realignment-2026-10-19.md` and
`thesis-positioning.md` where they conflict. Earlier versions stay in the repo and in git (tag
`pre-subbrand-scope-2026-10-26`) so any of them can be restored.

Set after a conversation with the program director, who framed the true scope as designing a
**sub-brand product for Robinhood**: one that derives from the existing design system and revamps it
into a distinct product, the way Robinhood does with Gold and Banking, or Coca-Cola with Diet Coke.

---

## 1. Intent

> Robinhood's first frontier, free mobile trading, became table stakes. AI is its second frontier.
> This thesis designs the sub-brand that carries Robinhood into it: reaching people ready to hand
> trading to an agent, without diluting the trusted brand its existing customers rely on.

## 2. The story behind it

| Period    | What "democratize finance" meant                         | What happened                                                                                     |
| --------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 2013–2019 | **Access**: free trades, on your phone                   | Robinhood launched as a mobile-first, commission-free brokerage for ordinary people              |
| Oct 2019  | —                                                        | Schwab, TD Ameritrade and E*Trade cut commissions to zero. Robinhood's core differentiator became table stakes |
| 2020–2025 | **Breadth**: everything in one app                       | Crypto, Gold, retirement, Gold Card, Legend (Oct 2024, desktop for active traders), Banking and Cortex AI (announced Mar 2025) |
| 2024      | **Maturity**                                             | Rebrand to restraint and "serious investors for generations to come"                             |
| 2026      | **Expertise**: "the power of hedge funds in every trader's pocket" | Robinhood Agents, Loops, Agent Apps (HOOD Summit)                                       |

The mission never changed. What it democratizes did: first **access**, now **expertise**. The agent
product is the clearest expression of the new meaning, and it doesn't fit the restrained parent brand
built for the mature base.

## 3. Research question

**Primary (proposed, replaces the Sep 22 locked RQ):**

> How can an established fintech design system be extended into a sub-brand that is recognizably
> Robinhood, yet distinct enough to carry a new kind of product — an AI agent that trades on the
> user's behalf — to a new audience?

**Sub-questions:**

1. **Derivation.** What must a sub-brand inherit from the parent system (mandatories), and where may
   it diverge (freedoms)? How does Robinhood itself answer this for Gold, Legend, Banking and Cortex?
2. **Differentiation.** Do people perceive the sub-brand as Robinhood, *and* as a different product?
   (Parent attribution vs. distinctiveness.)
3. **Fit.** Does the sub-brand speak to its audience better than the parent brand does?
4. **Product.** Can the sub-brand's system make an agent's authority clear enough that people
   understand what they handed over? (The earlier oversight research, now as one strand.)

**The argument that ties them together:**

> **A sub-brand should differ where the product differs.** Little John isn't a new coat of paint on
> the Robinhood app. It does something the parent doesn't — an agent acts for you — so its system
> has to express autonomy, limits and control. That's what keeps it from being "Robinhood with *agent*
> slapped on the bottle".

## 4. Audience

| Group                | Who                                                                          | Business goal |
| -------------------- | ---------------------------------------------------------------------------- | ------------- |
| **Apprentice**       | New to trading, at home with AI. Wants to learn by doing, with a guide      | **Acquire** AI-native newcomers who'd otherwise go to AI-first tools |
| **Operator**         | Has a method, repeats it daily. Wants it learned and run for them            | **Expand and retain** active traders who'd otherwise automate elsewhere or leave |
| Cautious base        | Long-term, risk-averse Robinhood customers                                   | **Protect**: they keep the restrained parent brand, untouched |

Defined by appetite for automation and trading experience, not age. Robinhood's base skews young
(59% millennial or Gen Z per YouGov 2026), so both personas sit inside its natural market.

## 5. Why a whole sub-brand, not a feature

1. **Different product, different person.** The audience, the risk profile and the relationship (an
   agent acting for you) all differ from the parent's. That's the Diet Coke test.
2. **Reputational firewall.** If an agent loses someone money, the sub-brand absorbs it. *Safety
   Always* stays attached to the parent.
3. **A frontier earns its own identity.** Robinhood already does this: Legend for advanced traders,
   Gold for premium members. AI is a bigger shift than either.
4. **Protect the parent from dilution.** Putting a risk-forward agent product inside the restrained
   2024 brand would pull the parent in two directions.

## 6. Deliverables

| Deliverable                                   | Status                                                                            |
| --------------------------------------------- | --------------------------------------------------------------------------------- |
| **Robinhood system, defined**                 | Mostly done: `robinhood-system.md` (mission, values, voice), `robinhood-design-system.md` (measured visual system). Missing: strategy and brand architecture (see `sub-brand-method.md` §4) |
| **Precedent audit**                           | New: how Robinhood differentiates Gold, Legend, Banking, Cortex                   |
| **Sub-brand strategy**                        | Draft: `sub-brand-concept.md`, `brand-and-system-guidelines.md`. To be revised against the method |
| **Sub-brand design system (Figma)**           | Not started. Derived tokens, components and guidelines                           |
| **Key product screens**                       | Onboarding, agent home, approval, limits, stop. Both personas                   |
| **Brand research**                            | Attribution, distinctiveness, fit. With a smaller usability check on agent screens |
| **Case study**                                | Portfolio and thesis write-up                                                     |

## 7. What changes from earlier plans

- **Agent oversight** moves from the whole thesis to the sub-brand's product substance (sub-question 4).
- **The reconstructed Robinhood system** moves from "scope drift" to foundation: the parent you derive from.
- **Optional now, pending the program director:** the full coded React library, live paper-trading
  runtime, and travel and email reuse. The code done so far (schema, policy) still supports the
  agent screens.
- **Unchanged:** the agent product as subject, personas, Little John as working name, the
  constructive stance, "not affiliated with Robinhood".

## 8. Decisions

### Decided (2026-11-03)

1. **Research question: accepted.** The primary question and four sub-questions in §3 are now the
   locked research question, replacing the Sep 22 version.
2. **Coded system: in scope only as the end prototype.** The behavioral system (schema, policy,
   machines, components) is built to power the final demonstrable prototype, not as a standalone
   library deliverable. The prototype runs on a market simulator: **Alpaca paper trading** (real
   market data, fake money; paper-only credentials, per brief §11.4). For any usability sessions,
   use scripted or replayed market events so every participant hits the same moments; live Alpaca
   paper trading is for the demo. Travel and email reuse are out unless time allows.

### Decided (2026-11-10)

4. **The advice line.** The agent may propose specific trades as its own read of the user's
   strategy, always with risk disclosed. It never presents a trade as Robinhood's advice. This
   matches Robinhood's Agents page ("does not … recommend … these AI agents"; "you assume all
   risk") and the owner's conversation study. Rationale: `thesis-notes.md`, 2026-11-10.
5. **Autonomy is per scope.** Personas are setup presets only. See `brand-and-system-guidelines.md` §7.

### Still open

3. **Brand architecture:** **sub-brand** ("Robinhood Agents", like Robinhood Gold and Legend) or
   **endorsed** ("Little John, by Robinhood")? To be settled by the precedent audit
   (`precedent-audit.md`). Note: Bitstamp, acquired June 2025, is presented as "Bitstamp by
   Robinhood", which looks like an endorsed precedent. Confirm in the audit.

   **Working choice (as of 2026-11-10, not yet signed off):** every screen built since the audit
   uses **"Robinhood Agents"**, the sub-brand form. The audit found Robinhood names everything it
   builds "Robinhood + noun" and uses "X by Y" only for outside brands (Bitstamp, partner Agent
   Apps). Little John stays the working name for the endorsed alternative. Write the decision
   and its argument into `precedent-audit.md` ("Robinhood's own rules for divergence") to close this.

## Document map

| Doc                                   | Status                                       |
| ------------------------------------- | -------------------------------------------- |
| `thesis-scope-2026-10-26.md`          | **Current scope** (this file)                |
| `sub-brand-method.md`                 | **Current**: why and how to build the sub-brand |
| `robinhood-system.md`, `robinhood-design-system.md`, `robinhood-app-teardown.md` | Current: the parent system |
| `sub-brand-concept.md`, `brand-and-system-guidelines.md` | Draft, to revise against the method (voice → tone revised 2026-11-10) |
| `precedent-audit.md`                  | Current: public research done, owner's rules still to write |
| `usertesting-build-sheet.md`, `pilot-plan.md`, `prototype-testing.md` (Round 0b) | **Current**: the two UserTesting studies |
| `screen-inventory.md`, `wireframes.md`, `wireframing-process.md`, `prototype-coverage.md` | Historical: the retired system-vs-baseline study; reuse its authority-screen patterns |
| `thesis-positioning.md`, `realignment-2026-10-19.md` | Superseded where they conflict; kept for history |
| `thesis-2026.md`                      | Build brief; needs an amendment once §8 is decided |

## Sources

- Robinhood Newsroom, Introducing Strategies, Banking and Cortex (2025-03-27) — https://robinhood.com/newsroom/introducing-strategies-banking-and-cortex
- RetailWire, Robinhood Legend — https://retailwire.com/robinhood-legend-sophisticated-stock-traders/
- Robinhood Newsroom, HOOD Summit 2026 — https://robinhood.com/newsroom/hood-summit-2026/
- Robinhood Newsroom, A new visual identity (2024) — https://robinhood.com/newsroom/a-new-visual-identity/
- YouGov, Robinhood's customer base in 2026 — https://yougov.com/en-us/articles/55529-robinhoods-brand-health-has-strengthened-what-does-its-customer-base-look-like-in-2026
