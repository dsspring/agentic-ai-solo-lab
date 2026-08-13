# Cheatsheet

> Fast lookup while building. Everything marked **[VOLATILE]** was verified 2026-08-13 — re-check before quoting a client.

---

## Models and pricing **[VOLATILE]**

| Model | ID | $/M in | $/M out | Use for |
|---|---|---|---|---|
| Haiku 4.5 | `claude-haiku-4-5-20251001` | $1 | $5 | Classification, extraction, routing |
| Sonnet 5 | `claude-sonnet-5` | $3 | $15 | Default for agents and workflows |
| Opus 5 | `claude-opus-5` | $5 | $25 | Hard reasoning, architecture |
| Fable 5 | `claude-fable-5` | $10 | $50 | Frontier tier, hardest tasks |

- Sonnet 5 has introductory pricing of $2/$10 through **Aug 31, 2026**, then reverts to $3/$15.
- **Cache hit** ≈ 0.1x base input · **5-min cache write** ≈ 1.25x · **1-hour cache write** ≈ 2x
- **Batch API:** flat 50% off input and output, ~24h turnaround, stacks with caching
- Thinking tokens bill at the **output** rate
- Verify: https://claude.com/pricing · https://docs.claude.com

**Quick cost math:** `$ = (in_tokens/1M × in_rate) + (out_tokens/1M × out_rate)`. ~750 words ≈ 1,000 tokens.

---

## Model choice in one line each

- Needs to **sort things into buckets** → Haiku
- Needs to **do a job with tools** → Sonnet
- Needs to **figure out what the job even is** → Opus / Fable

---

## Install and start

```bash
# Python SDK
pip install anthropic

# Agent SDK (agent loop, tools, subagents, MCP) — Python 3.10+
pip install claude-agent-sdk
npm install @anthropic-ai/claude-agent-sdk

export ANTHROPIC_API_KEY=sk-...
# Third-party providers:
# CLAUDE_CODE_USE_BEDROCK=1 | CLAUDE_CODE_USE_VERTEX=1 | CLAUDE_CODE_USE_FOUNDRY=1
```

---

## Snippets

**Basic call with a cached system prefix**
```python
from anthropic import Anthropic
client = Anthropic()

resp = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    system=[{
        "type": "text",
        "text": SYSTEM_PROMPT,                      # stable → cacheable
        "cache_control": {"type": "ephemeral"},
    }],
    messages=[{"role": "user", "content": user_input}],
)
print(resp.content[0].text)
print(resp.usage)   # log this on every call
```

**Force JSON with a prefill**
```python
messages=[
    {"role": "user", "content": prompt},
    {"role": "assistant", "content": "{"},          # prefill kills the preamble
]
raw = "{" + resp.content[0].text
data = json.loads(raw)
```

**Tool definition shape**
```python
tools=[{
    "name": "lookup_order",
    "description": (
        "Look up an order by reference. Returns order summary, customer, "
        "payment status, refund eligibility, and max_refundable_amount. "
        "Use before any refund action. Does NOT return shipping history."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "order_ref": {"type": "string", "description": "e.g. 'A-4421'"},
        },
        "required": ["order_ref"],
    },
}]
```

**Agent loop skeleton**
```python
MAX_TURNS = 12
for turn in range(MAX_TURNS):
    resp = client.messages.create(model=MODEL, max_tokens=2048,
                                  tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break
    results = [
        {"type": "tool_result", "tool_use_id": b.id, "content": execute(b.name, b.input)}
        for b in resp.content if b.type == "tool_use"
    ]
    messages.append({"role": "user", "content": results})
else:
    escalate_to_human(messages)          # hit the turn cap = do not silently stop
```

**Validate-and-retry**
```python
for attempt in range(3):
    out = call_model(prompt)
    try:
        return Schema.model_validate_json(out)
    except ValidationError as e:
        prompt = f"{prompt}\n\nPrevious attempt failed validation:\n{e}\nReturn corrected JSON only."
raise ValueError("validation failed after 3 attempts")
```

---

## Prompt structure template

```
[system]  role · rules · output contract · tool policy     ← cacheable
[system]  reference material, few-shot examples            ← cacheable
[user]    <context>...</context>
          <task>the specific instruction, LAST</task>
```

---

## Debug order (highest hit rate first)

1. Log and read the **rendered** prompt
2. Move the ignored instruction to the end
3. Remove the conflicting instruction
4. Confirm the needed data is actually in context
5. Write the ideal output by hand — can you?
6. Add an example, or move up a tier

---

## Pre-launch checklist

- [ ] `max_turns` and per-run cost cap enforced
- [ ] Model IDs pinned in config
- [ ] Eval suite green; baseline stored
- [ ] Every run logged with tokens, cost, latency, outcome
- [ ] Escalation path built and tested
- [ ] **Kill switch** built and tested
- [ ] Rollback = config revert
- [ ] Multi-tenant isolation deliberately tested
- [ ] Prompt-injection cases in the eval set
- [ ] Spend limit on the API key
- [ ] Runbook + README written
- [ ] Two weeks of shadow mode complete

---

## Numbers to have memorized

| | |
|---|---|
| Output token cost vs input | ~5x |
| Cache hit discount | ~90% |
| Batch discount | 50% |
| Agent cost growth | ~turns² |
| Eval set minimum viable | 30 cases; 100–200 for real signal |
| Deposit before starting work | 50% |
| Target effective hourly floor | $150–300 |
| Value capture of stated annual benefit | 10–25% |
| Max concurrent builds, solo | 2 |
| Personal runway floor | 6 months |

---

## Key links

- API docs — https://docs.claude.com/en/api/overview
- Claude Code docs — https://docs.claude.com/en/docs/claude-code/overview
- Pricing — https://docs.claude.com/en/docs/about-claude/pricing
- Product news — https://www.anthropic.com/news
