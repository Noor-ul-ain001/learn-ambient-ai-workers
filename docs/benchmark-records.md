# Benchmark records

Two comparisons guide every milestone of this bootcamp. The **product benchmark** asks whether a person can delegate the same work to your worker as to the market's reference product, with comparable results and review time. The **model benchmark** asks which model or route delivers those results at the lowest sustainable cost. Each keeps its own record, in your fork, from step 2 to the end. This page defines both, the scoring rules, and the evidence labels every claim carries.

The ideas come from pages 8 to 11 and 20 of *The Ambient AI Worker Factory*. The rules below are the bootcamp's defaults; where a step makes one your design call, it says so.

## Evidence labels

Every result in either record carries one label:

| Label | Means | Example |
| --- | --- | --- |
| **Measured** | You ran it, kept the raw output, and recorded the date, versions and cost | "Our worker, provider B, reference day, 3 runs: 3 accepted" |
| **Documented** | A vendor or the book says so, with the link and the date you checked | "Duet sends a morning brief (product page, checked 13 Dec 2026)" |
| **Unavailable** | You couldn't measure it, and you say why | "Duet: plan not available in my billing country" |

A documented feature is a reason to test, not a result. An unavailable cell stays empty in every comparison table; never fill it from a vendor's description, a classmate's numbers or an estimate.

## The product benchmark

### What gets frozen before a run

Before the first run of a scenario, freeze and commit:

- the **scenario** (fixture version, simulated clock, the standing instruction in words),
- the **answer key** ([reference day](reference-day.md#the-answer-key)),
- the **permissions** each system gets (which mailbox, bank feed, calendar and folder; what it may do without asking),
- the **deadlines** (when an answer must exist to count as on time),
- the **acceptance rules** below.

Give your worker, the reference product and a simple scripted baseline (a rule-based script, where practical) equivalent inputs, deadlines, permissions and instructions.

### Record what you can see

For the reference product, record the date, the plan, the region, any versions it shows, the connectors used, setup time and your own experience with it. Separate **one-time setup** from **recurring effort**. If its model is visible, write it down; if not, write "unknown".

### Two comparisons when the tools differ

The reference product and your worker may reach the data in different ways. So run two comparisons:

1. **Identical inputs.** Both systems get the same exported messages, bank rows, calendar and documents (for example in a test account loaded from your fixtures). This tests the work: the draft, the alerts, the decisions.
2. **Normal integrations.** Each system uses its own usual way to reach the sources. This tests the whole workflow, including setup and connector gaps.

If you can't get access, record "unavailable" with the reason and leave the matched result blank. A failure after a valid start counts as a failure.

### Score the same work

| Measure | Rule, fixed before the run |
| --- | --- |
| **Acceptance** | Accepted outputs delivered on time, divided by all eligible tasks. Incomplete and failed runs count in the denominator. Blocked tasks are tracked separately |
| **Accuracy** | Each proposed time, unsupported claim and exception is checked against the answer key. Any invented availability, commitment or attendee is a **critical defect** |
| **Interruptions** | Precision: useful alerts divided by alerts sent. Recall: material events detected divided by material events labelled. A zero denominator is reported as **undefined**, never as 0 or 100 percent |
| **Human effort** | Setup, prompting, corrections and review timed separately, in minutes |
| **Cost** | All recurring variable cost, failed attempts included, divided by accepted tasks. Costs you can't see are shown as unavailable |

### One row per run, one decision per gap

`benchmarks/product/<date>-<scenario>.md` holds, for each run: the scenario and its version, the system, the expected result, the authority given, date, plan, region, versions, connectors, the raw output (or a link to it outside the public fork if it is sensitive), each measure with its label, the **gap** you found, its **owner**, the **next action** and a **decision**. When the reference product changes materially, re-baseline and keep the original comparison.

## The model benchmark

`benchmarks/models/<date>-<duty>.yaml` holds one entry per model run:

```yaml
duty: watch-commitments
scenario: reference-day@v3
provider: workers-ai          # or the AI Gateway provider name
model_id: "@cf/..."           # the exact ID you called
version: "..."                # or the date-stamped alias, if the provider has no version
date: 2027-03-01
route: single                 # or the route name from step 16
runs: 3
tokens: { input: 0, output: 0, cached_input: 0 }
retries: 0
latency_ms: { median: 0, p95: 0 }
reviewer_minutes: 0
accepted: 0
critical_defects: 0
variable_cost_usd: 0          # every attempt, failed ones included
cost_per_accepted_task_usd: 0 # undefined if accepted is 0
label: measured               # measured | documented | unavailable
notes: ""
```

**Cost per accepted task** is the one number that decides between models: all variable costs across successful and failed attempts, divided by accepted tasks. If nothing was accepted, show the total loss and leave the ratio undefined. A cheaper model that needs one more minute of a person's review can cost more per accepted task than an expensive one.

## Who decides

- An **evaluation owner** freezes prompts, tools, task versions and acceptance rules before a comparison. In this bootcamp that is you, and you commit the freeze before you run.
- A **release owner** reviews results by duty, failures and the cost of switching included, and records the decision. In the classroom a classmate can play this role; on your own, write the decision after a day's pause.

## Where the scorer lives

From step 2, `scripts/score.ts` reads the answer keys and the run records and writes both tables in `benchmarks/README.md`. It computes every measure from the records, never from what a model or a person says about them, and it refuses to compute a comparison where one side is unavailable.

---

[Back to the README](../README.md) · [The reference day](reference-day.md) · [The ambient worker](ambient-worker.md)
