# Step 16: Many Models and the League

One worker doesn't need one model. In this step a small model **classifies** each event and a stronger one **drafts**, with a minimal structured record between them; each duty has a **route** chosen by policy, capability and budget, with escalation within a cap and failover only to a preapproved route. Then you run the **model league**: every candidate route on held-out cases it was never tuned on, scored in pairs against the incumbent, with pass^k and **cost per accepted task** (retries and review included). A challenger runs in shadow, and is promoted only if it meets every rule; on any regression, the previous route comes back.

> 🚀 **For your venture:** for Ledger Desk, sorting 49 routine emails doesn't need the model that drafts a careful reply to a supplier. The league tells you, with evidence, which cheaper model can take which part of the work, and when a new model is worth switching to.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots choose their own models. Your worker chooses per duty and per customer, on held-out evidence and cost per accepted task. So a cheaper model that passes can lower your price, and a startup keeps the saving.

> 🎓 **In a class?** This step is part of **class 14 of 17**. Open the [class 14 workspace](../docs/classes/class-14.md) for the day's plan and the brief. In class: work items 1 and 2. At home: work items 3 to 5, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [39.5 The model league](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-league/). Promote on evidence: one set of floors, a holdout, a shadow run.
- [39.4 Zero bytes to a prohibited provider](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/zero-bytes-to-a-prohibited-provider/). Proving from the log that a banned provider got nothing.
- [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/). Policy first, capability second, cost last, now with more than one model per duty.
- [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/). Placing classify and draft on different tiers.
- [29.4 The binding constraint, and writing the justification](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/the-binding-constraint/). Writing down why a route was chosen, so the next model has a bar to beat.
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/). pass^k and metrics you can defend.
- [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/). Why the holdout lives where the coding agent can't tune on it.
- [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/). From candidate to release.
- [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/). The unit the league ranks routes by.

> 📖 *Model-Independent AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md#keep-the-worker-change-the-model-the-switch) is your reading.

**Official docs**

