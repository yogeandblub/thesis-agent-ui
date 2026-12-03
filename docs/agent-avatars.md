# Agent avatars

Status: **Electric Glass set chosen for the agent dashboard** (2026-12-01). This file records how the
avatars were made and why they look the way they do. It builds on `sub-brand-concept.md` and the
Option B · Electric palette in Figma.

- **SVGs:** `design-assets/agent-avatars/electric-glass/` (18 files)
- **Master vector file:** `~/Desktop/Exports/robinhood_avatars1.vectorcraft` (63 artboards; not in
  the repo)
- **Generator:** `design-assets/agent-avatars/build/` (`robots3d.py` + `vc.py`)

---

## 1. What the set is

Six robot agents, each in three states, drawn front-on as electric-blue glass.

| #   | Robot    | Shape                                                         |
| --- | -------- | ------------------------------------------------------------- |
| 01  | Block    | Rounded square head, side ears, antenna, pill eyes in a visor |
| 02  | Dome     | Round head, offset antenna, round eyes in a visor             |
| 03  | Capsule  | Tall pill head, twin antennae, one wide eye slot              |
| 04  | Monitor  | Screen on a stand (centred), pixel eyes                       |
| 05  | Blob-bot | Soft blob/robot mix, based on Agent 04 in the original file   |
| 06  | Hex      | Flat-topped hexagon head (replaced the earlier Headset robot) |

| State          | How it reads                                                   |
| -------------- | -------------------------------------------------------------- |
| Idle           | The robot's own eye shape                                      |
| Working        | Eyes become slits glancing sideways. No progress or status bar |
| Needs approval | Same eyes as Idle, plus a black "!" badge at the top right     |

Working is a face change, but Needs approval is only a badge. So each robot really has two
drawings (Idle and Working); the badge could be drawn by the UI instead of the file.

## 2. Rules the set follows

These came from owner feedback during the session and apply to any new avatar.

- **Robots only.** Blobs, dots and abstract marks were explored and dropped.
- **Electric palette only.** Option B · Electric from the Figma file
  (`3hxTnvbUjczlAeyimq2tGt`, page "Comparing slides - Main brand and sub-brand"). Agent/active is
  `#76A2FF`, "always brand, never green".
- **No neon green.** It belongs to the parent brand, not this sub-brand.
- **No pupils.** Eyes are solid shapes; that keeps them friendly, not human.
- **No grain, no shadows.** Grain was tried in the Collins style and removed. Glass avatars have
  no drop shadow.
- **No inner colour circles** ("cores") inside the bodies.
- **Reversed glass.** The body is electric blue and the visor is frosted pale blue. Clear glass
  disappeared at small mobile sizes.

### Palette

| Token        | Hex       | Use in the avatars                 |
| ------------ | --------- | ---------------------------------- |
| electric/50  | `#F3F7FF` | Visor (mixed with 100), highlights |
| electric/100 | `#E2ECFF` | Tint circle behind the robot       |
| electric/200 | `#C4D8FF` | Detail lines on the body           |
| electric/300 | `#9DBDFF` | Eye glow, rim light                |
| electric/400 | `#76A2FF` | Agent/active, cheeks               |
| electric/600 | `#225FFF` | Body                               |
| electric/700 | `#053DEB` | Eyes, side faces, feet             |
| electric/800 | `#0027BC` | Outline                            |
| ink          | `#151B26` | Badge outline                      |

## 3. How the style evolved

The master file keeps every stage, so the reasoning stays visible.

| Artboards | Stage                        | Why it moved on                                                |
| --------- | ---------------------------- | -------------------------------------------------------------- |
| 1–18      | Ink robots in perspective    | Collins-style ink linework and flat fills. Grain removed later |
| 19–27     | Clear glass in perspective   | iOS-style glass. Too much depth detail for a small avatar      |
| 28–45     | Clear glass, front-on        | Glass alone gives depth, so 2D works. Too pale on mobile       |
| 46–63     | **Electric glass, front-on** | Reversed palette for legibility. **This is the chosen set**    |

Earlier explorations (blobs, dots, abstract marks, Agent 04 variations) live in separate
`robinhood_agents_*.vectorcraft` files in `~/Desktop/Exports/`.

