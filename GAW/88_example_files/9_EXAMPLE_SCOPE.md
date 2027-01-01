# Project Scope & Thread-2 Live Test Blueprint (`Definitive Physics` Example)

> **Purpose:** Use this document to launch a fresh second thread from a rough idea + supporting source documents, letting your AI partner prepare the project structure, measure full terminal volume (`project/logs/full_log/SIZE_STATS.md`), and build the 3-pillar example step by step.

---

## 1. Clear Goal of the Example Project
Build a compact, self-contained, 100 % verified **Definitive Physics** reference project in Lean 4 (`0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`, zero `Mathlib`) demonstrating how **Axiom 0 (Number · Relation · Language)** scales across three strictly serial pillars:
1. **`V01_TriadicAxiom.lean`:** Division-free 3-channel residuals `(3·x_i − s)` (`n ≥ 3`), constructive zero-sum & shift invariance (`Case I`), and single-channel fault detection (`Case II`).
2. **`V02_SelfCheckingRing.lean`:** The self-checking triple ring `2990 = 10 × 13 × 23` (`H = 1495`), centered residues, and narrow-band filter `[-21, +22]`.
3. **`V03_QuantizedShells.lean`:** Concentric Fibonacci shells on the `481,390 = 10 × 7 × 13 × 23²` macro-frame with exact integer `1/r` potentials.

---

## 2. Documents to Hand Over in Thread 2
When starting the fresh thread after running `1_HUMAN_START_HERE.md`, provide:
1. **`FREUND.md`** (generated automatically in your new project root—fill in the goal from Section 1 above).
2. **`GAW/04_raw_blueprint/CORE.md`** (the out-of-the-box Definitive Physics baseline constants and axioms).
3. **`GAW/69_file_templates/lean_example/V01_TriadicAxiom.lean`** (as the starting reference code).
4. *(Optional)* Any rough notes or domain ideas you want your AI partner to turn into `V1_ISTSTAND.md`, `V1_ZIEL_KONTROLLE.md`, and `V1_ROADMAP_20_STEPS.md`.

---

## 3. Automatic Full-Log & Megabyte Tracking
Every terminal command run via `./GAW/13_scripts/run_gaw.sh ...` (or `./GAW/13_scripts/log_full.sh <cmd>`) automatically writes:
- **`project/logs/full_log/full_001_....md` ... `full_NNN_....md`:** Sequential full terminal transcript per step.
- **`project/logs/full_log/SIZE_STATS.md`:** Live table showing per-step size and total accumulated **Bytes / KB / MB** across the entire project.
