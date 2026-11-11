# Figma

**File:** https://www.figma.com/design/3hxTnvbUjczlAeyimq2tGt/Untitled

Connected to Claude Code through the Figma MCP server (signed in 2026-10-06).

## Pages

| Page             | Contents                                                                                                                                                                                             |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cover            | Title and page index                                                                                                                                                                                 |
| Wireframes       | Formerly "Screen inventory". The Catalogue (`4:6`): 60 grayscale frames from the retired system-vs-baseline study (setup G1a/G1b, review with liability, home states, approvals, limit alerts, stop, recovery, two agents, background rules, baseline). Historical, but the reference for the authority screens |
| Precedent audit  | 20 slides at 1920×1080 (`403:2`): how Robinhood differentiates Gold, Legend, Banking, Cortex, Agents; slide 19 holds hypotheses H1–H5 |
| Foundations · Agents | Sub-brand color options A–E, wireframe look, the Round 0 colour stimuli (`439:465`), and the tab bar components `Agents Tab Bar - 4` and `- 3` (`485:1383`) |
| Foundations      | Color swatches, type specimens, spacing, radius, elevation — all bound to variables                                                                                                                  |
| Icons            | 51 icon components, 24px, color bound to `color/icon/primary`; tab icons redrawn to match the app (filled, bold)                                                                                     |
| Core             | Button (Accent, Black, Outline, Disabled, Text; Default, Loading), PricePill, Chip, RangeTab, RangeSelector, Divider, Checkbox, Radio, Spinner, Toggle, SegmentedControl, AddMarker               |
| Rows & Lists     | Sparkline, SectionHeader, ValueRow, AssetRow, ActivityRow, AgentConnectionRow, ListGroupHeader, NotificationRow                                                                                      |
| Cards            | TopMoverCard, MarketCard, PromoCard, DiscoverCard                                                                                                                                                    |
| Navigation       | StatusBar, AccountTab, AccountTabs, PortfolioHeader, TabBar, SearchBar, BottomActionBar, CategoryTab, UnderlineTab                                                                                   |
| Cortex (AI chat) | ChatHeader, ChatBubble, ChatInput, SuggestionChip, FollowUpRow, ThinkingIndicator, SourcesChip, GlanceCard, Disclaimer                                                                               |
| Layout · Mobile  | Screen recipe for Agents examples: spec (grid 4 col / 24 margin / 16 gutter, regions, rhythm, type, color rules), `Template · Agent screen`, `Example · Agent account`, and the `Agent/ApprovalCard` component. Layout guide styles: `Mobile/Columns`, `Mobile/Regions`, `Mobile/Baseline · 8 pt`, `Mobile/Agent screen · all guides` |
| Sketches · Agents home | Lo-fi Agents home exploration, one Section per direction for wall review: Round 1 (7 directions, chips mark explored vs parked), 5 Feed first (5a–5d), 1 Roster (1a–1c), 7 Dock → live status layer (7a–7i; 7h armed heads-up before a rule fires, 7i what's running + Pause everything), 8 Chat, opened from a top-right button on the Agents home (8b–8j; 8a dropped; 8j reads run-on conditions back as a table before placing). Dropped frames are faded with a red "Not using" chip. 9 · Autonomy is per scope (`547:315`): one user, options scope (9a) vs dividend scope (9b), offer to act alone (9c), pull-back (9d), trust ledger with the owner's offer-rule placeholder. Blue `Label · …` layers name each module. Tab bars use `Agents Tab Bar - 3` |
| UserTesting · Stimuli | Mid-fi test screens from real components, bound to Color tokens, Market mode Up. Study 1 · Layout: two prototype flows (Layout A Feed first, Layout B Roster), each home → Review order → Approved, plus shared Chat · new / conversation / memory; yellow script cards per path. Study 2 · Colour: `Design 1`–`Design 5` = Layout A in five light Color modes (key under each frame) |
| Agents · Web     | Reference build of robinhood.com/us/en/agents (captured 2026-11-05): NavBar, SectionHeader, Button, DisclosureLink, AgentOrb, AgentMessage, PromptBubble, ToolLabel, ResponseTableCard, TradeApprovalCard (Glass/Solid × Stacked), FeatureCard, WatchlistCard/Row, AgentAppCard, LoopStatusPill, LoopLogEntry, BuildLoopCard. Bound to the `Agents Web` collection (21 colors, Dark mode). DM Sans and Newsreader stand in for Phonic and Nib Pro Display |
| Overlays         | BottomSheet, Dialog, Toast, Tooltip, EmptyState                                                                                                                                                      |
| Inputs           | Keypad (Accent, Black), AmountEntry, FormRow, SwipeToSubmit, OrderReview                                                                                                                             |
| Charts & Trading | AreaChart, AllocationBar, BarChart, DivergingBars, ComboChart, DepthBar, LadderRow, ChartTypeToggle, ChartChips, StrategyButton, StrategyCard, ChainPill                                             |
| Characters       | 20 pixel-art referral characters (5 flowers, 15 cats incl. Robin Hood) plus `Cat/Robin Hood Front` (Idle, Blink, Walk 1) and `Cat/Robin Hood Side` (Walk A, B, C), grouped by Invite friends milestone tier; rebuilt pixel for pixel, 1 art pixel = 4 pt |
| Reference        | 7 frames from the recording, plus the Agentic account screen rebuilt from components                                                                                                                 |

## Where the values came from

A screen recording of the Robinhood iOS app (`design-references/robinhood/videos/`, gitignored),
captured 2026-10-07 at 1320 × 2868 (440pt @3x). Frames were extracted at every screen change.
Colors were sampled from full-resolution frames, and sizes were measured at 1pt = 1px. See
ADR-0003 for why this is a literal copy.

**Corrected 2026-10-20 against the shipped app package** (`robinhood-app-teardown.md`). Values read
from the package beat values sampled from the recording. What changed:

- `green/500` is `#00C805`, was `#0FE110`. `green/400` (`#50C84D`, a blurred copy) is deleted, and
  `border/accent` now points to `green/500`.
- `bg/brand` and `text/brand` are renamed `bg/accent` and `text/accent`. The red was the market's
  down color on the day of the recording, not the brand. `bg/brand` now means Robin Neon.
- New: `neon/500` `#CCFF00`, `gray/300` `#B3BCC1`, `bg/brand`, `bg/control-selected`,
  `border/control`.
- Merged or removed: `bg/skeleton` into `bg/surface-muted` (same value, same job); `gold/300`
  (unused).
- The `Spacing` collection is renamed `Dimension`, because it also holds the radii.
- New components on Core: **Checkbox** (Off, On, Mixed), **Radio** (Off, On), **Spinner** (12, 16,
  24, 64). Their sizes, strokes and colors come from the app's Lottie files. Inferred parts are
  noted in each component's description.

**Rebuilt 2026-10-21 from measurement** (`robinhood-design-system.md` §10). A named version,
"Before measured design-system update", was saved first; restore it from File › Show version history
to undo. What changed:

- Colors set to measured values: `red/500` `#FF5000`, `gray/600` `#6A7278`, `gray/200` `#E3E9ED`,
  `gray/300` `#B4BDC2`, `gray/25` `#F5F8FA`, `gray/100` `#ECECEC`, `gold/200` `#FFE2A5`.
  `slate/100` removed; `bg/chat-user` now uses `gray/200`.
- New: `bg/chip-selected`, `bg/positive-subtle`, `bg/scrim`, `bg/promo-dark`, `bg/disabled`, and
  their primitives.
- **Market collection** (modes Down, Up): `market/accent` is orange-red in Down and green in Up.
  `bg/accent` and `text/accent` point to it, so switching a frame's Market mode flips every accent.
  Down is the default mode, so existing screens look unchanged.
- Type rebuilt to the measured scale with the fonts' natural line heights. Medium and Semibold text
  styles merged into Bold (every layer was moved first); `Title/Hero` 22 became `Title/Modal` 21;
  new `Footnote/Bold`, `Micro` 11 and `Input` 18. The unused semibold weight variable is deleted.
- `radius/sm` 7; new `radius/sheet` 32.
- Button rebuilt (Accent, Black, Outline, Disabled, Text; Large 44, Medium 36, Small 28; Loading
  state) and 14 components added on Core, Navigation, Rows & Lists and two new pages, Overlays and
  Inputs.

**Coverage pass 2026-10-21 (second review).** About 70 more components and 25 icons from a
full-size re-read of every screenshot; see `robinhood-design-system.md` §11 for the list and the
corrections (tab icons, down pills now on `bg/negative`, Digest card, promo deck, black radio).

## Variables

| Collection | Modes | Count | Notes                                                                                     |
| ---------- | ----- | ----- | ----------------------------------------------------------------------------------------- |
| Primitives | Value | 25    | Raw colors. Hidden from pickers (no scopes).                                              |
| Color      | Light, A · Sky, B · Electric, C · Aura, D · Sky × Neon, E · RH Agents (dark) | 42    | Semantic colors pointing to primitives: `bg/*`, `text/*`, `border/*`, `icon/*`, `chart/*` |
| Market     | Down, Up | 1  | `market/accent`: Down = `red/500`, Up = `green/500`. Drives `bg/accent` and `text/accent`  |
| Dimension  | Value | 14    | `spacing/2xs`–`3xl` (2–40), `radius/sm`–`full` (7, 8, 12, 16, 999), `radius/sheet` 32     |
| Typography | Value | 12    | `font/family/sans` (DM Sans), weights Regular / Medium / Bold, sizes 11–32                 |

Every variable has scopes and WEB code syntax (`var(--color-bg-accent)` etc.).

**No overlaps rule.** Each semantic variable names one job. Two jobs may share a primitive, for
example `bg/positive` and `bg/control-selected` (both `green/500`), or `text/accent` and
`text/negative` (both `red/500`). That's intended: when one job changes, for example the accent
turning green on an up day, only that variable moves. Two variables with the same job are not
allowed.

**Key colors (measured):** down `#FF5000` · up and controls `#00C805` · brand (Robin Neon) `#CCFF00` ·
text `#000000` / `#6A7278` · borders `#E3E9ED` · control border `#B4BDC2` · subtle surface `#F5F8FA` ·
selected tab `#ECECEC` · gold `#FFE2A5` · scrim black 60%.

## Styles

- **Text (12):** Display/Balance 32/42, Title/Section 24/31.5, Title/Modal 21/27.5 (Display
  Medium); Headline 18/28 Bold; Input 18/28; Body 15/23.5, Caption 13/20.5 and Footnote 12/19 in
  Regular and Bold; Micro 11/17 Bold. Family, size and weight are bound to the typography variables.
- **Effect (1):** Shadow/Floating (tab bar, search field, chat input, bottom action bar).

## Known gaps

- **Typeface:** DM Sans substitutes for Capsule Sans (measured as the rendered face). Regular =
  Book, Bold = Bold, Medium = Display Medium. Change `font/family/sans` to switch.
- **Light mode only.** A dark-mode recording would be needed for a Dark mode.
- **Brand assets are placeholders:** agent / provider logos, promo art, list emoji. Supply real ones.
- **A few fixed values remain:** status bar padding, Gold Card chip vertical padding, the overlap
  of source favicons.
- **Not yet built:** approval prompts and the agent setup flow. They weren't in the recording, so
  baseline screens BG1, BG2 and BA1 need a recording of the setup and approval flow.

## Building screens fast

1. Start from a 440 × 956 frame (or copy one from UserTesting · Stimuli, which already uses the components).
2. Stack instances: `StatusBar` → `AccountTabs` / `SearchBar` → content rows → `TabBar` floating
   20pt from the edges.
3. Change text through component properties. Never detach.
4. See "Reference → BUILT Agentic account" for a complete example (31 instances).

Lo-fi wireframes don't use the components; they're plain shapes in grayscale. Their conventions,
build script and reasoning are in [`wireframing-process.md`](wireframing-process.md) and
[`wireframes.md`](wireframes.md).

## Sync workflow

To be written in Phase 2. Per ADR-0003, `packages/tokens` should import these variable values
instead of pushing new ones.

## Parity status

Not started. The parity check runs from Phase 4 onward (§14).
