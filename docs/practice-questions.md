# The practice-questions skill: practise one question at a time

The **practice-questions** skill is the bootcamp's second skill (in [`skills/practice-questions/`](../skills/practice-questions/), with a zip for the chat tab in [`skills/`](../skills/)). It comes with your fork, in `.claude/skills/` for Claude Code and `.agents/skills/` for Codex, and you check it works in [Step 00](../step-00-readiness-check/README.md#build-it-with-claude), instruction 2. Use it at home, in a new session in your fork (or the chat tab):

```text
Practice questions for class 9.
Practice questions for step 6.
Use the practice-questions skill for the book's questions for step 07.
```

## How a session goes

1. It finds the questions from your words: a class gives its steps in order, and a step gives its twelve to fourteen PCSF-F Domain 9 questions (steps 1 to 19).
2. It shows **one question at a time, word for word**, and waits. Before you answer it gives no help at all: no hints, no meanings. Choose your best answer first, even a guess.
3. Code checks your answer against the bootcamp's key (Claude never decides it). Then Claude says if you were right, why the right answer is right, why your choice was wrong, and which book lesson to read.
4. Now ask anything: what a word means, what the scenario said, what each option meant, or an explanation in Urdu or Roman Urdu.
5. At the end you get your score by objective and the two lines for the step's `NOTES.md`: `Practice: 11 of 14 (1 B, 2 D, …)` and `Missed: 4 (Domain 9, 9.3, re-read 38.2), …` ([the layout](notes-template.md)).

The practice questions aren't graded. Answer each on your own first: the point is to find what you don't know yet. In a class they are home work: no class time goes to them.

## More questions

- **The book's own quizzes.** Every lesson in the book ends with a *Check yourself* quiz. The skill copies the quizzes of a step's *Learn first* lessons, with the book's answers, and runs them the same way.
- **New questions.** Ask for more ("write 10 more questions for step 08") and Claude writes a set on that step's lessons only, with its key written first and checked by code before you see a question. They are Claude-written, and their keys aren't checked by an expert.
- **A new mock.** Ask for one ("make me a new Domain 9 mock", "make me a new full mock") and it writes 20 Domain 9 questions, or 125 in the exam's domain counts, and runs it timed with no help until the end. A generated mock never counts toward step 19's readiness gate.

## The four mocks

**It can run the bootcamp's four mocks as timed sittings** (step 19's [readiness gate](../step-19-run-it-anywhere-then-decide/README.md#the-readiness-gate-and-booking)): Mock A and Mock B (20 Domain 9 questions, 35 minutes) and Full Mock A and Full Mock B (125 questions, 210 minutes). Say `Mock A` or `Full Mock A` in a new session when you are ready to sit it in one go: the skill starts the clock, shows one question at a time, records your answer with no verdict and no help of any kind, and only when you finish gives your score by domain, then goes through each question you missed and answers your questions. Your answers (question numbers and letters only) are saved in `step-19-run-it-anywhere-then-decide/work/<mock>/my-answers.md`, for example `work/full-a/my-answers.md`. You can also sit the mocks on paper, with every AI app closed. Either way, never paste or copy a mock question into a chat or a file yourself.

## What it never does

It never runs the Academy's own mocks or the exam guide's sample questions, never shows a mock question outside a timed sitting, and never gives an answer before you have given yours.

## Setting it up

The skill reads the book from its website, [agentfactory.panaversity.org](https://agentfactory.panaversity.org/). In the Code tab it reaches the book through your computer's network. In the chat tab, in **Settings → Capabilities**, turn on code execution and allow network access for code, with `agentfactory.panaversity.org` among the allowed domains (or all domains), upload `skills/practice-questions-skill.zip`, and start a new chat. The first time in a chat it runs its self-test (37 tests); if that fails, don't trust it.

In the chat tab the skill can't see your folder. Attach the step's `README.md` when it asks, or run it in a session in your fork instead.
