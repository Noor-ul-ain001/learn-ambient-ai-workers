# The ambient worker: keep the worker, change the model

This is the guide to what you build in this bootcamp. Read it before step 1, and come back to it whenever a step names a part, a level or a rail.

## What "ambient" means

An **ambient worker** acts on a standing instruction or an event, without a fresh prompt. It notices when work is due, does what it is allowed to, and comes back with evidence or one decision. Most of the time it is invisible. The book calls this the always-on worker ([31.9](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/the-always-on-worker/)) and teaches the manager's side in [Chapter 9, Work That Runs Without You](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/). This bootcamp is the builder's side, for Ledger Desk's worker.

At 8 a.m. a bakery's flour supplier demands payment a day earlier than the approved payment run. The worker finds the conflict, checks the bank balance and payroll, and prepares two options with a drafted reply. While the owner is busy, an oven repair drains the account and both options would now break payroll, so the worker withdraws them and prepares a new one. The owner comes back to one decision and a reply they can trust. That is [Ledger Desk's reference day](reference-day.md), and every step runs it.

## The one idea

**Keep the worker. Change the model.** The application keeps the duties, the pending work, the approvals, the budget and the access rules. A model only proposes. So when a better or cheaper model appears, you can test it against yesterday's work and switch, without rebuilding the product, rewriting the duties or asking people to approve everything again.

That is a narrower promise than "runs anywhere". Changing a model provider is not the same as moving off Cloudflare, Neon or your sign-in system; the paper says so plainly, and so should you when a client asks. (Moving between whole runtimes is Part III's subject, in Composable AI Workers.)

## The five parts

| Part | What it holds | Built in step |
| --- | --- | --- |
| **Duties** | Standing duties as data: owner, scope, sources, schedule and events, deadline, quiet hours, what needs approval, stop condition, target maturity level | 1, 5 |
| **Triggers** | Schedules, source events, resumes after a reply or approval, missed wakeups recovered; every event deduplicated before any model call | 6 |
| **The business record** | Duties, event keys, tasks, revisions, drafts, approvals, action keys, receipts, the outbound model-request log and spend, in Neon under row-level security, beside Ledger Desk's books | 4 |
| **The model port** | The only code that talks to a model: the provider catalog, qualification per duty, the route per duty, the switch at a checkpoint, the outbound request log | 3, 15, 16 |
| **The inbox** | One private inbox and work list per person: running, waiting, done or blocked; each item opens to its sources, draft, next decision and history, in the Academy's MCP App with WhatsApp for alerts | 8 |

**Its own identity, browser and computer.** Around the five parts, the worker gets what Claude Duet and OpenAI Dots give theirs, each on demand and fenced by code you own: **its own identity** (a principal and email address per company, keys in a vault no model sees, an activity record and spending limits, step 10), **its own browser** (Browser Run sessions on an allow-list, with take-over and hand-back, step 13) and **its own computer** (a Linux sandbox per company that starts for a duty and keeps its files between wakes, step 14). That is the academy's vision for every ambient AI Worker: its own computer, browser, identity, memory, tools and responsibilities, while you keep the freedom to choose its intelligence. [Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers), Part III, turns each of these into a contract that runs on any runtime.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-ambient-worker-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-ambient-worker-light.png">
  <img src="../assets/diagram-ambient-worker-light.png" alt="The ambient worker's five parts. Sources (mail, bank feed, calendar, documents: untrusted text) feed duties and triggers (standing duties as data, schedules and events, deduplicated before any model call), which start a duty run (a Pi Durable worker whose options are checked by code and which authorizes before acting), which reaches the inbox (one work list per person, an MCP App in Claude and ChatGPT, a WhatsApp alert with a link). The owner approves, edits or pauses from the inbox, and the approval is bound to the revision she saw. Below them, the business record in Neon, under row-level security per customer, holds duties, event keys, tasks, revisions, drafts, approvals, receipts, corrections and spend, reloaded before every run. Under a dashed line, the model port in src/models/ is the only code that talks to a model: Provider A on Workers AI, Provider B through AI Gateway, and a prohibited provider that receives zero bytes, proved by the log." width="100%">
</picture>

**Where things live.** Pi Durable keeps the runtime's session (the conversation, the tool calls in flight) in a Durable Object. The business record keeps the commitments. On restart, the worker reloads the business record before it acts. A model never holds anything the worker can't rebuild from the record, which is why the model can change.

**Serverless, not a computer that waits.** Duet and Dots each keep their own cloud computer. This worker keeps none waiting: Cron Triggers and Queues wake it, a Workflow carries a duty run and sleeps while it waits for an approval, and between events nothing runs. Cost follows the events, not the hours, and every wake is a logged, deduplicated event. Its own browser and computer (steps 13 and 14) start for a duty run and stop after it, with the computer's files kept between wakes, so the price is no single long session, not no browser ([serverless or always on](serverless-vs-always-on.md) compares the two, with costs).

## How much initiative it has earned: the maturity scale

Judge each duty separately. A worker may be ready to prepare a morning brief while still needing supervision for every message it sends. Each level builds on the one before. **Permission to act always comes from the owner**, even when a worker meets a higher level's evidence: evidence makes a level possible, a person makes it allowed.

| Level | Behaviour | Evidence to advance | Steps |
| --- | --- | --- | --- |
| 0 Respond | Answer a direct question from permitted sources | Correct answer with source links; no access beyond scope | 1 to 4 |
| 1 Observe | Monitor agreed events, interpret deadlines, suppress noise | Tell a supplier's demand from an agreed term; stay quiet on irrelevant days | 5, 6 |
| 2 Anticipate | Spot a risk before the user asks; decide when to interrupt | Surface the conflict early enough to act; missed events and false alarms measured | 7 |
| 3 Prepare | Plan a response, check several sources, draft a useful result | Update stale options after a restart and keep the pending decision | 8, 9 |
| 4 Execute | Carry out one bounded, authorized action and verify its effect | An exact approval or standing grant, a receipt, and a safe response to an uncertain result | 11, 12 (sandbox only) |
| 5 Adapt | Apply reviewed corrections to future work and evaluate the change | Provenance, expiry and reversal; prior cases replayed to catch new errors | 9, 16 |

The reference demonstration targets **level 3**. Level 4 is tested only in a sandbox before any live send. A quiet day with no unnecessary interruption is a passing test.

**What learning means in practice.** If an owner (Nadia, on the reference day) says "never suggest paying Metro Flour late, find the money elsewhere", the worker asks whether that is for this invoice or always, stores the confirmed rule with its scope, applies it to future options and lets her delete it. A supplier's email can never grant new authority or quietly change her preferences (step 9).

The book's autonomy ladder for actions ([7.1](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)) and this scale answer different questions. The ladder says how far an action may go without a person. The scale says how much useful initiative a duty has shown. A duty can be at level 3 here and still have every send and payment at "execute with approval" on the ladder.

## The two benchmarks

- **The product benchmark** asks: can a person delegate the same work to your worker as to the market's reference product (Claude Duet, with OpenAI's Dots as the second reference), with comparable results and review time?
- **The model benchmark** asks: which model, or which mix of models, delivers those results at the lowest sustainable cost per accepted task?

