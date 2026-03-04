param()

$ErrorActionPreference = "Stop"

Write-Host "Running RT-BUS contract test suite..."
python -m unittest discover -s tests\contract -p "test_*.py" -v
if ($LASTEXITCODE -ne 0) {
  exit $LASTEXITCODE
}

Write-Host "Contract tests passed."
