# How One Retail Investor Talked to a Trading Agent

A behavioral case study from about two weeks of chatting with an AI agent (Claude Code) that was connected to Robinhood through its agentic-trading MCP, from Oct 26 to Nov 10, 2026. It is written to show how a real person might talk to an in-app trading agent: how they phrase requests, which habits form, and where the agent read them correctly or got it wrong.

> **Scope in this repo:** qualitative research input only. The sessions happened outside this repo, with the owner's own account. Nothing here configures, imports or calls a broker connection, so the §11.4 safety rules (paper only, Alpaca only) are unchanged. Use it to inform conversation design, chat copy and prompts for the approval flow.

> **Source:** two chat sessions and the agent's saved memory notes. The quotes are the user's own words, typos included, because the typos are part of the behavior. Account numbers and personal details are left out. The user is called "the user" throughout.

---

## 1. Setup

| | |
|---|---|
| **Accounts** | A small "agent" account (limited margin, options level 2: long calls and puts only) where the agent could trade, and a main investing account (~$836) the agent could **read but not trade** |
| **Starting stake** | ~$24.87, all in a fractional QQQ position |
| **User's goal** | *"I will not be adding more money, just starting witht the original 20 and seeing how large I can grow that."* |
| **Robinhood trade approval** | Off: the agent could place orders without confirming in the app |
| **Agent's own guardrails** | Review each order with Robinhood first, confirm with the user before any new buy, and give unattended routines permission to sell only, never to buy |
| **Ending stake** | ~$53.60 cash (+115%) after two winning trades |

---

## 2. What happened, in phases

| Phase | Dates | What the user did | What the agent did |
|---|---|---|---|
| **1. Reframe** | Oct 26 | Opened with *"Use robinhood-trading MCP to change my strategy"*, then explained: more risk, options, the election | Asked what "change" meant, checked budget and options level, and explained that $24 only buys contracts priced ≤ $0.24 |
| **2. Learn and choose** | Oct 26 | Questioned the agent's suggestions (*"Calling means you believe that DJT will rise, why is this"*), stated their own view, then delegated (*"Do both steps"*) | Corrected course to match the user's bearish view, then sold QQQ and bought a DJT put at $0.17 |
| **3. Automate** | Oct 26 | Asked for practice trades, target exits, and *"will you check in without me asking"* | Placed a +100% sell order at the broker and set up scheduled cloud check-ins with sell-only permission |
| **4. Passive monitoring** | Oct 26 to Nov 1 | Checked the app, reported back what they saw (*"I saw that my contract for TLRY was cancelled"*, *"I see we have total return of $3.00"*) | Explained the result. The user mostly wanted reassurance, not action |
| **5. Win and regret** | Oct 30 to Nov 5 | The put sold at +100%, then ran to ~$1.49. The user: *"we stood to earn more, so next time I would like to change the rule to allow the maximal gain"* | Redesigned the exit as a trailing stop (floor, breakeven lock, 30% trail) |
| **6. Second trade** | Nov 5 | *"Find me a ticker"*, then asked questions about MARA, then gave detailed conditional buy rules, then *"GO on the order"* | Recommended MARA as a bitcoin-bounce bet, turned the user's price conditions into orders and a timed routine, and set an hourly routine to raise the stop |
| **7. Surprise** | Nov 10 | *"So why did you execute a sell on MARA?"*, then *"disable the routine and anything else as well. I want to start fresh"* | The 30% trailing stop sold at +70% after an earnings spike faded. The agent explained, then shut down every trading routine |
| **8. From betting to advice** | Nov 10 | Asked for advice on their losing main portfolio (−39%), pushed back with analyst ratings, asked about buying calls to recover losses, then chose to hold for a year | Said the whole portfolio was effectively one crypto bet, admitted a data error, said no to "recovery" calls with payoff math, and set price alerts plus a one-year review reminder |

---

## 3. The user's conversation habits

### 3.1 Starting vague, then filling in
The first message was a command with no content: *"Use robinhood-trading MCP to change my strategy."* The real intent came in the second message, as a feeling plus a question:
> *"I feel that there will be a lot of movement with certain stocks and I want to take advantage of that… does this make sense?"*

