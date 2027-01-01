# Project Core & Reference Model: Definitive Physics (`CORE.md`)

> **Out-of-the-Box Foundation:** This file ships with our verified **Definitive Physics** integer model (proven together in Lean 4 with `0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`). For many projects—whether formal proofs, sensor fusion, or deterministic software—these defaults work directly without changes. If your domain needs custom scales or thresholds, adjust only the marked parameters in Section 4.

---

## 1. Axiom 0 — The Triad of Meaning (Number · Relation · Language)
- **1. Number (`Int` / `Nat`):** Every state is represented by exact integers—never floating-point approximations (`Float`) or uncomputable reals (`ℝ`).
- **2. Relation (`n ≥ 3`):** Single measurements (`n = 1`) have an arbitrary zero; pairs (`n = 2`) cannot distinguish signal from drift. A minimum triad (`n ≥ 3`) creates a self-checking zero-sum balance (`e₁ + e₂ + e₃ = 0`).
- **3. Language:** Every integer constant carries an explicit physical or structural unit in context.

---

## 2. Constructive Core Invariants (Single Source of Truth)
1. **Division-Free Triadic Residuals:**
   For any 3-channel reading `(x₁, x₂, x₃)` with sum `s = x₁ + x₂ + x₃`, compute `(3·x₁ − s, 3·x₂ − s, 3·x₃ − s)`.
   - *Guaranteed:* `e₁ + e₂ + e₃ = 0` and exact shift invariance under any common offset `+c`.
2. **Define, Then Measure (Case I vs. Case II):**
   Separate constructive invariants (Case I) from structural obstructions and single-channel fault detection (Case II).
3. **Strictly Serial Dependency Chain:**
   Build modules linearly (`V01 → V02 → ... → V_n`) without circular imports or duplicate definitions.

---

## 3. Proven Canonical Constants (Default Baseline)
These integer constants are formally verified in our shared Lean 4 core and ready to reuse:
- **Self-Checking Triple Ring (`2990 = 10 × 13 × 23`, half-period `H = 1495`):** Centered residues in `[-1495, +1495]` with narrow self-checking band `[-21, +22]`.
- **7-13-23 Macro-Frame (`481,390 = 10 × 7 × 13 × 23²`):** Exact integer shell potentials (`1/r` law without fractions) across concentric Fibonacci shells.
- **Centered Dissipation Modulus (`1512 = 7 × 6³`, `H = 756`, factor `6/7`):** Guarantees strict discrete energy decay without numerical overshoot.
- **Symmetric Median Center (`5000`):** Three-zone quantization center for multi-channel outlier isolation (`n = 4..5`).

---

## 4. Optional Customization Hooks (Only If Your Domain Requires It)
*(Leave unchanged if the default Definitive Physics baseline fits your project.)*
- **Channel Count (`n`):** Default `n = 3` (minimal triad) or `n = 4..5` (with automatic single-outlier isolation).
- **Base Unit / Precision Scale:** Default `1000` (milli-units, e.g., `mK`, `mWh`, `mm`); adjust to `10⁶` for micro-units.
- **Acceptance / Fault Threshold:** Default narrow band `[-21, +22]` on ring `2990`; replace with your domain's integer tolerance limit.
