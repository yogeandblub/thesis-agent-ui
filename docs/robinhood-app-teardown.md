# Robinhood iOS app, visual teardown

What the shipped app package itself says about Robinhood's visual language. It's a companion to
`robinhood-system.md`, which is built from published sources and the screen recording. This adds a
fourth confidence label:

- **[A] Artifact:** read directly from a file inside the shipped app. Exact, not measured.

Student, non-commercial research. Only visual-language facts are recorded here: names, values and
counts. No fonts, icons, images or code are copied into this repo.

## Source and method

| | |
| --- | --- |
| Package | Robinhood for iOS, App Store ID 938003185, downloaded 2026-10-20 with Apple Configurator |
| SHA-256 | `d9e5d78608c2943d107ba25de267db6285996386b8aad8c87e4cfc8a37ffb076` |
| Location | `design-references/robinhood/robinhood.ipa` (gitignored, local only) |
| Tools | REA (`open_binary`, `inspect_artifact`, `extract_artifact`), `assetutil`, and small font and Lottie readers |

**What could and couldn't be read.** The executable and every framework are FairPlay-encrypted
(`cryptid 1`). Colors, spacing, radii and the type scale are defined in that code, so **they can't be
read from the package.** Resources outside the code are readable: asset catalogs (`Assets.car`),
fonts, Lottie animations, plists and strings. Everything below comes from those.

## 1. Color [A]

The asset catalogs hold almost no Robinhood named colors. The only ones belong to the app icon, a
widget extension and a third-party bank-linking SDK (TrueLayer, ignored here). Color reaches the
screen through code. So the reliable values are the few that are also baked into resources:

| Value | Where it appears | Reading |
| --- | --- | --- |
| `#00C805` | Widget `AccentColor`; the "on" state of the checkbox and radio animations | **Product green.** The accent for selected controls and positive states. |
| `#B3BCC1` | "Off" stroke of the checkbox and radio animations | Unselected control border, a cool gray |
| `#CCFF00` | App icon; Cortex (AI assistant) logo animation | **Robin Neon**, the 2024 brand accent. Used for brand and AI, not for controls. |
| `#1C180D` | App icon | Warm near-black |
| `#313131`, `#141414` | App icon | Neutral darks |
| `#000000` | Spinners at 12, 16, 24 and 64px | Spinners are tinted in code, so black is their template color |

**Correction to our Figma library.** We sampled positive green as `#0FE110` from the screen
recording. The app's own files say `#00C805`. That gap is video compression shifting the hue. Every
other color sampled from the recording is suspect in the same way. Re-check those against lossless
PNG screenshots, not video.

**Answers open item 2 in `robinhood-system.md` §5, in part [A + I].** Two accents are in use, and
each has its own job. Green `#00C805` is the product accent: controls and positive values. Neon
`#CCFF00` is the brand and AI accent. Red is not stored anywhere readable, so the claim that "the
accent follows market direction" is still unverified.

## 2. Typography [A]

The app ships 33 font files. The ones it registers for its own UI (Info.plist `UIAppFonts`), grouped
by job. The "job" column is **[I]**, because which screen uses which face is decided in encrypted
code.

| Family | Weights shipped | Likely job [I] |
| --- | --- | --- |
| **Capsule Sans Text** | Book 400, Bold 700 | UI body text. Registered first; also used by the notification extension. |
| **Capsule Sans Display** | Medium 500 | Large numbers and headings |
| Capsule Sans Mono | 400 | Tabular figures: prices, quantities |
| Capsule Sans Book Cover | Book 400, Bold 700 | Editorial or marketing headlines |
| Capsule Extended (Book Small and Large, Display Medium) | 400, 500 | Wide display type, likely for brand moments |
| **Robinhood Phonic** (Text, Display) and Phonic | Light 300 to Medium 500, plus Monospaced | The 2024 identity face. Present alongside Capsule, not replacing it. |
| **Martina Plantijn** | Regular 400 | Serif headlines (2024 identity) |
| Nib Pro (Regular, Display, Book Cover) | Light 300, Regular 400 | Serif from the 2020 identity |
| Gateway Capsule Sans Text (Small, Medium, Large) | Book 400, Demi 600 | Size-specific cuts for one product area |
| Geist, Instrument Serif | 400 to 600 | Open-source faces, probably for a newer feature area |

Persona SDK Capsule Sans (an identity-check SDK) and Roboto (Google Sign-In) belong to third
parties. Ignore them.

