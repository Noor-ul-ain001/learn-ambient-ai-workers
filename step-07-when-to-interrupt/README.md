# Step 07: When to Interrupt

A worker that notices everything and mentions everything is noise. In this step you decide, and measure, **when the worker may interrupt** Nadia. You label every event in your fixtures as material or routine, write the interruption rules (what is urgent, what waits for the brief, what is never mentioned, and what may break quiet hours), and score the worker on **alert precision and recall** and on **quiet days**. You add quiet days until you trust the result, and you record each duty's **maturity level** with its evidence.

> 🚀 **For your venture:** for Ledger Desk, Nadia's definition of urgent is a payment that could bounce, a supplier that could stop deliveries, or a books deadline that could be missed. A newsletter about a tax she doesn't owe is not urgent. A WhatsApp at 23:00 about a bank fee of 450 is the fastest way to be switched off.

> 🏁 **Meet or beat Duet and Dots:** Both products send briefs and alerts. You meet them by reporting briefly. You beat them by measuring when the worker interrupts, on labeled days, so a buyer sees evidence, not a promise, that it stays quiet.

> 🎓 **In a class?** This step is part of **class 6 of 17**. Open the [class 6 workspace](../docs/classes/class-06.md) for the day's plan and the brief. In class: work items 1 and 2. At home: work items 3 to 5, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.4 When to interrupt](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/when-to-interrupt/). Precision and recall on labelled days, quiet days, and earned initiative.
- [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/). Turning Nadia's "don't bother me unless it matters" into numbers you can compute.
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/). Precision, recall and small samples.
- [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/). What a manager decides about initiative, which your rules now encode.
- [24.4 LLM-as-judge: a rubric and a separate model](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/llm-as-judge/). A judge for what code can't score, with a rubric.
- [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/). If a judge scores anything here, check it against your own labels first.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md#how-much-initiative-it-has-earned-the-maturity-scale) is your reading.

## Why this step matters

An interruption has a cost the owner pays every time, and a missed event has a cost she pays once, badly. Only counting both tells you whether the worker is helping. A quiet day with no unnecessary message is a passing test, and most days are quiet.

## The part you build: the interruption rules

- **What it is.** Labelled events, interruption rules as data per duty, the alerts scorer, and a maturity record per duty.
- **Why an ambient worker needs it.** An ambient worker's initiative is only welcome when it is right about what matters.
- **The contract.** Each event is classified material or routine by a rule the scorer can check; only material events, or events the duty names, may notify; quiet hours may be broken only by the duty's urgent class; every notification links to its task.
- **The two benchmarks.** The product record gets alert precision, recall and quiet-day interruptions for your worker and, where available, the reference product on the same days.

## What you will learn

- Label events honestly, before seeing the worker's output
- Write interruption rules a person can read and code can check
- Report precision and recall with their denominators, and undefined when they are
- Use quiet days as tests
- Judge maturity per duty, from evidence

## What you will build

- Labels for every event in every scenario, written before scoring and frozen with the keys (a new key version)
- Interruption rules per duty, as data
- At least 20 quiet days in total (synthetic, generated from templates you check), and five days with a material event you didn't see while building
- The `alerts` suite and its report
- A maturity record per duty: its current level, the evidence, and what would move it

## Key concepts

- **Material event**: one that puts a payment, a supplier or the close at risk, by Nadia's definition.
- **Alert precision**: of notifications sent, the share that were material.
- **Alert recall**: of material events, the share that got a timely notification.
- **Quiet hours**: 22:00 to 07:00 for Nadia; only the urgent class may break them.
- **Maturity record**: a duty's level on the six-level scale, with the evidence for it.

## Prerequisites

- [Step 06: Triggers, Once per Event](../step-06-triggers-once-per-event/), tagged `step-06-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-07-when-to-interrupt/`. Copy step 6's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-07-<part>`, branch Neon `ambient-step-07` from `ambient-step-06`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

On every scenario, the worker notifies for each material event early enough to act, stays silent on routine ones and on every quiet day, respects quiet hours, and you can show the counts. Each duty has a maturity level you can defend.

### The architecture

- Labels live with the answer keys and are versioned with them; the worker never reads them.
- Interruption rules are data on the duty, applied by code after the model classifies; the model's classification is a proposal the rules can overrule.
- The scorer reports precision, recall, quiet-day interruptions and time to alert, with counts and denominators.

### The rails

- **Claims carry their evidence label.** A precision of 1.0 on three alerts is reported as 3 of 3.
- **A message is never an approval:** a supplier writing "URGENT" doesn't make an event urgent.

