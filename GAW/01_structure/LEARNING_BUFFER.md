# GAW Self-Learning Error & Improvement Buffer

### Festlegung / Decision Record #001 (20270101_225133)
- **Bezug auf Fehler / Befund:** `project/error_log/err_001_*.log`
- **Beschlossene Lösung:** Replaced dsimp + Prod.ext with simp only [triResiduals, ..., Prod.mk.injEq] before omega
- **Begründung (Warum):** In Lean 4 v4.14.0 dsimp leaves let-bindings unexpanded for omega on nested products

### Festlegung / Decision Record #002 (20270101_225609)
- **Bezug auf Fehler / Befund:** `project/error_log/err_002_*.log`
- **Beschlossene Lösung:** Re-ran V02_SelfCheckingRing.lean.draft creation before mv
- **Begründung (Warum):** Previous paste was interrupted by Ctrl-C before draft file was written

### Festlegung / Decision Record #003 (20270101_225706)
- **Bezug auf Fehler / Befund:** `project/error_log/err_003_*.log`
- **Beschlossene Lösung:** Used split <;> omega in centeredMod2990_mod_eq
- **Begründung (Warum):** Idempotence (x % 2990) % 2990 = x % 2990 is propositional rather than definitional, so omega solves it directly

### Festlegung / Decision Record #004 (20270101_231755)
- **Bezug auf Fehler / Befund:** `project/error_log/err_004_*.log`
- **Beschlossene Lösung:** Split check_ist_soll.py & run_gaw.sh hook into compact <3000-char terminal blocks
- **Begründung (Warum):** Long paste >4500 chars was truncated by interactive terminal line buffer
