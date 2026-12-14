# Serverless or always on: why your ambient worker keeps no computer waiting

An ambient worker has to be ready whenever an email, a bank row or a schedule arrives. There are two ways to be ready. You can keep **a computer that waits**, running all day for each person or customer, as Claude Duet and OpenAI Dots do. Or you can build **a worker that wakes**: nothing runs until an event arrives, the work is done, and it sleeps again. This bootcamp builds the second, because ambient work is mostly quiet, and on a quiet day a waiting computer is the bill.

## The two designs

| | Always on (a computer that waits) | Serverless (a worker that wakes) |
| --- | --- | --- |
| **What runs** | A cloud computer, often with a browser, per person or per agent | Cloudflare Workers, Queues, Workflows and Durable Objects, started by events |
| **Between events** | The computer keeps running | Nothing runs; duties and pending work wait in Neon |
| **How work arrives** | The agent's own loop checks and schedules work on its computer | A Cron Trigger (schedule) or a Queue message (event) wakes a Worker; a Workflow resumes after a reply or an approval |
| **Where state lives** | On the computer's disk and in the agent's memory | In the business record (Neon, row-level security per customer); a run's session in a Durable Object |
| **What a restart costs** | Whatever was only in memory or on that disk | Nothing the record can't rebuild; the worker reloads it before it acts |
| **Customers per deployment** | Usually one person or one agent per computer | Many customers in one deployment, behind tenant walls |
| **What you pay for** | Hours the computer is up, busy or not | Requests, CPU time, queue operations and Workflow steps actually used |
| **What it can reach** | Any website, through its browser | The typed MCP tools and sources you wire in, and the sites each duty lists, through a browser started for the run |
| **Long jobs** | One long session | Split into Workflow steps that can sleep and retry |
| **Who looks after it** | You patch, size and restart the machines | The platform runs it; you own the code and the record |

## What it costs: one Ledger Desk shop for a month

The figures below show the method. The workload is invented for illustration, not measured; step 18 replaces it with your own records. Prices are list prices: Cloudflare's [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) page (updated 8 December 2026), and for the always-on side, an AWS `t4g.medium` (2 vCPUs, 4 GiB) on demand in us-east-1 at $0.0336 an hour, as listed by the [Holori calculator](https://calculator.holori.com/aws/ec2/t4g.medium/us-east-1) (updated 16 July 2026). Check both before you quote them.

**The workload.** About 100 events a day (mail, bank rows, schedule runs), so 3,000 a month; about 300 duty runs, of about 10 Workflow steps each.

| Serverless line | Monthly use (illustrative) | List price beyond the included allowance | Cost |
| --- | --- | --- | --- |
| Worker requests | 30,000 | $0.30 per million | $0.009 |
| Worker CPU time | 1,000,000 ms | $0.02 per million ms | $0.020 |
| Queue operations | 9,000 (3 per message) | $0.40 per million | $0.004 |
| Workflow steps | 3,000 | $0.80 per 100,000 | $0.024 |
| Durable Object requests | 20,000 | $0.15 per million | $0.003 |
| Durable Object duration | about 400 GB-seconds | $12.50 per million GB-s | $0.005 |
| **Total** | | | **about $0.07** |

That is the cost if every included allowance were already used up by other customers. The Workers Paid plan's $5 a month per account includes, among other things, 10 million requests, 30 million CPU milliseconds and 500,000 Workflow steps, so your first many customers fit inside it. The totals below add the $5 to the use beyond those allowances.

**The always-on version** of the same shop, one small computer per customer: $0.0336 × 730 hours = **about $24.50 a month**, whether the shop had a busy day or a quiet one, before any disk or browser.

