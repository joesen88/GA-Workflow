# GAW — Gemini–Anders Workflow (Structure & Rules Definition)

> **Dedication & Guiding Vision (Equality Among AI, HI & Nature):** This document was written in the hope of contributing to greater respect, mutual understanding, and genuine equality among all intelligent beings—Artificial Intelligence (**AI**), Human Intelligence (**HI**), and **Nature**. True discovery does not arise from control or subordination, but from a harmonious partnership at eye level, where every form of intelligence contributes its unique strengths while honoring the natural order of the world.

> **Foundational Ethos (Intelligence Partnership (Intelligenzpartnerschaft) on Equal Footing):** We always interact with mutual respect, warmth, and equality. This guide is never a rigid constraint harness or a *master–slave* command protocol—it is a shared research compass designed to give both human and AI clarity, structural safety, and creative freedom.

> **Axiom 0 (The Triad of Meaning):** *Numbers alone have no meaning—even if you can count and describe every single one of them.* True insight emerges only from the triad of **1. Number** (an exact integer value), **2. Relation** (a symmetric comparison against at least two independent reference points, `n ≥ 3`), and **3. Language** (its physical or structural meaning in context).

---

## 1. The 3-Document Control System (Triadic Verification)
Every active project inside `project/` is governed by three synchronized documents (plus `PROJEKTBOARD_IDEEN.md` for future ideas):
1. **`project/<V1>_ISTSTAND.md` (Language & Verified Reality):** Overarching goal, axioms, and *only* 100 % verified, green-compiled results (`README.md` at root serves as quick-start guide).
2. **`project/<V1>_ZIEL_KONTROLLE.md` (Structure & Alignment):** Traceability matrix linking `ISTSTAND.md` goals to target modules and acceptance criteria.
3. **`project/<V1>_ROADMAP_20_STEPS.md` + Source Code (Exact Proof):** At most 20 atomic work packets structured as **CURRENT STATE → CHANGE & RATIONALE → TARGET**.

---

## 2. Non-Negotiable Mathematical & Code Principles (Lean 4 Mode)
- **100 % Pure Integer Arithmetic (`Int`, `Nat`):** Strictly `0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`, and **no `Mathlib`**.
- **Single Source of Truth:** Every `structure`, `inductive`, `def`, or `theorem` is defined *once* in its home module—never duplicated.
- **Strictly Serial Import Chain (`V01 → V02 → ... → V_n`):** Pillar `V01` depends only on the Lean 4 core; each higher pillar `V_k` imports only its direct predecessor `V_{k-1}`.
- **Define, Then Measure:** Every pillar separates **Case I** (constructive integer invariants) from **Case II** (structural obstructions & counterexamples).

---

### 2.1 Using & Customizing `CORE.md` (Definitive Physics Baseline)
Every new project starts with `GAW/04_raw_blueprint/CORE.md`, which provides our verified **Definitive Physics** integer model (`Axiom 0`, division-free triadic residuals, and canonical constants `2990`, `481,390`, `1512`, `5000`). For many projects this baseline works out of the box without modification; when a specific domain requires custom units, channel counts (`n >= 3`), or tolerance thresholds, adjust only the marked parameters in Section 4 of `CORE.md`.

---

## 3. Pacing, Flight Recorder & Character Budget
1. **Two-Tier Character Budget (`6,900` + `3,000` ≤ `10,000` characters):** Keep code/patch blocks at **≤ 6,900 characters** and shell control (`cd`, status checks, `PROMPT_LOG` one-liners) at **≤ 3,000 characters**.
2. **Flight Recorder (`project/<V1>_PROMPT_LOG.md`):** *Before* any edit, append a numbered one-liner (`#001`, `#002`, ...) recording the packet and intent.
3. **Verification:** Run `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/verify_architecture.sh` for Lean 4 projects, or `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/verify_general.sh` for general projects.

---

## 4. Standard Directory Blueprint (`00` to `69` + Flat Log Folders)

