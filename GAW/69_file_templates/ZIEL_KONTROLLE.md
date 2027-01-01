# Kontroll-Matrix (`ISTSTAND.md` ↔ Ziel-Säule ↔ Arbeitspaket)

> **Anleitung:** Diese Tabelle stellt sicher, dass jedes Ziel aus `ISTSTAND.md` einer konkreten Code-Datei und einem messbaren Abnahmekriterium zugeordnet ist.

| Ziel aus `ISTSTAND.md` | Ziel-Säule | Arbeitspaket | Abnahmekriterium (Lean 4 / Prüfung) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 3-Sensor-Nullsummen-Abgleich (`e₁ + e₂ + e₃ = 0`) | `V01_SensorTriad` | `AP 1` | `triResiduals_sum_zero` kompiliert grün (`0 sorry`) | Erledigt |
| Einzel-Sensor-Ausfallerkennung ab Schwelle `limit` | `V01_SensorTriad` | `AP 2` | `single_sensor_fault_detected` kompiliert grün | Offen |
| Verlustfreie Energie-Erhaltung beim Laden/Entladen | `V02_EnergyBalance` | `AP 3` | `energy_conservation_exact` kompiliert grün | Offen |
