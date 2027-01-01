# Bauplan & Arbeitsprotokoll: <DEIN PROJEKTNAME> (Max. 20 Arbeitspakete)

> **Anleitung:** Zerlege dein Vorhaben in kleine, überschaubare Pakete (jeweils `≤ 6.900` Zeichen Code + `≤ 3.000` Zeichen Steuerung). Jede Änderung folgt dem **2-Prompt-Kopie-Prinzip** (`<Datei>.draft` → Prüfung → Aktivierung & Test).

**Verbindliche Regeln:** `0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`, ohne `Mathlib`, strikt serielle Import-Kette (`V01 → V02 → ...`).

---

## Etappe I: Sensor-Fundament (`V01`)

### [x] AP 1: Projekt-Setup & Drei-Sensor-Nullsumme (`V01_SensorTriad.lean`)
- **IST:** Frischer Projektordner mit GAW-Struktur (`00_GAW/`, `01_project/`).
- **ÄNDERUNG & WEIL:** Typ `SensorReading` und `triResiduals` anlegen sowie `triResiduals_sum_zero` beweisen, damit Sensor-Drift ohne Kommazahlen erkannt wird.
- **ZIEL:** `V01_SensorTriad.lean` kompiliert grün (`./GAW/13_scripts/verify_architecture.sh`).

### [ ] AP 2: Ausreißer-Schranke & Alarm-Schwelle (`V01_SensorTriad.lean`)
- **IST:** Nullsumme ist bewiesen, aber die Alarmschwelle bei Sensorausfall fehlt noch.
- **ÄNDERUNG & WEIL:** Prädikat `isSensorHealthy (limit : Int)` und Gegenbeispiel `single_sensor_fault_detected` beweisen, weil ein defekter Sensor sonst die Energiebilanz verfälscht.
- **ZIEL:** Fehlererkennung in `V01` konstruktiv bewiesen.

## Etappe II: Energie-Erhaltung (`V02`)

### [ ] AP 3: Verlustfreie Speicher-Bilanz (`V02_EnergyBalance.lean`)
- **IST:** `V02` existiert noch nicht.
- **ÄNDERUNG & WEIL:** Mit `python3 GAW/13_scripts/new_pillar.py V02 EnergyBalance` anlegen und Lade-/Entlade-Erhaltung (`input = stored + loss`) beweisen.
- **ZIEL:** Exakter Energie-Erhaltungssatz grün in `V02`.
