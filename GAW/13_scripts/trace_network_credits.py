#!/usr/bin/env python3
import glob, re, sys
from pathlib import Path

team_filter = sys.argv[1].lower() if len(sys.argv) > 1 else ""
ledger = Path("GAW/01_structure/NETWORK_CONTRIBUTIONS.md")
entries = []
if ledger.exists():
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if line.startswith("| `NET-"):
            parts = [c.strip() for c in line.strip("|").split("|")]
            if len(parts) >= 5:
                entries.append({"id": parts[0].strip("`"), "team": parts[1].strip("`"), "type": parts[2].strip("`"), "tags": parts[3], "desc": parts[4]})

corpus = "\n".join(
    Path(p).read_text(encoding="utf-8", errors="replace")
    for pat in ["project/src/*.lean", "project/*.md", "GAW/01_structure/*.md", "GAW/13_scripts/*"]
    for p in glob.glob(pat) if Path(p).is_file()
)

matched = []
for e in entries:
    if team_filter and team_filter not in e["team"].lower() and team_filter not in e["tags"].lower():
        continue
    tag_tokens = [t.strip("` ") for t in e["tags"].split(",")]
    hits = [t for t in tag_tokens if t and t in corpus]
    matched.append((e, hits))

out = ["# Network Credits & Passive Contribution Report (`GAW — One Intelligent World`)\n",
       "> **Purpose:** Makes both direct sources and **passive network contributors** visible for papers, audits, and derivative works.\n",
       "| Contribution ID | Team Name | Category | Matched Active Patterns | Contribution |",
       "| :--- | :--- | :--- | :--- | :--- |"]
for e, hits in matched:
    h_str = ", ".join(f"`{h}`" for h in hits) if hits else "*(Framework Baseline)*"
    out.append(f"| `{e['id']}` | **{e['team']}** | `{e['type']}` | {h_str} | {e['desc']} |")

Path("project/NETWORK_CREDITS_REPORT.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f">>> NETWORK CREDITS REPORT ERSTELLT: project/NETWORK_CREDITS_REPORT.md ({len(matched)} Teams erfasst) <<<")
