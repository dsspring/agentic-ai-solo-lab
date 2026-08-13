# Agentic AI Solo Lab

**An operating library for running a one-person agentic-AI engineering company.**

Sixteen documents covering the full path from "what is this technology actually good at" to "how do I price a build and get paid for it." Every page is filtered against one question: *does this help me ship a paid solution?*

No model theory. No benchmark trivia. No framework tourism.

---

## Quick start

```bash
git clone https://github.com/dsspring/agentic-ai-solo-lab.git
cd agentic-ai-solo-lab
make portal          # builds site/index.html — the browsable portal
open site/index.html
```

Or just read the markdown. Every document stands alone and cross-links to the others.

---

## What's in here

| Section | Answers | Documents |
|---|---|---|
| [01 Foundations](01-foundations/) | What am I actually working with? | 2 |
| [02 Agent engineering](02-agent-engineering/) | How do I build one that works? | 4 |
| [03 Build stack](03-build-stack/) | What do I build it with, and how do I run it? | 3 |
| [04 Solution playbooks](04-solution-playbooks/) | What do I sell, and how do I scope it? | 2 |
| [05 Business](05-business/) | How do I get paid and stay solvent? | 2 |
| [06 Reference](06-reference/) | Fast lookup while building | 2 |

### Full index

**01 — Foundations**
- [LLM mental model](01-foundations/llm-mental-model.md) — the six properties that explain every failure you'll hit
- [Prompting and context](01-foundations/prompting-and-context.md) — context engineering, not prompt tricks

**02 — Agent engineering**
- [Agent patterns](02-agent-engineering/agent-patterns.md) — workflows vs. agents, and the build ladder
- [Tools and MCP](02-agent-engineering/tools-and-mcp.md) — tool design is the real skill
- [Memory and state](02-agent-engineering/memory-and-state.md) — sessions, compaction, retrieval
- [Evals and reliability](02-agent-engineering/evals-and-reliability.md) — what separates a demo from a product

**03 — Build stack**
- [Stack and setup](03-build-stack/stack-and-setup.md) — the opinionated one-person stack
- [Deploy and operate](03-build-stack/deploy-and-operate.md) — shipping and running it without a team
- [Cost and latency](03-build-stack/cost-and-latency.md) — unit economics of an agent

**04 — Solution playbooks**
- [Discovery and scoping](04-solution-playbooks/discovery-and-scoping.md) — finding the problem worth automating
- [Use case playbooks](04-solution-playbooks/use-case-playbooks.md) — eight repeatable, sellable builds

**05 — Business**
- [Offers and pricing](05-business/offers-and-pricing.md) — productized services, value pricing
- [Sales and delivery](05-business/sales-and-delivery.md) — pipeline, contracts, handover, support

**06 — Reference**
- [Cheatsheet](06-reference/cheatsheet.md) — models, prices, snippets, checklists
- [Security and trust](06-reference/security-and-trust.md) — what clients ask before signing

---

## The 90-day path

Starting cold:

1. **Weeks 1–2** — Read 01 and 02. Build one throwaway agent end to end. Break it deliberately.
2. **Weeks 3–4** — Read 03. Deploy it somewhere real. Add logging and an eval set.
3. **Weeks 5–8** — Read 04. Pick *one* use case. Build it as a productized offer with fixed scope.
4. **Weeks 9–12** — Read 05. Sell it three times. Reuse 70% of the code.

The bottleneck is almost never model capability. It's scoping, reliability, and distribution — in that order.

---

## Two opinions this library is built on

**Most paid work is a workflow wearing an agent costume.** Agents are what you demo; workflows are what you invoice. `02-agent-engineering/agent-patterns.md` has the build ladder — climb only as far as the problem requires.

**Evals are the product.** Anyone can demo an agent. Being able to say *"96% accurate on 200 real cases, here's the report, here's what happens to the other 4%"* is the entire difference between a hobbyist and a vendor. It's also what lets you price with confidence.

---

## Build targets

```bash
make portal     # single-file HTML portal → site/index.html
make single     # all 16 docs merged → dist/COMPLETE.md
make check      # verify every internal link resolves
make clean
```

### The portal

`make portal` produces one self-contained HTML file with sidebar navigation, full-text search across all documents (⌘K), read-progress tracking, and working cross-links. No CDN, no build chain, no internet required at runtime — the markdown renderer is embedded.

Regenerate it after editing any document. The GitHub Actions workflow in `.github/workflows/pages.yml` does this automatically on push to `main` and publishes to GitHub Pages, so the portal is always current at your Pages URL.

### The single-file edition

`make single` merges everything into one markdown file with cross-links rewritten as anchors. This is the format to upload to a Claude Project's knowledge base — one file, whole library, stays under file-count limits.

---

## Volatile facts

Model IDs, token prices, and SDK APIs move. Anything time-sensitive is tagged **`[VOLATILE]`** with a verification date, and the portal shows a staleness meter counting days since that date.

**Last verified: 2026-08-13.** Re-check before quoting a client:

- https://claude.com/pricing
- https://docs.claude.com

Everything untagged — patterns, tool design, eval methodology, pricing strategy, scoping — is durable and won't need revision on the same cycle.

---

## Repo layout

```
.
├── 01-foundations/ … 06-reference/   # the library, one folder per section
├── tools/
│   ├── build_portal.py               # markdown → single-file HTML portal
│   ├── portal_template.html          # portal shell: layout, styles, renderer
│   ├── merge.py                      # markdown → single merged file
│   └── check_links.py                # internal link validator
├── .github/workflows/pages.yml       # auto-build and publish the portal
├── PROJECT-INSTRUCTIONS.md           # custom instructions for a Claude Project
└── Makefile
```

`PROJECT-INSTRUCTIONS.md` isn't part of the library — it's the text to paste into a Claude Project's custom-instructions field so the library becomes operating behavior rather than documents to look up.

---

## Contributing to your own copy

This is a personal operating library, so the useful discipline is:

- **Every client project adds something.** A new failure mode, a pricing datapoint, an objection you didn't have an answer for.
- **Date what decays.** Tag it `[VOLATILE]` and update the date in the README.
- **Keep it filtered.** If a page doesn't help ship a paid solution, it doesn't belong.

---

## License

No license granted. All rights reserved — this contains commercial pricing strategy and delivery practice.

**Keep this repository private.**
