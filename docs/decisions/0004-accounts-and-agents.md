# ADR-0004: Up to 10 agentic accounts, several agents per account, native agents only

- **Status:** accepted
- **Date:** 2026-12-01
- **Decided by:** owner

## Context

The Figma Agents page shows six agents, but nothing recorded how agents relate to accounts. Robinhood's shipped
product puts its built-in agent in one dedicated Agentic account. It gives each external (MCP) agent its own
account, and caps customers at 10 accounts. The schema already models a per-agent budget as a `Limit` of
kind `stock`, a funded balance the agent draws down (`packages/schema/src/mandate.ts`).

This is a UI and experience thesis. How money gets into each account is out of scope.

## Decision

1. **Accounts:** a user can have **up to 10 agentic accounts**, matching Robinhood's account limit.
2. **Agents per account:** each account can hold **several agents working together** on the same money. Example:
   one agent researches, one trades, one rebalances. An agent works in one account.
3. **Native only:** this is a purely native agentic app. **No external (MCP) agents.**
4. **Funding is out of scope.** Screens may show an account balance, but the design doesn't cover how money
   moves in or out.

## Consequences

- **Two levels of supervision.** Every agent screen needs to show which account it works in. Every account
  screen needs to show which agents share it. An account has its own balance and P&L, and each agent has its
  share of that.
- **Agents on one account can affect each other.** Two agents can trade the same holding, or one can use cash
  another was counting on. The UI needs a way to show which agent did what, with every position and order
  labelled by agent. It also needs to show when agents conflict. Candidate timeline cards: "Momentum bought
  NVDA. Rebalancer trimmed it 2 hours later."
- **Limits come in two kinds:** per-agent limits (the hero's "Limit used" bar) and an account-wide ceiling. A
  blocked action should say which limit stopped it.
- **Navigation:** the Agents page groups agents by account, or switches between accounts. With 10 accounts
  possible, account switching needs a pattern that scales: a selector, not tabs.
- **Schema and docs to revisit (not changed yet):**
  - `AgentIdentity.provenance` still allows `'external'` (`packages/schema/src/primitives.ts`).
  - `docs/screen-inventory.md` H2 and scenario 8 compare a first-party agent with an external one. They
    should become *two native agents in one account*, which tests the same idea (who did what) without MCP.
  - `Mandate` is per agent and has no account id. An account-level mandate or ceiling would be new.
- **The build brief conflicts with "native only".** `docs/thesis-2026.md` builds external agents into
  several places:
  - §1, the reference domain: "external agents connected over MCP and supervised on the same screen".
  - §9.5, the `provenance.*` behavioral tokens.
  - §10, `AgentIdentity` provenance and `AgentRoster` ("first-party + external").
  - §11.1, scenario 8 ("Two agents").

  Proposed replacement: scenario 8 becomes **two native agents sharing one account**. It still tests
  attribution and separate mandates (RQ3: who did what), without MCP. Provenance can become a role, such as
  researcher, trader or rebalancer. The brief stays unchanged as a historical record (see Follow-up decisions).
- **The baseline condition stays faithful to Robinhood** (§12): one agent, one dedicated account. The
  multi-agent account model belongs to the `system` condition only, or the comparison measures more than
  supervision design.
- **Figma:** the Agents page header ("5 agents · $8,420 under management") needs to show agents *and*
  accounts. It also currently says 5 agents with 6 modules showing.

## Alternatives considered

- **One shared Agentic account with a budget per agent.** Simpler, but it loses the separation between
  accounts that a user can see and control. The owner chose separate accounts.
- **One account per agent, strictly.** Clearly separated, but it rules out agents working together on shared
  money, which the owner wants to design for.
- **Allow external MCP agents (as Robinhood does).** Out of scope. The app is native only.

## Follow-up decisions (owner, 2026-12-01)

- **Up to 6 agents per user**, spread across that user's accounts.
- **The design shows 2 accounts for now.** The Figma header has a property for the account count, so screens
  can show more, up to 10.
- **Everything is native from now on.** `docs/thesis-2026.md` and the older docs are kept as they are, as a
  historical record for the documentation slides. Where they conflict with this ADR, this ADR wins.