**Answers open item 1 in `robinhood-system.md` §5.** Both faces ship. Capsule Sans is still the
registered UI family, and Phonic is shipped next to it. The current app is probably part-way through
a migration. *(Resolved 2026-10-21: screenshots show Capsule Sans renders the UI; see §6.)* Confirm which face renders where by comparing glyphs in screenshots: Phonic has visible
ink traps, while Capsule doesn't.

**Metrics for the Figma substitute** (units per em = 1000 for every family):

| Face | Ascender | Descender | x-height | Cap height |
| --- | --- | --- | --- | --- |
| Capsule Sans Text | 1146 | −421 | 530 | 700 |
| Capsule Sans Display | 1016 | −297 | 530 | 700 |
| RH Phonic Text | 1114 | −414 | 508 | 702 |
| Martina Plantijn | 1029 | −300 | 486 | 700 |

Capsule's x-height is 0.53 of the em and its cap height is 0.70. Pick a substitute with similar
proportions so line breaks and row heights stay close. DM Sans, our current substitute, is close on
both.

## 3. Iconography [A]

The design system's resource bundle is `UIPrimitivesResources` (2,035 named assets). A copy also
ships in the widget and in the Watch app.

- **Naming:** `v2_<name>_<style>_<size>`, for example `v2_check_outline_24`.
- **179 icon names** in the v2 set.
- **Two styles:** `outline` and `filled`.
- **Sizes:** outline at 16, 20 and 24; filled at 12, 16, 20 and 24. 24 is the default (about 555
  assets).
- **Rendering:** template images, tinted in code, in vector form plus @1x to @3x bitmaps.
- **Larger spot art:** separate assets at 48 and 80, outside the v2 naming.

**Icons relevant to our behavioral layer** that already exist in their set: `alert`,
`triangle_alert`, `information`, `lock`, `lock_open`, `pause`, `pause_circle`, `clock`, `check`,
`check_circle`, `sparkle`, `wand`, `lightning`, `lightning_off`.

**Design implication [I]:** our `icons.ts` state map should use the same grammar, so the Robinhood
theme can map one to one: outline for the default state, filled for active or selected, and 16, 20
or 24 by context. Nothing in their set says "stop" or "revoke" for an agent. Stop and revoke would
be new icons, which fits the thesis argument.

## 4. Motion [A]

The design system's bundle (`BentoResources`) ships its control animations as Lottie files. All run
at **60 fps**.

| Animation | Size | Length | Curves |
| --- | --- | --- | --- |
| Checkbox | 24×24 | 5.0 s file (several states in one timeline) | `cubic-bezier(0.17, 0.17, 0.1, 1)`, `(0.9, 0, 0.1, 1)` |
| Radio | 24×24 | 1.75 s file | `cubic-bezier(0.17, 0.17, 0.1, 1)` |
| Spinner | 12, 16, 24, 64 | 2.0 s loop | `cubic-bezier(0.33, 0, 0, 1)` |
| Cortex logo, entry loop | 864×748 | 1.0 s loop | mostly linear |

**Reading [I]:** the house curve is a hard ease-out, `cubic-bezier(0.17, 0.17, 0.1, 1)`: fast start,
long settle. Use it as `motion.easing.standard` in the robinhood theme. The spinner's
`(0.33, 0, 0, 1)` is a good fit for `motion.agent.working`.

## 5. Agent-related resources [A]

- `AgenticInvestingResources.bundle` is the shipped agents feature. Its strings file is only 17
  lines, which suggests most agent screens are server-driven (there is a `SDUIResources` bundle).
  Its copy is outside this visual teardown. Ask if you want it read for the baseline.
- `AssistantLottieUIResources` holds the Cortex logo animation, in Robin Neon.
- Cortex's assets live in `AssistantResources` and `CopilotResources` bundles.

## 6. Resolved from screenshots (2026-10-21)

The values that live in encrypted code were measured from 108 lossless screenshots and a recording.
See `robinhood-design-system.md`.

- [x] Light-mode palette: down accent is `#FF5000`; secondary text `#6A7278`; border `#E3E9ED`.
  Dark mode is out of scope.
- [x] Type scale and face: **Capsule Sans renders the UI** (measured x-height ÷ cap height 0.750;
  Capsule 0.757, Phonic 0.724). Sizes 11, 12, 13, 15, 18, 21, 24, 32.
- [x] Spacing, radii, elevation, motion.
- [ ] Per-trade or per-period agent limits (§17.3): the Safety controls screen shows only the trade
  approvals toggle, but the Agents rollout isn't on the capture account yet.
