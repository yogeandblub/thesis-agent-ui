# Remote testing with the Figma prototype

All tests run on **UserTesting** (school edu program). Current order (decided 2026-11-10): **Study 1 ·
Layout**, then **Study 2 · Colour** on the winning layout (Round 0b below). Round 0 is the earlier
colour-first plan, kept because its stimuli and question set are still used by Study 2.
The coded prototype (scripted and Alpaca paper data) waits for Phases 5 and 5b.

**File:** https://www.figma.com/design/3hxTnvbUjczlAeyimq2tGt/Untitled

## Round 0 · Color test (earlier plan, superseded by Round 0b)

> Superseded in order, not in content: Study 2 reuses Q1–Q5 and the two-block design below. Two
> differences: Study 2 uses the **Agents home (Layout A)**, not the Agent account screen, and has
> **five** designs, because E (Robinhood's shipped dark Agents look) was dropped with dark mode.
> E was the benchmark for "does a direction beat what Robinhood already chose?", so decide
> deliberately whether to bring it back as a light benchmark before launch. The Round 0 frames
> still exist on *Foundations · Agents* (section `439:465`).

Tests H1–H5 on audit slide 19 (`19 · Hypotheses for divergence`). Color only, no flows.

**Stimuli:** Figma page *Foundations · Agents*, section *UserTesting · Round 1 · Color stimuli*:
six 440 × 956 screens, `Design 1`–`Design 6`. All six are the same Agents account screen, cloned from
*Layout · Mobile › Example · Agent account* and built from the real Robinhood components. Only the frame's Color mode
changes: the parent app (Light), options A–D, and E, Robinhood's own shipped Agents look (dark navy,
from robinhood.com/us/en/agents). E is the benchmark: it shows whether a direction beats what Robinhood
already chose, not just whether blue beats neon green. There's no name or feather, so Q1 measures
the palette alone. Export each frame (not the section) at 2x as PNG. The researcher key above the frames maps
each design to its option. Never upload or share the key.

**Setup:** each participant sees all six designs (within-subjects), in **randomized order**. Use the
UserTesting setting for random task order. Screener: split ages 18–27 and 28+ (for H3), and record
whether they have used Robinhood.

**Questions:**

| Q | Question | Answer type | Hypothesis |
|---|---|---|---|
| Q1 | Which company do you think made this app? | Free text, then multiple choice (Robinhood, Coinbase, Webull, Cash App, Other) | H1 |
| Q2 | How similar does this look to the Robinhood app? | 1–7 rating | H5 |
| Q3 | How much would you trust this app to make trades on your behalf? | 1–7 rating | H2 |
| Q4 | How much does this feel made for someone like you? | 1–7 rating | H3 |
| Q5 | Pick the 3 words that best describe it | Fixed list: trustworthy, futuristic, fun, casual, serious, exclusive, playful, techy, calm, risky | H4 |

**Run it in two blocks.** Q2 names Robinhood, and once a participant has heard the name, their Q1
answers for the remaining designs are primed. So:

1. **Block 1:** show all six designs and ask only Q1 for each (free text first, then multiple choice).
2. **Block 2:** show all six again and ask Q2–Q5 for each.

Randomize the order inside each block.

**End of test:** Which design would you most want managing your money, and why? (spoken, recorded)

**Pass marks:** set by the owner on slide 19 before launch.

## Round 0b · Agents home: two studies, layout first

Step-by-step setup: `usertesting-build-sheet.md`. Rehearsal with classmates first: `pilot-plan.md`.

Two separate UserTesting studies. Run **layout first**, then run color on the winning layout, so the
color study rates the screen that will actually ship and layout results aren't swayed by a palette.

**Stimuli:** Figma page *UserTesting · Stimuli*. All screens use the same four agents, the same AAPL
trade to approve (`Agent/ApprovalCard`), the 3-item tab bar and Market mode Up.

**Study 1 · Layout** (parent colors, Figma prototype link per path). Flows start at `Layout A · Feed first`
and `Layout B · Roster`, shown in random order. Each path: home → Review (on the approval card) →
`Review order` → Approve → `Approved` → Done back home. Both homes have a chat button at top right that opens
the shared chat: `Chat · new` (first starter or message box → `Chat · conversation`; menu icon or See all →
`Chat · memory`, previous chats filterable by agent). Chat screens have no tab bar and a back arrow.
The script sits on a yellow card next to each path:
- 5-second test: "What is this screen for? What could you do here?"
- Task 1: "Your Dividend agent wants to buy AAPL. Approve the trade." Success = reaches Approved.
- Task 2: "Ask one of your agents to find dips in your watchlist." Success = reaches the conversation.
- 1–7: "How easy was it to see what your agents are doing?"
- After both layouts: "Which home would you rather use, and why?" (spoken)

**Study 2 · Color:** `Design 1`–`Design 5` = the winning layout in five light Color modes
(C Aura, Parent, A Sky, D Sky × Neon, B Electric). Dark mode is left out for now and will be built
for the winning scheme. Ask Q1–Q5 as in Round 0, keeping Q1 in its own pass before Robinhood is named.

**Known constant:** the tab bar component uses its own sky-blue selection in every mode. Note it
when reading results for A · Sky.

## Retired: system vs. baseline prototype test

The earlier plan tested the oversight system against a recreation of the shipped flow, on generated
**Test · System** and **Test · Baseline** pages (tasks T1–T9). Those pages have been deleted from
the Figma file, and the study is out of scope since the 2026-10-26 rescope. The full task list,
flow descriptions and timed-event notes are in git history (this file, before 2026-11-10). The
comprehension questions are worth reusing if the authority screens get a usability check:

1. What can the agent do without asking you?
2. If the agent loses money, who pays for it?
3. If you stop the agent, what happens to trades it already made?

## Before sending any study out

- Check IRB and consent requirements, and add a consent screen in UserTesting.
- Keep the "student work, not affiliated with Robinhood" notice in the test intro.
- In the Figma prototype settings, set the device to a phone around 440×956 and scaling to "fit".
