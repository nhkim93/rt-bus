param(
  [string]$LogDir = ".ci-logs"
)

$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$resolvedLogDir = Join-Path $repoRoot $LogDir
New-Item -ItemType Directory -Force $resolvedLogDir | Out-Null

$psExe = if (Get-Command pwsh -ErrorAction SilentlyContinue) {
  "pwsh"
} else {
  "powershell"
}

$steps = @(
  @{
    Name = "code-style-check"
    FilePath = $psExe
    Arguments = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "scripts/code-style.ps1", "-Mode", "check")
  },
  @{
    Name = "contract-tests"
    FilePath = $psExe
    Arguments = @("-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "scripts/run-contract-tests.ps1")
  },
  @{
    Name = "unit-tests"
    FilePath = "python"
    Arguments = @("-m", "unittest", "discover", "-s", "tests/unit", "-p", "test_*.py", "-v")
  }
)

$failed = $false
$summary = @()

foreach ($step in $steps) {
  $name = $step.Name
  $logPath = Join-Path $resolvedLogDir "$name.log"
  $stdoutPath = Join-Path $resolvedLogDir "$name.stdout.tmp"
  $stderrPath = Join-Path $resolvedLogDir "$name.stderr.tmp"
  Write-Host "==> Running $name"

  $process = Start-Process `
    -FilePath $step.FilePath `
    -ArgumentList $step.Arguments `
    -NoNewWindow `
    -Wait `
    -PassThru `
    -RedirectStandardOutput $stdoutPath `
    -RedirectStandardError $stderrPath
  $exitCode = $process.ExitCode

  $logLines = @()
  if (Test-Path $stdoutPath) {
    $logLines += Get-Content -Path $stdoutPath
  }
  if (Test-Path $stderrPath) {
    $logLines += Get-Content -Path $stderrPath
  }
  if ($logLines.Count -gt 0) {
    $logLines | Tee-Object -FilePath $logPath
  } else {
    "" | Set-Content -Encoding UTF8 $logPath
  }

  Remove-Item -Force $stdoutPath, $stderrPath -ErrorAction SilentlyContinue

  if ($exitCode -eq 0) {
    $summary += "PASS $name"
  } else {
    $summary += "FAIL $name (exit: $exitCode)"
    $failed = $true
  }
}

$summaryPath = Join-Path $resolvedLogDir "summary.log"
$summary | Set-Content -Encoding UTF8 $summaryPath
$summary | ForEach-Object { Write-Host $_ }

if ($failed) {
  exit 1
}

Write-Host "CI gate passed."
exit 0
