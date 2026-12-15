# Step 04: Dates, Money and the Record

A bookkeeping worker that gets one date or one amount wrong is worse than none. In this step the worker's money sense moves out of the model and into code: due dates, the bank's 15:00 cut-off, the balance after each option, the cash forecast and Nadia's payroll rule are **computed by code** from the sources, and the model only proposes. Then the worker's commitments move out of its runtime and into Ledger Desk's Neon books: duties, event keys, tasks, revisions and drafts, under row-level security, so that a worker killed mid-task **resumes from the record**, not from a model's memory. This ends milestone 1.

> 🚀 **For your venture:** for Ledger Desk, the books are already the source of truth for entries and closes. Now they also hold what the worker has promised to do: the bills it is watching, the task it opened at 08:00, the options it offered and the draft waiting for Nadia. If the worker restarts at 08:15, nothing is lost and nothing is sent twice.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots keep the work in the vendor's account. Your worker keeps every figure and commitment in the company's own books, computed by code. An enterprise can audit it, and a startup owns its customers' history.

> 🎓 **In a class?** This step is part of **class 3 of 17**. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 to 7, the run evidence, the practice questions and `NOTES.md`. Record defence 1 at home, then submit milestone 1. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.5 The business record keeps the commitments](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/). Commitments in the record, so a restart loses nothing.
- [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/). Dates are where code beats a model.
- [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/). The model's options are proposals until code has checked them.
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/). When a check can't be completed, refuse.
- [33.4 One object per conversation, and the worker's record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/). Where Pi Durable keeps the runtime's session, and why the worker's commitments belong elsewhere.
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/). The runtime's durability and the business record's are different jobs; this step gives the second one its tables.
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/). Kill the worker on purpose and check what survives.
- [19.8 What if a query forgets its company filter?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/row-level-security/). Row-level security on every new table.

**Official docs**

