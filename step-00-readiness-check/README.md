# Step 00: Are You Ready? Readiness Check

This bootcamp makes Ledger Desk's worker ambient, on the platform you built in the Academy. Before step 1, check the five things every later step assumes: Ledger Desk's multi-tenant platform, its durable worker on Pi Durable with evals you can run, your Git, GitHub Desktop and coding-agent set-up, model accounts with spending limits, and an honest record of whether you can reach the reference product for the product benchmark. This is a self-check, not a module. Each check has a short test. If you pass, skip its reading. If you don't, it sends you to the exact place that teaches it. You finish by setting up your fork, pinning your provider catalog and recording your results in `NOTES.md`.

> 🚀 **For your venture:** for Ledger Desk, a shop owner like Nadia at Sunrise Bakery has heard that a big AI lab now sells a proactive assistant inside a plan she may already pay for. Before she lets Ledger Desk watch her bills and bank balance on its own, she wants to know what you can already build, and whether you will compare it with that product honestly.

> 🎓 **In a class?** This step is part of **class 1 of 17**, with step 1. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan and the brief. In class: instructions 1 to 4. At home: instructions 5 and 6 and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## How it works

1. **Set up.** Fork and clone this repo and open it in the Code tab of Claude Desktop ([Build it with Claude](#build-it-with-claude), instructions 1 and 2).
2. **Take the five checks below**, one at a time.
3. **Save your results** in `NOTES.md`, then commit, tag and push in GitHub Desktop.
4. **Close any gaps** with the reading or the program listed under each check you didn't pass.

| Check | Where to study | Time if you don't pass |
| --- | --- | --- |
| [1. A platform you can build on](#1-a-platform-you-can-build-on) | Academy steps 20, 21, 22 and 30, or Part I | 40 to 90 hours |
| [2. A durable worker with evals](#2-a-durable-worker-with-evals) | Academy steps 16 to 19 and 25, or book Labs 33 and 34 after Part II | 20 to 60 hours |
| [3. Git, GitHub Desktop and your coding agent](#3-git-github-desktop-and-your-coding-agent) | The Academy's Step 00 | 1 to 2 hours |
| [4. Model accounts with spending limits](#4-model-accounts-with-spending-limits) | Book 32.3, 35.4 | 1 hour |
| [5. The reference products, recorded honestly](#5-the-reference-products-recorded-honestly) | [Sources and versions](../docs/sources-and-versions.md) | 30 minutes |

## The five checks

### 1. A platform you can build on

**You're ready if** Ledger Desk runs on Cloudflare Workers with Better Auth sign-in with organizations and roles (owner, accountant, viewer), its books on Neon with forced row-level security, a passing cross-tenant suite, an MCP connector and MCP App that work in Claude and ChatGPT, and its WhatsApp channel: the Academy to step 30 or later (its steps 20, 21, 22 and 30), ideally to the capstone. On the Part II route, [Part I](https://github.com/panaversity/learn-mcp) to step 10 and your accounts payable desk stand in for it. If you already made a Domain Switch Fork after Part I, your Ledger Desk fork is still the one this bootcamp builds on; your own company comes after Part III.

**Test.** Open that fork, find its highest `step-NN-done` tag, and run that step's cross-tenant tests. You pass if they pass.

**If not:** finish those steps first. Step 1 copies these parts in; there is no shortcut.

### 2. A durable worker with evals

**You're ready if** Ledger Desk has a worker on Pi Durable in a Durable Object, one object per conversation, that waits for a person without paying for the wait and never repeats an action, and an eval runner with a golden set you can run from recorded answers:

- **From the Academy:** steps 16 to 19 (the foundation, the durable worker, Workflows and the monthly close) and step 25 (measure before launch); step 29 if you already route between models.
- **From Part II:** the book's [Lab 33](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/lab/) and [Lab 34](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/lab/), done in your own repo, plus your Part II eval runner.

**Test.** Run your worker's tests and golden set from recorded answers and write the score in `NOTES.md`. Then name the exact versions of `agents`, `@earendil-works/pi-durable` and `@earendil-works/pi-ai` it pins. You pass if both run and Pi is 1.8 with `agents` 0.35 or later (see [sources and versions](../docs/sources-and-versions.md); an older Pi is upgraded in step 1, once, and can't be rolled back).

**If not:** do those Academy steps or labs first.

### 3. Git, GitHub Desktop and your coding agent

**You're ready if** you can fork, clone, read a diff, commit, tag and push in GitHub Desktop, and work in the Code tab of Claude Desktop (or Codex or OpenCode), one session per step, with a permission rule that refuses `git commit` and `git push`.

**Test.** Do build instructions 1 to 5 below. You pass if your fork's GitHub page shows the `step-00: readiness check` commit and the `step-00-done` tag, and Claude made neither.

**If not:** use [the Academy's Step 00](https://github.com/panaversity/learn-ai-native-startup/tree/main/step-00-readiness-check) and [How we work](../README.md#how-we-work-local-first-human-in-the-loop).

### 4. Model accounts with spending limits

**You're ready if** you have Workers AI on your Cloudflare account, an AI Gateway, and an account with **one independent model provider** you can reach through AI Gateway (not another model on Workers AI), each with a spending limit or budget alert set **before its first call**. Every key lives in a git-ignored `.env` or `.dev.vars`, or in AI Gateway, and nowhere else.

**Test.** Show each limit in its dashboard (a screenshot without account numbers in `NOTES.md` is enough), and ask Claude to check that `.env` and `.dev.vars` are git-ignored and that the example files hold only placeholders.

**If not, read:** [32.3 The model is the biggest bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-model-is-the-biggest-bill/) and [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/), then set the limits.

### 5. The reference products, recorded honestly

**You're ready if** you can say what Claude Duet and OpenAI's Dots do and which of those functions you will build, and you know whether you can run Duet (the reference product) and Dots (an optional second reference) for the product benchmark, and you have written that down with the date, your plan and your country, **without** connecting it to your own mailbox, calendar or bank.

**Test.** Read [The always-on shift](../docs/the-always-on-shift.md) and [sources and versions](../docs/sources-and-versions.md#the-reference-product-claude-duet), then check your own access to each on its product page or in your account. Record one of, for each:

- **Available:** your plan, your country, the date, and a new test account (mail, calendar and a folder for the bank CSVs) you will load with synthetic data in step 2, never your real one or a real bank;
- **Unavailable:** the reason (plan, country), and the date. That is a complete answer: your matched cells will say "unavailable", and you can still pass every step.

**If not:** you can't fail this check; you can only leave it unrecorded. Record it.

## Why this step matters

An ambient worker reads a shop's mail and bank feed and acts while the owner is busy. Every gap you find now (a key in a prompt, a missing spending limit, a cross-tenant test that doesn't run) would become a risk to a real person later. And the product benchmark is only honest if you write down what you can and can't compare before you start.

## What you will build

Your fork, cloned and open in the Code tab of Claude Desktop (or Codex or OpenCode) with commits and pushes refused; `step-00-readiness-check/NOTES.md` with each check's result, your platform's last step and cross-tenant result, your worker's Pi versions and golden-set score, your spending limits, your reference-product access record, a first **provider catalog** (the two providers and the model IDs you expect to try, with the date), and the plan for any gap.

## Prerequisites

- The [README](../README.md), especially [Who it is for](../README.md#who-it-is-for)
- [The ambient worker](../docs/ambient-worker.md), read once end to end

## Build it with Claude

> 🧭 **Work with the [Panaversity AI Method](../docs/panaversity-ai-method.md).** In this step, do just its first-time version: write a "Done when" sentence, give Claude a short brief, check the result and commit it yourself. This is the only step with prompts to paste. From step 1 on, each step gives you a brief and you write your own prompts ([how](../docs/writing-your-own-brief.md)).

**1. Fork, clone and open it.** Fork [panaversity/learn-ambient-ai-workers](https://github.com/panaversity/learn-ambient-ai-workers) and clone your fork in GitHub Desktop, into the same parent folder as your Academy fork (`learn-ai-native-startup`). Open it in the Code tab of Claude Desktop (or Codex or OpenCode) and follow [Set up once](../docs/your-coding-agent-and-github-desktop.md#set-up-once), including the set-up prompt that refuses `git commit` and `git push`.

**2. Start a session for this step.**

```text
Read AGENTS.md and docs/ambient-worker.md. In two short paragraphs, tell me what this bootcamp will ask of my platform and my worker, and which of the five readiness checks in step-00-readiness-check/README.md you can help me test from my files. Don't change any file.
```

Your fork also brings the bootcamp's two skills, in `.claude/skills/` for Claude Code and `.agents/skills/` for Codex: the [work-checker](../docs/work-checker.md), which checks a step before you commit it, and [practice-questions](../docs/practice-questions.md), which asks you a step's questions one at a time and runs the mocks as timed sittings. Check both work, in the same session:

```text
Run the work-checker skill's self-test and the practice-questions skill's self-test, and tell me how many tests each passed. Then use the work-checker skill to check step-00-readiness-check, without --run. Don't change any file.
```

(In the chat tab, upload `skills/work-checker-skill.zip` and `skills/practice-questions-skill.zip` in **Settings → Capabilities** instead.)

**3. Map the market before you build.** Read [The always-on shift](../docs/the-always-on-shift.md) yourself first. Then:

```text
Read docs/the-always-on-shift.md, then the live product pages it links for Claude Duet and OpenAI Dots. In step-00-readiness-check/NOTES.md, write a table with one row per function the two products offer: what Duet does, what Dots does, the date you read each page, and for Ledger Desk's worker either the part and step of this bootcamp that builds it or "coverage gap". Mark any fact that differs from the doc as changed, with the link. Then ask me three questions that test whether I can explain the difference between a chat assistant and an always-on agent. Don't answer them for me.
```

Answer the three questions in your own words in `NOTES.md`, then check the table against the live pages yourself.

**4. Check the platform and the worker.**

```text
Read my Academy fork at ../learn-ai-native-startup/ without changing it. Find the last completed step of my Ledger Desk fork, and tell me: the command that runs its cross-tenant tests; the command that runs my golden set from recorded answers; the exact versions of agents, @earendil-works/pi-durable and @earendil-works/pi-ai it pins; and every place a model is called, with the file and line. Don't run anything that calls a model, and don't run anything until I approve the command.
```

Run the tests and the golden set yourself after approving the commands, and write the results in `NOTES.md`.

**5. Pin a first provider catalog.**

```text
Read docs/sources-and-versions.md and the live Workers AI pricing and models pages. Draft a provider catalog in step-00-readiness-check/NOTES.md: my two providers (Workers AI and the independent provider I named), and for each, three model IDs I might try for a bookkeeping worker that reads mail and a bank feed and calls tools, with each model's listed input and output price per million tokens, whether the docs say it supports tool calling and structured output, and the date you read it. Mark every fact "documented" and give the link. Don't call any model.
```

Check two of the facts yourself against the live pages before you keep them.

**6. Save, commit and tag.** Write `step-00-readiness-check/NOTES.md` with each check's result, the gaps, the catalog, your market map, your reference-product records and your plan. In GitHub Desktop, commit `step-00: readiness check`, tag it `step-00-done` and push.

## Submission checklist

- [ ] `NOTES.md` has the five checks, with results
- [ ] `NOTES.md` names your platform's last step, its cross-tenant result, your Pi and `agents` versions and your golden-set score
- [ ] Spending limits on every provider, set before any call, shown without account numbers
- [ ] A market map in `NOTES.md`: each Duet and Dots function, dated, mapped to the step that builds it or marked a coverage gap, and your three answers on chat assistants versus always-on agents
- [ ] Your reference-product access recorded for Duet and, if you can, Dots: available (with a test account, not your real one) or unavailable (with the reason), and the date
- [ ] A first provider catalog, every fact labelled documented, with links and dates
- [ ] One paragraph in your own words: which Ledger Desk customers would most value a worker that watches their bills unasked, and why (from your Academy discovery notes)
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] The two bootcamp skills pass their self-tests in your session (work-checker and practice-questions)
- [ ] Tagged `step-00-done` and pushed

## References

- [The ambient worker](../docs/ambient-worker.md) · [Sources and versions](../docs/sources-and-versions.md)
- [Panaversity AI Method](../docs/panaversity-ai-method.md)
- [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/) · [AI Gateway](https://developers.cloudflare.com/ai-gateway/)

---

[← Part I: the Academy](https://github.com/panaversity/learn-ai-native-startup) · [Roadmap](../README.md#roadmap) · [Step 1: The Reference Day and Its Sources →](../step-01-the-reference-day-and-its-sources/)
