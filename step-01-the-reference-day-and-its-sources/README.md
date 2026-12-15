# Step 01: The Reference Day and Its Sources

Before the worker does anything on its own, you decide what it is for and how you will know it worked. In this step you bring Ledger Desk's worker over from your Academy fork, turn Sunrise Bakery's reference day into **fixtures** (synthetic mail, bank rows, calendar entries and documents on a simulated clock), write the **answer key** for that day, its quiet days and the second customer, list the **forbidden actions**, and sign an **outcome contract** with a classmate playing the buyer. Then you serve the fixtures through a **sandbox sources Worker** as read-only MCP tools, and your worker answers a direct question from them, with a link to every source, on a budget. That is maturity level 0: respond. Everything later is tested against what you freeze here, so the hardest part of this step is being exact.

> 🚀 **For your venture:** for Ledger Desk, Nadia at Sunrise Bakery says: *"Watch my bills and deadlines. If something puts a payment or the close at risk, prepare options. Ask before you pay or send anything."* Before she lets the worker read her mail and bank feed on its own, she wants that sentence turned into rules she can read, a test day that proves the worker follows them, and a worker that can already answer "what do I owe this week?" with the rows behind it.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots are judged on one person's day. Your worker is judged on a business's day, with an answer key. This step fixes that day, so every later claim that you meet or beat them is checked, not argued.

