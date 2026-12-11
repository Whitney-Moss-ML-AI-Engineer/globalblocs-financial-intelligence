$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Backend = Join-Path $Root "backend"
$Dist = Join-Path $Root "backend-dist"
py -3.11 -m venv (Join-Path $Root ".venv-build")
$Python = Join-Path $Root ".venv-build\Scripts\python.exe"
& $Python -m pip install --upgrade pip
& $Python -m pip install -r (Join-Path $Backend "requirements.txt")
& $Python -m pytest (Join-Path $Backend "test_risk.py") (Join-Path $Backend "test_expected_return.py") (Join-Path $Backend "test_probability_models.py") (Join-Path $Backend "test_bayesian_models.py")
if (Test-Path $Dist) { Remove-Item $Dist -Recurse -Force }
New-Item -ItemType Directory -Path $Dist | Out-Null
Push-Location $Backend
try { & $Python -m PyInstaller --noconfirm --clean --onefile --name gb-investment-api --distpath $Dist app.py } finally { Pop-Location }
if (-not (Test-Path (Join-Path $Dist "gb-investment-api.exe"))) { throw "Backend packaging failed." }
Write-Host "Created $Dist\gb-investment-api.exe"