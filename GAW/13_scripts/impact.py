#!/usr/bin/env python3
import re
import sys
from ganders_meta import load_pillars

if len(sys.argv) < 2:
    print("Nutzung: python3 GAW/13_scripts/impact.py <SymbolName>")
    sys.exit(1)

target = sys.argv[1]
pillars = load_pillars()

all_decls = {}
for p in pillars:
    for d in p["decls"]:
        all_decls[d["name"]] = d

if target not in all_decls:
    print(f"Symbol '{target}' nicht in project/src/V*.lean gefunden.")
    sys.exit(1)

# Baue gerichteten Abhängigkeitsgraph: sym -> direkte Verwender (in derselben & späteren Säulen)
mod_rank = {p["mod"]: i for i, p in enumerate(pillars)}
uses = {name: set() for name in all_decls}

for p in pillars:
    # Zerlege jede Datei in Blöcke pro Deklaration
    decls = p["decls"]
    for idx, d in enumerate(decls):
        start = d["line"]
        end = decls[idx + 1]["line"] - 1 if idx + 1 < len(decls) else len(p["lines"])
        body = "\n".join(
            ln for ln in p["lines"][start:end] if not ln.lstrip().startswith("--")
        )
        for cand, cinfo in all_decls.items():
            if cand != d["name"] and mod_rank[cinfo["mod"]] <= mod_rank[p["mod"]]:
                if re.search(r"\b" + re.escape(cand) + r"\b", body):
                    uses[cand].add(d["name"])

# Rekursive Hülle (BFS)
visited = set()
queue = [target]
while queue:
    curr = queue.pop(0)
    for nxt in sorted(uses.get(curr, [])):
        if nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

origin = all_decls[target]
print(f"=== Impact-Analyse für `{target}` ({origin['mod']}:{origin['line']}) ===")
print(f"Signatur: {origin['sig']}\n")
if not visited:
    print("Keine nachgelagerten Abhängigkeiten gefunden.")
else:
    print(f"Direkt & indirekt betroffene Symbole ({len(visited)}):")
    for p in pillars:
        hits = [d for d in p["decls"] if d["name"] in visited]
        if hits:
            print(f"\n  [{p['mod']}]")
            for h in hits:
                print(f"    - {h['kind']} {h['name']} (Zeile {h['line']})")
