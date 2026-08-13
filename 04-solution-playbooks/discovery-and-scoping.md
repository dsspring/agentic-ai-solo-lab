# Discovery and Scoping

> Most failed AI projects failed at scoping, not at engineering. This is the highest-leverage hour in the whole engagement.

---

## What a good AI use case looks like

Score any candidate against these six. **Four or more yes = build it. Two or fewer = walk away.**

| Criterion | Why |
|---|---|
| **Repetitive** — happens ≥ weekly, ideally daily | Amortizes the build; creates measurable savings |
| **Language/judgment-heavy** — reading, writing, classifying, summarizing | The actual competence of the technology |
| **Currently done by a human, slowly** | Gives you a baseline to beat and a cost to compare against |
| **Tolerant of an error rate** — or errors are cheaply caught | Nothing here is 100% |
| **Has accessible data** — an API, an inbox, a folder, a database | No access = no project |
| **Owned by one person who feels the pain** | You need a champion with authority |

**Red flags — decline or restructure:**
- Requires 100% accuracy with no review step (medical dosing, financial execution, legal filing)
- Data is locked in a system with no API and no export
- The "problem" is executive curiosity about AI, with no operational owner
- The real problem is a broken process; automating it makes it break faster
- Nobody can articulate what a correct output looks like

That last one is fatal. **If they can't show you 20 examples of a good outcome, there is no project yet** — there's a consulting engagement to define one, which you can sell separately.

---

## The discovery conversation

Sixty minutes, five sections. Take notes verbatim; their words become your prompt and your marketing copy.

### 1. The process as it exists (20 min)
- "Walk me through the last time you did this. Start from the moment it lands."
- "Who does it? How long does it take? How many per week?"
- "What makes one of these harder than another?"
- "What happens when it goes wrong?"

Ask them to *show you*, screen shared. The narrated version of a process and the actual version differ every single time.

### 2. The data (10 min)
- Where does the input come from? What format? How consistent?
- Can I get 50 real historical examples with their outcomes?
- Is any of it personal, regulated, or confidential?
- Who controls access, and how long will approval take?

**The 50-examples ask is the real test of the engagement.** A client who can't produce them in a week either doesn't have the data or doesn't have the priority. Better to learn that now.

### 3. The definition of done (10 min)
- What accuracy would make this worth paying for?
- What happens to the cases the system can't handle?
- Who reviews the output, and for how long into the future?

Push for a **number**. "Pretty accurate" is not an acceptance criterion; "94% of invoices coded correctly, remainder flagged for review" is.

### 4. The value (10 min)
- Hours saved per week × loaded hourly cost = the annual number
- Or: revenue unlocked, errors avoided, response time reduced

**Get them to say the number out loud.** You will quote against it in [pricing](../05-business/offers-and-pricing.md), and a number they said themselves is one they'll defend internally.

### 5. Constraints (10 min)
- Where must this run? Any cloud/data-residency requirement?
- Who else needs to approve? Security review? Procurement?
- What's the deadline, and what's driving it?

---

## The scoping document (send within 48 hours)

One page. If it takes more than one page, the scope is too big.

```markdown
# {Client} — {Process} Automation: Scope

## Problem
{2 sentences, in their words}

## Current state
{Volume, time per unit, who does it, current cost}

## Proposed solution
{3–5 sentences, plain language, no jargon}

## In scope
- {Specific, bounded, countable}

## Explicitly out of scope
- {The list that saves your project — be generous here}

## Success criteria
- {Measured on a 100-case eval set}
- {Latency / volume targets}
- {Escalation path for the remainder}

## What I need from you
- {Data access, by date}
- {50 historical examples, by date}
- {Named reviewer for acceptance}

## Timeline
{Phases with dates}

## Investment
{Price. See offers-and-pricing.}
```

**"Explicitly out of scope" is the most important section in the document.** Scope creep is the primary way solo projects go unprofitable. Write down the adjacent things you are *not* doing, and name them as a phase 2.

---

## Sizing: the three-tier ladder

| Tier | Duration | Deliverable | Use when |
|---|---|---|---|
| **Diagnostic** | 1–2 weeks | Process map, feasibility assessment, eval set, recommendation | They're unsure; you're unsure; data access is unclear |
| **Pilot** | 3–5 weeks | Working system on one workflow, shadow-mode results, eval report | Clear use case, want proof before committing |
| **Production** | 6–12 weeks | Deployed, monitored, documented, handed over | Pilot succeeded or the case is obvious |

**Always try to sell the diagnostic first.** It's low-risk for them, it's paid, it de-risks you enormously, and the client who buys a diagnostic converts to a build at a very high rate. A free scoping call that turns into a fixed-price build on incomplete information is how you lose a month.

---

## Scoping smells

| Signal | What it means | Response |
|---|---|---|
| "Can it also just..." repeatedly | Scope creep beginning | "Great phase 2 candidate — let me price that separately" |
| No one can produce examples | Process isn't as defined as claimed | Sell the diagnostic |
| Three stakeholders, three goals | No decision-maker | Get them in one room or decline |
| "We want it to be fully autonomous" | Unrealistic risk appetite | Reframe around escalation rate |
| Deadline driven by a board demo | Theater, not operations | Scope to what's demoable, price accordingly |
| They want to own the IP entirely | Kills your reuse margin | Price it 2–3x or negotiate a licence |

---

**Next:** [Use case playbooks →](use-case-playbooks.md)
