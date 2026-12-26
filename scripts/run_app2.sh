#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
exec "./venv_app2/bin/python" -m uvicorn apps.app2.main:app --host 127.0.0.1 --port 8002 --reload
