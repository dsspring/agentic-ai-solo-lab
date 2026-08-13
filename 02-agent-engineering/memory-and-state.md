# Memory and State

> Models are stateless. Every form of "memory" is you re-inserting information into a context window. Once you internalize that, the design choices become obvious.

---

## The four layers of memory

| Layer | Lives for | Mechanism | Typical use |
|---|---|---|---|
| **Working** | One request | The context window | Current task, recent turns |
| **Session** | One conversation/run | Message history you persist and resend | Multi-turn chat, resumable agent runs |
| **Long-term** | Forever | Database + retrieval | User preferences, past decisions, learned facts |
| **Knowledge** | Forever, shared | Retrieval over a corpus | Company docs, product catalog, policies |

Most projects need working + one other. Building all four before you need them is a classic solo-shop time sink.

---

## Session state

Store the message list, resend the relevant part each turn. Two decisions:

**Where:** Postgres/SQLite for anything you'll query later; Redis for ephemeral speed. Store the raw messages, not a rendered string — you'll want to reprocess them.

**How much to resend:** the full history until you approach a threshold (say 60% of the window or a token budget you set), then compact.

> The Agent SDK's `ClaudeSDKClient` maintains a resumable session for you; a bare `query()` call starts fresh each time. If you need hooks or custom tools, use the client.

---

## Compaction — keep the ends, compress the middle

```
[ original task + system prompt ]   ← always keep verbatim
[ ...compressed summary of middle... ]
[ last N turns verbatim ]           ← always keep verbatim
```

**What a good compaction summary preserves:**
- Decisions made and *why*
- Facts discovered (with source)
- Things already tried that failed — otherwise the agent retries them
- Open questions / remaining steps

**What it drops:** verbose tool outputs, exploratory dead ends already summarized, pleasantries.

**Warning:** compaction is lossy and errors compound across repeated compactions. If a run needs more than 2–3 compactions, the task probably should have been decomposed into subagents with clean contexts instead.

---

## Long-term memory: the boring approach that works

Skip the vector database for v1. Most "memory" needs are structured:

```sql
CREATE TABLE agent_memory (
  id          BIGSERIAL PRIMARY KEY,
  scope       TEXT NOT NULL,        -- 'user:1234' | 'org:acme' | 'global'
  key         TEXT NOT NULL,        -- 'preferred_tone' | 'billing_contact'
  value       TEXT NOT NULL,
  source      TEXT,                 -- where this came from (audit trail)
  created_at  TIMESTAMPTZ DEFAULT now(),
  expires_at  TIMESTAMPTZ
);
CREATE INDEX ON agent_memory (scope, key);
```

Load the relevant scope into the system prompt at request time. Give the agent a `remember(key, value)` tool if it should write.

**Add vectors only when** you need genuine semantic search over unstructured text at a scale where keyword search fails. That's later than you think.

**Write policy matters more than storage.** An agent that writes every observation to memory produces a swamp within a week. Require a reason for each write, set expiries, and cap what loads per request.

---

## RAG in one page

```
ingest:  chunk → embed → store
query:   embed query → retrieve top-k → rerank → assemble context → generate
```

**The things that determine whether it works:**

| Decision | Guidance |
|---|---|
| Chunking | Split on semantic boundaries (headings, sections), not fixed character counts. Overlap ~10–15%. |
| Chunk metadata | Store source, title, section, date on every chunk. You need it for citations and filtering. |
| Hybrid search | Combine vector + BM25 keyword. Pure vector search fails badly on exact terms — product codes, names, error codes. |
| Reranking | Retrieve 20–50, rerank, pass 3–8. Biggest single quality lever after chunking. |
| Citations | Always return source with the answer. Non-negotiable for client trust. |
| The "not found" path | The system must be able to say the corpus doesn't cover it. Test this explicitly. |

**Diagnosing bad RAG** — always determine which half is broken before touching anything:
1. Manually check: was the correct chunk in the retrieved set?
2. **No** → retrieval problem: chunking, embeddings, or hybrid search.
3. **Yes** → generation problem: prompt, context ordering, or model tier.

Most teams tune the generation prompt for a week when retrieval was the problem.

### Consider skipping RAG entirely
For corpora under a few hundred pages, loading the whole thing into a cached prompt can be simpler, more accurate, and — with prompt caching — cheap. For agentic use, a `search_docs` tool the agent calls on demand often beats pre-retrieval, because the agent can reformulate its own query when the first attempt misses.

---

## Design checklist

- [ ] What's the token budget per request? What happens at the ceiling?
- [ ] Where does session state persist, and can a run resume after a crash?
- [ ] What gets written to long-term memory, by whom, and when does it expire?
- [ ] Can a user see and delete what's remembered about them? (See [security-and-trust](../06-reference/security-and-trust.md).)
- [ ] Is memory scoped per-tenant, with no cross-client leakage? **Test this deliberately.**

That last one is the mistake that ends a solo consultancy. Multi-tenant leakage is unrecoverable reputationally. Write the test first.

---

**Next:** [Evals and reliability →](evals-and-reliability.md)
