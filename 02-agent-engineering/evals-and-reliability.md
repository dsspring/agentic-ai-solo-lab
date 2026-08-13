# Evals and Reliability

> This is the file that makes you money. Anyone can demo an agent. Being able to say **"this is 96% accurate on 200 real cases, here's the report, here's what happens to the other 4%"** is the entire difference between a hobbyist and a vendor.

---

## Why you cannot skip this

- LLM outputs are stochastic — you can't unit-test them.
- Model updates change behavior. A silent regression can run for weeks.
- Prompt edits have non-local effects: fixing case A breaks case B.
- **You cannot price with confidence what you cannot measure.** Every fixed-fee project needs a definition of "done," and evals are that definition.

Without evals you're not engineering, you're gambling with someone else's business process.

---

## Build the eval set before you build the agent

The eval set is the specification. Writing it forces the scoping conversation you'd otherwise have three weeks in, when it's expensive.

**Sourcing cases:**
1. Ask the client for 30–50 real historical inputs with known-correct outcomes. This is the single most valuable artifact you can get in discovery.
2. Add every edge case they mention in conversation ("sometimes vendors send it as a photo").
3. Add adversarial cases: empty input, wrong language, malformed, injection attempts, the ambiguous case.
4. Add every production failure, forever. **Every bug becomes a permanent test case.**

**Size:** 30 cases catches gross breakage. 100–200 gives real signal. Weight by frequency — if 60% of real volume is one input type, your set should reflect that.

---

## Three grader types

| Grader | Use for | Cost | Trust |
|---|---|---|---|
| **Code** | Exact match, JSON schema validity, numeric tolerance, "did it call tool X", latency, cost | Free | Total |
| **LLM-as-judge** | Tone, completeness, faithfulness to source, "is this a good summary" | Cheap | Good, if built well |
| **Human** | Final acceptance, ambiguous judgment, anything with legal/financial exposure | Expensive | Ground truth |

**Use code graders wherever you possibly can.** Reshape the task so it's code-gradable: instead of "write a summary," ask for a summary *plus* the three key entities — then grade the entities in code. You get a cheap, reliable proxy signal.

### Building an LLM judge that isn't useless
- Give it a **rubric with explicit criteria**, not "rate 1–10."
- Make it output a **binary or 3-point** judgment. Fine-grained scores from judges are noise.
- Have it **cite evidence** before judging.
- **Validate the judge against human labels** on ~30 cases. If it doesn't agree with you, it isn't measuring your thing.
- Use a different (usually stronger) model as judge than the one being judged.

```xml
<rubric>
A response PASSES only if ALL are true:
1. Every factual claim appears in <source_document>
2. It answers the user's actual question
3. It states explicitly when the document doesn't contain the answer
</rubric>

Quote the evidence for each criterion, then output PASS or FAIL.
```

---

## What to measure for an agent (beyond accuracy)

| Metric | Why it matters |
|---|---|
| Task success rate | The headline number in your client report |
| **Failure mode distribution** | Wrong answers, refusals, and crashes need different fixes |
| Tool-call precision | Right tool, right arguments |
| Turns to completion | Rising turns = degrading reasoning or bad tool descriptions |
| Cost per task (p50 / p95) | p95 is what kills margins on fixed-fee work |
| Latency (p50 / p95) | Drives UX and whether it can be synchronous |
| Escalation rate | Frames the human-in-the-loop staffing cost |

**Track p95, not just the mean.** The mean hides the runs that cost 40x and time out.

---

## Reliability patterns

**Validate every structured output in code.** Schema-check, then retry with the validation error fed back as a message. This alone removes most malformed-output failures.

**Retry with feedback, not with hope.** Resending the identical prompt is nearly worthless. Include what went wrong.

**Fail closed on anything consequential.** If confidence is low or validation fails twice, escalate to a human. An agent that says "I need a person on this one" is a *feature you sell*, not an admission of weakness.

**Circuit-break on cost and turns.** Hard caps per run: max turns, max tokens, max wall-clock. Kill and escalate on breach.

**Pin your model version.** Use dated/pinned model IDs in production so an upstream release can't silently change your system. Upgrade deliberately, gated by an eval run.

**Log everything, replay anything.** Full input, rendered prompt, every tool call and result, tokens, cost, latency, final output, and outcome if known. When a client says "it got this wrong last Tuesday," you need to reconstruct that exact run.

---

## Worked example: shipping an email-triage agent

**Task:** classify inbound support email into 6 categories, extract order number, draft a reply.

**1. Eval set (day 1):** 150 real emails from the client's last quarter with the outcome each actually got. Distribution matched to real volume. Plus 12 adversarial cases.

**2. Graders:**
- Category → code grader, exact match against label
- Order number → code grader, regex + presence check
- Draft reply → LLM judge, 3-criterion rubric, validated against 30 of the client's own labels

**3. Baseline run:** 78% category accuracy. Failures cluster in two categories that overlap semantically.

**4. Iterations:**
- Added 4 few-shot examples of the confused pair → 87%
- Split into two calls: coarse route, then a fine classifier only for the ambiguous branch → 93%
- Added a confidence-based escalation: below threshold → human queue → 96% on auto-handled mail, 11% escalated

**5. Client-facing report:**
> Of 150 representative emails: 89% handled automatically at 96% accuracy; 11% routed to a human with the draft pre-filled. Median cost $0.004/email, p95 $0.02. Median latency 3.1s.

**That report is the deliverable.** It's what justifies the invoice, sets expectations, defines the support contract, and gives you the baseline you'll be measured against in month two. Write it into the SOW as the acceptance criterion — see [sales-and-delivery](../05-business/sales-and-delivery.md).

---

## Regression discipline

Run the full eval set on: every prompt change, every model version change, every tool change, and weekly on a schedule. Store results with a version tag. Chart the trend.

**Cheap version that's still worth it:** a Python script, a folder of JSON cases, and a CSV of results, run from a Makefile. You do not need an eval platform to start. You need the habit.

---

**Next:** [Stack and setup →](../03-build-stack/stack-and-setup.md)