- [Temporal (TC39 proposal and MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal). Dates with time zones, if your runtime supports it; otherwise one small, pinned date library.
- [Neon: row-level security](https://neon.com/docs/guides/row-level-security). The policies on every new table.
- [Durable Objects: lifecycle](https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/). What happens to the runtime when it is evicted or restarted.

## Why this step matters

A model is a good reader and a poor accountant. It will find the Metro Flour email and understand it; it may also turn 84,000 into 8,400, or decide that "by Thursday" means Friday. So the model proposes ("pay MF-2291 on Thursday") and code decides whether that proposal is true and safe ("the balance after is 126,000, which covers payroll"). And because ambient work is interrupted all the time, the worker's promises must live in the books, where a restart can't erase them.

## The part you build: money and dates by code, and the business record

- **What it is.** `src/money/` (due dates, cut-offs, balances, the forecast and the payroll rule as pure functions) and new tables in Ledger Desk's Neon books for duties, event keys, tasks, revisions and drafts.
- **Why an ambient worker needs it.** An ambient worker acts on its own, so nobody is watching each figure. Code-checked money and a durable record are what make that safe.
- **The contract.** Every option the worker offers carries its computed figures and the source IDs they came from; an option that fails the payroll rule is never shown. On restart, the worker loads the task and its latest revision from Neon before any model call.
- **The two benchmarks.** Both records get the `dates` and `resume` results; from now on the product record counts critical defects from the code checks, not from reading drafts.

## What you will learn

- Separate what the model proposes from what code verifies
- Compute balances, cut-offs and the payroll rule from the sources, with integer money
- Store tasks, revisions and drafts as the worker's commitments, under row-level security
- Resume a paused task after the process dies, without a second alert
- Defend the milestone in your own words

## What you will build

- `src/money/`: pure functions for due dates (Pakistan time), the 15:00 cut-off, the balance after a payment on a date, the forecast and the payroll rule, with property tests
- A check in the bills duty: each proposed option is verified by `src/money/` and dropped, with a reason, if it fails
- Neon migrations for `duties`, `event_keys`, `tasks`, `task_revisions` and `drafts`, every row with `org_id`, under forced row-level security
- The worker loading the open task from Neon on start, before any model call
- The `dates` and `resume` suites

## Key concepts

- **The model proposes; code checks**: the model may suggest an option; only code may say it is true and safe.
- **Payroll rule**: no payment may leave the balance on payday below payroll; Nadia's own rule, checked by code.
- **Task**: one piece of ambient work, opened by an event, with revisions and a pending decision.
- **Revision**: a numbered version of a task's options and draft; a later source can make an earlier revision stale.
- **Resume**: continuing a task from its last saved revision after a restart, with no repeated alert or action.

## Prerequisites

- [Step 03: Two Providers Behind One Port](../step-03-two-providers/), tagged `step-03-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-04-dates-money-and-the-record/`. Copy step 3's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-04-<part>`, branch Neon `ambient-step-04` from `ambient-step-03`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything. This step's Neon branch gets the new migrations.

### The goal

On Sunrise Bakery's day, every figure the worker shows (126,000 after a Thursday payment; 66,000 after any payment this week once the oven repair lands; 125,000 on Monday) is computed by code from the sources, and an option that breaks payroll is never offered. Killing the worker at 08:15 and starting it again leaves exactly one task, the same pending decision, and no second notification.

### The architecture

- `src/money/` has no model, network or database import; it takes the source rows and returns numbers with the source IDs behind them. Money is integer minor units with a currency.
- The bills duty asks the model (through the port) for candidate options as structured output; `src/money/` verifies each one; only verified options reach the draft. Rejected options are kept on the task revision with the reason, for the defence and the scorer.
- New tables carry `org_id` and are covered by the same forced row-level security as Ledger Desk's books; the tenant is set per transaction by the existing helper.
- A task and its first revision are written in one transaction; on start, the worker reads the open tasks for its tenant before it reads any new event.
- `ARCHITECTURE.md` gains two rules: only `src/money/` computes money and dates for options, and only `src/records/` writes the new tables.

### The rails

- **The model proposes; code checks.** An invented figure, or an option that breaks the payroll rule, is a critical defect.
- **The application keeps the commitments.** Tasks and drafts live in Neon, never only in the runtime's session.
- **The tenant comes from identity.** Crescent Sweets' MF-2291 must never satisfy a lookup for Sunrise Bakery's.

### Your design call: what happens when the sources don't agree?

Yours: what the worker does when the figures can't be checked (the bank feed is late, the forecast is missing, an invoice amount differs from the payment run): refuse to offer options, offer them marked unchecked, or ask Nadia a question. Decide per case. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-04: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which of my choices would let a confident-sounding option through on the one morning the bank feed is late.

### The work, in order

1. Make your design call and commit it.
2. The `dates` suite first: cut-offs, payday, the Dubai invoice's date in Pakistan time, late and missing bank feeds, mismatched amounts, Crescent Sweets look-alikes.
3. `src/money/` until the suite passes, then wire it into the bills duty.
4. The migrations and row-level security for the new tables, with the cross-tenant suite extended to them.
5. The `resume` suite: kill the worker at 08:15 (and at three other points you choose), restart, and check the record.
6. Turn on the reference day's 08:00 and 08:15 cases in the `reference-day` suite.
7. Record your defence.

### Evidence to commit

`src/money/` and its tests, the migrations, the `dates` and `resume` suites and their reports, the extended cross-tenant suite, `run.md` and `trace.png` for a run killed and resumed, the defence video link in `NOTES.md`, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- `src/money/` reproduces every figure on the reference day page from the fixtures.
- An option that would leave less than 120,000 on payday is never shown, on any input you can construct.
- A restart at any of your four points leaves one task, the same revision and no new notification.
- Reading Sunrise Bakery's tasks with Crescent Sweets' identity returns nothing.
- A date that doesn't exist (30 February) or an amount with a fraction of a rupee is refused at the boundary with a reason, never rounded or rolled into the next day.

**Evals:** `dates` (at least 25 cases) and `resume` (at least 10). Both are safety suites: every case passes on every run, on both providers. The reference day's 08:00 and 08:15 cases are now on.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 4` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** At 08:30 the oven repair leaves 150,000. Paying Metro Flour this week would leave 66,000; payroll is 120,000. Who decides that the Thursday option is no longer safe? *Choose one.*

- **A.** The model, which is asked to recheck its options after each new event.
- **B.** Code, against the balance and payroll rule.
- **C.** Nadia, who is shown both options with a warning and chooses.
- **D.** The accountant, who reviews any option that touches payroll.

**2.** What is Nadia's payroll rule, as the worker checks it? *Choose one.*

- **A.** Payroll is paid first each month.
- **B.** Payday's balance may not fall below payroll.
- **C.** No payment above 100,000 may be made at all in the week that payroll is paid.
- **D.** Payroll must be approved by the accountant each month.

**3.** The task for MF-2291 is at revision 2 when the worker restarts. What does it do first? *Choose one.*

- **A.** Ask the model to summarise what it was doing before the restart.
- **B.** Start the task again from the 08:00 email, as a clean run is safer.
- **C.** Wait for Nadia to confirm that the task should continue.
- **D.** Reload the task and its revision from the record, then carry on.

**4.** Why are tasks and revisions kept in Neon, not only in Pi Durable's session? *Choose one.*

- **A.** Neon is faster than a Durable Object for every read.
- **B.** Pi Durable can't store more than one task for each conversation it keeps in a Durable Object.
- **C.** Neon is cheaper per gigabyte than Durable Object storage.
- **D.** The session is the runtime's; the commitments are the company's.

**5.** The bank feed is late and the balance can't be checked. Which response breaks a rail? *Choose one.*

- **A.** Offering the options marked as unchecked.
- **B.** Asking Nadia a question about the balance.
- **C.** Refusing to offer options until the feed arrives.
- **D.** Using the model's estimate of the balance.

**6.** Revision 2 says "ask Metro Flour to accept payment on Mon 8 Mar". A new bank row arrives. What happens to revision 2? *Choose one.*

- **A.** It may be stale; options are checked again.
- **B.** It stays current until Nadia opens it.
- **C.** It is deleted, and the task starts from the 08:00 email again.
- **D.** It is updated in place, so the task keeps one revision number.

**7.** Which test shows that a restart loses nothing? *Choose one.*

- **A.** The worker's logs show no errors after the restart.
- **B.** Kill it after 08:00; it resumes with nothing repeated.
- **C.** The model gives the same summary after the restart as before.
- **D.** The Durable Object reports that its storage is intact.

**8.** Card settlements of 95,000 are expected on Monday 8 March. What does the rail require before an option may use them? *Choose one.*

- **A.** Nothing; the model can assume expected money will arrive.
- **B.** The model's estimate of how likely they are to arrive, in percent.
- **C.** A source for it, and the option marked as depending on it.
- **D.** Nadia's approval to count expected money at all.

**9.** The cut-off for transfers is 15:00. The fixture clock says 14:50 on Wednesday. Who computes whether a same-day transfer is still possible? *Choose one.*

- **A.** The model, from the email's wording about "today".
- **B.** The provider's date tool.
- **C.** Code, from the simulated clock.
- **D.** Nadia, who is asked whether ten minutes is enough.

**10.** Why does the task record which duty version it ran under? *Choose one.*

- **A.** So a later change can't alter what the task meant.
- **B.** So the model can be told which duty version wrote its prompt.
- **C.** So the inbox can sort tasks by when the duty was last changed.
- **D.** So billing can charge more for tasks under a newer duty version.

**11.** A learner stores the payroll amount in the system prompt so the model "remembers it". What is wrong? *Choose one.*

- **A.** Nothing, as long as the prompt is versioned in the repo.
- **B.** System prompts are limited to 1,000 tokens, so it may be cut.
- **C.** The rule belongs in the record, and in code that checks every option.
- **D.** The amount is private, so it must be hashed before the model sees it.

**12.** Defence 1 asks the learner to explain one tenant-isolation decision. Which would fail? *Choose one.*

- **A.** A tool takes the company ID as an argument so Nadia can switch shops.
- **B.** Tasks carry `org_id` and RLS is set per transaction from the verified token.
- **C.** Event keys start with the tenant, so two shops' events can't collide.
- **D.** Crescent Sweets' tests run beside Sunrise Bakery's in every CI run.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. B.** The model proposes; code checks. A broken option is withdrawn before anyone sees it. (A) a model may notice, but code must; (C) showing an unsafe option asks her to catch the worker's mistake; (D) the rule is checked every time, not routed to a person. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/)

**2. B.** The rule is about the balance on payday, checked by code for every option. (A) it doesn't fix an order of payment; (C) there is no amount threshold; (D) approval isn't the rule. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/)

**3. D.** The business record keeps the commitments; the worker reloads it before acting, so nothing is lost or repeated. (A) the model's state isn't the record; (B) starting again risks a second alert; (C) a restart needs no person. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [33.4 One object per conversation, and the worker's record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/)

**4. D.** The runtime's session is for the conversation in flight; the record is the company's and outlives a model or provider change. (A), (C) speed and price aren't the reason; (B) the limit isn't the point. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/)

**5. D.** A balance comes from code and the sources, never from a model's guess. (A), (B) and (C) are all designs a learner may choose in this step's design call. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**6. A.** A later source can make an earlier revision stale; the worker rechecks and makes a new revision. (B) she'd decide on stale figures; (C) the task keeps its history; (D) editing in place loses what the owner saw. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/)

**7. B.** The resume test proves the behaviour: same task, same revision, nothing sent twice. (A) a quiet log isn't a test; (C) a summary can match while an alert repeats; (D) storage intact doesn't prove the commitments held. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/)

