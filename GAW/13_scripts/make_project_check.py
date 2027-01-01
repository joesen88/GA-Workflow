#!/usr/bin/env python3
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
out_rel = sys.argv[2] if len(sys.argv) > 2 else "project/00_ACTIVE_WORK/TEMP_PROJECT_CHECK.md"
out_file = root / out_rel
out_file.parent.mkdir(parents=True, exist_ok=True)
skip_dirs = {".git", ".lake", "__pycache__", "build", "legacy", "project_days", "full_log", "trash_quarantine", "archiv", "detail_error", "history_buffer"}
skip_names = {"7_PROJECT_CHECK.md", "6_PROJECT_CHECK_START.md", "7_PROJECT_CHECK_END.md", "TEMP_PROJECT_CHECK.md"}
skip_exts = {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".zip", ".tar", ".gz", ".olean", ".ilean", ".trace", ".hash"}

files = [
    (p.relative_to(root), p)
    for p in sorted(root.rglob("*"))
    if not any(part in skip_dirs for part in p.relative_to(root).parts)
    and p.is_file() and p.name not in skip_names and not p.name.startswith(".tmp_")
    and p.suffix.lower() not in skip_exts
]

lines = [f"# {out_file.name} — Compact Active Project Snapshot (`{root.name}`)\n", "## 1. Active File Tree\n```text"]
lines += [str(rel) for rel, _ in files]
lines.append("```\n\n## 2. File Contents\n")
for rel, p in files:
    content = p.read_text(encoding="utf-8", errors="replace")
    ext = p.suffix.lstrip(".") or "text"
    lines.append(f"### `{rel}`\n````{ext}\n{content}\n````\n")

out_file.write_text("\n".join(lines), encoding="utf-8")
print(f">>> FERTIG: {out_file} erstellt ({len(files)} Dateien, {out_file.stat().st_size} Bytes) <<<")
