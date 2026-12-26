$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$python = Join-Path $root "venv_app1\Scripts\python.exe"
& $python -m uvicorn apps.app1.main:app --host 127.0.0.1 --port 8001 --reload
