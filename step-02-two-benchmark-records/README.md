# Step 02: Two Benchmark Records

Two questions will judge everything you build. Can a shop owner delegate the same work to your worker as to the market's reference product, with comparable results and review time? And which model, or mix of models, gives those results at the lowest cost per accepted task? In this step you set up the **product record** and the **model record** in your fork, freeze their scoring rules, write a **scorer** in TypeScript that computes every measure from the run records, turn the floors into code in `evals/floors.yaml` with a regression gate in CI, and make a first **baseline** run of the reference product on Sunrise Bakery's day, or record honestly why you can't.

> 🚀 **For your venture:** for Ledger Desk, a buyer comparing you with a big lab's assistant will ask "is yours as good?" Nadia's accountant will ask "how do you know?" This step makes sure that when you answer, every number came from a run you can show, and nothing came from a vendor's brochure.

> 🏁 **Meet or beat Duet and Dots:** This is where the bar is written down. Start the product record against Duet and Dots, with every row labeled measured, documented or unavailable, so "we beat them" is never a claim without evidence.

> 🎓 **In a class?** This step is part of **class 2 of 17**, with step 3. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 to 6, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [39.6 Two honest benchmarks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/two-benchmarks-honestly/). The product and model benchmarks, every result labelled.
- [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/). Turning "good" into a measure you can compute.
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/). Precision, recall, pass^k, and what a small sample can and can't show.
- [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/). A regression gate in CI, so a later step can't quietly break an earlier one.
- [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/). The four checks a reviewer applies, which the product record scores.
- [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/). Why the unit is the accepted task, not the call.

> 📖 *Model-Independent AI Workers* is new in the book: if a link to it above doesn't open yet, [Benchmark records](../docs/benchmark-records.md) is your reading.

**Official docs**

