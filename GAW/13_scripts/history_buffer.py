#!/usr/bin/env python3
import datetime, glob, hashlib, shutil, sys
from pathlib import Path

BUF = Path("project/logs/history_buffer")
BUF.mkdir(parents=True, exist_ok=True)
SKIP = {".git", ".lake", "__pycache__", "build", "legacy", "project_days", "logs", "00_ACTIVE_WORK"}

def safe_dir(rel: Path) -> Path:
    d = BUF / str(rel).replace("/", "__")
    d.mkdir(parents=True, exist_ok=True)
    return d

def snapshot_all():
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:18]
    saved = 0
    for p in sorted(Path(".").rglob("*")):
        if not p.is_file() or any(part in SKIP for part in p.parts):
            continue
        if p.suffix not in {".lean", ".md", ".me", ".py", ".sh", ".toml"}:
            continue
        d = safe_dir(p)
        copies = sorted(d.glob("*"), key=lambda x: x.stat().st_mtime, reverse=True)
        h_new = hashlib.sha256(p.read_bytes()).hexdigest()
        if copies and hashlib.sha256(copies[0].read_bytes()).hexdigest() == h_new:
            continue
        shutil.copy2(p, d / f"{ts}__{p.name}")
        saved += 1
        copies = sorted(d.glob("*"), key=lambda x: x.stat().st_mtime, reverse=True)
        for old in copies[3:]:
            old.unlink()
    if saved:
        print(f">>> HISTORY-BUFFER: {saved} geaenderte Datei(en) gesichert (max. 3 Versionen/Datei) <<<")

def restore(target: str, back: int = 1):
    d = safe_dir(Path(target))
    copies = sorted(d.glob("*"), key=lambda x: x.stat().st_mtime, reverse=True)
    if len(copies) <= back:
        print(f"FEHLER: Nur {len(copies)} Version(en) fuer '{target}' im Puffer.")
        sys.exit(1)
    shutil.copy2(copies[back], target)
    print(f">>> ROLLBACK ({back} davor): {target} aus {copies[back].name} wiederhergestellt <<<")

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--restore":
        restore(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    else:
        snapshot_all()
