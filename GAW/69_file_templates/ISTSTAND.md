# Verifizierter IST-Stand: <DEIN PROJEKTNAME> (Beispiel: 3-Sensor-Solarbilanz)

> **Anleitung für Mensch & KI:** Diese Datei enthält **ausschließlich** bereits geprüfte, grün kompilierte Ergebnisse (Wahrheitsebene 4, abgeleitet aus Code, Registry und Prompt-Log). Ideen gehören hier *nicht* hinein, sondern in `PROJEKTBOARD_IDEEN.md`.

---

## 1. Gesamtziel & Axiom 0 (Zahl · Relation · Sprache)
- **Projektziel (Beispiel):** Verlustfreie Energie- und Temperatur-Bilanzierung einer Solaranlage in reinen Ganzzahlen (`Int`, `Nat`, z. B. Milli-Kelvin und Milli-Wattstunden).
- **1. Zahl:** Alle Messwerte und Bilanzen sind exakte Ganzzahlen (`0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`).
- **2. Relation (`n ≥ 3`):** Drei unabhängige Temperatursensoren (`x₁, x₂, x₃`) prüfen sich gegenseitig über ihr Nullsummen-Residuum (`e₁ + e₂ + e₃ = 0`), sodass ein einzelner Sensor-Drift sofort auffällt.
- **3. Sprache:** Jede Konstante hat eine klare physikalische Einheit (z. B. `mK` = Milli-Kelvin, `mWh` = Milli-Wattstunden).

---

## 2. Verifizierter IST-Stand (`V01`–`V02`)
*(Wird alle ~5 Arbeitspakete im 2-Stufen-Verfahren gepflegt: erst Staging-Anhang am Dateiende → Abgleich mit `PROMPT_LOG.md` → Integration.)*

- **`V01_SensorTriad.lean` (Grün):**
  - `triResiduals (x1 x2 x3 : Int)`: Berechnet `(3*x1 - s, 3*x2 - s, 3*x3 - s)` mit `s = x1 + x2 + x3`.
  - `triResiduals_sum_zero` *(Bewiesen)*: Die Summe der drei Abweichungen ist immer exakt `0`.
  - `triResiduals_shift_invariant` *(Bewiesen)*: Ein gemeinsamer Temperatur-Offset `+c` verändert die Abweichungen nicht.
