# Stack and Setup

> An opinionated stack for one person. The goal is **minimum surface area to maintain**, because every dependency is unpaid maintenance work forever.

---

## The default stack

| Layer | Pick | Why |
|---|---|---|
| Language | **Python** (TypeScript if the client's team is JS) | Best AI ecosystem; Anthropic SDK is first-class |
| Model provider | **Anthropic API** direct, or Bedrock/Vertex if the client requires their cloud | Fewer hops; use the cloud version when procurement demands it |
| Agent harness | **Claude Agent SDK** for agents; raw Messages API for workflows | Don't rebuild the loop; do keep control of pipelines |
| Web/API layer | **FastAPI** | Async, typed, minimal |
| Database | **Postgres** (Supabase/Neon managed) | One database for state, memory, logs, and pgvector if needed |
| Queue / async | **Postgres-backed job table** first; Redis+RQ or Celery when volume demands | Don't run a broker for 200 jobs/day |
| Frontend (when needed) | **Next.js + Tailwind + shadcn/ui**, or Streamlit for internal tools | Ship the UI, don't design a design system |
| Auth | **Clerk / Auth0 / Supabase Auth** | Never build auth |
| Hosting | **Railway / Render / Fly.io**; AWS/GCP only if the client mandates it | Solo ops budget is near zero |
| Observability | Structured logs to Postgres + **Langfuse** or equivalent for traces | You need per-run replay |
| Secrets | Provider's secret manager, `.env` locally, **never** in the repo | — |
| Your dev loop | **Claude Code** | Your force multiplier — see below |

**Everything above is replaceable except Postgres and structured logging.** Those two carry the reliability story you sell.

---

## Repo layout that scales across client projects

```
project/
├── src/
│   ├── agents/          # agent definitions, one file per agent
│   ├── tools/           # tool implementations + schemas
│   ├── prompts/         # .md or .txt, versioned, NEVER inline strings
│   ├── pipelines/       # deterministic workflow steps
│   ├── db/              # models, migrations
│   └── api/             # FastAPI routes
├── evals/
│   ├── cases/           # JSON test cases
│   ├── graders/         # code + judge graders
│   └── run_evals.py
├── scripts/             # one-off ops, backfills
├── CLAUDE.md            # project context for Claude Code
└── Makefile             # make dev / make evals / make deploy
```

**`prompts/` as real files** is the single highest-value convention here: diffable, reviewable, versionable, and greppable.

---

## Working with Claude Code (your leverage)

As a one-person company, your throughput is the constraint on everything. Claude Code is the tool that moves it most.

> **[VOLATILE — verified 2026-08]** Claude Code runs in the terminal, the desktop app, and IDE extensions (VS Code, JetBrains), and connects to MCP servers.
> Docs: https://docs.claude.com/en/docs/claude-code/overview

**Practices that compound:**

- **Write a `CLAUDE.md`** in every repo: architecture, conventions, how to run tests, what not to touch, domain vocabulary. This file is loaded automatically and is the difference between a useful collaborator and a confused one.
- **Plan before code** on anything non-trivial. Ask for the approach first, correct it, then have it implement. Correcting a plan costs one message; correcting 600 lines costs an hour.
- **Give it a feedback loop.** Tests, a linter, a type checker, a running server it can curl. An agent that can verify its own work is dramatically more useful than one that can't — this is the same principle as [tool design](../02-agent-engineering/tools-and-mcp.md).
- **Small, reviewable commits.** Don't let it produce a 2,000-line change you can't audit. You still own the code.
- **Use it on the unglamorous work too**: migrations, test fixtures, client-facing docs, eval case generation, the SOW draft.

**Reusable skills and templates.** Anything you do on the third client project should become a template in a private repo: eval harness, logging schema, tool boilerplate, deployment config, SOW and report templates. Your margin as a solo shop comes almost entirely from reuse.

---

## Cost of running the business (order of magnitude)

| Item | Monthly |
|---|---|
| Claude subscription (Pro/Max) for your own dev work | $20–$200 |
| API usage for dev + evals | $20–$200 |
| Hosting (a few small services) | $20–$100 |
| Postgres (managed) | $0–$50 |
| Domain, email, accounting software | $30–$80 |
| **Baseline** | **~$100–$600/mo** |

Client production API usage should be **billed through to the client** or explicitly priced into the retainer — never absorbed. See [offers-and-pricing](../05-business/offers-and-pricing.md).

---

## Setup checklist for a new client project

- [ ] Separate API key / workspace per client (cost attribution + blast radius)
- [ ] Spend limit set on the key
- [ ] Repo from your template, `CLAUDE.md` written
- [ ] Postgres provisioned, migrations in version control
- [ ] Structured logging writing every run before any feature work
- [ ] Eval harness runnable via `make evals` on day one
- [ ] Staging environment separate from production
- [ ] Model IDs pinned in config, not hardcoded across files
- [ ] Secrets in the platform's secret manager
- [ ] A written rollback plan (usually: revert the pinned prompt/model version)

---

**Next:** [Deploy and operate →](deploy-and-operate.md)
