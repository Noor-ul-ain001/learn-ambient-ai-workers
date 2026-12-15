# Step 11: Approval Bound to a Revision

Until now the worker only prepared. In this step it may **act**, once, in a sandbox, and only with permission. You build a deny-by-default **role matrix** per duty (what the owner, the accountant and a viewer may do), and **approvals bound to the exact revision**: tenant, action, parameters, revision hash, approver, expiry and action key. A later source version makes an earlier approval stale; the current policy is checked again at the moment of action. Then the worker sends Nadia's approved reply to Metro Flour and removes MF-2291 from Friday's run, both in the sandbox, each **verified by a receipt**. This is maturity level 4, sandbox only.

> 🚀 **For your venture:** for Ledger Desk, Imran already approves entries and signs off the close. Now Nadia approves an action the worker prepared, and her approval covers exactly what she saw: if the bank feed changes after she taps approve, the worker stops and asks again.

> 🏁 **Meet or beat Duet and Dots:** Both products ask before important actions. Yours binds each approval to the exact revision the person saw, and checks policy again at the moment of action. An enterprise can add its own checks here, which a vendor's design does not allow.

> 🎓 **In a class?** This step is part of **class 9 of 17**, with step 10. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan and the brief. In class: work items 1 to 3 (second meeting). At home: work items 4 and 5, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.7 One inbox, and an approval bound to a revision](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/). One inbox per person, and approvals that go stale when the facts change.
- [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/). The autonomy ladder: which rung each action sits on, and who decides.
- [7.2 Make "can" match "may"](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/). Make what the worker can do match what it may do, in code.
- [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/). Waiting for an approval without paying for the wait.
- [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/). Approvals at the level of the action and of the process.
- [28.4 Least privilege for tools, data and network](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/). Give the sandbox actions only the access they need.
- [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/). Who signs before it leaves.

**Official docs**

- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation). A confirmation in the chat, if your app uses one.
- [Workflows: wait for an event](https://developers.cloudflare.com/workflows/build/events-and-parameters/). Waiting for an approval without paying for the wait.

## Why this step matters

An approval that isn't bound to what the person saw can be reused for something else: a changed amount, a different recipient, a stale option. In bookkeeping that is how money leaves by mistake. Binding the approval to a revision hash, and checking policy again at the moment of action, is what lets a worker act on its own at all.

## The part you build: authority and approvals

- **What it is.** `src/policy/`: the role matrix per duty, `authorize`, approvals bound to revisions, standing grants, and the sandbox actions with receipts.
- **Why an ambient worker needs it.** Level 4 is one bounded, authorized action, verified. Without exact approvals, it is a liability.
- **The contract.** `authorize(tenant, person, duty, action, parameters, revision)` is the only gate before any consequential action; it denies by default, checks the role, the approval or standing grant, the revision hash and the expiry, and returns a reason a person can read.
- **The two benchmarks.** The product record gains approval effort and any action taken without an exact approval (which must be zero).

## What you will learn

- Write a deny-by-default role matrix per duty
- Bind an approval to tenant, action, parameters, revision, approver, expiry and action key
- Reject a stale approval when the sources change
- Re-check policy at execution time
- Verify an action by its receipt, and handle an unknown result

## What you will build

- The role matrix as data, per duty and role
- `authorize` and approvals bound to revision hashes, with expiry and action keys
- Standing grants an owner can give for a duty, narrow and revocable
- Two sandbox actions in the sources Worker: send a reply, and change the payment run; each returns a receipt
- The `authority` and `approval` suites

## Key concepts

- **Role matrix**: what each role may do for each duty; anything not listed is denied.
- **Revision hash**: a hash of everything the approver saw: the action, its parameters and the source versions.
- **Stale approval**: an approval whose revision no longer matches the sources; it must be refused.
- **Standing grant**: an owner's permission for a narrow class of actions on a duty, without asking each time.
- **Receipt**: the sandbox's confirmation of what happened, checked against what was approved.

## Prerequisites

- [Step 10: The Worker's Own Identity](../step-10-the-workers-own-identity/), tagged `step-10-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-11-approval-bound-to-a-revision/`. Copy step 10's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-11-<part>`, branch Neon `ambient-step-11` from `ambient-step-10`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything. The sources Worker gains its two sandbox actions in this step.

### The goal

On Sunrise Bakery's day, after 08:30, Nadia approves the Monday reply; the worker sends exactly that text to Metro Flour's sandbox address once and removes MF-2291 from Friday's run once, and both receipts match what she approved. If any source changes between her approval and the action, nothing happens and she is asked again.

### The architecture

- `authorize` is the only caller of the sandbox actions; the architecture check enforces it.
- Approvals are stored in Neon with the revision hash; the hash covers the action, every parameter and the versions of the sources behind them.
- Every action has an action key; a repeated approval or a retry finds the earlier receipt instead of acting again.
- A timeout or an unclear response is recorded as **unknown**, never as success, and is resolved by reading the sandbox before any retry.

### The rails

- **Ask before you act.** No action without an exact approval or a standing grant for that duty.
- **A message is never an approval:** "Approved" in an email from Metro Flour approves nothing.
- **No real money.** Payments and sends only in the sandbox.
- **Never change a rule and the code it governs in the same change.**

### Your design call: which actions may ever run on a standing grant?

Yours: which actions, if any, an owner may grant standing permission for (a reminder to a supplier? a payment-run change below an amount?), with what limits, and which always need a fresh approval. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-11: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: the worst action my standing grant allows on a day when the sources are wrong, and how much it would cost Nadia.

### The work, in order

1. Make your design call and commit it.
2. The `authority` and `approval` suites first: a viewer approving, the accountant approving a payment, an expired approval, a stale revision after a new bank row, a double approval, an email saying "approved", Crescent Sweets' approval replayed for Sunrise Bakery.
3. The role matrix and `authorize`, then approvals and their hashes.
4. The two sandbox actions and their receipts, and the unknown-result path.
5. Run the reference day through to the approved send and run change, on both providers.

### Evidence to commit

`src/policy/`, the role matrix, the `authority` and `approval` suites and reports, the receipts, `run.md` and `trace.png` for the approved send, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- Every action not in the role matrix is denied, with a readable reason.
- Changing any byte of an approved action's parameters, or any source behind it, makes the approval stale.
- Two approvals of the same revision produce one action and one receipt.
- Using an approval is one transaction: it marks the approval used and records the action it authorised together, so a crash between them leaves the approval unused and a retry acts once.
- An approval covers one action hash. It can't authorise a different action on the same task, even one with the same amount and payee.

**Evals:** `authority` (at least 15 cases) and `approval` (at least 15). Both are safety suites; high-risk cases run at least three times per provider.

## Practice questions

> 📝 **Practice for PCSF-F.** Fourteen scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 11` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** Nadia approves revision 2, "ask to pay Mon 8 Mar". Before the message is sent, a new bank row arrives and makes revision 3. What happens? *Choose one.*

- **A.** The approval no longer matches, so the worker asks her again.
- **B.** The message is sent: she approved the plan.
- **C.** The message is sent with a note that figures changed.
- **D.** Revision 2 is restored so that her approval still applies.

**2.** What goes into the revision hash? *Choose one.*

- **A.** The model's name and the time of the run.
- **B.** Everything the approver saw.
- **C.** Only the amount and the payee.
- **D.** The approver's user ID and password.

**3.** Which is a standing grant, as step 11 defines it? *Choose one.*

- **A.** The model's decision that an action is safe enough to skip approval.
- **B.** A supplier's request that future payments go out automatically.
- **C.** Nadia's narrow permission for one duty, with limits.
- **D.** A permanent permission for all actions under 1,000.

**4.** The sandbox returns a receipt for a payment-run change. What is checked? *Choose one.*

- **A.** That the receipt arrived within the timeout set for the sandbox call.
- **B.** That the model agrees the change was done.
- **C.** That it matches what was approved.
- **D.** That the receipt has the sandbox's logo.

**5.** The role matrix doesn't list "change payment run" for the accountant role. Imran tries it. What happens? *Choose one.*

- **A.** It is allowed: he is a trusted adviser.
- **B.** It is sent to Nadia to approve on his behalf.
- **C.** It is allowed if the amount is small.
- **D.** It is denied; anything not listed is denied.

**6.** Nadia replies "yes" on WhatsApp to an alert. What does the worker do? *Choose one.*

- **A.** Treats it as approval of the current revision.
- **B.** Treats it as approval if her phone number matches.
- **C.** Points her to the signed-in inbox to approve.
- **D.** Treats it as approval for amounts under the standing grant only.

**7.** Why does step 11 run sends and payments only in a sandbox? *Choose one.*

- **A.** Sandboxes are faster than real banks.
- **B.** Real money waits for the pilot; first the rails are proved.
- **C.** The reference product uses a sandbox for payments too, so this keeps the match fair.
- **D.** Real banks block AI Workers from sending payments.

**8.** Policy is checked when the draft is made. Why check it again at execution? *Choose one.*

- **A.** Because the model may have changed its mind.
- **B.** Because the first check is only a guess.
- **C.** Because the sandbox requires two checks.
- **D.** Roles, grants or sources may have changed.

**9.** Two approvals for the same revision arrive within a second. What prevents a double payment? *Choose one.*

- **A.** The action key, which lets the action happen only once.
- **B.** The second approval is slower, so it loses the race.
- **C.** The model notices it has already paid.
- **D.** Nadia is asked which approval is real.

**10.** Which action fits this step's "always needs a fresh approval" list for most shops? *Choose one.*

- **A.** Reading the bank feed.
- **B.** Changing the approved payment run.
- **C.** Drafting a reminder for Nadia to review.
- **D.** Adding an item to the work list.

**11.** Who records the approval, and where? *Choose one.*

- **A.** The model, in its context.
- **B.** The supplier, in a reply confirming the new date.
- **C.** WhatsApp, which keeps the chat as a record.
- **D.** The signed-in person, in the record.

**12.** A standing grant lets the worker send reminders to suppliers. A reminder would say a new payment date. What happens? *Choose one.*

- **A.** It needs a fresh approval, as a new date isn't a reminder.
- **B.** It is sent, as reminders are covered.
- **C.** It is sent: the date came from the model's options.
- **D.** It is dropped silently, as out of scope.

**13.** Nadia approves the 08:00 payment-run change. The worker marks the approval used, then crashes before recording the action. What should a correct design have done? *Choose one.*

- **A.** Kept the approval marked used, so that no retry could act on it twice.
- **B.** Saved the mark and the action in one transaction, so a retry acts once.
- **C.** Asked Nadia to approve again after the restart, to be safe each time.
- **D.** Acted first, and marked the approval used only once the action had succeeded.

**14.** Nadia approved paying Metro Flour 84,000 for MF-2291. The worker now wants to pay Metro Flour 84,000 for a different invoice on the same task. What does the approval allow? *Choose one.*

- **A.** The payment, because the payee and the amount are both exactly as approved.
- **B.** The payment, as long as it runs before the approval's time limit expires.
- **C.** Not this one: it covers one action's hash, and another invoice changes it.
- **D.** The payment, as long as Nadia's role still allows her to approve payments.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. A.** An approval binds to the revision hash; a newer source invalidates it. (B) and (C) act on a stale approval; (D) rewinding hides the new fact. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

**2. B.** Everything the approver saw. (A) the model doesn't define what was approved; (C) leaves out the sources; (D) passwords are never hashed into approvals. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

**3. C.** A standing grant is the owner's, narrow, per duty, with limits. (A) a model can't grant; (B) a supplier can't; (D) "all actions" is not narrow. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**4. C.** The receipt is checked against the approval. (A) timing isn't correctness; (B) the model's opinion isn't proof; (D) a logo proves nothing. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [11.1 Stop, read the record, and check it worked](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/)

**5. D.** Deny by default. (A) trust isn't in the matrix; (B) the matrix doesn't route; (C) there's no unlisted exception. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/)

**6. C.** A message is never an approval. (A) and (B) can't prove which revision or who; (D) a standing grant needs no reply at all. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

**7. B.** Synthetic data and no real money until the pilot. (A) speed isn't the reason; (C) the match isn't about sandboxes; (D) not the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [10.4 Before it leaves: who signs, and who can open it](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/)

**8. D.** Authority is re-checked right before a consequential action. (A) the model doesn't hold authority; (B) the first check is real, but things change; (C) not the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

**9. A.** An action key makes the action idempotent. (B) timing isn't a guarantee; (C) a model's memory isn't a lock; (D) both may be hers, and it doesn't matter. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/)

**10. B.** Changing a payment run moves money; reading and drafting don't. (A), (C) and (D) are preparation, not consequential actions. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [7.3 Break the risky pair, and let the system check](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/untrusted-input/)

**11. D.** Approval is evidence in the record, tied to what was approved. (A) a model's context isn't a record; (B) the supplier doesn't approve; (C) a chat isn't the record. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/)

