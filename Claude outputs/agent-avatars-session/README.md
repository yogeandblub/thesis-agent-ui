# Agent avatars session (2026-12-01): handoff notes

This saves a Claude Code session that made the agent avatar illustrations. To pick the work back
up, start a new chat in this repo and say:

> Read `Claude outputs/agent-avatars-session/README.md` and `docs/agent-avatars.md`, then continue
> the agent avatar work.

To reopen the original chat itself, run `claude --resume d3c058ef-c43c-41aa-b0f5-9824abe0c2d0`
from your home folder (`~`). It may not resume if Claude Code has cleaned up old sessions; the
transcript copy here is the fallback.

## What's in this folder

| File                                                       | What it is                                                                    |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `transcript-2026-12-01.jsonl`                              | Full chat transcript (raw Claude Code log, about 10 MB). Not committed        |
| `robinhood_avatars1.backup-before-state-edits.vectorcraft` | The master file before the last round of edits. Not committed                 |
| `earlier-scripts/`                                         | Earlier versions of the generator (style samples, variations, perspective v1–v4) |

## Where everything else lives

- **Documentation:** `docs/agent-avatars.md` (rules, palette, evolution, rebuild steps, usage)
- **Chosen SVGs:** `design-assets/agent-avatars/electric-glass/` (artboards 46–63)
- **Current generator:** `design-assets/agent-avatars/build/robots3d.py` + `vc.py`
- **Master vector file:** `~/Desktop/Exports/robinhood_avatars1.vectorcraft` (63 artboards)
- **Earlier exploration files:** `~/Desktop/Exports/robinhood_agents*.vectorcraft`, plus backups
  `robinhood_avatars1.backup-before-2d` and `-before-electric`

## Standing instructions from the owner

- Robots only. Option B · Electric palette. Agent/active `#76A2FF`, never green.
- No neon green, no pupils, no grain, no shadows, no inner colour circles.
- Reversed (electric-blue) glass for legibility on mobile.
- Working = slit eyes glancing sideways, no progress bar. Needs approval = idle eyes + black "!".
- **Edit the existing artboards in `robinhood_avatars1.vectorcraft`. Don't make new artboards or
  new `.vectorcraft` files.**
- Before writing the file, make sure VectorCraft has it closed. It writes its open copy back
  over the file.

## Where it stopped

The SVGs for 46–63 are exported and the documentation is written. Nothing is committed to git yet.
Open items are listed in `docs/agent-avatars.md` §6: assign robots to agents, check legibility at
24–48 px, decide whether the badge is part of the art or drawn by the UI, and accessibility.
