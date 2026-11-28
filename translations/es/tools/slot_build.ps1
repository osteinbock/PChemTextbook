# Orchestrator helper: wait for a free build slot (slot5..slot6, the orchestrator's own), build and gate one chapter, release the slot.
#   .\tools\slot_build.ps1 -Chapter 06 -Job es_tr06      (run from translations\es)
param([string]$Chapter, [string]$Job)
$locks = Join-Path $PSScriptRoot '..\build\locks'
$slot = $null
while (-not $slot) {
  foreach ($n in 1..6) {
    $d = Join-Path $locks "slot$n"
    try { New-Item -ItemType Directory -Path $d -ErrorAction Stop | Out-Null; $slot = $d; break } catch {}
  }
  if (-not $slot) { Start-Sleep -Seconds 60 }
}
"slot: $slot  $(Get-Date -Format HH:mm)"
try {
  Set-Location (Join-Path $PSScriptRoot '..')
  .\build_es.ps1 -Chapters $Chapter -Job $Job *> "build\${Job}_build.txt"
  "build exit $LASTEXITCODE $(Get-Date -Format HH:mm)"
  .\gate_es.ps1 -Chapters $Chapter -Job $Job *> "build\${Job}_gate.txt"
  "gate exit $LASTEXITCODE $(Get-Date -Format HH:mm)"
  Get-Content "build\${Job}_gate.txt" -Tail 12
} finally {
  Remove-Item $slot -Force -Recurse
}
