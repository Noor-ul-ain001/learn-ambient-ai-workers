# Step 17: The Matched Reference Benchmark

Now the comparison a buyer will ask about. In this step you freeze a matched benchmark between your worker and the reference product (Claude Duet, with OpenAI's Dots as the second reference: a row in every table, and where you can't run it, each cell says unavailable and why): first with **identical inputs** (the same exported mail, bank rows, calendar and documents in a test account, the same permissions, the same deadlines), then through each system's **normal integrations**. Outputs are **scored blind** with the names masked, by code where the key allows and by a calibrated judge and a classmate where it doesn't. You record the **owner's effort** on each side, and publish both benchmark records, with every cell labelled measured, documented or unavailable.

> 🚀 **For your venture:** for Ledger Desk, a bakery owner who already pays for a big lab's plan will ask why she should also pay you. The honest answer is a table: where your worker is as good, where it is worse, what each costs her in money and minutes, and what neither can do yet.

> 🏁 **Meet or beat Duet and Dots:** This step fills the meet-or-beat scorecard: matched runs against both products, every row with its evidence, and what they still do better recorded as a coverage gap.

> 🎓 **In a class?** This step is part of **class 15 of 17**. Open the [class 15 workspace](../docs/classes/class-15.md) for the day's plan and the brief. In class: work items 1 and 2. At home: work items 3 and 4, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [39.6 Two honest benchmarks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/two-benchmarks-honestly/). The product and model benchmarks, every result labelled.
- [38.1 From asked to ambient](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/from-asked-to-ambient/). Duet and Dots, a worker that wakes versus a computer that waits, and the meet-or-beat scorecard.
- [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/). The four checks a reviewer applies.
- [24.4 LLM-as-judge: a rubric and a separate model](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/llm-as-judge/). A judge with a rubric and a separate model.
- [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/). Check the judge against your own labels before it scores a comparison.
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/). Report counts and denominators, and say what a small sample can't show.
- [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/). A comparison its author can't bend toward the result they hoped for.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [Benchmark records](../docs/benchmark-records.md) is your reading.

**Official docs**

- [Claude Duet product page](https://claude.com/product/claude-duet). What its maker says it does; a reason to test, never a result.

## Why this step matters

A comparison is only as honest as its weakest cell. If one system got richer inputs, wider permissions or a kinder reviewer, the table says nothing. Freezing the protocol first, masking names and labelling every cell is what makes this a benchmark rather than a pitch.

## The part you build: the matched benchmark

- **What it is.** A frozen protocol, the matched runs, blind scoring and both records published.
- **Why an ambient worker needs it.** The product benchmark is the bar the paper sets for the experience. A founder needs to know where they stand against it, and to say so truthfully.
- **The contract.** The protocol (scenarios, key versions, inputs, permissions, deadlines, scoring and reviewers) is committed before the first run. Every cell is labelled; an unavailable cell is blank with its reason.
- **The two benchmarks.** This step completes the product record for the bootcamp: matched runs on the reference day, its quiet days and the hostile fixtures, with the owner's effort.

## What you will learn

- Freeze a comparison before running it
- Give two systems the same inputs and permissions
- Score blind, and calibrate a judge before trusting it
- Report a coverage gap separately from a wrong answer
- Publish a result that is worse than you hoped

## What you will build

- `benchmarks/product/PROTOCOL.md`, committed before any run
- Matched runs on identical inputs: the reference day, at least five quiet days and the hostile fixtures, each at least three times per system where it can be run
- Runs through normal integrations, recorded separately
- Blind scoring: names masked, code first, then a judge calibrated against your labels, then a classmate on a sample
- The owner's effort on each side (set-up minutes, review minutes, messages)
- Both records published in `benchmarks/README.md`, with a short plain-words summary

## Key concepts

- **Identical inputs**: both systems get the same files, permissions and deadlines; this tests the work.
- **Normal integrations**: each system uses its own connectors as a customer would; this tests the product.
- **Blind scoring**: scoring outputs without knowing which system produced them.
- **Coverage gap**: something one system can't do at all (for example, using a person's own computer, or voice), recorded apart from errors.

## Prerequisites

- [Step 16: Many Models and the League](../step-16-many-models-and-the-league/), tagged `step-16-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-17-the-matched-reference-benchmark/`. Copy step 16's code by the copy rules in `AGENTS.md`, with resources renamed to `ambient-step-17-<part>` and Neon branch `ambient-step-17` from `ambient-step-16`; confirm the typecheck, the tests and `npm run evals` pass before you change anything. Re-read [sources and versions](../docs/sources-and-versions.md) and check the reference product's page again: plans, countries and features change, and your record needs today's date.

