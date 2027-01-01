#!/usr/bin/env bash
set -euo pipefail
mkdir -p {project/logs/audit_log,project/logs/change_log}/archiv
TS=$(date +"%Y%m%d_%H%M%S")
N=$(printf "%03d" $(( $(ls project/logs/audit_log/audit_*.md project/logs/audit_log/archiv/audit_*.md 2>/dev/null | wc -l) + 1 )))
AUDIT_OUT="project/logs/audit_log/audit_${N}_${TS}.md"
CHANGE_OUT="project/logs/change_log/change_${N}_${TS}.md"

{
  echo "# GAW Change-Log Snapshot #$N ($TS)"
  echo "## Letzte Einträge im Flugschreiber (PROMPT_LOG)"
  for lp in project/*PROMPT_LOG.md; do
    [ -f "$lp" ] && echo "### $lp" && tail -n 15 "$lp"
  done
  echo "## Geänderte Dateien (Top 5 nach Zeitstempel)"
  ls -lt project/src/*.lean project/*.md GAW/01_structure/*.md *.md GAW/13_scripts/* 2>/dev/null | head -n 8
} > "$CHANGE_OUT"

python3 - << 'PYEOF' > "$AUDIT_OUT"
import glob, os
print("# GAW 5-Schritte-Audit-Bundle (Automatisch erzeugt)\n")
for lp in sorted(glob.glob("project/*PROMPT_LOG.md")):
    lines = open(lp, encoding="utf-8").read().splitlines()
    print(f"## 1. Flugschreiber `{lp}` (letzte 12 Einträge)\n" + "\n".join(lines[-12:]) + "\n")
print("## 2. Zuletzt geänderte Projektdateien (Top 5)\n")
cands = [(os.path.getmtime(f), f) for pat in ["project/src/*.lean", "project/*.md", "GAW/01_structure/*.md", "*.md", "GAW/13_scripts/*"] for f in glob.glob(pat) if os.path.isfile(f) and f not in ("project/4_CODE_INDEX_HANDOFF.md", "project/4_CODE_INDEX_HANDOFF.md")]
cands.sort(reverse=True)
for _, f in cands[:5]:
    txt = open(f, encoding="utf-8", errors="replace").read()
    print(f"---\n### Datei: `{f}` ({len(txt)} Zeichen)\n```\n{txt[:35000]}\n```\n")
for ctrl in sorted(glob.glob("project/*ROADMAP*.md") + glob.glob("project/*ZIEL_KONTROLLE*.md")):
    txt = open(ctrl, encoding="utf-8").read()
    print(f"---\n### Steuerungs-Dokument: `{ctrl}`\n```markdown\n{txt[:35000]}\n```\n")
PYEOF

head -c 220000 "$AUDIT_OUT" > "${AUDIT_OUT}.tmp" && mv "${AUDIT_OUT}.tmp" "$AUDIT_OUT"
rm -rf logs
python3 GAW/13_scripts/log_rotate.py project/logs/audit_log project/logs/change_log
echo ">>> CHANGE-LOG:   $CHANGE_OUT"
echo ">>> AUDIT-BUNDLE: $AUDIT_OUT (einfach in den Chat ziehen!) <<<"
