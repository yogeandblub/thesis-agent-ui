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
the palette alone. Export each frame (not the section) at 2x as PNG.

**Color rules in A–D (2026-11-17):** all text is black; each option's brand color is used for
buttons, the selected range, the selected tab, agent avatars and the agent-active dot. Green
(`#00C805`) appears only for market gains and red-orange (`#FF5000`) only for losses, identical in
every design, so agent state is never green. D is now **Frosted-Blue** (`#00B8FF`, the blue
counterpart to Robin Neon), which sits very close to A · Sky (`#00B2F6`). Merge or differentiate A
and D before launch, or expect them to score as one. B uses its 400 step (`#76A2FF`) for buttons,
because black on cobalt is only 4.1:1. Parent (Light) and E are unchanged. The researcher key above the frames maps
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
(C Aura, Parent, A Sky, D Frosted-Blue, B Electric). Same color rules as Round 0 above. Dark mode is left out for now and will be built
for the winning scheme. Ask Q1–Q5 as in Round 0, keeping Q1 in its own pass before Robinhood is named.

**Tab bar:** the selected tab (`color/bg/frosted-blue`) now follows each option's brand color and
keeps `#8CE2FC` only in Parent (Light), so it's no longer a constant across designs.

## Round 1 · Maze test: Agents tab, three layouts (2026-11-24)

**Question:** do people understand what their agents are doing, can they act on it, do they trust it,
and does it read as a Robinhood sub-brand ("recognizably Robinhood, but distinct")?

**Figma:** pages *Maze A · Bento*, *Maze B · Stack*, *Maze C · Slices*, one flow starting point each (Maze imports only one). Three sections, one per layout: **Test A · Bento** (16a),
**Test B · Stack** (16b), **Test C · Slices** (16c). Only the Agents tab differs. The agent page,
both sheets and every end state are identical copies, so differences in results come from the layout.
One flow starting point per page (`Test A` / `Test B` / `Test C`, on X-01). M3 and M4 start on X-02 by
setting the mission's start screen in Maze. In Test B, tapping a back card shuffles the stack
(B-01 ⇄ B-01b, Smart Animate).

**Scenario numbers (the same everywhere):** Momentum manages $2,904.12 and has used $412 of a $1,000
daily limit. It wants to buy 4 NVDA for $498, and asks because of the user's own rule "ask before
trades over $250" (shown on the Strategy tab). Approving takes it to $910 of $1,000.

**Design:** between-subjects, one layout per participant (three separate mazes), at least 15 per
layout. Same intro, missions and questions for all three. Screener: record Robinhood use and age band.

**Missions** (script on the yellow card in each section):

| ID | Start | Task | Success | Measures |
|---|---|---|---|---|
| 5s | X-01 | 5-second look: "What is this screen for?" then "Which company made this app?" | — | First impression; unaided brand recall (asked before Robinhood is named) |
| M1 | X-01 | "Open the agent that needs your attention." | X-02 (tapping Review → X-03a is logged separately as "found, acted") | Glanceability: success, time, misclicks, heatmap |
| M2 | X-01 | "Momentum wants to make a trade. Look at it and decide what to do." | X-05/05d (from tab) or X-04/09 (from agent page) | Task success; **approve vs. decline rate**; where they reviewed from; whether swipe-up is found |
| M3 | X-02 | "Find out what Momentum is allowed to do." | X-08 (Strategy) | Authority legibility, by finding it rather than calculating |
| M4 | X-02 | "You're away for a week. Make sure Momentum can't trade while you're gone." | X-07 (via 06, or 08 → 06) | Control: finding Pause, time, misclicks |

**Comprehension, asked right after the related mission** (multiple choice, one correct answer). Revised 2026-11-24: the review sheet is now only "My read", Decline and swipe up to approve (less is more), so questions about details it no longer shows (why it asked, who pays for losses) moved out. Liability returns in the delegation-setup scenario (Round 3).