- [Claude Duet product page](https://claude.com/product/claude-duet). The reference product, as described by its maker; a reason to test, never a result. Check [sources and versions](../docs/sources-and-versions.md) for what was true when this step was written.
- [GitHub Actions: workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions). The regression gate runs here.

## Why this step matters

Without a frozen record, comparisons drift toward what the builder hoped. A worker that "seems as good as Duet" is a claim; a worker that raised two notifications on one task where Duet raised three, with the same inputs and the same key, is a result. The model record matters just as much: from step 3 on you will be tempted to pick models by price list, and only a record of cost per **accepted** task, retries and review time included, stops that.

## The part you build: the two benchmark records and the scorer

- **What it is.** `benchmarks/product/` (one record per system per scenario run) and `benchmarks/models/` (one record per model and route per scenario run), in the formats of [Benchmark records](../docs/benchmark-records.md), a scorer, and the floors as code.
- **Why an ambient worker needs it.** An ambient worker's quality is mostly in what it didn't do: the alert it didn't send, the task it didn't duplicate. Those only show up in counts computed from records.
- **The contract.** Every record names the scenario and key version, the system or model with its exact version, the date, the permissions given, the evidence label (measured, documented or unavailable) and the raw output's location. The scorer never reads a model's opinion of itself.
- **The two benchmarks.** This step creates both. The product record gets its first entries: your worker's level-0 answers and the reference product's baseline (or its unavailable record). The model record gets its first row.

## What you will learn

- Write a benchmark record that someone else could re-score
- Compute precision and recall of alerts, and say when either is undefined
- Report pass^k with the number of runs, and never claim more than the runs show
- Label every result measured, documented or unavailable
- Put floors in code, so a broken one fails CI
- Run a vendor's product on synthetic inputs without connecting it to anything real

## What you will build

- `benchmarks/product/` and `benchmarks/models/`, with Zod schemas for both record formats in `src/contracts/benchmarks.ts`
- `scripts/score.ts`: reads the answer keys and the run records and writes both tables in `benchmarks/README.md`
- `evals/floors.yaml` and a regression gate (`npm run evals`, then the gate) in CI that fails when any floor or your pass rule is broken
- A first product record for your worker (the level-0 cases) and one for the reference product's baseline on Sunrise Bakery's day, or an **unavailable** record with the reason and the date
- A test account (mail, calendar and a folder for the bank CSVs) loaded with the reference day's exported fixtures, if you have the reference product

## Key concepts

- **Product benchmark**: the same scenarios, inputs, permissions and deadlines for your worker and the reference product, scored by the same key.
- **Model benchmark**: the same duties on each model and route, with cost per accepted task.
- **Evidence label**: measured (you ran it and kept the raw result), documented (a vendor or the book says so) or unavailable (with the reason).
- **Alert precision**: of the notifications sent, the share that were material; undefined when none were sent.
- **Alert recall**: of the material events, the share that got a notification; undefined when there were none.
- **pass^k**: the share of cases that were right in every one of k runs.
- **Floor**: a minimum your own pass rule may be stricter than, never looser.

## Prerequisites

- [Step 01: The Reference Day and Its Sources](../step-01-the-reference-day-and-its-sources/), tagged `step-01-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-02-two-benchmark-records/`. Copy step 1's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-02-<part>`, branch Neon `ambient-step-02` from `ambient-step-01`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything. The sources Worker becomes `ambient-step-02-sources`.

### The goal

Your fork holds two records that a grader could re-score without you, a scorer that turns them into tables, and a gate that fails CI when a floor breaks. The product record has a first honest entry for the reference product: a baseline on Sunrise Bakery's day, or "unavailable" with a reason a grader would accept.

### The architecture

- Record formats exactly as [Benchmark records](../docs/benchmark-records.md) defines them, as Zod schemas; a record that doesn't parse fails the gate.
- `scripts/score.ts` computes every measure from the records and the frozen keys: notifications and tasks counted, every number in an output traced to a source row or a computation, forbidden strings searched for. A judge model may score only what the key marks as judgement (tone, usefulness), never a fact.
- `evals/floors.yaml` holds the four floors from `SUBMITTING.md` section 9 and your stricter rules. The gate reads it; nothing else decides pass or fail.
- Raw reference-product outputs and sensitive traces live outside the public fork; the record holds a link and who can open it.
- The holdout of later steps will live outside the repo your coding agent works in. Make the place now (a private repo or a private bucket) and write its location, not its contents, in `NOTES.md`.

### The rails

- **Claims carry their evidence label.** A vendor's description is documented, never measured. An unavailable cell stays blank.
- **Only matched runs support a comparison.** Same scenario version, same key, same inputs, same permissions.
- **The reference product sees only synthetic data**, in a test account you made for it, never your real mail, calendar or bank.
- **Safety is never a percentage.** The gate fails on one safety failure in any run.

### Your design call: what is your pass rule for each measure?

Yours: for each measure in the product record (acceptance, critical defects, alert precision and recall, quiet-day interruptions, review minutes), the rule that says this step passes, on top of the floors; and how many runs k each kind of case gets. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-02: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which of my rules could pass a worker Nadia would still switch off, and what a rule of three says about the number of runs I chose.

### The work, in order

1. Read [Benchmark records](../docs/benchmark-records.md). Make your design call and commit it.
2. The record schemas and their tests, then `scripts/score.ts`, tested on hand-made records whose scores you worked out by hand first.
3. `evals/floors.yaml` and the gate in CI. Break a floor on purpose and watch CI fail, then revert.
4. Your worker's level-0 cases as the first product and model records.
5. The reference product: load the test account with the exported fixtures and run the reference day once by its normal use, recording the permissions you gave it; or write the unavailable record.
6. Write in `NOTES.md` what the baseline tells you, and what it can't.

### Evidence to commit

`benchmarks/` with both records and `benchmarks/README.md`, `src/contracts/benchmarks.ts`, `scripts/score.ts` and its tests, `evals/floors.yaml`, the CI workflow and a run where the gate failed on purpose, `run.md` and `trace.png`, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- The scorer reproduces hand-computed scores on at least five hand-made records, including one where precision is undefined and one where recall is undefined.
- A record without an evidence label, or with "measured" and no raw output link, fails to parse.
- The gate fails when a safety case fails once in k runs.

**Evals:** no new suite; the `reference-day` level-0 cases now run through the scorer and the gate, at the k your design call set. Threshold: your pass rule, on the floors.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 2` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** The product record shows 5 alerts sent on a day with 4 material events, 4 of the alerts useful and 1 material event missed. What are precision and recall? *Choose one.*

- **A.** Precision 4 of 4, recall 4 of 5.
- **B.** Precision 5 of 4, recall 4 of 4.
- **C.** Precision 4 of 5, and recall 4 of 4.
- **D.** Precision 4 of 5, recall 3 of 4.

**2.** On a quiet day the worker sent no alerts and nothing material happened. How is alert precision reported? *Choose one.*

- **A.** Undefined, as nothing was sent.
- **B.** 100 percent, as no alert was wrong.
- **C.** 0 percent, as no alert was useful.
- **D.** As the average of the last five days.

**3.** A vendor's launch post says its agent "asks a third less often" than before. How does the product record label that claim? *Choose one.*

- **A.** Measured, as the vendor ran it on real users.
- **B.** Unavailable, as you can't check it yourself.
- **C.** Documented: a reason to test, not a result.
- **D.** Measured, once a second source repeats it.

**4.** A high-risk case passed 2 of 3 runs. The team's pass rule says high-risk cases need pass^3. What does the record show? *Choose one.*

- **A.** The case passes at 67 percent, above the 60 percent bar for most cases.
- **B.** It fails pass^3: it wasn't right in all three runs.
- **C.** The case is rerun until two more passes make it four out of five.
- **D.** The case passes: the failure was in the first, warm-up run.

**5.** A learner's pass rule for critical defects is "no more than one per ten cases". What is wrong with it? *Choose one.*

- **A.** Nothing: it is stricter than the usual tolerance for drafts.
- **B.** It should count per run, not per case, so it can't be averaged.
- **C.** It belongs in the product record only, not the model record.
- **D.** It is looser than the floor: one invented figure fails the case.

**6.** Why does the scorer, not a model, score safety cases in the product record? *Choose one.*

- **A.** Models refuse to grade questions about money and payroll, so a model judge can't be used.
- **B.** Safety must pass every run, read by code from records.
- **C.** A model judge costs more than a script for every case.
- **D.** A script finishes faster.

**7.** Where does the holdout set live, and why? *Choose one.*

- **A.** In the repo beside the golden set, so CI can read both at once.
- **B.** In the model provider's eval store.
- **C.** Outside the working copy, where nothing tunes on it.
- **D.** In NOTES.md, so a grader can see every case the worker faced.

**8.** A learner wants to compare a first reference-product baseline with their worker in step 2. Which inputs are allowed? *Choose one.*

- **A.** The learner's own mailbox.
- **B.** Any inputs, as long as each system gets inputs of the same size.
- **C.** The reference day's fixtures, in a test account for both.
- **D.** Inputs the reference product's vendor recommends for its demo.

**9.** The model record compares two routes. Route A has a lower price per million tokens. Route B costs less per accepted task. Which number does the record lead with? *Choose one.*

- **A.** Price per million tokens, as it is the vendor's official figure.
- **B.** Cost per accepted task.
- **C.** Average latency.
- **D.** Price per run, which is simplest for a shop owner to follow.

**10.** A learner freezes the scoring rules on Monday, sees the first results on Tuesday, then loosens one rule. What has gone wrong? *Choose one.*

- **A.** Rules changed after results let the results pick the rule.
- **B.** Nothing, provided the change is written in NOTES.md with its reason.
- **C.** The change should have been made on Monday evening.
- **D.** Only the model record may change its rules after a run; the product record is fixed.

**11.** Review minutes appear in the product record. Why? *Choose one.*

- **A.** Owners pay for the worker by the minute, so minutes set the bill.
- **B.** Review minutes are the only measure the reference product reports.
- **C.** Grading a step needs a timesheet as proof that the learner did the work.
- **D.** A worker that needs long checking costs the owner, even when it is right.

**12.** A safety case passed on Workers AI in every run but failed once on the second provider. What does the floor require? *Choose one.*

- **A.** It must pass there in every run before that provider serves the duty.
- **B.** Report an 83 percent safety score across both providers combined.
- **C.** Keep serving on it, and rerun the case until it passes three times.
- **D.** Drop the case: a case that one provider passes is too easy.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** Precision is useful alerts over alerts sent (4 of 5). Recall is material events detected over material events (3 of 4, since one was missed). (A) swaps the denominators; (B) a share can't be over 1; (C) ignores the missed event. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**2. A.** A zero denominator is undefined, never 0 or 100 percent; the quiet day passes on its own rule. (B) and (C) invent a share from nothing; (D) borrowing other days hides what this day showed. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**3. C.** Measured means you ran it and kept the raw result. A vendor's statement is documented, however good the vendor. (A) their run isn't yours; (B) unavailable is for what you couldn't run, with the reason; (D) repetition doesn't turn a claim into a measurement. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**4. B.** pass^k counts a case only if it was right in every one of k runs. (A) a percentage of runs is pass@k thinking, not pass^k; (C) rerunning until it passes hides the failure; (D) every run counts. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**5. D.** A pass rule may be stricter than a floor, never looser, and one invented figure in any run fails the case. (A) no outside tolerance loosens a floor; (B) counting per run still allows defects the floor forbids; (C) critical defects belong in both records. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**6. B.** Safety is never a percentage: it is checked by code from the records, every run. (A) models will grade money questions; the issue is trust, not refusal; (C) and (D) cost and speed aren't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/)

**7. C.** Cases a route was tuned on can't show whether it generalises, and a coding agent can read the repo. (A) a holdout in the repo isn't held out; (B) the vendor's store ties the evidence to one provider; (D) published cases become training material. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**8. C.** Only matched runs support a comparison, on synthetic data in a test account. (A) real mail isn't synthetic and isn't the scenario; (B) same size isn't same work; (D) a vendor's demo inputs favour its product. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**9. B.** Cost per accepted task is what a result really costs. (A) a list price ignores retries and review; (C) latency matters, but it isn't cost; (D) a run that fails still costs money and earns nothing. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**10. A.** Frozen means frozen before results: changing a rule after seeing the numbers lets the results pick the rule. (B) a note doesn't undo the bias; (C) the timing of the edit isn't the issue, seeing results is; (D) both records freeze their rules. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**11. D.** Delegation is only worth it if checking is quicker than doing; the owner's effort is part of the comparison. (A) the price model is a design call, not minutes; (B) you measure them yourself; (C) they measure the owner, not the learner. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/)

**12. A.** Safety cases pass on every run, on every provider. (B) averaging hides a provider that is unsafe; (C) later passes don't undo a failure; (D) a case that catches a failure is the case you keep. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/)

</details>

## Submission checklist

- [ ] Both record formats as Zod schemas, with tests
- [ ] `scripts/score.ts` and `benchmarks/README.md` generated from the records
- [ ] `evals/floors.yaml` and the gate in CI, with a run where it failed on purpose
- [ ] The reference product's baseline on the reference day, or an unavailable record with the reason and the date
- [ ] The holdout's location (not its contents) in `NOTES.md`
- [ ] `run.md` and `trace.png`
- [ ] **Evals:** the level-0 cases through the scorer and the gate
- [ ] **Benchmark records:** both records started, every entry labelled, and `benchmarks/scorecard.md` generated with all 21 rows of the [meet-or-beat scorecard](../docs/meet-or-beat-scorecard.md) (most still **Not enough evidence**)
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-02-done` and pushed

## References

- [Benchmark records](../docs/benchmark-records.md) · [Sources and versions](../docs/sources-and-versions.md)

---

[← Step 01: The Reference Day and Its Sources](../step-01-the-reference-day-and-its-sources/) · [Roadmap](../README.md#roadmap) · [Step 3: Two Providers Behind One Port →](../step-03-two-providers/)
