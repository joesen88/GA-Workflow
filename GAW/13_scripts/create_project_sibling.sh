#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Nutzung: ./GAW/13_scripts/create_project_sibling.sh <projektname> <lean|general> [Prefix z.B. V1]"
  exit 1
fi

NAME="$1"
MODE="$2"
PFX="${3:-V1}"
RAW_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
PARENT_DIR="$(dirname "$RAW_DIR")"
TARGET="$PARENT_DIR/$NAME"

if [ -e "$TARGET" ]; then
  echo "FEHLER: Zielordner '$TARGET' existiert bereits!"
  exit 1
fi

if [ "$MODE" != "lean" ] && [ "$MODE" != "general" ]; then
  echo "FEHLER: Modus muss 'lean' oder 'general' sein (erhalten: '$MODE')."
  exit 1
fi

mkdir -p "$TARGET"/{GAW/01_structure,project,project/logs/audit_log,project/change_log,project/detail_error,project/error_log} \
         "$TARGET"/{project/logs/audit_log,project/change_log,project/detail_error,project/error_log}/archiv \
         "$TARGET"/project/legacy

cp -r "$RAW_DIR/GAW/01_structure/." "$TARGET/GAW/01_structure/"
cp -f "$RAW_DIR"/{LICENSE,README.md,.gitignore,snap.sh} "$TARGET/"

for tpl in ISTSTAND.md ROADMAP_20_STEPS.md ZIEL_KONTROLLE.md PROJEKTBOARD_IDEEN.md PROMPT_LOG.md; do
  if [ -f "$TARGET/GAW/69_file_templates/$tpl" ]; then
    cp -f "$TARGET/GAW/69_file_templates/$tpl" "$TARGET/project/${PFX}_${tpl}"
  fi
done

if [ "$MODE" = "lean" ]; then
  mkdir -p "$TARGET/project/src"
  [ -f "$RAW_DIR/lean-toolchain" ] && cp -f "$RAW_DIR/lean-toolchain" "$TARGET/"
  if [ -f "$RAW_DIR/lakefile.toml" ]; then
    sed 's/ganders/project/g; s/Ganders/Project/g' "$RAW_DIR/lakefile.toml" > "$TARGET/lakefile.toml"
  fi
  echo "-- Wurzel-Importdatei (wird automatisch durch GAW/13_scripts/new_pillar.py befuellt)" > "$TARGET/lakefile.toml"
  rm -f "$TARGET/GAW/13_scripts/verify_general.sh"
else
  mkdir -p "$TARGET/project/work"
  rm -f "$TARGET/GAW/13_scripts/"{verify_architecture.sh,new_pillar.py,update_registry.py,impact.py,make_handoff.py,ganders_meta.py}
fi

chmod +x "$TARGET"/GAW/13_scripts/*.sh "$TARGET"/GAW/13_scripts/*.py 2>/dev/null || true
echo ">>> NEUES GAW-PROJEKT ($MODE) ERSTELLT NEBEN ROHLING: $TARGET (Prefix: $PFX) <<<"
