# Does it pay? The final report

Everything in this bootcamp aims at one claim: a serverless ambient worker can do the work Claude Duet and OpenAI Dots do for a business, at a price most companies, and above all startups, can afford. In step 19 you test that claim on your own worker and write the answer in `DOES-IT-PAY.md`. It is your graduation report, and Composable AI Workers updates it in step 20.

**A "no" can pass.** If the evidence says the worker doesn't pay its way yet, write that, say why, and say what would change it. A report that hides a loss fails. A report that finds one, with evidence, passes.

## The eight questions

Answer each one with a number, its evidence label (measured, documented, unavailable or estimate) and a link to where it comes from.

1. **What does one customer cost us each month?** Sunrise Bakery at 1x, 3x and 10x its reference-day volume: model, runtime, storage, browser and sandbox minutes, and support. From step 18's workload model.
2. **What does one completed responsibility cost?** Cost per accepted task, by duty, failed attempts and retries included.
3. **How much human supervision does it need?** Minutes of review and approval per task and per month, for Nadia and for Imran, priced at an hourly rate you state.
4. **Which qualified model gives the best economics?** From the league in step 16: the incumbent, the challengers, and why the winner won. Price alone never decides.
5. **How does our price compare with the alternatives?** Your price against Duet and Dots for the same work, and against doing it by hand. Use the vendors' own published prices with the date, or unavailable.
6. **What if inference costs double?** Rerun the numbers with model prices doubled. Does the margin survive? Which duties would you move to a cheaper qualified model first?
7. **How many customers to break even?** Your fixed costs (hosting, monitoring, support, your own time) divided by the contribution of one customer, at the price you chose.
8. **Would a real customer keep paying after the pilot?** What your `PILOT.md` says you will measure, the threshold you set before the pilot, and, if you have run it, the result. If you haven't, say "not yet measured".

## The verdict

End with one of three lines, and the evidence behind it:

- **It pays.** The margin holds at a price below the alternatives, with inference doubled, at a number of customers you can reach.
- **It pays if.** Name the condition: a cheaper qualified model, less review time, a higher price for one duty, more customers.
- **It doesn't pay yet.** Say what is missing and what you will try next.

Add the [meet-or-beat scorecard](meet-or-beat-scorecard.md) at the end, as it stands on the day you write the report.

## How it is graded

The report is graded on its evidence, not on its verdict. Every number traced to a record or labeled as an estimate, the doubled-cost case done, break-even computed, and a verdict the numbers support.
