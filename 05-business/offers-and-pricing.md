# Offers and Pricing

> Engineering skill sets your ceiling. Positioning and pricing determine where in that range you actually land — and for a one-person company the gap between the two is often 3–5x.

---

## Positioning: narrow beats broad

"I build AI agents" competes with everyone. "I automate invoice processing for construction subcontractors" competes with almost nobody.

**The specialization axes, best first:**
1. **Industry + process** — "document extraction for insurance brokers." Highest pricing power. Your second client is 60% cheaper to serve than your first.
2. **Process only** — "inbox triage for any SMB." Good reuse, weaker referral network.
3. **Technology only** — "MCP integrations." Commoditizes fast.
4. **Generalist** — competes on price. Avoid.

**How to pick:** look at your last five conversations. Which industry did you understand fastest? Where do you already have a network? Which had budget? Specialize there. **You can change it in six months** — this decision is reversible and delaying it is more expensive than getting it slightly wrong.

**The positioning statement:**
> I help {specific buyer} {achieve specific outcome} by {building specific thing}, so they can {business result}.

> "I help mid-size accounting firms cut client-document processing time by 80% by building AI extraction pipelines into their existing workflow, so they can take on more clients without hiring."

Note there is no "AI-powered," no "cutting-edge," no "agentic." Buyers don't purchase the technology.

---

## The offer ladder

| Offer | Price | Duration | Purpose |
|---|---|---|---|
| **AI Opportunity Audit** | $2.5–7.5K | 1–2 wks | Paid entry point; qualifies them; produces the build scope |
| **Pilot** | $8–20K | 3–5 wks | Proof on one workflow; shadow-mode results |
| **Production build** | $20–60K | 6–12 wks | Deployed, monitored, documented |
| **Managed operation** | $1.5–8K/mo | Ongoing | Monitoring, tuning, support, model upgrades |
| **Advisory retainer** | $2–5K/mo | Ongoing | Fractional AI lead; a few days a month |

**The whole business is the last two rows.** Builds are lumpy and finite. Recurring revenue is what makes a one-person company survivable, so design every build to end in a managed-operation contract and price accordingly.

**Never do free pilots.** A free pilot signals the work is worthless and attracts clients who won't buy. If they need to reduce risk, sell a cheap paid audit instead.

---

## Pricing method

### Never price by the hour
Hourly pricing punishes you for getting faster, caps your income at your calendar, and turns every efficiency gain into a pay cut. It also invites scrutiny of your time rather than your outcome.

### Price against the value they stated
In [discovery](../04-solution-playbooks/discovery-and-scoping.md) you made them say the number. Use it.

```
Their stated annual value:            $120,000
Reasonable capture (10–25%):          $12,000–30,000
→ Build price:                        $25,000
→ Managed operation:                  $2,500/mo
```

**Present it as arithmetic they can verify**, not as a rate:

> "Your team spends about 25 hours a week on this. At a loaded cost of roughly $60/hour, that's $78,000 a year. The system handles about 85% of that volume automatically. The build is $25,000 and ongoing operation is $2,500 a month — so it pays back in about five months, and after that it's saving you $40,000 a year."

That paragraph does more work than any deck.

### Sanity-check your floor
Estimate your hours honestly, multiply by 2 (you will underestimate), and apply a target effective rate of $150–300/hour. If value-based pricing lands below that floor, the project isn't worth doing — decline it or reduce scope.

### Always quote three options
Anchor high, make the middle one obviously right. Buyers choose *between your options* rather than between you and nothing.

| | Pilot | **Production** | Enterprise |
|---|---|---|---|
| Scope | One workflow | Full workflow + integration | Multiple workflows + team training |
| Price | $12K | **$28K** | $55K |
| Ongoing | $1.5K/mo | **$2.5K/mo** | $6K/mo |

---

## Structuring the money

- **50% up front, 50% on acceptance.** Non-negotiable for a solo operation; you cannot float a client's cash flow.
- **Longer builds:** 40% up front, 30% at milestone, 30% on acceptance.
- **API costs billed through** at cost, or explicitly included with a stated volume ceiling. Never absorb unbounded usage.
- **Managed operation billed monthly in advance**, 3-month minimum, 30-day notice.
- **Change requests are priced separately.** Always. A friendly "sure, I can add that" is how a profitable project becomes a loss.

**Retain your IP.** Grant the client a perpetual licence to use the delivered system; keep ownership of the underlying framework, eval harness, and tooling. If they insist on full IP assignment, price it at 2–3x — because you're selling your reuse margin.

---

## Handling the standard objections

| Objection | Response |
|---|---|
| "That's expensive" | "Compared to what? Let's put it against the $78K you're spending on this now." |
| "Can we start smaller?" | "Yes — that's the audit at $5K. It also tells us whether the build is worth doing." |
| "Our team could build this" | "They could. This is 8 weeks of one engineer's time plus the reliability work most teams skip. What else would those 8 weeks go to?" |
| "What if the AI gets it wrong?" | Best question they can ask. Answer with your eval numbers, escalation design, and kill switch. This is where [evals](../02-agent-engineering/evals-and-reliability.md) close the sale. |
| "Can you do it for less?" | Reduce scope, never the rate. "At $18K I'd cover the extraction but not the CRM integration." |
| "Send me a proposal" (cold) | Not yet. "Let me ask three questions first so the proposal is actually about your situation." |

---

## Raising prices

Raise on every second or third new client until you start losing about a third of your deals. Losing zero deals means you're underpriced. Existing clients keep their rate until renewal — then raise with 60 days' notice and a summary of the value delivered that year.

**The report you produce monthly** (runs processed, accuracy, cost, hours saved) *is* the renewal argument. Build it into the product from day one; see [deploy-and-operate](../03-build-stack/deploy-and-operate.md).

---

**Next:** [Sales and delivery →](sales-and-delivery.md)
