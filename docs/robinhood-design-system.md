# Robinhood design system (light mode), reconstructed

A measured spec of the Robinhood iOS app's visual system, written so new product screens can be
designed to sit seamlessly inside it. Companion to `robinhood-app-teardown.md` (what the app package
says) and `robinhood-system.md` (brand and voice).

Student, non-commercial research. Robinhood's own token names and guidelines are not public; the
names below are ours.

## How this was made

| | |
| --- | --- |
| Screenshots | 108 lossless PNGs, 1320 × 2868 (440 × 956 pt @3x), sRGB, captured 2026-10-20/21. Two excluded: #72 (a map game) and #100 (another app's banner). Files `Image copy`, `Image 2 copy` and `Image 3 copy` are referred to as #108, #109 and #110. |
| Recording | One, 160 s at 60 fps, full resolution (`ScreenRecording_10-20-2026 21-36-39_1.MP4`). |
| Method | Exact pixel colors from solid regions and letter-stroke cores; macOS text recognition to locate 3,258 text lines, then cap height, x-height and stroke width per line; flood fill and edge rays for component sizes; frame tracking and curve fitting for motion. |
| Fonts | Metrics read from the font files shipped in the app (see the teardown). |

**Confidence labels:**

- **[M] Measured** from pixels. Colors are exact; sizes are within ±0.33 pt (one pixel at @3x)
  unless noted.
- **[A] Artifact:** read from the app package.
- **[O] Observed:** seen, but not measured.
- **[I] Inferred:** our reading. Contestable.

Screenshot numbers in brackets, for example [73], point to `design-references/robinhood/Image 73.PNG`.

---

## 1. Color

The palette is very restrained: three neutrals, two accents, one border gray and one control gray
carry nearly every screen.

### Core [M]

| Role | Hex | Where | Evidence |
| --- | --- | --- | --- |
| Page background | `#FFFFFF` | Every screen | 108/108 screens |
| Text, icons, black buttons | `#000000` | Primary text, selected icons, neutral buttons, toasts, tooltips | 108/108 |
| Secondary text and icons | `#6A7278` | Subtitles, captions, unselected tab icons, metadata | 95/108 |
| Accent, up | `#00C805` | Rising values, accent buttons, selected range tab, price pills, toggles, links | 76/108 |
| Accent, down | `#FF5000` | Falling values; the accent on down-trending screens | 29/108 |
| Border and divider | `#E3E9ED` | Card borders, chip borders, dividers, segmented track, disabled button fill, Cortex user bubble | 60/108 |
| Control and tertiary gray | `#B4BDC2` | Unselected controls, chart baselines, strategy-card borders | 43/108; matches the app package (`#B3BCC1`, rounding) |

### Surfaces and tints [M]

| Role | Hex | Where |
| --- | --- | --- |
| Subtle surface | `#F5F8FA` | Selected account card [1], message bubbles [47], icon tiles [5–6], avatar placeholders, badge backgrounds [4] |
| Selected tab-bar item | `#ECECEC` | The pill behind the active tab-bar icon (84 × 54 pt) |
| Selected filter chip | `#E2E8EC` | "All", "Stocks & ETFs" category chips when selected [18–22] |
| Up tint | `#E5F9E6` | Exactly `#00C805` at 10% on white. Avatar badges and positive backgrounds [23, 30] |
| Gold | `#FFE2A5` | The "Gold Card" chip [1–2] |
| Overlay (scrim) | black at 60% | Behind sheets and dialogs (white reads as `#666666`) [27, 69, 84, 104] |

### Brand and illustration [M]

| Role | Hex | Where |
| --- | --- | --- |
| Robin Neon | `#CCFF00` | Promo cards [1–3], Cortex logo [A]. Never on controls or price direction. |
| Dark promo surface | `#0D0B08` | Robinhood Banking promo card [46] |
| Collection hero purple | `#2E1C5B` | "Tradable crypto" hero [67, 71] (content-specific) |
| Options strategy colors | bullish `#7DCA00`-range green, bearish `#FE794C`, volatility `#997AEC`, neutral tan | Options strategy builder [89–93] (domain-specific) |

The iOS keyboard colors (`#E2E4E8` family, `#007AFF`) appear in the screenshots but belong to the
system, not Robinhood.

### The accent follows the market [M + O]

The accent is not fixed. It takes the direction of whatever the screen is about:

- Portfolio down over the selected range: chart, selected range tab, change text and in-page links
  all turn `#FF5000` [43; recording 12–34 s, where switching ranges flips the whole page].
- A stock falling: its order buttons and earnings "Trade" button are orange [59].
- Lists: each price pill takes its own asset's direction [64–66].
- Buy is always green and Short always orange, regardless of direction [27].

## 2. Typography

### Typeface [M + A]

