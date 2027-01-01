#!/usr/bin/env bash
set -euo pipefail

echo "1. Prüfe auf vergessene *.draft-Sicherheitskopien..."
drafts=$(find project/ \( -name "*.draft" -o -name "*_drf.*" \) 2>/dev/null || true)
if [ -n "$drafts" ]; then
  echo "FEHLER: Offene .draft-Datei(en) gefunden:"
  echo "$drafts"
  exit 1
fi

echo "2. Prüfe auf offene ISTSTAND-Staging-Anhänge..."
if grep -qE '^--- (NEU-ENTWURF \(STAGING\)|NEW DRAFT \(STAGING\)) ---' project/*ISTSTAND.md 2>/dev/null; then
  echo "FEHLER: Offener Staging-Anhang in ISTSTAND.md gefunden!"
  exit 1
fi

echo "3. Prüfe Roadmap <-> PROMPT_LOG Konsistenz..."
python3 - << 'PYEOF'
import glob, re
done = []
for rm in glob.glob("project/*ROADMAP*.md"):
    done.extend(re.findall(r"###\s*\[x\]\s*(AP\s*\d+)", open(rm, encoding="utf-8").read()))
logs = "\n".join(open(l, encoding="utf-8").read() for l in glob.glob("project/*PROMPT_LOG.md"))
missing = [ap for ap in done if ap not in logs]
print(f"   Abgehakte APs: {len(done)} | Fehlend im Log: {len(missing)}")
if missing:
    print("   HINWEIS:", ", ".join(missing))
PYEOF
echo "ALLES GRÜN: General Project Check bestanden!"
