# Robinhood capture plan

A shot list for documenting Robinhood's whole visual system from the iOS app, so new product
screens can be designed to sit seamlessly inside it. It complements `robinhood-app-teardown.md`:
the app package gave exact fonts, icons, motion and a few colors. These captures supply what the
package can't (the palette, type scale, spacing, radii and component anatomy).

The goal is **coverage of patterns, not of screens.** Once a component has been captured in all its
states, skip it on later screens. About 130 screenshots and 15 recordings should cover the app.

## Before you start

**Phone settings, once:**

- Light mode, default text size (Settings › Display & Brightness › Text Size, middle notch).
- Bold Text off, Reduce Motion off, Increase Contrast off.
- Turn on **AssistiveTouch** (Settings › Accessibility › Touch) and set a custom action to
  Screenshot. This lets you take a screenshot while holding a finger on the screen: chart
  scrubbing, pressed buttons, long-press menus.
- Screen recording: Control Center › Screen Recording. Keep the microphone off.

**Rules while capturing:**

- **Screenshots for every static state; recordings only for flows and motion.** Recordings can't
  give exact colors.
- **Never submit anything.** Go as far as the review or confirm screen, capture it, then back out.
  No trades, transfers, agent funding or settings changes.
- **Hide what you'd rather not keep.** Balances and names will show. The folder is gitignored, so
  nothing is committed, but crop or blur anything you wouldn't want on your Mac.
- **No naming needed.** I'll sort the files. If something is unusual, add a line to `notes.txt`.

**Transfer:** AirDrop the originals to your Mac, then move them into
`design-references/robinhood/images/` and `.../videos/`. Don't send them through Messages, Mail or
Slack, because those compress the images.

## Tier 1 — Agents (the thesis baseline)

These come first. They are baseline screens BG1, BG2 and BA1, and they answer open decision §17.3
(per-trade or per-period limits).

**Recordings**

- [ ] R1. Full agent setup: from the first entry point to the last screen before funding.
- [ ] R2. Opening an existing agent, its activity and its settings.
- [ ] R3. Cortex chat: ask a question, watch the thinking state and the answer stream in.

**Screenshots**

- [ ] Every screen of agent setup, one each (name, model, funding, approvals, limits, disclosures).
- [ ] The approvals toggle, on and off.
- [ ] Any limits or rules screen, and anything that mentions per-trade or per-day amounts.
- [ ] Liability text and any linked help page, wherever it appears.
- [ ] Agentic account home, with the account tab selected.
- [ ] An approval request, if you can trigger one. Otherwise any pending item.
- [ ] Agent activity list, and one activity item opened.
- [ ] Loops or standing instructions, if available: list, detail and create.
- [ ] Disconnect or turn-off confirmation (capture it, then cancel).
- [ ] Connected external agents (MCP), if listed.
- [ ] Cortex: empty chat, chat with an answer, suggestion chips, sources opened, the disclaimer.

## Tier 2 — The system core

One good capture of each of these defines most of the design system.

**Navigation and structure**

- [ ] Home, top of the page, then each scroll position to the bottom (about 4).
- [ ] Each bottom tab's root screen.
- [ ] Account switcher or account tabs, opened.
- [ ] Search: empty, typing, results.
- [ ] Notifications or inbox.
- [ ] A screen with a large title, and the same screen scrolled so the title collapses.

**Stock detail (the densest screen)**

- [ ] Top: price, chart, range tabs. Capture it on an up day and a down day if you can: this
  settles whether the accent follows market direction.
- [ ] Chart while scrubbing (hold a finger on it and use AssistiveTouch).
- [ ] Each range: 1D, 1W, 1M, 3M, 1Y, ALL.
- [ ] Scroll through the rest: stats, about, news, earnings, analyst ratings, related lists (about 5).
- [ ] The trade button, and the buy/sell menu opened.

**Order flow (to review only)**

- [ ] R4. Recording: buy one share up to the review screen, then back out.
- [ ] Order type menu.
- [ ] Amount entry: empty, with a value, and with the number keypad.
- [ ] Toggle between dollars and shares.
- [ ] Review screen.
- [ ] Any warning or error, for example an amount over buying power.

**Components in every state**

- [ ] Primary, secondary and text buttons; one disabled; one in its loading state.
- [ ] Text field: empty, focused, filled, error.
- [ ] Toggle switch: on and off. Checkbox and radio if you find them.
- [ ] Segmented control or tabs.
- [ ] Bottom sheet: half height and full height.
- [ ] Alert or confirmation dialog.
- [ ] Toast or banner, after any action that shows one.
- [ ] Long-press or context menu.
- [ ] Tooltip or info popover (the ⓘ icons).
- [ ] Loading skeleton (open a screen right after launch).
- [ ] Empty state (an empty list or watchlist).
- [ ] Error state (turn on airplane mode, then open a screen).
- [ ] A list row with each kind of trailing element: chevron, value, sparkline, toggle.
- [ ] Badges and pills: price change up and down, "New", status labels.
- [ ] Progress indicators: steps, progress bar, spinner.

**Motion**

- [ ] R5. Pushing a screen and going back.
- [ ] R6. Opening and dismissing a sheet.
- [ ] R7. Pull to refresh.
- [ ] R8. Chart range change.
- [ ] R9. Any celebration or success moment.

## Tier 3 — Breadth

Capture each area's main screen, one detail screen, and anything that looks new. Skip anything
already covered.

- [ ] Crypto: home, one coin's detail, crypto order entry.
- [ ] Options: chain, one contract, strategy builder.
- [ ] Futures and event contracts (prediction markets), if available to you.
- [ ] Lists and watchlists: list, edit, create.
- [ ] Browse or Discover, and one collection.
- [ ] Gold: upsell screen and hub.
- [ ] Cash, banking and card screens.
- [ ] Transfers: deposit flow to review only (recording R10), and transfer history.
- [ ] Retirement account home.
- [ ] Robinhood Strategies or advisory, if present.
- [ ] Recurring investments: list, and setup to review.
- [ ] Rewards and referrals.
- [ ] IPO Access.
- [ ] Social, if present.
- [ ] Account history and a statement or document.
- [ ] Settings: root, security, notifications, appearance.
- [ ] Profile.
- [ ] Help and support entry point.
- [ ] Log-in and lock screen (log out only if that's convenient).
- [ ] Widgets on your home screen, and a Lock Screen live activity if present.

## Tier 4 — Variants

- [ ] **Dark mode:** re-shoot about 15 key screens. Home, stock detail, order review, agent home,
  Cortex, a sheet, an alert, settings, and the components screen set.
- [ ] **Largest text size:** home, stock detail and one list. This shows how the type scale adapts.
- [ ] **iPad** (if you have one): home and stock detail.

## What I'll do with them

1. Sort each capture into its screen and flow; drop near-duplicates.
2. Measure from screenshots:
   - colors (converted from Display P3 to sRGB)
   - type sizes, from cap height using the shipped font metrics
   - spacing, radii, row heights and icon sizes
3. Measure motion durations and easing from the recordings.
4. Write the results up as a full system spec: tokens, a type scale, a component inventory with
   anatomy and states, and patterns.
5. Update the Figma library and `robinhood-app-teardown.md`, and flag anything that contradicts
   what we have now.

I'll start after Tier 1 and 2 arrive. Tiers 3 and 4 can follow.