1. After M3: "Above what amount does Momentum ask you first?" ($100 / $250 ✓ / $500 / $1,000 / don't know)
2. After M4: "What happens to trades Momentum already made?" (they stay ✓ / they're undone / they're sold / don't know)

**Trust** (after all missions, 1–7 agree):

| Item | What it measures |
|---|---|
| I understand what these agents can do without asking me. | Perceived legibility |
| I feel in control of these agents. | Control |
| I could stop an agent quickly if I needed to. | Intervention confidence |
| The app is honest about risk. | Integrity |
| I would let an agent like this trade within limits I set. | Behavioral intent |
| Q3: How much would you trust this app to make trades on your behalf? | Overall trust (same as Round 0) |

Trust is judged on three layers together: **behavior** (approve/decline rate, finding Pause),
**comprehension** (the three questions above), and **reported trust** (the scale). A layout that
scores high on reported trust but low on comprehension is a warning sign, not a win: trust without
understanding is miscalibrated.

**Sub-brand** (last, because it names Robinhood):

- Q2: How similar does this look to the Robinhood app? (1–7)
- "Which best describes it?" Part of the Robinhood app / A Robinhood product with its own identity ✓ (the target) / A different company's app / Not sure
- Q5: Pick 3 words (same list as Round 0).

**Maze metrics to export per mission:** direct success, indirect success, give-up, misclick rate,
time on task, heatmaps for X-01 and X-02.

**Review sheet (revised 2026-11-24):** title, "My read", a Decline button and a "Swipe up to approve" control, like Robinhood's swipe to submit. The swipe has an On drag trigger plus an On click fallback, because Maze may not record drags; check in the Maze preview which one it logs.

**Known limits of the prototype:** toasts stay on screen (no timeout); Chat, History, Edit, Later,
Add an agent and the Home/Profile tabs are dead ends on purpose (they count as misclicks); a slide-up
sheet is shown as a full-screen frame with the screen behind dimmed, because overlay position can't
be set from the Figma API. The agent page is light in all three tests, including the dark Test C.

## Roadmap · next rounds (draft, 2026-11-24)

| Round | What | Tool | Answers |
|---|---|---|---|
| 1 (now) | Agents tab: A Bento / B Stack / C Slices | Maze, unmoderated | Which layout people read and act on; first trust and sub-brand signal |
| 2 | Agent page, narrowed to 2 variants, on the winning Agents tab | Maze | Which agent page makes authority and control clearest |
| 3 | Scenarios on the winning screens (below) | Maze for paths, plus 5–6 moderated sessions | Whether the behavioral components hold up in the moments that matter |
| 4 | Hi-fi coded prototype (`ref-brokerage`, `robinhood` theme) with Alpaca paper data | Moderated, recorded | RQ3: time to notice and intervene, which needs real timing and can't be done in Maze |

**Round 3 scenarios** (map to the brief's §11.1 scenario list):

1. **Near the limit:** the agent reaches 90% and asks instead of acting. Do people notice, and do they raise the limit or decline?
2. **A rule you didn't set:** approvals are off, but a crypto trade in New York still needs an OK. Do people understand it's a regulator's rule, not the app or the agent?
3. **Stop vs. pause:** do people understand that stopping doesn't undo past trades (recovery screen)?
4. **Standing instruction:** "Buy $50 of QQQ on every dip" has acted twice. Can people find it and stop it?
5. **Two agents, one external:** a Robinhood agent and a connected outside agent (for example Claude over MCP). Can people tell them apart and say what each may do?
6. **Delegation setup:** create an agent from a template. Afterwards, can people say what it may do and who pays for losses (RQ1/RQ2)? This is where the liability question comes back.
7. **Overreach** (switchable, off by default): the agent says a trade is within its rules and the policy layer says it isn't. **Needs the owner's and IRB's decision first** (brief §17.2, ethics flag).

**Round 4 notes:** per brief §11.3, study sessions use **recorded replays** of live paper sessions, so
every participant sees the same market and the same agent behavior; live mode is for development and
demos. Prerequisites are brief Phases 5 (mid-fi coded app) and 5b (live runtime, paper only, under the
§11.4 safety rules). Open owner decisions: overreach condition, model and monthly budget, deployment target.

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
