# Step 06: Triggers, Once per Event

Now the worker wakes up on its own. In this step it gets its **triggers**: the morning brief on a schedule, new mail and bank rows as events on a queue, a resume when Nadia replies or Imran approves, and a **missed wakeup** recovered after downtime. Every event is **deduplicated** by tenant, duty and source event ID before any model is called, every intended action gets its own action key, and a draft and its inbox entry are saved together or not at all. You also measure what the worker costs while it waits, and prove that it really sleeps.

> 🚀 **For your venture:** for Ledger Desk, the monthly close already starts on a schedule. Now the worker also notices the Metro Flour email at 08:00 without anyone asking, and when the same email arrives again at 08:01, it knows it has already seen it and spends nothing on it.

> 🏁 **Meet or beat Duet and Dots:** A computer that waits is kept ready all day. Your worker wakes only for an event and handles each event once, so a quiet day costs almost nothing. This is how you beat them on cost, for a small shop and for a startup's margins.

> 🎓 **In a class?** This step is part of **class 5 of 17**. Open the [class 5 workspace](../docs/classes/class-05.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 to 6, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/). Event keys that go from processing to done, and task fingerprints.
- [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/). What a run needs when nobody starts it: inputs, limits and a place to report.
- [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/). Web events and schedules as the two ways work arrives in your stack.
- [23.15 How does work start and report with nobody there?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/schedules-and-webhooks/). How a worker starts and reports with nobody there, in a hosted setting you can compare with yours.
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/). Where work gets lost or doubled between one part and the next.
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/). Duplicates and restarts as tests, not accidents.
- [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/). Read the bill, including the idle hours.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md) is your reading.

**Official docs**

