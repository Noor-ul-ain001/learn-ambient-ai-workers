# PCSF-F Domain 9 Mock A: Questions

> ⏱️ **Sit it like the real exam.** 20 questions, 35 minutes, closed book: no notes, no AI help, no other tabs. That is the real exam's pace of about 1 minute 40 seconds a question. Write your answers on paper or in your `NOTES.md` as you go (for example `1. B`), and don't open [answers.md](answers.md) until the 35 minutes are up. Or sit it in the bootcamp's [practice-questions skill](../../docs/practice-questions.md)'s timed mode: in a new session, say `Mock A`; it keeps the 35 minutes, shows one question at a time, records your answers in `step-19-run-it-anywhere-then-decide/work/mock-a/my-answers.md` and gives no verdict and no help until you finish. Never paste a question into a chat yourself.

> 📝 **About this mock.** It covers Domain 9 of the [PCSF-F exam](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/pcsf-f-exam-guide.md), *Ambient Workers and Model Independence*: 20 questions, the same number the exam gives the domain, across all ten objectives. It shares no question with Mock B, with any step's practice questions or with the Domain 9 questions in the full mocks, so your scores can be compared. Claude wrote the questions for this bootcamp; they are not taken from the exam, and nobody has yet checked the answer key independently.

**1.** A founder in Lahore plans Ledger Desk's pitch around Claude Duet, which left research preview on 10 December 2026. An investor asks what changed for the market that week. Which reading fits the bootcamp's opening section? *Choose one.*

- **A.** Proactive assistants are now an ordinary paid feature, so owners will compare any ambient worker with them.
- **B.** Duet now keeps the books for small shops itself, so a separate bookkeeping worker has lost its market for good.
- **C.** Nothing changed for founders: a research preview and a general release offer the same features.
- **D.** Ambient work is now limited to two labs, as only they can run a worker with its own computer.

**2.** A correction Nadia confirmed says "never suggest paying Metro Flour late". Next week a new invoice arrives and the worker's best option pays it on time. Does the correction let the worker pay without asking? *Choose one.*

- **A.** Yes: the correction shows she wants Metro Flour paid on time, so it counts as a standing grant.
- **B.** Yes, but only for amounts below the invoice it was first confirmed on.
- **C.** No: corrections expire as soon as the invoice they came from is paid.
- **D.** No: a correction shapes which options are offered; payment still needs approval.

**3.** A labelled week has 10 material events. The worker sent 12 alerts: 9 were material, and 1 material event got no alert. What are precision and recall? *Choose one.*

- **A.** Precision 9 of 12, recall 9 of 10.
- **B.** Precision 9 of 10, recall 9 of 12.
- **C.** Precision 12 of 10, recall 1 of 10.
- **D.** Precision 10 of 12, recall 9 of 10.

**4.** The 07:30 brief is scheduled by a cron trigger. During a deploy, the old and new versions both fire at 07:30. What stops Nadia getting two briefs? *Choose one.*

- **A.** The deploy pipeline, which pauses every cron trigger until the new version is fully live everywhere.
- **B.** The model, which reads the inbox and notices a brief has already been sent today.
- **C.** Nadia's quiet hours, which stop a second message arriving within the same hour.
- **D.** An action key for the brief, built from the duty, the shop and the date, checked before sending.

**5.** At 22:30 Metro Flour sends a routine reminder that MF-2291 is due next week. Nadia happens to be online, reading her inbox. What does the worker do? *Choose one.*

- **A.** Sends a WhatsApp alert: she is awake and online to read it now.
- **B.** Adds it to the task and to the morning brief, with no notification now.
- **C.** Replies to Metro Flour that the invoice will be paid on its due date.
- **D.** Moves the item to the top of her work list and marks it as unread.

**6.** Nadia edits the supplier-payment duty at 09:00 while a 08:58 event for MF-2291 is still being processed. Which duty does that run use? *Choose one.*

- **A.** The new version: the owner's latest wishes should always apply at once.
- **B.** The version recorded on the task when the run started, with the new one applied next.
- **C.** Whichever version the model reads when it builds the options for MF-2291.
- **D.** Neither: the run is cancelled and the event is dropped until Nadia confirms the new version.

**7.** Duet has a Tasks tab and Dots an Activity View, where owners see what the agent is doing. Which parts of Ledger Desk's worker serve the same purpose? *Choose one.*

- **A.** The WhatsApp alerts: every task the worker starts sends one to Nadia.
- **B.** The model's chat history, which Nadia can scroll back through each evening.
- **C.** The outbound request log, which lists every call the worker makes to a model.
- **D.** The work list in the inbox and the decision log, read from the business record.

**8.** A learner caches each shop's morning brief in KV under the key `brief:2027-03-03`. Crescent Sweets is onboarded the same week. What is wrong? *Choose one.*

- **A.** The key has no tenant, so one shop's brief can be served to another.
- **B.** Nothing, as long as each shop's brief is written to KV at a different time.
- **C.** KV is too slow for briefs; they belong in a Durable Object instead.
- **D.** The key should use the time as well as the date, to avoid collisions.

**9.** Ledger Desk adds a third provider. Which change, if any, should the duties, tasks and inbox code need? *Choose one.*

- **A.** A new branch in each duty for the provider's own prompt format, tool syntax and error codes.
- **B.** A copy of the task tables for the new provider, so its results stay separate.
- **C.** None: the port and its catalog hold the provider; the worker's code doesn't change.
- **D.** A switch in the inbox so owners can pick the provider for each item they open.