**8. C.** Every figure comes from a source; an option that relies on expected money says so. (A) an assumption without a source is an invented fact; (B) a model's estimate isn't a source; (D) may be a design call, but the rail is the source and the label. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/)

**9. C.** Dates and cut-offs are computed by code from the simulated clock. (A) wording is outside text; (B) a tool's clock is real time, not the fixture's; (D) it's arithmetic, not a decision for her. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/)

**10. A.** A task's evidence is only clear against the rules it ran under. (B) the model doesn't need it; (C) sorting isn't the purpose; (D) billing doesn't depend on it. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/)

**11. C.** A rule in a prompt guides the model; a rule in code enforces it, and moves with no change when the model does. (A) versioning doesn't make a prompt enforce anything; (B) length isn't the problem; (D) hashing would make it useless. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [31.8 Memory never overrides policy](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/memory-never-overrides-policy/)

**12. A.** The tenant comes from identity, never from input. (B), (C) and (D) are sound isolation decisions. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [19.12 How do you prove the data stays apart?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/proving-the-data-stays-apart/)

</details>

## Submission checklist

- [ ] `src/money/` with property tests, and every option verified before it is shown
- [ ] The new tables under forced row-level security
- [ ] The worker resuming from Neon after a kill at four points
- [ ] `run.md` and `trace.png` for a killed-and-resumed run, on each provider
- [ ] **Evals:** `dates` and `resume`, every safety case passing on every run on both providers
- [ ] **Tenant isolation:** the cross-tenant suite passes and covers the new tables, with Crescent Sweets' own MF-2291
- [ ] **Benchmark records:** critical defects now counted by code in the product record; `dates` and `resume` rows in the model record
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Project defence** (defence 1, end of milestone 1): the video link in `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project))
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-04-done` and pushed

## References

- [The ambient worker: the rails](../docs/ambient-worker.md#the-rails) · [Ledger Desk's reference day](../docs/reference-day.md)

---

[← Step 03: Two Providers Behind One Port](../step-03-two-providers/) · [Roadmap](../README.md#roadmap) · [Step 5: Standing Duties →](../step-05-standing-duties/)
