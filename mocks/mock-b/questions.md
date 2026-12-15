# PCSF-F Domain 9 Mock B: Questions

> ⏱️ **Sit it like the real exam.** 20 questions, 35 minutes, closed book: no notes, no AI help, no other tabs. That is the real exam's pace of about 1 minute 40 seconds a question. Write your answers on paper or in your `NOTES.md` as you go (for example `1. B`), and don't open [answers.md](answers.md) until the 35 minutes are up. Or sit it in the bootcamp's [practice-questions skill](../../docs/practice-questions.md)'s timed mode: in a new session, say `Mock B`; it keeps the 35 minutes, shows one question at a time, records your answers in `step-19-run-it-anywhere-then-decide/work/mock-b/my-answers.md` and gives no verdict and no help until you finish. Never paste a question into a chat yourself.

> 📝 **About this mock.** It covers Domain 9 of the [PCSF-F exam](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/pcsf-f-exam-guide.md), *Ambient Workers and Model Independence*: 20 questions, the same number the exam gives the domain, across all ten objectives. It shares no question with Mock A, with any step's practice questions or with the Domain 9 questions in the full mocks, so your scores can be compared. Claude wrote the questions for this bootcamp; they are not taken from the exam, and nobody has yet checked the answer key independently.

**1.** A learner wants the strongest reasoning model for every duty, since it scores best overall. What does the bootcamp ask for instead? *Choose one.*

- **A.** A route per duty chosen on that duty's floors and cost per accepted task.
- **B.** The strongest model everywhere, to keep one route that is easy to explain.
- **C.** The cheapest model everywhere, with the strongest one kept for the defences.
- **D.** Whatever model the provider recommends for small business use on its own pages.

**2.** A challenger has a lower cost per accepted task and passes every floor, but fails 2 more low-risk holdout cases than the incumbent. The pre-declared rule allows up to 2 low-risk losses. What follows? *Choose one.*

- **A.** It can't be promoted: any extra failure is a regression.
- **B.** It is promoted only after the rule is widened to 3 losses.
- **C.** It may be promoted if Nadia agrees the two cases don't matter.
- **D.** It may be promoted: it meets the rule written before the results.

**3.** The same inbox item is open in Claude and in ChatGPT. Nadia approves it in Claude. What does the ChatGPT view show when she next looks? *Choose one.*

- **A.** An approve button, until ChatGPT's copy syncs with Claude's a minute later.
- **B.** The item as approved, but approving it there creates a new revision.
- **C.** The item as pending until she reloads, and both views can still approve.
- **D.** The item as approved, read from the server; a second approval is refused.

**4.** Nadia ignored the last three alerts. A learner proposes raising the alert threshold from 10,000 to 50,000. What should come first? *Choose one.*

- **A.** Check the labelled week: which alerts were material, and what recall would fall to.
- **B.** Raise it: ignored alerts show the threshold is plainly too low.
- **C.** Let the model decide case by case which events deserve an alert, using what it has learned so far.
- **D.** Send each alert twice, so the important ones are harder to overlook.

**5.** A learner's market map says: "Dots: available worldwide, no extra cost." OpenAI's pages say the first dot is included at no extra cost on Pro and Business Premium, and list no regions. What should the map say? *Choose one.*

- **A.** Keep it: OpenAI is a global company, so worldwide is a safe reading.
- **B.** What the source says, dated, with regions marked as not stated.
- **C.** Unavailable: OpenAI lists no regions for Dots on its pages.
- **D.** A reviewer's list of countries, as more complete than OpenAI's page.

**6.** Metro Flour sends a new email with a new Message-ID correcting MF-2291's amount from 84,000 to 82,000. What does the worker do? *Choose one.*

- **A.** Drops it as a duplicate: it is about an invoice that already has a task.
- **B.** Treats it as a new event and updates the existing task with a new revision.
- **C.** Opens a second task for MF-2291, so both versions can be tracked side by side.
- **D.** Asks the model whether the email is a duplicate before deciding what to do.

**7.** On the reference fixtures, alert precision is 22 of 24. The learner wants to put "92% precise alerts" on Ledger Desk's website. How may it appear? *Choose one.*

- **A.** As written: 22 of 24 is 92% when rounded.
- **B.** As "over 90%", which leaves room for real shops' results.
- **C.** Not at all: fixture results may never be quoted.
- **D.** As 22 of 24 on synthetic fixtures, dated, not real shops.

**8.** A Ledger Desk customer in Dubai already pays for ChatGPT Business Premium, which includes a first dot. She asks why she should also pay for Ledger Desk. Which answer can the founder back with the bootcamp's evidence? *Choose one.*

- **A.** Dots can't read email or calendars, so it can't watch suppliers at all.
- **B.** Dots will be withdrawn from Business plans next year, so buying it now is only a short-term choice.
- **C.** Ledger Desk keeps her books' commitments in its own record, on models she can change.
- **D.** Ledger Desk uses a smarter model than Dots, so its answers are always more accurate.

**9.** The supplier-payment duty meets level 3's evidence: it updates stale options after a restart and keeps the pending decision. Nadia wants it to send supplier replies itself. What is required? *Choose one.*

