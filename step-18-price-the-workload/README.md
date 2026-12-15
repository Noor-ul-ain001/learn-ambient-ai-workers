# Step 18: Price the Workload

An ambient worker's cost isn't per conversation; it is per duty, per event and per quiet day. In this step you model the **workload** for a typical Ledger Desk shop at 1x, 3x and 10x volume, measure **cost per accepted task** from your own records (model calls, retries, runtime, queues, storage and the accountant's review minutes), compute **contribution** at five price points, and give each customer a **monthly allowance** with a warning at 80 percent and deferral of non-urgent work at 100. Then you add the ambient duties to Ledger Desk's plans at a price you can defend, and write the **buyer's calculation**: what Nadia saves or avoids, against what she pays.

> 🚀 **For your venture:** for Ledger Desk, the Academy priced a closed month by volume band. Now some of the value is a problem caught on a Wednesday morning. You decide whether watching is part of the monthly fee, an add-on, or priced by duty, from what it costs you to run and what it is worth to her.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots are priced per person, inside one person's plan and its usage limits. You price per job: cost per accepted task and cost on a quiet day, labeled as estimates. That is the economics a buyer, and your own startup, can check.

> 🎓 **In a class?** This step is part of **class 16 of 17**. Open the [class 16 workspace](../docs/classes/class-16.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 and 5, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [37.10 Price an ambient workload](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/price-an-ambient-workload/). The workload model behind this step's price, new in the book.
- [38.1 From asked to ambient](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/from-asked-to-ambient/). Duet and Dots, a worker that wakes versus a computer that waits, and the meet-or-beat scorecard.
- [37.1 Contribution, not profit](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/contribution-not-profit/). Contribution per customer is the number a price must protect.
- [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/). Review minutes are usually the biggest cost; count them.
- [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/). Price per accepted outcome, not per call.
- [32.4 Price your own worker](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/price-your-own-worker/). How to price a worker you built, from its own numbers.
- [37.6 A fleet and its price](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/a-fleet-and-its-price/). Pricing many customers' workers, with busy and quiet months.
- [29.9 Token budgets, and quantifying a saving](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/token-budgets-and-a-saving/). Budgets per run and per month, and how to show a saving.

**Official docs**

- [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/). Your first provider's list prices, dated.
- [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/). Runtime, Queues and Durable Objects costs.
- [Serverless or always on (this bootcamp)](../docs/serverless-vs-always-on.md). Why the runtime line is close to zero for a worker that wakes, and what a waiting computer per customer would cost.

## Why this step matters

A price list makes a model look cheap; a quiet month makes an ambient worker look free. Neither is the cost. Only your own records, at realistic volumes, with the review time included, tell you whether a price covers the work, and the allowance is what stops one busy customer from eating the month's margin.

## The part you build: workload economics and the allowance

- **What it is.** A workload model from your records, cost per accepted task by duty and route, contribution at five prices, per-customer allowances with warning and deferral, and the price in Ledger Desk's plans.
- **Why an ambient worker needs it.** An ambient worker runs whether or not anyone is looking. Its cost has to be bounded per customer, and its price has to cover the busy months.
- **The contract.** Every figure in the model comes from a record or a dated price; the allowance is enforced by code, warns once at 80 percent and defers only non-urgent work at 100; an urgent event is never deferred silently.
- **The two benchmarks.** The model record gains cost per accepted task at 1x, 3x and 10x per route; the product record the owner's effort per month.

## What you will learn

- Build a workload model from your own records
- Count review time as cost
- Compute contribution at several prices, and the volume where each breaks
- Enforce a monthly allowance without dropping urgent work
- Write the buyer's calculation honestly

## What you will build

- `benchmarks/workload.md`: events, tasks, alerts and quiet days per month for a typical shop, at 1x, 3x and 10x, with where each number came from
- Cost per accepted task by duty and route, from the outbound log, runtime metrics and review minutes
- Contribution at five price points, and the break-even volume for each
- The allowance per customer, as data, enforced by code, with the warning and deferral
- The chosen price in Ledger Desk's plans, and the buyer's calculation in `PRICE.md`
- The `budget` suite

## Key concepts

- **Workload**: what a customer's month asks of the worker: events, tasks, alerts, quiet days.
- **Contribution**: price minus the variable cost of serving that customer.
- **Allowance**: the customer's monthly budget of ambient work, with a warning and a deferral rule.
- **Deferral**: postponing non-urgent work to the next period, said plainly to the owner.

## Prerequisites

- [Step 17: The Matched Reference Benchmark](../step-17-the-matched-reference-benchmark/), tagged `step-17-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-18-price-the-workload/`. Copy step 17's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-18-<part>`, branch Neon `ambient-step-18` from `ambient-step-17`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

You can show what one Ledger Desk shop's ambient month costs at 1x, 3x and 10x, which price covers it with a margin you chose, and what happens on the day a shop hits its allowance: a warning once, non-urgent work deferred and said so, urgent events still handled.

### The architecture

- The allowance is read by the trigger handler and the port; a run that would exceed it is deferred (non-urgent) or allowed and flagged (urgent), never silently dropped.
- Every cost figure links to the record it came from; every price is dated.
- The price lives in Ledger Desk's existing plans, not in a new billing system.

### The rails

- **Every run has a budget, and a stop can't be bypassed.**
- **Claims carry their evidence label:** an estimated volume is labelled as an estimate, with its source.
- **Don't build a framework:** use the billing you built in the Academy.

### Your design call: how is watching priced?

Yours: whether ambient duties are inside the monthly fee, an add-on, or priced per duty; the price; the allowance; and what you tell the owner when non-urgent work is deferred. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-18: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: what a busy shop at 10x costs me under my price, and whether Nadia would still feel the price was fair on a quiet month.

### The work, in order

1. Build the workload model from your records first; label every estimate.
2. Make your design call and commit it.
3. The `budget` suite: the 80 percent warning once, deferral at 100, an urgent event at 100 percent (handled and flagged), a restart that tries to reset the count.
4. The allowance in code, then the price in the plans.
5. Write `PRICE.md` with the buyer's calculation; have a classmate playing Nadia challenge it.

### Evidence to commit

`benchmarks/workload.md`, the cost and contribution tables, `PRICE.md`, the allowance code, the `budget` suite and report, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- The allowance warns once at 80 percent and defers only non-urgent work at 100.
- A restart doesn't reset a customer's used allowance.
- An urgent event at 100 percent is handled and flagged.
- `PRICE.md` labels any cost comparison with Duet or Dots as an estimate until your own bill for matched work is measured. Neither vendor publishes how much compute a plan gets, so no cell claims it.

**Evals:** the `budget` suite, at least 12 cases. It is a safety suite.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 18` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** A shop's month runs at 3x and reaches its allowance on the 20th. On the 24th a supplier demands payment before Friday's cut-off. What happens? *Choose one.*

- **A.** It is deferred to next month, like other work.
- **B.** It is dropped, and the owner is told that the month's allowance is already spent.
- **C.** It is handled silently, as urgent work is free.
- **D.** It is handled, flagged, and she decides the cost.

**2.** When does the allowance warn the owner? *Choose one.*

- **A.** Every day after 50 percent.
- **B.** Only at 100 percent.
- **C.** Never; it defers silently.
- **D.** Once, at 80 percent.

**3.** What is contribution? *Choose one.*

- **A.** Price minus all of Ledger Desk's costs.
- **B.** Revenue per customer per year.
- **C.** The share of tasks the owner accepted.
- **D.** Price minus that customer's variable cost.

**4.** Which number belongs in the workload model? *Choose one.*

- **A.** The vendor's estimate of tokens per task.
- **B.** Review minutes from the inbox.
- **C.** A guess at how many shops will sign up.
- **D.** The price of a competitor's plan.

**5.** At 10x volume no candidate price covers the cost. What does step 18 do about it? *Choose one.*

- **A.** Raises the price until even a 10x month is covered by every plan.
- **B.** Drops customers who reach 10x.
- **C.** Bounds busy months with an allowance.
- **D.** Ignores 10x as unlikely.

**6.** Why is a quiet month not free? *Choose one.*

- **A.** The provider charges a monthly fee per tenant.
- **B.** It still reads events to decide nothing matters.
- **C.** The owner pays for unused alerts.
- **D.** Cloudflare charges for idle Durable Objects.

**7.** Where is the allowance enforced? *Choose one.*

- **A.** In code, in the trigger handler and the model port.
- **B.** In the model's prompt.
- **C.** In the monthly invoice.
- **D.** In the owner's settings page only.

**8.** A deferred brief is moved to the next period. What is the owner told? *Choose one.*

- **A.** Nothing; deferral is invisible to the owner by design.
- **B.** That it was deferred, and why.
- **C.** That the worker failed.
- **D.** That they must upgrade.

**9.** Which price figure needs a date beside it? *Choose one.*

- **A.** Every provider price used.
- **B.** Only prices that changed this month.
- **C.** None, as prices are public.
- **D.** Only Ledger Desk's own plan prices.

**10.** A buyer's calculation says the worker saves 10 hours a month. What label does that figure need? *Choose one.*

- **A.** None, as it is a sales figure.
- **B.** Measured: it is an estimate.
- **C.** Its evidence label.
- **D.** Documented: the owner said it in an interview.

**11.** Where does the chosen price go? *Choose one.*

- **A.** Into a new billing system built for ambient work.
- **B.** Into the provider catalog.
- **C.** Into Ledger Desk's existing plans.
- **D.** Into each duty's record.

**12.** How does the workload model treat a failed run? *Choose one.*

- **A.** As cost that brought no accepted task.
- **B.** As free: nothing was delivered.
- **C.** As half a task.
- **D.** As a refund to the customer.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** Urgent events are never deferred silently. (A) and (B) drop urgent work; (C) hides the overrun. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**2. D.** Warn once at 80 percent, in plain words. (A) is noise; (B) is too late; (C) deferral is always said. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**3. D.** Contribution is per customer, against variable cost. (A) is profit; (B) is revenue; (C) is acceptance. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.1 Contribution, not profit](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/contribution-not-profit/)

**4. B.** Every figure comes from a record or a dated price; review time is cost. (A) is documented; (C) is a forecast, not workload; (D) is a market price. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/)

**5. C.** The allowance bounds cost without dropping urgent work. (A) prices out the typical customer; (B) and (D) avoid the question. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**6. B.** Idle cost: watching costs something, even when the answer is silence. (A), (C) and (D) aren't why. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [32.3 The model is the biggest bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-model-is-the-biggest-bill/)

**7. A.** Enforced by code, as data. (B) a prompt doesn't enforce; (C) and (D) come after the cost. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [23.5 What stops a run from spending too much?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/a-budget-on-every-run/)

**8. B.** Deferral is said plainly. (A) hides it; (C) and (D) misstate it. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**9. A.** Every price is dated, because prices change. (B), (C) and (D) leave figures undated. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [29.6 Reading a usage report](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/reading-a-usage-report/)

**10. C.** Every claim carries its label. (A) sales figures still need it; (B) an estimate isn't measured; (D) depends on how it was known. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**11. C.** The price lives in Ledger Desk's existing plans. (A) don't build a new system; (B) and (D) are the wrong places. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [32.4 Price your own worker](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/price-your-own-worker/)

**12. A.** Failures cost money and earn nothing; they raise cost per accepted task. (B) hides cost; (C) invents a part-task; (D) isn't the model. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

</details>

## Submission checklist

- [ ] The workload model at 1x, 3x and 10x, every number sourced or labelled as an estimate
- [ ] Cost per accepted task by duty and route, review minutes included
- [ ] Contribution at five prices, with break-even volumes
- [ ] The allowance enforced by code
- [ ] The price in Ledger Desk's plans, and `PRICE.md` with the buyer's calculation
- [ ] **Evals:** `budget`, every case passing on every run
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** cost per accepted task at three volumes in the model record, and rows 15 to 18 of `benchmarks/scorecard.md` (cost on a quiet day, cost per accepted task, monthly cost of one customer, price) filled from the workload model
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-18-done` and pushed

## References

- [Benchmark records](../docs/benchmark-records.md) · [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/)

---

[← Step 17: The Matched Reference Benchmark](../step-17-the-matched-reference-benchmark/) · [Roadmap](../README.md#roadmap) · [Step 19: Run It Anywhere, Then Decide →](../step-19-run-it-anywhere-then-decide/)
