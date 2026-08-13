#!/usr/bin/env python3
"""Merge the library into one markdown file with anchor cross-links."""
import os, re

ORDER = [
    ("README.md", None),
    ("01-foundations/llm-mental-model.md", "01 — Foundations"),
    ("01-foundations/prompting-and-context.md", None),
    ("02-agent-engineering/agent-patterns.md", "02 — Agent Engineering"),
    ("02-agent-engineering/tools-and-mcp.md", None),
    ("02-agent-engineering/memory-and-state.md", None),
    ("02-agent-engineering/evals-and-reliability.md", None),
    ("03-build-stack/stack-and-setup.md", "03 — Build Stack"),
    ("03-build-stack/deploy-and-operate.md", None),
    ("03-build-stack/cost-and-latency.md", None),
    ("04-solution-playbooks/discovery-and-scoping.md", "04 — Solution Playbooks"),
    ("04-solution-playbooks/use-case-playbooks.md", None),
    ("05-business/offers-and-pricing.md", "05 — Business"),
    ("05-business/sales-and-delivery.md", None),
    ("06-reference/cheatsheet.md", "06 — Reference"),
    ("06-reference/security-and-trust.md", None),
]

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def anchor(path):
    return os.path.basename(path).replace(".md", "").lower()

def fix_links(text, src_dir):
    def repl(m):
        label, target = m.group(1), m.group(2)
        if target.startswith("http") or target.startswith("#"):
            return m.group(0)
        # strip trailing slash-only dir links
        t = target.rstrip("/")
        if t.endswith(".md"):
            return f"[{label}](#{anchor(t)})"
        return label  # bare folder link -> plain text
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', repl, text)

out = []
out.append("# Agentic AI Solo Lab — Complete Library\n")
out.append("*Single-file edition. Consolidated 2026-08-13 from a 16-file folder library.*\n")
out.append("*Facts marked **[VOLATILE]** were verified 2026-08-13 — re-verify before quoting a client.*\n")
out.append("\n---\n")

for path, section in ORDER:
    full = os.path.join(BASE, path)
    text = open(full, encoding="utf-8").read()
    src_dir = os.path.dirname(full)
    text = fix_links(text, src_dir)
    # demote all headings by one level so file titles sit under part headings
    text = re.sub(r'^(#{1,5}) ', lambda m: "#" + m.group(1) + " ", text, flags=re.M)
    if section:
        out.append(f"\n\n# {section}\n")
    if path == "README.md":
        text = text.replace("## Agentic AI Solo Lab", "## Library index and how to use this")
    out.append("\n" + text.strip() + "\n\n---\n")

combined = "\n".join(out)
os.makedirs(os.path.join(BASE, "dist"), exist_ok=True)
open(os.path.join(BASE, "dist", "COMPLETE.md"), "w", encoding="utf-8").write(combined)
print(f"merged — {len(combined.split()):,} words")
