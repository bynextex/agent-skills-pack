param(
  [string]$TargetDir = "$env:USERPROFILE\.agents\skills"
)

$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/bynextex/agent-skills-pack.git"
$TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("agent-skills-pack-" + [System.Guid]::NewGuid().ToString("N"))

try {
  Write-Host "Cloning agent-skills-pack..."
  git clone --depth 1 $RepoUrl $TmpDir | Out-Null

  New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
  Get-ChildItem -Path (Join-Path $TmpDir "plugin\skills") -Directory | ForEach-Object {
    $dest = Join-Path $TargetDir $_.Name
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force $_.FullName $dest
    Write-Host "Installed skill: $($_.Name) -> $dest"
  }

  Write-Host "Done! All skills installed to $TargetDir"
} finally {
  if (Test-Path $TmpDir) { Remove-Item -Recurse -Force $TmpDir }
}
