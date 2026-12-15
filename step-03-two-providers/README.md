# Step 03: Two Providers Behind One Port

The model will change; the worker shouldn't. In this step you build the **model port**: the one module in `src/models/` that talks to a model, with Workers AI as your first provider and one independent provider through AI Gateway as your second. You pin exact model IDs in a **provider catalog**, and you **qualify** each model for each duty before it is allowed to run it: does it call Ledger Desk's tools with the right arguments, return a structured result that parses, and copy amounts and dates without changing them? A model that fails qualification for a duty never runs that duty, whatever it costs.

> 🚀 **For your venture:** for Ledger Desk, the categorizing worker you built in the Academy may already route cheap work to a cheap model. Now every duty gets the same treatment, with evidence: Nadia's morning brief might run on a small model, but the bills duty only runs on a model that has shown it copies 84,000 as 84,000.

> 🏁 **Meet or beat Duet and Dots:** Duet runs only Claude, and Dots runs only OpenAI's models. Your worker has two independent providers from the first week, so the company, not a vendor, chooses its model. Neither product gives a company that choice.

> 🎓 **In a class?** This step is part of **class 2 of 17**, with step 2. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work items 4 to 6, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [39.2 The model port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-port/). One port for every model call: policy, capability, then cost.
- [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/). Routing by policy, capability and cost, in that order.
- [32.3 The model is the biggest bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-model-is-the-biggest-bill/). Why the model line decides the margin, and so why each duty's model has to be chosen on evidence.
- [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/). How to place candidate models on quality, latency and cost before you qualify them.
- [25.7 Structured outputs: a schema on the response](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/structured-outputs/). A schema on the response.
- [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/). The port returns only results that have passed their schema.
- [31.1 A smarter model is not a better worker](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/a-smarter-model-is-not-a-better-worker/). Why a stronger model doesn't make a better worker on its own, and what does.

> 📖 *Model-Independent AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md#keep-the-worker-change-the-model-the-switch) is your reading.

**Official docs**