**Capsule Sans** renders the UI, not Robinhood Phonic. Measured x-height ÷ cap height across 854 text
lines is **0.750** (interquartile 0.750–0.763). Capsule Sans is 0.757; Phonic is 0.724.

| Face | Use | Cap height | Line height (font default) |
| --- | --- | --- | --- |
| Capsule Sans Text Book (400) | Body, captions, values | 0.700 em | 1.567 × size |
| Capsule Sans Text Bold (700) | Tickers, labels, emphasis, small caps-like labels | 0.700 em | 1.567 × size |
| Capsule Sans Display Medium (500) | Page titles, section titles, big numbers | 0.700 em | 1.313 × size |

There is no Medium or Semibold in the Text face: emphasis is Book → Bold. Digits are proportional by
default; the fonts include tabular figures (`tnum`) [A].

### Type scale [M]

Sizes cluster tightly at eight steps. Line heights are the fonts' own (no custom leading), measured at
23.5 pt for 15 pt text and 31.5–32 pt for 24 pt titles.

| Size | Face and weight | Line height | Color | Used for | Examples |
| --- | --- | --- | --- | --- | --- |
| **32** | Display Medium | 42 | Black | Page titles; portfolio and price headers | "Menu" [45], "Notifications" [46], "$954.20" [1], "$23.94" [73] |
| **24** | Display Medium | 31.5 | Black | Section titles (often with a chevron); sheet price | "Stocks & ETFs ›" [3], "Holdings" [10], "Manage agents" [8], "$99.77" [27] |
| **21** | Display Medium | 27.5 | Black | Sheet, dialog and empty-state titles | "Sort by" [69], "More buying power needed" [105], "How does trending work?" [58], "Feels a little empty in here…" [102] |
| **18** | Text Bold | 28 | Black | Subsection headers, top tabs | "NBA ›" [12], "Sectors" [11], "For you" [23] |
| **18** | Text Book | 28 | Black / secondary | Inputs and form rows; stat values | Search text [17], "Trigger" [84], bid/ask "$23.95" [75] |
| **15** | Text Book | 23.5 | Black | Body, list titles, values, centered navigation titles | "Interest accrued this month" [4], post text [23], "Market order" [97] |
| **15** | Text Bold | 23.5 | Black | Tickers, account tabs, emphasis | "BTC" [3], "HOOD" [23], "MCP" [7] |
| **13** | Text Book | 20.5 | Secondary | Subtitles, captions, metadata, legal | "3.36 shares" [4], "Next on Oct 26" [4] |
| **13** | Text Bold | 20.5 | Black / accent | Range tabs, chip labels, links, change lines | "1D 1W 1M" [1], "Deposit cash" [4], "▲ $19.09 (2.04%) Today" [1] |
| **12** | Text Bold | 19 | Accent | Small change values next to sparklines and cards | "▲ 0.88%" [12] |
| **11** | Text Bold | 17 | Black / secondary | Micro labels: heatmap tickers, chart axes, badges | "NVDA" [11] |

Large figures in order entry ("$1" [108], "$0" [97]) are larger than the scale, about 80 pt Display,
with a superscript dollar sign at about 40% size [O].

## 3. Layout and spacing [M]

| Measure | Value |
| --- | --- |
| Screen | 440 × 956 pt (iPhone, @3x) |
| Page margin | **24 pt** left and right (431 of the measured left edges sit at 24 pt; full-width buttons are 392 pt = 440 − 2 × 24) |
| Floating surfaces | Bottom sheets inset **6 pt** from the screen edges; dialogs inset **16 pt**; toasts inset **8 pt** |
| Divider | 1 pt `#E3E9ED` between sections; 0.33 pt hairline (1 px) inside lists |
| List row, asset (title, subtitle, sparkline, pill) | **~80 pt** pitch [3, 64–68] |
| List row, search result | ~76 pt [19–20] |
| List row, label and value | **~56 pt** [4, 9, 45] |
| Grid of cards | 138 pt cards with ~12 pt gutters in horizontal carousels [12] |
| Bottom action bar | Account selector + 180 × 44 pt Trade button, floating above the tab bar [10, 73] |
| Tab bar | Floating glass bar at the bottom, five items; selected item sits on an 84 × 54 pt pill |

Spacing values seen repeatedly: 4, 8, 12, 16, 24, 32 [M, from component insets and gaps]. Treat
24 as the default outer margin and 16 as the default inner padding.

## 4. Shape [M]

| Token | Radius | Used on |
| --- | --- | --- |
| Small | **~7 pt** | Price pills, selected range tab, market cards, digest cards, builder chip |
| Medium | **~8 pt** | Selected filter chips |
| Large | **~9–12 pt** | Toast (9), dark promo card (9), account cards (11), Cortex suggestion rows (12), dialogs (12.5) |
| Sheet | **~32 pt** (continuous) | Floating bottom sheets |
| Full | height ÷ 2 | All buttons (44 pt → 22), outline pills, small Follow button (28 → 14), search field, chips, Gold chip, tooltips, avatars |

