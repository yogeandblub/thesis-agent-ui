# UserTesting build sheet · Robinhood Agents

Copy-and-paste setup for the two studies in `prototype-testing.md` (Round 0b). Work top to bottom:
each heading matches a screen in the UserTesting builder. Run **Study 1 (layout) first**, then
Study 2 (color) on the winning layout.

UserTesting's builder changes between plans, and some task types may be named differently in the edu
account. Where a step says *if available*, use the fallback given.

---

## 0 · Before you open UserTesting

**Figma prototype links** (file *Robinhood Agents*, page *UserTesting · Stimuli*):

1. Open the page and press **Present**. In the left panel, pick a flow and copy its link. The flows
   (prototype starting points) are:
   - `Layout A · Feed first`
   - `Layout B · Roster`
   - `Design 1` to `Design 5`
2. Go to **Share prototype**, set access to **Anyone with the link: can view**, and turn off
   "Show comments".
3. In the prototype settings, set the device to **iPhone 16 Pro Max**. The frames are 440 × 956,
   the same size as that phone.
4. Add these to the end of every link: `&hide-ui=1&hotspot-hints=0`
   - `hide-ui=1` hides Figma's toolbar.
   - `hotspot-hints=0` stops the blue flash that shows where the taps are. That flash would give
     away the task answer, so test it on your phone before launch.
5. Paste the final links here:

| Flow | Link |
|---|---|
| Layout A · Feed first | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=500-6&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=500%3A6&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Layout B · Roster | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=500-106&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=500%3A106&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Design 1 | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=503-419&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=503%3A419&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Design 2 | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=503-512&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=503%3A512&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Design 3 | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=503-605&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=503%3A605&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Design 4 | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=503-698&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=503%3A698&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|
| Design 5 | https://www.figma.com/proto/3hxTnvbUjczlAeyimq2tGt/Agent-UI?node-id=503-791&p=f&viewport=192%2C462%2C0.23&t=dDJeVOoJTY7AJI4v-1&scaling=scale-down&content-scaling=fixed&starting-point-node-id=503%3A791&show-proto-sidebar=1&page-id=500%3A2&hide-ui=1&hotspot-hints=0|

**Also ready before launch:**
- [ ] Pass marks filled in on slide 19 (`19 · Hypotheses for divergence`)
- [ ] Pilot done (see `pilot-plan.md`), with fixes applied in Figma
- [ ] Researcher key for Study 2 kept out of anything testers see

---

## Study 1 · Which layout works better?

### Study details

| Field | Value |
|---|---|
| Test name | Robinhood Agents · Study 1 · Agents home layout |
| Test type | Unmoderated |
| Device | **Smartphone** (the prototype is a phone app) |
| Testers | 10 (each sees both layouts) |
| Target length | 15 minutes |

### Audience and screener

**Demographics (built-in filters):** country US, any gender.

**Age:** make **two audiences** with 5 testers each:
- 18–27
- 28 and older

*If the plan allows only one audience:* use a screener question for age, with a 5 / 5 quota.

**Screener question 1:** "Which of these investing apps have you used in the last 12 months? Select all that apply."

| Answer | Action |
|---|---|
| Robinhood | **Must select** (or accept, if you want a mix; see note) |
| Webull | May select |
| Coinbase | May select |
| Fidelity | May select |
| Cash App Investing | May select |
| None of these | Reject |

> Note: your hypotheses (H1, H5) are about recognising Robinhood. If you want non-users too, set
> Robinhood to "May select" and record user vs non-user in your results. Either way, decide before
> launch.

**Screener question 2:** "How comfortable are you letting software make investing decisions for you?"

| Answer | Action |
|---|---|
| Very comfortable | Accept |
| Somewhat comfortable | Accept |
| Not sure | Accept |
| Not comfortable at all | Accept |

Accept everyone; the question is only there to record attitude for your analysis.

### Scenario (shown before the tasks)

> Imagine you invest with an app where AI "agents" can research stocks, suggest trades, and
> manage parts of your portfolio for you. Nothing happens with your money unless you approve it.
> You'll see two versions of this app's home screen. There are no right or wrong answers: we're
> testing the designs, not you. Please think out loud as you go.

### Tasks: Layout block (repeat for A and B)

Build tasks 1–5 once for Layout A, then duplicate them for Layout B and swap the link and the
name. **Randomise the order of the two blocks** (A then B, or B then A) *if available*. If the
builder can't randomise blocks, make two copies of the study with opposite orders and give each
5 testers.

