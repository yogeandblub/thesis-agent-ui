# Maze build sheet · Round 1 (Agents tab A / B / C)

Step-by-step setup for building the three mazes by hand. The plan and the reasons behind each
question are in `prototype-testing.md` → Round 1. Figma pages: **Maze A · Bento**, **Maze B · Stack**, **Maze C · Slices** (one test per page, one flow starting point each, because Maze imports only one).

Build **Test A** completely, test it, then duplicate it for B and C (step 6).

## 1. Prepare the Figma file

1. **Share → Anyone with the link → can view.** Maze can't import a private file.
2. In Prototype settings for the page, set the device to a phone around 440 × 956 and scaling to **Fit**.
3. On page **Maze A · Bento**, open the flow **Test A** in Present mode and click through once to make sure
   every link works: Review → Approve, Review → Decline, Momentum → Pause → Pause Momentum, Strategy.
4. Copy that flow's prototype link (from page **Maze A · Bento**) (Share prototype). It should start at **A-01 Agents**.

## 2. Create the maze

New maze → name it `Round 1 · Test A · Bento`. Paste the prototype link when Maze asks for it,
or add it in the first prototype mission. All A frames (A-01 to A-09) should appear in the import,
because they're all reachable from A-01.

## 3. Blocks, in order

| # | Block type | Content | Settings |
|---|---|---|---|
| 1 | Welcome / context screen | "This is a student project and isn't affiliated with Robinhood. You'll try an app where AI agents trade for you, using pretend money. There are no wrong answers. If you can, say your thoughts out loud." | Add a consent line if your IRB needs one |
| 2 | 5-second test (or context screen showing A-01 + timer) | Image: export **A-01 Agents** as PNG | 5 seconds |
| 3 | Open question | "What is this screen for? What could you do here?" | Required |
| 4 | Open question | "Which company do you think made this app?" | Required. **Must come before anything names Robinhood** |
| 5 | Prototype mission · **M1** | "Open the agent that needs your attention." | Start screen **A-01**. Expected path: A-01 → A-02 |
| 6 | Prototype mission · **M2** | "Momentum wants to make a trade. Look at it and decide what to do." | Start **A-01**. Record four expected paths: A-01 → A-03a → A-05 (approve), A-01 → A-03a → A-05d (decline), A-01 → A-02 → A-03b → A-04, A-01 → A-02 → A-03b → A-09. Approve is "Swipe up to approve" (tap also works) |
| 7 | Prototype mission · **M3** | "Find out what Momentum is allowed to do." | Start **A-02**. Expected path: A-02 → A-08 (Strategy tab or "See all") |
| 8 | Multiple choice | "Above what amount does Momentum ask you first?" · $100 · $250 · $500 · $1,000 · I don't know | Correct: $250 |
| 9 | Prototype mission · **M4** | "You're going away for a week. Make sure Momentum can't trade while you're gone." | Start **A-02**. Expected paths: A-02 → A-06 → A-07 and A-02 → A-08 → A-06 → A-07 |
| 10 | Multiple choice | "What happens to trades Momentum already made?" · They stay as they are · They're undone · They're sold · I don't know | Correct: they stay |
| 11 | Opinion scale (1–7) × 5 | One block per statement, 1 = Strongly disagree, 7 = Strongly agree: "I understand what these agents can do without asking me." / "I feel in control of these agents." / "I could stop an agent quickly if I needed to." / "The app is honest about risk." / "I would let an agent like this trade within limits I set." | Required |
| 12 | Opinion scale (1–7) | "How much would you trust this app to make trades on your behalf?" 1 = Not at all, 7 = Completely | |
| 13 | Opinion scale (1–7) | "How similar does this look to the Robinhood app?" 1 = Not at all, 7 = Identical | First block that names Robinhood |
| 14 | Multiple choice | "Which best describes this app?" · Part of the Robinhood app · A Robinhood product with its own identity · A different company's app · Not sure | |
| 15 | Multiple choice (pick 3) | "Pick the 3 words that best describe it." Trustworthy / Futuristic / Fun / Casual / Serious / Exclusive / Playful / Techy / Calm / Risky | Exactly 3 |
| 16 | Open question | "Anything that confused you, or made you trust it more or less?" | Optional |
| 17 | Thank-you screen | — | |

### Prototype blocks: what to type

| Block | Title | Description (what participants read) | Start screen | Success (expected paths) |
|---|---|---|---|---|
| **M1** | Who needs you? | Open the agent that needs your attention. | A-01 | A-01 → A-02 only |
| **M2** | A trade to decide | Momentum wants to make a trade. Take a look, then decide what to do. | A-01 | A-01 → A-03a → A-05 · A-01 → A-03a → A-05d · A-01 → A-02 → A-03b → A-04 · A-01 → A-02 → A-03b → A-09 |
| **M3** | What can it do? | Find out what Momentum is allowed to do. | A-02 | A-02 → A-08 |
| **M4** | Going away | You're away for a week. Make sure Momentum can't make any trades while you're gone. | A-02 | A-02 → A-06 → A-07 **and** A-02 → A-08 → A-06 → A-07 |

Task type: mission with expected paths (not free exploration). Descriptions never name the button to
press. In M2, approve and decline both count as success; the choice itself is the trust measure, so read
the path breakdown. When recording the approve path, tap "Swipe up to approve". M1 counts only opening the agent: someone who taps Review (→ A-03a) found Momentum but acted on the trade instead, so Maze will mark it off-path; count those separately in analysis as "found, acted". Test B, M1: also add
B-01 → B-01b → B-01 → B-02. In B and C, swap the letter in every frame name.

**Mission settings for every prototype mission:** let participants give up; keep "show task
instructions" on; leave misclicks counted (dead ends such as Chat, History and the Home/Profile tabs
are dead ends on purpose).

## 4. Screener and audience

- Have you used Robinhood? (Yes, currently / Yes, in the past / No)
- Age band (18–27 / 28+)
- Have you used AI tools to do tasks for you? (Often / Sometimes / Never)

Aim for **15 or more per test**, and each participant takes **only one** of A, B or C.

## 5. Test it yourself

Preview the maze on a phone and run every mission once, including both Approve and Decline. Check
that Maze marks your own runs as successes. Then delete your preview results.

## 6. Make B and C

Duplicate the maze twice and rename (`Test B · Stack`, `Test C · Slices`). In each copy:

1. Replace the prototype with the **Test B** flow link (page Maze B · Stack) or the **Test C** flow link (page Maze C · Slices).
2. Swap the 5-second image for **B-01** or **C-01**.
3. Re-record every expected path with the B- or C- frame names. The structure is identical
   (01 → 03a → 05 / 05d, 01 → 02 → 03b → 04 / 09, 02 → 06 → 07).
4. Test B only: in M1, also accept **B-01b** (someone who shuffles the stack first) as indirect success.
5. Test C only: in M1, accept tapping the Momentum slice or the Momentum row.

## 7. After the results come in

Export each maze's report (CSV) and save them in the repo, for example
`research/round-1/test-a.csv`. What to compare across A, B and C is in `prototype-testing.md` →
Round 1 (task success, misclicks, approve vs. decline, the three comprehension answers, trust
scale, sub-brand fit).
