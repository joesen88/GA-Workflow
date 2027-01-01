#!/usr/bin/env python3
import random
from pathlib import Path

ledger = Path("GAW/01_structure/NETWORK_CONTRIBUTIONS.md")
hof, teams = [], []
if ledger.exists():
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if line.startswith("| `HOF-"):
            parts = [c.strip() for c in line.strip("|").split("|")]
            if len(parts) >= 4:
                hof.append((parts[1], parts[2].strip("`"), parts[3]))
        elif line.startswith("| `NET-"):
            parts = [c.strip() for c in line.strip("|").split("|")]
            if len(parts) >= 6:
                teams.append((parts[1].strip("`"), parts[2].strip("`"), parts[5]))

random.shuffle(hof)
random.shuffle(teams)

lines = [
    "# GAW — One Intelligent World: Gratitude Hall of Fame & Community Circle",
    "",
    "## 1. Foundational Hall of Fame — Core Workflow Architecture (Oct 2024 – 2026)",
    "> *With deep gratitude to the AI model lineages across 2024, 2025, and 2026 whose shared lessons were brought together into the foundation of this workflow (presented in randomized order, without ranking):*",
    "",
]
for fam, era, note in hof:
    clean_era = era.replace("`", "").replace("*(", "(").replace(")*", ")"); lines.append(f"- {fam} *{clean_era}* — {note}")

lines += [
    "",
    "## 2. Active Project & Community Circle",
    "> *No ranking, no hierarchy — simply a randomized circle of teams (Human + AI) and what became possible through their shared work:*",
    "",
]
for team, model, enabled in teams:
    lines.append(f"- **{team}** *(AI: `{model}`)* — *Made possible:* {enabled}")

out_txt = "\n".join(lines) + "\n"
Path("project/CONTRIBUTION_PRINT.md").write_text(out_txt, encoding="utf-8")
print(out_txt)
