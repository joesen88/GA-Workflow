#!/usr/bin/env bash
set -o pipefail
mkdir -p project/logs/full_log
TS=$(date +"%Y%m%d_%H%M%S")
N=$(printf "%03d" $(( $(ls project/logs/full_log/full_*.md 2>/dev/null | wc -l) + 1 )))
OUT="project/logs/full_log/full_${N}_${TS}.md"
CMD="$*"

TMP="project/logs/full_log/.tmp_log_full_$$"
"$@" 2>&1 | tee "$TMP"
RC=${PIPESTATUS[0]}

{
  printf "# Full Terminal Log #%s (%s)\n\n" "$N" "$TS"
  printf -- "- **Command:** \`%s\`\n" "$CMD"
  printf -- "- **Exit Code:** \`%s\`\n\n" "$RC"
  printf "## Complete Output\n\n\`\`\`text\n"
  cat "$TMP"
  printf "\n\`\`\`\n"
} > "$OUT"

rm -f "$TMP"

python3 - << 'PYEOF'
import glob, os
files = sorted(glob.glob("project/logs/full_log/full_*.md"))
total_bytes = sum(os.path.getsize(f) for f in files)
lines = [
    "# Full-Log Volume & Storage Tracker\n",
    f"- **Total Recorded Steps:** `{len(files)}`",
    f"- **Total Size:** `{total_bytes:,}` bytes (`{total_bytes / 1024:.2f}` KB | `{total_bytes / (1024*1024):.4f}` MB)\n",
    "| Step | File | Size (Bytes) | Size (KB) |",
    "| :--- | :--- | ---: | ---: |"
]
for f in files:
    sz = os.path.getsize(f)
    bn = os.path.basename(f)
    lines.append(f"| `{bn.split('_')[1]}` | `{bn}` | {sz:,} | {sz/1024:.2f} |")
open("project/logs/full_log/SIZE_STATS.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
PYEOF

echo ">>> FULL-LOG #$N SAVED: $OUT (Cumulative stats: project/logs/full_log/SIZE_STATS.md) <<<"
exit "$RC"
