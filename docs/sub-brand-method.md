# Sub-brand method: why and how

Status: **working method** (2026-10-26). How the thesis builds its sub-brand, adapted from Mighty
Roar's sub-brand guideline process and applied to Robinhood. Pairs with `thesis-scope-2026-10-26.md`.

---

## 1. Why build a sub-brand

A sub-brand is a division of an existing brand with some identity of its own. Brands create them
when growth brings **a new offering or a new audience** the parent can't carry without strain.

Our case has both:

- **New offering:** an agent that acts on your behalf. Nothing else in the Robinhood app does that.
- **New audience:** automation-ready traders (Apprentice, Operator), distinct from the cautious base
  the 2024 brand was built for.

**The two failure modes to avoid:**

1. **Parent dilution.** A sub-brand whose positioning conflicts with the parent weakens it. For us: a
   risk-forward agent product that makes Robinhood look reckless again (the 2021 confetti problem).
2. **"Diet slapped on the bottle."** A sub-brand that differs only in its label gives people no reason
   to see it as a different product.

The design job sits between them: **recognizably Robinhood, clearly its own product.**

## 2. Step 1: choose the architecture

| Model              | What it means                                            | Robinhood example                              | Fit for us |
| ------------------ | -------------------------------------------------------- | ---------------------------------------------- | ---------- |
| Branded house      | Everything is the parent, consistent look                | Robinhood Retirement, Robinhood Strategies [I] | Too weak: no room for a different product |
| **Sub-brand**      | Parent name + descriptor, some identity of its own      | **Robinhood Gold, Robinhood Legend** [I]       | Strong: "Robinhood Agents" |
| **Endorsed brand** | Own name and identity; the parent lends credibility    | — (none yet) [I]                               | Strong: "Little John, by Robinhood" |
| House of brands    | Independent brands, often not linked                     | —                                              | Too far: loses the parent's trust |

**The decision this forces:**

- **Sub-brand ("Robinhood Agents")** follows Robinhood's own pattern, so it reads as native. Less
  freedom, less firewall.
- **Endorsed ("Little John, by Robinhood")** gives more freedom and a stronger reputational firewall,
  but Robinhood has no precedent for it, so it needs a stronger argument.

Recommendation: **decide after the precedent audit (§4).** If Gold and Legend show Robinhood already
allows a lot of divergence under its own name, the sub-brand model is enough.

[I] = our reading, to confirm in the audit.

## 3. Steps 2–5: build it

### Step 2: inventory the parent

What Robinhood already has, and where it's documented:

| Layer                         | Doc                              | Status          |
| ----------------------------- | -------------------------------- | --------------- |
| Mission, values, brand history| `robinhood-system.md` §1–2       | Done            |
| Voice and tone                | `robinhood-system.md` §3         | Done            |
| Brand expression (2024)       | `robinhood-system.md` §4         | Done            |
| Visual system, measured       | `robinhood-design-system.md`     | Done            |
| App package facts             | `robinhood-app-teardown.md`      | Done            |
| Agent screens (baseline)      | `capture-plan.md` Tier 1         | **Not captured**|
| **Brand architecture**        | —                                | **Missing → §4**|
| **Strategy and goals**        | —                                | **Missing → §4**|

### Step 3: set the mandatories (what the sub-brand must inherit)

Draft, to confirm in the audit:

| Mandatory                         | Why                                                                         |
| --------------------------------- | --------------------------------------------------------------------------- |
| **Parent endorsement** (name or feather) | Carries trust into a category where trust is the problem               |
| **Voice**                         | Mighty Roar: "The parent brand's voice shouldn't change." Tone can.        |
| **Market colors** (up green, down orange-red) | Financial meaning must never vary between products                  |
| **Core typeface** (Capsule Sans)  | The strongest everyday signal that it's Robinhood                           |
| **Interaction conventions**       | Review → swipe to submit, sheets, number-first layouts                      |
| **Safety and disclosure standards** | *Safety Always* is a company value, not a brand choice                   |

**Correction to earlier drafts:** `brand-and-system-guidelines.md` §4 gave Little John its own
*voice*. Under this method it keeps Robinhood's voice and changes its **tone**: more direct with the
Operator, more patient with the Apprentice. Revise §4 accordingly.

### Step 4: define the freedoms (where it may diverge)

| Freedom                     | How we'd use it                                                                     |
| --------------------------- | ----------------------------------------------------------------------------------- |
| **Name and logomark**       | "Agents" descriptor or the Little John name, with its own mark                      |
| **Accent palette**          | A sub-brand accent alongside Robin Neon; agent states get their own color roles   |
| **Display typography**      | A display face or treatment for brand moments; Capsule Sans stays for UI           |
| **Motion**                  | The biggest freedom. Motion expresses agent state: working, waiting, near a limit |
| **Illustration and imagery**| Abstract, generative forms that open and tighten with autonomy                      |
| **Tone**                    | Two registers by persona                                                            |
| **Behavioral components**   | New components the parent doesn't have: mandate, limits, approvals, stop           |

The principle that decides every case: **diverge where the product differs, inherit where it doesn't.**
An order review screen inherits. An agent's limit meter diverges.

### Step 5: build the guidelines

Deliverables, in order:

1. Positioning and architecture decision (one page)
2. Mandatories and freedoms table (final version of §3–4)
3. Name and lockup concept (brand assets from the owner only; no fabricated Robinhood logos)
4. Derived tokens: parent tokens + sub-brand tier, as a Figma variable collection
5. Components: inherited, restyled and new
6. Key screens for both personas
7. **Don'ts list**: gamification, FOMO, hiding risk, changing market colors, borrowing the parent voice
   then contradicting it

## 4. Precedent audit plan

**Question:** how does Robinhood itself differentiate its products, and how far does it let them
diverge?

**Products to audit:**

| Product           | Why                                                       |
| ----------------- | --------------------------------------------------------- |
| Robinhood Gold    | The clearest in-app sub-brand: premium, its own color     |
| Gold Card         | A physical product with its own expression                |
| Robinhood Legend  | A different platform (desktop) for a different audience   |
| Robinhood Banking | A new category under the parent                           |
| Cortex            | Robinhood's AI. The closest precedent for an agent product|
| Robinhood Agents  | The shipped baseline our sub-brand redesigns              |

**For each, record:**

| Dimension                | Questions                                                                 |
| ------------------------ | ------------------------------------------------------------------------- |
| Architecture             | Naming format, logo lockup, relationship to the parent                   |
| Color                    | What's added, what's kept, where the new color appears                   |
| Typography               | Same faces? New display treatment?                                       |
| Imagery and motion       | Own illustration or photography? Own animations?                         |
| Tone                     | How the copy differs from the core app                                   |
| UI                       | Restyled components? New ones? Dark or light?                            |
| Where it lives           | Inside the app, separate app, separate platform                          |
| Audience and goal        | Who it's for; acquire, retain or upsell                                  |

**Sources:** in-app screenshots (add a Tier 1b to `capture-plan.md` for Gold, Cortex and Banking
screens), Robinhood newsroom posts, Porto Rocha's case study, Legend's web pages.

**Output:** `docs/precedent-audit.md` with one row per product, then a summary: *Robinhood's
own rules for divergence.* Those rules become the mandatories and freedoms.

## Sources

- Mighty Roar, Sub-brand guidelines — https://www.mightyroar.com/blog/sub-brand-guidelines
- `thesis-scope-2026-10-26.md`, `robinhood-system.md`, `robinhood-design-system.md`