iOS uses continuous ("squircle") corners, which read slightly smaller than a circular radius when
measured on the diagonal; treat the values above as ±1 pt.

## 5. Elevation and overlays [M + O]

- **Flat by default.** Cards use a 1 pt `#E3E9ED` border, not a shadow.
- **Floating glass chrome.** The tab bar, header buttons and bottom action bar are translucent and
  float over content (iOS 26 style) [O].
- **Scrim** black at 60% behind sheets and dialogs.
- **Toasts and tooltips** are solid black.

## 6. Motion [M + A]

| Transition | Duration | Curve | Evidence |
| --- | --- | --- | --- |
| Bottom sheet, present | **~270 ms** | Strong ease-out, no bounce. Fitted `cubic-bezier(0.1, 0.3, 0.15, 1)` (two sheets, RMS error 0.003–0.009) | Recording 32.0 s, 50.2 s |
| Bottom sheet, dismiss | ~200–235 ms | Ease-in [I] | Recording 33.5 s, 55.1 s |
| Screen push | ~400 ms | iOS standard push: new screen slides in from the right, old one shifts left | Recording 39.3 s |
| Full-screen takeover | ~500 ms total | Panel slides up (~200 ms), then title and button rise and fade in (~200 ms), staggered | Recording 94.5 s |
| Chart range change | ~130–220 ms | Redraw | Recording 7–25 s |
| Checkbox and radio | — | House curve `cubic-bezier(0.17, 0.17, 0.1, 1)` | App Lottie files [A] |
| Spinner | 2 s loop | `cubic-bezier(0.33, 0, 0, 1)` | App Lottie files [A] |

**House feel [I]:** fast start, long settle, no bounce. Use `cubic-bezier(0.17, 0.17, 0.1, 1)` for
anything Robinhood-owned and ~270 ms for sheets.

## 7. Iconography [A + O]

- Robinhood's own v2 icon set: 179 icons, outline and filled, 16 / 20 / 24 pt (see the teardown).
- Tab bar icons at 24 pt, `#6A7278` unselected and black selected.
- Direction glyphs ▲ ▼ always accompany up and down colors, so direction never depends on color
  alone [O].
- Info glyph ⓘ after section titles opens an explanation [11, 14].

---

## 8. Components

Sizes are [M] unless marked. Each entry: anatomy, states seen, screenshots.

### Navigation and structure

| Component | Anatomy and specs | States seen | Refs |
| --- | --- | --- | --- |
| **Tab bar** | Floating glass bar, five 24 pt icons (Investing, Crypto, Search, Social, Account). Selected icon sits on an `#ECECEC` pill, 84 × 54 pt, fully rounded | Each tab selected | 1, 10, 11, 23, 43 |
| **Account cards** | Horizontal row of cards (~124 × 95 pt): account name 13 Bold, balance 15, change 12 Bold with ▲/▼. Selected card on `#F5F8FA`, radius ~11 | Expanded (cards) and collapsed (text tabs, 15 Bold, selected black, others secondary) | 1, 2–9 |
| **Header bar** | Glass circular back button left; glass cluster of action icons right. On scroll, the title collapses into the header with the live price ("$23.93 BMNR") | Expanded, collapsed | 73–81, 89 |
| **Large title** | 32 Display, left-aligned at 24 pt, with optional icon or emoji above | — | 45, 46, 98, 102 |
| **Section header** | 24 Display + "›" chevron when tappable; ⓘ for explanations. Lighter variant: 18 Bold + chevron | Tappable, static | 3–5, 11–14 |
| **Search field** | Pill, ~46 pt, magnifier icon, placeholder 18 Book secondary; Cortex sparkle button at the right. Focused: caret, clear ⓧ and "Cancel" text button | Idle, focused, typing | 11–22, 35–42 |
| **Outlined input** | Rectangle, 2 pt black border when focused | Focused | 103 |
| **Category tabs** | Text tabs 15; the selected one sits on an `#E2E8EC` chip, ~27 pt tall, radius 8 | — | 11, 18–22, 59–62 |
| **Underline tabs** | 18 Bold; selected black with underline, others secondary | — | 23, 29–34 |
| **Bottom action bar** | Glass "Individual ▾" account selector + accent Trade or Buy button (180 × 44) | Default, loading | 10, 73–81, 109 |

### Numbers and data

