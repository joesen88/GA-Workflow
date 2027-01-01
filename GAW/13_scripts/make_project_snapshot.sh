#!/usr/bin/env bash
set -euo pipefail
mkdir -p project/logs/audit_log/archiv
TS=$(date +"%Y%m%d_%H%M%S")
N=$(printf "%03d" $(( $(ls project/logs/audit_log/archiv/project_state_*.md 2>/dev/null | wc -l) + 1 )))
OUT="project/logs/audit_log/project_state_${N}_${TS}.md"
ARCH="project/logs/audit_log/archiv/project_state_${N}_${TS}.md"

python3 - << 'PYEOF' > "$OUT"
import glob, os
root = os.getcwd()
print(f"# Active Project State & Thread Resume Snapshot: `{os.path.basename(root)}`\n")
print("## Lead Data & Truth Hierarchy\n1. **Tier 1 (Lead Data):** Compiling code (`project/src/*.lean` / `project/src/*.lean`) + guard script.\n2. **Tier 2:** `project/4_CODE_INDEX_HANDOFF.md` & `4_CODE_INDEX_HANDOFF.md`.\n3. **Tier 3:** `project/*PROMPT_LOG.md` + latest `project/logs/bash_log/` & `project/logs/bash_log/`.\n4. **Tier 4:** `project/*ISTSTAND.md`, `*ROADMAP_20_STEPS.md`, `*ZIEL_KONTROLLE.md`, `*PROJEKTBOARD_IDEEN.md`.\n")

groups = [
    ("1. Project Control & Flight Recorder (`project/*.md`)", sorted(glob.glob("project/*.md"))),
    ("2. Active Source Code (`project/src/` & `project/src/`)", sorted(glob.glob("project/src/*.lean") + glob.glob("project/src/*.lean") + glob.glob("project/work/*"))),
    ("3. Latest 3 Change Prompts (`project/logs/bash_log/`) & Results (`project/logs/bash_log/`)", sorted(glob.glob("project/logs/bash_log/chg_*.md"))[-3:] + sorted(glob.glob("project/logs/bash_log/res_*.md"))[-3:]),
]
for title, files in groups:
    valid = [f for f in files if os.path.isfile(f) and os.path.basename(f) != "4_CODE_INDEX_HANDOFF.md"]
    if not valid:
        continue
    print(f"---\n## {title}\n")
    for f in valid:
        txt = open(f, encoding="utf-8", errors="replace").read()
        lang = "lean" if f.endswith(".lean") else "markdown"
        print(f"### File: `{f}` ({len(txt)} chars, {len(txt.splitlines())} lines)\n```{lang}\n{txt[:30000]}\n```\n")
PYEOF

head -c 235000 "$OUT" > "${OUT}.tmp" && mv "${OUT}.tmp" "$OUT"
cp -f "$OUT" "$ARCH"
python3 GAW/13_scripts/log_rotate.py project/logs/audit_log 2>/dev/null || true
echo ">>> PROJECT-STATE SNAPSHOT:  $OUT (Archiv: $ARCH) <<<"