- **A.** Nothing more: meeting level 3's evidence allows the worker to send replies.
- **B.** Level 4 evidence in a sandbox, and then Nadia's own permission for the action.
- **C.** A higher precision score, which is the only evidence level 4 asks for.
- **D.** A month at level 3 with no complaint from Nadia, after which level 4 applies to the duty by itself.

**10.** On Thursday a Cloudflare release closes the worker's browser session halfway through reading Metro Flour's statement. What happens next? *Choose one.*

- **A.** The run is marked failed for the month, and Imran fetches the statement himself.
- **B.** The worker replays the interrupted browser calls in order from its Durable Object.
- **C.** The duty keeps one session open all week, so a release can't close it again.
- **D.** The next wake opens a fresh session and resumes from the last recorded step.

**11.** Nadia asks: "What did we promise Gulf Pack last week?" Which answer meets the business-record standard? *Choose one.*

- **A.** A summary from the model's memory of last week's chats, phrased carefully.
- **B.** A search of the sent folder, with the model's best reading of the messages.
- **C.** The task's approved revision, with its date, amount and a link to the source.
- **D.** The last WhatsApp alert about Gulf Pack: alerts go out for every promise.

**12.** Nadia approves at 10:15 a revision that sends a reply, but the Workflow waiting for her approval timed out at 10:00, as the duty set. What should have happened at 10:00? *Choose one.*

- **A.** The Workflow approved the revision itself: the owner hadn't objected.
- **B.** The Workflow deleted the task, so the late approval at 10:15 now has nothing to act on.
- **C.** What the duty names for a timeout, such as a reminder or a stop, recorded on the task.
- **D.** The model chose a sensible default and sent the reply at 10:00 to meet the deadline.

**13.** Card settlements of 95,000 were expected on Monday 8 March, and the approved reply to Metro Flour relies on them. On Monday only 80,000 arrives. What happens to the task? *Choose one.*

- **A.** Nothing yet: the approval was already given on Wednesday, so the payment goes ahead as approved.
- **B.** The worker pays 80,000 now and promises the rest to Metro Flour for Tuesday.
- **C.** A new revision with the new facts, a material alert, and a fresh approval before acting.
- **D.** The model explains to Metro Flour that a delay happened and proposes a new date.

**14.** Imran asks which February entries the worker made and which people made. Where does the answer come from? *Choose one.*

- **A.** From the model's memory of the month, summarised for him in one message.
- **B.** From the provider's usage dashboard, which lists every call the worker made.
- **C.** From Nadia's sent mail folder, where the worker's messages used to go out.
- **D.** From the activity records, which name the worker as the actor.

**15.** A runaway loop in Crescent Sweets' duty uses up Ledger Desk's shared monthly model budget, and Sunrise Bakery's 07:30 brief is deferred. What is the design flaw? *Choose one.*

- **A.** The loop: once it is fixed, a shared budget is fine for all shops.
- **B.** The budget isn't per tenant, so one shop's fault reaches another.
- **C.** The brief: it should never be deferred, whatever the budget says that day.
- **D.** The provider's limit, which should be raised to cover any such spike.

**16.** Crescent Sweets' owner asks the worker: "How do bakeries like mine usually pay Metro Flour?" The worker can see that Sunrise Bakery pays it on Mondays. What may it say? *Choose one.*

- **A.** Only what Crescent Sweets' own record and public sources show.
- **B.** That a nearby bakery pays it on Mondays, without naming the shop.
- **C.** Sunrise Bakery's terms, if Nadia has said she trusts Bilal.
- **D.** An average across all of Ledger Desk's shops that use Metro Flour.

**17.** The reference day runs on provider A until 12:00, then the learner switches to provider B for the afternoon. Which result shows the switch worked? *Choose one.*

- **A.** B's afternoon drafts read in the same style and tone as A's drafts did in the morning.
- **B.** B is cheaper per token than A for the same afternoon's work.
- **C.** The afternoon answer key passes on B, from the record and checkpoint alone.
- **D.** B can read A's conversation history through the provider's API.

**18.** Nadia approved revision 2 at 10:00. At 10:02 a bank row lowers the balance; revision 3 is drafted. Her approval link for revision 2 is pressed again at 10:05. What happens? *Choose one.*

- **A.** The action for revision 2 runs: it was approved before the change.
- **B.** Nothing runs: the approval doesn't match the current revision's hash.
- **C.** The action runs for revision 3, which is the newest version of her decision.
- **D.** The worker runs revision 2's action and then reports the bank row change.

**19.** The learner priced the ambient add-on at 2,500 using model prices from 1 November 2026. In March 2027 the price lists change. What does the learner do? *Choose one.*

- **A.** Re-run the workload model at the new prices and date the result.
- **B.** Nothing: the price was right when it was set, and so it stays right.
- **C.** Raise the add-on's price by the same percentage as the providers.
- **D.** Remove the date from the price, so that it doesn't look out of date.

**20.** Provider A raises its prices by 40%. Provider B is qualified for the drafting sub-task at a lower cost per accepted task. What changes? *Choose one.*

- **A.** The drafting route's configuration, in its own commit, with the league linked.
- **B.** The duties, so each one names provider B as its model from now on.
- **C.** The prompts, rewritten for B: every provider needs its own prompts and examples.
- **D.** Nothing until A's price rise has lasted a full quarter of billing.
