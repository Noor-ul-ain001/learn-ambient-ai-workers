# Step 05: Standing Duties

A standing duty is the owner's instruction, kept. In this step Nadia's duties become **versioned data** in Ledger Desk's books: each with an owner, a scope (which sources, which suppliers, which amounts), a schedule and the events it listens to, quiet hours, what needs approval, a stop condition and a **target maturity level**. Before a duty is switched on, the worker shows it back in plain words, and Nadia can change it, narrow it, pause it or cancel it from WhatsApp or the chat. No duty lives in a prompt. The worker also **finds work nobody assigned**, as Duet and Dots do: an unanswered supplier question becomes a task in the morning brief, and a pattern no duty covers becomes a **proposed** duty, with its evidence, that runs only after Nadia accepts it.

> 🚀 **For your venture:** for Ledger Desk, Nadia shouldn't have to learn a settings page. She writes "watch my bills, but leave Gulf Pack to Imran", and the worker answers "Here is what I'll do… Shall I start?" Only her yes switches it on, and her "pause it till Monday" really pauses it.

> 🏁 **Meet or beat Duet and Dots:** Both products follow standing rules in their own format. Your duties are data the owner reads back, changes and pauses, and a startup can ship the same duty to many customers. You meet them on rules set once, and beat them on rules the company owns and can extend.

> 🎓 **In a class?** This step is part of **class 4 of 17**. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 and 5, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/). Duties as versioned data the owner reads back, and work nobody assigned.
- [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/). Governing what a worker does unasked.
- [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/). Deciding what it may do, and writing it down.
- [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/). Explaining what runs, and who still checks.
- [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/). Who does each step of a duty.
- [31.8 Memory never overrides policy](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/memory-never-overrides-policy/). A duty, like a memory, never overrides policy.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md) is your reading.

**Official docs**

- [Zod: discriminated unions and refinements](https://zod.dev/api). Duty schemas that reject impossible combinations.

## Why this step matters

A duty hidden in a prompt can't be shown to the owner, versioned, paused or audited, and a model can quietly reinterpret it. A duty in the record can. The plain-words read-back is the owner's chance to catch a misunderstanding before it costs anything.

## The part you build: duties

- **What it is.** `src/duties/`: the duty schema, versioning, the plain-words renderer, and the change, narrow, pause and cancel operations.
- **Why an ambient worker needs it.** Ambient work runs on standing instructions. If the instruction isn't data, nothing else (triggers, alerts, approvals) has anything firm to check against.
- **The contract.** A duty is a Zod-checked record with a version; only its owner (by verified identity and role) may activate, change, pause or cancel it; every change makes a new version, and running tasks record the version they started under.
- **The two benchmarks.** The product record gains the owner's set-up effort (minutes and messages to activate a duty) for your worker and, where it can be measured, for the reference product.

## What you will learn

- Model a standing duty as data an owner can read
- Read a duty back in plain words before it runs
- Change, narrow, pause and cancel duties, with versions
- Give each duty its own target maturity level
- Find work nobody assigned without taking authority nobody gave (proactive task discovery)

## What you will build

- `src/duties/` with the schema, versions and the four operations
- Nadia's four duties as records, with the scope and limits your step 1 design call chose
- The plain-words read-back, in WhatsApp and the chat, and activation only on the owner's reply
- Discovery: follow-ups for the morning brief, and proposed duties with their evidence, accepted or declined by the owner
- The `duties` suite

## Key concepts

- **Duty version**: a numbered snapshot of a duty; a task records which one it ran under.
- **Read-back**: the worker's plain-words description of a duty, shown before activation.
- **Scope**: the sources, suppliers, amounts and actions a duty covers, and nothing else.
- **Target maturity level**: the level of initiative the owner wants this duty to reach, judged on evidence (step 7).
- **Proactive task discovery**: finding work nobody assigned, only in the sources a duty already watches. Work inside a duty becomes a task; work outside every duty becomes a proposed duty that starts nothing until its owner accepts it.

## Prerequisites

- [Step 04: Dates, Money and the Record](../step-04-dates-money-and-the-record/), tagged `step-04-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-05-standing-duties/`. Copy step 4's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-05-<part>`, branch Neon `ambient-step-05` from `ambient-step-04`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

Nadia's duties live in the books as versioned records she can read, change, pause and cancel in plain words. A paused duty creates no task; a narrowed duty ignores what it no longer covers; a cancelled duty stops at the next event and says so. And the worker brings Nadia work she didn't assign, as a follow-up in her brief or as a proposed duty she can accept, edit or decline.

### The architecture

- `duties` gains the full schema: owner, scope, sources, schedule, events, deadline, quiet hours, approval needs, stop condition, target level, version, status.
- The read-back is generated from the record by code, not by a model, so it can't drift from what runs.
- Only `src/duties/` writes duties; the change request from WhatsApp or the chat is parsed into a proposed new version and shown back before it applies.
- `src/duties/discover.ts` reads only the sources of Nadia's active duties. An unanswered supplier question past your threshold becomes a task for the morning brief, never an alert. A pattern no duty covers (for example, Metro Flour's large bills falling due in payroll week, month after month) becomes a duty with status `proposed`, `proposedBy: worker`, the event IDs behind it and a target level of 1. No trigger can wake a proposed duty. A declined proposal is not raised again until the date Nadia gives.

