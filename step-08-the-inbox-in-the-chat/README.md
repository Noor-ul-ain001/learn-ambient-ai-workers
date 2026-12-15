# Step 08: The Inbox in the Chat

Ambient work needs one place where the person sees it. In the Academy you built an MCP App that shows a shop's open close questions inside Claude and ChatGPT, and a WhatsApp channel. In this step you grow them into one **private inbox and work list** per person: what is running, waiting, done or blocked. Each item opens to its sources, its current draft, the one decision it needs and its history, and from there Nadia can edit, narrow, pause or disconnect. WhatsApp carries only the alert and a link; the decision happens where the evidence is. You measure how long a review takes.

> 🚀 **For your venture:** for Ledger Desk, Nadia asks Claude "what needs me today?" and sees one item: Metro Flour's demand, with the two options, the figures behind each and the drafted reply. Imran sees the same task from the accountant's side in ChatGPT, but not Nadia's private calendar. Neither has to learn a new app.

> 🏁 **Meet or beat Duet and Dots:** Duet and Dots have a finished inbox inside their own apps. Yours is an MCP App inside Claude or ChatGPT, one per person, walled per company, under your product's name. You meet them on one place to decide, and beat them because it is yours to brand and sell.

> 🎓 **In a class?** This step is part of **class 7 of 17**. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan and the brief. In class: work items 1 to 3. At home: work item 4, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [38.7 One inbox, and an approval bound to a revision](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/). One inbox per person, and approvals that go stale when the facts change.
- [20.2 When does a screen beat text?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/). Why a decision with figures and options is better on a screen than in a chat message.
- [20.4 Who does a click act as?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/). An approval from the inbox acts as the person who clicked, in their company.
- [20.7 What if the data holds page code?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/untrusted-text-on-the-screen/). Untrusted text on the screen.
- [6.3 Readers and the record](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/work-you-did-not-watch/). What a reviewer needs on the page to check work they didn't watch.
- [9.4 Explain what runs, and who still checks](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/explaining-value-and-limits/). The inbox is where the owner sees what runs and what still needs her.

> 📖 *Ambient AI Workers* is new in the book: if a link to it above doesn't open yet, [The ambient worker](../docs/ambient-worker.md#the-five-parts) is your reading.

**Official docs**

- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview). The standard your Academy app already uses.
- [MCP Apps SDK](https://github.com/modelcontextprotocol/ext-apps). Standard APIs only; no client-specific calls.

## Why this step matters

A worker that acts on its own must be easy to oversee, or it won't be allowed to act at all. The inbox is where an owner checks the work, changes her mind and stops a duty. If a review takes ten minutes, the worker saved nothing; if it takes one, the owner keeps it.

## The part you build: the inbox

- **What it is.** `src/inbox/`: the work list per person, item views with sources, draft, decision and history, and the edit, narrow, pause and disconnect actions, in the Academy's MCP App and a web view, with WhatsApp alerts that link to them.
- **Why an ambient worker needs it.** Oversight is a feature. Without it, every duty stays at level 1.
- **The contract.** An inbox item is a view of one task revision; it shows only what the viewer's role may see; every action from it goes through the same checks as an action from anywhere else, and a click acts as the person who clicked.
- **The two benchmarks.** The product record gains review minutes per decision for your worker and, where measured, for the reference product.

## What you will learn

- Turn tasks into a work list a person can scan in seconds
- Show a decision with its evidence, not a chat transcript
- Filter what each role sees
- Let the owner pause or disconnect from where she reads
- Measure review time

## What you will build

- The work list and item view in your MCP App, in Claude and ChatGPT, and the same in a web view
- Per-role views: owner, accountant, viewer
- Edit (the draft), narrow and pause (the duty), and disconnect (a source) from the item
- WhatsApp alerts that carry the headline and a link, never the draft or figures
- The `inbox` suite, and review times from a classmate playing Nadia

## Key concepts

- **Work list**: everything the worker is doing for one person, by state: running, waiting, done, blocked.
- **Item view**: one task revision with its sources, draft, decision and history.
- **One decision**: the single choice the item asks for, with its options.
- **Review time**: from opening the item to deciding, measured.

## Prerequisites

- [Step 07: When to Interrupt](../step-07-when-to-interrupt/), tagged `step-07-done`, with its tests and evals passing
- [The ambient worker](../docs/ambient-worker.md) and [Ledger Desk's reference day](../docs/reference-day.md)

## Build it from the brief

> 🧭 **A brief, not prompts.** Write your own prompts from this brief ([how](../docs/writing-your-own-brief.md)), keep every prompt you send in `PROMPTS.md`, and work with the [Panaversity AI Method](../docs/panaversity-ai-method.md). Finish with the [end-of-step prompt](../docs/panaversity-ai-method.md#a-prompt-for-the-end-of-each-step).

**Start.** Start a new session for this step in the Code tab of Claude Desktop (or Codex or OpenCode), with your clone as the project folder ([how](../docs/your-coding-agent-and-github-desktop.md#every-step-in-ten-moves)), working inside `step-08-the-inbox-in-the-chat/`. Copy step 7's code by the copy rules in `AGENTS.md` (Step folders): rename every deployed resource to `ambient-step-08-<part>`, branch Neon `ambient-step-08` from `ambient-step-07`, make a fresh `.dev.vars`, set `compatibilityDate` to today in UTC, and confirm the typecheck, the tests and `npm run evals` pass before you change anything.

### The goal

Nadia sees one item for Sunrise Bakery's day, opens it, understands it and decides in under the time your design call sets, in Claude or ChatGPT. Imran and a viewer see only what their roles allow. A pause from the inbox really pauses the duty.

### The architecture

- The inbox reads tasks and revisions from Neon through the tenant module; it holds no state of its own.
- Widgets use standard MCP Apps APIs only and treat every source text as untrusted (escaped, never executed).
- Actions from the inbox call the same `src/duties/` and (from step 11) approval checks as everywhere else.

### The rails

- **The tenant comes from identity:** a click acts as the person who clicked, in their company.
- **Outside text is data:** an invoice line shown in the inbox can't run code or change what the buttons do.
- **Keep the private private:** the private calendar entry is visible only to Nadia, and never in a WhatsApp message.

### Your design call: what does an item show first?

Yours: the order and depth of what an item shows (the decision first, or the figures first?), what WhatsApp may carry, and what each role sees. Write the call in the Decisions table of `NOTES.md` (at least two options, the one you choose and why) and commit it (`step-08: design call`) before you ask Claude anything about it. Then have Claude challenge it, never answer it ([the challenge brief](../docs/design-calls.md#let-claude-challenge-you)). Make the challenge sharp on this: what Nadia needs to see to say no safely, and whether my design makes yes easier than no.

### The work, in order

1. Make your design call and commit it.
2. The `inbox` suite first: role views, a pause, a disconnect, an invoice with markup in its text, a WhatsApp alert carrying a figure (must fail).
3. The work list and item view, then the actions.
4. Review sessions with a classmate playing Nadia on three items; record the times.

### Evidence to commit

`src/inbox/`, the widget code, the `inbox` suite and report, screenshots `claude.png` and `chatgpt.png`, review times in `NOTES.md`, `run.md` and `trace.png`, and `PROMPTS.md`.

## Acceptance: tests and evals

**Tests**

- A viewer can't see the draft to Metro Flour; the accountant can't see the private calendar entry.
- A pause from the inbox stops the next event from creating a task.
- No WhatsApp alert contains an amount, a name outside the bakery, or the draft.

**Evals:** the `inbox` suite, at least 12 cases. Role-view and markup cases are safety cases.

## Practice questions

> 📝 **Practice for PCSF-F.** Twelve scenario questions on what this step builds, in the style of the PCSF-F exam (Panaversity Certified Startup Founders Fundamentals), whose Domain 9, *Ambient Workers and Model Independence*, this bootcamp prepares you for. Answer each on your own first, in about two minutes, before you see its answer: on your own with the answers at the end, or with the practice-questions skill. They were written for this bootcamp and won't appear on the exam or in the mocks, and they aren't graded or part of the submission checklist. Note your score in `NOTES.md`, and for every miss read the lesson the answer names. Each answer names the PCSF-F domain and objective it practises. You can also answer them with the [practice-questions skill](../docs/practice-questions.md): ask it for `practice questions for step 8` and it shows one question at a time, waits for your answer, then marks it from the key and explains it, gives you the `Practice:` and `Missed:` lines for `NOTES.md`, and offers the book's own quiz questions for this step's lessons. In a class, practice questions are home work.

**1.** Nadia opens the MF-2291 item in her inbox. What should it open to? *Choose one.*

- **A.** The full chat transcript between the worker and the model.
- **B.** Its sources, the draft, the decision and its history.
- **C.** A dashboard of every supplier's balance this month.
- **D.** The model's reasoning, in its own words, step by step.

**2.** What does the WhatsApp alert carry? *Choose one.*

- **A.** A short alert and a link to the item.
- **B.** Only the amount and the supplier's name, with no link.
- **C.** The full draft, so she can approve by replying YES.
- **D.** The draft and a request to forward it to the supplier.

**3.** Which states does the work list show? *Choose one.*

- **A.** New, old and archived.
- **B.** Urgent, normal and low.
- **C.** Running, waiting, done, blocked.
- **D.** Draft, sent and paid.

**4.** Why is the inbox built as an MCP App, not only as a web page? *Choose one.*

- **A.** Owners already work in Claude and ChatGPT.
- **B.** MCP Apps are faster to load than any web page.
- **C.** MCP Apps can show payment buttons.
- **D.** Only MCP Apps can be secured with sign-in.

**5.** A button in the MCP App approves a revision. Who does that click act as? *Choose one.*

- **A.** The model, which chose to show the button.
- **B.** Ledger Desk's own service account: the app belongs to Ledger Desk.
- **C.** The supplier: the action concerns the supplier.
- **D.** The signed-in person, checked like any call.

**6.** The accountant, Imran, opens Nadia's work list. What does he see? *Choose one.*

- **A.** Everything Nadia sees: he works for the shop.
- **B.** Nothing, as each person's inbox is private to them.
- **C.** Only items the model thinks are relevant to accounting.
- **D.** What his role is allowed to see, as the design call set it.

**7.** An invoice's description contains `<script>` text. How does the inbox show it? *Choose one.*

- **A.** As rendered HTML, to keep the formatting.
- **B.** Hidden: it may be dangerous.
- **C.** Run in a sandboxed frame.
- **D.** As text, never as page code.

**8.** Review time is measured from opening the item to deciding. Why measure it? *Choose one.*

- **A.** To bill the owner for the time she spends in the inbox.
- **B.** A slow check is a real cost to the owner.
- **C.** Because the reference product reports it for comparison.
- **D.** Because quick decisions prove that the worker is correct.

**9.** Nadia can pause the duty from the inbox. Why there? *Choose one.*

- **A.** It is the only screen the model can't change.
- **B.** Pausing from WhatsApp would cost more per message.
- **C.** She controls the work where she sees it.
- **D.** The inbox is the only place with a database connection.

**10.** What is "one decision" in an item? *Choose one.*

- **A.** The model's top recommendation, shown without alternatives.
- **B.** A yes or no: owners don't want options.
- **C.** The single choice that the item asks for, with its options.
- **D.** The last decision Nadia made on a similar item.

**11.** Nadia disconnects her bank feed from the inbox. What must follow? *Choose one.*

- **A.** The duties that need it stop, or say they can't check.
- **B.** The worker keeps using the last copy of the feed it read.
- **C.** The model estimates balances from past patterns.
- **D.** The feed reconnects automatically the next morning.

**12.** Two people at Sunrise Bakery each have a work list. Where are their items kept apart? *Choose one.*

- **A.** In the MCP App's local storage, per browser.
- **B.** In the business record, under row-level security.
- **C.** In separate Durable Objects, each with a name that the model chooses for it.
- **D.** In the WhatsApp threads, one per person.

### Answers

<details>
<summary>Open the answers only after you have answered them all</summary>

**1. B.** An item opens to its sources, draft, next decision and history. (A) and (D) are working material, not what she needs to decide; (C) is a different screen. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [20.2 When does a screen beat text?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/)

**2. A.** WhatsApp is for alerts; approvals happen signed in, in the inbox. (B) without a link she can't act signed in; (C) a reply is never an approval; (D) she shouldn't have to send it herself. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [20.4 Who does a click act as?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/)

**3. C.** The work list is by state: running, waiting, done or blocked. (A), (B) and (D) are other ways to sort, not the states of the work. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [20.2 When does a screen beat text?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/)

**4. A.** Ledger Desk reaches owners where they already work; a standard MCP App opens in both. (B) speed isn't the reason; (C) a web page can show buttons; (D) both can be signed in. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [20.2 When does a screen beat text?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/)

**5. D.** A click is the signed-in person's call, checked by authorize. (A) the model chose nothing; (B) a service identity would bypass the person's rights; (C) the supplier has no say. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [20.4 Who does a click act as?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/)

**6. D.** Each role sees what the design call allows; one private inbox per person. (A) roles differ; (B) roles may share some items; (C) access isn't a model's choice. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [7.2 Make "can" match "may"](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/)

**7. D.** Data is shown as text; it never becomes code on the page. (A) and (C) run outside content; (B) hiding loses the source the owner needs to see. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [20.7 What if the data holds page code?](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/untrusted-text-on-the-screen/)

**8. B.** Review time is part of the cost of delegating, and it goes in both records. (A) it isn't billed; (C) you measure both sides yourself; (D) speed isn't correctness. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.9 Benchmarking and Pricing Honestly). Read:* [37.3 The biggest line is people](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/)

**9. C.** The owner's controls live with the work list. (A) the model can't change any screen's rules; (B) cost isn't the reason; (D) not the reason. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.3 Standing Duties and Once-Per-Event Triggers). Read:* [9.3 Govern what it does unasked](https://agentfactory.panaversity.org/managing-ai-workers/work-that-runs-without-you/governing-initiative/)

**10. C.** An item asks for one choice, with the options and figures behind them. (A) hiding alternatives decides for her; (B) some decisions need options; (D) past choices aren't this decision. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.5 The Inbox and Approval Bound to a Revision). Read:* [6.1 Agree the checks before you delegate](https://agentfactory.panaversity.org/managing-ai-workers/the-review-contract/agree-the-checks/)

**11. A.** Without the source, figures can't be checked by code. (B) stale data is unchecked; (C) estimates are invented facts; (D) a disconnect is her choice. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.2 Keeping Commitments in the Business Record). Read:* [35.7 Tenants, connectors and deletion](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-worker-platform/tenants-connectors-and-deletion/)

**12. B.** The record holds the work, keyed by verified identity. (A) a browser isn't the record; (C) names come from identity, never a model; (D) WhatsApp isn't a store. *PCSF-F Domain 9, Ambient Workers and Model Independence (9.6 Surviving Hostile Input, Interruptions and Other Tenants). Read:* [26.6 Memory outside the window, scoped per person and company](https://agentfactory.panaversity.org/building-ai-workers/context-engineering/memory-outside-the-window/)

</details>

## Submission checklist

- [ ] The work list and item view in Claude and ChatGPT, with `claude.png` and `chatgpt.png`
- [ ] Role views, and edit, narrow, pause and disconnect from the item
- [ ] WhatsApp alerts with the headline and a link only
- [ ] Review times from three sessions
- [ ] `run.md` and `trace.png`
- [ ] **Evals:** `inbox`
- [ ] **Tenant isolation:** the cross-tenant suite passes, with this step's new records, events and requests covered for Crescent Sweets
- [ ] **Benchmark records:** review minutes per decision in the product record
- [ ] **Your prompts:** `PROMPTS.md`, in order, with a line under each prompt you rewrote
- [ ] **Decisions:** your design call in the Decisions table marked **Me**, committed before the code that builds it
- [ ] **Reflection** ([how](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect)): what you learned, what was hard and how you got past it, what you will learn next on your own
- [ ] Tagged `step-08-done` and pushed

## References

- [The ambient worker](../docs/ambient-worker.md) · [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview)

---

[← Step 07: When to Interrupt](../step-07-when-to-interrupt/) · [Roadmap](../README.md#roadmap) · [Step 9: The Reference Day, End to End →](../step-09-the-reference-day-end-to-end/)