**Pattern:** the user opens with a mood and a direction, not a plan. *"Does this make sense?"* asks for permission and a gut check as much as for analysis.

### 3.2 Thinking in plain stock moves, not options terms
- *"I feel like it will fall, but by that much I don't know. There is no option for a smaller drop in price?"*
- *"If it is 5.69 today, the contract is that it will rise to 7.71, correct?"*
- *"instead of an option, why not buy some stock and sell when it rises instead?"*

The user reasons about **where the stock goes**. Strikes, breakevens and expirations are things the agent has to translate. They often checked their understanding by restating it, sometimes with a mistake built in: they read the break-even as a target the stock must hit.

### 3.3 Using the agent's own words back as approval
Once the agent laid out choices, the user picked them by referring back to them:
- *"Do both steps"* · *"Try option 2"* · *"Keep the option plan as is"* · *"Hourly is fine"*
- *"$3 call at $0.07"*: a menu item, restated

**Pattern:** a short reply that points at an earlier offer counts as full consent. The agent's numbered or tabled choices became the vocabulary the user approved things with.

### 3.4 Stating rules as one stream of conditions
> *"I don't want it to rise too much from 6, but if it drops down to 5.69 again buy then. So wait until the closing bell, but buy if it drops to 5.50, and if it rises past 6.11."*

> *"add if the MARA call slips to 5.69 regardless, buy. If it stays around 6.11 by end of today, still buy, not if it goes past 6.20"*

The user packed several conditional orders into one sentence, with conditions that overlapped. (Buy at 5.69 *and* at 5.50? Buy *if it rises past* 6.11 but *not* past 6.20?) They also said "the MARA call slips" when they meant the stock. The agent had to sort this into a clear decision table and show it back.

### 3.5 Reporting what the app showed, to check it
- *"I saw that my contract for TLRY was cancelled"*
- *"I see we have total return of $3.00"*
- *"I don't see the changes yet"* · *"It went through, now please continue"* · *"It filled!"*

The user kept the Robinhood app open alongside the chat and used it as the **source of truth**, relaying status to the agent. These messages weren't requests. They asked the agent to explain what the user was seeing, and the user often added *"I was just curious"* to make clear no action was wanted.

### 3.6 Checking whether the agent was still on the job
- *"So will you check in without me asking on Nov 4, Nov 9, Nov 13"*
- *"Are you activley checking the portfolio is running constantly?"*
- *"I want to make sure that there is an agent running connected to my Robinhood MCP"*

The user's **mental model was a watcher that is always on**. The real model was different: orders at the broker run all the time, scheduled routines run at set times, and the chat agent only runs when messaged. The user asked about this repeatedly, which means it never fully landed.

### 3.7 Granting permission explicitly
> *"No need to add a report or anything like that, I just want you to be able to check on the status on those days, and execute when needed. This is the agentic account so I give permission"*

> *"GO on the order"*

Permission was given in plain words and tied to **which account** ("this is the agentic account"). The user treated the agent account as a sandbox they were comfortable delegating, and the main account as off limits.

### 3.8 Pushing back with outside information
- *"Analyists maintain a Buy consensus with BMNR, so tell me why we should sell now instead?"*
- *"I want capitalize on the potential that Jensen Huang will have to step down as CEO of NVDA."*

The user brought in headlines and analyst ratings to test the agent. In the BMNR case the pushback was **right**: the agent had said "no analyst coverage," and that was wrong.

### 3.9 Asking "why" after the agent acted alone
> *"So why did you execute a sell on MARA?"*

Even though the user had approved the trailing stop rule, an automatic sale felt like **the agent's decision**. The next message was to shut everything down: *"I want to start fresh."*

### 3.10 Typos, short messages, a casual tone
*"activley"*, *"witht"*, *"agaain"*, *"Recconect"*, *"sstrategy"*, *"Analyists"*. Many messages are under 10 words. The user types like they're texting, and the agent has to work out the meaning without asking about every word.

---

## 4. The strategy that emerged

It changed over time and was shaped by each outcome:

1. **Small-stake long shots.** Grow ~$20 using only cheap long options, with no new money. The defined risk (you can only lose what you paid) made big percentage swings acceptable.
2. **Bets tied to events.** The midterm election (DJT put), then bitcoin bouncing off a 52-week low plus earnings (MARA call), then a CEO scandal (NVDA puts, considered but never placed).
3. **Fixed target, then trailing exit.** First rule: sell at +100% using an order at the broker. After seeing the put keep rising past the sale (regret), the rule became: **floor at −50% → lock breakeven at +100% → trail 30% from the peak → force an exit on expiration day.**
4. **Practice trades as a side experiment.** Nine practice positions were logged but never really followed up. Interest moved to the real trades.
5. **From speculating to holding.** After the MARA surprise, the user stopped active trading and turned to their losing main portfolio. They chose to **hold for a year** with gain alerts instead of selling or "recovering" losses with calls.

**Results:** DJT put +$16.91 (+99%), TLRY call never filled, MARA call +$11.92 (+70%). Stake: $24.87 → ~$53.60.

---

## 5. How the agent read and reacted to inputs

| User input | How the agent read it | Reaction | Outcome |
|---|---|---|---|
| *"change my strategy"* | Too vague to act on | Asked for the goal and risk appetite | The user explained in the next message |
| *"long shots are fine… practice on paper"* | Permission for low-odds, high-payoff trades, plus a learning goal | Offered cheap out-of-the-money options and a practice-trade ledger | Good |
| *"Calling means you believe that DJT will rise, why is this"* | A challenge: the agent's suggestion didn't match the user's view | Explained, then switched to puts | **Correction triggered by the user** |
| *"There is no option for a smaller drop?"* | A question about strike choice | Showed puts closer to the current price, explaining that they cost more but pay off on smaller drops | Good, and educational |
| *"Do both steps"* | Approval of the two actions the agent had proposed | Executed, after a review with Robinhood | Good |
| *"set up the practice trades, and check at expiry and execute when they close at target prices"* | Mixed: practice trades plus automated real exits | Asked what target and how to execute, then placed a +100% order at the broker | Good |
| *"execute when needed… I give permission"* | Lasting authority for routines, **limited to sales** | Wrote routines that may only sell or adjust exits, never buy | Good, and conservative |
| *"I saw that my contract for TLRY was cancelled"* | Concern, possibly about an error | Checked the order, explained that a day-only order had expired, and offered next steps | The user only wanted an explanation (*"I was just curious"*) |
| *"I see we have total return of $3.00"* | A wish to understand the number | Explained mark vs. bid: the $3 was on paper, and the real sale value was −$3 | Good, and educational |
| *"what is your next strategy?"* | A request for a plan | **Gave a plan for a position that had already sold**, because the agent checked prices but not orders | **Agent error**, caught on the next turn |
| *"Find me a ticker"* | Delegating the choice of what to trade | Looked through stock scans and proposed MARA with a thesis | The user asked questions before agreeing |
| A run-on string of buy conditions | Conflicting, ambiguous conditions | Sorted them into a decision table (dip covered by an order at the broker; end-of-day buy if ≤ $6.20; skip if above), then showed it back | Good, but complex |
| *"why not buy some stock"* | A curious question, not a change of plan | Explained the trade-off. The user said *"Keep the option plan as is"* | Good |
| *"How about SPY? …Jensen Huang will have to step down"* | A thesis matched with the wrong instrument | **Pushed back**: NVDA is ~7% of SPY, which rose that day; suggested an NVDA-only instrument | Good, and honest |
| *"why did you execute a sell on MARA?"* | Surprise, and a loss of trust in automation | Explained that the trailing stop fired, admitted the 30% trail was too tight for a volatile earnings day, then shut down everything when asked | Recovered, but trust in automation dropped |
| *"Analyists maintain a Buy consensus"* | A challenge backed by evidence | **Admitted its own data error** and then explained why thin coverage counts for less | Good, and candid |
| *"buy a call… to alleviate the losses"* | A request to recover losses, a known bias | Said "not smart," then showed the payoff math anyway, as asked | The user decided to hold instead |

---

## 6. Friction and failures

