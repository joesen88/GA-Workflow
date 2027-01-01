namespace Project.V01_TriadicAxiom

/-!
  # Säule V01: Axiom 0 & Triadische Nullsummen-Invariante (Definitive Physics)
  - 100 % reine Ganzzahllogik (`Int`, `Nat`), 0 sorry, 0 axiom, 0 Float, 0 ℝ, ohne Mathlib.
  - Axiom 0: Zahl · Relation (n >= 3) · Sprache.
-/

-- ============================================================================
-- 1. Core Types & Definitions (Single Source of Truth)
-- ============================================================================

/-- Drei-Kanal-Messpunkt auf reinen Ganzzahlen (n = 3 minimale Relationstriade). -/
structure TriadReading where
  x1 : Int
  x2 : Int
  x3 : Int
  deriving Repr, DecidableEq

/-- Divisionsfreie 3-Kanal-Residuen (3*x_i - (x1 + x2 + x3)) im Ganzzahlring. -/
def triResiduals (r : TriadReading) : Int × Int × Int :=
  let s := r.x1 + r.x2 + r.x3
  (3 * r.x1 - s, 3 * r.x2 - s, 3 * r.x3 - s)

/-- Verschiebt alle drei Kanäle gemeinsam um einen Beobachter-Drift `c`. -/
def shiftTriad (r : TriadReading) (c : Int) : TriadReading :=
  { x1 := r.x1 + c, x2 := r.x2 + c, x3 := r.x3 + c }

-- ============================================================================
-- 2. Case I — Constructive Theorems
-- ============================================================================

/-- Hauptsatz (Nullsumme): Die Summe der drei Residuen ist immer exakt 0. -/
theorem triResiduals_sum_zero (r : TriadReading) :
    let (e1, e2, e3) := triResiduals r
    e1 + e2 + e3 = 0 := by
  dsimp [triResiduals]
  omega

/-- Axiom 0 (Koordinatenfreiheit): Ein gemeinsamer Offset +c ändert die Residuen nicht. -/
theorem triResiduals_shift_invariant (r : TriadReading) (c : Int) :
    triResiduals (shiftTriad r c) = triResiduals r := by
  dsimp [triResiduals, shiftTriad]
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> omega

/-- Gleichgewichtszustand: Bei gleichen Kanalwerten verschwinden alle drei Residuen. -/
theorem triResiduals_balanced (v : Int) :
    triResiduals { x1 := v, x2 := v, x3 := v } = (0, 0, 0) := by
  dsimp [triResiduals]
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> omega

-- ============================================================================
-- 3. Case II — Obstructions & Counterexamples (Define, Then Measure)
-- ============================================================================

/-- Case-II-Obstruktion: Weicht ein einzelner Kanal um d != 0 ab, entsteht ein netto-Defekt 2*d != 0. -/
theorem single_channel_drift_detected (v d : Int) (hd : d ≠ 0) :
    let (e1, _, _) := triResiduals { x1 := v + d, x2 := v, x3 := v }
    e1 ≠ 0 := by
  dsimp [triResiduals]
  omega

-- ============================================================================
-- 4. Executable Sanity Checks (#eval)
-- ============================================================================

#eval triResiduals { x1 := 100, x2 := 100, x3 := 100 }
#eval triResiduals { x1 := 110, x2 := 100, x3 := 100 }

end Project.V01_TriadicAxiom