| # | Task type | Text |
|---|---|---|
| 1 | **Five-second test** *(if available)* | Link: Layout [A/B]. Show for 5 seconds. *Fallback:* a URL task saying "Open this link, look at the screen for about 5 seconds, then come back without tapping anything." |
| 2 | Verbal response | "What was that screen for? What do you think you could do there?" |
| 3 | Prototype / URL task | Link: Layout [A/B]. "Your Dividend agent wants to buy AAPL. Find the trade and approve it. Say 'done' when you think you've finished." |
| 4 | Prototype / URL task | Same link, continue from where they are. "Ask one of your agents to find dips in your watchlist. Say 'done' when you think you've finished." |
| 5 | Rating scale (1–7) | "How easy was it to see what your agents are doing?" 1 = Very difficult, 7 = Very easy |

**Success criteria (for you, not testers):**
- Task 3 passes if they reach **Trade approved**.
- Task 4 passes if they reach the **Watchlist dips** conversation.
- Record time and the number of wrong taps from the recording.

### Tasks: After both layouts (fixed order, last)

| # | Task type | Text |
|---|---|---|
| 6 | Multiple choice | "Which home would you rather use?" Options: The first one / The second one / No preference |
| 7 | Verbal response | "Why? What made that one better for you?" |
| 8 | Verbal response | "Was anything confusing or surprising in either version?" |

> In task 6, "first" and "second" refer to the order each tester saw. Note the order per tester
> so you can map the answers back to A and B.

---

## Study 2 · Which color scheme works best?

Use the **winning layout from Study 1**. If it isn't Layout A, swap it into the `Design 1`–`5`
frames first: clone the winning layout five times, set each Color mode, and keep the numbering.

### Study details

| Field | Value |
|---|---|
| Test name | Robinhood Agents · Study 2 · Color |
| Test type | Unmoderated |
| Device | Smartphone |
| Testers | 12–15 (each sees all five designs) |
| Target length | 15–20 minutes |

**Audience and screener:** same as Study 1. **Use new testers.** People from Study 1 have already
seen the app and Robinhood's name.

### Scenario

> You'll see five versions of an investing app where AI agents manage parts of your portfolio.
> Look at each one and answer a few questions. There are no right or wrong answers.

> **Don't mention Robinhood anywhere in the scenario or in Pass 1.**

### Pass 1: Who made it? (Q1 only)

For each of Design 1–5, randomised *if available*:

| # | Task type | Text |
|---|---|---|
| 1a | URL task | Link: Design [n]. "Look at this screen for as long as you like, then come back." |
| 1b | Written response | "Which company do you think made this app?" |
| 1c | Multiple choice | "Which of these is most likely?" Robinhood / Coinbase / Webull / Cash App / Other |

### Pass 2: Ratings (Q2–Q5)

For each of Design 1–5 again, randomised *if available*:

| # | Task type | Text |
|---|---|---|
| 2a | URL task | Link: Design [n]. "Look at this screen again." |
| 2b | Rating scale (1–7) | "How similar does this look to the Robinhood app?" 1 = Not similar at all, 7 = Very similar |
| 2c | Rating scale (1–7) | "How much would you trust this app to make trades on your behalf?" 1 = Not at all, 7 = Completely |
| 2d | Rating scale (1–7) | "How much does this feel made for someone like you?" 1 = Not at all, 7 = Completely |
| 2e | Multiple choice, **choose 3** | "Pick the 3 words that best describe it." Trustworthy / Futuristic / Fun / Casual / Serious / Exclusive / Playful / Techy / Calm / Risky |

### Final question

| # | Task type | Text |
|---|---|---|
| 3 | Verbal response | "Which design would you most want managing your money, and why? You can say its number." |

### Researcher key (never show testers)

| Design | Color mode |
|---|---|
| 1 | C · Aura |
| 2 | Parent (Robinhood light) |
| 3 | A · Sky |
| 4 | D · Frosted-Blue |
| 5 | B · Electric |

---

## After launch

- Watch the first 2 recordings as soon as they come in. If a link breaks or a task is
  misunderstood, pause the study, fix it, and relaunch.
- Log results in a sheet with one row per tester and one column per task. For tasks 3 and 4, record
  pass/fail, time and wrong taps.
- Compare against the pass marks on slide 19 **before** reading the open answers, so the quotes
  don't sway the verdict.