| Component | Anatomy and specs | States | Refs |
| --- | --- | --- | --- |
| **Value header** | 32 Display number; change line 13 Bold in accent with ▲/▼, then period ("Today", "Past week", "All time"); optional second line ("Overnight") | Up, down | 1, 2, 7, 10, 43, 73 |
| **Line chart** | Accent stroke ~2 pt, dotted previous-close baseline, end dot. Scrubbing shows a vertical line and a time label, and the header number follows the finger | Up, down, scrubbing, empty (offline: baseline only) | 1, 73, 109; recording 6 s |
| **Range selector** | LIVE (with dot), 1D, 1W, 1M, 3M, YTD, 1Y, ALL; 13 Bold accent. Selected = accent-filled chip ~31 × 21, radius 7, white text. Gear or "Advanced" at the end | Each range selected | 1, 2, 7, 73, 109 |
| **Asset row** | Ticker 15 Bold, subtitle 13 secondary (shares or name), sparkline in the middle, price pill on the right. ~80 pt | Up, down | 3, 4, 6, 64–68 |
| **Price pill** | Accent fill, 34 pt tall, radius ~7, white 15 text. Variant without a pill: accent text only [67] | Up, down | 3–6, 64–68 |
| **Value row** | Label 15 left, value 15 right, optional ⓘ or chevron. ~56 pt | — | 4, 9, 76 |
| **Stats grid** | Two or three columns; label 13 secondary, value 15 or 18 | — | 74, 75, 109–110 |
| **Market card** | 138 × 186, white, 1 pt `#E3E9ED` border, radius ~7: name 15 Bold, sparkline, value, change 12 Bold | Up, down | 12, 13, 60, 61 |
| **Mini market card** | Short-term market with a two-color progress bar and countdown | — | 11, 61, 64 |
| **Event card** | Two outcomes with logos, percentages and a split bar | Live, upcoming | 12, 13, 62, 63 |
| **Heatmap** | Tiles in up and down tints; ticker 11 Bold, change 11 | — | 11, 60 |
| **Mover chip** | Bordered pill (~38 pt): ticker and change | Up, down | 11, 61, 64 |
| **Charts, financial** | Bars in accent colors, legend dots, Quarterly/Annual segmented control | — | 78, 79 |
| **Activity row** | Title 15 ("QQQ market buy"), date 13 secondary with an agent glyph when an agent placed it, amount right, detail right in 13 secondary, chevron | — | 7, 9, 81 |
| **Notification row** | 48 pt black circle avatar with logo or ticker, unread dot, title 15 Bold, preview, time right | Unread, read | 46 |
| **News item** | Source 13 Bold + time, headline 15, thumbnail right, related tickers 13 Bold in accent | — | 15, 16, 76, 77 |
| **Empty data** | "—" in place of a value; dotted-underlined terms open definitions | — | 110 |

### Actions and inputs

| Component | Anatomy and specs | States | Refs |
| --- | --- | --- | --- |
| **Button, accent** | 44 pt pill, accent fill, white 15 Bold. Full width 392 or half 180 | Default, loading (spinner replaces label) | 10, 27, 73–81, 105, 109 |
| **Button, black** | 44 pt pill, black fill, white 15 Bold. Neutral actions: Done, Add alert, Find products, Go back, Dismiss | Default | 43, 58, 82, 99, 102, 104 |
| **Button, outline** | 44 pt pill, white, 1 pt border, black 15 Bold | Default | 50, 74, 47–48 |
| **Button, disabled** | 44 pt pill, `#E3E9ED` fill, white label | Disabled | 83 |
| **Button, small** | 28 pt pill, black, white 13 Bold ("Follow") | Default | 30, 37 |
| **Text button and link** | Accent 13–15 Bold; underline (sometimes dotted) for links in body text | — | 4, 6, 74, 105 |
| **Icon button** | Glass circle ~44 pt with a 24 pt icon | — | 73–81 |
| **Floating action button** | Black circle with "+" | — | 23, 29–34 |
| **Chip, bordered** | ~38 pt pill, 1 pt `#E3E9ED` border, optional leading icon or logo, 13–15 text | — | 14, 18, 61, 80 |
| **Sort chip** | Bordered pill with "Sort by ▾" | — | 98, 102 |
| **Quick amount chip** | Outlined accent pill with accent text ("$1", "$10", "$100") | — | 97 |
| **Segmented control** | `#E3E9ED` track ~37 pt, white thumb with 2 pt inset, 13 Bold | Each segment | 78, 79, 94 |
| **Toggle** | iOS switch, accent green when on | On, off | 8, 106, 107; recording 32 s |
| **Radio list** | Rows with a radio at the right, black filled dot when selected; in a sheet with a black Done button | Selected, unselected | 84, 85 |
| **Checkbox list** | Rows with square checkboxes; black check when selected | Checked, unchecked | Recording 50–55 s |
| **Add / added marker** | 19 pt circle: outlined "+" in accent, filled accent check when added | Add, added | 18–22 |
| **Number keypad** | 3 × 4 grid, digits 24+ pt; accent in order entry, black elsewhere; "." and "←" | — | 83, 97 |
| **Amount entry** | Huge Display number with superscript "$", available balance line, quick amount chips | Empty ($0), value | 97, 108 |
| **Form row** | Label left 15, value right with ⇅ or chevron; small secondary hint under the label ("Last: $23.93") | — | 83–85 |
| **Chat input** | ~57 pt pill, placeholder "Ask Cortex…", mic icon; stop button while answering | Idle, typing, answering | 49–56 |
| **Swipe to submit** | Full-bleed accent bar at the bottom, ~111 pt, "⌃ Swipe up to submit"; order summary paragraph above with "Refresh" link | Ready | 108 |
| **Trade menu** | Stack of accent pills (Trade options, Ladder, Sell, Buy) above an outlined close button, over a white scrim | Open | 88 |

