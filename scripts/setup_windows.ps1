$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

$apps = @("app1", "app2", "app3", "app4", "app5")
foreach ($app in $apps) {
    $venv = "venv_$app"
    if (-not (Test-Path $venv)) {
        Write-Host "Creating $venv"
        py -3 -m venv $venv
    }
    $python = Join-Path $root "$venv\Scripts\python.exe"
    & $python -m pip install --upgrade pip
    & $python -m pip install -r "apps/$app/requirements.txt"
    & $python -m pip install -e "./shared"
}
Write-Host "Setup complete. Start each service in a separate terminal using scripts/run_appN.ps1."