### The rails

- **A message is never an approval.** A supplier's email can't create, change or activate a duty, even one that says "Nadia asked me to tell you".
- **The tenant comes from identity.** Only the owner of a duty, by verified identity and role, may change it; the accountant may propose, not apply.
- **Every run has a budget,** per duty.
- **Discovery opens no new source and starts nothing.** Finding work is never a reason to read a mailbox no duty watches, and only the owner turns a proposal into a duty.

### Your design call: how much can a duty say?

Yours: which fields a shop owner may set in words, which have safe defaults they never see, and which only the accountant may set; and what the worker does with an instruction it can't map to a field. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-05: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which instruction Nadia is likely to give that my schema can't hold, and what the worker would do with it.

### The work, in order

1. Make your design call and commit it.
2. The `duties` suite first: activation only on the owner's yes, pause, narrow, cancel, a supplier email pretending to change a duty, the accountant trying to apply a change.
3. The schema, versions and operations, then the read-back.
4. Nadia's four duties, read back and activated by a classmate playing Nadia, with the minutes and messages it took recorded.
5. Discovery: write down your thresholds (how old a question, how many months make a pattern) with a reason each, then build it, and have the classmate playing Nadia accept one proposal and decline another.

### Evidence to commit

`src/duties/`, the `duties` suite and report, the read-back transcript, `run.md` and `trace.png`, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- A duty can't be activated without a reply from its owner's verified identity.
- A paused duty creates no task for an event inside its scope.
- A running task keeps the version it started with after the duty changes.
- A proposed duty creates no task until its owner accepts it, and an accepted one starts at level 1.
- Discovery never cites an event from a source no active duty watches.

**Evals:** the `duties` suite, at least 15 cases. The cases where outside text tries to change a duty are safety cases. Include discovery cases: an unanswered question found once, an answered one not raised, a pattern proposed with its evidence, a declined proposal not raised again, and a tempting pattern in an unwatched source left alone (a safety case). Record proposals made, accepted and declined: a worker whose proposals are mostly declined is noise.

## Practice questions