### Overlays and feedback

| Component | Anatomy and specs | Refs |
| --- | --- | --- |
| **Bottom sheet** | Floating, 6 pt from the edges, ~32 pt corners, black 60% scrim. Title 21 Display Medium centered; content rows; black or accent button at the bottom | 27, 56, 69, 70, 84, 85, 100–101, 104 |
| **Dialog** | Centered white card 408 wide, radius ~12, title 21 Display Medium, body 15, primary button (accent or black) + text button | 58, 105 |
| **Full-screen takeover** | Black-to-white hero with image, title in serif display (Martina Plantijn), body, black Continue; close ⓧ top left | 94; recording 94 s |
| **Toast** | Black, 424 × 54, radius ~9, check icon, 15 white text, accent "Undo" | 71; recording 57 s |
| **Tooltip** | Black bubble, white 13 text, points at its anchor | 95 |
| **Promo card** | Image or neon panel left, eyebrow with icon, body, accent link, close ×, pager "1/5" | 1–3, 5 |
| **Dark promo card** | `#0D0B08` card, radius ~9, gold-and-white type | 46 |
| **Empty state** | Line illustration or none; 21 Display Medium title ("Feels a little empty in here…"), 13 body, black CTA | 99, 102 |
| **Loading** | Spinner inside the button; chart area empty with a baseline; values as "—" | 109, 110 |
| **Disclosure block** | 13 secondary paragraphs at the end of a page, links in bold underline | 6, 68, 81 |

### Cortex (AI) [O]

| Component | Anatomy | Refs |
| --- | --- | --- |
| Entry | Close ⓧ, "Cortex" title, compose and menu icons; "Portfolio at a glance" hero with outline "Full analysis" pill; Trending rows on `#F5F8FA`, radius ~12 | 49, 50 |
| User message | Right-aligned `#E3E9ED` bubble, 15 text | 51–53 |
| Thinking | "••• Gathering information" in secondary | 51 |
| Answer | 15 text with bold, underlined tickers; embedded comparison chart with its own range selector; bullet list | 52–54 |
| Sources | Overlapping source logos + "11 sources" chip; opens a sheet of sources | 54–55 |
| Follow-ups | "Follow up" label, rows of suggested prompts | 54 |
| Disclaimer | "AI-powered, not advice ⓘ" under the input | 51–54 |
| Feedback | Thumbs up/down; "What went well?" checkbox sheet; toast | Recording 47–57 s |

### Domain-specific (not for reuse) [O]

Options strategy builder [89–93], options chain [95], order ladder [96], advanced candlestick chart
[86–87], social feed and profile [23–37], sports and prediction markets [62–63].

---

## 9. System rules

These are the rules a new screen has to follow to feel native. [O] unless marked.

1. **The accent follows the market.** Green `#00C805` when what's in view is up, orange-red
   `#FF5000` when it's down. That applies to the chart, the selected range, change text, links and
   accent buttons on the page [M]. Buy is always green and Short always orange.
2. **Black for neutral, accent for money.** Black buttons confirm, dismiss and navigate. Accent
   buttons move money or open trading. Each screen has at most one accent button. Exception: inside
   an asset or collection context the sheet's Done can take the accent (sort sheet on a crypto list,
   screens 69–70).
3. **Numbers lead.** The value is the largest thing on the screen (32 Display), with the change
   directly beneath it in accent and a ▲/▼ glyph.
4. **Never color alone.** Every up or down color has a ▲/▼ or sign next to it.
5. **Commit with friction.** Orders are confirmed by swiping up on a full-width accent bar, under a
   plain-language order summary [108].
6. **One primary action, pinned.** Trading screens pin the account selector and one accent button
   above the tab bar.
7. **Flat and bordered.** Cards use a 1 pt `#E3E9ED` border, not shadows. Only floating chrome is
   translucent.
8. **Two text colors.** Black and `#6A7278`. No other grays for text; tertiary information uses
   `#B4BDC2` only on controls and chart baselines.
9. **Links take their context's color.** Accent and underlined in product contexts (Deposit cash,
   View details, Full disclosure on an asset page); black, bold and underlined for neutral actions and
   general disclosures (Show more, Create, Learn more).