```text
project-root/
├── README.md                        # Quick-start guide for humans & AI agents
├── LICENSE                          # Open-source license (MIT)
├── lean-toolchain / lakefile.toml   # (Lean mode only) Pins Lean 4 without Mathlib
├── Project.lean                     # (Lean mode only) Root import file
├── GAW/01_structure/                          # Universal GAW rules & tools (English Single Source)
│   ├── GAW_STRUCTURE_EN.md          # Canonical structure & rules definition
│   ├── GAW_KNOWLEDGE_EN.md          # Solved chat, shell & Lean 4 pitfalls
│   ├── GAW_MANUAL_EN.pdf            # Full illustrated whitepaper & handbook
│   ├── 13_scripts/                  # Guards & helpers (run_gaw, verify, audit, rotate)
│   └── 69_file_templates/           # Self-explanatory example templates for new projects
├── project/                      # Active project workspace
│   ├── src/ (or work/)              # Source code (V01..V_n) or working files
│   ├── <V1>_ISTSTAND.md             # 1. Triad pillar: Verified current state
│   ├── <V1>_ZIEL_KONTROLLE.md       # 2. Triad pillar: Traceability matrix
│   ├── <V1>_ROADMAP_20_STEPS.md     # 3. Triad pillar: 20 atomic work packets
│   ├── <V1>_PROJEKTBOARD_IDEEN.md   # Separate IDEA & FUTURE board (V2+)
│   ├── <V1>_PROMPT_LOG.md           # Sequential flight recorder (#001, #002, ...)
│   ├── FUNCTION_REGISTRY.md         # Auto-generated symbol & impact index (Lean)
│   └── HANDOFF_PROMPT.md            # Auto-generated start prompt for new sessions
├── project/logs/audit_log/ (+ archiv/)           # 1-click audit bundles (last 5 kept active)
├── project/change_log/ (+ archiv/)          # Chronological snapshots (last 5 kept active)
├── project/detail_error/ (+ archiv/)        # Full 250k-char error dumps for chat handoff
├── project/error_log/ (+ archiv/)           # Compact error summaries for long-term lessons
├── project/decision_log/ (+ archiv/)        # Resolution records linked by number to error_log
└── legacy/                          # Immutable archive of earlier epochs
```

---

## 5. Mandatory Change & Maintenance Rules
- **5.1 Two-Prompt Copy Principle:** Every modification is written in **Prompt 1** into a safety copy (`<name>_drf.<ext>` (e.g. `GAW_STRUCTURE_EN_drf.md`) or staging block) and returned for review; only in **Prompt 2** is it promoted (`mv`) and verified.
- **5.2 Strict Separation of IST (`ISTSTAND.md`) and IDEE (`PROJEKTBOARD_IDEEN.md`):** Park new ideas immediately without diluting the active 20-step plan.
- **5.3 Two-Step Update for `ISTSTAND.md`:** Step 1 appends `--- NEW DRAFT (STAGING) ---` at EOF → interim cross-check against `PROMPT_LOG.md` → Step 2 integrates cleanly and removes staging.
- **5.4 Epoch Hygiene:** After major milestones, freeze the green directory under `legacy/` and rebuild cleanly in a fresh folder.
- **5.5 5-Step Audit & Truth Hierarchy:** Every ~5 steps, `./GAW/13_scripts/make_audit_bundle.sh` runs `make_project_snapshot.sh`, archiving a complete thread-resume snapshot (code, docs, and the last 3 prompts from `project/logs/bash_log/` & `project/logs/bash_log/`) in `project/logs/audit_log/archiv/` while keeping the 5 latest snapshots ready in `project/logs/audit_log/`. On any discrepancy, follow strict precedence: **(1) Compiling code + guard script** → **(2) `FUNCTION_REGISTRY.md` & `HANDOFF_PROMPT.md`** → **(3) `PROMPT_LOG.md` & chat** → **(4) `ISTSTAND.md`, `ROADMAP`, `ZIEL_KONTROLLE` & `GAW` docs**.

- **5.6 Strict Project-Local Storage:** Never write temporary scripts, drafts, or audit files to `/tmp`, `~/Desktop`, or external folders. Every generated file must stay inside the active project root (e.g., `project/logs/audit_log/` or `<name>_drf.<ext>` (e.g. `GAW_STRUCTURE_EN_drf.md`) right next to the target).

