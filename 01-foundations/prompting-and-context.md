# Prompting and Context Engineering

> "Prompt engineering" is a 2023 word. The real job is **context engineering**: deciding what tokens are in the window at the moment the model has to act.

---

## The anatomy of a production prompt

Order matters. Put stable content first (it caches better) and the actual task last (recency helps adherence).

```
1. System prompt      → role, rules, output contract, tool policy   [stable, cacheable]
2. Reference material → docs, schemas, examples                     [semi-stable, cacheable]
3. Conversation state → prior turns, tool results                   [growing]
4. The task           → the specific thing to do right now          [last]
```

**Why last:** instructions placed immediately before generation are followed most reliably. If you have a rule the model keeps ignoring, move it closer to the end.

---

## The seven techniques that actually move the needle

### 1. Be specific about the output contract
Vague: "Summarize this ticket."
Specific: "Summarize this ticket in 2 sentences: sentence 1 states the customer's problem, sentence 2 states what action is required and by whom. No greeting, no sign-off."

Specificity is not verbosity. It's removing degrees of freedom.

### 2. Give examples (few-shot), especially for format
Two or three examples beat two paragraphs of description of a format. Choose examples that cover the *edge* of the distribution, not the center — the ambiguous case, the empty case, the multi-item case.

### 3. Use XML tags to delimit sections
Claude is notably reliable at respecting XML structure. It removes ambiguity about where the document ends and the instructions begin — which is also your first defense against [prompt injection](../06-reference/security-and-trust.md).

```xml
<policy_document>
{{untrusted_content}}
</policy_document>

<task>
Answer using only the policy document above. If the answer isn't in it, say so.
</task>
```

### 4. Give it a role only when the role carries information
"You are an expert lawyer" adds little. "You are reviewing contracts for a 12-person SaaS company that cannot afford outside counsel; flag only clauses that create uncapped liability" adds a lot. The second one constrains the output distribution; the first is decoration.

### 5. Let it think before it answers
For any multi-step judgment, either enable extended thinking or ask for reasoning in a scratchpad before the answer. Quality gain is real and reliably reproduces.

```xml
<thinking>Work through the analysis here.</thinking>
<answer>The final answer only.</answer>
```
Then parse and return only `<answer>`. Note: thinking tokens bill at the output rate — see [cost-and-latency](../03-build-stack/cost-and-latency.md).

### 6. Prefill the assistant turn to force a format
Starting the assistant's response for it removes preamble entirely. Put `{` as the prefill and the model continues into JSON without saying "Here's the JSON you requested."

### 7. Positive instructions beat negative ones
"Respond in plain prose" works better than "don't use bullet points." Telling the model what *to* do gives it a target; telling it what not to do gives it a large space of alternatives, some of them worse.

---

## Context engineering: the real discipline

Once you're building agents, the prompt stops being a document you write and becomes a **pipeline you assemble at runtime**. The questions change:

| Question | Why it matters |
|---|---|
| What's the *minimum* context for this decision? | More context ≠ better; attention is finite |
| What's stable enough to cache? | Cached reads cost ~10% of base input rate |
| What gets dropped when history grows? | Unmanaged growth = cost blowup + quality decay |
| What's model-generated vs. user-supplied vs. fetched? | Trust boundaries; see security note |
| Can this go in a tool result instead of the prompt? | Just-in-time retrieval beats preloading |

### Just-in-time > preloading
Don't stuff all 400 company policies into the system prompt. Give the agent a `search_policies` tool. It retrieves the 2 it needs. Cheaper, more accurate, and it scales past the context window.

### Compaction
When history approaches your budget ceiling, summarize the middle and keep the ends: the original task at the top, recent turns at the bottom, a compressed summary between. See [memory-and-state](../02-agent-engineering/memory-and-state.md).

---

## Prompt caching — the single biggest cost lever

Mark the stable prefix of your prompt as cacheable. Subsequent calls that share that prefix read it at a fraction of the base input rate.

> **[VOLATILE — verified 2026-08]** A 5-minute cache write costs ~1.25x base input, a 1-hour write ~2x, and a cache *hit* ~0.1x. Batch API adds a flat 50% discount and stacks with caching.
> Source: https://docs.claude.com/en/docs/about-claude/pricing

**Design implication:** structure prompts so the expensive, unchanging part (system prompt, tool definitions, reference docs, few-shot examples) sits at the front and never changes between calls. If you interpolate a timestamp or a user ID into your system prompt, you've just broken your own cache.

---

## Debugging a prompt that misbehaves

Work down this list in order — it's ordered by hit rate.

1. **Read the actual rendered prompt.** Log it. Most "model" bugs are template bugs — a variable that rendered empty, a doc that got truncated.
2. **Is the instruction buried?** Move it to the end.
3. **Is it competing with another instruction?** Remove the conflict rather than adding emphasis.
4. **Is the needed information even in context?** No prompt fixes missing data.
5. **Is the task underspecified?** Write the exact output you want by hand. If you can't, neither can the model.
6. **Only then:** add an example, or move up a model tier.

**Anti-pattern:** responding to a failure by appending "IMPORTANT: ALWAYS DO X" to a prompt that already has nine other IMPORTANTs. Each addition dilutes the rest. When a prompt reaches that state, decompose the task instead.

---

## Version your prompts like code

Prompts are production logic. Keep them in the repo (not pasted in a dashboard), give each a version, and tie eval results to the version. When output quality changes, you need to know whether the prompt moved, the model moved, or the input distribution moved.

---

**Next:** [Agent patterns →](../02-agent-engineering/agent-patterns.md)