- [Workers AI models](https://developers.cloudflare.com/workers-ai/models/). The model IDs and which support function calling.
- [Pi AI models](https://developers.cloudflare.com/agents/models/pi-ai/). How Pi reaches models on Workers AI and, through AI Gateway, other providers; the gateway holds the credential.
- [AI Gateway](https://developers.cloudflare.com/ai-gateway/). Logs, limits and the credential for your second provider.
- [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/). Prices per million tokens, dated in your catalog.

## Why this step matters

If model calls are spread across the code, changing the model means changing the product. If they all pass through one small port, changing the model is a configuration change you can test. Qualification is the other half: models differ most in the boring places (a date reformatted, a tool argument dropped, a number rounded), and those are exactly the places a bookkeeping worker can't afford.

## The part you build: the model port

- **What it is.** `src/models/`: a provider catalog (provider, model ID, version or date, prices, capabilities, the date checked), one adapter per provider, a qualification record per model per duty, and an outbound request log.
- **Why an ambient worker needs it.** Ambient work runs often and unattended. The model behind each duty has to be chosen on evidence, logged on every call, and replaceable without touching the duty.
- **The contract.** The rest of the worker calls the port with a duty, a tenant and a request; the port returns a result that has passed its Zod schema, or a typed refusal. The port records provider, model ID, tokens, latency, cost and the request ID for every call.
- **The two benchmarks.** The model record gets its first real rows: each candidate model on the `qualification` suite, with cost per accepted case.

## What you will learn

- Keep every model call behind one module, and prove it with a check
- Pin model IDs and date every price
- Qualify a model per duty on tool arguments, structured output, amounts and dates
- Log every outbound model request with its tenant and cost
- Reach a second provider through AI Gateway without putting its key in your code

## What you will build

- `src/models/`: the port, the catalog, a Workers AI adapter and an AI Gateway adapter for your second provider
- The outbound request log in Neon (tenant, duty, provider, model ID, request ID, tokens, cost, time), written by the port alone
- The `qualification` suite and a qualification record per candidate model per duty
- Every duty's run reaching its model only through the port, on either provider by configuration

## Key concepts

- **Model port**: the only code that talks to a model.
- **Provider catalog**: the dated list of providers and exact model IDs you may use, with prices and capabilities.
- **Qualification**: evidence that a model does a duty's mechanical parts correctly, before it is allowed to run that duty.
- **Outbound request log**: a record of every request that left for a model provider, with what was sent where; it is how you prove a prohibited provider got nothing (step 15).
- **Cost per accepted case**: all variable cost of the runs, failed ones included, divided by the cases that passed.

## Prerequisites

- [Step 02: Two Benchmark Records](../step-02-two-benchmark-records/), tagged `step-02-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-03-two-providers/`. Copy step 2's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-03-<part>`, branch Neon `ambient-step-03` from `ambient-step-02`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

Every model call in the worker goes through `src/models/`, the architecture check proves it, and each duty runs on either provider by changing configuration only. For every candidate model you can show which duties it qualified for, on which cases, at what cost.

### The architecture

- `src/models/catalog.ts` (Zod-checked): provider, model ID, version or release date, input and output price per million tokens, the capabilities the docs claim, and the date you checked; claims labelled documented.
- One adapter per provider behind one interface. The second provider is reached through AI Gateway, which holds its credential; no provider key is in the Worker's code or `cloudflare.config.ts`.
- `src/models/qualify.ts` runs the `qualification` suite for a model and a duty and writes a qualification record; the route for a duty may only name a model with a passing record.
- The outbound request log is written by the port before the request leaves and completed when it returns, so a crash leaves a trace.
- `scripts/check-architecture.sh` fails on any import of a model client, the `AI` binding or a provider SDK outside `src/models/`.

### The rails

- **Only the model port talks to a model.** Never change the rule and the code it governs in the same change.
- **The model proposes; code checks.** Qualification checks amounts and dates by code, not by asking a model.
- **Every run has a budget,** now per provider as well.
- **Spending limits before the first call** on both providers.

### Your design call: what must a model show before it may run a duty?

Yours: the qualification rule per duty (which cases, how many runs, what counts as a pass), and which duties a model that fails one mechanical case may still run. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-03: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which mechanical failure would be invisible to Nadia until it cost her money, and whether my rule would catch it.

### The work, in order

1. Make your design call and commit it.
2. The catalog, with every fact checked against the live docs and dated. Check two facts yourself.
3. The `qualification` suite first: cases for tool arguments, structured output, copying amounts and dates exactly, and refusing when a source is missing.
4. The port, the two adapters and the outbound log, with tests from recorded answers.
5. Move every remaining model call into the port and tighten the architecture check.
6. Qualify at least two models per provider for the bills duty and the morning brief, live, within a budget you approve. Record the results.

### Evidence to commit

`src/models/`, the catalog, the qualification records, the outbound log's schema, the `qualification` suite and its report, the model record's new rows, `run.md` and `trace.png` for one run on each provider, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- The port rejects a result that fails its schema and returns a typed refusal.
- A duty whose route names an unqualified model refuses to run.
- Every call leaves a row in the outbound request log, including a call that times out.
- The architecture check fails on a model import outside `src/models/`.

**Evals:** the `qualification` suite, at least 20 cases per duty, run at the k your rule sets on every candidate model; scored by code. Amount and date cases are safety cases: one wrong copy fails the model for that duty.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 3` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** A developer adds a quick call to a provider's SDK in the trigger handler, "just to classify the email". What catches it? *Choose one.*

- **A.** The provider, which rejects calls that don't come through AI Gateway.
- **B.** Code review, if the reviewer happens to notice the new import.
- **C.** The architecture check that CI runs.
- **D.** The outbound request log.

**2.** What does the provider catalog record for each model? *Choose one.*

- **A.** Only the model ID, as prices change too often to record.
- **B.** The vendor's marketing name.
- **C.** The exact model ID, its price and abilities, dated.
- **D.** The model's benchmark score, copied from the vendor's own published leaderboard.

**3.** Why does step 3 need two *independent* providers, not two models from one provider? *Choose one.*

- **A.** Two models from one provider can't be compared on the same cases.
- **B.** One outage or one customer's ban removes both models.
- **C.** Independent providers are always cheaper than a provider's second model.
- **D.** Pi AI can only route one model per provider through each Worker.

**4.** A model passes every case for the morning brief but invents a date in one payment case. What does qualification decide? *Choose one.*

- **A.** It may run both duties: it passed most of the cases.
- **B.** It may run neither duty until the vendor releases a new version.
- **C.** It may run the payment duty.
- **D.** It may run the brief, not the payment duty.

**5.** What does the outbound request log record, and when? *Choose one.*

- **A.** What each request held and where it went, before it leaves.
- **B.** The model's answers, written after each response arrives.
- **C.** Only the failed requests, written down when a provider returns an error code.
- **D.** A daily total of tokens per provider, written at midnight UTC.

**6.** On Cloudflare, how does the worker reach a third-party model without holding the provider's key? *Choose one.*

- **A.** Through a Worker secret holding the key, read by the port at call time.
- **B.** Through Neon, where the key is stored encrypted beside the policy.
- **C.** Through AI Gateway, which stores the credential the request uses.
- **D.** Through the provider's SDK, with the key set in cloudflare.config.ts.

**7.** A route runs 10 cases: 8 accepted, 2 failed. All 10 cost money; review took 20 minutes. How is cost per accepted case computed? *Choose one.*

- **A.** All 10 runs' cost plus the review's, divided by 8.
- **B.** The cost of the 8 accepted runs only, divided by all 10 of the attempts.
- **C.** The cost of all 10 runs, divided by 10.
- **D.** The cost of the 8 accepted runs, divided by 8.

**8.** A new version of a model appears under the same name. What does the catalog do? *Choose one.*

- **A.** Point the name at the new version.
- **B.** Use the newest version for the morning brief and the old one elsewhere.
- **C.** Remove the model until the vendor publishes a changelog for it.
- **D.** Keep the pinned ID until the new one qualifies.

**9.** The port picks a model for the supplier-payment duty. In what order are the rules applied? *Choose one.*

- **A.** Cost first, then capability, then the customer's policy.
- **B.** Capability first, then cost, then policy.
- **C.** Whichever order gives the lowest cost per accepted task.
- **D.** Policy first, then capability, then cost.

**10.** Why does step 3 ask the learner to pin model IDs, not use a provider's "latest" alias? *Choose one.*

- **A.** Aliases cost more per token than pinned IDs do.
- **B.** An alias can change the model without evidence.
- **C.** Pi AI doesn't accept aliases in its model registry.
- **D.** A pinned ID gets a faster answer from the provider's servers than an alias does.

**11.** Where do the step's provider keys live during local development? *Choose one.*

- **A.** In `cloudflare.config.ts`, under the variables for the dev mode.
- **B.** In `.dev.vars`, which is git-ignored and stays on your machine.
- **C.** In `.dev.vars.example`, so classmates can run the step.
- **D.** In `.env.local`, committed so CI can run the live tests.

**12.** A learner's qualification rule says a model qualifies after one clean run of each case. What is the risk? *Choose one.*

- **A.** One clean run proves little; high-risk cases need k of at least 3.
- **B.** One run is too slow: qualification should be done in parallel.
- **C.** One run costs too much: every case should be sampled instead.
- **D.** One run is fine: a model gives the same answer every time.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. C.** Only the model port talks to a model, and a CI check enforces it. (A) a direct key works fine with most providers; (B) a review may miss it; a check doesn't; (D) a call that skips the port never reaches its log. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [15.10 Architecture is the control](https://agentfactory.panaversity.org/building-ai-workers/code-review/architecture-is-the-control/)

**2. C.** A dated, exact catalog is what qualification and cost are computed from. (A) prices are recorded with their date because they change; (B) a marketing name can point to different versions; (D) a vendor's score is documented, not your evidence. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/)

**3. B.** Independence is what makes a switch or a prohibition survivable. (A) two models can be compared anywhere; (C) price varies; independence isn't about cost; (D) Pi AI routes many models. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [32.1 The foundation, not the platform](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-foundation-not-the-platform/)

**4. D.** Qualification is per duty: a model earns the duties whose cases it passes. (A) a critical defect isn't averaged away; (B) failing one duty doesn't disqualify it from another it passed; (C) a checking model is still guessing; dates are code's job. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [29.4 The binding constraint, and writing the justification](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/the-binding-constraint/)

**5. A.** Written before the request leaves, it is how you later prove what went where, including zero bytes to a prohibited provider. (B) answers alone don't show what was sent; (C) successful requests matter most for the proof; (D) a daily total can't show which tenant's data went where. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [29.6 Reading a usage report](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/reading-a-usage-report/)

**6. C.** Pi AI routes third-party models through AI Gateway, which holds the credential, so the Worker holds no provider key. (A) a Worker secret still means the Worker holds the key; (B) Neon holds key references, never keys; (D) the config file is committed to the fork. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [23.13 What keeps a leaked key from working forever?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/keys-that-expire-and-no-keys-at-all/)

**7. A.** Every variable cost, failed runs and review included, divided by the cases that passed. (B) and (C) divide by attempts, which flatters a route that fails; (D) leaves out the failures and the review. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**8. D.** Models are pinned; a new version is a challenger that must qualify. (A) an unpinned name changes the worker without evidence; (B) any duty's switch needs qualification first; (C) a changelog is documented, not proof. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/)

**9. D.** A prohibited provider must be removed before anything can bring it back; then the model must be able to do the duty; then cost decides. (A) and (B) let cost or capability outrank a customer's policy; (C) cost can't override policy. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/)

**10. B.** What runs must be what qualified. (A) price isn't the reason; (C) and (D) aren't the problem; the problem is an unannounced change. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/)

**11. B.** Secrets go in git-ignored files and secret stores, never in a committed file. (A) the config file is committed; (C) the example file is committed and holds placeholders only; (D) a committed file is public in a fork. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [23.10 Where is each person's token kept?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/a-vault-per-person-and-company/)

**12. A.** A few clean runs prove little about a model that varies; high-risk cases run at least three times. (B) and (C) speed and cost aren't the risk; (D) models aren't deterministic. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.8 Choosing Models on Evidence). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

</details>

## Submission checklist

- [ ] The port, both adapters, the catalog and the outbound request log
- [ ] Qualification records for at least two models per provider for the bills duty and the brief
- [ ] No provider key in code or config; the second provider reached through AI Gateway
- [ ] `run.md` and `trace.png` for one run on each provider
- [ ] **Evals:** the `qualification` suite on every candidate model
- [ ] **Benchmark records:** the model record's qualification rows, with cost per accepted case
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-03-done` and pushed

## References

- [The ambient worker](../docs/ambient-worker.md) · [Sources and versions](../docs/sources-and-versions.md) · [Benchmark records](../docs/benchmark-records.md#the-model-benchmark)

---

[← Step 02: Two Benchmark Records](../step-02-two-benchmark-records/) · [Roadmap](../README.md#roadmap) · [Step 4: Dates, Money and the Record →](../step-04-dates-money-and-the-record/)
