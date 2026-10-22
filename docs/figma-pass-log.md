# Figma fidelity pass log

One entry per pass over the Robinhood screenshots and recordings. Each pass compares one screen
group with the Figma library (file `3hxTnvbUjczlAeyimq2tGt`) and fixes real differences. Passes start
at least 35 minutes after the previous pass's last edit, so Figma has saved an autosave version in
between (it saves after 30 minutes without edits). Restore any earlier state from File › Show version
history.

## Screen groups

| Group | Screenshots | Last pass |
| --- | --- | --- |
| Home & accounts | 1–10 | 2026-10-21 (fidelity pass) |
| Search & Discover | 11–22, 59–68 | 2026-10-22 (fidelity pass) |
| Social | 23–37 | 2026-10-22 (fidelity pass) |
| Search people | 35–42 | 2026-10-22 (fidelity pass) |
| Portfolio, Menu, Notifications, Inbox | 43–48 | 2026-10-22 (fidelity pass) |
| Cortex | 49–58, recording 39–57 s | 2026-10-22 (fidelity pass, screenshots only) |
| Lists & collections | 67–71, 98–104 | 2026-10-22 (fidelity pass) |
| Stock detail | 73–81, 109–110 | 2026-10-22 (fidelity pass) |
| Alerts | 82–85 | 2026-10-22 (fidelity pass) |
| Trading & options | 86–97, 105, 108 | 2026-10-22 (fidelity pass) |
| Settings | 106–107 | 2026-10-22 (fidelity pass) |
| Characters | Invite friends screenshots (13:47), `blink.gif`, `walk-1.png`, `small-walk.gif` | 2026-10-22 (fidelity pass, no changes) |

## Passes

### 2026-10-21 — Coverage review (all groups)

Full-size re-read of all 108 screenshots and the recording. Fixed the tab icons, the Settings gear,
the Top mover arrow and the promo card; moved down price pills to `bg/negative`; added about 70
components and 25 icons. Details in `robinhood-design-system.md` §11.

Still approximate: the Social knot (no over/under weave), placeholder logos and illustrations, the
candlestick chart, and the full options chain as a whole screen.

### 2026-10-21 — Characters

Added the **Characters** page from three new screenshots of the Invite friends milestones. Each
character was rebuilt pixel for pixel: the sprite's pixel grid was detected (5.56 screen px per art
pixel), one colour sampled per cell, and each colour drawn as one vector (1 art pixel = 4 pt). 20
components: Daisy ($50, 1 friend); Sunflower, Cream, Silver, Tabby, Robin Hood ($150, 3 friends);
Tulip, Grey, Lilac, Cocoa ($800, 10 friends); Poppy, Olive, Taupe, Ginger, Butter ($4,000, 50
friends); Bluebell, Blue, Wheat, Sand, Slate ($10,000, 200 friends). SVG files are in
`design-references/robinhood/characters/` (gitignored, brand art).

Still approximate: Slate is faded because the carousel fades out at the screenshot's right edge;
a few cells where cats overlap (third cat / Robin Hood) may differ by a pixel.

### 2026-10-21 — Characters: Robin Hood front (new files)

Group: **Characters**, from the two new files `blink.gif` (4 frames, 200 ms each) and `walk-1.png`
(192 × 272). Both are the same front-facing Robin Hood cat on an exact pixel grid (24 × 34 art pixels),
a different pose from the side-view in-app `Cat/Robin Hood`, which isn't changed.

Fixes:
- Added the component set **`Cat/Robin Hood Front`** (`347:87`) with `State=Idle | Blink | Walk 1`,
  in a new tier-style frame "Robin Hood · front" (`347:83`) below the 200 friends tier. Same convention
  as the other characters: 4 pt per art pixel, one vector per colour named by its hex, transparent.
- Idle and Blink come from the GIF (they differ only in two 4 × 4 eye blocks); Walk 1 comes from
  `walk-1.png` and differs from Idle only in the feet (5 cells). Cell-for-cell match against both
  sources.

