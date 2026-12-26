#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
exec "./venv_app4/bin/python" -m uvicorn apps.app4.main:app --host 127.0.0.1 --port 8004 --reload
