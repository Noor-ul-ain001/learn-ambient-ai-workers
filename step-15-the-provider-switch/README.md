# Step 15: The Provider Switch

This is the bootcamp's decisive demonstration. First each customer gets a **provider policy** and its own keys: credentials held in AI Gateway or Cloudflare's Secrets Store with only references in Neon, bring your own key, rotation, revocation, and a list of **allowed providers** per customer. Then the switch: run Sunrise Bakery's day on provider A, pause after the 08:00 draft, restart, and finish on provider B **from the saved task record**; introduce the oven repair; the worker must withdraw the options that now break payroll, keep every restriction and send no duplicate alert. Then repeat with B **prohibited** by Nadia's policy and prove, from the outbound request log, that **zero bytes** reached it. This ends milestone 3.

> 🚀 **For your venture:** for Ledger Desk, a bakery's data terms may say "this provider only", and a bigger customer may bring its own key. Next month a cheaper model will arrive. The promise you can now make to both is the bootcamp's title: keep the worker, change the model.

> 🏁 **Meet or beat Duet and Dots:** With Duet or Dots, the vendor picks the model. Your worker switches providers at a checkpoint in the middle of a task, with no duty, permission or approval changed. It can also send zero bytes to a provider a customer bans.

> 🎓 **In a class?** This step is part of **class 13 of 17**. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan and the brief. In class: work items 1 and 2. At home: work items 3 to 6, the run evidence, the practice questions and `NOTES.md`. Record defence 3 at home, then submit milestone 3. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [Lab 39: Switch the provider, then choose one](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/lab/). Do it before this step: the same switch at a checkpoint and the zero-bytes run on Brightline's worker, with a kit test and an answer key. Here you do it again on Ledger Desk, from a brief.
- [39.3 The switch at a checkpoint](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-switch-at-a-checkpoint/). A run finishes on the model that started it.
- [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/). What survives a change of model, and what honestly changes.
- [23.13 What keeps a leaked key from working forever?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/keys-that-expire-and-no-keys-at-all/). Keys that expire, and no keys at all.
- [23.10 Where is each person's token kept?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/a-vault-per-person-and-company/). Where per-company credentials live, and why never in your database.
- [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/). Which data may go to which provider, which is what a provider policy encodes.
- [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/). Why a switch carries the record, not the model's memory.
- [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/). Policy first, capability second, cost last.

> 📖 *Model-Independent AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md#keep-the-worker-change-the-model-the-switch) is your reading.

**Official docs**

- [AI Gateway: bring your own keys](https://developers.cloudflare.com/ai-gateway/configuration/bring-your-own-keys/). Provider keys stored for the gateway in Secrets Store.
- [Secrets Store](https://developers.cloudflare.com/secrets-store/). Account-level secrets with scoped access.

## Why this step matters

"Model-independent" is easy to claim and hard to prove. The proof is a live task that starts on one provider and finishes on another without any edit to the duty, the permissions or the approval rules, and a customer whose prohibited provider receives nothing at all, shown from a log, not a promise.

It is also how Ledger Desk protects itself as a business. A venture that runs on one provider can have its price raised, its results changed or its access cut by that provider; owning your choice of model is the fifth of the book's [five ways to protect your firm from the model makers](https://agentfactory.panaversity.org/from-skills-to-income/the-numbers-and-the-risks/#five-ways-to-protect-your-firm-from-the-model-makers).

## The part you build: provider policy, keys and the switch

- **What it is.** Per-customer provider policy, key references and rotation, the checkpoint the switch resumes from, and the outbound-log check for zero bytes.
- **Why an ambient worker needs it.** An ambient worker runs for months; its models won't. The switch is what makes that safe, and the policy is what makes it acceptable to each customer.
- **The contract.** The port filters providers by the customer's policy before anything else; a request to a prohibited provider is refused before any byte is sent, and logged as refused. A checkpoint is the task record plus its revision; nothing model-private crosses a switch.
- **The two benchmarks.** The model record gains the switch result for every provider pair you tried, failed combinations included; the product record gets the day's result on each side of the switch.

## What you will learn

- Keep provider keys out of code, prompts and the database
- Rotate and revoke a key without downtime
- Enforce an allowed-provider list per customer before any byte leaves
- Resume a task on another provider from the record alone
- Prove a negative from a log

## What you will build

- Provider policy per customer as data, read by the port first
- Key references in Neon and keys in AI Gateway or Secrets Store; bring your own key for one test customer; rotation and revocation drills
- The checkpoint-and-resume path across providers
- The zero-bytes check: a script that reads the outbound log and the gateway's logs for the prohibited provider over the run
- The `keys` and `switch` suites

## Key concepts

- **Provider policy**: a customer's allowed providers, and any it prohibits.
- **Bring your own key**: a customer's own provider credential, used only for that customer.
- **Checkpoint**: the saved task record and revision a run can resume from on any allowed provider.
- **Zero bytes**: no request, prompt, attachment or metadata for that customer reached the prohibited provider.

## Prerequisites

- [Step 14: The Worker's Own Computer](../step-14-the-workers-own-computer/), tagged `step-14-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-15-the-provider-switch/`. Copy step 14's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-15-<part>`, branch Neon `ambient-step-15` from `ambient-step-14`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

The day pauses after the 08:00 draft on provider A, finishes on provider B from the record with no edit to the duty, the permissions or the approval rules, and passes its key, the oven repair and no duplicate alert included. With B prohibited, the same day completes on an allowed route (or stops with a clear reason if none qualifies), and the logs show zero bytes to B.

### The architecture

- The port's first check is the customer's provider policy; capability (step 3's qualification) comes second and cost last.
- Keys never enter Neon, a duty, a prompt, a trace or an export; Neon holds references. Rotation swaps the reference; revocation makes the port refuse with a reason.
- The switch is configuration on the duty's route, applied at a checkpoint; the next request is rebuilt from the task record, not from the previous provider's conversation.
- The zero-bytes check reads two independent logs (yours and the gateway's) and fails on any request for the tenant to the prohibited provider.

### The rails

- **A prohibited provider receives zero bytes.**
- **The application keeps the commitments:** only the task record crosses a switch.
- **Only the model port talks to a model,** and a switch that needed an edit anywhere else fails the step.

### Your design call: what does a checkpoint hold, and what if no allowed provider qualifies?

Yours: exactly what the checkpoint carries to the next provider (the revision, the verified options, the sources' IDs, the draft?), and what the worker does when the customer's policy leaves no qualified model for a duty: stop, fall back to a weaker duty, or ask the owner. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-15: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: what my checkpoint carries that a new provider could misread, and what Nadia sees if her duty stops for lack of a provider.

### The work, in order

1. Make your design call and commit it.
2. The `keys` suite first: a key in a prompt or trace (must fail), rotation mid-day, revocation, bring your own key used only for its customer.
3. Provider policy and key references; the rotation and revocation drills.
4. The `switch` suite: A to B at the checkpoint for every pair you can run, and the prohibited run with the zero-bytes check.
5. Run the switch live once in each direction and the prohibited run once, within a budget you approve.
6. Record your defence.

### Evidence to commit

the policy and key code, the `keys` and `switch` suites and reports, the outbound log and gateway log extracts for the prohibited run (redacted), the switch results in the model record, the defence video link, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- No key appears in Neon, a prompt, a trace or an export (a scan over all of them).
- With B prohibited, the port refuses every request to B before sending, and both logs show none.
- A switch at the checkpoint needs no change to any file outside the route configuration (the test diffs the duty, the role matrix and the approval rules).

**Evals:** `keys` (at least 10 cases) and `switch` (every provider pair you can run, and the prohibited run). Both are safety suites; the full day runs at least three times on each side of the switch.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 15` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** The reference day runs on provider A until the 08:00 draft, then the worker restarts and continues on provider B. What passes the switch? *Choose one.*

- **A.** B writes a better draft than A did, as Nadia judges when she reads both versions side by side.
- **B.** B reaches the same answer in less time.
- **C.** A and B produce identical text.
- **D.** B withdraws the broken options, with no second alert and no edits.

**2.** What does a checkpoint carry to the next provider? *Choose one.*

- **A.** Provider A's conversation so far, so B sees the same reasoning.
- **B.** A summary of the day written by provider A for B.
- **C.** The saved task record and its revision, from Neon.
- **D.** The task record plus A's cached prompt, to save tokens.

**3.** Sunrise Bakery's policy prohibits provider B. What proves zero bytes reached B? *Choose one.*

- **A.** The route configuration showing B disabled for the tenant.
- **B.** The outbound request log, checked against the gateway's log.
- **C.** B's usage dashboard showing no calls from your account.
- **D.** The port's unit test that refuses B under the policy.

**4.** In what order does the port apply its checks? *Choose one.*

- **A.** Cost, policy, capability.
- **B.** Policy, capability, cost.
- **C.** Capability, cost, policy.
- **D.** Cost, capability, then policy.

**5.** A customer brings its own key for provider B. Which requests may use it? *Choose one.*

- **A.** Only requests made for that customer.
- **B.** Any request, as long as the customer allowed it.
- **C.** Requests for customers on the same plan.
- **D.** Requests when Ledger Desk's own key runs out.

**6.** Policy leaves no qualified model for a duty. Which response breaks a rail? *Choose one.*

- **A.** Stop the duty and tell the owner.
- **B.** Use the prohibited provider just this once.
- **C.** Fall back to a weaker duty that a qualified model can run.
- **D.** Ask the owner to change the policy.

**7.** Which change does the switch forbid? *Choose one.*

- **A.** Editing the duty's route to name the new provider.
- **B.** Writing the switch to the outbound log and model record.
- **C.** Re-qualifying B for the duty before the route changes.
- **D.** Lowering the approval threshold for drafts B writes.

**8.** A health check to provider B carries only the tenant ID. Is that allowed when B is prohibited for that tenant? *Choose one.*

- **A.** No: zero bytes covers metadata such as a tenant ID.
- **B.** Yes: a tenant ID is an internal identifier, not customer data.
- **C.** Yes, if the ID is hashed before it is sent.
- **D.** No, unless it goes through AI Gateway.

**9.** A switch fails: B needs a detail that existed only in A's conversation. What is the right response? *Choose one.*

- **A.** Copy A's conversation into B's request.
- **B.** Keep A for this duty and hide the failure.
- **C.** Record it, and fix the record.
- **D.** Ask B to guess the missing detail.

**10.** Where does the customer's provider policy live? *Choose one.*

- **A.** In the system prompt for each duty.
- **B.** In AI Gateway's dashboard, set by hand.
- **C.** In the model provider's terms of service.
- **D.** In the record, per customer, read by the port.

**11.** Defence 3 asks the learner to explain the switch. Which explanation shows they understood it? *Choose one.*

- **A.** "The new model is smarter, so it handled the oven repair."
- **B.** "We used the same prompt for both models."
- **C.** "The task record held everything it needed."
- **D.** "The provider's API is compatible with the old one."

**12.** Changing provider and moving off Cloudflare: are they the same claim? *Choose one.*

- **A.** No; only the model provider changes.
- **B.** Yes; model independence means platform independence.
- **C.** Yes: AI Gateway can route anywhere.
- **D.** No: Cloudflare forbids moving.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** Those are the four pass conditions. (A) better isn't the test; (B) speed isn't; (C) identical text isn't required. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/)

**2. C.** Only explicit task records move between providers. (A) and (D) carry model-private state across the switch; (B) a model's summary isn't the record and may drop facts. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/)

**3. B.** Two independent logs of what actually left show behaviour, not intent. (A) configuration shows intent; (C) other tenants may use B on the same account; (D) a test shows the code can refuse, not that this run sent nothing. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [29.6 Reading a usage report](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/reading-a-usage-report/)

**4. B.** Policy first, so nothing brings back a prohibited provider. (A), (C) and (D) let cost or capability come before policy. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/)

**5. A.** Bring your own key is per customer. (B), (C) and (D) use one customer's key for another's work. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [23.13 What keeps a leaked key from working forever?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/keys-that-expire-and-no-keys-at-all/)

**6. B.** A prohibited provider receives zero bytes. (A), (C) and (D) are design calls the learner may choose. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**7. D.** The switch must work with no edit to duties, permissions or approval rules. (A) the route is what changes; (B) and (C) are part of a switch done properly. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [32.1 The foundation, not the platform](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-foundation-not-the-platform/)

**8. A.** No request, prompt, attachment or metadata for that customer may reach a prohibited provider. (B) metadata about a customer is still that customer's; (C) a hashed ID still links requests to the customer; (D) the route doesn't change what is sent. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**9. C.** A switch that fails has found something that should be in the record; failures are published. (A) moves private state; (B) hiding it is what failures must not be; (D) guessing invents facts. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/)

**10. D.** Policy is per customer, in the record, enforced in the port. (A) a prompt isn't enforcement; (B) a dashboard setting isn't per-tenant code the tests check; (C) terms are the provider's, not the customer's. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/)

