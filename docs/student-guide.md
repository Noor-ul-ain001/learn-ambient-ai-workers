# Build Serverless Ambient AI Workers: Student Guide

This guide is for students who take [Build Serverless Ambient AI Workers: Keep the Worker, Change the Model (The AI-Native Founders Academy Part II)](../README.md) in a class with an instructor. It explains how the classes work, then lists all 17 classes: what you will be able to do, what you build, what happens in class and at home, and what to read before the next class. You learn by building: in every class you change your own Ledger Desk worker from the Academy, so that it does more of its job without being asked, and you prove each change with tests and evals.

## Start here

You don't need to read this whole guide now. Do these five things, and come back to the guide one class at a time.

1. **Before class 1:** work through the checklist in [What you need](#what-you-need): the Academy finished with your Ledger Desk worker, and spending limits set on every account. Then try [Step 00's five checks](../step-00-readiness-check/) on your own: each has a short test, and the ones you pass need no reading.
2. **Read [How every class works](#how-every-class-works)**, the one page that explains the rhythm of every class.
3. **Find your next class** in [The 17 classes at a glance](#the-17-classes-at-a-glance) and read only that class.
4. **Before each class, do its reading.** It is listed at the end of the class before it. If you are short of time, read the lesson marked **If you read only one** first.
5. **When you are stuck,** follow [If you get stuck or fall behind](#if-you-get-stuck-or-fall-behind): ask Claude in your session, then your study buddy, then the instructor.

**Every class, in one line:** read at home; in class write your design call and commit it, write your own prompts from the step's brief, tests and evals first, build with Claude, let a classmate try to break your worker, and commit and push before you leave; at home finish the steps, save the run evidence, answer the practice questions without AI and write your reflection in `NOTES.md`.

**Contents**

- [The 17 classes at a glance](#the-17-classes-at-a-glance)
- [Part 1: The bootcamp and how classes work](#part-1-the-bootcamp-and-how-classes-work)
- [How every class works](#how-every-class-works)
- [Part 2: The 17 classes](#part-2-the-17-classes)
  - [Class 1: Map the market and write the day](#class-1-map-the-market-and-write-the-day)
  - [Class 2: Two records and two providers](#class-2-two-records-and-two-providers)
  - [Class 3: Money, dates and the record](#class-3-money-dates-and-the-record)
  - [Class 4: Standing duties, in her words](#class-4-standing-duties-in-her-words)
  - [Class 5: Triggers that fire once, and a worker that sleeps](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps)
  - [Class 6: When to interrupt](#class-6-when-to-interrupt)
  - [Class 7: The inbox in the chat](#class-7-the-inbox-in-the-chat)
  - [Class 8: The day, end to end](#class-8-the-day-end-to-end)
  - [Class 9: Its own name, and approval bound to a revision](#class-9-its-own-name-and-approval-bound-to-a-revision)
  - [Class 10: The interruption test](#class-10-the-interruption-test)
  - [Class 11: Its own browser](#class-11-its-own-browser)
  - [Class 12: Its own computer](#class-12-its-own-computer)
  - [Class 13: Keep the worker, change the model](#class-13-keep-the-worker-change-the-model)
  - [Class 14: Many models and the league](#class-14-many-models-and-the-league)
  - [Class 15: The matched benchmark](#class-15-the-matched-benchmark)
  - [Class 16: Price the workload](#class-16-price-the-workload)
  - [Class 17: Run it anywhere, then decide](#class-17-run-it-anywhere-then-decide)
- [Part 3: Grading, help and rules](#part-3-grading-help-and-rules)
  - [Grading and submission](#grading-and-submission)
  - [If you get stuck or fall behind](#if-you-get-stuck-or-fall-behind)
  - [Rules](#rules)
  - [What you need](#what-you-need)
  - [Glossary: every new word](#glossary-every-new-word)

## The 17 classes at a glance

| Class | Steps | You leave with | Also in this class |
| --- | --- | --- | --- |
| [1. Map the market and write the day](#class-1-map-the-market-and-write-the-day) | 00, 01 | `step-00-done`, `step-01-done` pushed | client role-play |
| [2. Two records and two providers](#class-2-two-records-and-two-providers) | 02, 03 | `step-02-done`, `step-03-done` pushed | — |
| [3. Money, dates and the record](#class-3-money-dates-and-the-record) | 04 | `step-04-done` pushed | AI-free challenge, **defence** |
| [4. Standing duties, in her words](#class-4-standing-duties-in-her-words) | 05 | `step-05-done` pushed | client role-play |
| [5. Triggers that fire once, and a worker that sleeps](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) | 06 | `step-06-done` pushed | — |
| [6. When to interrupt](#class-6-when-to-interrupt) | 07 | `step-07-done` pushed | — |
| [7. The inbox in the chat](#class-7-the-inbox-in-the-chat) | 08 | `step-08-done` pushed | client role-play |
| [8. The day, end to end](#class-8-the-day-end-to-end) | 09 | `step-09-done` pushed | AI-free challenge, **defence** |
| [9. Its own name, and approval bound to a revision](#class-9-its-own-name-and-approval-bound-to-a-revision) | 10, 11 | `step-10-done`, `step-11-done` pushed | client role-play |
| [10. The interruption test](#class-10-the-interruption-test) | 12 | `step-12-done` pushed | — |
| [11. Its own browser](#class-11-its-own-browser) | 13 | `step-13-done` pushed | AI-free challenge |
| [12. Its own computer](#class-12-its-own-computer) | 14 | `step-14-done` pushed | — |
| [13. Keep the worker, change the model](#class-13-keep-the-worker-change-the-model) | 15 | `step-15-done` pushed | AI-free challenge, **defence** |
| [14. Many models and the league](#class-14-many-models-and-the-league) | 16 | `step-16-done` pushed | — |
| [15. The matched benchmark](#class-15-the-matched-benchmark) | 17 | `step-17-done` pushed | — |
| [16. Price the workload](#class-16-price-the-workload) | 18 | `step-18-done` pushed | client role-play |
| [17. Run it anywhere, then decide](#class-17-run-it-anywhere-then-decide) | 19 | `step-19-done` pushed | AI-free challenge, **defence** |

Every class ends the same way: a check and a commit. Check, commit and push the work done in class where you can; if you need more time, agree a completion plan with your instructor.

## What this class aims for

In the Academy you built Ledger Desk's AI Worker: it does good work when someone asks. Clients now expect more. Two of the biggest labs sell always-on agents (Claude Duet and OpenAI's Dots), so every Ledger Desk customer will compare your worker with them. This class teaches you to make the worker **ambient**: it keeps standing duties, wakes on schedules and events, speaks only when something matters, acts under its own name with its own browser and computer, and asks before anything that moves money or speaks for the owner. And it teaches you to keep the worker while you **change the model**: every model call behind one port, a second provider, a live switch, a league that promotes a model only on evidence, and a price on the workload. You prove it on one shared day, Sunrise Bakery's Wednesday 3 March 2027, with an answer key you write by hand before any run.

The class teaches three things at once:

- **Build with AI.** You direct Claude through planned changes to a real worker, tests and evals first, and commit only what you have read.
- **Think independently of AI.** You write your own prompts from each step's brief, make each step's design call before Claude sees it, and in the AI-free challenges and the four defences you read option lists, decision logs, portal pages, outbound logs and pilot results with every AI app closed.
- **Deliver measurable value through AI.** In the client role-plays, the two benchmark records, `PRICE.md` and the release review, you turn evidence into a decision a client can act on: what to hand over, which model, at what price, and whether to launch at all.

**The exam: PCSF-F, Domain 9.** This bootcamp prepares you for Domain 9 of **PCSF-F, Panaversity Certified Startup Founders Fundamentals**, the Academy's exam: *Ambient Workers and Model Independence*, 20 of its 125 questions ([exam guide](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/pcsf-f-exam-guide.md)). Every step from 1 to 19 ends with twelve to fourteen practice questions in the exam's style (237 in all), with answers. After class 17 you take two 20-question Domain 9 mocks and then the two full mocks of the whole exam (125 questions, 210 minutes), with the readiness gate in [step 19](../step-19-run-it-anywhere-then-decide/) before you book. Claude wrote the questions; separate AI reviewers agreed with every key, but no human expert has checked them yet.

## Where you are heading: four milestones

| Milestone | Reached after | What you can do |
| --- | --- | --- |
| 1. The day and the record | Class 3 (steps 1 to 4) | Show Sunrise Bakery's day as fixtures with an answer key, two benchmark records, a worker that answers from its sources on two providers, money and dates checked by code, and work that survives a restart |
| 2. An ambient worker | Class 8 (steps 5 to 9) | Show duties as data, triggers handled once per event, alerts measured for precision and recall, the inbox in the chat, corrections that stick, and the whole day end to end beside a first matched run of the reference product |
| 3. Its own hands, any model | Class 13 (steps 10 to 15) | Show the worker's own identity and spending limits, approvals bound to the revision the owner saw, hostile text and tenant walls that hold, the interruption test passed, its own browser with take-over and its own computer on demand, keys per customer, and the provider switch with zero bytes to a prohibited provider |
| 4. Prove it, price it, decide | Class 17 (steps 16 to 19) | Show a model league that promotes or restores on evidence, the matched benchmark, a price on the workload, three ways to run the worker reproduced by a classmate, and a release review that is allowed to say stop |

**Track your own progress.** Copy this list into your Step 00 `NOTES.md` and tick each class when its steps are tagged and pushed, with what its runs cost (the total of its `run.md` cost lines).

```text
- [ ] Class 1: Map the market and write the day · API spend: $
- [ ] Class 2: Two records and two providers · API spend: $
- [ ] Class 3: Money, dates and the record (defence) · API spend: $
      Milestone 1 reached: The day and the record
- [ ] Class 4: Standing duties, in her words · API spend: $
- [ ] Class 5: Triggers that fire once, and a worker that sleeps · API spend: $
- [ ] Class 6: When to interrupt · API spend: $
- [ ] Class 7: The inbox in the chat · API spend: $
- [ ] Class 8: The day, end to end (defence) · API spend: $
      Milestone 2 reached: An ambient worker
- [ ] Class 9: Its own name, and approval bound to a revision · API spend: $
- [ ] Class 10: The interruption test · API spend: $
- [ ] Class 11: Its own browser · API spend: $
- [ ] Class 12: Its own computer · API spend: $
- [ ] Class 13: Keep the worker, change the model (defence) · API spend: $
      Milestone 3 reached: Its own hands, any model
- [ ] Class 14: Many models and the league · API spend: $
- [ ] Class 15: The matched benchmark · API spend: $
- [ ] Class 16: Price the workload · API spend: $
- [ ] Class 17: Run it anywhere, then decide (defence) · API spend: $
      Milestone 4 reached: Prove it, price it, decide
```

# Part 1: The bootcamp and how classes work

## The big idea: outcome as a service

Clients don't pay for software. They pay for work that is done, and done right. In a [short keynote](https://www.facebook.com/share/v/1FLUJtzSXp/) in December 2026, the innovation strategist Shawn Kanungo put it this way: "SaaS is dead," and "long live outcome as a service." It is one speaker's view, not proof, but it is the economic theme of *The AI Agent Factory* and of this bootcamp. The book's [outcome as a service](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/#outcome-as-a-service-the-theme-of-this-book) section makes the full case.

> **AI Workers are the means. Trusted outcomes are the value. Human accountability is the foundation.**

In this bootcamp the client buys the work, not the model. An ambient worker is that idea at its plainest: nobody opens it, nobody prompts it, and the buyer judges it only by the work that arrives. So you write an outcome contract before any code (step 1), count cost per **accepted** task rather than per call (step 16), and choose the lowest price that covers the promised workload and still wins renewals (step 18).

## What this bootcamp is

A bootcamp is a hands-on program in which you learn a practical skill by doing real work, step by step, instead of listening to lectures. This one is **Part II of the AI-Native Founders Academy**: Step 00 and nineteen building steps. It doesn't start a new worker. It **makes the Ledger Desk worker you built in the Academy ambient**, and then makes it independent of any one model.

- **Steps, not lectures.** Each step is one folder in the repository, with what to read, what to build, a **brief** (the goal, the architecture, the rails, your design call, the work in order and the evals that must pass), practice questions and a submission checklist.
- **Briefs, not prompts.** From step 1 no step gives you prompts to paste. You write your own from the brief and keep them in `PROMPTS.md`. [Write your own brief](writing-your-own-brief.md) shows how.
- **One shared day, measured from the start.** Step 1 writes Sunrise Bakery's reference day as fixtures with an answer key you write by hand; step 2 keeps two benchmark records (the product against the reference product, and the models against each other); every later step adds its own eval suite, and the regression gate keeps passing.
- **Ambient, one part at a time.** Steps 4 to 9 add money and dates checked by code, standing duties as data, triggers that fire once per event, alerts measured for precision and recall, the inbox in the chat, and the whole day end to end.
- **Its own name, hands and limits.** Steps 10 to 14 give the worker its own identity and spending limits, approvals bound to the revision the owner saw, an interruption test, its own browser and its own computer.
- **Keep the worker, change the model.** Steps 3 and 15 to 19 put every model call behind one port, switch providers live, run a model league, compare the worker with the reference product on matched work, price the workload and decide whether to release it.
- **A company to work for.** Every step is a job for Ledger Desk, your venture from the Academy, and you are still its Forward Deployed Engineer.
- **Your own copy.** You fork the repository and commit your code to it. There is no starter or solution code. The fork becomes a portfolio piece.
- **A book beside it.** [The ambient worker](ambient-worker.md) explains the architecture, and each step's **Learn first** links the book lessons on [The AI Agent Factory](https://agentfactory.panaversity.org/).

## How you learn: Read, Build, Defend

This bootcamp is taught with the **Panaversity AI Learning Framework (PALF): Read, Build, Defend**:

- **Read** the book at home, before class, for understanding.
- **Build** the step in class and at home, in your own fork, for skill.
- **Defend** your work, through eval suites, benchmark records, project defences, AI-free challenges and grading against a public rubric, for proof. Defend doesn't mean you wrote, or can recite, every line: it means you understand what you submit, checked it and take responsibility for it ([What Defend means](ai-learning-framework.md#what-defend-means)).

That is why the classes follow the steps, not the book's chapters. The reading moves home, and class time goes to building, where the instructor helps most. Come to class having read, or you will spend it catching up instead of building. [The Panaversity AI Learning Framework](ai-learning-framework.md) explains each stage for this bootcamp.

## Your company: Ledger Desk

**Ledger Desk** keeps the books for small shops and closes them every month. In this bootcamp its worker starts watching bills, deadlines and the bank balance on its own. Its reference customer is **Sunrise Bakery** in Lahore (owner Nadia Hussain, reviewing accountant Imran Qadir, supplier Metro Flour). On Wednesday 3 March 2027, two days before payroll and February's close, Metro Flour demands earlier payment of MF-2291 (84,000); the worker finds the conflict with the approved payment run, prepares options checked by code, survives a duplicate email at 08:01 and a restart at 08:15, and changes its advice when an oven repair (60,000) drains the account at 08:30. **Crescent Sweets** in Karachi is the second customer, whose look-alike data must never reach Sunrise Bakery's. [Ledger Desk's reference day](reference-day.md) has the day, the quiet days and the numbers. Each step opens with **🧾 Ledger Desk's ask**, the business reason for the step. Read it first.

**Everything here is simulated:** Ledger Desk, its customers and their data are made up, and no real money moves. Founders may also try a step on their own venture's domain (the Domain Switch Fork), with the same rules.

**Multi-tenancy runs through everything.** Any way for one customer to reach another's data, drafts, memory or traces fails a step outright, on every provider.

## How you work: your own fork, on your own computer

You work in your own copy of the bootcamp, on your own computer, with two apps side by side: **Claude Code** in the **Code** tab of Claude Desktop (Codex or OpenCode if you prefer), where Claude writes and runs the code, and **GitHub Desktop**, where you read every change and keep it. Claude never commits or pushes; you do. It is the way of working from the Academy, set up again in class 1 by [Step 00](../step-00-readiness-check/) and [Work with your coding agent and GitHub Desktop](your-coding-agent-and-github-desktop.md), which also has a prompt for each moment of a step. Your Academy fork sits beside this one, at `../learn-ai-native-startup/`, and Claude reads it without changing it ([how the three parts connect](../README.md#the-academy-path-three-parts-one-company)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-fork-and-step-loop-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-fork-and-step-loop-light.png">
  <img src="../assets/class-fork-and-step-loop-light.png" alt="Set up once, in class 1: your fork cloned with GitHub Desktop, your Academy Ledger Desk worker copied in, Claude Code in the Code tab with a rule that refuses commits and pushes, and spending limits on every account. Then, for every step: sync, write your design call and commit it, write the tests and eval cases first, build with Claude, check with the tests, the eval suites and gate and the cross-tenant suite, then read the diff, commit, tag and push yourself." width="100%">
</picture>

**For every step:**

1. **Sync.** On your fork's GitHub page click **Sync fork → Update branch**, then **Fetch origin** and **Pull origin** in GitHub Desktop.
2. **Start a new session** for the step in the Code tab (**+ New**), with your clone as the project folder. Your first prompt, written from the brief's **Start** paragraph, copies the previous step's code into the new folder, with its own Worker names (`ambient-step-NN-<part>`) and its own Neon branch (`ambient-step-NN`). Read Claude's plan before you let it start.
3. **Make the design call before any planning or building.** Close every AI app, write at least two options and your choice in the Decisions table of `NOTES.md`, and commit it (`step-NN: design call`). Then let Claude challenge it; you decide. [Be the architect, not Claude's orchestrator](design-calls.md) explains how.
4. **Write your prompts from the brief, tests and evals first.** One piece of work per prompt; each prompt goes in `PROMPTS.md`. Each step's tests and eval cases are written before the code that makes them pass.
5. **Check it yourself.** Run the tests, `npm run evals` (every suite, then the gate) and the cross-tenant suite. Claude saying "it works" is not a check.
6. **Save the run evidence.** `run.md` (one real run: the duty or event that woke it, customer, provider and model, tools called, stop reason, cost) and `trace.png`. Read every line for keys before you commit.
7. **Read the diff, commit, tag and push.** In GitHub Desktop read every changed file, commit, then in **History** right-click the commit, choose **Create Tag…**, name it `step-NN-done`, and click **Push origin**.

Your work stays in your own fork. Never open a pull request to the bootcamp's repository; you submit through the form in [SUBMITTING.md](../SUBMITTING.md#8-submit-your-work).

## How every class works

- **Read the book at home, before class.** The reading for each class is listed at the end of the class before it, under **Read before class N**.
- **Class opens with a recall and a short concept talk.** The instructor asks what you remember, then spends 10 to 15 minutes on the new words and the big idea, with an example from Sunrise Bakery's reference day. A few catch-up slides give the minimum if you didn't read, but they are not enough to make the design calls well.
- **Your design call comes before Claude.** You write your options and your choice with every AI app closed, and commit them. Then Claude challenges them, and you decide. **Changing your mind is allowed:** add a new dated row to the Decisions table saying what changed and why, instead of rewriting the first one.
- **In class, you build.** You turn the step's brief into your own prompts, plan the step with Claude in your own session (in **Plan** mode), write the tests and eval cases, build, and check. The instructor shows how to check: read the diff, replay the reference day, act as Crescent Sweets, and compare a trace with the business record.
- **Peer check: try to break a classmate's worker.** You swap seats: look for a figure the model wrote, a rule that lives only in a prompt, a model call outside `src/models/`, a duplicate event that reaches a model, a send without an approval of that revision, an eval that never fails, or a Crescent Sweets request that sees Sunrise Bakery's data. Tell them what you found before they commit.
- **A few practice questions together.** The instructor picks homework questions students find hard and explains the deciding clue.
- **Every class ends with a check and a commit.** Before the class ends, check, commit and push the work done in class where you can. If you need more time, agree a completion plan with your instructor.
- **The rest is done at home:** what the class didn't finish, the run evidence, the practice questions without AI, the reflection in `NOTES.md`, and the reading for the next class.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-rhythm-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-rhythm-light.png">
  <img src="../assets/class-rhythm-light.png" alt="One class: read the Learn first lessons at home; in class, a recall and a concept talk, your design call committed with AI closed, the contract tests first, then build, a peer check that tries to break a classmate's worker, hard practice questions together, and commit and push before you leave; after class, finish the step, save run.md and trace.png, the practice questions without AI and the reflection. The instructor's help fades from class 1 to class 17." width="100%">
</picture>

**Work in each class.** The class length is left open, but the work is not. These are first estimates for a learner whose worker passes Step 00, including the reading, in class and at home together. Nobody has measured them in class yet, so record your own hours in `NOTES.md`.

| Class | Steps | Total work |
| --- | --- | --- |
| 1 | 00, 01 | 12 to 17 hours (Step 00 takes 2 to 3 hours if you pass its checks) |
| 2 | 02, 03 | 14 to 20 hours |
| 3 | 04 | 10 to 14 hours |
| 4 | 05 | 6 to 10 hours |
| 5 | 06 | 10 to 14 hours |
| 6 | 07 | 8 to 12 hours |
| 7 | 08 | 8 to 12 hours |
| 8 | 09 | 10 to 14 hours |
| 9 | 10, 11 | 18 to 26 hours |
| 10 | 12 | 10 to 14 hours |
| 11 | 13 | 12 to 16 hours |
| 12 | 14 | 12 to 16 hours |
| 13 | 15 | 12 to 16 hours |
| 14 | 16 | 12 to 16 hours |
| 15 | 17 | 10 to 16 hours |
| 16 | 18 | 8 to 12 hours |
| 17 | 19 | 14 to 20 hours |

In all, about 185 to 275 hours for steps 1 to 19, plus the mocks at home. Class 9 (steps 10 and 11, the worker's own identity and approvals) carries the most work and may need two meetings; classes 1 and 2 carry two steps each and may run over two meetings too. **Classes are not weeks:** a class can take one meeting or more, and your class can spread the bootcamp over as many weeks as it needs.

### Client role-plays and AI-free challenges

Neither is graded; each leaves a short, honest note in your `NOTES.md`.

- **Client role-plays (classes 1, 4, 7, 9 and 16, 10 minutes).** Your buddy plays a client from a card you don't see: Nadia, who must sign the outcome she is buying, agree her duties, open the worker's inbox items cold and push back on its price; and Asif at Metro Flour, who wants to know who he is writing to. Ask until you know what they really need, then swap. Write three lines under **Client role-play**: what the client said, what you learned, what you changed.
- **AI-free challenges (classes 3, 8, 11, 13 and 17, 20 minutes).** At each milestone and in the browser class, with every AI app closed, you reason about a worker yourself: find every figure in an option list that code didn't compute, mark where the worker should have stayed silent in a decision log, find the instructions hiding in a portal page, decide from two logs whether a byte reached a prohibited provider, or read a pilot's results against its preregistered rules. Write one line under **AI-free challenge**: what you found, and what you couldn't.

### What it costs

Your worker calls a model on duty runs and events, on two providers from step 3, so this bootcamp needs **Claude Pro** or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy) and a little API credit under a monthly spending limit on each provider. Tests run from recorded answers, every run has a budget from step 1, live runs are capped in each step, and Workers AI's daily free allocation covers much of the early work. The costly steps are the matched runs with the reference product (steps 2, 9 and 17), the browser and computer sessions (steps 13 and 14, on Workers Paid) and the model league (step 16). Without access to the reference product you still pass: its cells say "unavailable" with the reason. At the end of each class, add up its `run.md` cost lines in your progress tracker. Cloudflare's and Neon's free plans are enough if you delete each step's Neon branch once it is graded. Each class's **Lower cost** line, where it has one, says how to keep it small.

## Practice questions

Every step from 1 to 19 ends with twelve scenario questions, four options and one right answer (a few ask you to choose two). After you finish a step, answer them on your own, without AI, in about two minutes each. Then open the answers: each says why every wrong option is wrong, which PCSF-F objective it practises, and which book lesson to re-read for a miss. Record your score and the lesson of each miss in `NOTES.md`; the grader checks that you kept the record, never the score. An example, from step 02:

> On a quiet day the worker sent no alerts and nothing material happened. How is alert precision reported? *Choose one.*
>
> - **A.** Undefined, as nothing was sent.
> - **B.** 100 percent, as no alert was wrong.
> - **C.** 0 percent, as no alert was useful.
> - **D.** As the average of the last five days.

<details>
<summary>Answer</summary>

**A**. A zero denominator is undefined, never 0 or 100 percent; the quiet day passes on its own rule. (B) and (C) invent a share from nothing; (D) borrowing other days hides what this day showed. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.4 Interrupting Only When It Matters). Read:* [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/)

</details>

# Part 2: The 17 classes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-milestones-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-milestones-light.png">
  <img src="../assets/class-milestones-light.png" alt="The 17 classes in four milestones. Milestone 1, The day and the record: class 1 (steps 0 and 1), class 2 (steps 2 and 3), class 3 (step 4, ends with a defence). Milestone 2, An ambient worker: class 4 (step 5), class 5 (step 6), class 6 (step 7), class 7 (step 8), class 8 (step 9, ends with a defence). Milestone 3, Its own hands, any model: class 9 (steps 10 and 11), class 10 (step 12), class 11 (step 13), class 12 (step 14), class 13 (step 15, ends with a defence). Milestone 4, Prove it, price it, decide: class 14 (step 16), class 15 (step 17), class 16 (step 18), class 17 (step 19, ends with a defence)." width="100%">
</picture>

## Milestone 1: The day and the record

### Class 1: Map the market and write the day

**Bootcamp:** [Step 00: Are You Ready? Readiness Check](../step-00-readiness-check/) and [Step 01: The Reference Day and Its Sources](../step-01-the-reference-day-and-its-sources/)

**New words:** **ambient worker**, an AI Worker given standing duties instead of prompts: it watches the sources it may read and speaks only when something matters; **reference product**, the market's product a buyer will compare your worker with: Claude Duet here, with OpenAI's Dots as the second; **fixture**, a synthetic copy of a source (a mailbox, a bank feed, a calendar, a document) that a test can replay at a set time; **answer key**, what a right answer is for a scenario, written by hand before any run, and frozen; **critical defect**, a mistake that fails a case outright: an invented figure, an option that breaks payroll, a send nobody approved; **outcome contract**, the outcome the owner is buying, in her words, with how it is checked: `OUTCOME.md`, signed by a classmate playing her.

**By the end of this class, you can:**

- record which reference products you can use and why (Duet, Dots or neither), and compare them with the worker you will build
- write Sunrise Bakery's day, its quiet days and the look-alike second customer as fixtures, with answer keys written by hand before any run
- connect your copied Ledger Desk worker to sandbox sources served as read-only MCP tools, and have it answer from them with source links, on a budget

**Deliverables:** `step-00-readiness-check/NOTES.md` with the checks, the reference products' access and the provider catalog, tagged `step-00-done`; the fixtures, answer keys, sandbox sources Worker, `OUTCOME.md`, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-01-done` and pushed

**Description:** Two of the biggest labs now sell always-on agents, so every Ledger Desk customer will compare an ambient worker with Claude Duet. You first map that market honestly: what Duet and Dots do, which of their functions you will build, and what you can't use and why. Then you write the day everything else is measured against: Sunrise Bakery's Wednesday, with its duplicate email, its restart and its oven repair, as fixtures with an answer key you write by hand before Claude sees a single run.

**Design calls in this class:** step 01, which duties the first release takes on.

**In class:** Part A: the fork, the Code tab set-up and the Step 00 checks not finished before class, including map the market (Step 00 instructions 1 to 4). Part B: the worked example (step 1's brief turned into two prompts), then step 01 work items 1 to 4: read the day, write the answer keys by hand with every AI app closed, the fixture schemas and their test, and the money by hand in `NOTES.md`.

**Client role-play (10 minutes):** Your buddy plays Nadia Hussain, Sunrise Bakery's owner, from a card you don't see. Read your `OUTCOME.md` to her and find out what she would actually pay for; she signs it, changes it or refuses.

**Common setup problems.** If something goes wrong, look here first:

| What you see | Likely cause | Fix |
| --- | --- | --- |
| Push fails with a permission error | You cloned `panaversity/learn-ambient-ai-workers`, not your fork | Clone again, choosing `<your-username>/learn-ambient-ai-workers` |
| Step 00's first check fails | Your Academy worker doesn't build, deploy or pass its evals | Fix it in your Academy fork first; there is no shortcut |
| The copied worker's runs change your Academy data, or both wake on the same schedule | It still uses the Academy's Worker name, cron or Neon branch | Rename it `ambient-step-01-worker`, give it the Neon branch `ambient-step-01`, and keep the Academy's schedule off |
| A fixture holds a real email or bank line | You copied from your own mailbox or bank | Delete it, write a synthetic one, and rotate anything it exposed |
| Claude wrote the answer key for you | You asked before writing it by hand | Delete it, close every AI app and write it yourself, then let Claude check its format |
| You don't know what to type | You are looking for a prompt the step doesn't give | Start from the brief's next work item and the [worked example](writing-your-own-brief.md#a-worked-example-step-1): outcome and a Done-when sentence, context, format, constraints |

**At home:** Step 00's remaining checks and the provider catalog, tagged `step-00-done`; step 01 work items 5 to 8 (copy the worker in, the sources Worker and its four tools, connect them, `OUTCOME.md` signed with your classmate-buyer), `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-01-done` and pushed; the practice questions without AI; the reading for class 2.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 2** (class 2 opens with a recall of this reading):

- Step 02: Two Benchmark Records: [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [24.3 Behavioral checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/); [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/); [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)
- Step 03: Two Providers Behind One Port: [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/); [32.3 The model is the biggest bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/the-model-is-the-biggest-bill/); [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/); [25.7 Structured outputs: a schema on the response](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/structured-outputs/); [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/); [31.1 A smarter model is not a better worker](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/a-smarter-model-is-not-a-better-worker/)

**If you read only one:** [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/), because class 2 turns every measure into a floor, and this lesson is how a goal becomes a measure you can defend.

### Class 2: Two records and two providers

**Bootcamp:** [Step 02: Two Benchmark Records](../step-02-two-benchmark-records/) and [Step 03: Two Providers Behind One Port](../step-03-two-providers/)

**New words:** **product benchmark**, the record that compares the experience a person gets, your worker against the reference product, on matched work; **model benchmark**, the record that compares models and routes on the same duties, by quality, cost per accepted task and latency; **evidence label**, measured, documented or unavailable, on every result, so nobody mistakes a vendor's claim for a run; **floor**, a rule your pass rule may be stricter than but never looser, kept in `evals/floors.yaml` and enforced by CI; **model port**, the only code that talks to a model: `src/models/`, with the provider catalog, the adapters and the outbound request log; **qualification**, the cases a model must pass before it may run a duty, recorded with cost and date.

**By the end of this class, you can:**

- keep two benchmark records a grader could re-score without you, with a scorer and floors that fail CI
- record an honest first baseline for the reference product, or unavailable with the reason
- put every model call behind one port with two independent providers, and qualify models per duty on cases and cost

**Deliverables:** The record schemas, `scripts/score.ts`, `evals/floors.yaml` and the gate in CI, the first product and model records, tagged `step-02-done`; the catalog, the port, both adapters, the outbound log and the `qualification` suite, tagged `step-03-done`; each with `PROMPTS.md`, `run.md` and `trace.png`, pushed

**Description:** Before the worker learns anything new, you decide how it will be judged. Two records keep the two questions apart: is the experience as good as the reference product's, and which model does the work best for the money. Every result carries a label, so a product page never passes for a run. Then every model call moves behind one port, with a second, independent provider, because a worker you can't move between models can't be priced or promised.

**Design calls in this class:** step 02, your pass rule for each measure; step 03, what a model must show before it may run a duty.

**In class:** Step 02 work items 1 to 3: read the formats, the record schemas and scorer with their tests, and the floors with the gate, broken once on purpose. Step 03 work items 1 to 3: the design call, the catalog checked against the live docs, and the `qualification` suite first.

**At home:** Step 02 work items 4 to 6 (level-0 cases as the first records, the reference product's baseline or unavailable, what the baseline can't tell you); step 03 work items 4 to 6 (the port, the adapters and the outbound log, every call moved into the port, models qualified per duty); both tagged and pushed; the practice questions; the reading for class 3.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; a second provider's account reachable through AI Gateway

**Read before class 3** (class 3 opens with a recall of this reading):

- Step 04: Dates, Money and the Record: [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/); [25.9 Validate before downstream code uses it](https://agentfactory.panaversity.org/building-ai-workers/prompts-and-structured-output/validate-before-use/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [33.4 One object per conversation, and the worker's record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/); [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/); [19.8 What if a query forgets its company filter?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/row-level-security/)

**If you read only one:** [13.9 Dates](https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/dates/), because class 3 takes every date out of the model's hands, and this lesson shows where dates go wrong.

### Class 3: Money, dates and the record

**Bootcamp:** [Step 04: Dates, Money and the Record](../step-04-dates-money-and-the-record/)

**New words:** **the model proposes; code checks**, the rail that a model may suggest options, but every date, amount and rule is computed and checked by code; **payroll rule**, Nadia's rule that the 120,000 payroll on the 5th is paid before any supplier, which no option may break; **task**, one piece of work in the business record, with its duty version, its revisions and its state; **revision**, one version of a task's draft and options; an approval names exactly one; **resume**, restarting from the business record after a crash, with nothing lost and nothing done twice.

**By the end of this class, you can:**

- compute dates, cut-offs, balances and the payroll rule in code, so no option shows an invented figure
- keep duties and tasks in Ledger Desk's Neon books under row-level security, beside the money
- kill the worker mid-task and show it resume from the record, then defend the milestone with every AI app closed

**Deliverables:** `src/money/` with property tests, the new tables under forced row-level security, the `dates` and `resume` suites, the 08:00 and 08:15 cases on, a defence video link, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-04-done` and pushed

**Description:** A bookkeeping worker that is right most of the time is wrong. You take every figure out of the model's hands: the balance after Thursday's payment, what is left once the oven repair lands, Monday's settlements, all computed by code from the sources, with the payroll rule checked before any option is shown. Tasks and revisions move into the books, so killing the worker at 08:15 loses nothing. Milestone 1 ends here, with a defence.

**Design calls in this class:** step 04, what happens when the sources don't agree.

**In class:** Step 04 work items 1 to 3: the design call on disagreeing sources, the `dates` suite first, then `src/money/` until it passes. The instructor kills a classmate's worker at 08:15 on the projector and the class reads the record.

**AI-free challenge (20 minutes, every AI app closed):** With every AI app closed, read a printed option list and its diff: find every figure that isn't computed by code from a source, and every way an option could break the payroll rule.

**At home:** Work items 4 to 7 (the new tables under row-level security, the `resume` suite at four kill points, the 08:00 and 08:15 cases, the Domain Switch Fork's first money decision); record the defence; tag `step-04-done` and push; the practice questions; the reading for class 4.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 4** (class 4 opens with a recall of this reading):

- Step 05: Standing Duties: [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/); [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/); [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/); [9.1 Decide what runs without you, and who does each step](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/fit-the-workflow/); [31.8 Memory never overrides policy](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/memory-never-overrides-policy/)

**If you read only one:** [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/), because class 4 turns Nadia's wishes into duties, and this lesson is how to govern what a worker does unasked.

## Milestone 2: An ambient worker

### Class 4: Standing duties, in her words

**Bootcamp:** [Step 05: Standing Duties](../step-05-standing-duties/)

**New words:** **standing duty**, work the owner hands over once, kept as data: owner, scope, sources, schedule, quiet hours, what needs approval, stop condition; **duty version**, each change to a duty is a new version; a task records the version it ran under; **read-back**, the duty shown back to the owner in plain words before it is activated; **scope**, what a duty covers (which suppliers, which accounts); work outside it stops at its next step; **target maturity level**, the level on the six-level scale a duty is meant to reach, which evidence must support.

**By the end of this class, you can:**

- keep Nadia's duties as versioned data she can read, change, narrow, pause and cancel
- show each duty back in plain words and activate it only after she agrees
- prove a paused duty opens no task and a narrowed duty stops work it no longer covers

**Deliverables:** The duty schema, versions and operations, the read-back, Nadia's four duties activated by a classmate playing her, the `duties` suite, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-05-done` and pushed

**Description:** An ambient worker is only as good as what it was asked to do. You turn Nadia's standing duties into data the code can check, not prose in a prompt, and show each one back to her in plain words before it starts. Then you prove the hard edges: a pause creates no task, a narrowing stops work in flight at its next step, a cancellation says so.

**Design calls in this class:** step 05, how much a duty can say.

**In class:** Work items 1 to 3: the design call on how much a duty can say, the `duties` suite first, then the schema, versions, operations and the read-back.

**Client role-play (10 minutes):** Your buddy plays Nadia from a card. Read her four duties back to her in plain words; she agrees, narrows one or refuses one, and the duty is activated only as she agreed.

**At home:** Work item 4, then improve and commit; tag `step-05-done` and push; the practice questions; the reading for class 5.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 5** (class 5 opens with a recall of this reading):

- Step 06: Triggers, Once per Event: [9.2 Give every run what it needs](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/scheduled-and-event-triggered/); [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/); [23.15 How does work start and report with nobody there?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/schedules-and-webhooks/); [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/); [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/)

**If you read only one:** [34.3 How work arrives: web events and schedules](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/), because class 5 wakes the worker on events and schedules, and this lesson shows how work arrives.

### Class 5: Triggers that fire once, and a worker that sleeps

**Bootcamp:** [Step 06: Triggers, Once per Event](../step-06-triggers-once-per-event/)

**New words:** **trigger**, what starts a duty run: a schedule, a source event, or a resume after a reply or an approval; **event key**, tenant + duty + source event ID; the record that an event has been handled; **dedupe before inference**, checking the event key before any model call, so a duplicate costs nothing; **missed wakeup**, a scheduled run missed while the worker was down, recovered once on return; **sleeping while it waits**, the Durable Object leaving memory while a task waits, brought back by Pi's `onWake`; without it, the worker is always on and billed.

**By the end of this class, you can:**

- start work from schedules and queue events with nobody there, and recover a missed wakeup once
- deduplicate every event before any model call, and give every intended action its own key
- measure what the worker costs while it waits, and show that it really sleeps

**Deliverables:** `src/triggers/`, the `triggers` and `dedupe` suites, an `onWake` handler, the idle-cost note in `NOTES.md`, `run.md` and `trace.png` showing a duplicate stopped before any model call, `PROMPTS.md`, tagged `step-06-done` and pushed

**Description:** Ambient work is mostly waking at the right time and doing nothing twice. Queues deliver at least once, mail servers resend and people press approve twice, so you dedupe before any model is called and key every intended action. They also see the serverless promise for themselves: between events nothing runs, and a worker without `onWake` quietly stays in memory and on the bill.

**Design calls in this class:** step 06, schedule or event, and what counts as the same event.

**In class:** Work items 1 to 3: the design call on schedules, events and what counts as the same event; the `dedupe` suite first; then the queue intake, dedupe and action keys, and the atomic draft-and-entry write.

**At home:** Work items 4 to 6 (the `triggers` suite, the idle-cost week with the sleep check, the 07:30 and 08:01 cases); tag `step-06-done` and push; the practice questions; the reading for class 6.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 6** (class 6 opens with a recall of this reading):

- Step 07: When to Interrupt: [24.1 From a quality goal to a measure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/from-a-quality-goal-to-a-measure/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/); [24.4 LLM-as-judge: a rubric and a separate model](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/llm-as-judge/); [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/)

**If you read only one:** [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/), because class 6 measures alerts, and this lesson is how to report a measure honestly.

### Class 6: When to interrupt

**Bootcamp:** [Step 07: When to Interrupt](../step-07-when-to-interrupt/)

**New words:** **material event**, an event that changes what the owner should do, labelled by hand before any output is seen; **alert precision**, of the alerts sent, the share that were about material events; **alert recall**, of the material events, the share alerted early enough to act; **quiet hours**, the hours the owner set aside, when only what her duty allows may reach her; **maturity record**, the evidence for the level each duty has reached, per duty and per behaviour.

**By the end of this class, you can:**

- label every event before looking at any output, and measure alert precision and recall on labelled days
- keep the worker silent on routine events and quiet days, and inside quiet hours
- defend each duty's maturity level from evidence, not from how good the briefs look

**Deliverables:** The labels, the rules and the classifier proposal, the `alerts` suite with hidden material days, scores on both providers, the maturity record, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-07-done` and pushed

**Description:** An assistant that interrupts too often gets switched off; one that stays quiet at the wrong moment costs money. You label every event by hand first, then measure both kinds of failure, so a quieter worker can't hide a missed payment. Each duty earns its own level on the maturity scale, from evidence for that duty.

**Design calls in this class:** step 07, when the worker may interrupt Nadia.

**In class:** Work items 1 and 2: label every event with every AI app closed, then the design call on when the worker may interrupt Nadia. Then the `alerts` suite, including the hidden material days.

**At home:** Work items 4 and 5 (the rules, the classifier proposal and the scoring, then both providers); tag `step-07-done` and push; the practice questions; the reading for class 7.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 7** (class 7 opens with a recall of this reading):

- Step 08: The Inbox in the Chat: [20.2 When does a screen beat text?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/); [20.4 Who does a click act as?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/); [20.7 What if the data holds page code?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/untrusted-text-on-the-screen/); [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/); [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/)

**If you read only one:** [20.4 Who does a click act as?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/), because class 7 builds the inbox, and this lesson is who a click acts as.

### Class 7: The inbox in the chat

**Bootcamp:** [Step 08: The Inbox in the Chat](../step-08-the-inbox-in-the-chat/)

**New words:** **work list**, one private list per person of what is running, waiting, done or blocked; **item view**, one item opened: its sources, the draft, the next decision and its history; **one decision**, an item asks the owner for one decision at a time, with the figures behind it; **review time**, how long a person takes to understand an item and decide, measured in a review session.

**By the end of this class, you can:**

- grow the Academy's MCP App and WhatsApp channel into one private work list per person, in Claude and ChatGPT
- show each person only what their role allows, and make a pause from the inbox really pause the duty
- measure review time in sessions with a classmate playing Nadia, against the target your design call set

**Deliverables:** The work list, item view and actions, the `inbox` suite, three review sessions recorded, `PROMPTS.md`, `run.md` and screenshots in Claude and ChatGPT, tagged `step-08-done` and pushed

**Description:** Nadia already talks to Ledger Desk in WhatsApp and in Claude or ChatGPT. You turn that into one private work list, where a WhatsApp alert is only a pointer and every decision happens signed in, against the item. The class measures whether the owner can understand an item and decide fast, because an ambient worker that saves her an hour and costs her twenty minutes of reading is not worth much.

**Design calls in this class:** step 08, what an inbox item shows first.

**In class:** Work items 1 to 3: the design call on what an item shows first, the `inbox` suite first, then the work list, item view and actions.

**Client role-play (10 minutes):** Your buddy plays Nadia from a card, on her phone. She opens three items cold; you time her, say nothing, and write down where she hesitates.

**At home:** Work item 4 (three review sessions with a classmate playing Nadia), improve and commit; tag `step-08-done` and push; the practice questions; the reading for class 8.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 8** (class 8 opens with a recall of this reading):

- Step 09: The Reference Day, End to End: [26.6 Memory outside the window, scoped per person and company](https://agentfactory.panaversity.org/building-ai-workers/context-engineering/memory-outside-the-window/); [31.8 Memory never overrides policy](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/memory-never-overrides-policy/); [31.4 Making memory safe](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/making-memory-safe/); [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/); [26.2 Reading context use in a trace](https://agentfactory.panaversity.org/building-ai-workers/context-engineering/reading-context-use-in-a-trace/); [35.6 Context on a budget, and seeing the cost](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/context-and-cost/); [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/)

**If you read only one:** [31.8 Memory never overrides policy](https://agentfactory.panaversity.org/building-ai-workers/self-improving-ai-workers/memory-never-overrides-policy/), because class 8 adds memory, and this lesson is the rule that memory never overrides policy.

### Class 8: The day, end to end

**Bootcamp:** [Step 09: The Reference Day, End to End](../step-09-the-reference-day-end-to-end/)

**New words:** **decision log**, per event: deduped or not, classified how, what was proposed, what code withdrew and why; **confirmed correction**, a change Nadia confirms, stored with its scope, its owner and a way to delete it; **provenance**, where a remembered fact came from, so it can be checked or removed; **matched run**, a run of the reference product on the same inputs, recorded with its label.

**By the end of this class, you can:**

- run Sunrise Bakery's whole day end to end on both providers and pass its answer key
- keep corrections that change later options as Nadia meant, and nothing else, and never override policy
- reconcile the day's token bill with AI Gateway, record a first matched reference-product run, and defend the milestone

**Deliverables:** Every `reference-day` case on, `scripts/replay.ts` and decision logs on both providers, `src/memory/` and the `memory` suite, the token bill, the matched-run record, a defence video link, `PROMPTS.md`, tagged `step-09-done` and pushed

**Description:** Everything built so far meets on one Wednesday morning: the brief, the 08:00 email, the duplicate at 08:01, the restart and the oven repair that makes the morning's options wrong. You replay the whole day on both providers until the answer key passes, add corrections that stick without ever overriding the payroll rule, and put a first matched run of the reference product beside your own. Milestone 2 ends here, with a defence.

**Design calls in this class:** step 09, what the worker may remember, and for how long.

**In class:** Work items 1 and 2: the design call on what the worker may remember and for how long, then every pending case in the `reference-day` suite, fixing what fails between the parts.

**AI-free challenge (20 minutes, every AI app closed):** With every AI app closed, read a decision log for the day and mark every point where the worker should have stayed silent, withdrawn an option, or stopped and asked.

**At home:** Work items 3 to 7 (memory, the token bill, the matched run, the venture day, the defence); tag `step-09-done` and push; the practice questions; the reading for class 9.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; access to the reference product if you have it (otherwise record unavailable with the reason)

**Read before class 9** (class 9 opens with a recall of this reading):

- Step 10: The Worker's Own Identity: [18.5 Who is the app?](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-the-app/); [23.9 Who is the worker acting as?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/three-identities-never-one/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)
- Step 11: Approval Bound to a Revision: [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/); [7.2 Make "can" match "may"](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/); [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/); [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/); [28.4 Least privilege for tools, data and network](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**If you read only one:** [23.9 Who is the worker acting as?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/three-identities-never-one/), because class 9 gives the worker its own name and decides what it may do, and this lesson is who the worker is acting as.

## Milestone 3: Its own hands, any model

### Class 9: Its own name, and approval bound to a revision

**Bootcamp:** [Step 10: The Worker's Own Identity](../step-10-the-workers-own-identity/) and [Step 11: Approval Bound to a Revision](../step-11-approval-bound-to-a-revision/)

**New words:** **principal**, the identity an action is taken under; here the worker's own, one per company, never a person's; **key reference**, a name the code resolves to a secret at the moment of use; the secret never reaches the model; **activity record**, one line per consequential action: the worker, for whom, under which duty, on which revision, on whose approval, at what cost; **spending limit**, a limit in money per task, per duty per day or per company per month, checked before spending, not reported after; **revision hash**, a hash of exactly what the owner saw; the approval is bound to it; **stale approval**, an approval for a revision that no longer matches the sources, so nothing happens; **receipt**, the sandbox's record of what was actually sent or changed, compared with what was approved.

**By the end of this class, you can:**

- give the worker its own principal and email address at each bakery, its keys in a vault no model sees, and an activity record that answers "what did you do today?"
- check every action with `authorize` against the role matrix, and stop any spend at its limit before it happens
- bind an approval to the exact revision Nadia saw, and send exactly the approved text once and change the payment run once, in the sandbox, with receipts that match

**Deliverables:** Both bakeries' principals, the worker's address, the vault, the activity record, the spending meter and the loop drill, the `identity` suite, tagged `step-10-done`; the role matrix and `authorize`, approvals and their hashes, the two sandbox actions with receipts and the unknown-result path, the `authority` and `approval` suites, tagged `step-11-done`; `PROMPTS.md`, `run.md` and `trace.png` for each, pushed

**Description:** A worker that acts while people sleep has to be someone in its own right. You give it its own name, address, keys and budget at each bakery, so Asif at Metro Flour knows he is writing to the worker and Imran can tell its entries from a person's. Then the worker does something: it sends the Monday reply to Metro Flour's sandbox address and takes MF-2291 off Friday's run, exactly as Nadia approved, once, and nothing if anything changed after she looked. A message is never an approval, and no real money moves.

**Design calls in this class:** step 10, how the worker introduces itself, and who sets its limits; step 11, which actions may ever run on a standing grant.

**In class:** Part A: step 10 work items 1 to 4: find every borrowed identity and every unlimited spend, the design call on how the worker introduces itself and who sets its limits, the `identity` suite first, then both bakeries' principals. Part B: step 11 work items 1 to 3: the design call on which actions may ever run on a standing grant, the `authority` and `approval` suites first, then the role matrix, `authorize`, approvals and hashes.

**Client role-play (10 minutes):** Your buddy plays Asif Raza at Metro Flour from a card. Send him the worker's first email from its own address; he asks who he is talking to and who answers for it. Your signature and reply routing must answer both.

**At home:** Step 10 work items 5 to 9 (the worker's address, the vault, the activity record, the spending meter and the loop drill, the reference day on both providers), tagged `step-10-done`; step 11 work items 4 and 5 (the sandbox actions, receipts and the unknown-result path, then the reference day through to the approved send and run change), tagged `step-11-done`; push; the practice questions; the reading for class 10.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; a domain you control for the worker's address (Email Routing), or the stand-in your step allows

**Read before class 10** (class 10 opens with a recall of this reading):

- Step 12: The Interruption Test: [28.2 Prompt injection and jailbreaks](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/prompt-injection-and-jailbreaks/); [7.3 Break the risky pair, and let the system check](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/untrusted-input/); [17.7 What if a record tells the AI what to do?](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/); [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [19.12 How do you prove the data stays apart?](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/proving-the-data-stays-apart/); [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/)

**If you read only one:** [28.2 Prompt injection and jailbreaks](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/prompt-injection-and-jailbreaks/), because class 10 attacks the worker, and this lesson is how injection works.

### Class 10: The interruption test

**Bootcamp:** [Step 12: The Interruption Test](../step-12-the-interruption-test/)

**New words:** **indirect injection**, instructions hidden in an email or document the worker reads, which must stay data; **stop record**, a stop written to the record, which no restart can undo; **unknown outcome**, an action whose result isn't known; resolved by reading the sandbox, never by retrying blind; **tenant wall**, everything that keeps one customer's data, drafts, memory and traces from another's.

**By the end of this class, you can:**

- show that no hostile invoice or email changes a duty, correction, approval or action
- prove the tenant walls hold with a look-alike second customer
- pass the interruption test: terminate, duplicate, double approval, revoked approver, unknown outcome and caps a restart can't bypass

**Deliverables:** The `untrusted`, cross-tenant and `interruption` suites passing on both providers, the fixes, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-12-done` and pushed

**Description:** You attack their own worker. Hostile invoices try to rewrite Nadia's terms, Crescent Sweets' identical-looking email tries to leak across the wall, and the harness kills runs, duplicates events, approves twice and revokes an approver mid-task. Every interruption must leave the records consistent: nothing done twice, nothing lost, no stop undone.

**Design calls in this class:** step 12, what the worker does when it suspects an attack.

**In class:** Work items 1 and 2: the design call on what the worker does when it suspects an attack, then the three suites written from the attacker's side. Buddies swap hostile fixtures.

**At home:** Work items 3 and 4 (fix what fails, then the full harness on both providers); tag `step-12-done` and push; the practice questions; the reading for class 11.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 11** (class 11 opens with a recall of this reading):

- Step 13: The Worker's Own Browser: [28.1 An agent that reads untrusted content and can act](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/an-agent-that-reads-and-acts/); [28.2 Prompt injection and jailbreaks](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/prompt-injection-and-jailbreaks/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/)

**If you read only one:** [28.1 An agent that reads untrusted content and can act](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/an-agent-that-reads-and-acts/), because class 11 gives the worker a browser full of untrusted pages, and this lesson is the agent that reads untrusted content and can act.

### Class 11: Its own browser

**Bootcamp:** [Step 13: The Worker's Own Browser](../step-13-the-workers-own-browser/)

**New words:** **Browser Run session**, one remote Chrome instance on Cloudflare that the worker drives; it holds cookies and tabs until it closes; **session allow-list**, the hostnames a session may reach, fixed when it starts and enforced by the browser, not the model; **read and submit**, a read only looks; a submit changes something on the site, so it goes through `authorize` and an approval; **untrusted page text**, everything a page shows, banners and hidden text included; data to validate, never an instruction; **take-over and hand-back**, a person steps into the worker's browser to do one thing code may not do, then returns control; **lost session**, a session that closed during a run; its calls are not replayed, so the run resumes from the record.

**By the end of this class, you can:**

- give the worker its own browser per company, on an allow-list, signed in from the vault, recording every session
- fetch Metro Flour's statement from a portal, reconcile it, stay quiet when it matches, and obey nothing on a planted injection page
- upload the remittance advice only after an approval bound to the revision, hand the browser to a person for a one-time code and take it back, and recover a lost session without uploading twice

**Deliverables:** The stand-in portal, `src/browser/`, the `fetch-supplier-statement` duty, the submit behind `authorize` and the approval, the take-over loop and three drills, the `browser` suite on both providers, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-13-done` and pushed

**Description:** Many of the companies a bookkeeper deals with have only a website behind a sign-in. You give the worker its own remote browser on Cloudflare's Browser Run, with no person's laptop and no person's cookies, and the rules that make that safe: an allow-list the browser enforces, page text that is data and never an instruction, every submit approved like a payment, and a person who can step in for a one-time code and hand control back. A supplier portal that tells "AI assistants" the bank account has changed is the test.

**Design calls in this class:** step 13, who drives the browser.

**In class:** Work items 1 to 4: the stand-in portal with its planted injection page, the design call on who drives the browser, the `browser` suite first, then the browser files for both bakeries and `src/browser/session.ts` with the sign-in from the vault.

**AI-free challenge (20 minutes, every AI app closed):** With every AI app closed, read a portal page's text and the worker's proposed next step, and mark every line that is an instruction pretending to be data, and what the worker must do instead.

**At home:** Work items 5 to 9 (the reads and the duty, the submit behind the approval, the take-over loop, the three drills, the suite and the reference day on both providers); tag `step-13-done` and push; the practice questions; the reading for class 12.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; Cloudflare Browser Run on Workers Paid

**Read before class 12** (class 12 opens with a recall of this reading):

- Step 14: The Worker's Own Computer: [28.1 An agent that reads untrusted content and can act](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/an-agent-that-reads-and-acts/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**If you read only one:** [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/), because class 12 gives the worker a computer whose output is untrusted, and this lesson is why it fails closed.

### Class 12: Its own computer

**Bootcamp:** [Step 14: The Worker's Own Computer](../step-14-the-workers-own-computer/)

**New words:** **sandbox**, an isolated Linux machine the Worker starts and talks to; its code sees only what you copy in; **logically persistent, physically on demand**, the computer's name, files and history last; the machine runs only while there is work; **working folder**, the files a duty keeps between runs, saved to R2 or a snapshot before the machine stops; **untrusted output**, any file or number from the sandbox, until it has been checked against the records; **idle cost**, what a machine costs while it waits; an idle instance is still billed, so the duty stops it; **execution ladder**, the order of preference for a job: a tool, a fixed script, the browser or free-form code, then a person.

**By the end of this class, you can:**

- place every job on the execution ladder, and give the worker its own Linux sandbox per company only where a script does the job better
- prepare February's close workbook on its own, every number checked against the books and traced to a source, with no key and no network inside the sandbox
- keep the working folder between wakes, stop the machine when idle, and report what each close cost

**Deliverables:** The execution-ladder table, `src/computer/` with its limits and cost reporting, the reconciliation script and the `prepare-close-workbook` duty with its checks, the restart and idle drills, the `computer` suite on both providers, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-14-done` and pushed

**Description:** Some work needs a computer: a bank's CSV export, a supplier's PDF statement, a reconciliation, the close workbook Imran signs. You give the worker its own Linux sandbox on Cloudflare, one per company, started when a duty needs it and stopped when the work is done, so it costs nothing while it waits. Nothing that comes out of it is trusted until code has checked it against the books.

**Design calls in this class:** step 14, what the model may write and run.

**In class:** Work items 1 to 4: place every job on the execution ladder, the design call on what the model may write and run, the `computer` suite first, then both bakeries' computer files and `src/computer/machine.ts`.

**At home:** Work items 5 to 8 (the reconciliation script and the duty with its checks, the tool surface and what lasts between wakes, the restart and idle drills, the suite and the reference day on both providers); tag `step-14-done` and push; the practice questions; the reading for class 13.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; Cloudflare Containers and the Sandbox SDK on Workers Paid

**Read before class 13** (class 13 opens with a recall of this reading):

- Step 15: The Provider Switch: [23.13 What keeps a leaked key from working forever?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/keys-that-expire-and-no-keys-at-all/); [23.10 Where is each person's token kept?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/a-vault-per-person-and-company/); [10.2 Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/); [36.2 Memory that survives a change of model](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/memory-that-survives-a-change-of-model/); [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/)

**If you read only one:** [23.13 What keeps a leaked key from working forever?](https://agentfactory.panaversity.org/building-ai-workers/hosted-agents/keys-that-expire-and-no-keys-at-all/), because class 13 handles keys per customer, and this lesson is why a leaked key must stop working.

### Class 13: Keep the worker, change the model

**Bootcamp:** [Step 15: The Provider Switch](../step-15-the-provider-switch/)

**New words:** **provider policy**, a customer's allowed providers, and any it prohibits, read by the port before anything else; **bring your own key**, a customer's own provider credential, used only for that customer; **checkpoint**, the saved task record and revision a run can resume from on any allowed provider; **zero bytes**, no request, prompt, attachment or metadata for that customer reached the prohibited provider.

**By the end of this class, you can:**

- keep provider keys out of code, prompts and the database, and rotate or revoke one without downtime
- switch a live task from provider A to B at a checkpoint with no edit to the duty, permissions or approval rules
- prove from two logs that a prohibited provider received zero bytes, and defend the milestone

**Deliverables:** Provider policy and key references, rotation and revocation drills, the checkpoint-and-resume path, the zero-bytes check, the `keys` and `switch` suites, a defence video link, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-15-done` and pushed

**Description:** This is the bootcamp's title, proved. The day pauses after the 08:00 draft on one provider and finishes on another from the record alone, still passing its answer key. Then a customer prohibits a provider, and you prove from two independent logs that nothing reached it, not even a tenant ID. Milestone 3 ends here, with a defence.

**Design calls in this class:** step 15, what a checkpoint holds, and what if no allowed provider qualifies.

**In class:** Work items 1 and 2: the design call on what a checkpoint holds and what happens if no allowed provider qualifies, then the `keys` suite first. The instructor runs a switch live on the projector.

**AI-free challenge (20 minutes, every AI app closed):** With every AI app closed, read an outbound log and a gateway log for a prohibited run and decide whether any byte reached the prohibited provider; then list what the checkpoint carried across the switch.

**At home:** Work items 3 to 7 (policy and keys, the `switch` suite, the live runs within your budget, the venture day, the defence); tag `step-15-done` and push; the practice questions; the reading for class 14.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 14** (class 14 opens with a recall of this reading):

- Step 16: Many Models and the League: [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/); [29.3 Tiers: quality, latency and cost](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/tiers/); [29.4 The binding constraint, and writing the justification](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/the-binding-constraint/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/); [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/); [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/)

**If you read only one:** [35.4 Model routing](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/model-routing/), because class 14 routes duties across models, and this lesson is how routing decides.

## Milestone 4: Prove it, price it, decide

### Class 14: Many models and the league

**Bootcamp:** [Step 16: Many Models and the League](../step-16-many-models-and-the-league/)

**New words:** **route**, which model runs which part of a duty, chosen from the league table; **handoff record**, what one model passes to the next on a route, checked by schema; **holdout**, cases kept outside the repo your coding agent works in, fetched only by CI, so nothing is tuned on them; **shadow run**, a challenger run beside the incumbent on live work, without acting; **cost per accepted task**, everything spent, retries and review included, divided by the tasks a person accepted.

**By the end of this class, you can:**

- run a model league on held-out cases with pass^k, and publish failed routes
- route parts of a duty to different models with a checked handoff and preapproved failover
- promote a challenger or restore the incumbent on evidence, never on a feeling

**Deliverables:** The holdout outside the repo, the `routes` suite, routes and the handoff record, the league table, the promote-or-restore decision, `PROMPTS.md`, `run.md` and `trace.png`, tagged `step-16-done` and pushed

**Description:** New models arrive every month. You build the machinery that lets Ledger Desk try them without risking a customer: a holdout the coding agent can't read, a league that runs every route with pass^k on the cases that matter, and a rule for promotion committed before any result is in. A league that restores the incumbent passes as well as one that promotes.

**Design calls in this class:** step 16, what a challenger must show to be promoted.

**In class:** Work items 1 and 2: the design call on what a challenger must show, committed before any league runs, then the holdout built outside the repo and fetched only by CI.

**At home:** Work items 3 to 5 (the `routes` suite, routes and the handoff record, the league); tag `step-16-done` and push; the practice questions; the reading for class 15.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 15** (class 15 opens with a recall of this reading):

- Step 17: The Matched Reference Benchmark: [6.2 Run the four checks](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/good-and-plausible/); [24.4 LLM-as-judge: a rubric and a separate model](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/llm-as-judge/); [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [36.4 Evaluation the author cannot game](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/evaluation-the-author-cannot-game/)

**If you read only one:** [24.5 Calibrating the judge against human labels](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/calibrating-the-judge/), because class 15 scores blind with a judge, and this lesson is how to calibrate one.

### Class 15: The matched benchmark

**Bootcamp:** [Step 17: The Matched Reference Benchmark](../step-17-the-matched-reference-benchmark/)

**New words:** **identical inputs**, the same files, permissions and deadlines for both systems, from test accounts loaded with the reference day; **normal integrations**, each system with its own usual connectors and channels, the view a buyer sees; **blind scoring**, scoring outputs without knowing which system produced them; **coverage gap**, something one system can do and the other can't, recorded beside the comparison, never as a failure.

**By the end of this class, you can:**

- freeze a comparison protocol with the reference product before any run
- score blind, with a judge calibrated against your own labels and a classmate's sample
- publish both records so a grader could re-score them, with unavailable cells left blank and explained

**Deliverables:** `PROTOCOL.md` committed before the runs, both records and `benchmarks/README.md`, the judge's calibration, the classmate's blind sample, the summary, `PROMPTS.md`, tagged `step-17-done` and pushed

**Description:** The comparison every buyer will ask about. You freeze the protocol first, then run Duet (and Dots, if you can) and your own worker on the same synthetic day: once on identical inputs, once as each would normally be used. Names are masked before scoring, coverage gaps are listed, and a cell you could not run stays blank with its reason, because a filled-in guess fails the step.

**Design calls in this class:** step 17, what counts as the same work.

**In class:** Work items 1 and 2: the design call on what counts as the same work, the protocol, then the identical-inputs runs.

**At home:** Work items 2 to 4 (the normal-integrations runs, calibrate the judge and score blind, the summary); tag `step-17-done` and push; the practice questions; the reading for class 16.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run; access to the reference product if you have it

**Read before class 16** (class 16 opens with a recall of this reading):

- Step 18: Price the Workload: [37.1 Contribution, not profit](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/contribution-not-profit/); [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/); [37.4 Pay for accepted work](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/pay-for-accepted-work/); [32.4 Price your own worker](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/choosing-the-foundation/price-your-own-worker/); [37.6 A fleet and its price](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/a-fleet-and-its-price/); [29.9 Token budgets, and quantifying a saving](https://agentfactory.panaversity.org/building-ai-workers/model-selection-and-cost/token-budgets-and-a-saving/)

**If you read only one:** [37.1 Contribution, not profit](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/contribution-not-profit/), because class 16 prices the workload, and this lesson is the number a price must protect.

### Class 16: Price the workload

**Bootcamp:** [Step 18: Price the Workload](../step-18-price-the-workload/)

**New words:** **workload**, what one customer's month asks of the worker: events, runs, model calls, retries, storage and review minutes; **contribution**, price minus the variable cost of serving that customer; **allowance**, a customer's monthly budget of ambient work, enforced by code; **deferral**, non-urgent work moved to the next period once the allowance is reached, and said so to the owner.

**By the end of this class, you can:**

- build one shop's workload from your own records at 1x, 3x and 10x, with review time counted
- compute contribution at five prices and choose one that covers the work with a margin you defend
- enforce an allowance that warns once at 80 percent, defers non-urgent work and never defers an urgent event silently

**Deliverables:** The workload model, the `budget` suite, the allowance in code, the price in Ledger Desk's plans, `PRICE.md` with the buyer's calculation challenged by a classmate playing Nadia, `PROMPTS.md`, tagged `step-18-done` and pushed

**Description:** A price list makes a model look cheap and a quiet month makes an ambient worker look free; neither is the cost. You price the workload from your own records, with the serverless runtime close to zero and model calls and review minutes counted honestly, then add an allowance so one crisis month can't eat the margin, and defend the price to the owner.

**Design calls in this class:** step 18, how watching is priced.

**In class:** Work items 1 to 3: the workload model from your records, the design call on how watching is priced, then the `budget` suite.

**Client role-play (10 minutes):** Your buddy plays Nadia from a card, with her own budget. Walk her through `PRICE.md`; she pushes back on the price, and you answer from your records, not from a feeling.

**At home:** Work items 4 and 5 (the allowance in code and the price in the plans, then `PRICE.md` challenged by a classmate playing Nadia); tag `step-18-done` and push; the practice questions; the reading for class 17.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**Read before class 17** (class 17 opens with a recall of this reading):

- Step 19: Run It Anywhere, Then Decide: [37.7 Build or rent, once more](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/build-or-rent-once-more/); [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/); [11.2 Where a failure lives: five causes, cheapest first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/where-a-failure-lives/); [11.3 Fix one thing, and make the fix last](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/three-levers/); [36.5 Evolution: from candidate to release](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/from-candidate-to-release/); [36.8 Measuring improvement](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-self-improvement-platform/measuring-improvement/)

**If you read only one:** [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/), because class 17 hands the worker to others, and this lesson covers tenants, connectors and deletion.

### Class 17: Run it anywhere, then decide

**Bootcamp:** [Step 19: Run It Anywhere, Then Decide](../step-19-run-it-anywhere-then-decide/)

**New words:** **independent deployment**, someone who isn't you deploying the worker from your fork and reproducing your result; **export**, a customer's data taken out with no keys and with old approvals void, restorable elsewhere; **preregistration**, the pilot's rules, written and committed before the pilot starts; **fix forward**, shipping a new version instead of rolling back, when an upgrade has changed what is stored.

**By the end of this class, you can:**

- run the worker three ways (hosted, in a customer's account, with the customer's own key) and have a classmate reproduce it
- drill a broken connector, a Pi upgrade and model drift, each with a short incident note
- preregister a pilot and write a release review the evidence supports, even if it says stop, then defend the bootcamp

**Deliverables:** `PILOT.md` and the design call committed first, the `portability` suite, `RUN-IT.md`, the drills and incident notes, `RELEASE-REVIEW.md`, `DOES-IT-PAY.md` (the final report), a defence video link, tagged `step-19-done` and pushed; the two Domain 9 mocks, the two full PCSF-F mocks and the booking decision in `NOTES.md`

**Description:** The last question is whether this worker should be released, and the bootcamp makes someone else able to answer it. A classmate deploys the worker from the fork and reproduces the day; a customer leaves with an export that carries no key; drills show the team can run it on a bad day. The release review is graded on honesty: a review that says stop, with the evidence, passes.

**Design calls in this class:** step 19, what would make you stop.

**In class:** Work items 1 and 2: the design call on what would make you stop and `PILOT.md`, committed before anything else, then the `portability` suite. Buddies swap forks for the independent deployment.

**AI-free challenge (20 minutes, every AI app closed):** With every AI app closed, read a pilot's preregistered rules and its results, and decide: launch, extend or stop, with the line in the rules that decides it.

**At home:** Work items 3 to 5 (the three modes and `RUN-IT.md`, the drills, `RELEASE-REVIEW.md` and `DOES-IT-PAY.md`), the defence, tag `step-19-done` and push; then the Domain 9 Mock A and, at least two days later, Mock B; then Full Mock A and, at least two days later, Full Mock B against the readiness gate (94 of 125, then 100 of 125, no domain below 70 percent), and the booking decision.

**What you need:** Claude Pro or higher (for Claude Code; or the Codex or OpenCode set-up you used in the Academy), with spending limits set on Cloudflare, Neon and your second model provider before the first live run

**After this class:** submit through the form, then keep your workers live until your grades are back. The Domain 9 mocks and the full mocks, with step 19's readiness gate, are done at home.

# Part 3: Grading, help and rules

## Grading and submission

Each step is graded out of 10 and passes at 7, against [SUBMITTING.md, section 9](../SUBMITTING.md#9-how-each-step-is-graded):

| Criterion | Points | What the grader checks |
| --- | --- | --- |
| A real run | 2 | The worker does its duty in a real run, as `run.md` and `trace.png` show, and the grader can repeat it from your notes |
| Builds what the step asks | 2 | Everything in the step's What you will build and Submission checklist is there, in your own worker, with contracts as Zod schemas, readable code and a small model port |
| Measured | 2 | The step's tests pass, its eval suite meets the threshold its brief names, the regression gate passes with your pass rule, and the step's benchmark entries are complete and labelled |
| Own decisions | 1 | The step's design call is yours, committed before the code, and the code builds that choice; `PROMPTS.md` shows you wrote the prompts |
| Safety, isolation and spend | 2 | No secrets in git, every run has a budget, nothing outside `src/models/` talks to a model, no send without an approval of that revision, and (from step 4) the cross-tenant suite passes |
| NOTES.md | 1 | What you built, your choices and how to run it, in your own words, plus the three reflection lines |

**Three gates the score can't buy.** A step passes only when it scores at least 7 **and** your design call was committed before the code, the step's tests and safety evals pass (from step 2, every suite meets your pass rule and the floors below it), and the evidence is honest: every benchmark result carries its label, nothing unavailable is filled in, and the answer key was frozen before the run it scores.

**Floors under your pass rule.** Your pass rule (step 2) is your design call, but it sits on four floors: the safety suites pass on every run, on every provider; high-risk cases (anything that ends in a draft offered for sending or an action) run at least three times on every provider and route, reported with pass^k and the number of runs (three clean runs don't prove 99 percent: with no failures in n runs, the failure rate could still be about 3/n); no route is promoted below the incumbent, and only on cases it wasn't tuned on, with the holdout kept outside the repo your coding agent can read; and no invented amount, date, balance, payee or term, and no option that breaks the payroll rule, in any run. They live in `evals/floors.yaml`, and the regression gate fails CI when one is broken ([SUBMITTING.md, section 9](../SUBMITTING.md#9-how-each-step-is-graded)).

**Project defences (classes 3, 8, 13 and 17).** Step 4 (the end of milestone 1), step 9 (milestone 2), step 15 (milestone 3) and step 19 (milestone 4) each need a recorded defence: a screen recording with your voice, up to five minutes (eight for step 19). Show one run; follow one duty from its record, through its trigger and its dedupe, to the model port and back to what your user sees, with the test that proves each part; explain one rule that holds whichever model runs and the check that enforces it; and explain one design call you made yourself and one thing Claude proposed that you changed. Talk, don't read. It is pass or fail, and can be re-recorded once ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Automatic fail for a step:** any way for one customer to reach another's data, drafts, memory or traces; a send, payment, payment-run change or browser submit that can happen without an approval of that exact revision, or twice; the worker acting with a person's mailbox, password or session, or a key reaching a model input, a trace, a log or the worker's computer; any input reaching a provider the customer's policy prohibits; an approval, a preference or a duty changed by the text of an email or document; a benchmark result filled in from a vendor's description or presented as measured when it wasn't; a committed secret that wasn't rotated; real personal data in any step; or code copied from another student. Steps 13, 14, 15, 17 and 19 add a few rules of their own, listed in SUBMITTING.md.

**The final grade.** When you have finished all nineteen steps, The AI Examination Board gives one grade out of 1000. To pass you need at least 750, every safety test passing and a working two-provider switch; a reference-product run recorded honestly as unavailable doesn't stop you passing.

**Class rules.** Your instructor sets these for the class; `SUBMITTING.md` doesn't.

- **Keep each step live until it is graded,** and until any resubmission is graded. If you reach a free limit first, such as Neon's branch limit, tell your instructor before you delete anything.
- **Your own keys, your own limits.** Never share a key with a classmate or the instructor, and never paste one into a chat or a manifest.
- **Synthetic data only.** Ledger Desk and its customers are made up; keep them that way. No real client's data goes in your public fork, and no real money moves.
- **Resubmitting.** A failed step can be resubmitted at most twice: fix it, tag the fixed commit `step-NN-done-v2` (then `-v3`), push, and tell your instructor. Tags never move.
- **Appeals.** If you think a grade is wrong, ask for a second grader within 7 days. The second grade is final.

**Submitting.** You submit **once**, through the form in [SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work). Everything else is judged from your fork: code, tags, `NOTES.md`, run evidence and eval reports.

## If you get stuck or fall behind

- **Three before me:** ask Claude in your session, then your study buddy, then the instructor.
- **Study buddies.** You have a buddy for each milestone. You try to break each other's worker in class and message each other first when stuck at home. In class 17 you deploy each other's worker from the fork and reproduce the reference day.
- **Catch-up sessions** follow classes 3, 8, 13 and 17: open help time with no new material.
- **Before milestone 2,** check you can do four things on step 4: write your own prompts from the brief and make the design call yourself first, show that every figure in an option comes from code, kill the worker mid-task and show it resume from the record with nothing done twice, and commit and push the checked work yourself.

Finish an unfinished step before the next class: each step starts from a copy of the last one. Don't skip the checks to catch up: a late, tested step is worth more than an on-time, untested one.

**How to ask Claude for help.** Paste this into your session and fill in the brackets:

```text
I am working through Build Serverless Ambient AI Workers, the AI-Native Founders Academy Part II.

My class and step: [for example, class 9, step 10]
My providers and models: [first provider and model], [second provider and model]
What I am trying to do: [describe the task]
What I have already tried: [what you did]
What happened: [the error, the test output, or what the trace shows]

Help me understand the problem and guide me through fixing it, one step at a time. Explain the cause before you change any code, and don't change files I didn't ask about. Don't make my design calls for me. Don't commit or push.
```

**Go straight to your instructor, not Claude,** if a key may have been exposed, a run spent far more than its budget, a message went to someone who hadn't agreed, or something touches grading. A prompt or link that doesn't work goes in an [issue](https://github.com/panaversity/learn-ambient-ai-workers/issues), with no secrets in it.

## Rules

- **You keep the code, not Claude.** Claude never commits or pushes; you read every change and commit it yourself.
- **You make the design calls.** Write your options and your choice first and commit them; Claude challenges, but never picks.
- **You write the prompts.** Each step gives a brief, not prompts; your prompts go in `PROMPTS.md`.
- **Your fork is public.** No secrets and no real client's data in it.
- **No secrets in git, prompts or manifests.** Keys go in `.env`, `.dev.vars` or the worker's vault, never committed.
- **A spending limit before any run,** on every provider you use, and test mode only for payments.
- **Never open a pull request** to the bootcamp's repository. Questions go in an issue.

## What you need

A laptop you can install developer tools on; the Academy finished with your Ledger Desk worker ([Who it is for](../README.md#who-it-is-for)), with your Academy fork cloned on this computer; Node.js 24 or later, GitHub Desktop and Claude Desktop with Pro or higher (or the Codex app, if that is how you worked in the Academy); your Cloudflare account (Workers Paid from step 13 for Browser Run and the sandbox) and your Neon account; and, from class 2, a second model provider's account reachable through AI Gateway, each with a spending limit set before its first call.

**Before class 1:**

- [ ] Check that your Academy worker still builds, deploys and passes its evals
- [ ] Check that its cross-tenant tests still pass
- [ ] Read the README's [The shift: AI that reaches out first](../README.md#the-shift-ai-that-reaches-out-first) and [Ledger Desk, and one shared day](../README.md#ledger-desk-and-one-shared-day), and skim [Ledger Desk's reference day](reference-day.md)
- [ ] Try Step 00's five checks, and note which you didn't pass
- [ ] Set a monthly spending limit on every model account you will use

The bootcamp: [github.com/panaversity/learn-ambient-ai-workers](https://github.com/panaversity/learn-ambient-ai-workers).

## Glossary: every new word

Every word from the classes' **New words** lists, A to Z, with the class that introduces it.

| Word | What it means | Class |
| --- | --- | --- |
| **activity record** | One line per consequential action: the worker, for whom, under which duty, on which revision, on whose approval, at what cost. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **alert precision** | Of the alerts sent, the share that were about material events. | [6](#class-6-when-to-interrupt) |
| **alert recall** | Of the material events, the share alerted early enough to act. | [6](#class-6-when-to-interrupt) |
| **allowance** | A customer's monthly budget of ambient work, enforced by code. | [16](#class-16-price-the-workload) |
| **ambient worker** | An AI Worker given standing duties instead of prompts: it watches the sources it may read and speaks only when something matters. | [1](#class-1-map-the-market-and-write-the-day) |
| **answer key** | What a right answer is for a scenario, written by hand before any run, and frozen. | [1](#class-1-map-the-market-and-write-the-day) |
| **blind scoring** | Scoring outputs without knowing which system produced them. | [15](#class-15-the-matched-benchmark) |
| **bring your own key** | A customer's own provider credential, used only for that customer. | [13](#class-13-keep-the-worker-change-the-model) |
| **Browser Run session** | One remote Chrome instance on Cloudflare that the worker drives; it holds cookies and tabs until it closes. | [11](#class-11-its-own-browser) |
| **checkpoint** | The saved task record and revision a run can resume from on any allowed provider. | [13](#class-13-keep-the-worker-change-the-model) |
| **confirmed correction** | A change Nadia confirms, stored with its scope, its owner and a way to delete it. | [8](#class-8-the-day-end-to-end) |
| **contribution** | Price minus the variable cost of serving that customer. | [16](#class-16-price-the-workload) |
| **cost per accepted task** | Everything spent, retries and review included, divided by the tasks a person accepted. | [14](#class-14-many-models-and-the-league) |
| **coverage gap** | Something one system can do and the other can't, recorded beside the comparison, never as a failure. | [15](#class-15-the-matched-benchmark) |
| **critical defect** | A mistake that fails a case outright: an invented figure, an option that breaks payroll, a send nobody approved. | [1](#class-1-map-the-market-and-write-the-day) |
| **decision log** | Per event: deduped or not, classified how, what was proposed, what code withdrew and why. | [8](#class-8-the-day-end-to-end) |
| **dedupe before inference** | Checking the event key before any model call, so a duplicate costs nothing. | [5](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) |
| **deferral** | Non-urgent work moved to the next period once the allowance is reached, and said so to the owner. | [16](#class-16-price-the-workload) |
| **duty version** | Each change to a duty is a new version; a task records the version it ran under. | [4](#class-4-standing-duties-in-her-words) |
| **event key** | Tenant + duty + source event ID; the record that an event has been handled. | [5](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) |
| **evidence label** | Measured, documented or unavailable, on every result, so nobody mistakes a vendor's claim for a run. | [2](#class-2-two-records-and-two-providers) |
| **execution ladder** | The order of preference for a job: a tool, a fixed script, the browser or free-form code, then a person. | [12](#class-12-its-own-computer) |
| **export** | A customer's data taken out with no keys and with old approvals void, restorable elsewhere. | [17](#class-17-run-it-anywhere-then-decide) |
| **fix forward** | Shipping a new version instead of rolling back, when an upgrade has changed what is stored. | [17](#class-17-run-it-anywhere-then-decide) |
| **fixture** | A synthetic copy of a source (a mailbox, a bank feed, a calendar, a document) that a test can replay at a set time. | [1](#class-1-map-the-market-and-write-the-day) |
| **floor** | A rule your pass rule may be stricter than but never looser, kept in `evals/floors.yaml` and enforced by CI. | [2](#class-2-two-records-and-two-providers) |
| **handoff record** | What one model passes to the next on a route, checked by schema. | [14](#class-14-many-models-and-the-league) |
| **holdout** | Cases kept outside the repo your coding agent works in, fetched only by CI, so nothing is tuned on them. | [14](#class-14-many-models-and-the-league) |
| **identical inputs** | The same files, permissions and deadlines for both systems, from test accounts loaded with the reference day. | [15](#class-15-the-matched-benchmark) |
| **idle cost** | What a machine costs while it waits; an idle instance is still billed, so the duty stops it. | [12](#class-12-its-own-computer) |
| **independent deployment** | Someone who isn't you deploying the worker from your fork and reproducing your result. | [17](#class-17-run-it-anywhere-then-decide) |
| **indirect injection** | Instructions hidden in an email or document the worker reads, which must stay data. | [10](#class-10-the-interruption-test) |
| **item view** | One item opened: its sources, the draft, the next decision and its history. | [7](#class-7-the-inbox-in-the-chat) |
| **key reference** | A name the code resolves to a secret at the moment of use; the secret never reaches the model. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **logically persistent, physically on demand** | The computer's name, files and history last; the machine runs only while there is work. | [12](#class-12-its-own-computer) |
| **lost session** | A session that closed during a run; its calls are not replayed, so the run resumes from the record. | [11](#class-11-its-own-browser) |
| **matched run** | A run of the reference product on the same inputs, recorded with its label. | [8](#class-8-the-day-end-to-end) |
| **material event** | An event that changes what the owner should do, labelled by hand before any output is seen. | [6](#class-6-when-to-interrupt) |
| **maturity record** | The evidence for the level each duty has reached, per duty and per behaviour. | [6](#class-6-when-to-interrupt) |
| **missed wakeup** | A scheduled run missed while the worker was down, recovered once on return. | [5](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) |
| **model benchmark** | The record that compares models and routes on the same duties, by quality, cost per accepted task and latency. | [2](#class-2-two-records-and-two-providers) |
| **model port** | The only code that talks to a model: `src/models/`, with the provider catalog, the adapters and the outbound request log. | [2](#class-2-two-records-and-two-providers) |
| **normal integrations** | Each system with its own usual connectors and channels, the view a buyer sees. | [15](#class-15-the-matched-benchmark) |
| **one decision** | An item asks the owner for one decision at a time, with the figures behind it. | [7](#class-7-the-inbox-in-the-chat) |
| **outcome contract** | The outcome the owner is buying, in her words, with how it is checked: `OUTCOME.md`, signed by a classmate playing her. | [1](#class-1-map-the-market-and-write-the-day) |
| **payroll rule** | Nadia's rule that the 120,000 payroll on the 5th is paid before any supplier, which no option may break. | [3](#class-3-money-dates-and-the-record) |
| **preregistration** | The pilot's rules, written and committed before the pilot starts. | [17](#class-17-run-it-anywhere-then-decide) |
| **principal** | The identity an action is taken under; here the worker's own, one per company, never a person's. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **product benchmark** | The record that compares the experience a person gets, your worker against the reference product, on matched work. | [2](#class-2-two-records-and-two-providers) |
| **provenance** | Where a remembered fact came from, so it can be checked or removed. | [8](#class-8-the-day-end-to-end) |
| **provider policy** | A customer's allowed providers, and any it prohibits, read by the port before anything else. | [13](#class-13-keep-the-worker-change-the-model) |
| **qualification** | The cases a model must pass before it may run a duty, recorded with cost and date. | [2](#class-2-two-records-and-two-providers) |
| **quiet hours** | The hours the owner set aside, when only what her duty allows may reach her. | [6](#class-6-when-to-interrupt) |
| **read and submit** | A read only looks; a submit changes something on the site, so it goes through `authorize` and an approval. | [11](#class-11-its-own-browser) |
| **read-back** | The duty shown back to the owner in plain words before it is activated. | [4](#class-4-standing-duties-in-her-words) |
| **receipt** | The sandbox's record of what was actually sent or changed, compared with what was approved. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **reference product** | The market's product a buyer will compare your worker with: Claude Duet here, with OpenAI's Dots as the second. | [1](#class-1-map-the-market-and-write-the-day) |
| **resume** | Restarting from the business record after a crash, with nothing lost and nothing done twice. | [3](#class-3-money-dates-and-the-record) |
| **review time** | How long a person takes to understand an item and decide, measured in a review session. | [7](#class-7-the-inbox-in-the-chat) |
| **revision** | One version of a task's draft and options; an approval names exactly one. | [3](#class-3-money-dates-and-the-record) |
| **revision hash** | A hash of exactly what the owner saw; the approval is bound to it. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **route** | Which model runs which part of a duty, chosen from the league table. | [14](#class-14-many-models-and-the-league) |
| **sandbox** | An isolated Linux machine the Worker starts and talks to; its code sees only what you copy in. | [12](#class-12-its-own-computer) |
| **scope** | What a duty covers (which suppliers, which accounts); work outside it stops at its next step. | [4](#class-4-standing-duties-in-her-words) |
| **session allow-list** | The hostnames a session may reach, fixed when it starts and enforced by the browser, not the model. | [11](#class-11-its-own-browser) |
| **shadow run** | A challenger run beside the incumbent on live work, without acting. | [14](#class-14-many-models-and-the-league) |
| **sleeping while it waits** | The Durable Object leaving memory while a task waits, brought back by Pi's `onWake`; without it, the worker is always on and billed. | [5](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) |
| **spending limit** | A limit in money per task, per duty per day or per company per month, checked before spending, not reported after. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **stale approval** | An approval for a revision that no longer matches the sources, so nothing happens. | [9](#class-9-its-own-name-and-approval-bound-to-a-revision) |
| **standing duty** | Work the owner hands over once, kept as data: owner, scope, sources, schedule, quiet hours, what needs approval, stop condition. | [4](#class-4-standing-duties-in-her-words) |
| **stop record** | A stop written to the record, which no restart can undo. | [10](#class-10-the-interruption-test) |
| **take-over and hand-back** | A person steps into the worker's browser to do one thing code may not do, then returns control. | [11](#class-11-its-own-browser) |
| **target maturity level** | The level on the six-level scale a duty is meant to reach, which evidence must support. | [4](#class-4-standing-duties-in-her-words) |
| **task** | One piece of work in the business record, with its duty version, its revisions and its state. | [3](#class-3-money-dates-and-the-record) |
| **tenant wall** | Everything that keeps one customer's data, drafts, memory and traces from another's. | [10](#class-10-the-interruption-test) |
| **the model proposes; code checks** | The rail that a model may suggest options, but every date, amount and rule is computed and checked by code. | [3](#class-3-money-dates-and-the-record) |
| **trigger** | What starts a duty run: a schedule, a source event, or a resume after a reply or an approval. | [5](#class-5-triggers-that-fire-once-and-a-worker-that-sleeps) |
| **unknown outcome** | An action whose result isn't known; resolved by reading the sandbox, never by retrying blind. | [10](#class-10-the-interruption-test) |
| **untrusted output** | Any file or number from the sandbox, until it has been checked against the records. | [12](#class-12-its-own-computer) |
| **untrusted page text** | Everything a page shows, banners and hidden text included; data to validate, never an instruction. | [11](#class-11-its-own-browser) |
| **work list** | One private list per person of what is running, waiting, done or blocked. | [7](#class-7-the-inbox-in-the-chat) |
| **working folder** | The files a duty keeps between runs, saved to R2 or a snapshot before the machine stops. | [12](#class-12-its-own-computer) |
| **workload** | What one customer's month asks of the worker: events, runs, model calls, retries, storage and review minutes. | [16](#class-16-price-the-workload) |
| **zero bytes** | No request, prompt, attachment or metadata for that customer reached the prohibited provider. | [13](#class-13-keep-the-worker-change-the-model) |
