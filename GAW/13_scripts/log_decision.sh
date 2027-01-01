#!/usr/bin/env bash
set -euo pipefail
if [ $# -lt 3 ]; then
  echo "Nutzung: ./GAW/13_scripts/log_decision.sh <Fehler-Nr z.B. 003> \"<Loesung>\" \"<Begruendung>\""
  exit 1
fi
ERR_NR=$(printf "%03d" "$((10#$1))")
SOL="$2"
WHY="$3"
mkdir -p project/logs/decision_log/archiv
TS=$(date +"%Y%m%d_%H%M%S")
OUT="project/logs/decision_log/dec_${ERR_NR}_${TS}.md"

{
  echo "# Festlegung / Decision Record #${ERR_NR} ($TS)"
  echo "- **Bezug auf Fehler / Befund:** \`project/error_log/err_${ERR_NR}_*.log\`"
  echo "- **Beschlossene Lösung:** $SOL"
  echo "- **Begründung (Warum):** $WHY"
} > "$OUT"

python3 GAW/13_scripts/log_rotate.py project/logs/decision_log 2>/dev/null || true
echo ">>> FESTLEGUNG GESPEICHERT: $OUT (verknuepft mit err_${ERR_NR}) <<<"
