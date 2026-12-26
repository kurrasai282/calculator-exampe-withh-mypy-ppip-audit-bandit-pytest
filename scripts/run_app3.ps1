$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$python = Join-Path $root "venv_app3\Scripts\python.exe"
& $python -m uvicorn apps.app3.main:app --host 127.0.0.1 --port 8003 --reload
