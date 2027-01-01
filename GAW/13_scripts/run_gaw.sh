#!/usr/bin/env python3
import datetime, glob, shutil, subprocess, sys
from pathlib import Path

args = sys.argv[1:]
req_step = None
if len(args) >= 2 and args[0] == "--step":
    req_step = int(args[1])
    args = args[2:]

cmd = args or ["./GAW/13_scripts/verify_architecture.sh"]
Path("project/00_ACTIVE_WORK").mkdir(parents=True, exist_ok=True)
for d in ["error_log", "detail_error"]:
    Path(f"project/logs/{d}/archiv").mkdir(parents=True, exist_ok=True)

seq_file = Path("project/logs/LAST_STEP_NR.txt")
last_nr = int(seq_file.read_text().strip()) if seq_file.exists() else len(glob.glob("project/logs/full_log/full_*.md"))
expected = last_nr + 1
actual = req_step if req_step is not None else expected
if actual > expected:
    missing = ", ".join(f"#{i:03d}" for i in range(expected, actual))
    print(f">>> WARNUNG (PROMPT-LUECKE): Schritt {missing} fehlt (erwartet #{expected:03d}, erhalten #{actual:03d}) — bitte pruefen, ob etwas uebersehen wurde! <<<")
seq_file.write_text(f"{actual:03d}\n", encoding="utf-8")
for pl in sorted(glob.glob("project/*PROMPT_LOG.md")):
    pt = Path(pl).read_text(encoding="utf-8")
    if f"#{actual:03d} |" not in pt: Path(pl).write_text(pt.rstrip() + f"\n#{actual:03d} | Auto-Step | {' '.join(cmd)}\n", encoding="utf-8")

res = subprocess.run(["./GAW/13_scripts/log_full.sh"] + cmd, capture_output=True, text=True)
print(res.stdout, end="")
if res.stderr:
    print(res.stderr, end="", file=sys.stderr)

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
if res.returncode != 0:
    n = f"{len(glob.glob('project/logs/error_log/**/err_*.log', recursive=True)) + 1:03d}"
    Path(f"project/logs/error_log/err_{n}_{ts}.log").write_text(f"=== SHORT ERROR #{n} ({ts}) ===\nCMD: {' '.join(cmd)} | EXIT: {res.returncode}\n" + res.stdout[-2000:], encoding="utf-8")
    det_p = Path(f"project/logs/detail_error/detail_{n}_{ts}.md")
    det_p.write_text(f"# Detail Error Report #{n} ({ts})\n- **Command:** `{' '.join(cmd)}` (Exit: `{res.returncode}`)\n```text\n{res.stdout[:240000]}\n```\n", encoding="utf-8")
    Path("project/00_ACTIVE_WORK/0_NO_ERROR.md").unlink(missing_ok=True)
    shutil.copy2(det_p, "project/00_ACTIVE_WORK/0_LAST_ERROR.md")
    subprocess.run(["python3", "GAW/13_scripts/log_rotate.py", "project/logs/error_log", "project/logs/detail_error"], check=False)
    print(">>> ACTIVE ERROR: project/00_ACTIVE_WORK/0_LAST_ERROR.md <<<")
else:
    Path("project/00_ACTIVE_WORK/0_LAST_ERROR.md").unlink(missing_ok=True)
    Path("project/00_ACTIVE_WORK/0_NO_ERROR.md").write_text(f"# Status: 0_NO_ERROR\n\n- **Letzter Step:** #{actual:03d} (Gruen, `Exit 0`)\n- **Zeitstempel:** {ts}\n", encoding="utf-8")

subprocess.run(["python3", "./GAW/13_scripts/history_buffer.py"], check=False)
subprocess.run(["python3", "./GAW/13_scripts/check_ist_soll.py"], check=False)
subprocess.run(["python3", "./GAW/13_scripts/make_project_check.py", ".", "project/00_ACTIVE_WORK/TEMP_PROJECT_CHECK.md"], stdout=subprocess.DEVNULL, check=False)
print("=" * 60)
print(f"  STEP #{actual:03d} ABGESCHLOSSEN | DRAG & DROP (project/00_ACTIVE_WORK/):")
for f in sorted(glob.glob("project/00_ACTIVE_WORK/*")):
    print(f"  - {f}")
print("=" * 60)
sys.exit(res.returncode)
