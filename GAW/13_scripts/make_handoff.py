#!/usr/bin/env python3
import os
import sys
from ganders_meta import load_pillars

pillars = load_pillars()
out = []
out.append("# Fertiger Handoff-Prompt für einen frischen Chat\n")
out.append("Kopiere den folgenden Block 1:1 als erste Nachricht in einen neuen Thread:\n")
out.append("```markdown")
out.append(f"Hallo Partner! Lass uns an unserem Lean-4-Projekt `{os.getcwd()}` weiterbauen (Lean 4 v4.14.0).")
out.append("")
out.append("**Unverhandelbare Projektregeln:**")
out.append("- 100 % reine Ganzzahllogik (`Int` und `Nat`), **0 `sorry`, 0 `axiom`, 0 `Float`, 0 `ℝ`**, ohne `Mathlib`.")
out.append("- **Single Source of Truth:** Keine doppelten Definitionen – alle unten gelisteten Typen und Lemmata existieren bereits und werden importiert.")
out.append("- **Strikt serielle Import-Kette:** Jede neue Säule `V_k` importiert ausschließlich ihren direkten Vorgänger `V_{k-1}`.")
out.append("- Terminal-Blöcke in maximal 2 kurzen Paketen; Abschluss immer mit `./GAW/13_scripts/verify_architecture.sh`.")
out.append("")
out.append(f"**Aktueller grüner Stand (`V01` bis `{pillars[-1]['mod'][:3]}`):**")
for p in pillars:
    types_and_defs = [d["name"] for d in p["decls"] if d["kind"] in ("structure", "inductive", "def")]
    theorems = [d["name"] for d in p["decls"] if d["kind"] == "theorem"]
    out.append(f"- **`Project.{p['mod']}`**:")
    out.append(f"  - Typen & Funktionen: `{', '.join(types_and_defs)}`")
    out.append(f"  - Bewiesene Sätze: `{', '.join(theorems)}`")

out.append("")
out.append("**Nächster Schritt:**")
out.append("Lege die nächste Säule gemäß `README.md` (Abschnitt 3 & 6) mit `python3 GAW/13_scripts/new_pillar.py <V0X> <Titel>` an und implementiere sie in zwei kurzen Paketen!")
out.append("```")

text = "\n".join(out) + "\n"
with open("project/HANDOFF_PROMPT.md", "w", encoding="utf-8") as f:
    f.write(text)

if "--print" in sys.argv:
    print(text)
else:
    print("HANDOFF_PROMPT.md erfolgreich aus dem aktuellen Code-Stand generiert.")
