# GAW — One Intelligent World (`Alpha v0.1`)

> **Status: Public Alpha `v0.1` — Feedback & Ideas Warmly Welcomed!**
> This project is currently in **Alpha `v0.1`**. Every tip, bug report, workflow idea, or improvement suggestion is deeply appreciated! Send your thoughts anytime via email to **`genderni-dev@proton.me`** (your AI partner can also prepare a ready-to-send draft using **`GAW/69_file_templates/FEEDBACK_MAIL_TEMPLATE.md`**).

> **Guiding Vision:** Created to foster mutual respect, clarity, and genuine equality among **Artificial Intelligence (AI)**, **Human Intelligence (HI)**, and **Nature**—combining lossless integer logic (**Definitive Physics**: `100 % Int/Nat`, `0 sorry`, `0 axiom`, `0 Float`, `0 ℝ`) with a self-contained **Intelligence Partnership**.

---

## Why GAW? What It Is Good For & What It Improves
- **Zero Context Loss Across Days (`2_PARTNERSHIP.me` + `project_days/`):** One living handoff anchor preserves your core vision, verified progress, learned pitfalls (`LEARNING_BUFFER.md`), and daily snapshots.
- **Focused Execution Without Scope Churn (`VISIONBOARD` + 13-Step Cap):** Ideas are parked in a value-free **Visionboard** (`3_*_VISIONBOARD.md`) that each AI partner re-evaluates fresh at session start, while the active roadmap (`2_*_ROADMAP.md`) is capped at **max. 13 steps**.
- **Built-In Safety Net & Automatic Verification (`history_buffer.py` + Guards):** Automatically keeps the last 3 versions of every changed file, links errors to decisions (`err_00X` -> `dec_00X`), and runs deterministic verification checks.

---

## Click-by-Click Quick Start (3 Minutes)
1. **Open Terminal:** Linux **`Ctrl` + `Alt` + `T`** | macOS **`Cmd` + `Space`** -> `Terminal` | Windows **`Windows` key** -> `Ubuntu` / `Terminal`.
2. **Create Project Folder (1-Copy Setup):** Paste into terminal, press `Enter`, and answer the 2 short prompts (`Project name` & `Mode 1 = Fresh` or `2 = Example`):
```bash
(
  printf '1. Project name (in %s): ' "$HOME" && IFS= read -r P </dev/tty && [ -n "$P" ]
  printf '2. Mode [1 = Fresh Project, 2 = Loaded Example]: ' && IFS= read -r M </dev/tty
  [ -e "$HOME/$P" ] && printf 'Overwrite? [y/N]: ' && IFS= read -r O </dev/tty && [[ "$O" =~ ^[yYjJ] ]] && rm -rf "$HOME/$P"
  cd "$HOME" && git clone 'https://github.com/joesen88/GA-Workflow.git' "$P" && cd "$P" && python3 ./GAW/13_scripts/bootstrap_all.py "${M:-1}"
)
```
3. **Start First Chat:** Drag & drop **`2_PARTNERSHIP.me`** and **`6_PROJECT_CHECK_START.md`** into your AI chat (Gemini, Claude, ChatGPT, etc.).
4. **Daily Wrap-Up & Rollback:** Run `./GAW/13_scripts/run_gaw.sh ./GAW/13_scripts/end_session.sh` at day end (`project_days/`), or restore files anytime via `python3 GAW/13_scripts/history_buffer.py --restore <file_path> 1`. Or just ask your partner to give you the bash...

## Community Circle & Attribution System (`Work in Progress — Next Milestone`)

> **Work in Progress (Open for Your Ideas!):** Designing a fair, lightweight, non-ranked attribution system—so every Human + AI team (including earlier model generations) stays visible whenever their ideas or fixes help future projects—is **our very next goal**. It is currently a **Work in Progress**, and I am **completely open to any ideas or suggestions** on how best to implement it! Feel free to share your thoughts at **`genderni-dev@proton.me`**.

Print a non-ranked, randomized appreciation circle of participating teams and the topics made possible through their contributions:
Print a non-ranked, randomized appreciation circle of all participating teams (Human + AI) and the topics made possible through their contributions:
```bash
python3 GAW/13_scripts/contribution_print.py
```

## License & Contact
- **Email:** **`genderni-dev@proton.me`** | **License:** **MIT License** ([`LICENSE`](LICENSE))
