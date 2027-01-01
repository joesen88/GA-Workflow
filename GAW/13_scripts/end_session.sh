#!/usr/bin/env python3
import datetime, re, shutil, subprocess
from pathlib import Path

subprocess.run(["./GAW/13_scripts/verify_architecture.sh"], check=True)
subprocess.run(["./GAW/13_scripts/make_audit_bundle.sh"], check=True)
subprocess.run(["python3", "./GAW/13_scripts/check_ist_soll.py"], check=True)
subprocess.run(["python3", "./GAW/13_scripts/make_project_check.py", ".", "7_PROJECT_CHECK_END.md"], check=True)

days_root = Path("project_days")
days_root.mkdir(exist_ok=True)
existing = sorted(days_root.glob("day_*"))
day_nr = len(existing) + 1
date_str = datetime.datetime.now().strftime("%Y%m%d")
ts_full = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
day_name = f"day_{day_nr:03d}_{date_str}"
day_dir = days_root / day_name
day_dir.mkdir(parents=True, exist_ok=True)

ist = Path("project/1_V1_ISTSTAND.md").read_text(encoding="utf-8") if Path("project/1_V1_ISTSTAND.md").exists() else ""
nxt = Path("GAW/01_structure/MAYBE_NEXT_TIME.md").read_text(encoding="utf-8") if Path("GAW/01_structure/MAYBE_NEXT_TIME.md").exists() else ""
buf = Path("GAW/01_structure/LEARNING_BUFFER.md").read_text(encoding="utf-8") if Path("GAW/01_structure/LEARNING_BUFFER.md").exists() else ""

rev_blk = (
    "<!-- REVISION_START -->\n"
    f"## 2. Aktuelle Grob-Revision & Einstieg fuer Tag #{day_nr + 1:03d} (Stand: {ts_full})\n"
    "- **Verifizierter Kern (`V01`–`V03`, 26 Symbole, 0 Abweichungen):**\n"
    "  - `V01_TriadicAxiom`: Divisionsfreie 3-Kanal-Residuen `(3*x_i - s)`, Nullsumme, Shift-Invarianz (`Case I`) & Einzelkanal-Drift (`Case II`).\n"
    "  - `V02_SelfCheckingRing`: Dreifach-Ring `2990 = 10 * 13 * 23` (`H = 1495`), zentrierte Reste & Schmalbandfilter `[-21, +22]`.\n"
    "  - `V03_QuantizedShells`: Makrorahmen `481390 = 10 * 7 * 13 * 23^2 = 161 * 2990` & ganzzahlige Fibonacci-`1/r`-Schalenpotenziale.\n"
    "- **Potenziale & Vorschlaege fuer die naechste Sitzung (`V2`):**\n"
    + "\n".join("  " + l for l in nxt.strip().splitlines()[1:]) + "\n"
    "- **Wichtigste Gelernte Regeln (aus `LEARNING_BUFFER.md`):**\n"
    "  - Lean 4 `omega` auf Tupeln/Lets mit `simp only [..., Prod.mk.injEq]; omega` aufbereiten; Modulo-Idempotenz mit `omega` loesen; Mehrzeilen-Skripte in Python schreiben.\n"
    "<!-- REVISION_END -->"
)

p_file = Path("2_PARTNERSHIP.me")
p_txt = p_file.read_text(encoding="utf-8")
if "<!-- REVISION_START -->" in p_txt:
    p_txt = re.sub(r"<!-- REVISION_START -->.*?<!-- REVISION_END -->", rev_blk, p_txt, flags=re.S)
else:
    p_txt = p_txt.rstrip() + "\n\n---\n\n" + rev_blk

new_row = f"| `Tag {day_nr:03d}` | `{ts_full}` | `V1 (Gruen, 26 Symbole)` | `project_days/{day_name}/` | `7_PROJECT_CHECK_END.md` |"
if "<!-- DAY_TRACKER_START -->" in p_txt:
    old_tbl = re.search(r"<!-- DAY_TRACKER_START -->(.*?)<!-- DAY_TRACKER_END -->", p_txt, flags=re.S).group(1).strip()
    p_txt = re.sub(r"<!-- DAY_TRACKER_START -->.*?<!-- DAY_TRACKER_END -->", f"<!-- DAY_TRACKER_START -->\n{old_tbl}\n{new_row}\n<!-- DAY_TRACKER_END -->", p_txt, flags=re.S)
else:
    p_txt += (
        "\n\n---\n\n<!-- DAY_TRACKER_START -->\n"
        "## 3. Tagesuebergaben & Versions-Historie (`project_days/`)\n"
        "| Uebergabe | Zeitstempel | Aktiver Stand | Gesicherter Tages-Ordner | Snapshot |\n"
        "| :--- | :--- | :--- | :--- | :--- |\n"
        f"{new_row}\n<!-- DAY_TRACKER_END -->\n"
    )
p_file.write_text(p_txt, encoding="utf-8")

for rel in ["Project.lean", "lakefile.toml", "lean-toolchain", "2_PARTNERSHIP.me", "7_PROJECT_CHECK_END.md"]:
    if Path(rel).exists():
        shutil.copy2(rel, day_dir / Path(rel).name)
shutil.copytree("project", day_dir / "project", dirs_exist_ok=True)
print(f">>> TAGESABSCHLUSS #{day_nr:03d} FERTIG: 2_PARTNERSHIP.me & project_days/{day_name}/ aktuell <<<")
