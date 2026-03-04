param(
  [ValidateSet("check", "fix")]
  [string]$Mode = "check"
)

$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

$excludedDirs = @(
  ".git",
  "node_modules",
  ".venv",
  "venv",
  "dist",
  "build",
  "coverage",
  "tmp",
  "temp"
)

$includeExtensions = @(
  ".md",
  ".json",
  ".yml",
  ".yaml",
  ".ps1",
  ".txt",
  ".ts",
  ".tsx",
  ".js",
  ".jsx",
  ".py",
  ".sh"
)

$includeNames = @(
  ".editorconfig",
  ".gitattributes",
  ".gitignore",
  ".env.example"
)

function Is-TargetFile {
  param([System.IO.FileInfo]$File)

  if ($includeNames -contains $File.Name) {
    return $true
  }

  return $includeExtensions -contains $File.Extension
}

function Normalize-Text {
  param(
    [string]$Text,
    [string]$Path
  )

  $normalized = $Text -replace "`r`n", "`n" -replace "`r", "`n"

  # Keep Markdown trailing spaces because they can be intentional line breaks.
  if (-not $Path.EndsWith(".md")) {
    $normalized = [Regex]::Replace($normalized, "[ \t]+(?=`n)", "")
  }

  if ($normalized.Length -gt 0 -and -not $normalized.EndsWith("`n")) {
    $normalized += "`n"
  }

  return $normalized
}

$targets = Get-ChildItem -Path $repoRoot -File -Recurse | Where-Object {
  $relative = $_.FullName.Substring($repoRoot.Length).TrimStart('\', '/')
  foreach ($dir in $excludedDirs) {
    if ($relative.StartsWith("$dir\") -or $relative.StartsWith("$dir/")) {
      return $false
    }
  }
  return (Is-TargetFile -File $_)
}

$changedFiles = @()

foreach ($file in $targets) {
  $raw = Get-Content -Path $file.FullName -Raw -Encoding UTF8
  $normalized = Normalize-Text -Text $raw -Path $file.FullName

  if ($raw -ne $normalized) {
    $changedFiles += $file.FullName
    if ($Mode -eq "fix") {
      Set-Content -Path $file.FullName -Value $normalized -Encoding UTF8 -NoNewline
    }
  }
}

if ($Mode -eq "check") {
  if ($changedFiles.Count -gt 0) {
    Write-Host "Code style check failed. Files requiring formatting:"
    $changedFiles | ForEach-Object { Write-Host " - $_" }
    exit 1
  }

  Write-Host "Code style check passed."
  exit 0
}

Write-Host "Code style fix completed. Updated files: $($changedFiles.Count)"
exit 0
