#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

for app in app1 app2 app3 app4 app5; do
  venv="venv_${app}"
  if [ ! -d "$venv" ]; then
    python3 -m venv "$venv"
  fi
  "$venv/bin/python" -m pip install --upgrade pip
  "$venv/bin/python" -m pip install -r "apps/${app}/requirements.txt"
  "$venv/bin/python" -m pip install -e ./shared
done
echo "Setup complete. Start each service in a separate terminal."