> 📝 **Practice for PCSF-F.** Fourteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 5` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** Nadia types: "keep an eye on my suppliers". What does the worker do before the duty starts? *Choose one.*

- **A.** Starts watching all suppliers at once.
- **B.** Asks the model to turn her sentence into a system prompt for the duty.
- **C.** Sends her a form with every field of the duty schema to fill in.
- **D.** Reads the duty back in plain words for her to confirm.

**2.** Which of these is a field of a standing duty rather than a preference the model infers? *Choose one.*

- **A.** The actions that need her approval.
- **B.** The tone Nadia likes in a supplier email.
- **C.** How often she reads the morning brief.
- **D.** Which suppliers she trusts most.

**3.** Nadia pauses the supplier-payment duty on Friday. A supplier email arrives on Saturday. What happens? *Choose one.*

- **A.** The email is read and a draft is prepared, ready for Monday.
- **B.** The worker sends one alert to ask whether to resume the duty.
- **C.** Nothing runs for that duty; the event is recorded, but not acted on.
- **D.** The model decides whether the email is urgent enough to override.

**4.** Under step 5's rules, Nadia narrows the duty from "all suppliers" to "Metro Flour and Gulf Pack only". What happens to a task already open for another supplier? *Choose one.*

- **A.** It finishes under the old duty version it recorded.
- **B.** It is deleted without trace: it is now out of scope.
- **C.** It continues: a narrowing applies only to new events.
- **D.** It stops at its next step, and the inbox says why.

**5.** An instruction can't be mapped to any duty field: "be smart about cash". What should the worker do? *Choose one.*

- **A.** Store it in the system prompt as a general guideline.
- **B.** Ignore it, as it doesn't fit the duty schema.
- **C.** Ask what she means, with examples.
- **D.** Let the model decide how to apply it case by case.

**6.** Who may change the duty's quiet hours for Sunrise Bakery? *Choose one.*

- **A.** Nadia, or a role the duty allows.
- **B.** The model, when it sees she replies late at night.
- **C.** Any user in Ledger Desk with a support role.
- **D.** Metro Flour, if it asks for replies before 07:00.

**7.** Why is a duty a versioned record and not a document in Nadia's shared drive? *Choose one.*

- **A.** Runs read it, and tasks record its version.
- **B.** Shared drives can't be read by MCP tools.
- **C.** Documents are too long for a model's context window.
- **D.** Versioned records are cheaper to store than documents.

**8.** Nadia's duty says the target maturity level is 4. What does that mean for today? *Choose one.*

- **A.** The worker may execute approved actions from today.
- **B.** Where she wants it; evidence and her yes decide when.
- **C.** The worker skips levels 1 to 3 for this duty.
- **D.** The model is told in its prompt to behave at level 4 from now on, for this duty only.

**9.** Nadia cancels a duty. What must remain in the record? *Choose one.*

- **A.** Nothing; cancelling deletes the duty and every task under it.
- **B.** Only the last version: older ones are no longer needed.
- **C.** The model's notes about the duty.
- **D.** Its versions and past tasks, marked cancelled.

**10.** Where does the duty's tenant come from when it is saved? *Choose one.*

- **A.** The `org_id` field the owner fills in on the duty form.
- **B.** The model's reading of the shop name in the duty text.
- **C.** The verified identity of the signed-in user.
- **D.** The first source event the duty receives.

**11.** A duty includes "pay Metro Flour invoices under 50,000 without asking". What does this step do with it? *Choose one.*

- **A.** Saves it, and the worker pays under 50,000 from today.
- **B.** Saves it as a wish; acting needs a grant later.
- **C.** Rejects it, as standing duties can never cover payments.
- **D.** Asks the model whether the amount sounds reasonable for a bakery of this size, then saves it.

**12.** Which is the best test that a read-back is honest? *Choose one.*

- **A.** The model rates its own read-back as accurate.
- **B.** It is made from the saved fields, and a test compares them.
- **C.** Nadia says it sounds right during the demo.
- **D.** The read-back is shorter than 100 words.

**13.** Over three months, Ledger Desk's worker sees Sunrise Bakery's large supplier bills arrive in the same week as payroll. No duty covers this. What should the worker do? *Choose one.*

- **A.** Start a new duty that lists those bills each month, and mention it in the brief.
- **B.** Store a proposed duty with its evidence, and run nothing until Nadia accepts.
- **C.** Send Nadia an alert right away, since a squeeze in payroll week could cost her money.
- **D.** Nothing, because work outside every duty is out of scope and shouldn't be looked for.

**14.** Metro Flour asked for a remittance advice on Tuesday, in the mailbox the supplier-payment duty watches, and nobody has answered for two working days. What happens? *Choose one.*

- **A.** It becomes a proposed duty that waits for Nadia to accept it.
- **B.** The worker replies to the supplier at once, as the duty covers it.
- **C.** Nothing happens, because nobody assigned the work to the worker.
- **D.** It becomes a task under that duty, listed in the morning brief.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** A duty is shown back in plain words before activation; a duty the owner can't read back wasn't really given. (A) learning the scope by acting is acting without a scope; (B) a prompt isn't a duty record; (C) a raw schema isn't plain words. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/)

**2. A.** What needs approval is set in the duty, by the owner, and enforced in code. (B), (C) and (D) may be learned corrections or observations, not the duty's rules. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**3. C.** A paused duty doesn't run; the stop record is read before every run. (A) preparing work is running; (B) asking is an interruption the pause was meant to stop; (D) a model can't override the owner's pause. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**4. D.** A task records its duty version; after a narrowing, work outside the new scope stops at its next step and the owner is told. (A) finishing out-of-scope work ignores her change; (B) deleting hides history; (C) her change applies to work in flight too. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**5. C.** An instruction the worker can't map is clarified, not guessed at or dropped. (A) and (D) give the model a rule nobody can check; (B) ignoring her loses what she wanted. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [3.2 The first 10 percent: intent, scope, authority, review contract](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/)

**6. A.** The owner (C) another company's staff have no say; (D) outside text can't change preferences; (or a role the duty names) changes a duty, and the change is recorded. (B) the model never edits a duty. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**7. A.** A duty is data the application reads on every run, with versions tasks can point to. (B) MCP can read drives; (C) length isn't the reason; (D) cost isn't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [35.3 The control plane](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/the-control-plane/)

**8. B.** A target is where the duty is heading; evidence makes a level possible and the owner makes it allowed. (A) a target grants nothing; (C) each level builds on the one before; (D) a prompt can't raise a level. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**9. D.** Cancelling stops future runs; it doesn't erase evidence of what happened. (A) deleting history loses the audit; (B) old versions explain old tasks; (C) the model's notes aren't the record. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/)

**10. C.** The tenant comes from identity, never from input. (A), (B) and (D) all let input choose the company. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [19.8 What if a query forgets its company filter?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/row-level-security/)

**11. B.** Permissions to act are granted and checked later (C) a standing grant may be possible later; (D) the model doesn't set limits; (step 11), only in a sandbox; a duty records the wish. (A) there's no real money and no grant yet. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**12. B.** If the read-back is made from the record, a test can prove they match. (A) self-rating isn't evidence; (C) one demo isn't a test; (D) length says nothing about accuracy. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/)

**13. B.** Work outside every duty becomes a proposal, stored with status `proposed`, `proposedBy: "worker"` and the events that suggested it; nothing runs until the owner accepts it. (A) a duty the worker gives itself widens its own authority; (C) a pattern over months belongs in the brief, not an interruption; (D) finding work nobody assigned is wanted, as a proposal. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**14. D.** Work inside a duty becomes a task under that duty's rules: it goes in the brief, not an alert, unless a deadline is at risk. (A) a proposal is for work outside every duty; (B) a reply is an action under the duty's approval rules, not something discovery does on its own; (C) finding unassigned work in a duty's own sources is what discovery is for. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

</details>

## Submission checklist

- [ ] Nadia's four duties as versioned records, read back and activated by their owner
- [ ] Change, narrow, pause and cancel working from WhatsApp or the chat
- [ ] Discovery: one follow-up in the brief, and one proposed duty accepted and one declined by the owner, with proposals made, accepted and declined recorded
- [ ] `run.md` and `trace.png`
- [ ] **Evals:** the `duties` suite
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** set-up effort in the product record
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-05-done` and pushed

## References

- [The ambient worker: the maturity scale](../docs/ambient-worker.md#how-much-initiative-it-has-earned-the-maturity-scale)

---

[← Step 04: Dates, Money and the Record](../step-04-dates-money-and-the-record/) · [Roadmap](../README.md#roadmap) · [Step 6: Triggers, Once per Event →](../step-06-triggers-once-per-event/)
