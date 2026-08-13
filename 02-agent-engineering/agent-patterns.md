# Agent Patterns

> The most valuable thing in this file is the first section, which tells you when *not* to build an agent.

---

## Workflow vs. agent — decide this first

| | Workflow | Agent |
|---|---|---|
| **Control flow** | You write it in code | The model decides at runtime |
| **Predictable?** | Yes | No |
| **Cost** | Bounded | Variable, can spike |
| **Debuggable?** | Easily | Harder — you debug a trajectory |
| **Use when** | The steps are known in advance | The steps depend on what's found along the way |

**Default to a workflow.** Most tasks clients pay for are workflows wearing an agent costume. "Read the email, classify it, extract the fields, put it in the CRM" is four steps in a known order — that's a pipeline with four LLM calls, not an agent.

Reach for a true agent loop only when you genuinely cannot enumerate the steps ahead of time: open-ended research, debugging, triage where the next action depends on what the last one found.

**Commercial reality:** workflows are cheaper to build, cheaper to run, easier to guarantee, and easier to price at a fixed fee. Agents are what you demo; workflows are what you invoice.

---

## Pattern 1 — Chained calls (prompt chaining)

Break a task into fixed sequential steps, each a separate LLM call with its own narrow prompt.

```
extract() → normalize() → classify() → draft()
```

**Why it beats one big prompt:** each step has few instructions (see property 5 in [llm-mental-model](../01-foundations/llm-mental-model.md)), each is independently testable, and you can put a validation gate between any two steps.

**Use for:** document processing, content generation with a review step, anything with a natural assembly line.

---

## Pattern 2 — Routing

One cheap classification call picks the downstream path.

```
inbound → classify(intent) → { billing_handler | tech_handler | sales_handler | human }
```

**Why it matters commercially:** routing lets you use a small/fast model for 80% of volume and reserve the expensive path for the hard 20%. It's usually the single biggest cost win in a support-style deployment.

**Always include a `human` / `unknown` route.** A router with no escape hatch will confidently misroute the weird cases, and the weird cases are the ones that damage client trust.

---

## Pattern 3 — Parallelization

Two variants:

- **Sectioning** — split independent subtasks and run them concurrently (analyze 12 documents at once). Latency win.
- **Voting** — run the same task N times and aggregate (3 calls, take majority). Accuracy win on high-stakes classification, at 3x the cost.

Use sectioning liberally. Use voting only where an error is expensive enough to justify triple cost.

---

## Pattern 4 — Evaluator–optimizer (generate → critique → revise)

```
draft = generate(task)
loop up to N times:
    critique = evaluate(draft, criteria)
    if critique.passes: break
    draft = revise(draft, critique)
```

Works well when you have **clear, articulable criteria** — code that must compile, copy that must hit a word count and mention three features, a translation that must preserve formatting.

Works poorly on pure subjective quality. Without a real criterion the critic just generates plausible objections and the loop makes the output worse. **Always cap iterations.**

---

## Pattern 5 — The autonomous agent loop

```
while not done and turns < max_turns:
    response = model(context, tools)
    if response.wants_tool:
        result = execute(response.tool_call)     # ← your code, your guardrails
        context.append(response, result)
    else:
        done = True
```

That's it. That's an agent. Every framework is this loop plus ergonomics.

**The four things that make it production-grade — all of them live in *your* code, not the model's:**

1. **`max_turns`** — non-negotiable. An agent stuck on a failing tool will loop until your budget is gone.
2. **Tool-level permissions** — read-only by default; writes and spends require an explicit allowlist or human approval.
3. **Observability** — log every turn: the tool called, args, result, tokens. You cannot debug what you can't replay.
4. **Termination criteria** — how does the agent know it's finished? "Call the `submit_result` tool when done" is far more reliable than hoping it stops talking.

---

## Pattern 6 — Orchestrator with subagents

A lead agent decomposes a task and dispatches subagents, each with its own clean context window and its own narrow toolset.

**Real benefit:** context isolation. The subagent burns 50K tokens exploring and returns a 500-token summary. The orchestrator's context stays clean. This is the main reason to use subagents — not "specialization."

**Real cost:** token usage multiplies. Subagents can't coordinate with each other. Debugging gets harder.

**Use when:** the task genuinely parallelizes and each branch is exploratory (research across many sources, auditing a large codebase). **Don't use when:** subtasks depend on each other's intermediate results.

---

## The build ladder

Climb only as far as the problem requires. Most paid work stops at rung 3.

| Rung | Build | Ship it when |
|---|---|---|
| 0 | A better prompt in a chat UI | Client's problem is "I didn't know you could ask that" |
| 1 | Single LLM call in a script/Zap | Volume is low, task is one step |
| 2 | Chained calls + validation | Multi-step but the order is fixed |
| 3 | Router + specialized workflows | Mixed inbound, varied intents |
| 4 | Agent loop with tools | Steps genuinely unknown in advance |
| 5 | Orchestrator + subagents | Parallel, exploratory, large scope |

**Sell the outcome, deliver the lowest rung that achieves it.** The client doesn't care that it's "agentic." They care that the thing happens without them.

---

## Failure modes to design against

| Failure | Symptom | Design fix |
|---|---|---|
| Infinite loop | Same tool, same args, forever | `max_turns` + detect repeated calls and inject a nudge |
| Context overflow | Errors or degradation late in a long run | Compaction; subagents; see [memory-and-state](memory-and-state.md) |
| Tool thrash | Calls 6 tools to answer a 1-tool question | Fewer, better-described tools; see [tools-and-mcp](tools-and-mcp.md) |
| Silent wrong answer | Confident, plausible, false | Validation in code; verifier step; [evals](evals-and-reliability.md) |
| Premature stop | Declares done at 60% | Explicit completion tool + checklist in the prompt |
| Cost spike | One run costs 40x the median | Per-run token budget with hard kill |

---

**Next:** [Tools and MCP →](tools-and-mcp.md)
