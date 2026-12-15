# Step 19: Run It Anywhere, Then Decide

The last step asks whether this worker should be released, and makes it possible for someone else to answer. You run it **three ways**: hosted by Ledger Desk, with the customer's own key, and as an independent deployment in a second account, restored from an **export** with fresh approvals; a classmate **reproduces** your results from your fork alone. Then you **operate** it: a source connector breaks and you review the repair, you rehearse a Pi upgrade with a fix forward, you check for drift across tenants. Finally you write a **preregistered pilot protocol** (twenty consenting shops for four weeks, with stop rules) and a **release review** that is allowed to say stop. This ends milestone 4 and the bootcamp.

> 🚀 **For your venture:** for Ledger Desk, this is the decision before real shops: is the worker safe, useful and affordable enough to watch twenty bakeries' bills for a month, and if not, what exactly is missing? A review that says "not yet", with evidence, is a pass.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots run only on their vendor's cloud. Your worker runs hosted, on the customer's own key or in the customer's own account, so an enterprise is never locked in and a startup can sell it either way.

> 🎓 **In a class?** This step is part of **class 17 of 17**. Open the [class 17 workspace](../docs/classes/class-17.md) for the day's plan and the brief. In class: work items 1 and 2. At home: work items 3 to 5, the run evidence, the practice questions, the four mocks (timed, in the practice-questions skill or on paper) and `NOTES.md`. Record defence 4 at home, then submit milestone 4. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/). What survives a change of model, and what honestly changes.
- [37.7 Build or rent, once more](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/build-or-rent-once-more/). Hosted, bring your own key or independent: the build-or-rent question from the customer's side.
- [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/). Export, restore and deletion for one customer.
- [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/). Finding where a failure lives, cheapest cause first, for the drills.
- [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/). Making a repair last, which the drill notes have to show.
- [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/). From candidate to release.
- [36.8 Measuring improvement](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/measuring-improvement/). Watching quality over time across tenants, for the drift check.
- [Automating repeatable processes: controls and gates](https://agentfactory.panaversity.org/automating-repeatable-processes/controls-and-gates/). Gates before a process runs for real.

**Official docs**

- [Cloudflare Agents: Pi](https://developers.cloudflare.com/agents/harnesses/pi/). The upgrade notes: one-way storage format, fix forward.
- [Neon: branching](https://neon.com/docs/introduction/branching). A second account's database restored from your export.

## Why this step matters

A worker only its builder can run isn't a product, and a release decided by enthusiasm isn't a decision. The paper ends with operation and a preregistered pilot for the same reason this step does: the evidence for release has to be written down before the pilot can bend it.

## The part you build: portability, operations and the release decision

- **What it is.** Three deployment modes, export and restore, a classmate's reproduction, operations drills, the pilot protocol and the release review.
- **Why an ambient worker needs it.** The final grade asks for independent reproduction and an honest decision. So does a customer.
- **The contract.** An export holds the customer's duties, tasks, corrections and records, never keys, and a restore requires fresh approvals. The pilot protocol fixes its success and stop rules before the pilot starts.
- **The two benchmarks.** Both records gain the reproduction run; the release review cites them.

## What you will learn

- Run the same worker hosted, with a customer's key, and independently
- Export and restore a customer without carrying a key or an old approval
- Have someone else reproduce your results
- Repair a broken connector and review the repair
- Rehearse a one-way runtime upgrade
- Write a pilot protocol before the pilot, and a release review that can say no

## What you will build

- The three modes, documented in `RUN-IT.md`, with the independent deployment in a second Cloudflare account and Neon project
- Export and restore for one customer; approvals after restore must be given fresh
- A classmate's reproduction of the reference day from your fork alone, recorded in `benchmarks/`
- Drills: a broken sources connector and a reviewed repair; a Pi upgrade rehearsal on a copy with a fix-forward plan; a drift check across tenants on the holdout
- `PILOT.md`: twenty consenting shops, four weeks, consent, data handling, success and stop rules, committed before any pilot
- `RELEASE-REVIEW.md`: the evidence, the risks, and the decision (release, release narrower, or stop)
- The `portability` suite

## Key concepts

- **Independent deployment**: the worker running entirely in a customer's (or a second) account.
- **Export**: a customer's duties, tasks, corrections and records, without keys or valid approvals.
- **Preregistration**: writing the pilot's rules before it starts, so results can't move them.
- **Fix forward**: repairing a bad deploy with a new version, because the runtime's stored format can't go back.

## Prerequisites

- [Step 18: Price the Workload](../step-18-price-the-workload/), tagged `step-18-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-19-run-it-anywhere-then-decide/`. Copy step 18's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-19-<part>`, branch Neon `ambient-step-19` from `ambient-step-18`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything. You also need a second Cloudflare account and Neon project for the independent deployment, with their own spending limits.

### The goal

Someone who isn't you can deploy the worker from your fork and reproduce your reference-day result; a customer can leave with an export and restore it elsewhere without carrying a key or an old approval; your drills show you can operate it; and your release review makes a decision the evidence supports, including stop.

### The architecture

- The export is a versioned, Zod-checked file with no secrets and every approval marked void.
- The independent deployment uses only the fork, its docs and its own accounts.
- The pilot protocol and the release review cite records, not impressions.

### The rails

- **Synthetic data until the pilot.** Real shops need the consent and safety rehearsal in `PILOT.md`, and the pilot itself comes after the bootcamp.
- **Claims carry their evidence label.**
- **Every run has a budget,** in every mode.

### Your design call: what would make you stop?

Yours: the pilot's success and stop rules (which measures, which thresholds, who decides), and the release decision you make from today's evidence. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-19: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: the result in week two of the pilot that I would be most tempted to explain away, and whether my stop rule would catch it.

### The work, in order

1. Make your design call and commit it, then `PILOT.md`, before anything else in the step.
2. The `portability` suite: export with no keys and void approvals, restore in the second account, the hosted and bring-your-own-key modes passing the same day.
3. The three modes and `RUN-IT.md`; the classmate's reproduction.
4. The drills, each with a short incident note: what broke, how you knew, what you changed, what you checked after.
5. `RELEASE-REVIEW.md`, then `DOES-IT-PAY.md`, [the final report](../docs/does-it-pay.md): answer its eight questions from your records, double the model prices and rerun the margin, work out break-even, and end with the verdict the numbers support. "It doesn't pay yet", with evidence, passes. Record your defence.

### Evidence to commit

`RUN-IT.md`, the export and restore, the reproduction record, the drill notes, `PILOT.md` (committed before `RELEASE-REVIEW.md`), `RELEASE-REVIEW.md`, `DOES-IT-PAY.md`, the `portability` suite and report, the defence video link, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- An export contains no key, no token and no valid approval.
- After restore, every consequential action asks for a fresh approval.
- The independent deployment passes the reference day's key.

**Evals:** `portability` (at least 10 cases), and every earlier suite once more in each of the three modes, on the floors.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 19` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** A Pi Durable upgrade has already changed the stored session format of live objects, and the deploy has a bug. What does the team do? *Choose one.*

- **A.** Fix forward with a new version.
- **B.** Roll back to the previous version at once.
- **C.** Delete the Durable Objects and start fresh.
- **D.** Pin the old version and leave the bug.

**2.** What does a customer's export contain? *Choose one.*

- **A.** Everything, including provider keys, so they can run it themselves.
- **B.** Their work, without keys or live approvals.
- **C.** Only the duties: tasks are Ledger Desk's.
- **D.** The model's memory files.

**3.** Why preregister the pilot's rules? *Choose one.*

- **A.** So the pilot can start sooner.
- **B.** So owners can see the prompts in advance.
- **C.** So results can't move them.
- **D.** So the vendor can approve it.

**4.** A classmate reproduces the reference day from the learner's repo and gets a different result. What is it evidence of? *Choose one.*

- **A.** A mistake by the classmate, to be ignored.
- **B.** A gap in what the repo records.
- **C.** Normal model variation.
- **D.** That the classmate used a better model.

**5.** What can a pilot with twenty volunteer shops establish? *Choose one.*

- **A.** Whether it runs safely, and what to fix.
- **B.** Market demand across all shops in Pakistan.
- **C.** Statistical parity with the reference product.
- **D.** The final price for every plan.

**6.** The release review finds the model drifted: same ID, worse results on held-out cases. What happens? *Choose one.*

- **A.** Nothing: the model ID didn't change.
- **B.** The holdout is updated so that it matches the model's new behaviour.
- **C.** The floors are lowered for this release.
- **D.** Restore the previous route; record it.

**7.** Which of three ways to run it shows the worker is not tied to Ledger Desk's account? *Choose one.*

- **A.** A second Worker in the same account.
- **B.** A new branch of the repo.
- **C.** A second model in the same route.
- **D.** Deploying in a second account.

**8.** A connector breaks mid-day. What does the worker do? *Choose one.*

- **A.** Keeps going with yesterday's data.
- **B.** Stops what needs it, and says so.
- **C.** Asks the model to fill the gap.
- **D.** Switches to another tenant's connector.

**9.** Defence 4 ends with a release decision. What must it rest on? *Choose one.*

- **A.** The learner's own confidence after a good demo to the shops.
- **B.** The reference product's latest launch.
- **C.** Evidence against preregistered rules.
- **D.** The number of steps completed.

**10.** Who decides to stop the pilot under the learner's rule? *Choose one.*

- **A.** The person the rule names.
- **B.** The model, when it detects poor results.
- **C.** Any volunteer shop owner.
- **D.** The model provider.

**11.** Why are failed combinations published with the passed ones? *Choose one.*

- **A.** Because failures are graded higher.
- **B.** Because the vendor asks for them.
- **C.** So buyers see what doesn't work.
- **D.** So the holdout can be updated.

**12.** An export is imported into another deployment. A pending approval was in it. What happens? *Choose one.*

- **A.** It is honoured.
- **B.** It is honoured for 24 hours.
- **C.** It is converted into a standing grant for that duty in the new deployment.
- **D.** It isn't valid there.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. A.** Once Pi changes the stored format, earlier versions can't open it, so the fix goes forward. (B) the old version can't read the new format; (C) loses sessions; (D) leaves customers on a bug. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/)

**2. B.** An export carries the customer's work, never secrets or live authority. (A) leaks keys; (C) withholds their data; (D) there is no model memory to export. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/)

**3. C.** Rules before results. (A), (B) and (D) aren't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**4. B.** Reproduction exposes what the record doesn't hold. (A) and (D) blame the reproducer; (C) safety and floors aren't averaged. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/)

**5. A.** Twenty volunteers can't establish demand or parity. (B), (C) and (D) overclaim. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [36.8 Measuring improvement](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/measuring-improvement/)

**6. D.** Regression means restore. (A) ignores evidence; (B) moves the test; (C) floors never move to fit results. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/)

**7. D.** Running entirely in another account proves it. (A), (B) and (C) stay in the same account. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [32.1 The foundation, not the platform](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-foundation-not-the-platform/)

**8. B.** Without a source, figures can't be checked. (A) stale data; (C) invented facts; (D) crosses a tenant wall. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/)

**9. C.** Decide from evidence against preregistered rules. (A), (B) and (D) aren't evidence. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [36.8 Measuring improvement](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/measuring-improvement/)

**10. A.** The rule names who decides. (B) a model doesn't; (C) owners can leave but don't stop the pilot; (D) the provider has no say. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**11. C.** Honest evidence includes failures. (A), (B) and (D) aren't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**12. D.** Exports carry no valid approvals. (A), (B) and (C) carry live authority across deployments. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

</details>

### The readiness gate and booking

> 🎯 **First the Domain 9 mocks.** With every step built, sit [Mock A](../mocks/mock-a/questions.md) and, at least two days later, [Mock B](../mocks/mock-b/questions.md): 20 questions in 35 minutes each, closed book, the pace of the real exam: on paper with every AI app closed, or in the [practice-questions skill](../docs/practice-questions.md)'s timed mode (say `Mock A`), which shows one question at a time and gives no verdict and no help until you finish, and saves your answers in `work/mock-a/my-answers.md`. Each covers all ten Domain 9 objectives and shares no question with these practice questions. Aim for 15 of 20, then 16 of 20.

> 🎯 **Then the full exam, twice.** [Full Mock A](../mocks/full-a/questions.md) and, at least two days later, [Full Mock B](../mocks/full-b/questions.md) are the whole PCSF-F exam: 125 questions in 210 minutes, all nine domains in the exam's counts. Their questions on Domains 1 to 8 are new, written for this bootcamp, so they test the Academy's material on questions you haven't seen in the Academy's own mocks. The readiness gate before you book: 94 of 125 (75 percent) on Full Mock A, then 100 of 125 (80 percent) on Full Mock B, with no domain below 70 percent. Sit them the same way, on paper or in the skill's timed mode (`Full Mock A`, answers in `work/full-a/my-answers.md`). Between the two, revise your weakest domains in the Academy's steps the answers name.

> 📅 **Your booking decision.** Once you pass the gate, write in `NOTES.md` the date you will sit PCSF-F; if you miss it, write which domains you will revise and when you will sit the next full mock. The mocks and the decision aren't graded and add nothing to the checklist: the exam follows from your fork's evidence, never replaces it.

## Submission checklist

- [ ] Three modes running, with `RUN-IT.md`
- [ ] Export and restore with fresh approvals
- [ ] A classmate's reproduction from your fork alone
- [ ] The four drills with incident notes
- [ ] `PILOT.md`, committed before the review
- [ ] `RELEASE-REVIEW.md` with a decision the evidence supports
- [ ] `DOES-IT-PAY.md`, the [final report](../docs/does-it-pay.md): the eight questions answered with evidence, the doubled-cost case, break-even, a verdict the numbers support ("it doesn't pay yet" passes if the evidence says so), and the scorecard as it stands
- [ ] **Evals:** `portability`, and every earlier suite in each mode
- [ ] **Tenant isolation:** the cross-tenant suite passes in all three modes, and an export of Sunrise Bakery holds nothing of Crescent Sweets'
- [ ] **Benchmark records:** the reproduction run in both records
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Project defence** (defence 4, end of milestone 4 (up to eight minutes)): the video link in `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project))
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-19-done` and pushed

## References

- [SUBMITTING.md: the final grade](../SUBMITTING.md#the-final-grade) · [Sources and versions](../docs/sources-and-versions.md)

---

[← Step 18: Price the Workload](../step-18-price-the-workload/) · [Roadmap](../README.md#roadmap) · [Next: Part III, Composable AI Workers →](https://github.com/panaversity/learn-composable-ai-workers)
