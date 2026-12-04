# Agent UI

The full build brief is `docs/thesis-2026.md`. It is imported below so it loads every session.

Start each session with: _"Read CLAUDE.md fully. Do the next unfinished phase only and stop at its checkpoint."_

## Environment

- Node 24 LTS, pnpm (see `.nvmrc` and `packageManager` in `package.json` once Phase 0 lands).
- The claude.ai "Robinhood Agentic Trading" connector is denied for this repo in `.claude/settings.json` (brief §11.4 rule 2). Never re-enable it here.

@docs/thesis-2026.md

## Figma vocabulary (user's definitions)

- **List**: rows placed directly on the screen (no card background), filling the container's width, separated by dividers.
- **Card**: a contained surface like the Agent Approval card or the Agent card (formerly "Agent module").
- Auto-layout gaps and padding in Figma bind to the `Dimension/spacing/*` variables.
