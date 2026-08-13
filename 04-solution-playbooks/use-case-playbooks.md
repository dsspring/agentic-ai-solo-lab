# Use Case Playbooks

> Eight builds that are repeatedly sellable, technically tractable today, and reusable across clients. Each one you ship becomes a template — that reuse is your entire margin as a solo operation.

For each: who buys it, what it does, how to build it, what breaks, and what it's worth.

---

## 1. Inbox triage and response drafting

**Buyer:** small support teams, ops managers, solo professionals (lawyers, agents, clinics) drowning in email.

**Build:** Email webhook → filter obvious noise in code → classifier (small tier) → route → per-category handler drafts a reply grounded in their docs → human approves in a queue → send.

**Pattern:** [routing](../02-agent-engineering/agent-patterns.md) + retrieval. Not an agent.

**What breaks:** threading and quoted history; attachments; multilingual mail; the client's tone being inconsistent in the training examples.

**Value framing:** hours/week × loaded cost, plus response-time reduction. Typical: **$8–20K build, $1–3K/mo**.

**Reuse:** ~70%. The classifier taxonomy and reply templates change; everything else is yours.

---

## 2. Document extraction to structured data

**Buyer:** finance/ops in any business with inbound paperwork — invoices, POs, claims, applications, lab reports.

**Build:** File watcher/upload → PDF parse → page-wise extraction against a strict JSON schema → **validation in code** (totals reconcile, dates plausible, required fields present) → confidence-based routing to review queue → push to their system.

**Pattern:** [chained calls](../02-agent-engineering/agent-patterns.md) with hard validation gates.

**What breaks:** scanned/photographed documents; multi-page tables; unusual vendor layouts; handwriting.

**Value framing:** cost per document, human vs. automated. Easy ROI arithmetic. Typical: **$10–25K build, $1–4K/mo**.

**Reuse:** ~80%. Schema and validators change; the pipeline is identical every time.

---

## 3. Internal knowledge assistant

**Buyer:** any company over ~30 people whose knowledge is scattered across Drive/Notion/Slack/Confluence.

**Build:** Connectors → chunking with metadata → hybrid search + reranker → answer with mandatory citations → Slack bot or web UI. Respect source-level permissions.

**Pattern:** RAG. See [memory-and-state](../02-agent-engineering/memory-and-state.md).

**What breaks:** stale and contradictory documents (the real problem, and worth naming out loud in discovery); permissions leakage across teams; the "I don't know" path being untested.

**Value framing:** time spent searching, plus onboarding speed. Softer ROI — **sell it after** you've delivered something with harder numbers. Typical: **$15–35K build, $2–5K/mo**.

**Caveat:** commodity pressure is highest here. Differentiate on permissions, evaluation, and their specific messy corpus — not on the chat UI.

---

## 4. Lead qualification and CRM hygiene

**Buyer:** sales-led SMBs with a leaky, dirty pipeline.

**Build:** New lead → enrich (web search / data API) → score against their ICP → draft personalized outreach → write to CRM → alert the rep for anything hot. Also a nightly pass that dedupes and fills missing CRM fields.

**Pattern:** workflow + enrichment tools.

**What breaks:** enrichment data quality; over-eager personalization that reads as creepy; CRM API rate limits.

**Value framing:** directly revenue-linked, which makes it the **easiest use case to price on value**. Typical: **$8–20K build, $1.5–4K/mo**.

---

## 5. Meeting → action pipeline

**Buyer:** consultancies, agencies, sales teams, founders.

**Build:** Transcript in (Zoom/Fireflies/etc.) → structured extraction: decisions, action items with owners and dates, risks, follow-ups → create tasks in their tracker → draft the follow-up email → post a summary to Slack.

**Pattern:** chained extraction with a strict schema.

**What breaks:** speaker attribution; implied vs. explicit commitments; ambiguous deadlines ("next week"). Resolve dates in code against the meeting date, never in the prompt.

**Value framing:** modest per-user value but very high satisfaction; good land-and-expand offer. Typical: **$6–15K build, $1–2.5K/mo**.

---

## 6. Compliance / contract review assistant

**Buyer:** in-house counsel at companies too small for a legal team; procurement; insurance brokers.

**Build:** Document in → clause segmentation → check each clause against a client-specific policy checklist → flag deviations with severity, quote the exact clause and cite the policy → produce a review memo. **Always human-reviewed; the system never approves anything.**

**Pattern:** chained calls + evaluator, with an absolute human gate.

**What breaks:** long documents needing careful chunking; cross-references between clauses; the temptation to let it auto-approve — which you must refuse.

**Value framing:** outside-counsel hours avoided. High value, high scrutiny. Typical: **$20–50K build, $3–8K/mo**.

**Requirement:** rigorous [evals](../02-agent-engineering/evals-and-reliability.md) and explicit liability limits in the contract. Never position it as legal advice; position it as **triage that routes a lawyer's attention**.

---

## 7. Reporting and analysis agent

**Buyer:** ops and finance leads assembling the same report every week from the same five sources.

**Build:** Scheduled job → pull from APIs/warehouse → compute metrics **in code** (never let the model do arithmetic) → model writes the narrative, explains movements, flags anomalies → render to a doc/deck/email.

**Pattern:** deterministic pipeline + generation at the last step only.

**What breaks:** the model inventing causes for variance. Constrain it to describing what the data shows and explicitly flagging where cause is unknown.

**Value framing:** hours per report × frequency. Very clean arithmetic. Typical: **$10–25K build, $1.5–3K/mo**.

---

## 8. Customer-facing agent with escalation

**Buyer:** e-commerce, SaaS, service businesses with repetitive inbound questions.

**Build:** Chat widget/WhatsApp → intent routing → grounded answers from their docs → transactional tools (order lookup, reschedule, refund under a limit) → **confidence-gated escalation to a human** with full context handoff.

**Pattern:** agent loop with tightly gated write tools. See [tools-and-mcp](../02-agent-engineering/tools-and-mcp.md).

**What breaks:** everything, more publicly than anywhere else. This is customer-visible; it's where [prompt injection](../06-reference/security-and-trust.md), brand tone, and edge cases all bite at once.

**Value framing:** deflection rate × cost per ticket. Highest value and highest risk. Typical: **$25–60K build, $3–10K/mo**.

**Ship in shadow mode for two weeks first, without exception.**

---

## Choosing your first two

Deliberately pick a **low-risk, high-arithmetic** use case first — #2 (document extraction) or #7 (reporting). They have crisp success criteria, obvious ROI, no customer-facing exposure, and produce the reusable eval and pipeline scaffolding you'll use forever.

Then pick a **second one in the same industry as the first.** Two builds for accounting firms is a specialization; two builds in unrelated industries is two one-offs. See [offers-and-pricing](../05-business/offers-and-pricing.md).

---

## The reusable core across all eight

Build these once, properly:

- Ingestion adapters (email, file drop, webhook, API poll)
- Schema-validated extraction with retry-on-validation-failure
- Confidence scoring and escalation routing
- Human review queue UI
- Structured run logging + cost tracking
- Eval harness and report generator
- Client status dashboard

**That's your product.** The client-specific layer on top is usually 20–30% of the work. Everything you can push from the client layer into this core raises your effective hourly rate on every future project.

---

**Next:** [Offers and pricing →](../05-business/offers-and-pricing.md)
