# Agent dash: Overview and Strategy

PNG exports of the agent dash screens from the Figma file `3hxTnvbUjczlAeyimq2tGt` (page **Final Screens**, components on **Foundations · Agents › Agent dash · components**). The design source is Figma. These images are snapshots from 2026-12-04.

| File | Figma frame |
|---|---|
| `01-atlas-overview-investor.png` | Agent dash overview · Atlas · Investor (`1040:11223`) |
| `02-atlas-strategy-investor.png` | Agent dash strategy · Atlas · Investor (`1398:7790`) |
| `03-peabody-strategy-investor.png` | Agent dash strategy · Peabody · Investor (`1519:5982`) |
| `04-monitor-overview-researcher.png` | Agent dash overview · Monitor · Researcher (`1493:5551`) |
| `05-monitor-strategy-researcher.png` | Agent dash strategy · Monitor · Researcher (`1507:5929`) |
| `06-sheet-edit-risk-level.png` | Strategy · Edit risk level (`1507:5763`) |
| `07-sheet-edit-weekly-spend.png` | Strategy · Edit weekly spend (`1507:5807`) |
| `08-sheet-edit-never-list.png` | Strategy · Edit never list (`1507:5860`) |
| `09-agent-dash-components.png` | Agent dash · components section (`1491:3046`) |

## Decisions

**Two agent types, split by one question: does the agent move money?**
- **Investor**: buys, sells or rebalances real money (Atlas, Peabody, Poppy).
- **Researcher**: reads, reports and builds watchlists (Monitor). It holds no money, so it has no guardrails and no money pie.

Both types share the same section layout. The content inside each section depends on the agent's setup.

**Overview**
- Shows a track record (success, efficiency, losses, failures) instead of P&L.
- Investors show the money they manage, grouped by sector. Each sector keeps a fixed chart colour, so the chart still works with hundreds of holdings.
- Researchers show the news they read: source, time, headline, and the tickers mentioned with today's move.
- Leaves out recent activity (that's History), approval cards (those live on Home, Needs attention and chat), and limits (those live on Strategy).

**Strategy**
- **Guardrails are a fixed set and can't grow.** Risk level sets per trade, most in one stock, and pause at a loss. Weekly spend is edited on its own. The Never list is the fifth. Chat can change rules, but it can't add guardrails.
- The text under each guardrail describes what it tracks, not anything specific to the agent.
- **"Always ask me first" toggles depend on the agent's setup.** Each toggle is tied to a setting. If the agent doesn't have that setting, the toggle is hidden, not greyed out, or it's reworded. For example, an agent with no ticker list reads "Any stock it doesn't already own". An agent that never sells has no "Selling anything" toggle.
- Ways to edit: chat (for rules), or in-place controls (toggles, risk scale, weekly spend, Never chips) that open sheets.

**Vocabulary**
- **List**: rows on the screen itself, full width, with dividers.
- **Card**: a contained surface, like the Agent Approval card or the Agent card.
- Auto-layout gaps and padding bind to the `Dimension/spacing/*` variables.

## Open questions
- Meta line under each Strategy rule: change it to describe what the rule will do next, or remove it.
- Peabody's guardrails and "+ Add" don't open the edit sheets yet. The sheets currently have Atlas's numbers.
