#!/usr/bin/env bash
set -euo pipefail
mkdir -p project/logs/audit_log/archiv
TS=$(date +"%Y%m%d_%H%M%S")
N=$(printf "%03d" $(( $(ls project/logs/audit_log/archiv/gaw_blueprint_*.md 2>/dev/null | wc -l) + 1 )))
OUT="project/logs/audit_log/gaw_blueprint_${N}_${TS}.md"
ARCH="project/logs/audit_log/archiv/gaw_blueprint_${N}_${TS}.md"

python3 - << 'PYEOF' > "$OUT"
import glob, os
print("# GAW Framework & Structure Snapshot (General System Only — No Project Data)\n")
print("Use this file to inspect, refine, or share the universal GAW methodology (`GAW/01_structure/`).\n")

groups = [
    ("1. Quick-Start Guide (`README.md`)", ["README.md"]),
    ("2. Core GAW Definitions (`GAW/01_structure/*.md`)", sorted(glob.glob("GAW/01_structure/*.md"))),
    ("3. GAW Automation Scripts (`GAW/13_scripts/*`)", sorted(glob.glob("GAW/13_scripts/*"))),
    ("4. Example Templates (`GAW/69_file_templates/*.md`)", sorted(glob.glob("GAW/69_file_templates/*.md"))),
]
for title, files in groups:
    valid = [f for f in files if os.path.isfile(f)]
    if not valid:
        continue
    print(f"---\n## {title}\n")
    for f in valid:
        txt = open(f, encoding="utf-8", errors="replace").read()
        print(f"### File: `{f}` ({len(txt)} chars)\n```\n{txt[:25000]}\n```\n")
PYEOF

head -c 235000 "$OUT" > "${OUT}.tmp" && mv "${OUT}.tmp" "$OUT"
cp -f "$OUT" "$ARCH"
python3 GAW/13_scripts/log_rotate.py project/logs/audit_log 2>/dev/null || true
echo ">>> GAW-BLUEPRINT SNAPSHOT:  $OUT (Archiv: $ARCH) <<<"