Still approximate: the ground shadow under the GIF's cat is left out, and so is the Tulip it stands
beside (that's `Flower/Tulip`). Only one walk frame exists, so the walk cycle is incomplete.

### 2026-10-21 — Characters: Robin Hood side walk (new file)

Group: **Characters**, from the new file `small-walk.gif` (4 frames, 200 ms each, played A, B, A, C).
It's the Robin Hood cat walking in side view at 22 × 33 art pixels, more detailed than the in-app
milestone sprite `Cat/Robin Hood` (16 × 25), which isn't changed.

Fixes:
- Added the component set **`Cat/Robin Hood Side`** (`348:93`) with `State=Walk A | Walk B | Walk C`,
  in a new tier-style frame "Robin Hood · side walk" (`348:89`) below the front frame. Same convention:
  4 pt per art pixel, one vector per colour, transparent. Frames differ only in the legs (bottom 4 rows).

Still approximate: the bluebell plant behind the cat and the ground shadow are left out. The plant's
stem uses the cape's greens, so the cat was separated by column (the stem never crosses column 12);
the cape's back edge was checked visually against the GIF.

### 2026-10-21 — Home & accounts (1–10)

Compared screenshots 1–10 at point size with AccountTab/AccountCard, PortfolioHeader, RangeSelector,
ValueRow, InsightCard, PromoCard, AssetRow, InfoBadge, CreateRow, ListGroupHeader, DiscoverCard,
ActivityRow, AgentConnectionRow, AgentRow and BottomActionBar.

Fixes:
- **ListGroupHeader tile 64 × 64 → 48 × 64** in both variants (measured 47–48 × 63 on screens 5–6;
  the same tile as `CreateRow`).
- **AgentConnectionRow is now a set** (`349:241`) with `Action=Disconnect | Chevron`. Chevron is the
  current account-screen form on screen 7 ("✳ Claude ›", 56 pt, no divider). The existing instance
  stays on Disconnect. Rows & Lists items below it were moved down 120 pt to make room.

Checked and matching: ActivityRow (agent glyph after the date), AgentRow (screen 8), ValueRow,
BottomActionBar, ListGroupHeader toggle.

Still approximate: the agent logo in AgentConnectionRow is the neutral placeholder (the app shows
Claude's mark, unboxed, 16 pt); the 3D illustrations in the Automate tiles are placeholders;
ValueRow has no subtitle form, so the Recurring investments row ("BTC weekly buy / Next on Oct 26",
screen 4) has no matching component yet.

### 2026-10-22 — Search & Discover (11–22, 59–68)

Compared all 22 screenshots at point size with SearchField, CategoryTab, MiniMarketCard, TickerChip,
HeatmapCard, MarketCard, EventCard, EarningsRow, IconChip, NewsRow, SearchResultRow, TabStrip,
CollectionHero, MenuRow, AssetRow and CreateRow.

Fixes:
- **CreateRow gap 12 → 16** (the label starts at x = 88 after the 48 pt tile, screens 5 and 14).
- **New `ScreenerRow`** (Rows & Lists): 48 × 64 illustration tile, title, two-line description,
  chevron, 80 pt plus a hairline (screen 14, Stock screeners).
- **New `CollectionRow`** (Rows & Lists): name, "✓ quantity" in primary, price as Regular 18 text in
  `text/positive`, no pill or sparkline (screen 67, Tradable crypto).
- **New `Icon/check`** (Icons, `356:2`), cloned from chevron-right so it shares the 1.75 round stroke.

Checked and matching: MiniMarketCard, HeatmapCard, MarketCard, CategoryTab, TabStrip, CollectionHero.

Still approximate: the large live-game card on Sports (screen 62: score panel, team bar, two team
buttons in team colours) has no component yet; EventCard's team bars use placeholder colours and
equal halves, where the app splits them by probability in team colours; futures tickers' grey
contract suffix ("/MET V26") isn't modelled in AssetRow; screener tiles are placeholder fills.

### 2026-10-22 — Social (23–37)

Compared screenshots 23–37 at point size with SocialPost, ReactionBar, CommentRow, TradeCard,
EmbeddedAssetCard, NoteCard, FAB, Avatar, PageControl, ProfileStats and SearchResultRow (Person).

Fixes:
- **New `SuggestedPost`** (Cards): the "Based on your interests" carousel item. Label, account row
  (24 avatar, Headline handle, black Follow), a 408 × 288 card (1 pt border, radius 16, padding 16)
  whose content is cut off under a white fade, "N Reactions · N Comments", and PageControl
  (screens 29–30, 32–33). Inset 16, not 24.
- **New `CommentComposer`** (Inputs): the floating "Share your thoughts" pill, 408 × 56, radius 28,
  Shadow/Floating, with a 32 pt send circle in `gray/300` at 70% (measured `#CAD0D3`) and a white
  arrow-up (screens 24–26, 31). Until now it was only described in CommentRow's description.

Checked and matching: SocialPost, ReactionBar, TradeCard (outline and filled), EmbeddedAssetCard,
ProfileStats, FAB.

Still approximate: CommentRow has no thread line from the avatar down to "Show N replies", and no
empty-reaction state (outline heart, screen 31); the composer's focused state (green caret, screen
26) isn't a variant; the full-screen image viewer (screen 28) and the P&L bar card inside a
suggested post (screen 33) aren't modelled as components.

### 2026-10-22 — Search people (35–42)

Compared screenshots 35–42 at point size with SearchField (Outlined), CategoryTab and the
SearchResultRow variants (35–37 were also covered by the Social pass).

Fixes:
- **SearchResultRow Person: gap 12 → 8** (36 avatar ends at x = 60, name at x = 68; screen 36).
- **New `SearchResultRow` Kind=Politician**: 36 rounded-square photo (radius 4), name, then a 20 pt
  `gray/200` bot badge 8 pt after it (screen 42, Politicians tab). Rows & Lists items below the set
  moved down 68 pt.

Checked and matching: Plain rows for Stocks & ETFs, Crypto, Market Indexes and Prediction markets
(name over symbol or category, no marker), CategoryTab scrolling row, outlined search field.

Still approximate: the badge uses `Icon/agent`; the app's glyph is a filled robot head. Photos are
placeholders.

### 2026-10-22 — Portfolio, Menu, Notifications, Inbox (43–48)

Compared screenshots 43–48 at point size with HeaderBar (Overview), PortfolioHeader, ChartTypeToggle,
AreaChart, RangeSelector, AccountSummaryRow, AllocationBar, AllocationRow, MenuRow, LargeTitleHeader,
DarkPromoCard, NotificationRow, MessageBubble and DateSeparator.

Fixes:
- **NotificationRow Unread**: time and preview now Caption/Bold primary (they were Caption/Regular,
  time in secondary). Both states' avatars get the **offset ring**: a hard 2 pt drop shadow in the
  sender's colour, bound to `bg/positive` by default (screen 46: green Robinhood, orange BTC, yellow QQQ).
- **AccountSummaryRow**: the "⌄" text character after the group name is now an `Icon/chevron-down`
  instance, 14 pt, `gray/300` (screen 43).
- **New `HeaderBar` Kind=Conversation** (Navigation): back, centred 40 pt sender avatar with the same
  ring, name (Body) below, hairline under; a hidden gear button for conversations with settings
  (screens 47–48). Navigation items below the set moved down 89 pt.

Checked and matching: MenuRow, LargeTitleHeader, DarkPromoCard, MessageBubble (incoming, with action,
outgoing), AllocationRow, AccountSummaryRow Connect, ChartTypeToggle.

Still approximate: sender logos (Robinhood feather etc.) are text placeholders; the Menu screen's
gold profile avatar (screen 45) isn't a component; the "›" after a sender name (screen 48) isn't modelled.

### 2026-10-22 — Cortex (49–58)

Compared screenshots 49–58 at point size with the Cortex page (ChatHeader, ChatBubble, ChatInput,
SuggestionChip, FollowUpRow, ThinkingIndicator, SourcesChip, GlanceCard, Disclaimer, PastChatRow),
ComboChart, SourcesSheet and Dialog. The recording (39–57 s) wasn't re-viewed this pass.

Fixes:
- **ChatHeader title Body/Bold → Body/Regular** (screens 49–56).
- **ChatHeader is now a set** (`368:27`) with `Context=Chat | Home`. Home (new chat, screens 49–50,
  58) has close and a single 44 pt menu button, no compose; Chat keeps the compose + menu cluster.
  Cortex page items below moved down.
- **ThinkingIndicator**: the single dot icon is now the Cortex three-dot mark (4 / 5 / 4 pt), and the
  status is Body/Regular secondary ("Gathering information"), 12 pt after the mark (screen 51).

Checked and matching: ChatInput (Empty, Streaming), SuggestionChip, FollowUpRow, ChatBubble (User).

Still approximate: the thinking dots' animation isn't modelled; ChatInput has no focused state
(caret, keyboard up, screens 50, 56); the dotted background behind the glance on Cortex home
(screens 49, 58) isn't a component.

### 2026-10-22 — Lists & collections (67–71, 98–104)

Compared screenshots 69–71 and 98–104 at point size (67–68 were covered in the Search & Discover pass;
100 is excluded) with BottomSheet, Toast, EmptyState, ActionSheet, CollectionHero, CollectionRow,
HeaderBar (Close + title), SearchField (Rectangle) and the Lists rows.

Fixes:
- **BottomSheet is now a set** (`371:65`) with `Kind=Select | Sort`. Sort (screens 69–70) drops the
  radios: the selected row shows an arrow-down in the accent colour for the sort direction, rows are
  separated by hairlines, and Done is the accent button. Select keeps radios and the black Done.
- **Toast**: "Tradable crypto" and "Following" are now Body/Bold inside the regular message (screen 71).
- **New `ChoiceCard`** (Cards): the option cards in the Lists create sheet: 378 × 100, 1 pt border,
  radius 8, 87 pt illustration panel, Body/Bold title, Caption description (screen 101).

Checked and matching: EmptyState, ActionSheet, CollectionHero, CollectionRow, SearchField Rectangle.

Still approximate: the user-list header (emoji, Large title, "N items", outlined "Sort by ⌄" chip;
screens 98, 102) is assembled from parts, not a component; the line-art empty state for Options
watchlist (screen 99) uses a placeholder illustration; ChoiceCard art is a placeholder fill.

### 2026-10-22 — Stock detail (73–81, 109–110)

Compared screenshots 73–81 and 109–110 at point size with HeaderBar (Asset collapsed), RangeSelector
and ChartChips (Advanced), DigestSection, StatCell, Button (Outline, Loading), DepthBar, BarChart,
DivergingBars, SegmentedControl, NoteCard, ComboChart, IconChip, CompanyCard, NewsRow, ActivityRow and
BottomActionBar.

Fixes:
- **New `AssetHeader`** (Navigation, `373:167`) with `Kind=Stock | Crypto`: ticker (Footnote/Bold);
  company name and price in Display/Balance; a circled arrow after the price; change in the asset's
  own direction colour plus "Today"; session label ("24 Hour Market"). Crypto shows "XRP · Robinhood
  Crypto", name and price (screens 73, 109). It was the only part of these screens without a component.
- **New `Icon/arrow-right-circle`** (`373:2`), cloned from plus-circle (same 2 pt round stroke).

Checked and matching: all the charts (BarChart short interest, DivergingBars trading trends,
ComboChart financials), DepthBar, StatCell (plain and dotted labels), NoteCard, CompanyCard, IconChip,
ActivityRow, BottomActionBar with the Trade loading state.

Still approximate: the Portfolio diversity progress ring (screens 74, 110) isn't a component; the
position return rows (bold amount, secondary percentage in brackets) use ValueRow; the name/price
size is Display/Balance 32 where the screenshot measures closer to 34.

### 2026-10-22 — Alerts (82–85)

Compared screenshots 82–85 at point size with AlertRow, FormRow, Keypad (Black), Button (Black,
Disabled) and BottomSheet.

Fixes:
- **FormRow is now a set** (`375:17`) with `Kind=Picker | Input`, hairline under each (screen 83).
  Picker: value with an optional leading icon (shuffle for "crosses") and a `gray/300`
  chevron-updown, where the old row had a black chevron-right. Input: hint with the value in bold
  ("Last: **$23.93**") and a `gray/300` placeholder ("$0.00"), no chevron.
- **BottomSheet Kind=Select**: radios switched from the green (Accent) tone to **black**, and rows now
  have hairlines between them (screens 84–85).

Checked and matching: AlertRow (green ↑, bold value, chevron), Keypad Black, disabled Save button.

Still approximate: selection rows with a secondary abbreviation ("Moving Average (MA)") or a leading
direction icon (Trigger sheet) are built by editing the row text and adding an icon, not as variants.

### 2026-10-22 — Trading & options (86–97, 105, 108)

Compared all 14 screenshots at point size with InlineBanner, ChartChips, OrderChip, DateScroller,
StrategyButton, StrategyCard, SegmentedControl, DarkPromoSheet, ChainPill, Tooltip, LadderRow,
AmountEntry, Keypad, Dialog, OrderReview and SwipeToSubmit.

Fixes:
- **New `HeaderBar` Kind=Chart** (`377:223`): close, a glass search pill ("BMNR" Caption/Bold, price
  Caption secondary, change Caption/Bold in its direction colour) and a cluster of depth/flip, add and
  more (screens 86–87). Navigation items below moved down.
- **New `TradeMenu`** (Overlays, `377:47`): the menu that opens from Trade: four accent pills (Trade
  options, Ladder, Sell, Buy; 180 × 44, 8 apart) above a white close pill with an accent outline and ✕
  (screen 88).
- **New `LadderStats`** (Charts & Trading, `377:72`): the strip above the ladder: Day P&L, total
  return with "quantity @ average cost", Pending; values Body/Bold in their own direction colour,
  hairline under (screen 96).

Checked and matching: everything else listed above, including the options builder's outlook buttons
and payoff cards, the side-by-side chain pills, ladder rows, the green keypad and amount entry, the
buying-power dialog and the swipe-to-submit review.

Still approximate: the candlestick chart and OHLC readout (86–87) are still represented by their
parts; the expiry strip's "Builder" chip with its grid icon uses DateScroller as is; the advanced-chart
pill text measures about Caption size, so Caption styles were used.

### 2026-10-22 — Settings (106–107)

Compared screenshots 106–107 at point size with HeaderBar (Back + title), SettingRow (Toggle, Status),
Toggle (On, Off) and the Body/Bold + ⓘ section labels.

Fixes:
- **SettingRow description corrected**: it said "Disabled" status lines are secondary grey; the app draws
  them in the same green Caption/Bold as "Enabled" (sampled `#00C805`, screen 106). No visual change
  was needed; the Status variant already shows green.

Checked and matching: Toggle on and off (51 × 31, `#00C805` / `#E3E9ED`), toggle rows, status rows
with chevron, back + title header.

Still approximate: the section label with ⓘ is built inline (Body/Bold text and
an info icon), not as its own component.

### 2026-10-22 — Characters (second cycle)

Compared the three Invite friends screenshots with the five tier frames and the two Robin Hood sets.

**No changes.** All 20 milestone characters match the tier strip in shape and colour; the Robin Hood
front and side sets were checked against their source files when they were built.

Noted, not built: two of the screenshots show a dark "Successful invites / Milestone reward" table
(rounded card with a hairline border, rows split by hairlines, rewards in green bold) with the front
Robin Hood cat peeking over its top edge. They're macOS screenshots, so this looks like Robinhood's
website, not the app, and it stays out of the app library.

Still approximate: unchanged (Slate's faded edge; a pixel or two where cats overlap).

