# Sales and Delivery

> Building is the part you enjoy. This is the part that determines whether you get to keep doing it.

---

## Where clients actually come from (solo, first two years)

Ranked by realistic yield:

1. **Your existing network** — former colleagues, clients, employers. Nearly all of your first three clients. Tell 40 people specifically what you now do.
2. **Referrals from delivered work** — the compounding channel. Ask explicitly at the acceptance meeting, when satisfaction peaks.
3. **Narrow public expertise** — write case studies about *your specialization*. One post about invoice extraction for construction firms outperforms fifty about AI trends.
4. **Communities where your buyer already is** — industry associations, trade Slacks, local business groups. Be useful for months before selling anything.
5. **Partnerships** — agencies, MSPs, accountants, and consultancies with the client relationship but no AI capability. **The most underrated channel for a solo operator**; one good partner can supply steady work.
6. **Cold outreach** — works only when it's extremely specific to a named process at a named company. Low yield, high effort.

**Not on this list:** generic content marketing, paid ads, conference sponsorships. They don't pay back at solo scale.

---

## The pipeline

```
Conversation → Qualification call (30m) → Paid audit → Build proposal → Build → Managed operation
                       ↓ (not a fit)
                    Referral out
```

**Qualify hard.** Your scarcest resource is delivery time, and a bad client consumes more of it than two good ones. Disqualify on: no budget authority, no accessible data, no operational owner, unrealistic accuracy expectations, or a bad-vibes first call. Refer them elsewhere — referring out builds reputation.

**Track it simply.** A spreadsheet with company, contact, stage, next action, next date. A CRM at this scale is procrastination.

---

## The proposal

Follow the one-page scope from [discovery-and-scoping](../04-solution-playbooks/discovery-and-scoping.md), plus three options from [offers-and-pricing](offers-and-pricing.md). Send within 48 hours of the call, while the pain is vivid.

**Present it live, don't email it cold.** Walk them through it on a call, watch reactions, handle objections in real time, then send the document. Emailed proposals get forwarded, deprioritized, and negotiated by people who never heard the reasoning.

---

## Contract essentials

Get a lawyer to produce your base MSA + SOW template once; reuse it forever. *This section is general guidance, not legal advice.*

**In the MSA:**
- **Limitation of liability** capped at fees paid. Essential. Non-negotiable for a solo operator.
- IP: you retain framework/tooling; client gets a perpetual licence to the delivered system.
- Confidentiality, both directions.
- Data processing terms (and a DPA if there's personal data in scope).
- **Explicit disclaimer that AI outputs require human review** for consequential decisions.
- Payment terms, late fees, and your right to suspend work on non-payment.
- Termination clauses for both sides.

**In each SOW:**
- Deliverables, dated
- **Acceptance criteria stated as eval numbers** — "≥93% on the agreed 120-case set"
- Client obligations with dates (data access, examples, named reviewer) and what happens if they slip
- Explicit out-of-scope list
- Change-request process and rate

**The acceptance-criteria clause is the one that saves you.** Without a number, "done" is whatever the client feels on the day. With a number, done is a measurement you both agreed to before you started.

---

## Delivery rhythm

| Cadence | What |
|---|---|
| **Weekly** | 20-minute update call. Same three items: shipped, next, blocked. Never skip — silence reads as trouble. |
| **Written after every call** | Decisions and action items with owners. Your paper trail. |
| **Milestone demos** | Show working software, never slides. Get reactions early. |
| **Acceptance** | Walk the eval report line by line against the SOW criteria. Sign-off in writing. |
| **Monthly (post-launch)** | The value report: volume, accuracy, cost, hours saved, changes made. |

**The two-week shadow-mode period** before go-live is both risk reduction and sales material. It routinely surfaces that the real process differs from the described one — far cheaper to find then than after launch.

---

## Handover so you're not trapped

A managed-operation contract is good; being unable to take a holiday is not. Every project ships with:

- README covering architecture, config, and how to run it
- Runbook: restart, replay a failed run, **kill switch**
- Eval suite runnable with one command
- Named contact and severity-based response times
- A 60-minute recorded walkthrough for their team

Clients who can see how it works trust it more and interrupt you less.

---

## Managing yourself

**Time allocation that works:** roughly 60% delivery, 20% sales, 20% everything else (admin, learning, templates). The failure pattern is 100% delivery during a project, then an empty pipeline for two months. **Sales time is non-negotiable even in a busy delivery week** — book it in the calendar.

**Cap concurrent builds at two.** Three is where quality slips, and a solo reputation survives exactly one badly-delivered project.

**Reinvest in the reusable core** (see [use-case-playbooks](../04-solution-playbooks/use-case-playbooks.md)). Every hour spent making the eval harness or logging layer more general pays out on every future project. This is the only real leverage you have without hiring.

**Set a runway floor.** Six months of personal expenses in the bank. Below that, take work you'd otherwise decline — and know in advance that you're doing it, so it's a decision rather than a slide.

**Learning budget:** a few hours a week. The field moves; your foundations don't. Track model releases and SDK changes because they affect deployed clients; ignore most of the rest.

---

## Knowing when to stop being solo

Signals it's time to subcontract or hire:
- Turning down good work more than once a quarter
- Delivery quality slipping under load
- Sales stops entirely whenever you're building
- One client is over 50% of revenue (concentration risk)

**Start with subcontractors, not employees.** A trusted contractor for frontend or QA extends capacity without changing what you are.

---

**Next:** [Cheatsheet →](../06-reference/cheatsheet.md) · [Security and trust →](../06-reference/security-and-trust.md)