**10.** Imran's spreadsheet lists payroll as 125,000; the payroll rule in the record says 120,000 on the 5th. The worker is drafting options for MF-2291. What does it do? *Choose one.*

- **A.** Uses the record's 120,000 and shows the difference to a person to settle.
- **B.** Uses 125,000: the higher figure is the safer one to plan payroll around.
- **C.** Averages the two figures and notes that the two sources disagree by 5,000.
- **D.** Asks the model which figure looks more recent, and plans with its choice.

**11.** In the matched benchmark, the graders can tell which outputs are Ledger Desk's because they use the inbox's layout. What does step 17 ask for? *Choose one.*

- **A.** Nothing: graders are trusted to score fairly even if they know the source.
- **B.** Both systems' outputs put into one neutral format before blind scoring.
- **C.** Graders who have never used Ledger Desk, so its layout means nothing to them.
- **D.** Scoring Ledger Desk's outputs more strictly, to make up for the known bias.

**12.** On Wednesday the worker tells Metro Flour, after Nadia's approval, that MF-2291 will be paid on Monday 8 March. Pi Durable's session is lost in a redeploy on Friday. What lets the worker keep the promise on Monday? *Choose one.*

- **A.** The model's long context, which still holds Wednesday's conversation with Nadia and the reply.
- **B.** The task and its approved revision in Neon, with the due date and the counterparty.
- **C.** A reminder Nadia sets on her own phone: the worker's memory isn't durable.
- **D.** Metro Flour's copy of the email, which the worker re-reads from the mail feed.

**13.** A challenger passes all 40 cases once, beating the incumbent's 38 of 40. High-risk cases need pass^3. What is missing before promotion? *Choose one.*

- **A.** Nothing: 40 of 40 already beats 38 of 40 on the same set of cases.
- **B.** A cheaper token price than the incumbent on the same provider's list.
- **C.** A written note from the vendor that the model is suited to bookkeeping.
- **D.** Three runs of each high-risk case, all passing, and a holdout score.

**14.** Nadia opens the inbox item for MF-2291 at revision 2 and changes the proposed amount from 84,000 to 50,000 before approving. What does the worker record? *Choose one.*

- **A.** An approval of revision 2, with a note that the amount was edited afterwards.
- **B.** A new revision 3 with 50,000, and her approval bound to revision 3's hash.
- **C.** An approval of revision 2, and the model then lowers the amount to match hers.
- **D.** A rejection of revision 2, and a request that she approve a new draft later.

**15.** Model Z passes every floor for the supplier-payment duty and is the cheapest per accepted task, but takes 40 seconds per draft. The duty says an urgent alert must reach Nadia within 5 minutes. What does the league decide? *Choose one.*

- **A.** Z is rejected: a 40-second draft is slow for any owner-facing duty.
- **B.** Z is chosen only for quiet days, and a faster model is used on busy days.
- **C.** Z may be chosen: its time is measured and fits inside the duty's deadline.
- **D.** Z is chosen after the provider promises to make it faster in its next release.

**16.** A learner's inbox tool takes a `shopId` argument so the MCP App can say which shop's items to list. Imran works for both Sunrise Bakery and Crescent Sweets. What is wrong? *Choose one.*

- **A.** The shop must come from the verified sign-in, never from a tool's input.
- **B.** Nothing: the argument is checked against the list of shops in the database.
- **C.** The argument should be named `orgId` to match the rest of the worker's code.
- **D.** Imran should have one account per shop, so that the argument can be trusted.

**17.** At 3x volume, one shop's month costs 2,400 in variable cost and the plan price is 3,000. At 10x the cost is 7,500. What does step 18 ask the learner to show? *Choose one.*

- **A.** Contribution at 3x only: that is the busy month the plan is priced for.
- **B.** The 10x cost after a forecast drop in model prices over the next year.
- **C.** The contribution at each volume, and what the allowance does before 10x.
- **D.** One higher price for every shop now, set so that 10x is covered.

**18.** Sunrise Bakery's policy allows only providers that keep data in a named region. A failover route points at a provider outside it. The primary has an outage. What happens? *Choose one.*

- **A.** The failover runs: an outage is an emergency that policy allows for.
- **B.** The failover runs, and the data sent is logged so it can be deleted later.
- **C.** The port refuses the failover for this shop and records no qualified model.
- **D.** The port strips the shop's name from requests and then uses the failover.

**19.** The close job finished at 09:40, but at 18:00 the worker's computer is still running. What does the computer contract say? *Choose one.*

- **A.** Nothing is wrong: a sandbox costs nothing while no script is running on it.
- **B.** Leave it running until next month, so the files stay on its disk for the close.
- **C.** It should have stopped at its idle limit; idle time is billed and counted.
- **D.** Restart it every hour, so its memory stays fresh for the next duty run.

**20.** On 28 March, Sunrise Bakery's monthly spending limit for its worker is reached while a routine document-filing duty is running. What should happen? *Choose one.*

- **A.** The limit lifts by itself for the rest of the month, so that no duty is interrupted.
- **B.** The duty moves to a cheaper model without telling anyone, and keeps on going.
- **C.** Every duty stops without a word until the 1st, urgent payroll alerts included.
- **D.** The routine spend waits with a reason recorded, and Nadia is told once.
