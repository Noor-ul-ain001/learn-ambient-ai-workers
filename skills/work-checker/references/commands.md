# The code half's commands

Run every command from anywhere inside the learner's fork (the script finds the fork's root itself, so the step folder or one of its subfolders is fine), with the path to `scripts/check.py` wherever this skill is installed. Add `--save FILE` to keep the report; a saved report ends with a seal, so a later `stepcheck` can tell if it was edited.

## stepcheck STEP [--run] [--live] [--url URL] [--mcp URL]

The check before a commit. It reads the step's README (its **Submission checklist**) and the step's files, and reports in sections:

| Section | What it looks for |
| --- | --- |
| Files and run evidence the step asks for | `NOTES.md`; steps 1 to 19 also `PROMPTS.md`, and `run.md` and `trace.png` (not step 2); and every file or folder the checklist names in backticks (`OUTCOME.md`, `ARCHITECTURE.md`, `benchmarks/scorecard.md`, `evals/floors.yaml`, `src/money/`, `fixtures/reference-day/v1/`, `PILOT.md`, `RUN-IT.md` and so on), found at that path in the step or inside one of its folders |
| NOTES.md | `Route:` (one route), `Hours:` (numbers), a URL naming `ambient-step-NN` (steps 1 to 19), `Models:` (from step 3), a `## Decisions` table with a row marked **Me** (from step 1), a defence video link at steps 4, 9, 15 and 19, and the three reflection lines. The practice record (`Practice: 11 of 14 (...)`, `Missed:`) is reported as a reminder, never a failure |
| Git and the design call | `.dev.vars`, `.env`, `node_modules/`, `.wrangler/`, `.cloudflare/`, `dist/` or `traces/` tracked by git; a lockfile beside each `package.json`; a commit whose message names the design call (`step-NN: design call`), that it changes `NOTES.md` and holds no code, and that code was committed after it; the `step-NN-done` tag; files not committed yet |
| Secrets | Anthropic, OpenAI, Stripe and GitHub keys, webhook secrets, private keys, Cloudflare tokens, Postgres connection strings with a password, and secrets assigned in code or config. Placeholders (`<...>`, `your-...`) are ignored. A key in a git-ignored, never-committed `.dev.vars` or `.env` is reported as in the right place |
| Stack, tenancy and rails (steps 1 to 19) | From `AGENTS.md`: a `package.json` and a `cloudflare.config.ts`; no `wrangler.jsonc`, `wrangler.toml` or `wrangler` dependency; each `cloudflare.config.ts` sets `compatibilityDate`, no `nodejs_compat`, and names `ambient-step-NN`, with no earlier step's name left; Zod 4; the `typecheck`, `test`, `deploy` and (from step 2) `evals` scripts; **rail 2**: no model client (`@earendil-works/pi-ai`, `openai`, `@anthropic-ai/sdk`, `@ai-sdk/*`, `ai` and others) imported and no `AI.run(` or provider URL outside `src/models/`, and a `src/models/` folder; no module-level collection written to (rail 1); a run budget in the code (rail 9); no company or user ID in a tool's input (rail 7); `ARCHITECTURE.md` and `scripts/check-architecture.sh`, which must name `src/models`. From step 4: `FORCE ROW LEVEL SECURITY`, no `BYPASSRLS`, `set_config`. Where the checklist names the cross-tenant suite, a test or eval case that mentions it. Every suite the **Evals:** line names has case files in `evals/cases/<suite>/`, and from step 2 `evals/floors.yaml` exists |
| Exam rules | No question from the mocks in `mocks/` copied into a file the learner wrote (code compares the text; you never read the mocks) |
| Typecheck, tests, evals and architecture (`--run`) | Where the step has a `package.json` and `node_modules`: `npm run typecheck`, `npm test -- --run` and `npm run evals` (recorded answers, no key), each with its exit code and what it said; and `bash scripts/check-architecture.sh`. Never a live model run. Not available in the chat tab |
| The live Workers (`--live`, steps 1 to 19) | Opens each `https://` URL in `NOTES.md` that names `ambient-step-NN` (or each `--url`): it must answer below HTTP 500. If a worker `/mcp` URL is there (or `--mcp`), calls `tools/list` in the 2026-07-28 shape without signing in, one try, 20-second timeout, no secret sent: it must not list tools, must answer 401, and must refuse the token `not-a-real-token`. The sandbox sources Worker's `/mcp` is not called this way: its data is synthetic and read-only. Anything behind sign-in is not tested: `run.md` and `trace.png` cover it |
| Saved checker reports | Any report in the step edited after it was saved |

The rule checks read the code's text, not its meaning: a hit is a lead. A module-level `Map` that only holds constants, or an ID field in a queue envelope rather than a tool's input, is fine once the learner has looked. Comments are ignored.

## rules STEP

Only the stack, tenancy and rails above, for one step.

## secrets FOLDER

Only the secret scan, for any folder (for example the whole fork before the first push).

## selftest

Builds a tiny fork in a temporary folder with planted mistakes (an earlier step's Worker name, `openai` imported outside `src/models/`, `AI.run(` in a duty, Zod 3, a company ID in a tool's input, no run budget, a suite with no cases, no floors file, code committed with the design call, a connection string, a committed `.env`, an edited report, a copied mock question, failing tests, an open MCP endpoint and more) and shows each one is caught, with fake secrets built at run time. Run it the first time the skill is used in a conversation.
