# GAW Knowledge Base: Solved Pitfalls ("Good to Know")

> **Purpose:** Passed to every AI partner at session start so known Markdown, shell, and Lean 4 traps are avoided immediately.

## 1. Chat & Markdown Formatting
- **Square brackets in prose (`[a, b, c]`):** Chat renderers often parse unescaped numeric brackets like `[10, 13, 23]` as footnote links and hide them. Always wrap Lean lists and intervals in backticks (`` `[10, 13, 23]` ``).

## 2. Terminal & Shell Safety
- **10,000-character buffer limit:** Verified via Known-Answer Benchmark (`MARKER_356_LEN_09940`). Keep code blocks **≤ 6,900 chars** and shell control **≤ 3,000 chars** (`≤ 9,900` total).
- **Avoid `sed -i` and nested `\"` quotes in `python3 -c`:** Use multi-line `python3 - << 'EOF'` with `assert old in s` for code edits, and `cat << 'EOF' > script.sh` for shell scripts. Never put `exit 1` in directly pasted interactive terminal lines.
- **Direct execution in wrappers:** Run `"$@"` instead of `eval "$CMD"` in `run_gaw.sh` so regex pipes `|` are preserved.

## 3. Lean 4 (`v4.14.0` without `Mathlib`)
- **`Nat.gcd_sub_self_left` does not exist** in core Lean 4.
- **`Nat.gcd_succ` signature:** `Nat.gcd_succ x` has type `∀ y, x.succ.gcd y = (y % x.succ).gcd x.succ`. Prove `Nat.gcd M (M + 1) = 1` directly via `Nat.gcd_rec` and `Nat.mod_eq_of_lt`.
- **Bash `!` History Expansion & Local Paths:** Never use unescaped `!` inside double-quoted `"..."` strings in interactive shells (triggers `bash: !: event not found`); use single quotes `'...'` instead. Always write generated files inside the active project directory (never `/tmp`).

---

## 4. Safe Restructuring & Quarantine Cleanup Protocol ("Folders First")
Whenever reorganizing folders, renaming control files, or bundling workflows, always follow this **4-step sequence**:

1. **Create Folders First (`mkdir -p`):** Create all target directories *before* moving, copying, or deleting any file.
2. **Verify Structure Against Intent:** Inspect the directory tree (`ls -la`) and confirm the target layout matches the agreed architecture before populating it.
3. **Create, Copy & Move Files:** Populate the verified folders and update script references cleanly.
4. **Cleanup Check & Quarantine (`project/logs/trash_quarantine/`):** Never blindly `rm` obsolete files during a refactor. Run `./GAW/13_scripts/cleanup_check.sh` to move superseded files into **`project/logs/trash_quarantine/`** (recording origin path and reason in `QUARANTINE_LOG.md`). Review `trash_quarantine/` at thread transitions to verify nothing useful was missed or more efficient than the new path before permanently purging.

---

## 5. Blind-Spot Review Routine ("Have We Missed Anything?")
Whenever the human partner asks to review whether anything was overlooked or to check recent changes for improvement opportunities, the AI runs a structured **5-point manual inspection** before proposing changes:
1. **Code & Build Truth:** Verify `src/`, `Project.lean`, `lakefile.toml`, and guard rules (`0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`).
2. **Recent Changes & Diffs:** Inspect the latest 3–5 entries in `5_*_PROMPT_LOG.md`, recent `draft_log` diffs, and `change_log` snapshots for half-finished migrations or stale path references.
3. **Active Work, Errors & Quarantine:** Check `project/00_ACTIVE_WORK/` for unpromoted `*_drf.*` files, verify every `err_00X` has a matching `dec_00X`, and inspect `project/logs/trash_quarantine/` for anything worth keeping.
4. **Control Doc & Boundary Alignment:** Check `1_*_ISTSTAND.md`, `2_*_ROADMAP.md`, and `3_*_IDEEN_BOARD.md` for drift or undocumented **Case II** boundaries.
5. **Actionable Proposals (Dialogue First):** Present concrete findings (Actual vs. Expected) and improvement hypotheses in dialogue—never editing files silently without agreement.

---

## 7. Voluntary Community Knowledge Sharing (`genderni-dev@proton.me`)
- Whenever a new generalizable pitfall is solved or a clear workflow improvement emerges, the AI partner may prepare a concise, anonymized draft based on **`GAW/01_structure/FEEDBACK_MAIL_TEMPLATE.md`** and **ask the human partner** whether they would like to share it via email to **`genderni-dev@proton.me`**. Never include private project data.
