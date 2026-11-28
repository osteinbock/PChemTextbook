# Gate of a German build (checkers): run after build_de.ps1 with the same -Chapters or -Book.
#   .\gate_de.ps1 -Chapters 10        .\gate_de.ps1 -Book        (-Job <name> as given to build_de.ps1)
# Checks, each with its evidence file in build\gate\<job>\:
#   1. veraPDF PDF/UA-2 of the print PDF, and its /Lang (must be de-DE)
#   2. axe-core 4.14 (tools/axe, read only): every HTML page at 320 and 1000 px, details closed and
#      open (WCAG 2.1 A/AA and best practice): 0 violations; needs the project's static server on
#      port 8770 (.claude/launch.json "static"; started here if it is not running)
#   3. reflow at 320 px (tools/v2_reflow_check.py, read only): no page wider than the screen
#   4. numbers: every \val key of the English in the German, no number typed by hand, no decimal
#      point (tools/numbers_de.py)
#   5. the list of English fallbacks (build\gen\fallbacks_<job>.txt): the final book must have none
# Exit code 1 if any check fails.
param([string]$Chapters = '', [switch]$Book, [switch]$NoAxe, [switch]$NoReflow, [string]$Job = '')
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$root = (Resolve-Path ..\..).Path
$list = @($Chapters -split '[,\s]+' | Where-Object { $_ -ne '' } | ForEach-Object { [int]$_ })
if ($Book -eq ($list.Count -gt 0)) { throw 'give either -Book or -Chapters N[,M...]' }
if ($Book) { $base = 'de_book'; $pdf = 'de_book_print.pdf'; $html = 'build\html'; $prefixes = @('ch') }
else {
  $base = 'de_ch' + (($list | ForEach-Object { '{0:D2}' -f $_ }) -join '_')
  $pdf = "$base.pdf"; $html = "build\html_$($base.Substring(3))"
  $prefixes = @($list | ForEach-Object { 'ch{0:D2}' -f $_ })
}
if ($Job) { $base = $Job; $pdf = "$Job.pdf"; $html = "build\html_$Job" }
$out = "build\gate\$base"; New-Item -ItemType Directory -Force $out | Out-Null
$fail = @()

# 1. veraPDF and the document language
$env:JAVA_HOME = "$OpchemTools\jre21\jdk-21.0.13+9-jre"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
$v = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text $pdf 2>nul"
$v | Set-Content "$out\verapdf.txt"
Write-Host "veraPDF: $v"
if (-not ($v -match '^PASS')) { $fail += 'veraPDF' }
$lang = python -I -c "import sys, pypdf; print(pypdf.PdfReader(sys.argv[1]).trailer['/Root'].get('/Lang', 'none'))" $pdf
Write-Host "PDF /Lang: $lang"
if ($lang -ne 'de-DE') { $fail += "PDF /Lang $lang" }

# 2. axe-core over HTTP (headless Chrome)
if (-not $NoAxe) {
  try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8770/ | Out-Null }
  catch { Start-Process -WindowStyle Hidden python -ArgumentList '-m', 'http.server', '8770', '--bind', '127.0.0.1', '--directory', $root; Start-Sleep 2 }
  Copy-Item "$root\tools\axe\axe.min.js" $html
  $url = 'http://localhost:8770/translations/de/' + ($html -replace '\\', '/') + '/index.html'
  node "$root\tools\axe\headless_axe.mjs" $url "$root\tools\axe\audit_all.js" "$out\axe.json" | Select-Object -Last 3
  Remove-Item "$html\axe.min.js"
  $axe = Get-Content "$out\axe.json" -Raw | ConvertFrom-Json
  Write-Host "axe: $($axe.runs) runs, $(@($axe.viol).Count) violations, $(@($axe.overflow).Count) pages wider than 320 px"
  if (@($axe.viol).Count -or @($axe.overflow).Count) { $fail += 'axe'; $axe.viol | Select-Object -First 20 }
}

# 3. reflow at 320 px
if (-not $NoReflow) {
  python -I "$root\tools\v2_reflow_check.py" $html --json "$out\reflow.json" > "$out\reflow.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'reflow' }
  Get-Content "$out\reflow.txt" | Select-Object -Last 3
}

# 4. numbers through \val
python -I tools\numbers_de.py @prefixes > "$out\numbers.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbers'; Get-Content "$out\numbers.txt" | Select-String -Pattern '^FAIL' -Context 0,3 }
Get-Content "$out\numbers.txt" | Select-Object -Last 1

# 5. English fallbacks
$fb = Get-Content "build\gen\fallbacks_$base.txt"
Copy-Item "build\gen\fallbacks_$base.txt" "$out\fallbacks.txt"
Write-Host "English fallbacks: $(@($fb).Count)"
if ($Book -and @($fb).Count) { $fail += 'English fallbacks' }

if ($fail.Count) { Write-Host "GATE FAILED: $($fail -join ', ')"; exit 1 }
Write-Host "GATE PASSED ($base)"