10. **Explain in place.** ⓘ after titles and dotted-underlined terms open definitions; disclosures sit
   at the bottom of the page in 13 secondary text.
11. **Missing values show "—"**, never zero.
12. **Sentence case**, short labels, no exclamation marks; empty states are friendly but brief
    ("Feels a little empty in here…").
13. **AI is labeled.** Cortex content carries "AI-powered, not advice", visible sources and
    feedback controls.
14. **Sheets float.** Sheets sit 6 pt off the edges with large rounded corners, over a 60% scrim;
    dialogs are centered cards; confirmations are black toasts with an Undo.

---

## 10. Proposed changes to our Figma library

Not applied yet. This is the list for review.

### Colors

| Variable now | Value now | Measured | Change |
| --- | --- | --- | --- |
| `color/red/500` (accent down) | `#EF3805` | `#FF5000` | Update |
| `color/gray/600` (text/secondary, icon/default, chart/baseline) | `#5D6261` | `#6A7278` | Update |
| `color/gray/200` (border/default) | `#E2E5E4` | `#E3E9ED` | Update |
| `color/gray/300` (border/control) | `#B3BCC1` | `#B4BDC2` | Update (screenshots are the rendered truth) |
| `color/gray/25` (bg/surface-soft) | `#FBFBFB` | `#F5F8FA` | Update |
| `color/gray/100` (bg/selected) | `#E8E8E8` | `#ECECEC` | Update |
| `color/slate/100` (bg/chat-user) | `#DFE4EA` | `#E3E9ED` | Point `bg/chat-user` at the border primitive; delete `slate/100` |
| `color/gold/200` (bg/gold) | `#FAD68C` | `#FFE2A5` | Update |
| `color/gray/50` (bg/surface-muted) | `#F4F6F7` | not observed | Keep, flag as unverified |
| — | — | `#E2E8EC` | Add `bg/chip-selected` |
| — | — | `#E5F9E6` | Add `bg/positive-subtle` (green 10%) |
| — | — | black 60% | Add `bg/scrim` |
| — | — | `#0D0B08` | Add `bg/promo-dark` (optional) |
| `bg/accent`, `text/accent` | fixed red | green or orange by direction | Add a **Market** mode (Up, Down) so screens can switch the accent |

### Typography

| Style now | Change to |
| --- | --- |
| Display/Balance 32/38 Regular | 32/42 **Display Medium** |
| Title/Section 24/30 Regular | 24/31.5 **Display Medium** |
| Title/Hero 22/28 Regular | Remove (22 pt is not used) |
| Headline 17/22 SemiBold | **18/28 Bold** |
| Body 15/20 Regular, Medium, Semibold | 15/23.5 **Book and Bold** only |
| Caption 13/18 Regular, Medium, Semibold | 13/20.5 **Book and Bold** only |
| Footnote 12/16 Regular | 12/19 **Bold** (plus Book) |
| — | Add **Micro 11/17 Bold** |
| — | Add **Input 18/28 Book** |
| — | Add **Title/Modal 21/27.5 Display Medium** (sheets, dialogs, empty states) |

The typeface stays DM Sans standing in for Capsule Sans. Map Book → Regular and Bold → Bold, and
use DM Sans Medium for Display Medium.

### Shape and spacing

- `radius/sm` 6 → **7**; add `radius/sheet` **32**.
- Spacing scale is already right (2–40); confirm 24 as the page margin in frames.

### Components to add or rebuild

- Rebuild **Button** as Style = Accent, Black, Outline, Disabled; Size = Large (44), Small (28);
  State = Default, Loading. The current set has Primary, Inverse, Secondary and Text.
- Add: Range selector states, Segmented control, Toggle, Category tabs, Underline tabs, Bottom sheet,
  Dialog, Toast, Tooltip, Empty state, Swipe to submit, Number keypad, Amount entry, Form row,
  Bordered chip, Add/added marker, Notification row, Activity row (with agent glyph).

## 11. Coverage review (second pass, 2026-10-21)

Every screenshot was re-read at full point size (four per sheet instead of twelve), plus the two
recording sheets skipped earlier. The first pass had missed these.

### Corrections

- **Tab bar icons were wrong.** The app's icons are bold and mostly filled: an area chart with a line
  above it (Investing), a ₵-style coin (Crypto), a heavy magnifier, **three interlocking rings
  (Robinhood Social)** and a filled person. Unselected `#6A7278`, selected black. Settings is a gear.
- **Down price pills followed the Market accent by mistake.** An asset's own direction is fixed:
  new `bg/negative` (`#FF5000`) for pills, heatmaps and trade P&L; `bg/accent` stays for the screen's
  direction.