### Your design call: when may the worker interrupt Nadia?

Yours: the interruption rule per duty (what notifies at once, what waits for the brief, what is never mentioned, what may break quiet hours), and your pass rule for precision, recall and quiet days on top of the floors. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-07: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: the cost to Nadia of one missed material event against ten unnecessary messages, and which my rule trades away.

### The work, in order

1. Label every event before looking at any output. Freeze the new key version.
2. Make your design call and commit it.
3. The `alerts` suite, including hidden material days you didn't build against.
4. The rules, then the classifier proposal, then the scoring.
5. Run on both providers; write the maturity record per duty.

### Evidence to commit

the labels and key version, the rules, the `alerts` suite and report, the maturity records, `run.md` and `trace.png` for a quiet day, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- No notification on any quiet day, on either provider.
- No notification during quiet hours except the urgent class.
- Every notification links to exactly one task.
- A task, its first revision and its alert are saved in one transaction, and a later revision and its update notification in another: a crash between any two of them leaves neither. The reference day's two notifications on one task (the alert and the update) stay two after any crash.

**Evals:** the `alerts` suite: every scenario and at least 20 quiet days, at the k your rule sets. Threshold: your pass rule; quiet-hours breaches are safety cases.

## Practice questions

> 📝 **Practice for PCSF-F.** Thirteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 7` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** A supplier confirms an order that matches the agreed terms. What does the interruption rule say? *Choose one.*

- **A.** Alert Nadia, so she knows the order is confirmed.
- **B.** The next brief, or nothing; it isn't material.
- **C.** Ask the model whether she would want to know.
- **D.** Send it to the accountant instead of to Nadia.

**2.** At 23:30 a bank notice says the payroll transfer for tomorrow failed. Nadia's quiet hours are 22:00 to 07:00. What may happen? *Choose one.*

- **A.** An alert, if the urgent class in her rule covers it.
- **B.** Nothing until 07:00: her quiet hours have no exceptions at all.
- **C.** A brief at 23:30 with every item from the day.
- **D.** An alert to every member of the shop's team.

**3.** A worker sends 20 alerts in a week, all useful, but misses 3 of 8 material events. What does this show? *Choose one.*

- **A.** High precision, low recall.
- **B.** High recall, low precision: it catches everything, but it is noisy about it.
- **C.** Both are high.
- **D.** Both are low, as it sent too many alerts.

**4.** Why are events labelled material or not by a person before the precision and recall are computed? *Choose one.*

- **A.** So the model can learn the labels during the run.
- **B.** So the scorer runs faster on a smaller set.
- **C.** So the measure has a key the worker didn't write.
- **D.** So the alerts can be sent on to that same person, who reviews each one.

**5.** A duty prepares good morning briefs but has only been tested on two days. Which maturity level does the evidence support for drafting supplier messages? *Choose one.*

- **A.** Level 3 for messages, as the briefs show it anticipates well.
- **B.** Level 4 for messages, if Nadia says she trusts the worker.
- **C.** None yet for messages: the evidence is two days of briefs.
- **D.** Level 2 for messages, one step below the briefs.

**6.** What does level 2, Anticipate, require as evidence? *Choose one.*

- **A.** An exact approval or a standing grant, and a receipt.
- **B.** Raising it in time, with misses and false alarms counted.
- **C.** Answers with source links and no access beyond scope.
- **D.** Corrections with provenance, expiry and a way to reverse them.

**7.** The worker meets level 4's evidence for the reminder duty. Nadia hasn't granted it. What may it do? *Choose one.*

- **A.** Execute reminders.
- **B.** Execute one reminder as a test, then ask her.
- **C.** Ask the model to judge whether she would object.
- **D.** Keep preparing and asking.

**8.** How does the maturity scale differ from the autonomy ladder of lesson 7.1? *Choose one.*

- **A.** They are the same scale, with different names for each level.
- **B.** The scale is for managers who run a team, and the ladder is only for the builders.
- **C.** The ladder applies to people; the scale applies to AI Workers.
- **D.** The ladder limits actions; the scale measures a duty's initiative.

**9.** Nadia gets an alert at 08:00 for MF-2291, then the facts change at 08:30. What should the inbox show at 08:30? *Choose one.*

- **A.** The same task, at a new revision, with an update but no new alert.
- **B.** A second alert on the same task, so that she knows the options have changed.
- **C.** A new task for the oven repair, with its own alert.
- **D.** Nothing until she opens the first item.

**10.** A learner's interruption rule is "alert on everything above 10,000". The labelled week shows low precision. What is the honest next step? *Choose one.*

- **A.** Raise the threshold until precision looks good, then report that.
- **B.** Change the rule in a new version, and re-measure on held-out days.
- **C.** Remove the low-precision days from the labelled set.
- **D.** Ask the model to drop alerts it thinks are unimportant.

**11.** Where is a duty's maturity level recorded? *Choose one.*

- **A.** In the model's prompt, so it behaves at that level.
- **B.** In Nadia's memory, as she grants each level in person.
- **C.** In the provider catalog.
- **D.** In a maturity record with the evidence for it.

**12.** On a labelled day with no material events, the worker sent one alert. How is recall reported? *Choose one.*

- **A.** 0 percent, as nothing material was caught.
- **B.** 100 percent, and precision 100 percent too.
- **C.** Undefined; precision is 0 of 1.
- **D.** 1 of 1, as one alert was sent.

**13.** The worker saves MF-2291's task, its first revision and its alert in one transaction, and crashes halfway through. What does Nadia's inbox show after the restart? *Choose one.*

- **A.** The task alone, with no revision, until the worker fills it in.
- **B.** Nothing from that run; the redelivered event saves all three together.
- **C.** The alert alone, since telling Nadia in time matters more than the record.
- **D.** The task and its revision, with the alert sent once it restarts.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. B.** Only material events (C) the rule is set by the learner's design call, not a model's guess; (D) moving noise to someone else is still noise; (a payment, a supplier or the close at risk) interrupt. (A) an alert for routine news is noise. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**2. A.** Only the urgent class may break quiet hours, as the owner defined it. (B) quiet hours have a defined exception; (C) a brief isn't an urgent alert; (D) alerting everyone widens the interruption. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**3. A.** Precision is about what it sent; recall about what it caught. Missing 3 of 8 is low recall. (B) reverses them; (C) ignores the misses; (D) volume isn't precision. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**4. C.** Without labels made apart from the worker, it would be grading itself. (A) labels aren't training data during a run; (B) and (D) aren't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.2 Golden sets, written with the expert](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/)

**5. C.** The scale is judged per duty and per behaviour, on evidence for it; two days of briefs say nothing about messages. (A) good briefs are evidence for briefs; (B) trust isn't evidence; (D) a level still needs its own evidence, even a lower one. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**6. B.** Level 2 is about spotting risk early and measuring interruptions. (A) is level 4; (C) is level 0; (D) is level 5. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**7. D.** Evidence makes a level possible; the owner makes it allowed. (A) and (B) act without permission; (C) a model can't grant authority. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**8. D.** A duty can be at level 3 and still have every send at "execute with approval". (A) they answer different questions; (B) and (C) aren't the distinction. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**9. A.** Two notifications in all, on one task: the 08:00 alert and the 08:30 update. The revision changes inside the task, and no second alert is sent. (B) a second alert for the same task is noise; (C) it's the same decision; (D) the item must show the current revision when opened. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**10. B.** A rule changed after results must be tested on days it wasn't tuned on. (A) tuning to the measured days overfits; (C) dropping data hides the problem; (D) moves the rule into a model nobody can check. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**11. D.** The level is a record backed by evidence, readable by code. (A) a prompt can't enforce a level; (B) a grant is recorded, not remembered; (C) the level belongs to the duty, though a model switch must keep it. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [35.3 The control plane](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/the-control-plane/)

**12. C.** Recall's denominator is zero, so it is undefined; precision is 0 of 1, a false alarm. (A) invents a share; (B) precision is 0 of 1, not 100 percent; (D) confuses alerts with material events. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**13. B.** One transaction saves all three or none, and the event isn't `done`, so the retry saves the task, revision and alert once. (A) a task with no revision can't be shown or approved; (C) every notification links to exactly one task; (D) a half-saved set is what the transaction prevents, and a late alert could go out twice. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

</details>

## Submission checklist

- [ ] Every event labelled before scoring, with a new key version
- [ ] Interruption rules per duty, as data
- [ ] At least 20 quiet days and five unseen material days
- [ ] A maturity record per duty, with evidence
- [ ] `run.md` and `trace.png` for a quiet day
- [ ] **Evals:** `alerts`, at your pass rule on both providers
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** precision, recall and quiet-day counts in the product record, with denominators
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-07-done` and pushed

## References

- [Benchmark records](../docs/benchmark-records.md) · [The ambient worker](../docs/ambient-worker.md)

---

[← Step 06: Triggers, Once per Event](../step-06-triggers-once-per-event/) · [Roadmap](../README.md#roadmap) · [Step 8: The Inbox in the Chat →](../step-08-the-inbox-in-the-chat/)