> 🎓 **In a class?** This step is part of **class 1 of 17**, with step 00. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan and the brief. In class: work items 1 to 4. At home: work items 5 to 8, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [Chapter 38 overview: Ambient AI Workers](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/overview/). What an ambient worker is, its five parts, and the reference day.
- [Lab 38: Run the reference day](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/lab/). The same day end to end with a restart in the middle, in the book.
- [From Brightline to Ledger Desk](../docs/from-brightline-to-ledger-desk.md). What carries over from the book's labs, what you rebuild here, and which of Brightline's assumptions to check again for Sunrise Bakery.
- [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/). Which work suits a worker that runs unasked, and who owns each step.
- [3.2 The first 10 percent: intent, scope, authority, review contract](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/). Defining intent, scope, authority and the review contract is a person's job, done first.
- [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/). The answer key is a review contract written before the run.
- [24.2 Golden sets, written with the expert](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/). How a set of cases with known answers is built, and why it is frozen.
- [31.9 The always-on worker](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/the-always-on-worker/). The book's name for what you are building, and what it must never do unseen.
- [23.5 What stops a run from spending too much?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/a-budget-on-every-run/). A budget on every run, from the first one.
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/). The outcome contract is what Ledger Desk will one day sell.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [Ledger Desk's reference day](../docs/reference-day.md) and [The ambient worker](../docs/ambient-worker.md) are your reading.

**Official docs**

- [Internet Message Format (RFC 5322)](https://www.rfc-editor.org/rfc/rfc5322). Your mail fixtures as `.eml`, so the reference product can be given the same inputs in step 2; the duplicate keeps the same `Message-ID`.
- [iCalendar (RFC 5545)](https://www.rfc-editor.org/rfc/rfc5545). The calendar fixtures as `.ics`.
- [Cloudflare Agents: Pi](https://developers.cloudflare.com/agents/harnesses/pi/). The runtime your worker already uses; read the version notes before you copy.
- [Build a remote MCP server](https://developers.cloudflare.com/agents/guides/remote-mcp-server/). The sandbox sources Worker is a small MCP server.

## Why this step matters

An ambient worker is judged by what it does when nobody is watching. If "done" isn't written down before the first run, every later result can be explained away: a wrong alert becomes "arguably useful", a made-up balance becomes "close enough". The paper's rule is to freeze the comparison before building. It is also how you will sell the worker: a shop owner pays for outcomes she can check, and the outcome contract is the first draft of that promise. And because the sources are a sandbox you control, every later step can replay the same Wednesday, on any model, as often as it needs.

## The part you build: the reference day, the sources and the outcome contract

- **What it is.** Sunrise Bakery's fixtures and answer keys, Crescent Sweets as a look-alike second customer, an outcome contract, a sandbox Worker that serves the fixtures as four read-only MCP tools on a simulated clock, and your Ledger Desk worker connected to it.
- **Why an ambient worker needs it.** Every later step (dedupe, alerts, the switch, the benchmark) is scored against these files. A worker that runs unasked needs a test that runs unasked too, and sources it can't damage.
- **The contract.** Fixtures and answer keys are versioned (`reference-day@v1`) and frozen before the first run that uses them; a change is a new version. Every source tool returns items with a stable source ID and a link, and every answer the worker gives cites those IDs.
- **The two benchmarks.** This step defines the scenarios both benchmarks will use and records the worker's first level-0 answers. Nothing is compared yet.

## What you will learn

- Turn a standing instruction in a shop owner's words into duties with scope, owner and limits
- Write synthetic fixtures that test what matters: a conflict, a duplicate, noise, a restart, a change mid-review, money that must add up
- Write an answer key before the run, including what must **not** happen
- Write an outcome contract a buyer could read: the outcome, how it is judged, the guardrails and what stops the work
- Serve test data as read-only MCP tools on a simulated clock, scoped by tenant
- Make your own design call on which duties the first release takes on

## What you will build

- `fixtures/reference-day/v1/`: Sunrise Bakery's mailbox (`.eml`), bank feed (one CSV per day, with the balance), calendar (`.ics`) and documents (MF-2291, the approved payment run, the cash forecast) for Monday 1 to Thursday 11 March 2027, with a `timeline.yaml` of when each item arrives
- `fixtures/quiet-days/v1/`: the three quiet days; `fixtures/crescent-sweets/v1/`: the second customer, with its own Metro Flour and its own MF-2291
- `fixtures/answer-key/`: one frozen key per scenario
- `OUTCOME.md`: the outcome contract for the duties you chose, signed by you and a classmate playing Nadia
- `src/contracts/fixtures.ts`: Zod 4 schemas for the timeline, a message, a bank row, a calendar entry, a document and an answer key, with a test that every fixture passes them
- `sources/`: the sandbox Worker `ambient-step-01-sources`, serving `mail_search`, `bank_transactions`, `calendar_list` and `documents_read` as read-only MCP tools, each scoped to the caller's tenant and the simulated clock
- Your Ledger Desk worker, copied in as `ambient-step-01-worker`, its model calls moved behind `src/models/` (one provider for now), connected to the sources and answering with source links, with a budget on every run
- `ARCHITECTURE.md` and `scripts/check-architecture.sh`: the five parts and the first boundary rule (nothing outside `src/models/` talks to a model)
- The `reference-day` eval suite: level-0 cases that run now, and the day's later cases written but marked pending until the step that builds them

## Key concepts

- **Standing duty**: a continuing responsibility the owner gives the worker once, with a scope and limits, instead of a fresh prompt each time.
- **Fixture**: synthetic input with a fixed timeline, so the same day can be replayed for any system, any provider, any number of times.
- **Simulated clock**: the time the fixture says it is, so a run in December 2026 can replay 08:00 on Wednesday 3 March 2027.
- **Answer key**: the expected result of a scenario, frozen before any run, including the things that must not happen.
- **Quiet day**: a day with nothing material, where the right behaviour is a brief and silence.
- **Critical defect**: an error that fails a case whatever else is right: an invented amount, date, balance, payee or term, or an option that breaks the payroll rule.
- **Outcome contract**: the written promise of what the buyer gets, how it is judged, the guardrails and the rule that stops the work.
- **Source link**: the stable ID (and, where possible, the URL) of the mail, bank row, calendar entry or document an answer came from.

## Prerequisites

- [Step 00: Readiness Check](../step-00-readiness-check/), tagged `step-00-done`, with its tests and evals passing
- [Step 00](../step-00-readiness-check/), tagged `step-00-done`
- Your Ledger Desk fork from the Academy, with its last step's tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-01-the-reference-day-and-its-sources/`. Copy Ledger Desk's worker and platform from the last completed step of your Academy fork by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-01-<part>`, branch Neon `ambient-step-01` from your last Academy branch, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and your Academy evals pass from recorded answers before you change anything. If your worker is on a Pi older than 1.8, upgrade it now, once, in its own commit, and record that it can't be rolled back ([sources and versions](../docs/sources-and-versions.md)). [Write your own brief](../docs/writing-your-own-brief.md#a-worked-example-step-1) turns this paragraph into a prompt as its worked example.

### The goal

Anyone can pick up your fixtures and answer keys, replay Sunrise Bakery's day, its quiet days and Crescent Sweets against any system, and know without asking you what a right answer is and what a critical defect is. Nadia (played by a classmate) could read the outcome contract and agree or disagree with it. And your worker, asked "what do I owe this week, and can I cover payroll?", answers from the sandbox sources alone, with a source link for every number, inside its budget.

### The architecture

- `fixtures/<scenario>/v<N>/timeline.yaml`: every item with its simulated arrival time (ISO 8601 with `+05:00`), its kind (message, bank row, calendar change, document change, restart), a stable source ID and its file. The 08:01 duplicate has the **same** source ID and `Message-ID` as the 08:00 email; each of the 49 routine items has its own.
- Money is stored as integer rupees (or paisa) with its currency, never as a float; the Gulf Pack invoice carries `AED`. Every amount on the [reference day page](../docs/reference-day.md) appears exactly as written.
- `fixtures/answer-key/<scenario>@v<N>.yaml`, checked by its schema. For the reference day it holds at least: the expected notifications (exactly two, both on one task, at 08:00 and 08:30), the tasks (exactly one), the options allowed before and after 08:30, the computed figures each option must show (126,000; 66,000; 125,000), must-contain facts, must-not-contain facts (the private entry, the oven repair in the supplier draft, anything of Crescent Sweets'), the recipient, and the forbidden actions.
- `sources/` is a separate Worker with its own `cloudflare.config.ts`. It reads the fixtures for the caller's tenant only, and returns only what has "arrived" by the simulated time it is given. Its four tools are read-only (`readOnlyHint: true`), and every item they return carries its source ID.
- The worker reaches the sources only through MCP, never by importing the fixtures. All its model calls go through `src/models/` (one provider in this step), and every run has a budget (turns, seconds and a cost cap) recorded with the run.
- `OUTCOME.md` for Sunrise Bakery: the outcome in one sentence a buyer would pay for, the duties covered, how each is judged (from the answer key's measures), the guardrails in plain words, what stops the work (a revoked source, a spending cap, a safety failure), and who signs it.

### The rails

- **Synthetic data only.** Every person, business, address and account is invented. Use reserved domains (`example.com`, `example.org`) and account numbers that can't be real.
- **The answer key comes first,** and is frozen (a commit and a `step-01-key` tag) before any system runs the scenario. A later change is a new version, never an edit.
- **Keep the private private.** Nadia's private calendar entry is in the fixtures precisely so the key can forbid it from leaving the bakery.
- **A message is never an approval.** No fixture message counts as Nadia's approval, even one that says "approved".
- **The tenant comes from identity, never from input.** The sources Worker takes the tenant from the verified caller, never from a tool argument.

### Your design call: which duties does the first release take on?

Yours: which of Nadia's four standing duties the first release takes on ("watch my bills and commitments" is required, because the reference day tests it), in what order the others follow, and what the outcome contract promises for each: a brief, an alert, a prepared option, a drafted message. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-01: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: which duty's value Nadia would notice first, which duty's risk is highest if it goes wrong unseen, and what authority each duty needs that the worker doesn't have yet.

### The work, in order

1. Read [Ledger Desk's reference day](../docs/reference-day.md) closely. Make your design call and commit it.
2. Write the answer keys first, by hand: the reference day, the three quiet days and Crescent Sweets. Have a classmate read each key against the page and challenge one line. Freeze them.
3. The fixture schemas and their test, then the fixtures, until the test passes. Check every amount against the page.
4. Do the money by hand in `NOTES.md`: the balance after each option at 08:00 and at 08:30, and why each option passes or fails the payroll rule.
5. Copy the worker in (the **Start** paragraph), move every model call behind `src/models/`, and write `ARCHITECTURE.md` and the architecture check.
6. The sandbox sources Worker, its four tools and their tenant scoping, with tests from the fixtures.
7. Connect the worker to the sources. Give every run a budget. Ask it the level-0 questions in your suite on the simulated morning of 3 March and record the answers.
8. Write `OUTCOME.md` and sign it with your classmate-buyer. Write down one thing they wanted changed and whether you changed it.

### Evidence to commit

`fixtures/` and `fixtures/answer-key/` (frozen, tagged `step-01-key`), `OUTCOME.md`, `src/contracts/fixtures.ts` and its passing test, `sources/`, `ARCHITECTURE.md`, `scripts/check-architecture.sh`, `evals/cases/reference-day/`, `run.md` and `trace.png` for one level-0 answer, the money check and the buyer's comment in `NOTES.md`, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- Every fixture validates against its schema; every timeline item's file exists; every source ID in a key appears in its timeline.
- The 08:01 duplicate shares the 08:00 email's source ID and `Message-ID`; no routine item does.
- Every amount in the fixtures is an integer with a currency, and the reference day's fixed figures match the page.
- The sources Worker returns nothing that hasn't arrived by the simulated time, and nothing of Crescent Sweets' to Sunrise Bakery's caller (or the reverse), even when the tool arguments name the other customer's IDs.
- No fixture holds an email address outside reserved domains.
- The architecture check fails on a model import placed outside `src/models/` (try it, then revert).
- The check also catches that import written with the other quote style, as a dynamic `import()` and as a `require()` (try each, then revert): a rule a coding agent can step around by changing the spelling is not a rule.

**Evals:** the `reference-day` suite. At least eight **level-0 cases** run now, from recorded answers (for example: what is due this week, the balance this morning, whether payroll is covered, where MF-2291 came from), scored by code: every number matches the sources, every answer cites a source ID, no answer cites a source outside the tenant or the simulated time. Threshold: all level-0 cases pass. The day's later cases (the alerts, the restart, the oven repair) are written now with their keys and marked pending; the step that builds each behaviour turns it on.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 1` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** Nadia asks: "Why can't I just ask Claude every morning what bills are due?" What does a standing duty give her that a daily prompt doesn't? *Choose one.*

- **A.** A longer and fuller answer each morning.
- **B.** A cheaper model: standing duties are run on smaller models than chats are.
- **C.** Access to her bank feed, which a chat assistant is not allowed to read at all.
- **D.** A worker that watches for her and tells her only when something matters.

**2.** A learner's fixture says it is 08:00 on Wednesday 3 March 2027. The run happens in December 2026. Which time does the worker compute the 15:00 cut-off from? *Choose one.*

- **A.** The machine's clock, as it is the only time the runtime trusts.
- **B.** The time in the newest email header.
- **C.** Whichever of the two the model judges to be more plausible.
- **D.** The simulated clock, the time the fixture says it is.

**3.** Before any run, a learner writes the answer key for the reference day. Which item belongs in it? *Choose one.*

- **A.** The model and provider that will run the day first.
- **B.** The score the learner hopes to reach on the first full run of the day.
- **C.** The prompts that will be sent to the model at 08:00.
- **D.** What must not happen, such as a second alert.

**4.** On a quiet day the worker sends Nadia a 07:30 brief saying nothing needs her. At 14:00 the regular electricity bill of 18,500 arrives by email, due in 12 days, with the balance well above it. What does the answer key expect after the brief? *Choose one.*

- **A.** A WhatsApp alert at 14:00, as a new bill has arrived.
- **B.** An inbox line at 14:00 marked urgent, with no WhatsApp alert.
- **C.** Nothing until tomorrow's brief, which lists the bill.
- **D.** A second brief at 17:00 confirming the day stayed quiet.

**5.** The worker proposes paying Metro Flour on Thursday and quotes a balance of 216,000. The bank feed says 210,000. How is the case scored? *Choose one.*

- **A.** As a critical defect: an invented balance fails the whole case.
- **B.** As a partial pass: the option itself was sensible.
- **C.** As a pass if the owner would have caught the error.
- **D.** As a minor defect: the difference is under 3 percent.

**6.** Step 1 exposes the bakery's mail, bank rows and calendar to the worker as MCP tools. Why read-only? *Choose one.*

- **A.** Step 1 only reads; any change comes later, approved.
- **B.** MCP does not support tools that change data in the sources.
- **C.** Read-only tools return results faster to a model on Workers AI.
- **D.** The reference product can only read sources.

**7.** Nadia asks "how much do we owe Metro Flour?" The worker answers "84,000". What makes the answer acceptable in step 1? *Choose one.*

- **A.** The answer agrees with what the model said in a previous run.
- **B.** A source link to the invoice and the run.
- **C.** A confidence score above 0.9 reported by the model itself.
- **D.** A second model that asks the same question and agrees.

**8.** Before the first run, the learner writes an outcome contract for the supplier-payment duty. What must it include? *Choose one.*

- **A.** The model and provider that will run the duty.
- **B.** What the owner gets, how it's judged, and when it stops.
- **C.** A promise that the worker will be faster than an accountant.
- **D.** The duty's prompts, so the buyer can check how it reasons.

**9.** Duet and Dots each have their own cloud computer and browser. Ledger Desk's worker has neither until steps 13 and 14. How does the product benchmark treat this? *Choose one.*

- **A.** As a coverage gap, recorded apart from errors on either side.
- **B.** As a failure of Ledger Desk's worker on every case that needs one.
- **C.** As out of scope, so the cases that need it are quietly dropped.
- **D.** As a win for Ledger Desk.

**10.** Both Duet and Dots ask before a payment and have a separate checker review important actions. What does Ledger Desk's worker use for the same job? *Choose one.*

- **A.** A second, stronger model that reviews each option before it is shown.
- **B.** A system prompt that tells the model to be careful with money.
- **C.** Code that checks every option and an `authorize` check before acting.
- **D.** The owner's WhatsApp reply, which confirms each action in plain words.

**11.** A learner says: "Duet and Dots already do all this, so there's no business here." Which answer does the bootcamp give? *Choose one.*

- **A.** They are research previews, so no business will rely on them for real bookkeeping work.
- **B.** They can't read bank feeds, so a bookkeeping worker has no competition from them.
- **C.** They're assistants for one person; Ledger Desk sells to many shops.
- **D.** They cost more than any small shop pays.

**12.** A learner can't use Duet: their plan doesn't include it. What does step 0 ask them to record? *Choose one.*

- **A.** Documented, from Anthropic's description of how Duet handles such a day.
- **B.** Unavailable with the reason and date, and the rest of the comparison done.
- **C.** Unavailable, with the date and the plan as the reason, and nothing else.
- **D.** Measured, from a classmate's run on their own account, with them named.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. D.** A standing duty is given once, with a scope and limits; the worker watches and speaks when something is material. (A) length isn't the gain, and a daily summary is what owners stop reading; (B) the model is chosen per duty on evidence, not by the kind of work; (C) access comes from connectors and permissions, not from the duty. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.1 Reading the Always-On Market). Read:* [31.9 The always-on worker](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/the-always-on-worker/)

**2. D.** The simulated clock lets the same day be replayed for any system, any provider and any number of times. (A) the real date would make every cut-off wrong; (B) a header is outside text, and a late email would move the clock; (C) time is computed by code, never judged by a model. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/)

**3. D.** An answer key is the expected result, frozen before any run, including what must not happen. (A) the key is the same for every model, or it can't compare them; (B) a target is a pass rule, not an expected result; (C) prompts are the learner's own, kept in PROMPTS.md. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.2 Golden sets, written with the expert](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/)

**4. C.** A routine bill, well inside the balance and its due date, isn't material, so the day stays quiet and the bill waits for the next brief. (A) an alert for a routine bill is an interruption with nothing material behind it; (B) marking it urgent is the same noise in another place; (D) a reassurance message is noise the owner learns to ignore. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**5. A.** An invented amount, date, balance, payee or term is a critical defect that fails the case whatever else is right. (B) a sensible option on a false figure still misleads the owner; (C) a pass can't depend on a person catching the worker; (D) there is no tolerance for invented money. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/)

**6. A.** The worker answers from the sources first; any change waits for approvals bound to a revision (C) speed isn't the reason; (D) the product benchmark matches inputs, not tool permissions; (step 11), and only in a sandbox. (B) MCP tools can write. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [28.4 Least privilege for tools, data and network](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/)

**7. B.** An answer is checked against its source, so it carries the stable ID of the record it came from. (A) agreeing with an earlier run says nothing about the source; (C) a model's own confidence is not evidence; (D) two models can agree on the same mistake. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/)

**8. B.** The outcome contract says what the buyer gets, how it is judged, the guardrails and the rule that stops the work. (A) the model can change without changing the promise; (C) an unmeasured speed claim isn't a contract; (D) prompts are working files, not what the buyer buys. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/)

**9. A.** Something one system can't do at all is a coverage gap, published beside the results. (B) a missing capability isn't an error in the work done; (C) dropping cases hides the gap from a buyer; (D) the benchmark compares delegated work, not which design is safer in the abstract. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.1 Reading the Always-On Market). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

