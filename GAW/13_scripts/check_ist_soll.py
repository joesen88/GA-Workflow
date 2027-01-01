#!/usr/bin/env python3
import glob, re
from pathlib import Path

rows, diffs = [], []
pillars = sorted(Path(p).stem for p in glob.glob("project/src/V*.lean"))
proj_lean = Path("Project.lean").read_text(encoding="utf-8") if Path("Project.lean").exists() else ""
miss_imp = [m for m in pillars if f"import {m}" not in proj_lean]
rows.append(("1. Saeulen <-> Project.lean", f"{len(pillars)} Saeulen", f"{len(pillars)-len(miss_imp)} importiert", "OK" if not miss_imp else "ABWEICHUNG"))
for m in miss_imp: diffs.append(f"Fehlender Import: `{m}`")

decl_re = re.compile(r"^(def|structure|inductive|theorem)\s+([A-Za-z0-9_]+)", re.M)
ast_syms = [m.group(2) for p in sorted(glob.glob("project/src/V*.lean")) for m in decl_re.finditer(Path(p).read_text(encoding="utf-8"))]
idx_txt = Path("project/4_CODE_INDEX_HANDOFF.md").read_text(encoding="utf-8") if Path("project/4_CODE_INDEX_HANDOFF.md").exists() else ""
miss_reg = [s for s in ast_syms if f"**`{s}`**" not in idx_txt]
rows.append(("2. AST <-> 4_CODE_INDEX_HANDOFF", f"{len(ast_syms)} Symbole", f"{len(ast_syms)-len(miss_reg)} erfasst", "OK" if not miss_reg else "ABWEICHUNG"))
for s in miss_reg: diffs.append(f"Fehlt in 4_CODE_INDEX_HANDOFF: `{s}`")

rm = sorted(glob.glob("project/*ROADMAP*.md"))
ro = len(re.findall(r"###\s*\[ \]\s*AP", Path(rm[-1]).read_text(encoding="utf-8"))) if rm else 0
rd = len(re.findall(r"###\s*\[x\]\s*AP", Path(rm[-1]).read_text(encoding="utf-8"))) if rm else 0
rows.append(("3. Roadmap Arbeitspakete", f"Done:{rd} / Offen:{ro}", f"Gesamt:{rd+ro} APs", "OK"))

drafts = [p for pat in ["project/**/*_drf.*", "project/**/*.draft", "GAW/**/*_drf.*", "GAW/**/*.draft"] for p in glob.glob(pat, recursive=True) if "trash_quarantine" not in p]
rows.append(("4. Offene Entwuerfe (*_drf.*)", "0 offene Drafts", f"{len(drafts)} gefunden", "OK" if not drafts else "OFFEN"))
for d in drafts: diffs.append(f"Offener Entwurf: `{d}`")

errs = {re.search(r"err_(\d+)", p).group(1) for p in glob.glob("project/logs/error_log/**/err_*.log", recursive=True) if re.search(r"err_(\d+)", p)}
decs = {re.search(r"dec_(\d+)", p).group(1) for p in glob.glob("project/logs/decision_log/**/dec_*.md", recursive=True) if re.search(r"dec_(\d+)", p)}
unlogged = sorted(errs - decs)
act = Path("project/00_ACTIVE_WORK/0_LAST_ERROR.md").exists()
rows.append(("5. Error-Logs <-> Decisions", f"{len(errs)} Err (0 aktiv)", f"{len(decs)} Dec", "OK" if (not unlogged and not act) else "ABWEICHUNG"))
if act: diffs.append("Aktiver Fehler in `project/00_ACTIVE_WORK/0_LAST_ERROR.md`")
for u in unlogged: diffs.append(f"Fehler ohne Decision: `err_{u}`")

blk = ["<!-- IST_SOLL_START -->",
       "## 3. Automatischer IST-vs.-SOLL-Abgleich",
       f"- **Gesamtstatus:** `{'0 ABWEICHUNGEN (IST == SOLL)' if not diffs else f'{len(diffs)} ABWEICHUNG(EN)'}`\n",
       "| Pruefachse | SOLL | IST | Status |", "| :--- | :--- | :--- | :--- |"]
blk += [f"| {a} | {s} | {i} | **{st}** |" for a, s, i, st in rows]
if diffs:
    blk += ["\n### Offene Abweichungen"] + [f"- {d}" for d in diffs]
blk.append("<!-- IST_SOLL_END -->")
block_txt = "\n".join(blk)

for ist_p in sorted(glob.glob("project/*ISTSTAND.md")):
    txt = Path(ist_p).read_text(encoding="utf-8")
    txt = re.sub(r"<!-- IST_SOLL_START -->.*?<!-- IST_SOLL_END -->", block_txt, txt, flags=re.S) if "<!-- IST_SOLL_START -->" in txt else txt.rstrip() + "\n\n" + block_txt + "\n"
    Path(ist_p).write_text(txt, encoding="utf-8")
print(f">>> ISTSTAND.md (IST-vs-SOLL) AKTUALISIERT: {len(diffs)} Abweichungen <<<")
