# Tools and MCP

> Tool design is the highest-leverage skill in agent engineering and the least discussed. A mediocre model with excellent tools beats a frontier model with sloppy ones.

---

## How tool use actually works

1. You send tool definitions (name, description, JSON schema) alongside the messages.
2. The model returns a `tool_use` block: a tool name and arguments.
3. **Your code executes it.** The model never touches your systems directly.
4. You send back a `tool_result` block. The loop continues.

Step 3 is the whole security and reliability story: every guardrail you need is enforceable in your executor. The model *requests*; your code *decides and executes*.

---

## The seven rules of tool design

### 1. Design for the agent's context window, not for your API
Your REST endpoint returns 400 fields of JSON. Your tool should return the 6 that matter. Every wasted token in a tool result is paid on every subsequent turn of the loop.

### 2. Consolidate — one good tool beats five thin wrappers
Don't expose `list_users`, `get_user`, `get_user_email`, `get_user_role`. Expose `find_users(query, fields)`. Fewer tools means fewer wrong choices and a smaller definition block.

**Heuristic:** if a human assistant would need to chain three of your tools to do one obvious thing, that chain should be one tool.

### 3. The description is a prompt — write it like one
The description is the only thing the model uses to decide. Bad descriptions cause more agent failures than bad models do.

```
Bad:  "Searches the database."

Good: "Search customer records by name, email, or company. Returns up to 20
       matches with id, name, email, plan tier, and account status. Use this
       before any account modification to get the customer id. Does NOT
       return billing history — use get_billing_history for that."
```

Say what it returns, when to use it, and what it does *not* do. The last clause prevents most misuse.

### 4. Make errors instructive
The agent reads your error message and tries again. Write errors for that reader.

```
Bad:  "Error 422: invalid input"
Good: "Invalid date format '03/04/2026'. Use ISO 8601 (YYYY-MM-DD).
       Ambiguous formats are rejected deliberately."
```
A good error turns a dead end into a successful retry. This is one of the cheapest reliability wins available.

### 5. Use enums and constrained types wherever possible
`status: "open" | "pending" | "closed"` eliminates a whole class of failure that no amount of prompting fixes. Push validity into the schema, not into the instructions.

### 6. Separate read from write, and gate the writes
Reads: freely available. Writes, sends, payments, deletions: allowlisted, rate-limited, and — for anything irreversible — human-confirmed. Design the *tool surface* so a runaway loop can't do real damage.

### 7. Make writes idempotent
Agents retry. If `create_invoice` gets called twice because the first result timed out, you want one invoice. Accept a client-supplied idempotency key.

---

## Worked example: bad tool → good tool

**Scenario:** an agent that handles refund requests.

**Bad design** — five tools, thin API wrappers, no guardrails:
```
get_order(order_id)
get_customer(customer_id)
get_payment(payment_id)
issue_refund(payment_id, amount)
send_email(to, subject, body)
```
Failure mode: the agent must chain four calls just to check eligibility, frequently refunds the wrong amount (no policy is encoded anywhere), and can email anyone at any time.

**Good design** — three tools, policy encoded in code:
```
lookup_order(order_ref)
  → Returns order summary + customer + payment + refund eligibility
    (already computed against refund policy) + max_refundable_amount.
    One call, everything needed for the decision.

issue_refund(order_ref, amount, reason, idempotency_key)
  → Validates amount <= max_refundable_amount SERVER-SIDE.
    Refunds over $200 return status "pending_approval" and notify a human.
    Rejects duplicate idempotency keys.

notify_customer(order_ref, template_id, variables)
  → Templates only. No free-text email body. Can only send to the
    email on the order.
```

What changed: eligibility logic moved from prompt into code; the money limit is enforced where the model can't argue with it; the email tool is structurally incapable of being misused. The agent got *simpler* and *safer* at the same time.

**This is the pattern to internalize: every rule you can move from the prompt into the tool layer, you should.**

---

## MCP (Model Context Protocol)

An open standard for exposing tools, resources, and prompts to any LLM client. Instead of writing a bespoke integration per app, you write one MCP server and it works with Claude Code, the Claude apps, the Agent SDK, and other MCP-compatible clients.

**When to build an MCP server:**
- The integration will be reused across multiple clients or projects
- Your client wants their team to use it in Claude Code / the Claude apps directly
- You're packaging a reusable connector as a product (a real solo revenue line)

**When to just write a plain function tool:**
- It's used by exactly one agent inside one app
- Latency matters and you don't want another hop

**When to consume an existing MCP server:** almost always, if one exists for the system you're integrating (GitHub, Slack, Drive, Postgres, Playwright). Don't rebuild connectors.

### Practical cautions
- **Tool bloat is real.** Connecting five MCP servers can dump 60+ tool definitions into every request — expensive and it degrades selection accuracy. Expose only the tools each agent needs.
- **MCP servers are a trust boundary.** A third-party server's tool descriptions and results enter your context. Treat both as untrusted input; see [security-and-trust](../06-reference/security-and-trust.md).
- **Version-pin third-party servers.** Their tool schemas change and your evals break silently.

---

## Build-vs-buy: the agent harness

> **[VOLATILE — verified 2026-08]** The **Claude Agent SDK** (Python and TypeScript, formerly the Claude Code SDK) exposes the same agent loop that powers Claude Code — tool execution, context management and compaction, permissions, hooks, subagents, sessions — as a library you drive from your own program. Install: `pip install claude-agent-sdk` (Python 3.10+) or `npm install @anthropic-ai/claude-agent-sdk`.
> Docs: https://docs.claude.com/en/docs/claude-code/overview

| Use | When |
|---|---|
| **Raw Messages API** | Single call, or a workflow where you want full control of a bespoke loop |
| **Agent SDK** | You want a real agent loop with filesystem/shell access, MCP, subagents, and sessions without writing the harness |
| **Third-party framework** | You need multi-provider portability, or the team already knows it |

For a one-person shop, the reasoning is usually: **workflows on the raw API** (total control, minimal dependencies), **agents on the Agent SDK** (the harness is genuinely a lot of work to get right, and reinventing it is unbillable time).

---

**Next:** [Memory and state →](memory-and-state.md)