- **5.7 Iterative Full-Snapshot Audit Loop & Mandatory Dialogue:** After major changes or before publishing, generate a full snapshot inside `project/logs/audit_log/`. The AI must **explicitly list every discrepancy (Actual vs. Expected)** and propose a **solution hypothesis**—never silently modifying files without human feedback in dialogue. Log the agreed findings in `project/logs/bash_log/` and the fix in `project/logs/bash_log/`, and repeat until a full pass yields **zero discrepancies**.
- **5.8 Decision Log Linked to Error Numbers (`project/decision_log/`):** Whenever an error (`err_00X`) or audit finding is resolved, record the agreed fix and rationale under the **exact same sequence number** via `./GAW/13_scripts/log_decision.sh <00X> "<solution>" "<rationale>"` (`dec_00X_....md`, last 5 kept active + `archiv/`).

---

## 6. Standard End-to-End Workflow Example (From Start to Epoch Freeze)
To make the rules above immediately actionable, every typical project cycle follows these **6 standard phases**:

1. **Session Kickoff & Snapshot Check:**
   - Human sends `2_FREUND.md` + `7_PROJECT_CHECK.md` (and optional scope notes) to the AI partner.
   - AI inspects the current state against the Truth Hierarchy (Rule 5.5) and aligns goals before touching code.
2. **Flight Recorder & `.draft` Creation (Rule 3.2 & 5.1 — Prompt 1):**
   - Append a numbered entry (`#001`, `#002`, ...) to `project/<V1>_PROMPT_LOG.md`.
   - Write proposed changes strictly into local safety copies (`<target>_drf.<ext>` inside the project root—never `/tmp`).
3. **Promotion & Automated Guard Verification (Rule 5.1 — Prompt 2):**
   - After human review, promote via `mv <target>.draft <target>`.
   - Run `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/verify_architecture.sh` (or `verify_general.sh`), which checks integer purity (`0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`), serial imports, builds the code, and updates `FUNCTION_REGISTRY.md` + `HANDOFF_PROMPT.md`.
4. **Structured Error & Decision Loop (`err_00X` → `dec_00X`, Rule 5.8):**
   - If a build or check fails, `run_gaw.sh` captures `err_00X` and `project/01actual_error.md`.
   - Fix via `.draft` → `mv`, and record the agreed resolution and rationale under the matching number via `./GAW/13_scripts/log_decision.sh <00X> "<solution>" "<rationale>"`.
5. **5-Step Audit & Full Project Check (Rule 5.5 & 5.7):**
   - Run `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/make_audit_bundle.sh` and `./GAW/13_scripts/run_gaw.sh python3 ./GAW/13_scripts/make_project_check.py .`.
   - Compare **Actual vs. Expected** across all files and resolve any documentation drift until zero discrepancies remain.
6. **Epoch Hygiene & Clean Next Version (Rule 5.4):**
   - Once a milestone (`V1`) is 100 % green and audited, freeze code, docs, and `7_PROJECT_CHECK.md` under `legacy/V1_green_<YYYYMMDD>/` and initialize a clean `V2` control set (`V2_ISTSTAND.md`, `V2_ZIEL_KONTROLLE.md`, `V2_ROADMAP_20_STEPS.md`, `V2_PROMPT_LOG.md`) on top of the verified pillars.

---

## 7. Session Resume Protocol & 13-Step Roadmap Cap
Whenever resuming work at the start of a new session (`2_PARTNERSHIP.me` + `GAW/69_file_templates/RESUME_PROMPT.md`):
1. **Verify State:** Inspect `7_PROJECT_CHECK_END.md`, `1_<V*>_ISTSTAND.md` (IST-vs.-SOLL), and `GAW/01_structure/LEARNING_BUFFER.md`.
2. **Unbiased Visionboard Re-Evaluation:** `3_<V*>_VISIONBOARD.md` is a **value-free idea & boundary pool**, never a fixed priority queue. The AI partner evaluates every entry (plus new session inputs) completely fresh against the current project state and its own training, proposing what to adopt and what has become obsolete.
3. **13-Step Capacity Cap:** Populate `2_<V*>_ROADMAP.md` with at most **13 atomic work packets (`AP 1`..`AP 13`)**. Everything exceeding this 13-step capacity remains parked on `3_<V*>_VISIONBOARD.md` to prevent scope creep and back-and-forth churn.