### The goal

A grader could re-score your comparison from the records alone and get your table. Where you could run the reference product, the matched cells hold measured results with their runs; where you couldn't, they are blank with a reason a grader would accept, and the rest of the comparison is complete.

### The architecture

- The protocol fixes scenarios, key versions, inputs, permissions, deadlines, k, scoring order and reviewers.
- Raw outputs of the reference product and sensitive traces stay outside the public fork; records link to them and say who can open them.
- The judge scores only what the key marks as judgement, and only after calibration against your labels (record the agreement).

### The rails

- **Claims carry their evidence label.** Never fill a cell from a vendor's description, a classmate's numbers or a guess.
- **The reference product sees only synthetic data,** in your test account.
- **Only matched runs support a comparison.**

### Your design call: what counts as the same work?

Yours: how you make the two systems' inputs and permissions match where their products differ (the reference product may read mail but not a bank CSV, or may need a different file format), and what you record as a coverage gap rather than adapting. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-17: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which of my adaptations helps my own worker more than the reference product, and how a sceptical buyer would spot it.

### The work, in order

1. Make your design call and commit it, then the protocol.
2. Run the identical-inputs comparison, then the normal-integrations runs.
3. Calibrate the judge, then score blind; a classmate scores a sample without knowing which is which.
4. Write the summary: up to three things your worker does as well or better, up to three it does worse, and the coverage gaps, each with its evidence. Where a row's evidence is unavailable or too thin to decide, write **not enough evidence** and say what would settle it: never fill a row to reach three. End it with the **meet-or-beat scorecard** from [Chapter 38, *Ambient AI Workers*](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/from-asked-to-ambient/): one row for each thing Duet or Dots does, with what your worker does and Meets, Beats or Falls short, each with its evidence label. What they still do better goes in as a coverage gap, not hidden.

### Evidence to commit

`PROTOCOL.md` (committed before the runs), the records and `benchmarks/README.md`, the judge's calibration, the classmate's blind sample, the summary, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- The scorer, re-run from a clean clone, reproduces the published table.
- No matched cell is filled without a raw output link, and every unavailable cell has a reason.
- Duet and Dots each have a row in every table, and `benchmarks/scorecard.md` ([the scorecard](../docs/meet-or-beat-scorecard.md)) has a verdict and an evidence label in every row. **Not enough evidence** is an allowed verdict.

**Evals:** no new suite. The matched runs reuse `reference-day`, `alerts`, `untrusted` and the quiet days; the floors apply to your worker's side exactly as before.

## Practice questions

