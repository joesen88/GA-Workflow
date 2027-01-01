#!/usr/bin/env python3
import os
import sys
from ganders_meta import load_pillars

if len(sys.argv) < 3:
    print("Nutzung: python3 GAW/13_scripts/new_pillar.py <V02> <CamelCaseTitel>")
    sys.exit(1)

prefix = sys.argv[1]
title = sys.argv[2]
mod_name = f"{prefix}_{title}"
out_path = f"project/src/{mod_name}.lean"

if os.path.exists(out_path):
    print(f"FEHLER: {out_path} existiert bereits!")
    sys.exit(1)

pillars = load_pillars()
if not pillars:
    print("FEHLER: Keine Vorgänger-Säulen gefunden!")
    sys.exit(1)

prev_mod = pillars[-1]["mod"]
open_lines = "\n".join(f"open Project.{p['mod']}" for p in pillars)

template = f"""import Project.{prev_mod}

namespace Project.{mod_name}

{open_lines}

/-!
  # Säule {prefix}: {title}
  - 100 % reine Ganzzahllogik (`Int`, `Nat`), 0 sorry, 0 axiom, 0 Float, 0 ℝ.
-/

-- ============================================================================
-- 1. Core Types & Definitions (Single Source of Truth)
-- ============================================================================


-- ============================================================================
-- 2. Case I — Constructive Theorems
-- ============================================================================


-- ============================================================================
-- 3. Case II — Obstructions & Counterexamples (Define, Then Measure)
-- ============================================================================


-- ============================================================================
-- 4. Executable Sanity Checks (#eval, nur kleine Eingaben n <= 25)
-- ============================================================================


end Project.{mod_name}
"""

with open(out_path, "w", encoding="utf-8") as f:
    f.write(template)

with open("lakefile.toml", "r", encoding="utf-8") as f:
    ganders_content = f.read()

imp_line = f"import Project.{mod_name}"
if imp_line not in ganders_content:
    with open("lakefile.toml", "a", encoding="utf-8") as f:
        if not ganders_content.endswith("\n"):
            f.write("\n")
        f.write(imp_line + "\n")

print(f"Säule `{out_path}` angelegt (Import: `Project.{prev_mod}`) und in `lakefile.toml` eingetragen.")
