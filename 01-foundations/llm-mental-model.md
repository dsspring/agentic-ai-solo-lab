# LLM Mental Model

> The minimum accurate model of what you're building on. Nearly every production bug you hit traces back to one of these six properties.

---

## 1. It's a next-token predictor with a context window

The model sees a sequence of tokens and predicts the next one. That's the whole mechanism. Everything else — reasoning, tool use, agents — is scaffolding built on top of that loop.

**Consequences you will feel:**
- The model has no state between calls. Every request is fresh. Any "memory" is something *you* put back into the context.
- Output quality is a function of what's in the context window, not what the model "knows."
- The model cannot reliably tell you what it doesn't know, because not-knowing isn't a state it can inspect.

## 2. Context is a budget, not a container

A 200K context window doesn't mean you should fill it. Attention degrades as context grows: relevant details buried in the middle of a long context get weighted less than the same details near the start or end.

**Rule:** the right context is the *smallest* set of tokens that makes the correct answer likely. Adding more information often makes output worse, not better. See [prompting-and-context](prompting-and-context.md).

## 3. Sampling is stochastic — identical inputs give different outputs

`temperature` controls how much. Even at `temperature=0` you don't get bit-exact reproducibility across model versions or infrastructure.

**Consequences:**
- You cannot unit-test an LLM call the way you test a function. You need [evals](../02-agent-engineering/evals-and-reliability.md).
- Anything that must be deterministic should be done in code, not by the model. Let the model *decide*; let code *execute*.

## 4. Confabulation is a property of the mechanism, not a bug to patch

The model produces plausible continuations. When the truth isn't recoverable from the context or the weights, plausible-but-wrong is a natural output.

**Mitigations that work:**
- **Ground it** — put the real data in the context (retrieval, tool results).
- **Constrain it** — structured output schemas, enums instead of free text.
- **Verify it** — a second call, a code check, or a human. See [evals](../02-agent-engineering/evals-and-reliability.md).

**Mitigations that don't work:** telling it "don't hallucinate," asking for a self-reported confidence score and trusting it, setting temperature to zero and hoping.

## 5. Instruction-following degrades with instruction count

Somewhere past a dozen or so competing rules in a system prompt, adherence gets unreliable — especially for rules that only apply in rare branches.

**Fix:** decompose. One agent with 40 rules becomes three agents with 12 rules each, or one agent whose rare branches are enforced by tools that implement the rule in code.

## 6. Cost and latency scale with tokens — in both directions

Input tokens are cheap-ish; output tokens run about 5x input across the current lineup. Extended-thinking tokens bill at the *output* rate. An agent loop multiplies this: 10 turns over a 20K-token context is ~200K input tokens, because the full history is resent each turn.

This is why [cost-and-latency](../03-build-stack/cost-and-latency.md) is a design concern from version one, not a cleanup task.

---

## Choosing a model tier

Think in tiers, not model names — names churn, tiers don't.

| Tier | Use for | Trade-off |
|---|---|---|
| **Small/fast** (Haiku class) | Classification, extraction, routing, high-volume simple calls | Weaker on multi-step reasoning and long tool chains |
| **Balanced** (Sonnet class) | Default for most agent work: tool loops, RAG, drafting | Best capability per dollar |
| **Frontier** (Opus / Fable class) | Hard reasoning, ambiguous planning, code architecture | 2–10x the price; often unnecessary |

**Practical routing:** build with the balanced tier. Downgrade individual steps to small/fast once evals prove it holds. Upgrade only the specific step that's failing. Mixed-tier pipelines are normal, and they're where most of your cost savings live.

> **[VOLATILE — verified 2026-08]** Current lineup: Claude Opus 5, Sonnet 5, Haiku 4.5, and Fable 5. IDs and rates in the [cheatsheet](../06-reference/cheatsheet.md).

---

## Worked example: one task, three engineering levels

**Task:** extract invoice line items from a PDF into structured JSON.

| Approach | Result |
|---|---|
| Frontier model, prompt = "extract the line items" | Works in the demo. Fails on the ~8% of invoices with multi-page tables. No way to know which 8%. |
| Balanced model + explicit JSON schema + page-by-page loop + arithmetic check in code (do line items sum to the stated total?) | Correct on ~99%. The remaining 1% is *flagged*, not silently wrong. |
| Small model + schema, with balanced-model retry on validation failure | Same accuracy, roughly 70% cheaper. |

The third row is engineering. The first is a demo.

**The gap between them is your entire value proposition as a solutions company.** Clients can get row one from a chat interface for $20/month. They pay you for rows two and three.

---

**Next:** [Prompting and context →](prompting-and-context.md)
