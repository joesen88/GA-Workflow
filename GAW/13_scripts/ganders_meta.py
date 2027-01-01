import glob
import os
import re

DECL_RE = re.compile(r"^(def|structure|inductive|theorem)\s+([A-Za-z0-9_]+)")

def load_pillars():
    files = sorted(glob.glob("project/src/V*.lean"))
    pillars = []
    for path in files:
        mod = os.path.splitext(os.path.basename(path))[0]
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        code_lines = [ln for ln in lines if not ln.lstrip().startswith("--")]
        decls = []
        for lineno, line in enumerate(lines, start=1):
            m = DECL_RE.match(line)
            if m:
                decls.append({
                    "mod": mod,
                    "line": lineno,
                    "kind": m.group(1),
                    "name": m.group(2),
                    "sig": line.strip(),
                })
        pillars.append({
            "path": path,
            "mod": mod,
            "lines": lines,
            "code_only": "\n".join(code_lines),
            "decls": decls,
        })
    return pillars
