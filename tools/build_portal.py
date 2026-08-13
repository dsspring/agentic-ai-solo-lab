#!/usr/bin/env python3
"""Build the single-file HTML portal from the library markdown."""
import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SECTIONS = [
    ("01", "Foundations", "What am I working with", [
        ("01-foundations/llm-mental-model.md", "LLM mental model"),
        ("01-foundations/prompting-and-context.md", "Prompting & context"),
    ]),
    ("02", "Agent engineering", "How to build one that works", [
        ("02-agent-engineering/agent-patterns.md", "Agent patterns"),
        ("02-agent-engineering/tools-and-mcp.md", "Tools & MCP"),
        ("02-agent-engineering/memory-and-state.md", "Memory & state"),
        ("02-agent-engineering/evals-and-reliability.md", "Evals & reliability"),
    ]),
    ("03", "Build stack", "What to build it with", [
        ("03-build-stack/stack-and-setup.md", "Stack & setup"),
        ("03-build-stack/deploy-and-operate.md", "Deploy & operate"),
        ("03-build-stack/cost-and-latency.md", "Cost & latency"),
    ]),
    ("04", "Solution playbooks", "What to sell", [
        ("04-solution-playbooks/discovery-and-scoping.md", "Discovery & scoping"),
        ("04-solution-playbooks/use-case-playbooks.md", "Use case playbooks"),
    ]),
    ("05", "Business", "How to get paid", [
        ("05-business/offers-and-pricing.md", "Offers & pricing"),
        ("05-business/sales-and-delivery.md", "Sales & delivery"),
    ]),
    ("06", "Reference", "Fast lookup", [
        ("06-reference/cheatsheet.md", "Cheatsheet"),
        ("06-reference/security-and-trust.md", "Security & trust"),
    ]),
]

def doc_id(path):
    return os.path.basename(path).replace(".md", "")

docs = {}
index = []

# index page
readme = open(os.path.join(BASE, "README.md"), encoding="utf-8").read()
docs["index"] = readme
index.append({"id": "index", "num": "00", "section": "Start here",
              "title": "Library index", "sub": "Orientation & 90-day path"})

for num, sect, sub, files in SECTIONS:
    for path, title in files:
        did = doc_id(path)
        docs[did] = open(os.path.join(BASE, path), encoding="utf-8").read()
        index.append({"id": did, "num": num, "section": sect,
                      "title": title, "sub": sub})

# rewrite relative .md links into portal routes
name_to_id = {os.path.basename(k) + ".md": k for k in docs}
name_to_id["README.md"] = "index"

def fix(text):
    def repl(m):
        label, target = m.group(1), m.group(2)
        if target.startswith("http") or target.startswith("#"):
            return m.group(0)
        base = os.path.basename(target.rstrip("/"))
        if base in name_to_id:
            return f"[{label}](#/{name_to_id[base]})"
        return label
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, text)

docs = {k: fix(v) for k, v in docs.items()}

payload = json.dumps({"docs": docs, "index": index}, ensure_ascii=False)

html = open(os.path.join(BASE, "tools", "portal_template.html"), encoding="utf-8").read().replace("__PAYLOAD__", payload)
os.makedirs(os.path.join(BASE, "site"), exist_ok=True)
open(os.path.join(BASE, "site", "index.html"), "w", encoding="utf-8").write(html)
print(f"portal built — {len(docs)} documents, {len(html)//1024} KB")
