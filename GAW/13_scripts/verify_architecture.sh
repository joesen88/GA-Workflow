#!/usr/bin/env bash
set -euo pipefail

echo "1. Prüfe reine Ganzzahllogik (0 sorry, 0 axiom, 0 Float, 0 ℝ)..."
if grep -rnE '^[[:space:]]*[^-[:space:]].*(\b(sorry|axiom|Float)\b|ℝ)' project/src/ lakefile.toml; then
  echo "FEHLER: Verbotenes Schlüsselwort gefunden!"
  exit 1
fi

echo "2. Prüfe auf doppelte Definitionen (Single Source of Truth)..."
dups=$(grep -rnE '^(def|structure|inductive|theorem)\s+[A-Za-z0-9_]+' project/src/ | sed -E 's/^[^:]+:[0-9]+:(def|structure|inductive|theorem)\s+([A-Za-z0-9_]+).*/\2/' | sort | uniq -d)
if [ -n "$dups" ]; then
  echo "FEHLER: Doppelte Definition(en) gefunden:"
  echo "$dups"
  exit 1
fi

echo "3. Prüfe strikt serielle Import-Kette (maximal 1 Import pro Säule)..."
for f in project/src/V*.lean; do
  cnt=$(grep -c '^import ' "$f" || true)
  if [ "$cnt" -gt 1 ]; then
    echo "FEHLER: $f hat $cnt Imports (erlaubt ist maximal 1 serieller Vorgänger-Import)!"
    exit 1
  fi
done

echo "3b. Prüfe auf offene README-Staging-Anhänge..."
if grep -qE '^--- (NEU-ENTWURF \(STAGING\)|NEW DRAFT \(STAGING\)) ---' project/*ISTSTAND.md; then
  echo "FEHLER: Offener Staging-Anhang in project/*ISTSTAND.md gefunden!"
  exit 1
fi

echo "4. Starte Lean-4-Build..."
lake build
echo "5. Aktualisiere lebendes Funktions- & Kausalketten-Register (FUNCTION_REGISTRY.md)..."
python3 GAW/13_scripts/update_registry.py
python3 GAW/13_scripts/make_handoff.py
python3 -c 'from pathlib import Path; r=Path("project/FUNCTION_REGISTRY.md").read_text(); h=Path("project/HANDOFF_PROMPT.md").read_text(); Path("project/4_CODE_INDEX_HANDOFF.md").write_text(r.rstrip()+"\n\n---\n\n"+h.lstrip()); Path("project/FUNCTION_REGISTRY.md").unlink(); Path("project/HANDOFF_PROMPT.md").unlink()'
echo "ALLES GRÜN: 0 sorry, 0 axiom, 0 Float, 0 ℝ, 0 Duplikate, strikt serielle Kette!"