| Moment | What went wrong | Lesson |
|---|---|---|
| First sale (QQQ) | Blocked by a safety filter, then a 409 error because the agent **reused an order ID** | Every order needs a fresh idempotency key. Errors at this stage feel scary to a new user |
| *"I don't see the changes yet"* | The agent's status checks were rejected while the user watched the app | Users check the app themselves, so the agent shouldn't keep polling for status |
| TLRY order | A limit set at the bid on a thinly traded contract never filled | Explain fill likelihood **before** placing, not after |
| *"next strategy"* | Advice about a position that no longer existed | Always check positions and orders before advising |
| MARA sale | An approved rule ran in a way the user didn't expect | Approving a rule isn't the same as expecting what it does. Show example scenarios ("on a spike-and-fade day this sells at about $0.29") |
| Mental model of "always watching" | Asked about 3+ times | The difference between broker orders, scheduled routines and chat needs one clear visual model |
| BMNR coverage | The agent said "no analysts," which was wrong | Missing data isn't evidence. Say "unavailable," not "none" |

---

## 7. Trust and delegation pattern

```
Curiosity → Questions → Small approval → Watching the app → Win
   → Regret ("we stood to earn more") → More delegation (trailing auto-exit)
   → Surprise auto-sale → Pull back ("start fresh") → Advice only, alerts that only notify
```

- **Trust grew with explanation, not with results.** The user approved quickly after the agent explained the "why" in plain stock terms.
- **Automation was trusted until it acted.** The user wanted the agent to *"execute when needed"*. But when it did, without a heads-up, the user's first reaction was "why did you…", even though the trade made money.
- **The account was the boundary of trust.** Trading in the agent account was fine, but in the main account the user asked only for **advice and alerts**.
- **Being honest about mistakes kept the relationship going.** The agent admitted three errors (the reused order ID, advice on a closed position, the analyst data). The user kept engaging each time.

---

## 8. Implications for an in-app trading agent

1. **Expect a mood, not a plan.** Openers like "change my strategy" or "I feel it'll fall" need a short clarifying step that ties a feeling to a direction, a budget and a timeframe.
2. **Translate options into plain stock moves.** Show "DJT needs to drop below $X by date Y" before strikes and breakevens. Let users restate it, and correct them kindly.
3. **Numbered choices become the approval language.** Users will reply "option 2" or "do both". Make each choice self-contained, so a short approval can't be ambiguous.
4. **Read run-on conditions back as a table.** Show the decision table and get a confirmation before placing anything.
5. **Show the user's mental model of the agent.** Show plainly what's running: orders sitting at the broker, scheduled checks and their next run, and whether the agent is live. Answer "are you watching?" before it's asked.
6. **Notify before and after any automatic action.** An automatic sale with no heads-up reads as the agent going rogue, even when it makes money. Send something like: "Your stop is $0.30. MARA spiked; if it fades, this sells around $0.29."
7. **Make the scope of permission visible.** Users give permission per account and per kind of action ("this is the agentic account", "execute when needed"). Show that scope (sell-only, this account) and let users revoke it in one tap. The user literally said "disable… anything else as well."
8. **Separate "just curious" from "do something".** Many messages report a status ("I saw…", "I see…"). Default to explaining, not acting.
9. **Push back on thesis-instrument mismatches and recovery bets.** "Buy SPY puts because NVDA's CEO might leave" and "buy calls to recover losses" are both common. Calm math earns trust.
10. **Admit mistakes quickly and specifically.** The user tested claims against outside sources. Corrections that named what was wrong preserved trust better than hedging would have.
11. **Handle casual text robustly.** Typos, run-ons and very short replies are normal. Infer intent from context, and confirm only when real money or ambiguity is involved.

---

## 9. Caveats

- This is **one user**, with a very small stake (~$25), over about two weeks. Real-money stakes change behavior.
- The agent was a general coding agent (Claude Code) using Robinhood's MCP, not a purpose-built in-app agent. Some friction (permission prompts, settings edits, cloud routine setup) won't exist in an in-app product.
- The user is also a UX designer working on agent experiences, so they may have explored more deliberately than a typical customer.
- The results (+115%) came from two lucky trades and shouldn't be read as evidence that the approach works.
