# Step 00 readiness notes

Workers: (not deployed in Step 0)  
Resources: (not deployed in Step 0)  
Models: (pinned in Step 0 provider catalog below)  
Route: On my own  
Hours: in class 0 - at home 2 - total 2  
Defence video: (not required for Step 0)

## What I built and how to run it

Step 0 is a readiness check (no app deployed). I reviewed the bootcamp docs, read the live Duet/Dots product pages (documented, 2026-12-16), inspected my Academy fork at `../learn-ai-native-startup/` (read-only), checked git-ignore rules for secret files, and drafted a provider catalog. No model was called. No app was deployed.

Commands/evidence used (documented):
- `git tag --list "step-*-done"` and `git describe --tags --match "step-*-done" --abbrev=0` in `../learn-ai-native-startup/` (last tag: `step-05-done`).
- Read `venture/toolkit/cloud-afternoon/README.md` and `package.json` in the Academy fork for the cross-tenant test command and pinned versions.
- `git check-ignore -v ...` for `.env` / `.dev.vars` rules.
- Work-checker: `python skills/work-checker/scripts/check.py stepcheck step-00-readiness-check` (see terminal output).

## Decisions

| Decision | Options I considered | Who decided | Why | What would change it |
| --- | --- | --- | --- | --- |
| Use Workers AI as first provider and choose one independent provider through AI Gateway later (recorded as pending choice) | Pick independent provider now / pick during Step 3 | Me | Step 0 only needs a documented catalog and limits plan; I will confirm the exact independent provider/account before Step 3 qualification | If pricing/tool-calling docs or access make another provider better for bookkeeping duties |
| Independent (second) provider: **Groq** through AI Gateway, free tier (2026-12-18) | Groq (free) / Google AI Studio (free, but free-tier content used to improve Google's products) / Mistral (free mode) / OpenAI (paid credit) / Cerebras (30-day trial, card needed) | Me | Free tier, reachable natively through AI Gateway; by default Groq doesn't retain inference data, and I can turn on Zero Data Retention | If the free-tier rate limits are too small for step 3's qualification runs (k ≥ 3), or tool calling or structured output fails through AI Gateway in step 3 |

## Evidence

- Work-checker: `python skills/work-checker/scripts/check.py stepcheck step-00-readiness-check` run on 2026-12-16 (0 exceptions; tag/commit pending until I commit/tag in GitHub Desktop).
- Practice-questions self-test: run on 2026-12-16 (see Skills self-tests below; did not fully pass on this Windows machine).
- Academy fork inspected (read-only): `../learn-ai-native-startup/`, branch `main`, last completed step tag `step-05-done` (`step-05-the-cloud-in-an-afternoon/`).

## The five checks (Step 0 checklist)

1. **Platform you can build on (Academy / Part I route):**  
   - My Academy/Ledger Desk fork path: `../learn-ai-native-startup/`.  
   - Last completed step tag: `step-05-done` (from `git tag --list 'step-*-done'` / `git describe --tags --match 'step-*-done' --abbrev=0`).  
   - Command for cross-tenant tests (from that step's toolkit): `cd venture/toolkit/cloud-afternoon && npm run test:rls` (documented in `venture/toolkit/cloud-afternoon/README.md`). **Result:** Not run in this Step 0 session (no local DB secrets/.dev.vars present in that toolkit; test requires real Neon DB). Last known evidence in fork: step-05 notes/README document the RLS wall and `test:rls` (4 tests) for that step; I will rerun after configuring DB secrets when needed.  
   - Notes: Platform evidence exists through Step 5 (Cloudflare Worker + Neon RLS toolkit). Later Academy steps are not all tagged done in this fork.

2. **Durable worker with evals:**  
   - Route: **Academy route** (not Part II labs 33-34). Academy durable-worker/evals steps (16-19,25) are not tagged done in this fork (last done tag is `step-05-done`).  
   - Commands I ran (tests + golden set from recorded answers): Not run in this Step 0 session (no durable-worker step tagged complete in this fork; no recorded-answers golden-set command identified for a completed durable step).  
   - Golden-set score/result: **N/A (not yet available)** - gap to close before relying on durable-worker/evals readiness for later steps.  
   - Exact pinned versions (from inspected Academy manifests): `agents` = `not present in inspected manifests`, `@earendil-works/pi-durable` = `not present in inspected manifests`, `@earendil-works/pi-ai` = `not present in inspected manifests`. (Inspected: `venture/toolkit/cloud-afternoon/package.json`, `venture/toolkit/tiny-worker/package.json`; no lockfile matches found.)  
   - Gap/plan: complete Academy steps 16-19 and 25 (or the Part II lab route) before Step 1 work that depends on a durable Pi worker/evals. When present, confirm Pi 1.8 with `agents` 0.35+.

3. **Git, GitHub Desktop and coding agent:**  
   - Fork cloned, opened in coding agent session, commit/push refused by rule: **Yes (agent-side rule tested).**  
   - **Permission rule (2026-12-16):** `.claude/settings.local.json` (git-ignored by `.gitignore:26`, never committed) denies `Bash(git commit:*)`, `Bash(git push:*)`, `PowerShell(git commit:*)`, `PowerShell(git push:*)`. **Tested:** agent attempts to run `git push --dry-run` and `git commit --dry-run -m test` were refused by permission rules; nothing was committed or pushed.  
   - **Cloudflare CLI rules (2026-12-16):** same local settings file denies secret-setting commands and asks before deploy/delete/remote D1 actions for `cf`/`wrangler` (Bash/PowerShell). Secret-setting commands were refused in a dry test; deploy-ask rule not yet exercised because no Worker is deployed in Step 0.  
   - Test done (build instructions 1-5): **Partially completed in this workspace session.** Repo is open and inspected; NOTES prepared; commit/tag/push must be done by the learner in GitHub Desktop (agent will not commit/push).  
   - Result: fork shows commit `step-00: readiness check` and tag `step-00-done`? **Pending learner action in GitHub Desktop** (after reviewing this NOTES.md).

4. **Model accounts with spending limits (set before any call):**  
   - **Plans (2026-12-18): I use free usage only, with no paid plan on any provider.**
   - Workers AI: Cloudflare Workers Free plan. The [pricing page](https://developers.cloudflare.com/workers-ai/platform/pricing/) (read 2026-12-18) gives a free allocation of 10,000 Neurons a day, reset at 00:00 UTC; extra Neurons are charged only on the paid plan. With no paid plan, that free allocation is my limit (documented; not yet tested).  
   - AI Gateway: **done 2026-12-18**, created by Claude with the Cloudflare CLI (`cf` 1.1.0) at my request, then checked with `cf ai-gateway gateways list` and `cf ai-gateway policies list`. Gateway `ambient-ledger-desk`: authentication on (required for new gateways, can't be turned off), **BYOK only** (I bring the Groq key; no fallback to Cloudflare's Unified Billing), logs on. Policy "Monthly cap: everyone, all models": actor `company:all`, all models and providers, **$1 a month** (UTC calendar month), alerts at 50% and 90%. The old "Settings → Limits → Spend" is [deprecated](https://developers.cloudflare.com/ai-gateway/features/spend-limits/); [Policies](https://developers.cloudflare.com/ai-gateway/features/policies/) replace it. Caveats from the docs: cost is estimated, a burst can exceed the cap slightly, and requests for models without known pricing don't count toward a budget. Screenshot: [ai-gateway-policy.jpg](ai-gateway-policy.jpg) (Policies tab, no account details). Created in my bootcamp Cloudflare account; the CLI was first signed in to a different account, where the same gateway was created by mistake (cleanup pending).  
   - Independent provider: **Groq (free tier)**. OpenAI's API has no free tier for its GPT-6 models (each model page lists the Free tier as "Not supported", read 2026-12-18), so OpenAI needs paid credit. I had to choose: add a small prepaid credit with a monthly budget set first, or choose another independent provider that has a free tier and is reachable through AI Gateway. **My decision (2026-12-18): Groq, free tier** (see Decisions). On Groq's Free tier no payment method is on file, so nothing can be charged and its rate limits are the cap. Groq's spend limits need the Developer tier ([billing FAQ](https://console.groq.com/docs/billing-faqs)). Groq account exists (2026-12-18). **Measured from my own Limits page, 2026-12-18:** `openai/gpt-oss-120b`, `openai/gpt-oss-20b` and `qwen/qwen3.8-27b` each allow 10 requests a minute, 100 a day, 8K tokens a minute and 200K a day, which matches the docs table. Screenshot: [groq-limits.jpg](groq-limits.jpg). Data Controls, 2026-12-18: **Inference APIs ZDR turned on** (Claude, at my request; confirmed "Enabled" on the page). Global ZDR stays off; Batch and Fine-tuning storage stay on (I don't use them).  
   - `.env`/`.dev.vars` safety check: **Yes, checked 2026-12-16** with `git check-ignore`: `.env`, `.dev.vars` (including inside step folders), `node_modules/`, `.wrangler/`, `.cloudflare/`, `dist/` are ignored; `.env.example` and `.dev.vars.example` are not ignored (as intended). `git ls-files` shows no tracked `.env`/`.dev.vars`/secret-like file, and no `.env*`/`.dev.vars*` files exist in this repo yet. **Note:** `traces/` is not ignored; keep sensitive traces out of the public fork.

5. **Reference products (recorded honestly, no real mail/calendar/bank connected):**  
   - **Claude Duet:** **Unavailable.** Reason: plan. I'm on Claude's free usage, and Duet is "included with Pro, Max, Ultra, and Team plans" ([product page](https://claude.com/product/claude-duet), per `docs/sources-and-versions.md`). Date: 2026-12-18. My matched product-benchmark cells will say "unavailable". No real mailbox, calendar or bank connected.  
   - **OpenAI Dots (optional second):** **Unavailable.** Reason: plan. I'm on ChatGPT's free usage, and Dots is rolling out "to Pro and Business Premium users in eligible markets" ([announcement](https://openai.com/index/introducing-dots/), per `docs/sources-and-versions.md`). Date: 2026-12-18.  
   - If I upgrade a plan later, I'll record it as Available with plan, country and date, using a new test account with synthetic data only.

## Skills self-tests

Run on 2026-12-16, Windows 10, Python 3.12.5, from the fork root. **Neither self-test fully passes on Windows** (script portability issue). **Both pass in WSL** (2026-12-18, see below), which satisfies the checklist item.

- **Work-checker self-test:** `python skills/work-checker/scripts/check.py selftest` -> **57 of 60 passed**. Failed on Windows because the script calls `npm` without shell (`npm.cmd` resolution issue) and reads a UTF-8 report with default cp1252 encoding (`seal` check). Bootcamp-owned script; not modified.
- **Practice-questions self-test:** `python skills/practice-questions/scripts/practice.py selftest` -> **crashed before summary** (`FileNotFoundError` at `answers_file()`), caused by Windows `\` path handling (`/work/` string check). Bootcamp-owned script; not modified.

**Rerun 2026-12-18:**

- Windows (Python 3.12.5): same result, work-checker 57 of 60, practice-questions crashes at the same line. With `python -X utf8` the work-checker crashes earlier (`r.stdout` is `None` when `npm` isn't found), so UTF-8 mode alone doesn't fix it.
- WSL Ubuntu (Python 3.12.3), same fork folder via `/mnt/c/...`:
  - **Practice-questions: 37 of 37 passed.**
  - **Work-checker: 58 of 60 passed.** The two failures (`--run reports a passing typecheck`, `--run runs the evals from recorded answers`) are because WSL has no Node.js installed (only the Windows `npm` shim is on its PATH, and it can't find `node`). Installing Node in WSL should clear them; the seal and path failures from Windows are gone.

**Rerun 2026-12-18, after installing Node.js v26.15.1 (npm 11.21.3) in WSL:** **work-checker 60 of 60 passed**, practice-questions 37 of 37 passed. Both bootcamp skills pass their self-tests in WSL. (Node is in `~/.local/node`; `libatomic1` was unpacked from Ubuntu's package into `~/.local/node/lib` with a small `node` wrapper, because `sudo` wasn't available to the agent.)

Next action: open an issue on the bootcamp repo about the Windows failures (`npm.cmd` without `shell=True`, cp1252 default encoding, `/work/` path check in `answers_file()`).

## One paragraph (your words)

Small shop owners using Ledger Desk would value a worker that watches bills unasked most when they are busy running the business and miss due dates. For Sunrise Bakery, Nadia would benefit because the worker can notice supplier invoices, bank balance risks, and payroll deadlines early, then prepare a clear draft or decision for her and Imran. That saves time, avoids late fees or missed payments, and keeps a human approval step before any risky action.

## Practice

(Record practice question runs here if you used the practice-questions skill; optional for Step 0.)

## Reflection

- What I learned: I learned that this bootcamp is about making Ledger Desk an ambient worker with clear rails: the app keeps commitments, only the model port talks to models, and risky actions need approval.
- What was hard, and how I got past it: It was hard to separate what is documented from what I personally verified (accounts, limits, and product access). I got past it by checking local files/git evidence, reading the official pages, and marking unverified items honestly.
- What I will learn next on my own: I will confirm my model-provider accounts/spending limits and practice running the Academy tests/evals so Step 1 starts from verified evidence.

## Market map: functions offered by Claude Duet and OpenAI Dots (read from live pages)

- **Source doc consulted:** `docs/the-always-on-shift.md` (product facts read on vendor pages 13 December 2026; quotes noted there as 15 December 2026 context).
- **Live pages read (this session):**
  - Claude Duet: https://claude.com/product/claude-duet (read 2026-12-16)
  - OpenAI Dots: https://openai.com/index/introducing-dots/ (read 2026-12-16)

| Function (from live pages / doc) | Claude Duet (documented) | OpenAI Dots (documented) | Ledger Desk (this bootcamp): step/part or coverage gap | Date read |
|---|---|---|---|---|
| Proactive/always-on work from connected context | Runs tasks proactively in background from connected apps/context (doc + live page). | Works in background for days using context and instructions (live page). | Built across duties/triggers/record/inbox: steps 1,4,5,6,7,8,9. | 2026-12-16 |
| Own cloud computer/browser; inspect/steer | Own computer in cloud; can inspect/steer/take over browser (live page/doc). | Own cloud computer/browser; can inspect work (live page). | Browser: step 13. Computer: step 14. Serverless runtime difference: see `docs/serverless-vs-always-on.md`. | 2026-12-16 |
| Where it lives / channels | Duet app surfaces (web/iOS/Android/Mac) per live/doc. | Inside ChatGPT and Slack/Teams (live page). | Inbox/work list in MCP App + WhatsApp alerts (step 8). Vendor multi-surface UX beyond that is a coverage gap. | 2026-12-16 |
| Model(s) / model choice | Runs on Claude Opus 5.5 by default (live/doc). | Powered by GPT-6 Astra; can draw on different models (live page). | Model port + two providers + switch/routing/league: steps 3,15,16. | 2026-12-16 |
| Connectors / apps | Connectors/apps ecosystem (live page/doc). | Plugins connect to apps; user chooses access (live page). | Sandbox MCP sources in steps 1+; real connector setup is later/learner-specific. Coverage gap vs vendor connector breadth. | 2026-12-16 |
| Ask before acting / rules | Rules and approval before important actions (live/doc). | Built-in rules + custom rules; sensitive tasks may always require user (live page). | Deny-by-default, approvals bound to exact revision, standing grants, sandbox-only actions: steps 10,11,12. | 2026-12-16 |
| Independent safety check | Classifier/safety check described in doc/product materials. | Auto-review checks actions against instructions/rules/safety (live page). | Code checks + authorize + eval gates (steps 4,11,12). Vendor-style independent classifier product is not replicated. | 2026-12-16 |
| Sensitive actions / off-limits | Limits described in docs (verify live support page for details). | Some sensitive tasks always stay with user (live page). | No real money until pilot; sandbox sends/payments only; rails enforce approvals (steps 10-12,19). | 2026-12-16 |
| Memory/feedback/deletions | Claude memory/skills/connectors context (doc/live). | Learns from feedback/preferences with controls (live page). | Corrections with scope/provenance/expiry/deletion path: step 9. | 2026-12-16 |
| Activity/tasks visibility | Tasks/channels style UX (doc). | Activity view including background work (live page). | Inbox shows running/waiting/done/blocked with drill-down: step 8. | 2026-12-16 |
| Hand-off to coding agents / other work | Can message Claude Code sessions/projects (doc). | Can manage/start tasks in Codex/ChatGPT Work (live page). | **Coverage gap** (not built in this bootcamp). | 2026-12-16 |
| Availability/plans | Pro/Max/Ultra/Team; availability details on product/support pages (live page; verify support page for country exclusions). | 14 Dec 2026 update states global availability incl. EEA/UK/CH for listed plans (live page). | N/A for product build; record personal access honestly in Step 0. | 2026-12-16 |

**Changed vs `docs/the-always-on-shift.md` (checked 2026-12-16):** OpenAI Dots live page shows a 14 Dec 2026 update with broader/global availability than the older note in `docs/the-always-on-shift.md`. Claude Duet live page did not show the EEA/UK/CH exclusion in the excerpt I fetched; verify the linked support page before treating exclusion as current.

## My three answers (in my own words)

1. A chat assistant waits for me to ask a question and mostly answers in the moment. An always-on agent/worker has standing duties, so it can start work when a schedule or event happens, not only when I type. Its state lives in the app's records (duties, tasks, approvals, history), not just in chat context. "Asks before what matters" means it can prepare work on its own, but before a risky action like sending a message or making a payment it must stop and get the right approval.
2. For Sunrise Bakery, the worker may watch the mailbox and bank feed and prepare a draft reminder for Metro Flour invoice MF-2291, but it must pause before sending that message to the supplier. It may also notice payroll risk after the oven repair and draft a payment plan, but it must pause before taking any payment action. An approval tied to an exact revision protects Nadia because the approval only applies to that exact tenant, action, parameters, and revision; if the numbers or draft change, the old approval cannot be reused.
3. "The model can change" means the worker can switch models/providers but keep the same duties, records, tools, and approval rules. "Runs anywhere" means the software can be deployed in different environments. Even if I swap providers tomorrow, the rails must still hold: only `src/models/` talks to a model provider, and customer data/policy rules still apply (including "prohibited provider receives zero bytes" and no unapproved consequential action).

## Provider catalog (draft, documented)

> Documented only. No model calls were made. "Tool calling" and "structured output" are marked unconfirmed where the fetched pages did not state them.

### Provider 1 - Cloudflare Workers AI (first provider)

- **Documented role (this bootcamp):** First provider via the `AI` binding; only `src/models/` may call a model provider/client.
- **Sources (read 2026-12-16):**
  - https://developers.cloudflare.com/workers-ai/platform/pricing/
  - https://developers.cloudflare.com/workers-ai/models/
- **Date read:** 2026-12-16.

| Model ID (Workers AI) | Listed input $/M tokens (documented) | Listed output $/M tokens (documented) | Tool calling (docs say?) | Structured output (docs say?) | Date read + links |
|---|---:|---:|---|---|---|
| `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | $0.293 | $2.253 | Yes, function calling (model page) | Yes, listed on the JSON Mode page | Documented, read 2026-12-18: [model page](https://developers.cloudflare.com/workers-ai/models/llama-3.3-70b-instruct-fp8-fast/), [JSON Mode](https://developers.cloudflare.com/workers-ai/features/json-mode/). 24k context window |
| `@cf/openai/gpt-oss-120b` | $0.350 | $0.750 | Yes, function calling (model page) | Not listed on the JSON Mode page (unconfirmed; test in step 3) | Documented, read 2026-12-18: [model page](https://developers.cloudflare.com/workers-ai/models/gpt-oss-120b/). 128k context |
| `@cf/mistralai/mistral-small-3.1-24b-instruct` | $0.351 | $0.555 | Yes, function calling (model page) | Not listed on the JSON Mode page (unconfirmed; test in step 3) | Documented, read 2026-12-18: [model page](https://developers.cloudflare.com/workers-ai/models/mistral-small-3.1-24b-instruct/). 128k context |

Note: the JSON Mode page (modified 2026-09-14) says Workers AI can't guarantee a schema is met and returns `JSON Mode couldn't be met`, and that JSON Mode doesn't support streaming. Code must still validate every output with Zod.

### Provider 2 - Independent provider: Groq (chosen 2026-12-18; see the Groq section below)

- **Name:** Groq via Cloudflare AI Gateway. OpenAI was my first plan but needs paid credit; its rows below are kept for reference only.
- **Role:** Second provider for qualification/switch/benchmark steps (Steps 3, 15-16), with credentials in AI Gateway/secrets and never in repo files.
- **Date read:** 2026-12-16 (gateway docs context); model rows filled from OpenAI's docs on 2026-12-18.

**Changed 2026-12-18:** my earlier candidates (`gpt-4.1-mini`, `gpt-4.1`, `o4-mini`) are not on OpenAI's current pricing pages ([pricing](https://openai.com/api/pricing/), [API pricing](https://developers.openai.com/api/docs/pricing)); the featured models are the GPT-6 family. Current candidates, all documented:

| Model ID (candidate) | Listed input $/M tokens | Listed output $/M tokens | Tool calling (docs say?) | Structured output (docs say?) | Notes (documented, read 2026-12-18) |
|---|---:|---:|---|---|---|
| `gpt-6-luna` | $0.10 | $0.50 | Yes (`function_calling`); on Chat Completions only with `reasoning_effort: none`, otherwise use the Responses API | Yes (`structured_outputs`) | "Most efficient model for focused, high-volume tasks". [Model page](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| `gpt-6.1-terra` | $1.00 | $5.00 | Yes; tool calling requires the Responses API | Yes | [Model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| `gpt-6.2-sol` | $2.00 | $10.00 | Yes | Yes | "Go-to model for everyday work"; rejects reasoning effort `none`. [Model page](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |

Prices are Standard, under 272K input tokens (above that: 2x input, 1.5x output). Batch and Flex are 50% of Standard. OpenAI's pricing FAQ says a monthly budget can be set in billing settings, with a possible delay in enforcement, so the limit is a backstop, not the run budget. Not yet checked: which of these AI Gateway routes for OpenAI today (check before step 3).

### Free independent provider options (documented, read 2026-12-18; I chose Groq)

AI Gateway supports these providers natively ([list](https://developers.cloudflare.com/ai-gateway/usage/providers/)). What each vendor's own page says about free use:

- **Google AI Studio (Gemini API):** free tier with "Free of charge" input and output on `gemini-4-hydrogen`, `gemini-3.8-flash` and `gemini-3.5-flash-lite` (not `gemini-4-carbon` or `gemini-4-neon`). The free tier says "Content used to improve our products": acceptable for synthetic data only, never for the step 19 pilot. Rate limits not yet read. [Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- **Groq:** the rate-limits page lists small limits (for example `openai/gpt-oss-120b` and `qwen/qwen3.8-27b`: 10 requests a minute, 100 a day, 8K tokens a minute, 200K a day) and offers an upgrade to a Developer plan for more, but the page also calls these the Developer plan's base limits. Check my own Limits page after signing up. Note: `gpt-oss-120b` is also on Workers AI, so it would be the same model on a different provider. [Rate limits](https://console.groq.com/docs/rate-limits)
- **Mistral AI:** docs describe a "Free mode" plan beside Pay-as-you-go, with limits on the usage page; free-mode limits and data terms not yet read. [Usage and limits](https://docs.mistral.ai/admin/billing-usage/usage-limits)
- **Cerebras: not free.** A $5 Free Trial needs a verified payment method and expires after 30 days; its FAQ says there is no permanently free tier. [Rate limits](https://inference-docs.cerebras.ai/support/rate-limits)
- **OpenAI: not free** (see above).

### Groq: my independent provider (documented, read 2026-12-18)

- **Through AI Gateway:** replace `https://api.groq.com/openai/v1` with `https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id}/groq`, or use the OpenAI-compatible endpoint with `"model": "groq/{model}"` ([AI Gateway: Groq](https://developers.cloudflare.com/ai-gateway/usage/providers/groq/)). In this bootcamp, the key lives in AI Gateway or Worker secrets, never in the repo.
- **Free tier:** the Billing FAQ mentions a Free tier and an upgrade to the Developer tier, which needs a payment method ([billing FAQ](https://console.groq.com/docs/billing-faqs)). The rate-limits page shows small per-model limits (10 requests a minute, 100 a day for the models below), but calls them the Developer plan's base limits, so my own Limits page is the real number.
- **Data:** by default Groq doesn't retain inference inputs or outputs, except up to 30 days for reliability or abuse investigations; Zero Data Retention turns that off; data it does keep is stored in the US ([Your data](https://console.groq.com/docs/your-data)).

| Model ID (candidate) | Tool calling | Parallel tool calls | Structured output | Notes |
|---|---|---|---|---|
| `qwen/qwen3.8-27b` | Yes | Yes | Yes, strict mode | Not on Workers AI, so a real second model, not just a second host |
| `openai/gpt-oss-120b` | Yes | No | Yes, strict mode | Same model as `@cf/openai/gpt-oss-120b` on Workers AI: shows a provider switch with the model held constant |
| `openai/gpt-oss-20b` | Yes | No | Yes, strict mode | Smaller and faster; a candidate for classification |

Sources: [tool use](https://console.groq.com/docs/tool-use/overview), [structured outputs](https://console.groq.com/docs/structured-outputs), read 2026-12-18. Strict mode requires every field to be required and `additionalProperties: false`, which matters for Zod schemas. Paid per-token prices not read (I'm on the free tier). **Measured in step 3, not before:** whether tool calls and strict structured output survive the trip through AI Gateway, and whether 100 requests a day is enough for qualification runs with k ≥ 3.

**Reminder:** No model calls made. Before any call: set spending limits, confirm provider choice, and keep credentials in `.dev.vars`/secrets/AI Gateway (not in git).
