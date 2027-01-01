# GAW — 1-Copy Terminal Setup (`Alpha v0.1`)

```bash
(
  printf '1. Project name (in %s): ' "$HOME" && IFS= read -r P </dev/tty && [ -n "$P" ]
  printf '2. Mode [1 = Fresh Project, 2 = Loaded Example]: ' && IFS= read -r M </dev/tty
  [ -e "$HOME/$P" ] && printf 'Overwrite? [y/N]: ' && IFS= read -r O </dev/tty && [[ "$O" =~ ^[yYjJ] ]] && rm -rf "$HOME/$P"
  cd "$HOME" && git clone 'https://github.com/joesen88/GA-Workflow.git' "$P" && cd "$P" && python3 ./GAW/13_scripts/bootstrap_all.py "${M:-1}"
)
```