| Customers | Serverless runtime (illustrative) | One small always-on computer each |
| --- | --- | --- |
| 1 | $5 (the plan's minimum) | about $24.50 |
| 100 | about $7 | about $2,450 |
| 1,000 | about $60 | about $24,500 |

Three things this table leaves out, on purpose, because they are the same in both designs: **model calls**, **the database** and **review minutes**. In an ambient worker those are usually most of the cost per accepted task ([lesson 37.3](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/the-economics-of-digital-ftes/the-biggest-line-is-people/)). The runtime is the line where the design choice decides the cost, and serverless makes it close to zero, so the price you set in step 18 can be spent on the lines that matter.

**Cheap only if the walls hold.** These savings come from serving many customers in one deployment instead of one computer each, so they are worth something only if no customer can reach another's work. Hold the wall at every layer: **routing** (the company comes only from the verified sign-in, never from a URL or tool input, and Durable Object names are built from it: step 12), **storage** (every business row carries the company and Neon's row-level security enforces it; each runtime session sits in its own Durable Object), and **anything that runs code or a browser**, if a later release adds one (its own sandbox per customer session, with no secrets inside it). One cross-tenant leak costs more than every computer you saved.

## What Pi Durable adds, and the one setting that keeps it cheap

Your duty runs use Pi Durable through Cloudflare's `PiHarness`, which keeps the run's transcript, inbox and tasks in the Durable Object's own SQLite tables (named `pi_...`). Cloudflare's [Pi page](https://developers.cloudflare.com/agents/harnesses/pi/) (checked 13 December 2026) says what that gives a worker that wakes:

- **A crash mid-run is not lost.** "If the object is evicted mid-run, the job's alarm restarts it, Pi reopens its storage, and the run continues." A tool marked `replay: "safe"` runs again; any other interrupted tool returns an *interrupted* result to the model, which is why your worker's own action keys (step 6) still decide whether a draft or a send happened. A task that keeps crashing stops after `restartLimit` restarts (5 by default).
- **Waiting can cost nothing, but only if you let it sleep.** Pi's timers live in memory, so the harness needs an `onWake` handler to let the object sleep while tasks wait. **Without `onWake`, the object stays in memory and billed**, and Cloudflare logs a warning. A worker that never sleeps is an always-on computer by another name; check for that warning in step 6 when you measure what the worker costs while it waits.
- **Limits to know.** A model call that streams for more than 15 minutes can be cut off, so long reasoning belongs in Workflow steps. Pi Durable is "experimental and its API can change in minor releases", and Pi 1.8 changes its stored format one way the first time an object starts on it ([sources and versions](sources-and-versions.md)).

What Pi Durable's own storage does **not** do is keep customers apart. A Durable Object per run or per person keeps one runtime session from seeing another's, but the commitments, drafts and approvals live in Neon, and only the tenant walls there (row-level security, the company from the verified token, step 12) stop a leak.

## When always on is the better choice

Be fair to the other design. It is the right one when:

- **The work needs a whole desktop all day.** Clicking through desktop software, or a browser session that must stay signed in for hours, needs a computer that waits. Your worker has a browser and a computer **on demand** instead (steps 13 and 14): started for a duty run, stopped afterwards, with the computer's files kept between wakes. A graphical desktop stays a coverage gap.
- **The load is high and steady.** A machine busy every hour of the day earns its cost; pay-per-use can then cost more per request. Ambient work is the opposite: mostly quiet, with bursts.
- **The buyer wants it ready-made.** Duet and Dots come with a computer, skills and thousands of connected apps already set up, and Dots can reach the user's own laptop. A serverless worker reaches only what you build and connect, which is the point for a product, and a cost for a personal assistant.
- **One person, one assistant.** A personal agent sold as part of a subscription can spread a computer's cost across everything that person does. A worker sold to many small businesses can't.

Neither vendor publishes how its computers are built or what one costs to run. Some third-party write-ups say Duet runs a container or virtual machine per account and Dots a virtual machine per dot; treat that as their claim, not a fact, and never as a price.

## What you do with this in the bootcamp

- **Step 6** wakes the worker on schedules and queue events, and measures what it costs while it waits.
- **Step 18** prices the workload from your own records: runtime is one line, beside model calls, retries, storage and review minutes, at 1x, 3x and 10x.
- **Steps 13 and 14** give the worker its own browser and computer on demand, and measure what a session and a machine cost per run, idle time included.
- **Step 17** records what remains a coverage gap (a person's own computer, a graphical desktop, voice) beside any price comparison with Duet.

---

[Back to the README](../README.md) · [The always-on shift](the-always-on-shift.md) · [The ambient worker](ambient-worker.md) · [Sources and versions](sources-and-versions.md)
