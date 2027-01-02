# Visionboard: Ideen, Grenzen & Verbesserungen (`3_V1_VISIONBOARD.md`)

> **Prinzip (Wertfreier Ideen- & Grenzspeicher):** Dieses Board ist **keine** feste Prioritaetenliste. Jeder KI-Partner bewertet alle Eintraege zu Beginn einer Sitzung voellig frisch und unvoreingenommen nach dem **aktuellen Projektstand** und seinem **eigenen Training** — und schlaegt vor, was in die Roadmap (max. 13 Steps) passt oder was inzwischen ueberfluessig ist.

## 1. Bekannte Systemgrenzen aus `V1` (`V01`–`V03`)
- **Kollektiver Gleichtakt-Drift (`V01`/`V02`):** Verschieben sich alle drei Kanaele gemeinsam um `+c`, bleiben die triadischen Residuen `0` (erfordert zusaetzlichen Plausibilitaetskorridor).
- **Null-Radius-Singularitaet (`V03`):** `r = 0` ist als Singularitaet ausgeschlossen (`¬ IsValidShellRadius 0`).

## 2. Gesammelte Workflow- & Architektur-Ansaetze
- **1-Klick-Promotion (`promote_work.sh`):** Alle geprueften `*_drf.*`-Entwuerfe aus `00_ACTIVE_WORK/` gesammelt per Diff protokollieren, aktivieren und pruefen.
- **GAW-Doku-Sync (`GAW_STRUCTURE_EN.md`):** Verzeichnisbaum-Diagramm in Sektion 4 an `00_ACTIVE_WORK/`, `1_`..`5_` und `88_example_files/` angleichen.

## 3. Gesammelte Forschungs- & Saeulen-Ideen (`V04+`)
- **Domain-Specific Proof Adapter (`V04_ProofAdapter.lean`):** Eigener Definitive-Physics-Dolmetscher (`triad_norm`, `ring_window_split`, `decide` + minimales `omega`) statt roher `omega`-Bloecke.
- **Epochen-Freeze `V1` -> `V2`:** Gruenen `V1`-Stand unter `legacy/V1_green_20270101/` einfrieren und `V04` sauber starten.
- **Zentrierter Dissipationsmodul `1512 = 7 * 6^3` (`H = 756`, Faktor `6/7`):** Diskrete Energiekontraktion ohne Ueberschwinger.
- **Symmetrisches Medianzentrum `5000` (`n = 4..5` Kanaele):** Automatische Einzelausreisser-Isolation.

## 3. Geplante System-Erweiterungen (Merker)
- **Cross-OS Auto-Portierung (Linux · macOS · Windows):** Eine Routine entwickeln, die aus den jeweils aktuellen GAW-Skripten mithilfe des KI-Partners automatisch passende Einstiegs- und Ablauf-Varianten fuer alle gaengigen Betriebssysteme (Linux Bash, macOS Zsh, Windows PowerShell & WSL) ableitet und sie parallel aktuell haelt.