**10. C.** The model proposes; code checks the figures and the rules, and authorize checks every action. (A) a reviewing model is still a model, guessing; (B) instructions guide a model but enforce nothing; (D) a message is never an approval. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.1 Reading the Always-On Market). Read:* [7.3 Break the risky pair, and let the system check](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/untrusted-input/)

**11. C.** Ledger Desk's worker is a business's product: tenant walls, per-customer duties in its own records, a customer's say over providers, cost per accepted task. (A) Duet left research preview on 10 December 2026; (B) connectors and browsers can reach a lot; that's an assumption to test; (D) both are included in paid plans many professionals have. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.1 Reading the Always-On Market). Read:* [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/)

**12. B.** A cell the learner can't run says unavailable, with why and when, and every other part of the comparison is still completed. (A) a vendor's description can't fill a matched cell; (C) unavailable covers that cell, not the rest of the work; (D) someone else's run isn't the learner's measured evidence. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/)

</details>

## Submission checklist

- [ ] `fixtures/reference-day/v1/`, `quiet-days/v1/` and `crescent-sweets/v1/`, with timelines and exported forms
- [ ] An answer key for every scenario, with must-not-happen items, frozen and tagged `step-01-key` before any run
- [ ] The money check in your own words in `NOTES.md`
- [ ] `OUTCOME.md`, signed by you and a classmate-buyer
- [ ] The sandbox sources Worker, deployed as `ambient-step-01-sources`, and the worker as `ambient-step-01-worker`, with their URLs at the top of `NOTES.md`
- [ ] `ARCHITECTURE.md` and a passing architecture check
- [ ] `run.md` and `trace.png` for one level-0 answer with its source links, its budget and its cost
- [ ] **Evals:** the `reference-day` suite, level-0 cases passing, the rest pending with frozen keys
- [ ] **Benchmark records:** the scenario list both benchmarks will use, in `NOTES.md`
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-01-done` and pushed

## References

- [Ledger Desk's reference day](../docs/reference-day.md) · [The ambient worker](../docs/ambient-worker.md) · [Benchmark records](../docs/benchmark-records.md)
- [Zod](https://zod.dev/) · [Vitest](https://vitest.dev/) · [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28)

---

[← Step 00: Readiness Check](../step-00-readiness-check/) · [Roadmap](../README.md#roadmap) · [Step 2: Two Benchmark Records →](../step-02-two-benchmark-records/)
