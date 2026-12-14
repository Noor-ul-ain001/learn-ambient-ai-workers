# Write your own brief

This is an advanced bootcamp. In Part II and the Academy each step gave you prompts to paste; here, from step 1 on, each step gives you a **brief**: what to achieve, the architecture it must have, the rails, your design call, the work in order and the evals that must pass. Turning that into instructions Claude can act on is your job, because it is the job a client pays for. An FDE or a founder never gets a prompt from the customer, only a problem and some constraints.

This page shows how, with step 1 worked through once.

## What a step's brief gives you

| Part of the step | What it tells you | What you turn it into |
| --- | --- | --- |
| **Start** | How to copy the previous step and name its resources | Your first prompt of the step |
| **The goal** | What must be true at the end, and why | The outcome and "Done when" of each prompt |
| **The architecture** | Files, contracts, folders, which part may call which | The format and the constraints |
| **The rails** | Rules you don't get to change | Constraints you state in every prompt they touch |
| **Your design call** | The decision that is yours | Your Decisions row first, then a challenge prompt ([how](design-calls.md#let-claude-challenge-you)) |
| **The work, in order** | The pieces of work, without the wording | One prompt (or a short thread of them) per piece |
| **Acceptance: tests and evals** | The checks that decide whether the step is done | The checks each prompt must end by running |

## From a piece of work to a prompt

For each item in **The work, in order**, write a [four-part brief](panaversity-ai-method.md#step-3-write-the-four-part-brief):

1. **Outcome, with a "Done when".** What should exist when Claude stops, and the test that shows it. Take it from the goal and the acceptance section, not from your memory of the step.
2. **Context.** The files and folders to work in, the book lessons or docs to read first, and your design call if this piece builds it. Name `AGENTS.md`: it holds the rails Claude must follow.
3. **Format.** Where the result goes (the file names the architecture gives), and what you want back: a plan first, a diff, a table, a size in lines.
4. **Constraints.** The rails this piece touches, plus your working rules: tests first where the step says so; no live model call without a command and budget you approve; never commit or push; don't touch the step's `README.md`; stop and ask if a shared brick or the port must change.

End every prompt with **"list anything you couldn't verify"**, so you know where to start your review.

## Habits that make it work

- **Ask for a plan before a big change.** "Plan it and wait for my approval" costs one message and saves a wrong afternoon.
- **One piece of work per prompt.** A prompt that asks for the contract, the tests and the refactor at once gets all three half done.
- **Tests and evals before code** where the step builds a contract or a safety check. A test written after the code tends to test what the code does, not what it should do.
- **Say what not to do.** "Don't change anything yet", "don't invent the expected outcome", "don't edit `ARCHITECTURE.md`; I will".
- **Name the source that wins.** The step's brief and `AGENTS.md` beat a vendored skill, a blog post or Claude's habits.
- **Read what comes back,** then improve the prompt, not just the code. If you had to correct Claude twice for the same thing, the prompt was missing something.

## Keep your prompts in `PROMPTS.md`

Every step folder gets a `PROMPTS.md` with the prompts you sent, in order. It is part of the submission checklist, and the grader reads it beside your Decisions table to see that you directed the work. Keep it short:

```markdown
# Prompts: step NN

## 1. Copy the previous step
<the prompt, as sent>

## 2. ...
<the prompt>
Rewrote once: the first version didn't say "tests first", and Claude wrote the code before the tests.
```

You don't need to paste the conversation, only your prompts, and a line under any prompt you had to rewrite saying why. Never paste a key, a token or client data.

## A worked example: step 1

Here are two of step 1's pieces of work, turned into prompts. Use them as a model, then write the rest of step 1, and every later step, yourself.

**From the Start paragraph.** The brief says: copy Ledger Desk's worker and platform from the last step of your Academy fork, with the copy rules in `AGENTS.md`, renamed resources, a fresh `.dev.vars`, a Neon branch, today's date, and everything passing before you change anything.

```text
Read AGENTS.md, especially Step folders. I want Ledger Desk's worker and platform from the last completed step of my Academy fork (../learn-ai-native-startup/step-51-capstone-demo-day/) copied into step-01-the-reference-day-and-its-sources/. Follow the copy rules in AGENTS.md: skip what they list, rename every deployed resource to ambient-step-01-<part>, make a fresh .dev.vars from the example, plan a Neon branch ambient-step-01 from my last Academy branch, and set compatibilityDate to today in UTC. List the plan first and wait for my approval. Done when the typecheck, the tests and my Academy evals pass from recorded answers exactly as they did before. Don't call a model live, and never commit or push. List anything you couldn't verify.
```

(Your last Academy step may have a different folder name. Name your own.)

**From "The work, in order", item 3.** The brief says: write the fixtures for Sunrise Bakery's day from `docs/reference-day.md`, as Zod-checked files, with the quiet days and Crescent Sweets; the numbers on that page are fixed.

```text
Read docs/reference-day.md and the fixture contracts I approved in src/contracts/fixtures.ts. Plan the fixture files for Sunrise Bakery's day in fixtures/reference-day/: the mailbox as .eml files (the 08:00 Metro Flour email, its 08:01 duplicate with the same Message-ID, and 49 routine items whose subjects you list for me first), the bank feed as one CSV per day with the 07:00 balance and the 08:30 oven repair debit, the calendar as an .ics file with the payment run, payroll, the close deadline and Nadia's private entry, and the document folder (MF-2291, the approved payment run, the cash forecast). Then the three quiet days, and Crescent Sweets in fixtures/crescent-sweets/ with its own Metro Flour and its own MF-2291. Use exactly the page's amounts, dates and times; don't add any number the page doesn't give without asking me. Show me the plan and the list of routine subjects and wait. Done when every file parses with its Zod schema in a test. Never commit or push. List anything you couldn't verify.
```

Notice what the prompts carry over from the brief (the folder names, the fixed numbers, the duplicate, the second customer, the rails) and what you added (your Academy folder, "wait for my approval", "list the routine subjects first", "don't add any number without asking"). Item 1 of step 1, writing Nadia's duties and the outcome contract, has no prompt at all: some work in every step is yours alone.

---

[Back to the README](../README.md) · [The Panaversity AI Method](panaversity-ai-method.md) · [Be the architect](design-calls.md)