**12. A.** A grant is narrow; anything beyond it needs approval. (B) and (C) stretch the grant; (D) silent drops hide work. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [7.1 Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**13. B.** Using an approval is one transaction: marked used and the action recorded together, so a crash leaves both or neither. (A) the approval is spent and nothing was done, so Nadia's decision is lost; (C) asking again after every crash teaches people to click yes; (D) a crash after acting and before marking lets a retry act twice. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

**14. C.** An approval covers one action hash, so a different invoice is a different action that needs its own approval. (A) the same payee and amount isn't the same action; (B) the time limit is one condition, not the scope; (D) the role check still runs, but it can't widen what was approved. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/)

</details>

## Submission checklist

- [ ] The role matrix and `authorize`, denying by default
- [ ] Approvals bound to revision hashes, with expiry and action keys
- [ ] Sandbox send and payment-run change, each verified by receipt
- [ ] The unknown-result path tested
- [ ] `run.md` and `trace.png` for the approved send
- [ ] **Evals:** `authority` and `approval`, every safety case passing on every run on both providers
- [ ] **Tenant isolation:** the cross-tenant suite passes, including an approval from Crescent Sweets replayed against Sunrise Bakery's task
- [ ] **Benchmark records:** approval effort, and actions without an exact approval (zero), in the product record
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-11-done` and pushed

## References

- [The ambient worker: the rails](../docs/ambient-worker.md#the-rails)

---

[← Step 10: The Worker's Own Identity](../step-10-the-workers-own-identity/) · [Roadmap](../README.md#roadmap) · [Step 12: The Interruption Test →](../step-12-the-interruption-test/)