> 📝 **Practice for PCSF-F.** Thirteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 17` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** The product benchmark gives both systems identical inputs. What does that test? *Choose one.*

- **A.** The product: how each system connects to a customer's tools.
- **B.** The price: which system is cheaper per month.
- **C.** The work itself, on the same files and permissions.
- **D.** The brand: which one owners trust more.

**2.** Why score outputs blind? *Choose one.*

- **A.** So the scoring takes less time per case.
- **B.** To remove the scorer's own bias.
- **C.** So the vendor can't see the results.
- **D.** So the owner doesn't have to read every output from both of the systems herself.

**3.** Duet can browse the web; Ledger Desk's worker can't. A case needs a supplier's website. What is recorded? *Choose one.*

- **A.** A failure for Ledger Desk on that case.
- **B.** A coverage gap, apart from errors.
- **C.** A win for Duet, added to its score.
- **D.** Nothing; the case is removed.

**4.** The reference product changes materially after the first comparison. What happens to the comparison? *Choose one.*

- **A.** It is overwritten with the new results.
- **B.** Deleted, as it is out of date.
- **C.** Kept, with no new runs needed.
- **D.** Re-baselined, keeping the original comparison too.

**5.** A learner writes in the README: "Our worker matches Duet" after two unmatched runs. What is wrong? *Choose one.*

- **A.** It isn't backed by matched runs and labels.
- **B.** Nothing, if the runs were on the same day.
- **C.** The claim should name Dots as well.
- **D.** Claims about other products are never allowed.

**6.** In the normal-integrations run, what is the owner's effort? *Choose one.*

- **A.** The number of messages she sends to each system before she gets the result she wants.
- **B.** The price she pays for each system.
- **C.** Her rating of each system's tone.
- **D.** Her minutes of setup and of review.

**7.** The reference product can read mail but not a bank CSV. What is the learner's design call? *Choose one.*

- **A.** How to match inputs, and what is a gap.
- **B.** Whether to drop bank data from the benchmark entirely.
- **C.** Whether to give Ledger Desk's worker less data too.
- **D.** Whether to ask the vendor for a special build.

**8.** Where does a learner record Dots, if they can use it? *Choose one.*

- **A.** As a second reference, labelled the same.
- **B.** In place of Duet: it was introduced first.
- **C.** Nowhere; only one reference is allowed.
- **D.** In the model benchmark, as one more model.

**9.** A buyer asks which system made fewer mistakes. Which evidence answers? *Choose one.*

- **A.** The vendor's published accuracy figure.
- **B.** A testimonial from another shop owner.
- **C.** The number of features each product lists on its own pricing page.
- **D.** Defects counted from blind, matched runs.

**10.** Why does the learner load Sunrise Bakery's synthetic fixtures into a test account before running Duet on the reference day? *Choose one.*

- **A.** So Duet sees the same small data and runs as fast as yours.
- **B.** So Anthropic can't train its models on Ledger Desk's data.
- **C.** So neither system touches a real mailbox, bank or calendar.
- **D.** So Duet's own scoring can mark the day against the key.

**11.** A grader asks why a matched cell says "unavailable". What must be beside it? *Choose one.*

- **A.** An estimate from the product page.
- **B.** A classmate's result.
- **C.** The reason and the date.
- **D.** Nothing; unavailable needs no reason.

**12.** What does the matched benchmark's identical-inputs run hold fixed? *Choose one.*

- **A.** Prompts, so both systems get the same wording.
- **B.** Files, permissions and deadlines.
- **C.** Connectors, so both reach the same apps.
- **D.** The model, so only the product design differs.

**13.** A learner couldn't get access to Dots. How should Dots appear in the matched benchmark? *Choose one.*

- **A.** Left out of every table, with a short note about it in the summary.
- **B.** Filled in from OpenAI's own product page and launch description.
- **C.** A row in every table, with each cell marked unavailable and why.
- **D.** Filled in from a classmate's Dots runs on the same fixtures.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. C.** Identical inputs test the work. (A) is the normal-integrations run; (B) and (D) aren't what this run measures. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**2. B.** Blind scoring removes the builder's bias. (A), (C) and (D) aren't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/)

**3. B.** Something one system can't do at all is a coverage gap. (A) and (C) mix capability into error scores; (D) hides it. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**4. D.** Re-baseline and keep the original. (A) and (B) lose history; (C) the old result no longer describes the product. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**5. A.** A comparative claim needs matched runs and evidence labels. (B) same day isn't matched; (C) adding a product doesn't fix it; (D) matched claims are allowed. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**6. D.** Effort is measured time, as a customer would spend it. (A) message count isn't effort; (B) price is separate; (C) a rating isn't effort. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/)

**7. A.** The step's design call is what counts as the same work. (B) and (C) bias the comparison; (D) isn't the product a customer buys. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**8. A.** Dots is an optional second reference under the same labels. (B) Duet is the reference; (C) a second is allowed; (D) it is a product, not a model. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.1 Reading the Always-On Market). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**9. D.** Measured, matched, blind-scored evidence. (A) documented; (B) anecdote; (C) features aren't mistakes. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.4 LLM-as-judge: a rubric and a separate model](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/llm-as-judge/)

**10. C.** Matched runs use synthetic data only, never a real account. (A) speed isn't what matching holds equal; (B) the data is synthetic either way; (D) your scorer, not the vendor, scores the day. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**11. C.** Unavailable carries its reason and date. (A) is documented, not a result; (B) isn't the learner's run; (D) is wrong. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**12. B.** Identical inputs means the same files, permissions and deadlines. (A) each system is briefed in its own way; (C) connectors belong to the normal-integrations view; (D) each product keeps its own model. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**13. C.** Dots is a required row; a cell you couldn't run says *unavailable* and why. (A) leaving a reference out makes the comparison look better than it is; (B) a vendor's description is not evidence; (D) another person's runs aren't your matched runs. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

</details>

## Submission checklist

- [ ] `PROTOCOL.md` committed before the first run
- [ ] Matched runs on identical inputs, and normal-integration runs, recorded separately
- [ ] Blind scoring with a calibrated judge and a classmate's sample
- [ ] The owner's effort on both sides
- [ ] Both records published, with a plain-words summary that includes where your worker is worse
- [ ] **Evals:** the reused suites passing on your worker's side, on the floors
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** the product record complete for the bootcamp; every cell labelled
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-17-done` and pushed

## References

- [Benchmark records](../docs/benchmark-records.md) · [Sources and versions](../docs/sources-and-versions.md#the-reference-product-claude-duet)

---

[← Step 16: Many Models and the League](../step-16-many-models-and-the-league/) · [Roadmap](../README.md#roadmap) · [Step 18: Price the Workload →](../step-18-price-the-workload/)