**Collins influence.** The robots borrow from Collins' Robinhood illustration language
(wearecollins.com/case-studies/robinhood): simple geometric bodies, flat fills, extruded depth and
a glow for the "live" signal. The glass stages swap linework for light: an inner edge band, a
lower-right shade, an upper-left rim light and a white specular streak.

**Perspective (artboards 1–27).** Each robot is drawn flat on its face, given depth, turned 20°
and projected through a camera above it. Verticals stay vertical and every receding edge meets one
of two vanishing points, so the two-point perspective is exact. The document's perspective grid
uses the same setup (horizon y = −140, vanishing points at x = −6603 and x = 1486). Guides sit on
a non-printing layer.

## 4. How they were made

The art was generated by code, not drawn by hand, so every artboard shares exact geometry and
colours, and a change to one robot updates all its states.

1. `robots3d.py` describes each robot as shapes on its face plane (rounded rects, capsules,
   circles, the hexagon polygon) and draws them through a shared style table. `REVERSE_STYLE` is
   the Electric Glass style.
2. `vc.py` writes the result into the VectorCraft file format (JSON + embedded PDF preview), with
   named layers and an "Agents electric (Option B)" swatch group.
3. The same run can write SVGs for any artboard range.

VectorCraft has gradient and transparency support, but its file keys for them are undocumented.
So the glass is **simulated with opaque colours** blended in advance (stepped glow rings, edge
bands, a rim light). The result looks the same, and SVG renderers handle it easily.

### Rebuilding

Close the file in VectorCraft first. VectorCraft writes its open copy back over the file, which
would undo the rebuild.

```sh
cd design-assets/agent-avatars/build
# Rebuild the master file from a VectorCraft file used as a template
python3 robots3d.py <template.vectorcraft> <out.vectorcraft>

# Also export artboards 46–63 as SVGs
SVG_DIR=../electric-glass SVG_RANGE=46-63 python3 robots3d.py <template.vectorcraft> <out.vectorcraft>

# Preview with perspective guides shown
GUIDES=1 python3 robots3d.py <template.vectorcraft> <out.vectorcraft>
```

Edits made by hand in VectorCraft are not read back into the script. If artboards are edited by
hand, export the SVGs from VectorCraft instead of re-running the generator.

## 5. Using the SVGs

**Names.** `NN-electric-glass-0R-<robot>-<state>.svg`, where `NN` is the artboard number in the
master file and `0R` is the robot number.

**Structure.** Each file has a 1080 × 1080 viewBox and three groups:

| Group                   | Contents                 | Notes                                    |
| ----------------------- | ------------------------ | ---------------------------------------- |
| `<g id="tint-circles">` | Pale electric/100 circle | Delete to place the robot on any surface |
| `<g id="avatars">`      | The robot                | Always present                           |
| `<g id="state-badges">` | Black "!" badge          | Needs-approval files only                |

Every shape is a filled or stroked path. There are no fonts, images, filters or gradients.

**In the app.** The avatars are sub-brand art, so they belong to the branded layer
(`apps/ref-brokerage`), not to `packages/react` (brief §1: the system stays brand-neutral). The
library should take an avatar through a prop or slot on `AgentIdentity` / `AgentCard`. The
reference app passes these SVGs in, and travel and email can pass their own art. Two ways to wire
them:

- **Ship all 18 files** and pick one by robot and state. Simplest, but the badge is fixed art.
- **Ship 12 files (Idle + Working)** and draw the badge as a UI element bound to the agent's state
  and design tokens. Fewer assets, and the badge matches the rest of the interface. This also fits
  the brief's rule that status is derived: the face follows the run machine's state.

Each file is 14–31 KB. Running them through SVGO before bundling should shrink them a lot.

**Checks done.** All 18 files are valid XML, and macOS Quick Look previews match the artboards.
They have not been re-imported into VectorCraft or tested in Storybook yet.

## 6. Open items

- Choose which robot represents which agent (`packages/schema/src/fixtures/brokerage.ts`).
- Check legibility at real avatar sizes (24, 32, 48 px), especially the Working slits.
- Decide whether the badge is part of the art or drawn by the UI.
- Accessibility: give each avatar an accessible name, and make sure the agent's state is also
  conveyed in text, not only by the face or badge.