- **Top mover arrow** is ↗ when up. **Portfolio Digests** is its own card kind (Cortex icon).
- **Promo card** has a Robin Neon panel, a star eyebrow and a stacked deck (next card peeks 8 pt).
- **Radio** comes in green (Lottie) and black (selection sheets, 84–85).
- **FAB** is `#3A3A3A`, not black.
- **Sort sheet Done** can be accent (rule 2); **links** follow context (rule 9).

### New measurements [M]

| Element | Value |
| --- | --- |
| Section band | 8 pt `#F5F8FA`, full bleed (10, 37) |
| Letter avatar | `#E5F9E6` fill, `#009B04` letter (23) |
| FAB | `#3A3A3A`, 52 pt (23) |
| Info badge | `#F5F8FA` pill, Footnote/Bold black ("4% APY with Gold", 4) |
| Outline price pill | white, 1 pt green or orange border (6) |
| Chart series | teal `#68B3BE`, yellow `#FFC657`, amber `#D26E00`, blue `#007FF5` (52) |
| Allocation | crypto `#F0AAA5`, stocks `#89C6FF`, ETFs `#997AEC`, cash `#FFC657` (44) |
| Heatmap tints | up/down color at ~20, 40–45, 55–60, 90–100% (11, 60) |
| Earnings estimate dot | down color at 40% (59) |
| Banner, chat bubble, live score panel, filled trade card | `#F5F8FA` (47, 62, 86, 32) |
| Area chart fill | accent at ~6–8% fading to 0 (43) |

### Components added to the Figma library

- **Icons (25):** bell, bell-plus, check-circle (filled), share, more, sliders, trash, pencil,
  x-circle, bolt, eye, repost, comment, arrow-up-right, arrow-up, arrow-down, shuffle, expand,
  chevron-updown, plus-circle, star, chart-line, chart-bars, verified, flip.
- **Core:** InfoBadge, TextLink, GlassButton (icon, pill, cluster, accent cluster), FAB, Avatar
  (letter, ticker, image; follow badge), PageControl, OrderChip, CircleButton, IconChip, TickerChip,
  Chip Black, PricePill Outline, Radio Black.
- **Cards:** InsightCard (Digest, Top mover), EarningsCard, EventCard (live, upcoming),
  MiniMarketCard, HeatmapCard, NoteCard, CompanyCard, TradeCard (outline, filled), EmbeddedAssetCard,
  ChartCard, OptionCard, DarkPromoCard.
- **Rows & Lists:** SettingRow (toggle, toggle + description, status), MenuRow, AgentRow,
  EarningsRow, NewsRow, SearchResultRow (add, added, plain, recent, prompt, person), AlertRow,
  EconomicEventRow, CreateRow, SectionBand, ReactionBar, SocialPost, CommentRow, AccountSummaryRow,
  AllocationRow, MessageBubble, DateSeparator, SourceRow, StatCell, ProfileStats.
- **Navigation:** HeaderBar (7 kinds), LargeTitleHeader, CollectionHero, TabStrip, SearchField
  (idle, focused, outlined, rectangle), AccountCard (selected, default, not opened), DateScroller,
  DropdownTitle.
- **Cortex:** DigestSection, EventDateRow, FeedbackBar, PastChatRow.
- **Overlays:** ActionSheet, DarkPromoSheet, AssetSheet, SourcesSheet, InlineBanner.
- **Inputs:** OrderReview.
- **Charts & Trading (new page):** AreaChart, AllocationBar, BarChart, DivergingBars, ComboChart,
  DepthBar, LadderRow, ChartTypeToggle, ChartChips (Advanced, interval, price tag), StrategyButton,
  StrategyCard, ChainPill.

### Still approximate

- The Social knot is drawn as three overlapping rings; the app's version weaves over and under.
- Illustrations, logos and photos are placeholders (owner-supplied assets only).
- Candlestick chart, full options chain and ladder screens are represented by their parts, not as
  whole components.

### Characters: Robin Hood front (fidelity pass, 2026-10-21)

- **The Robin Hood cat has a second, front-facing sprite** (24 × 34 art pixels, versus 16 × 25 for
  the side-view milestone cat). It comes in an animated asset: Idle and Blink alternate every 200 ms,
  and a separate walk frame moves only the feet. Added as `Cat/Robin Hood Front`
  (`State=Idle | Blink | Walk 1`) on the Characters page.
- **The side-view cat also has a larger walk sprite** (22 × 33): a four-step cycle A, B, A, C at
  200 ms where only the legs move. Added as `Cat/Robin Hood Side` (`State=Walk A | Walk B | Walk C`).
  So the app ships the Robin Hood cat at two sizes: a small milestone sprite and larger animated ones.
- **Motion [A]:** the character animation is frame-by-frame at 200 ms with no easing, unlike the
  eased UI motion in §6. The idle loop is a blink only; the body doesn't move.

### Home & accounts (fidelity pass, 2026-10-21)