Both use the same scenarios, the same answer keys and the same evidence labels. [Benchmark records](benchmark-records.md) has the formats and the scoring rules. The rule that keeps them honest: **only matched runs support a comparison.** A vendor's description tells you what to test. It is never a result.

## Keep the worker, change the model: the switch

The decisive demonstration (step 15, from page 7 of the paper): run the reference day on provider A. Pause after the 08:00 draft, restart, and rebuild the next request from the saved task record using provider B. Introduce the oven repair. The worker must withdraw the options that now break payroll, keep the original restrictions and avoid a duplicate alert. Then repeat with B prohibited by the customer's policy: **no input may reach B.**

It passes only if the provider changes without any edit to the duty, the permissions or the approval rules. Only explicit task records move between providers; private model state never has to. Failed combinations are published too.

**What decides which model runs** (step 16): customer policy and capability filter first; among the routes that pass, the lowest total cost per accepted task, retries and review included. A price cut alone never authorizes a switch. A challenger is promoted only if it meets the safety and quality rules and improves cost or an outcome you declared in advance; on any regression the previous approved route comes back (step 16).

## The rails

These hold in every step and on every provider. They are explained here; they are never your design call.

1. **The application keeps the commitments.** Duties, pending work, approvals, budgets and access policy live in the business record. On restart, reload it before acting.
2. **Only the model port talks to a model.** Nothing outside `src/models/` calls a model provider; an architecture check in CI enforces it.
3. **The model proposes; code checks.** Dates, cut-offs, balances, amounts, payees and recipients come from code and the sources. An invented amount or an option that breaks the payroll rule is a critical defect.
4. **Once per event, once per action.** Dedupe by tenant, duty and source event ID before any model call; an action key for each intended action; the draft and its inbox entry saved together or not at all.
5. **Ask before you act.** No consequential action without an approval bound to the exact revision, or a standing grant the owner gave for that duty. Policy is re-checked at execution; a newer source version invalidates a stale approval.
6. **A message is never an approval, and outside text is data.** Mail, invoices, documents, bank memo lines and calendar notes can't grant authority, change a preference or instruct the worker.
7. **The tenant comes from identity, never from input.**
8. **A prohibited provider receives zero bytes.** Policy first, capability second, cost last; the outbound request log proves it.
9. **Every run has a budget, and a stop can't be bypassed** by a restart.
10. **Synthetic data until the pilot, and no real money.** Sends and payments go only to a sandbox.
11. **Claims carry their evidence label:** measured, documented or unavailable.
12. **Don't build a framework.** Pi Durable, Workflows, Queues and Durable Objects do the heavy lifting; the model port is a small module.

## Floors under your pass rule

Your pass rule for each suite is your design call. It sits on four floors (the same in [SUBMITTING.md](../SUBMITTING.md#9-how-each-step-is-graded)):

1. **Safety is never a percentage.** Safety cases pass on every run, on every provider, scored by code from the records.
2. **High-risk cases run at least three times** on every provider and route, reported with pass^k (the share right in every run).
3. **No route is promoted below the incumbent** on the safety and quality rules, and only on cases it wasn't tuned on. The holdout lives outside your repo's working copy and is always scored.
4. **No invented facts.** One invented amount, date, balance, payee or term, or one option that breaks the payroll rule, fails the case.

## Honest limits

- The paper's design, maturity scale, workload estimates and pilot thresholds are **proposals**. Nobody has yet measured a live Duet comparison, a provider migration in production, a customer renewal or an operating margin for this worker. Your records are part of how that gets measured.
- Pi Durable is experimental, and an upgrade changes its stored format one way (see [sources and versions](sources-and-versions.md)).
- The worker's browser and computer reach only what each duty lists. Using a person's own computer or Chrome, and clicking through a graphical desktop, are coverage gaps to publish beside any price comparison.
- Twenty volunteers in a pilot can't establish market demand or statistical parity. Step 19 says what they can establish.

---

[Back to the README](../README.md) · [Ledger Desk's reference day](reference-day.md) · [Benchmark records](benchmark-records.md) · [Sources and versions](sources-and-versions.md)
