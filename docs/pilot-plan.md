# Pilot plan · classmates and dry runs

A cheap rehearsal before spending UserTesting sessions. It costs nothing but an hour and a few
classmates. The goal is to **break the test, not to get results**: find dead taps, confusing task
wording, and timing problems while they're still free to fix.

Run it in three steps: a solo dry run, a classmate pilot, then a UserTesting preview.

---

## Step 1 · Solo dry run (15 minutes, just you)

Use the final links from `usertesting-build-sheet.md` §0, opened **on your phone**, not in Figma.

- [ ] Each link opens straight to the right screen: Layout A, Layout B, Design 1–5.
- [ ] The Figma toolbar is hidden, and tapping empty space does **not** flash blue hotspots.
- [ ] The screen fits the phone without zooming or sideways scrolling.
- [ ] **Task 1 path, on both layouts:** Review → Review order → Approve → Trade approved → Done →
      back on the same home.
- [ ] Decline and the back arrow on Review order return home.
- [ ] **Task 2 path, on both layouts:** Chat button → New chat → first starter → conversation.
      Then try the message box → conversation.
- [ ] The Memory button and "See all" open Memory, and back returns to the chat.
- [ ] Nothing else looks tappable but does nothing. Note anything that does, such as the feed rows
      or the agent avatars. Either wire it or accept it as a known dead end.
- [ ] Read every task aloud. Each one should fit in one breath.

Fix anything broken in Figma before Step 2.

---

## Step 2 · Classmate pilot (3–5 people, about 20 minutes each)

### Setup

- **Who:** 3–5 classmates. At least one should not be in a design program, since designers spot UI
  conventions faster than your real testers will.
- **Where:** in person or on a video call. They use **their own phone** with the links, and think
  aloud while you watch.
- **You need:** this sheet, a timer on your phone, and the observation table below (printed or open
  on a laptop).
- **Recording (optional):** ask first. A video call's built-in recording is enough.
- **Counterbalance:** alternate who sees Layout A first. Pilot 1 sees A then B, pilot 2 sees B then
  A, and so on.

### Script (read it as written, the same way each time)

> "Thanks for helping. I'm testing the test, not you, so if something is confusing that's exactly
> what I need to know. Please think out loud. I'll mostly stay quiet, because the real test won't
> have anyone to help."

Then run the Study 1 tasks from the build sheet, in order:

1. **5-second test.** Show the home for 5 seconds (count it), take the phone back or have them look
   away, then ask: "What was that screen for? What could you do there?"
2. **Task 1:** "Your Dividend agent wants to buy AAPL. Find the trade and approve it. Say 'done'
   when you think you've finished." Start the timer when you finish reading.
3. **Task 2:** "Ask one of your agents to find dips in your watchlist. Say 'done' when you think
   you've finished."
4. **Rating:** "How easy was it to see what your agents are doing, from 1 to 7?"
5. Repeat 1–4 with the other layout.
6. **Favourite:** "Which home would you rather use, and why?"

**Short color check (5 minutes, optional).** Open Design 1–5 one after another. For each, ask only
"Which company do you think made this?" Then ask "Which would you trust most with your money?"
This checks that the links and Q1 wording work. It does not test colors properly.

### Debrief (2 minutes, the most useful part)

- "Was any question confusing or hard to answer?"
- "Did anything you tapped not do what you expected?"
- "Was there a moment you felt stuck?"
- "Did anything feel like it was hinting at the answer?"

### Rules while observing

- Don't help. If someone is stuck for 60 seconds, mark the task "fail" and move on.
- Don't explain the design, even after they finish, until the debrief.
- Write down their **exact words** when they're confused. Those are what to fix in the task wording.

---

## Observation table (one row per pilot)

| Pilot | Order | 5-sec answer (A) | T1 A: pass? time / wrong taps | T2 A: pass? time / wrong taps | Rating A | 5-sec answer (B) | T1 B: pass? time / wrong taps | T2 B: pass? time / wrong taps | Rating B | Favourite + why | Wording problems | Prototype bugs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | A→B | | | | | | | | | | | |
| P2 | B→A | | | | | | | | | | | |
| P3 | A→B | | | | | | | | | | | |
| P4 | B→A | | | | | | | | | | | |
| P5 | A→B | | | | | | | | | | | |

---

## What to change after the pilot

Fix it before launch if:
- **A task fails for 2 or more pilots for the same reason**, and the cause is the wording or the
  prototype, not the layout. For example, a hotspot is missing, or they didn't understand "find dips".
- **Someone reads the answer off the task**, for example the task says "Review" and they tap the
  Review button without looking. Reword so the task doesn't name the button.
- **The session runs over 20 minutes.** Cut task 8 ("anything confusing") first.

Don't fix:
- A layout that simply did worse. That's a result, not a bug, so leave both layouts as they are.
- One person's personal preference.

Pilot data **doesn't count** toward the study results. Classmates aren't the target audience, and
the test changed afterwards. Note in your thesis methods that a pilot ran and list what changed.

---

## Step 3 · UserTesting dry run (10 minutes)

After building the studies from the build sheet:

- [ ] Use UserTesting's **Preview** (*if available*) to walk through both studies as a tester would.
- [ ] Check that the randomisation is set (A/B block order; the Design order in Study 2), or that you
      made the two counterbalanced copies.
- [ ] Check that Study 2's scenario and Pass 1 never mention Robinhood.
- [ ] Launch with **2 testers first**. Watch both recordings, then open the remaining slots.