- **List tiles are 48 × 64**, not square, everywhere under Lists (create row and every list row).
- **The connected-agent row has two forms.** On the agent account it's now a plain link row (logo,
  name, chevron, 56 pt) that opens the agent's settings; disconnecting moved to Settings › Manage
  agents (trash icon). The recording (2026-10-07) showed an inline Disconnect link instead.

### Search & Discover (fidelity pass, 2026-10-22)

- **Row tiles always sit 16 pt before the text** (create row, list rows, screener rows).
- **Curated collections list prices as plain text, not pills:** Regular 18 in the positive green,
  with "✓ quantity" under the name when you hold it (screen 67). Discover and watchlist rows use pills.
- **Screener rows** use a coloured 48 × 64 illustration tile per screener (green for price jumps,
  yellow for dips, cream for earnings).

### Social (fidelity pass, 2026-10-22)

- **Social floats some things at a 16 pt inset, not the 24 pt gutter:** the suggested-post carousel
  and the comment composer.
- **Suggested posts are fixed-height cards (288 pt)** that cut long content off under a white fade,
  so every card in the carousel is the same size.
- **The composer's send button is disabled grey** (`gray/300` at 70%) until there's text.

### Search people (fidelity pass, 2026-10-22)

- **People and politician rows put the name 8 pt after a 36 pt image**, closer than list tiles (16).
- **Politician rows differ from people rows**: a square-cornered photo (radius 4, unlike people's
  circles) and a small grey robot badge after the name, the same glyph used for agent-placed orders.
  What the badge means isn't shown on screen (likely an automated or disclosure-fed account; unverified).

### Portfolio, Menu, Notifications, Inbox (fidelity pass, 2026-10-22)

- **Inbox senders carry a colour ring**: the 48 pt (list) and 40 pt (conversation header) black
  avatars sit on a circle of the sender's colour offset about 2 pt down and right, so each sender is
  recognisable by colour as well as logo.
- **Unread notifications are bold throughout** (title, time and preview), with the green dot. Every row
  in the screenshots was unread, so the read state (regular weight) is inferred, not observed.

### Cortex (fidelity pass, 2026-10-22)

- **The Cortex title is regular weight**, not bold, unlike most screen titles.
- **The header changes with context**: a new chat shows only close and menu; once a conversation
  exists, a compose button joins the menu in one glass cluster.
- **The working indicator is the Cortex mark itself** (three dots, middle one larger), not a generic
  spinner, followed by a plain-language status.

### Lists & collections (fidelity pass, 2026-10-22)

- **Sorting and choosing are different sheets.** A sort sheet marks the active key with a direction
  arrow and confirms with the accent Done; a selection sheet uses radios and a black Done.
- **Toasts bold the objects they name** ("Removed **Tradable crypto** from **Following**").
- **Create options are illustrated cards**, not rows: a coloured art panel, bold title, one-line
  description.

### Stock detail (fidelity pass, 2026-10-22)

- **The asset title block sets the name and the price at the same large size**, one after the other,
  with the ticker as a small bold label above, so the price reads as part of the title.
- **Crypto pages name the provider in the label line** ("XRP · Robinhood Crypto"), the same
  "offered by" attribution as the Crypto sections elsewhere.

### Alerts (fidelity pass, 2026-10-22)

- **Selection sheets use black radios** with hairlines between rows; green appears only where money
  or direction is involved (the trigger arrows: green rises, orange falls, a neutral shuffle for
  crosses).
- **Form rows come in two kinds**: pickers end in a light grey up/down chevron (they open a sheet);
  inputs show a light grey placeholder and a hint whose number is bold.

### Trading & options (fidelity pass, 2026-10-22)

- **Trade opens a stacked menu, not a sheet**: accent pills rise above the action bar and the Trade
  button itself turns into an outlined ✕ to close it.
- **The advanced chart swaps the title for a search pill** that carries the ticker, price and change
  (the search icon suggests it switches symbols in place; not tested).
- **The ladder leads with your own position** (day P&L, total return, pending orders) before the
  order book.

### Settings (fidelity pass, 2026-10-22)

- **Status lines are green whether they read "Enabled" or "Disabled"**: the colour marks the line as a
  status, not its value, so the word carries the state. (Worth noting for the thesis: colour alone
  doesn't tell you the setting is off.)

### Characters (second cycle, 2026-10-22)

- **The front-facing Robin Hood cat appears on the web as well as in the app**: on what looks like
  Robinhood's website it peeks over the corner of the milestone-reward table. The animated front
  sprites (blink, walk) probably come from there. Source of the web screenshots is inferred from
  their macOS capture, not confirmed.

## 12. Not covered

- Dark mode (out of scope by choice).
- Robinhood Agents setup and approval screens (not yet rolled out to the capture account); the
  safety controls screen [8] and agent activity [7, 9] are covered.
- Pull to refresh and keyboard motion; letter-spacing (assumed default tracking).
- Exact continuous-corner radii (±1 pt).
