#!/usr/bin/env bash
set -euo pipefail
python3 ./GAW/13_scripts/check_ist_soll.py
python3 ./GAW/13_scripts/make_project_check.py . 6_PROJECT_CHECK_START.md