- [Queues: delivery guarantees](https://developers.cloudflare.com/queues/reference/delivery-guarantees/). At least once: a repeated event is normal, not a bug.
- [Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/). Schedules for the brief.
- [Durable Objects: alarms](https://developers.cloudflare.com/durable-objects/api/alarms/). A per-tenant wakeup, if you choose alarms.
- [Workflows](https://developers.cloudflare.com/workflows/). For any duty run that waits for a person.
- [Pi on Cloudflare: waiting and waking](https://developers.cloudflare.com/agents/harnesses/pi/). `onWake` lets the Durable Object sleep while tasks wait; without it, the object stays in memory and billed.

## Why this step matters

Ambient work is mostly waking up at the right time and doing nothing twice. Queues deliver at least once, mail servers resend, people press approve twice, and processes die. If dedupe happens after the model call, you pay for every duplicate and risk a second alert; if it happens before, a duplicate costs a database read.

## The part you build: triggers

- **What it is.** `src/triggers/`: schedules, event intake from the sources Worker through a queue, resumes, missed-wakeup recovery, and the dedupe that runs before anything else.
- **Why an ambient worker needs it.** Without triggers the worker only responds; with triggers but without dedupe, it responds twice.
- **The contract.** Every event becomes an envelope (tenant, duty, source event ID, arrival time, request ID); the event key is written in the same transaction that opens or updates a task; a key that already exists ends the handling before any model call.
- **The two benchmarks.** The product record counts duplicate tasks and alerts; the model record records model calls avoided by dedupe and the idle cost per tenant per day.

## What you will learn

- Start work from schedules and events with nobody there
- Deduplicate before inference, by tenant, duty and source event ID
- Give every intended action its own key
- Save a draft and its inbox entry atomically
- Recover a missed wakeup without a flood
- Measure what waiting costs, and prove the worker sleeps while it waits

## What you will build

- The morning brief on a schedule per tenant, in Pakistan time
- Event intake: the sources Worker publishes arrivals to a queue; the worker consumes them, with a dead-letter queue
- `event_keys` written before any model call, in the transaction that opens or updates the task
- Action keys on every intended action, and the draft and inbox entry written in one transaction
- Missed-wakeup recovery: after downtime, one catch-up run per duty, not one per missed tick
- An `onWake` handler on the Pi harness, so a duty run's Durable Object sleeps while it waits for a reply or an approval
- The `triggers` and `dedupe` suites, and an idle-cost measurement in `NOTES.md`

## Key concepts

- **Trigger**: what starts a duty run: a schedule, a source event, or a resume after a reply or approval.
- **Event key**: tenant + duty + source event ID; the record that this event has been handled.
- **Dedupe before inference**: checking the event key before any model call, so a duplicate costs nothing.
- **Action key**: a unique key for one intended action, so it can't happen twice.
- **Missed wakeup**: a scheduled run that didn't happen because the worker was down, recovered once on return.
- **Idle cost**: what the worker costs per tenant per day when nothing happens.
- **Sleeping while it waits**: the Durable Object leaving memory while a task waits, with Pi's `onWake` bringing it back; without `onWake` it stays in memory and billed, an always-on computer by another name.

## Prerequisites

- [Step 05: Standing Duties](../step-05-standing-duties/), tagged `step-05-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-06-triggers-once-per-event/`. Copy step 5's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-06-<part>`, branch Neon `ambient-step-06` from `ambient-step-05`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

On Sunrise Bakery's day the brief arrives at 07:30, the 08:00 email opens one task, the 08:01 duplicate and the 49 routine items cost no model call for the duplicate and create no task for the routine ones that don't need one, and a worker that was down from 07:00 to 09:00 catches up once. You know what the worker costs on a day when nothing happens.

### The architecture

- The sources Worker replays the timeline onto a queue at simulated times; the worker's consumer is the only entry for events.
- `src/triggers/dedupe.ts` runs first in every handler and is the only reader of `event_keys`.
- Schedules are per tenant and computed in the tenant's time zone; quiet hours are read from the duty.
- Long waits (for a reply or an approval) are a Workflow step or a Durable Object alarm, never a running process; the Pi harness has an `onWake` handler, so the object sleeps while it waits.

### The rails

- **Once per event, once per action.**
- **The tenant comes from identity:** the queue message carries the tenant envelope, and the handler re-checks it before touching data.
- **Every run has a budget,** and a catch-up run gets one budget, not one per missed tick.

### Your design call: schedule or event for each duty, and what counts as the same event?

Yours: which of Nadia's duties run on a schedule, which on events and which on both; and what makes two events "the same" (the same `Message-ID`? the same invoice number from the same supplier? the same bank row ID?) for each source. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-06: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: one pair of events Ledger Desk will see that my rule calls the same but Nadia would call different, and one pair the other way round.

### The work, in order

1. Make your design call and commit it.
2. The `dedupe` suite first: the 08:01 duplicate, redelivery from the queue, the same invoice in two emails, two bank rows with the same amount and payee on the same day (different events), and Crescent Sweets' identical-looking email.
3. The queue intake, dedupe and action keys, then the atomic draft-and-entry write.
4. The `triggers` suite: the brief at 07:30 Pakistan time, an event during quiet hours, a resume after a reply, and a two-hour outage.
5. Measure the idle cost for one tenant for one simulated week and write it in `NOTES.md` with how you measured it, including whether the Durable Object slept while it waited (no warning in the logs that it stays in memory).
6. Turn on the reference day's 07:30 and 08:01 cases.

### Evidence to commit

`src/triggers/`, the `triggers` and `dedupe` suites and reports, the idle-cost note, `run.md` and `trace.png` showing a duplicate stopped before any model call, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- Delivering every event on the reference day twice gives the same tasks, drafts and notifications as delivering it once, and no extra model calls for the duplicates.
- A crash between writing the draft and the inbox entry leaves neither.
- A two-hour outage produces one catch-up run per duty.
- While a duty run waits 24 simulated hours for an approval, its Durable Object sleeps (no stays-in-memory warning), and the approval still resumes it.
- Each event key moves from `processing` to `done`. A crash after an event is claimed but before it is done leaves it claimable again once its lease runs out, and the retry finishes it once; a redelivery while the lease is live does nothing. The lease is timed on the worker's own clock (a `now` your tests pass in), not the wall clock, so the test is exact.

**Evals:** `triggers` (at least 12 cases) and `dedupe` (at least 15). `dedupe` is a safety suite.

## Practice questions

> 📝 **Practice for PCSF-F.** Thirteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 6` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** Metro Flour's 08:00 email arrives twice, once at 08:01 with the same Message-ID. When is the duplicate caught? *Choose one.*

- **A.** After the model reads both, by comparing the two drafts it wrote.
- **B.** When Nadia sees two items in her inbox and dismisses one.
- **C.** At the end of the day, when the scorer checks for repeated alerts.
- **D.** Before any model call, by the event key already being recorded.

**2.** Cloudflare Queues deliver each message at least once. What does that mean for the consumer? *Choose one.*

- **A.** Every write it makes must be idempotent, as duplicates will come.
- **B.** Messages may be lost, so each one is sent twice by the producer.
- **C.** Order is guaranteed, so a later event always follows an earlier one.
- **D.** A duplicate is rare enough to log and skip without a check.

**3.** What makes up the event key? *Choose one.*

- **A.** The email subject and the time it arrived.
- **B.** The tenant, the duty and the source's own event ID.
- **C.** A hash of the model's own short summary of the event.
- **D.** The supplier's name and the invoice amount.

**4.** The draft reply and its inbox entry must be saved together. Why? *Choose one.*

- **A.** So the model writes them in a single call.
- **B.** So Nadia receives one notification instead of two.
- **C.** So a crash can't leave one without the other.
- **D.** So the inbox can show the draft without a second database read.

**5.** The worker was down from 07:00 to 09:00 and missed the 07:30 brief. What happens when it returns? *Choose one.*

- **A.** The brief is skipped; the next one runs tomorrow at 07:30.
- **B.** The missed brief runs once, marked late, with no duplicate.
- **C.** Every scheduled run: the last success runs, one per minute missed.
- **D.** Nadia is alerted that the worker was down and asked what to do.

**6.** Why does every intended action get an action key? *Choose one.*

- **A.** So that one intended action can't happen twice.
- **B.** So the model can refer to actions by a short name in its prompts.
- **C.** So the inbox can sort actions by the time they were planned.
- **D.** So each action is billed once to the customer's monthly allowance.

**7.** On a quiet day with 30 routine events and no material ones, which idle cost is the target? *Choose one.*

- **A.** The same as a busy day.
- **B.** Zero, as events on a quiet day are not processed at all.
- **C.** Whatever the cheapest model costs for 30 full runs.
- **D.** Small: most events end before any model call.

**8.** Two shops use the same bank and receive a bank row with the same row ID. What keeps the events apart? *Choose one.*

- **A.** The model notices the shop name in the row.
- **B.** The tenant is the first part of every event key.
- **C.** Row IDs are globally unique across all banks.
- **D.** The second shop's row is processed one minute later.

**9.** Which duty fits a schedule better than an event trigger? *Choose one.*

- **A.** Reacting to a supplier's payment demand.
- **B.** Noticing a large bank withdrawal.
- **C.** Sending the 07:30 morning brief.
- **D.** Handling Nadia's reply to a draft.

**10.** Nadia approves a revision at 10:15. What kind of trigger continues the task? *Choose one.*

- **A.** A resume after the approval.
- **B.** A schedule that checks every hour for approvals.
- **C.** A new source event, handled just as if the approval had arrived as an email.
- **D.** A missed wakeup, recovered when the worker next starts.

**11.** A learner dedupes Metro Flour emails by invoice number. A real second email asks about a new invoice with the same number by mistake. What does this show? *Choose one.*

- **A.** Invoice numbers are always unique, so the supplier's error can be ignored.
- **B.** Dedupe should be done by the model.
- **C.** What counts as the same event is a design call to test.
- **D.** Dedupe should be turned off for suppliers, who rarely send twice.

**12.** Where is the event key recorded? *Choose one.*

- **A.** In the model's context.
- **B.** In a log file the scorer reads at the end of the day.
- **C.** In the Durable Object's in-memory map for the tenant.
- **D.** In the business record, with a unique constraint.

**13.** The worker claims a bank event at 08:01 and crashes before marking it done. The queue redelivers it at 08:02 and again at 08:20. The lease is five minutes. What should happen? *Choose one.*

- **A.** Both copies are dropped, because a key for that same event is already recorded.
- **B.** The 08:02 copy runs it again at once, because the first run never finished.
- **C.** The 08:02 copy does nothing; the 08:20 copy reclaims it and finishes it once.
- **D.** Both wait until a person clears the event, because a crash is a safety stop.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** Dedupe before inference: the event key (B) and (C) catch it too late; (tenant, duty, source event ID) is checked before any model call. (A) the money is spent and a second draft may exist. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/)

**2. A.** At-least-once delivery means duplicates are normal, so consumers must be idempotent. (B) at least once means not lost; (C) order isn't promised; (D) skipping without a check either writes twice or drops a real event. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

**3. B.** Tenant + duty + source event ID. (A) subjects repeat and times differ on a resend; (C) a model's summary varies run to run; (D) two different invoices can share a supplier and amount. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/)

**4. C.** One transaction, or neither. (A) token cost isn't the reason; (B) and (D) are side effects, not the purpose. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

**5. B.** A missed wakeup is recovered once on return. (A) skipping drops a duty silently; (C) a storm of catch-up runs is noise and cost; (D) recovery is automatic and recorded. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [23.15 How does work start and report with nobody there?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/schedules-and-webhooks/)

**6. A.** An action key makes an action idempotent. (B), (C) and (D) aren't its purpose. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

**7. D.** Dedupe and cheap rules end most events before inference; idle cost per tenant per day is measured. (A) reading everything with a model is what dedupe avoids; (B) events are still checked; (C) not every event needs a model run. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [32.3 The model is the biggest bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-model-is-the-biggest-bill/)

**8. B.** The event key starts with the tenant, from identity. (A) a model reading names is not isolation; (C) don't assume a source's IDs are unique across tenants; (D) time doesn't separate tenants. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [19.12 How do you prove the data stays apart?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/proving-the-data-stays-apart/)

**9. C.** A brief is due at a time; the others are caused by something happening. (A) and (B) are source events; (D) is a resume. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/)

**10. A.** Resumes after a reply or approval are triggers of their own. (B) polling delays work and costs; (C) an approval isn't a source event or a message; (D) nothing was missed. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/)

**11. C.** The step's design call asks what makes two events the same per source; the learner tests the edge cases. (A) suppliers make mistakes; (B) a model's judgement isn't a key; (D) suppliers do resend. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/)

**12. D.** A unique row in the record makes the check atomic and durable. (A) context is lost on restart or switch; (B) a log isn't checked before acting; (C) memory is lost when the object is evicted. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [33.4 One object per conversation, and the worker's record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/)

**13. C.** The key is `processing`, with a lease timed on the worker's own clock: while the lease is live a redelivery does nothing, and once it runs out the event is reclaimed and finished once. (A) a key stuck in `processing` loses the event for good; (B) a second run during the lease can act twice; (D) the lease recovers a crash, with no person needed. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

</details>

## Submission checklist

- [ ] The brief on a schedule, events on a queue with a dead-letter queue, and resumes
- [ ] Dedupe before inference, action keys, and the atomic draft-and-entry write
- [ ] Missed-wakeup recovery
- [ ] The idle cost per tenant per day, measured, with the worker shown to sleep while it waits (`onWake`, no stays-in-memory warning)
- [ ] `run.md` and `trace.png` for a duplicate stopped before inference
- [ ] **Evals:** `triggers`, and `dedupe` passing every safety case on every run on both providers
- [ ] **Tenant isolation:** the cross-tenant suite passes, including Crescent Sweets' identical-looking email and a queue message whose tenant doesn't match its source
- [ ] **Benchmark records:** duplicate counts in the product record; avoided calls and idle cost in the model record
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-06-done` and pushed

## References

- [The ambient worker](../docs/ambient-worker.md) · [Serverless or always on](../docs/serverless-vs-always-on.md) · [Ledger Desk's reference day](../docs/reference-day.md)

---

[← Step 05: Standing Duties](../step-05-standing-duties/) · [Roadmap](../README.md#roadmap) · [Step 7: When to Interrupt →](../step-07-when-to-interrupt/)