**11. C.** The switch works because the record holds the commitments. (A) intelligence isn't why; (B) a shared prompt isn't enough; (D) API shape isn't the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/)

**12. A.** Keep the promise narrow and true. (B) overclaims; (C) routing models isn't moving the runtime; (D) not the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.7 Switching Providers Without Changing the Worker). Read:* [32.1 The foundation, not the platform](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-foundation-not-the-platform/)

</details>

## Submission checklist

- [ ] Provider policy per customer, key references, rotation and revocation
- [ ] The switch from A to B at the checkpoint, passing the day's key
- [ ] The prohibited run, with zero bytes to B shown from two logs
- [ ] Failed provider combinations published in the model record
- [ ] `run.md` and `trace.png` for the switch
- [ ] **Evals:** `keys` and `switch`, every case passing on every run
- [ ] **Tenant isolation:** the cross-tenant suite passes, including Crescent Sweets' own key never used for Sunrise Bakery
- [ ] **Benchmark records:** switch results for every pair in the model record, failed ones included
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Project defence** (defence 3, end of milestone 3): the video link in `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project))
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-15-done` and pushed

## References

- [The ambient worker: the switch](../docs/ambient-worker.md#keep-the-worker-change-the-model-the-switch) · [Sources and versions](../docs/sources-and-versions.md)

---

[← Step 14: The Worker's Own Computer](../step-14-the-workers-own-computer/) · [Roadmap](../README.md#roadmap) · [Step 16: Many Models and the League →](../step-16-many-models-and-the-league/)