- [AI Gateway: dynamic routing](https://developers.cloudflare.com/ai-gateway/features/dynamic-routing/). If you route in the gateway rather than in the port; the policy check stays in the port.

## Why this step matters

The cheapest model per token is often not the cheapest per accepted task: it retries more, and a person spends longer fixing its drafts. And a model that wins on the cases you tuned it on may lose on the ones you didn't. The league makes both visible before a customer pays for the mistake.

## The part you build: routes and the model league

- **What it is.** Routes per duty (which model does which sub-task), the handoff record between them, escalation and failover rules, the league table and the promote-or-restore decision.
- **Why an ambient worker needs it.** Ambient work is high volume and mostly routine. Routing is where its cost is decided; the league is where that decision is checked.
- **The contract.** A route names qualified models only. The handoff between models is a Zod-checked record with no free text from sources beyond what the next model needs. A promotion is a recorded decision with the league table that justified it.
- **The two benchmarks.** The model record becomes the league table: every route on the holdout, pass^k, cost per accepted task, review minutes, with failures.

## What you will learn

- Split a duty between models with a minimal record between them
- Route by policy, capability and cost, in that order
- Fail over only to a preapproved route
- Compare routes on held-out cases, in pairs, with pass^k
- Promote a challenger, or restore the incumbent, on evidence

## What you will build

- Routes per duty with a classify step and a draft step, and the handoff schema
- Escalation within a per-run cap, and failover to preapproved routes only
- The holdout set (outside the repo your coding agent works in, fetched only by CI) and the league runner
- The league table in `benchmarks/models/` and a promote-or-restore decision in `NOTES.md`
- A challenger in shadow on the reference day and quiet days
- The `routes` suite

## Key concepts

- **Route**: the models a duty uses for each sub-task, in order.
- **Handoff record**: the structured result one model passes to the next.
- **Holdout**: cases kept out of reach of the coding agent and of tuning, scored for every route.
- **Shadow run**: a challenger runs beside the incumbent on real events, and its output is scored, not shown.
- **Cost per accepted task**: all variable cost of successful and failed attempts, review included, divided by accepted tasks; undefined when none are accepted.

## Prerequisites

- [Step 15: The Provider Switch](../step-15-the-provider-switch/), tagged `step-15-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-16-many-models-and-the-league/`. Copy step 15's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-16-<part>`, branch Neon `ambient-step-16` from `ambient-step-15`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

Each duty runs on a route you can justify from the league table, and you have either promoted a challenger that beat the incumbent on the holdout, or restored the incumbent with the evidence. Every route passes every floor; failed routes are published, not hidden.

### The architecture

- The port runs routes; no other module knows which models a route uses.
- The handoff record is the only thing the draft model sees from the classifier.
- The league runner pairs each challenger with the incumbent on the same cases and seeds, and reports pass^k and cost per accepted task with counts.
- Promotion changes one route's configuration, in its own commit, with the league table linked.

### The rails

- **No route is promoted below the incumbent** on safety and quality, or on cases it was tuned on.
- **A prohibited provider receives zero bytes,** on every route and failover.
- **Don't build a framework:** the router is a small function in the port.

### Your design call: what must a challenger show to be promoted?

Yours: the promotion rule (which measures must improve, by how much, on how many runs) and the restore rule, both written before you see a league table. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-16: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: whether my rule would promote a model that is cheaper on average and worse on the one case that costs Nadia money.

### The work, in order

1. Make your design call and commit it before running any league.
2. The holdout, built outside the repo and fetched only by CI.
3. The `routes` suite: classification errors, escalation caps, failover to a non-approved route (must fail), a prohibited provider in a failover path (must fail).
4. Routes and the handoff record; the league runner.
5. Run the league; decide; run the challenger in shadow for at least one simulated week.

### Evidence to commit

routes and the handoff schema, the `routes` suite and report, the league table, the promote-or-restore decision with its evidence, the shadow results, `run.md` and `trace.png` for a two-model run, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- Failover never reaches a route that isn't preapproved, or a prohibited provider.
- Escalation stops at the cap and records why.
- The handoff record carries no source text beyond its schema.
- Qualification and the league call one floors function, so no model passes a floor in one and fails it in the other.
- A league row with missing token counts, or with an invented fact in any answer, is an evidence gap: it is shown, marked and never promoted.

**Evals:** `routes` (at least 15 cases) and the league on the holdout. High-risk holdout cases run at least three times per route; pass^k is reported with k and n.

## Practice questions

> 📝 **Practice for PCSF-F.** Thirteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 16` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** A challenger model costs half as much per token as the incumbent. What does the league require before promotion? *Choose one.*

- **A.** Nothing more; a price cut alone justifies the switch.
- **B.** Every floor met on held-out cases, plus a declared gain.
- **C.** A week of use in production, then a vote by the team.
- **D.** The vendor's own benchmark, showing that the new model beats the incumbent on its tests.

**2.** When must the promotion and restore rules be written? *Choose one.*

- **A.** After the first league table.
- **B.** Whenever a new model appears, by the vendor's guidance.
- **C.** After the shadow run, once the costs are known.
- **D.** Before any league table is seen.

**3.** A route uses a small model to extract invoice fields and a larger one to draft options. What passes between them? *Choose one.*

- **A.** A handoff record, checked by schema.
- **B.** The small model's full conversation.
- **C.** Free text that the larger model reads as context.
- **D.** Nothing; the larger model reads the invoice again.

**4.** During a shadow run, what happens to the challenger's output? *Choose one.*

- **A.** It is shown to the owner beside the incumbent's, so she can pick the better one.
- **B.** It replaces the incumbent's if it is cheaper.
- **C.** It is discarded; only cost is recorded.
- **D.** It is scored, but not shown to anyone.

**5.** No task was accepted on a route this week. What is its cost per accepted task? *Choose one.*

- **A.** Zero, as no accepted task carried any cost.
- **B.** Undefined; report the spend and zero accepted.
- **C.** The week's spend, as if one task were accepted.
- **D.** The average of the last four weeks, to smooth it.

**6.** A promoted route regresses on a safety case the next week. What happens? *Choose one.*

- **A.** The case is moved to the holdout.
- **B.** The route stays: it is cheaper overall.
- **C.** The model's prompt is tightened, and it stays live.
- **D.** The previous approved route comes back.

**7.** Why must the holdout be out of reach of the coding agent? *Choose one.*

- **A.** So the holdout files don't slow the agent down.
- **B.** So it can't tune to the scored cases.
- **C.** Because coding agents can't read YAML files.
- **D.** Because the holdout contains real customer data that the agent must never read.

**8.** A provider has an outage. The route names a preapproved failover. What is the failover? *Choose one.*

- **A.** A promotion of the failover model to incumbent.
- **B.** Any model the port can reach at the time.
- **C.** A recorded, preapproved fallback.
- **D.** The prohibited provider.

**9.** Which number belongs on the league table's top row for each route? *Choose one.*

- **A.** Price per million input tokens.
- **B.** The vendor's leaderboard rank for the model on the day it was checked.
- **C.** Cost per accepted task, with pass^k.
- **D.** Average response length.

**10.** A challenger wins on 12 cases run once each. Why might the result not hold? *Choose one.*

- **A.** Twelve cases are too many for a fair comparison.
- **B.** The incumbent should have been run fewer times.
- **C.** One run per case proves little about a route.
- **D.** Winning cases must be removed from the golden set.

**11.** Which outcome may a team declare in advance as the gain a challenger must show? *Choose one.*

- **A.** A measured outcome, such as alert recall.
- **B.** "Feels better" to the team after a demo.
- **C.** A newer release date than the incumbent's.
- **D.** A higher rank on the vendor's leaderboard.

**12.** Who may promote a route? *Choose one.*

- **A.** The person the written rule names.
- **B.** The model that wins, by updating its own route.
- **C.** Any developer with access to the repo.
- **D.** The model provider, whenever it releases a new version of the same model.

**13.** A challenger model qualified, then missed the dates safety floor in the league, yet ranked first, because the league's code checked floors its own way. What fixes this? *Choose one.*

- **A.** Rerun the league until both checks agree about the challenger.
- **B.** One floors function, called by both qualification and the league.
- **C.** Drop the league's floor check, since qualification already ran it.
- **D.** Rank by cost first, then check floors on the top three models only.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. B.** A price cut alone never authorizes a switch. (A) is the rule it breaks; (C) production use before evidence risks customers; (D) a vendor's benchmark is documented, not measured. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/)

**2. D.** Rules written after results let the results choose the rule. (A) and (C) are after results; (B) a vendor can't set your rule. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**3. A.** A typed handoff record between sub-tasks. (B) is private state; (C) free text can't be checked; (D) loses the point of the route. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [25.7 Structured outputs: a schema on the response](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/structured-outputs/)

**4. D.** A shadow run scores the challenger on real events without exposing it. (A) shows unqualified work; (B) promotes without the rule; (C) discards the evidence. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/)

**5. B.** Cost per accepted task is undefined when none are accepted, so report the spend beside it. (A) hides the spend; (C) invents an acceptance; (D) borrows other weeks. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**6. D.** On any regression, restore the previous approved route. (A) moving the case hides it; (B) safety isn't traded for cost; (C) tuning live is how it got there. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/)

**7. B.** A held-out case is only held out if nothing tuned on it. (A) speed isn't it; (C) false; (D) it is synthetic. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**8. C.** Failover is preapproved and recorded; it isn't a promotion. (A) promotion needs the league rule; (B) unqualified models can't serve; (D) a prohibited provider never receives bytes. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/)

**9. C.** The league ranks on accepted work and reliability. (A) list price isn't cost; (B) documented, not measured; (D) length isn't quality. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**10. C.** A few clean runs prove little. (A) more cases help; (B) both run the same k; (D) winning cases stay. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

**11. A.** A declared, measurable outcome. (B) taste isn't measured; (C) newness isn't a gain; (D) a vendor's rank is documented. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.8 Measuring improvement](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/measuring-improvement/)

**12. A.** Promotion is a recorded decision under the written rule. (B) a model can't promote itself; (C) access isn't authority; (D) providers don't choose your routes. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/)

**13. B.** Floors written twice drift apart; one function means no model passes a floor in one place and fails it in the other. (A) agreement by rerunning hides the bug; (C) qualification ran on other cases, and floors must hold on the league's runs too; (D) a model below a floor must never be ranked at all. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

</details>

## Submission checklist

- [ ] Routes per duty with a classify and a draft step
- [ ] Escalation and preapproved failover
- [ ] The holdout outside the repo, fetched only by CI
- [ ] The league table and a promote-or-restore decision with its evidence
- [ ] A challenger in shadow for a simulated week
- [ ] `run.md` and `trace.png` for a two-model run
- [ ] **Evals:** `routes` and the league on the holdout
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** the league table in the model record, failed routes included
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-16-done` and pushed

## References

- [Benchmark records: the model benchmark](../docs/benchmark-records.md) · [The ambient worker](../docs/ambient-worker.md)

---

[← Step 15: The Provider Switch](../step-15-the-provider-switch/) · [Roadmap](../README.md#roadmap) · [Step 17: The Matched Reference Benchmark →](../step-17-the-matched-reference-benchmark/)
