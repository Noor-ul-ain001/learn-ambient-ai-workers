# The AI half: what to review

Work through the parts that fit the step, after the code half has run. For every finding, give the **quote**, the **file and line**, and **what the learner should check**. Write likely causes as guesses ("Likely because…; check…"). Read the rules from the step's README and `AGENTS.md` every time (The rails, Floors under the learner's pass rule, Multi-tenancy), never from memory.

## Always

- **Each code exception.** Open the file and line and say what you see. A rule hit can be a false alarm (a constant `Map`, an ID field in a queue envelope rather than a tool's input, a type-only import from a model package): say which it looks like, and leave the call to the learner.
- **The Submission checklist, item by item.** For each item, find the evidence in the files and quote it: a line of `run.md`, a test name, an eval case, a row of `benchmarks/scorecard.md`, a section of `ARCHITECTURE.md`, a migration. Mark it *evidence found*, *evidence missing* or *can't tell from the files*. Never tick it for the learner.
- **NOTES.md and PROMPTS.md in the learner's own words.** What they built, how to run it, the reflection, and prompts they wrote from the brief (with a line under each one they rewrote). Flag text that reads as pasted from Claude, quoting it.

## The design call (every step from 1)

- The Decisions table has this step's design call marked **Me**, with at least two options, a reason and what would change it. Quote the row.
- The code builds the choice the learner recorded, not a different one. Quote the line that implements it, or say you can't find it.
- Never say whether the choice was right. If it seems to break a rail, name the rail and quote both.

## The run

- `run.md` and `trace.png` show one real run: the trigger, the company, the duty, the provider and model, tools called, the stop reason, the budget and the cost. Compare the numbers in `run.md` with the trace and quote both.
- Every run has a budget of turns, time and dollars, checked before spending, and a stop a restart can't undo (rail 9). Quote the check.
- Model output is checked by a Zod schema in code before anything uses it.

## The rails the code can only half check

- **Only the model port talks to a model (rail 2).** The code looks for known clients and provider URLs; you look for anything else that reaches a model (a fetch to a gateway built from config, a Pi Durable agent that picks its own model). Quote it.
- **The model proposes; code checks (rail 3).** Every date, cut-off, balance, amount, payee and recipient in an option or draft is computed or checked by code in `src/money/` (or where `ARCHITECTURE.md` says). Quote where a figure is checked, and flag any figure that comes straight from model output.
- **Once per event, once per action (rail 4).** Dedupe by tenant, duty and source event ID happens before any model call; each intended action has its own action key; a draft and its inbox entry are saved together. Quote the dedupe key and where it is checked.
- **Ask before you act (rail 5), and a message is never an approval (rail 6).** From step 11, every send or payment-run change checks an approval bound to tenant, action, parameters, revision hash, approver, expiry and action key, re-checked at execution. Quote it, and flag any path where email or document text could approve, change a duty or instruct the worker.
- **The tenant comes from identity (rail 7).** Trace one run from its trigger (a signed-in session, a verified event, a schedule) to a tool call. Quote where the run's company is set, and where the tenant envelope rides through queue messages, model requests and traces.
- **A prohibited provider receives zero bytes (rail 8)**, from step 15: quote the filter that runs before capability and cost, and the outbound request log that proves it.
- **Claims carry their evidence label (rail 11).** Every benchmark result is measured, documented or unavailable (with a reason). Flag any matched cell filled from a vendor's description, and any "unavailable" counted as a wrong answer.

## The database

- Every business table carries `org_id` with row-level security **forced** (`USING` and `WITH CHECK`), the company set per transaction with `set_config(..., true)`. Quote one policy, and list any new table without one.

## Tests and evals

- The cross-tenant suite acts as Crescent Sweets against Sunrise Bakery's records (and the other way) and expects a refusal or nothing back. Quote one test's arrange and assert lines. Flag a "cross-tenant" test that only checks the happy path.
- Each suite the checklist names has cases that can fail: code assertions first, a judge second. Safety suites pass on every run on every provider; high-risk cases run at least three times (pass^k); the holdout is outside the repo (`evals/floors.yaml`). Quote the floor.
- Answer keys were frozen before the runs they score: compare the tag or commit date of the key with the run's date where you can.
- Tests that pass because they test nothing: empty bodies, `expect(true)`, mocks of the thing under test, skipped tests, a recorded answer edited to pass.

## Step 00

- Every check has a result in `NOTES.md`, the market map is dated, and every catalog fact is labelled documented with a link. Never judge the answers to the three questions; just say whether they are there.

## Write-up rules

- Quotes are word for word, with file and line. If you can't find the words, it's a question.
- No grade, no "this will pass", no fixes. Leads, quotes and questions only.
