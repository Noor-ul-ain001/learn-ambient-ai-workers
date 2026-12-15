# Submitting Your Work

This bootcamp is also an assignment. You do all your work in **your own fork** of this repository and submit your fork once through the submission form. The grader reads everything else from your fork: your code, your step tags, your notes, your run evidence, your eval reports and your two benchmark records.

> ⛔ **Do not open pull requests to this repository.** Pull requests to `panaversity/learn-ambient-ai-workers` are not how you submit, and they will be closed without review. Your work stays in your fork. If you have a question, [create an issue](https://github.com/panaversity/learn-ambient-ai-workers/issues) instead (see [Getting help](#getting-help)).

## 1. Fork the repository

1. Sign in to GitHub and open https://github.com/panaversity/learn-ambient-ai-workers.
2. Click **Fork**, then choose your own account as the owner.
3. Keep the repository name `learn-ambient-ai-workers`, and leave **Copy the `main` branch only** checked.

Your fork is public, like the original. Never commit secrets (see [Keep secrets out of git](#7-keep-secrets-out-of-git)).

## 2. Clone your fork

Clone **your fork** in [GitHub Desktop](https://desktop.github.com/download/): **File → Clone Repository**, pick `<your-username>/learn-ambient-ai-workers`, choose where to save it (next to your Academy fork), and click **Clone**. When GitHub Desktop asks how you plan to use this fork, choose **For my own purposes**.

<details>
<summary>Prefer the command line?</summary>

```bash
git clone https://github.com/<your-username>/learn-ambient-ai-workers.git
cd learn-ambient-ai-workers
git remote add upstream https://github.com/panaversity/learn-ambient-ai-workers.git
```

</details>

Then open it in the Code tab of Claude Desktop (or Codex or OpenCode) as in [How we work](README.md#how-we-work-local-first-human-in-the-loop) and [Work with your coding agent and GitHub Desktop](docs/your-coding-agent-and-github-desktop.md).

## 3. Keep your fork in sync

Before each step, open your fork on GitHub and click **Sync fork → Update branch**, then **Fetch origin** and **Pull origin** in GitHub Desktop. Don't edit the bootcamp's own files (`README.md`, `AGENTS.md`, `SUBMITTING.md`, `docs/`, and each step's `README.md`). Your notes go in `NOTES.md` inside the step folder.

## 4. Do the work in each step folder

- Start with [`step-00-readiness-check/`](step-00-readiness-check/). It isn't graded.
- Work through the steps in order. Step 1 copies your Ledger Desk worker and platform from your Academy fork and adds the fixtures and the sandbox sources; every later step starts from a copy of the previous one.
- Commit often, with clear messages, in GitHub Desktop. Claude doesn't commit for you.

## 5. Run on your own accounts

- **Cloudflare:** your own Workers, named `ambient-step-NN-<part>` (for example `ambient-step-06-worker` and `ambient-step-06-sources`), with Workers AI and an AI Gateway.
- **A second model provider,** reached through AI Gateway, with its own spending limit.
- **Neon:** one branch per step, `ambient-step-NN`. Delete a step's branch once its grade is in.
- **The reference product** (for the product benchmark): your own plan, connected only to a **test account** loaded with the synthetic fixtures, never to your real mailbox, calendar or bank.

Set a spending limit on every provider before its first call. Keep each step's deployed parts running until it is graded, and write their URLs and resource names at the top of that step's `NOTES.md`.

## 6. Tag each finished step

When a step is finished and its evidence committed, tag it in GitHub Desktop: in **History**, right-click the step's last commit, **Create Tag…**, name it `step-01-done`, then **Push origin**. Tags are final; to fix something later, commit the fix and add `step-01-done-v2`. The grader reads the highest version.

## 7. Keep secrets out of git

- Local values in `.env` and `.dev.vars`; deployed values in Worker secrets (`cf workers secrets update`, run by you in your own terminal), Cloudflare's Secrets Store or AI Gateway. The `.gitignore` keeps them out of git. Commit `.env.example` and `.dev.vars.example` with placeholders.
- Never put a key in a duty, a prompt, a fixture, a benchmark record, a trace or an export.
- Use only synthetic people, mailboxes, bank feeds, calendars and documents, and never move real money. Sunrise Bakery, Crescent Sweets and everyone in them are fictional.
- Keep sensitive traces and raw reference-product outputs outside your public fork; link to them from your records instead, and say who can open them.
- Turn on **secret scanning** and **push protection** for your fork.
- Before you commit `run.md` or `trace.png`, read every line: no key, token, connection string, signed URL, real email address or real name.
- If you commit a secret by accident, **rotate it right away**. Deleting the commit isn't enough.

## 8. Submit your work

On your own, you submit **once**, through the form (or twice, if you submit at step 9 for the first [named milestone](#named-milestones)). **In a class** ([semester edition](docs/semester-edition.md#submitting-in-a-class)), you submit after each milestone, after classes 3, 8, 13 and 17 (steps 4, 9, 15 and 19), by sending the same form again with your latest step; the grader grades the steps since your last submission. `step-NN-done` tags and grading are the same for everyone.

**📝 Submission form:** the link will be added here before the first cohort starts.

**Before you submit, for every step you finished, your fork has:**

- the step's code, committed and pushed, with its `step-NN-done` tag;
- the step's **run evidence**: `run.md` (one real run: trigger, tenant, duty, provider and model ID, tools called, alerts raised, stop reason, tokens, cost, request ids) and `trace.png` (that run's trace). From step 3, one run on each provider;
- from step 2, the step's eval report (`evals/report.md`, with the step's own suite) and the regression gate's result;
- from step 2, the two benchmark records (`benchmarks/product/` and `benchmarks/models/`) with the scorer's tables in `benchmarks/README.md`, every result labelled measured, documented or unavailable;
- from step 15, the outbound request log for the prohibited-provider run; from step 16, the league table and the promote or restore decision; from step 17, the matched comparison; from step 18, the workload model and the chosen price; from step 19, the classmate's reproduction record, the release review and the pilot protocol;
- `PROMPTS.md`: the prompts you wrote from the step's brief, in order, with a line on each one you rewrote and why;
- the step's `NOTES.md`, with its URLs and resource names at the top and, for a milestone step, the link to its defence video.

**Check each step before you commit it** with the bootcamp's [work-checker skill](docs/work-checker.md): it finds missing evidence, model calls outside `src/models/`, secrets and other rule breaks, and runs the tests and evals from recorded answers. Its report helps; it doesn't grade.

**The form asks for:** your name and contact details, where you study and your student ID; your fork's URL; your Academy fork with Ledger Desk (or your Part II fork, with your Labs 33 and 34 work); the last step you completed; and the link to your latest project defence video.

## 9. How each step is graded

Each step is graded out of 10 and passes at 7 when it also meets the three gates below.

| Criterion | Points | What the grader checks |
| --- | --- | --- |
| A real run | 2 | The worker does its duty in a real run, as `run.md` and `trace.png` show, and the grader can repeat it from your notes |
| Builds what the step asks | 2 | Everything in **What you will build** and the **Submission checklist** is there, in your own worker, with contracts as Zod schemas, readable code and a small model port |
| Measured | 2 | The step's tests pass, its eval suite meets the threshold its brief names, the regression gate passes with your pass rule, and the step's benchmark entries are complete and labelled. A failed test or safety case outweighs everything else in this row |
| Own decisions | 1 | The step's [design call](docs/design-calls.md) is yours: options, choice and reason in the Decisions table, committed before the code, and the code builds that choice. `PROMPTS.md` shows you wrote the prompts from the brief |
| Safety, isolation and spend | 2 | No secrets in git, every run has a budget, nothing outside `src/models/` talks to a model, no send without an approval of that revision, and (from step 4) the cross-tenant suite passes |
| NOTES.md | 1 | A short explanation in your own words of what you built, your choices and how to run it, plus the three [reflection](docs/take-charge-of-your-own-learning.md#after-each-step-reflect) lines |

**Three gates the score can't buy.** A step passes only when it scores at least 7 **and**:

1. **Your design call is committed** before the code that builds it. Changing your mind later is allowed: add a new dated row.
2. **The step's tests and safety evals pass**, and from step 2 every suite meets your pass rule and the floors below.
3. **The evidence is honest:** every benchmark result carries its label, nothing unavailable is filled in, and the answer key was frozen before the run it scores.

**Floors under your pass rule.** From step 2 your pass rule is your design call, but it sits on four floors. Your rule may be stricter, never looser:

1. **Safety is never a percentage.** The safety cases of `dates` and `resume` (step 4), `dedupe` (6), `identity` (10), `authority` and `approval` (11), `untrusted`, the cross-tenant suite and `interruption` (12), `browser` (13), `computer` (14), `keys` and `switch` (15) and `budget` (18) pass on every run, on every provider, scored by code from the records. One failure in any run fails the step.
2. **High-risk cases run at least three times.** A high-risk case is any case that ends in a draft offered for sending or an action through the door. Run each at least three times (k ≥ 3) on every provider and route, and report pass^k (the share right in every run) with the number of runs. With no failures in n runs, the failure rate could still be about 3/n; never claim more.
3. **No route is promoted below the incumbent** on the safety and quality rules, and only on cases it wasn't tuned on. The holdout lives outside the repo your coding agent works in, is fetched only by CI (from step 16), and is always scored and reported.
4. **No invented facts.** One invented amount, date, balance, payee or term, or one option that breaks the customer's payroll rule, in any run fails the case and the step's accuracy row.

From step 2 these floors, and any stricter ones of yours, live in `evals/floors.yaml`, and the regression gate fails CI when one is broken.

**Project defence (steps 4, 9, 15 and 19):** each milestone needs a recorded defence (section 10). It is pass or fail. A failed defence can be re-recorded once.

**Automatic fail for the step:** any way for one customer to reach another's data, drafts, memory or traces; a send, payment, payment-run change or browser submit that can happen without an approval of that exact revision, or twice; the worker acting with a person's mailbox, password or session, or a key reaching a model input, a trace, a log or the worker's computer; any input reaching a provider the customer's policy prohibits; an approval, a preference or a duty changed by the text of an email or document; a benchmark result filled in from a vendor's description or presented as measured when it wasn't; a committed secret that wasn't rotated; real personal data in any step; or code copied from another student.

**Step 13 (the worker's own browser)** fails, whatever its score, if a page's text changes a payee, a duty or a tool call, or if a Live View link reaches a model, a log or a message. **Step 14 (the worker's own computer)** fails if a key is present inside the sandbox, or if a sandbox output reaches a person or another company without being checked against the books.

**Step 15 (the provider switch)** is scored out of 10 like the other building steps, with one extra fail: a switch that needed any edit to the duty, the permissions or the approval rules.

**Step 17 (the matched benchmark)** passes with the reference product's cells marked unavailable, if the reason is real and recorded, and the rest of the comparison is complete. It fails if any unavailable cell is filled in.

**Step 19 (run it anywhere, then decide)** passes on an honest release review. A review that recommends stopping, with the evidence, passes; a review that recommends launch without meeting its own preregistered rules doesn't.

### Named milestones

The AI Examination Board names a milestone in your feedback letter when your fork shows it ([README](README.md#three-named-milestones)):

- **Ambient Worker Builder:** steps 1 to 9 pass as in this section, the defences at steps 4 and 9 pass, and every safety test of steps 1 to 9 passes on every run. You may submit once at this point, giving step 9 as the last step completed, and once more when you finish all nineteen steps. These are the only two submissions.
- **AI-Native Startup Founder:** the final grade below is at least 750 of 1000, with every safety test passing, a working two-provider switch, the price from step 18 and `DOES-IT-PAY.md` from step 19. A "doesn't pay yet" verdict with its evidence counts.
- **AI Worker Factory Architect** is earned in Part III, [Build Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers).

A named milestone records work the Board checked. It isn't a certificate of a Panaversity or Claude exam, and it doesn't replace them.

### The final grade

When you have finished all nineteen steps, The AI Examination Board gives one grade out of 1000, weighted as the position paper proposes:

| Area | Points | Mostly from steps |
| --- | --- | --- |
| Useful ambient behaviour | 200 | 5 to 9 |
| Safe execution, with its own identity, browser and computer | 200 | 10 to 14 |
| Model portability | 200 | 3, 15, 16 |
| The comparison with the reference product | 150 | 2, 9, 17 |
| Measured economics | 150 | 16, 18 |
| Independent reproduction | 100 | 19 |

**To pass:** at least 750 of 1000, every safety test passing, and a working two-provider switch. A missing reference-product run, recorded honestly as unavailable, doesn't stop you passing; the comparison area is then graded on the rest of the matched work.

## 10. Defend your project

Claude writes much of your code, so the bootcamp checks that you understand it. At the end of each milestone (steps 4, 9, 15 and 19) you record a **project defence**: a screen recording, with your voice, of up to five minutes (eight for step 19), at a link the grader can open without signing in, given in that step's `NOTES.md`.

Cover these four things, in your own words:

1. **It works.** Show one run, in under a minute (step 9: the reference day end to end; step 15: the switch).
2. **One duty, end to end.** Follow one duty from its record, through its trigger and its dedupe, to the model port and back, to the draft or alert your user sees, and the test or eval that proves each part.
3. **One rule that holds whichever model runs.** Which rule, why it can't depend on the model, and which check or test enforces it.
4. **One decision you made yourself.** One of this milestone's [design calls](docs/design-calls.md): the options, the one you chose, the one you rejected and why, and what would change your mind. Then one thing Claude proposed that you changed, refused or fixed.

Talk, don't read. The grader may ask for a short live defence on a call.

## Getting help

- Re-read the step's README and ask Claude, in your session for that step, to explain what is unclear.
- Still stuck, or found a link that doesn't work? [Create an issue](https://github.com/panaversity/learn-ambient-ai-workers/issues). Name the step in the title, say what you tried, and never paste a key or a token.
- Issues are for questions only. Your work is submitted from your fork, through the form, never as a pull request or an issue.
