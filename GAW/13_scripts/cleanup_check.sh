#!/usr/bin/env bash
set -euo pipefail
QDIR="project/logs/trash_quarantine"
mkdir -p "$QDIR"
LOG="$QDIR/QUARANTINE_LOG.md"
[ -f "$LOG" ] || printf "# Quarantine & Obsolete File Log\n\n" > "$LOG"

if [ $# -eq 0 ]; then
  echo "=== AKTUELLER QUARANTAENE-INHALT ($QDIR) ==="
  ls -la "$QDIR"
  exit 0
fi

TS=$(date +"%Y-%m-%d %H:%M:%S")
for F in "$@"; do
  if [ -e "$F" ]; then
    BN=$(basename "$F")
    mv "$F" "$QDIR/${BN}"
    echo "- [$TS] Moved \`$F\` -> \`$QDIR/$BN\`" >> "$LOG"
    echo ">>> QUARANTAENE: $F -> $QDIR/$BN <<<"
  fi
done
