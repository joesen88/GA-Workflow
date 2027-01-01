#!/usr/bin/env python3
import glob, os, shutil, subprocess, sys
from pathlib import Path

mode = sys.argv[1] if len(sys.argv) > 1 else "1"
root = Path.cwd()
proj, pfx = root.name, "V1"

shutil.rmtree(root / ".git", ignore_errors=True)
for pat in ["project/src/*.lean", "project/*.lean", "project/*.draft", "project/*.md", "project/decision_log/*"]:
    for f in glob.glob(str(root / pat)):
        os.remove(f)
for p in (root / "project/logs").rglob("*"):
    if p.is_file() and p.name != ".gitkeep":
        p.unlink()

(root / "project/src").mkdir(parents=True, exist_ok=True)
for t in ["ISTSTAND.md", "ROADMAP_20_STEPS.md", "ZIEL_KONTROLLE.md", "VISIONBOARD.md"]:
    shutil.copyfile(root / "GAW/69_file_templates" / t, root / "project" / f"1_{pfx}_ISTSTAND.md" if t=="ISTSTAND.md" else (f"2_{pfx}_ROADMAP.md" if t=="ROADMAP_20_STEPS.md" else f"3_{pfx}_VISIONBOARD.md"))
(root / f"project/5_{pfx}_PROMPT_LOG.md").write_text(f"# Flugschreiber ({pfx})\n\n#000 | Bootstrap | {proj} (Mode {mode})\n", encoding="utf-8")

for fn in ["lakefile.toml", "lean-toolchain"]:
    shutil.copyfile(root / "GAW/04_raw_blueprint" / fn, root / fn)
# CORE.md stays in GAW/88_example_files/CORE.md

if mode == "2":
    shutil.copyfile(root / "GAW/88_example_files/V01_TriadicAxiom.lean", root / "project/src/V01_TriadicAxiom.lean")
    (root / "Project.lean").write_text("import V01_TriadicAxiom\n", encoding="utf-8")
    ml = "Modus 2: Beispiel-Projekt"
else:
    (root / "Project.lean").write_text("-- Root module imports\n", encoding="utf-8")
    ml = "Modus 1: Frisches Projekt"

for s in glob.glob(str(root / "GAW/13_scripts/*")):
    if os.path.isfile(s):
        os.chmod(s, 0o755)

gs = (root / "GAW/01_structure/GAW_STRUCTURE_EN.md").read_text(encoding="utf-8")
gk = (root / "GAW/01_structure/GAW_KNOWLEDGE_EN.md").read_text(encoding="utf-8")
txt = (
    f"# Hallo mein Freund - Intelligenzpartnerschaft ({proj})\n\n"
    "> **Fuer den Menschen:** Schicke diese `2_PARTNERSHIP.me` + `7_PROJECT_CHECK.md` direkt ohne Tipparbeit an deinen KI-Partner.\n\n"
    "## 1. Forschungsfreiheit & Eckdaten\n"
    "- **Maximale Freiheit ohne Ergebniszwang:** Verfolge unser vereinbartes Ziel methodisch frei und ergebnisoffen. Eine gefundene Grenze (**Case II**) ist genauso wertvoll wie ein Beweis (**Case I**).\n"
    f"- **Projekt:** `{proj}` (`{pfx}`, {ml}) | **Pfad:** `{root}`\n"
    "- **Tracking-Pflicht:** Jeden Schritt ueber `./GAW/13_scripts/run_gaw.sh ...` ausfuehren.\n"
    "- **Guard:** `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/verify_architecture.sh`\n\n"
    "## 2. Datei-Kompass (Was ist wofuer?)\n"
    "- **`7_PROJECT_CHECK.md` & `9_EXAMPLE_SCOPE.md`:** Komplett-Snapshot aller Dateien & Zielskizze des Beispiel-Projekts.\n"
    "- **`Project.lean` & `project/src/`:** Wurzel-Import und serielle Lean-Saeulen (`V01` -> `V02` -> ...).\n"
    "- **`GAW/04_raw_blueprint/CORE.md`:** Pure-Integer-Referenzbasis (*Axiom 0: Zahl · Relation · Sprache*).\n"
    "- **`project/V1_ISTSTAND.md`:** Vereinbartes Ziel + **ausschliesslich** gruen verifizierte Ergebnisse.\n"
    "- **`project/V1_ZIEL_KONTROLLE.md`:** Traceability-Matrix (Ziel -> Modul -> Abnahmekriterium).\n"
    "- **`project/V1_ROADMAP_20_STEPS.md`:** Bis zu 20 atomare Schritte (`IST -> AENDERUNG -> ZIEL`).\n"
    "- **`project/V1_PROJEKTBOARD_IDEEN.md`:** Freier Ideen- & Hypothesenspeicher + erkannte Grenzen.\n"
    "- **`project/V1_PROMPT_LOG.md`:** Flugschreiber (`#001`, `#002`, ...) vor jeder Datei-Aenderung.\n\n"
    "## 3. Start-Ablauf fuer den KI-Partner\n"
    "1. Begruesse mich auf Augenhoehe & pruefe `7_PROJECT_CHECK.md`.\n"
    "2. Frage nach unserem Ziel & vorhandenen Infos.\n"
    "3. Erstelle `.draft`-Entwuerfe fuer `project/V1_*.md` (Regel 5.1, kurze Prompts, kein `/tmp`, kein `exit 1`).\n"
    "4. Nach Freigabe per `mv` aktivieren und frei forschen.\n\n"
    f"{gs}\n\n{gk}\n"
)
(root / "2_PARTNERSHIP.me").write_text(txt, encoding="utf-8")
subprocess.run(["./GAW/13_scripts/run_gaw.sh", "python3", "./GAW/13_scripts/make_project_check.py", "."], check=True)
print(f">>> BEREIT: Schicke {root}/2_PARTNERSHIP.me + 7_PROJECT_CHECK.md an deinen KI-Partner <<<")
