# Cost and Latency

> Your margin lives here. On a fixed-fee or per-seat contract, every token is coming out of your own pocket.

---

## The cost model

```
cost = (input_tokens × input_rate) + (output_tokens × output_rate)
```

Three things people forget:

1. **Output is ~5x input.** Long outputs dominate the bill.
2. **Thinking tokens bill at the output rate.**
3. **Agent loops resend history.** A 10-turn run over a 20K context is ~200K cumulative input tokens, not 20K. **Agent cost grows roughly with turns².**

> **[VOLATILE — verified 2026-08-13]** Per million tokens (input/output): Haiku 4.5 $1/$5 · Sonnet 5 $3/$15 (introductory $2/$10 through Aug 31, 2026) · Opus 5 $5/$25 · Fable 5 $10/$50. Cache hits ~0.1x base input; 5-min cache write ~1.25x, 1-hour write ~2x. Batch API: flat 50% off, stacks with caching.
> Verify at https://claude.com/pricing

---

## The seven levers, in order of impact

### 1. Prompt caching — up to ~90% off repeated input
The biggest single win for any system with a stable prefix. Put the system prompt, tool definitions, few-shot examples, and reference documents at the front and never mutate them between calls.

**Common self-inflicted wound:** interpolating a timestamp, request ID, or username into the system prompt. That invalidates the cache on every call. Move volatile values into the user message.

### 2. Model routing — 5–10x on the steps that don't need power
Don't run one tier for everything. Classification, extraction, and routing go to the small tier. Reserve the frontier tier for the one step that actually needs it. Prove each downgrade with [evals](../02-agent-engineering/evals-and-reliability.md), then keep it.

### 3. Batch API — flat 50% off
Anything not needed within 24 hours: nightly document processing, backfills, eval runs, bulk classification. Stacks with caching. If you're running evals at full price, you're wasting money.

### 4. Cut output tokens
Ask for structured minimal output. `{"category":"billing","order":"A-4421"}` instead of a paragraph explaining the categorization. Use `max_tokens` as a real ceiling. Don't ask for explanations you'll never read.

### 5. Cut turns
Fewer, better tools (see [tools-and-mcp](../02-agent-engineering/tools-and-mcp.md)) means fewer round trips. Turn count is the multiplier on everything else — one consolidated tool that saves 3 turns on a 6-turn task nearly halves the cost.

### 6. Manage thinking budget
Use extended thinking where it earns its keep, off where it doesn't. A classifier doesn't need to think. A contract analyzer does.

### 7. Don't call the model at all
The cheapest token is the one you don't send. Cache deterministic results. Filter obvious cases in code before the LLM sees them. If 40% of inbound email is an automated no-reply notification, a regex handles it for free.

---

## Worked example: unit economics of a support-triage deployment

**Volume:** 3,000 emails/month.

**Naive build** — one frontier-tier call, full context, no caching:
- ~8K input + 800 output per email
- 3,000 × (8K × $5/M + 800 × $25/M) = 3,000 × ($0.040 + $0.020) = **$180/mo**

**Engineered build:**
- Regex filter removes 25% (auto-notifications) → 2,250 emails reach the model
- Small-tier router (~1K in, 50 out): 2,250 × ($0.001 + $0.00025) ≈ $2.81
- 70% resolved by a balanced-tier handler with a cached 6K prefix:
  1,575 × (cached 6K ≈ $0.0018 + 1K fresh × $3/M + 400 out × $15/M) ≈ 1,575 × $0.0108 ≈ **$17.01**
- 30% escalated to a frontier-tier analysis + draft: 675 × ($0.030 + $0.020) ≈ **$33.75**
- **Total ≈ $54/mo — a 3.3x reduction**, with *better* accuracy because each step is specialized.

**Why this matters commercially:** if you sell this at $1,500/month, the naive build has 88% gross margin and the engineered one has 96%. On its own that's nice. But the real point is that the engineered version is the one you can safely offer at a *fixed* price — because you've also bounded the p95 case.

**Always price against p95, not the mean.** One runaway agent loop can cost more than a hundred normal runs.

---

## Latency

| Lever | Effect |
|---|---|
| **Stream the response** | Doesn't reduce latency; transforms the perception of it. Do it in any user-facing surface. |
| Smaller model tier | Large win on time-to-first-token |
| Parallelize independent calls | Wall-clock win, no extra cost |
| Cache hits | Faster prefill as well as cheaper |
| Fewer turns | The dominant factor in agent latency |
| Reduce output length | Generation is usually the bulk of the time |
| Async + notify | The right answer when the task genuinely takes 40 seconds |

**Set a latency budget per use case before building.** "Under 3 seconds because it's in a chat widget" and "under 10 minutes because it runs on new-invoice-received" are completely different architectures. Getting this wrong is a rebuild, not a tune.

---

## Guardrails you must build

- **Per-run token/cost cap** with a hard kill. Non-negotiable for anything with an agent loop.
- **Per-client monthly spend limit** on the API key.
- **Cost logged per run**, queryable by client and by day.
- **Daily anomaly alert** at 2x the trailing average.

Without these, one malformed input at 2 a.m. can produce an invoice you have to explain.

---

## Reporting cost to the client

Show it. A monthly line — "3,142 emails processed, $61 in model costs, $0.019 each" — does three things: justifies your fee by contrast, builds trust through transparency, and pre-empts the "isn't AI expensive?" objection before it forms.

---

**Next:** [Discovery and scoping →](../04-solution-playbooks/discovery-and-scoping.md)
