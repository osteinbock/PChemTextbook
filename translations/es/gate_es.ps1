# Gate of a Spanish build (checkers): run after build_es.ps1 with the same -Sections or -Chapters
# (and -Comma, -Job). Adapted from the German gate_de.ps1 by the build agent, 2026-11-23.
#   .\gate_es.ps1 -Sections 10.4,14.1,25.1      .\gate_es.ps1 -Sections 10.4 -Comma
# Checks, each with its evidence file in <build>\gate\<job>\:
#   1. veraPDF PDF/UA-2 of the print PDF, and its /Lang (strings_es.LANG_PDF, "es")
#   2. axe-core 4.14 (tools/axe, read only): every HTML page at 320 and 1000 px, details closed and
#      open (WCAG 2.1 A/AA and best practice): 0 violations; needs the project's static server on
#      port 8770 (started here if it is not running)
#   3. reflow at 320 px (tools/v2_reflow_check.py, read only): no page wider than the screen
#   4. numbers: every \val key of the English in the Spanish, no number typed that the English does
#      not type, no typed decimal comma; in a comma build no bare decimal point (tools/numbers_es.py);
#      4b, point build only: no digit group printed with a comma, 15,000 (tools/digit_groups_es.py)
#   5. numbering: every label prints the English book's number (tools/labels_es.py)
#   6. English fallbacks (<build>\gen\fallbacks_<job>.txt): any fallback fails the gate, in every
#      build, sections and chapters included (OS, 2026-11-24: in the pilot the openers of Chapters 14
#      and 25 stayed English, were listed as fallbacks, and the gate passed)
#   7. English left in the output (tools/english_left.py; english_left.txt): PDF text per page, HTML
#      text, long descriptions, alt texts; a segment with three or more English function words, or a
#      verbatim title of the English book; \en{} / lang="en" text skipped; fails on any hit not on the
#      reviewed allowlist checks\english_allow.txt
# Exit code 1 if any check fails.
#   .\gate_es.ps1 -Book                         the whole book (es_book_print.pdf, build\html\): every check
#                                               over every page; -Book -Sections 14.1,25.1 for the book test
param([string]$Sections = '', [string]$Chapters = '', [switch]$Book, [switch]$Comma, [switch]$NoAxe, [switch]$NoReflow,
      [string]$Job = '')
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$root = (Resolve-Path ..\..).Path
if ($Comma) { $env:OPCHEM_ES_COMMA = '1'; $B = 'build_comma' } else { Remove-Item Env:OPCHEM_ES_COMMA -ErrorAction SilentlyContinue; $B = 'build' }
$env:PYTHONIOENCODING = 'utf-8'
$secs = @($Sections -split '[,\s]+' | Where-Object { $_ -ne '' })
$chaps = @($Chapters -split '[,\s]+' | Where-Object { $_ -ne '' } | ForEach-Object { [int]$_ })
if ($secs.Count -and $chaps.Count) { throw 'give -Sections or -Chapters, not both' }
if (-not $Book -and -not $secs.Count -and -not $chaps.Count) { throw 'give -Sections N.S[,N.S...], -Chapters N[,M...] or -Book' }
if ($Book -and -not $secs.Count -and -not $chaps.Count) {
  # every Spanish source file: chapters and front matter
  $base = 'es_book'; $prefixes = @('ch', 'frontmatter')
} elseif ($secs.Count) {
  $stems = @($secs | ForEach-Object { $p = $_ -split '\.'; 'ch{0:D2}_{1:D2}' -f [int]$p[0], [int]$p[1] })
  $base = 'es_' + (($stems | ForEach-Object { $_.Substring(2) }) -join '_')
  # the section files and the chapter openers
  $prefixes = @($stems) + @($stems | ForEach-Object { $_.Substring(0, 4) + '_opener' } | Select-Object -Unique)
} else {
  $base = 'es_ch' + (($chaps | ForEach-Object { '{0:D2}' -f $_ }) -join '_')
  $prefixes = @($chaps | ForEach-Object { 'ch{0:D2}_' -f $_ })
}
if ($Book -and ($secs.Count -or $chaps.Count)) {
  $base = 'es_book_' + $base.Substring(3)
  if ($secs.Count) { $prefixes += 'frontmatter' }
}
if ($Comma) { $base += '_comma' }
if ($Job) { $base = $Job }
$pdf = "$base.pdf"; $html = "$B\html_$base"; $auxjob = $base
if ($Book -and -not $secs.Count -and -not $chaps.Count -and -not $Job) { $pdf = "$($base)_print.pdf"; $html = "$B\html"; $auxjob = "$($base)_print" }
$out = "$B\gate\$base"; New-Item -ItemType Directory -Force $out | Out-Null
$fail = @()

# 1. veraPDF and the document language
$env:JAVA_HOME = "$OpchemTools\jre21\jdk-21.0.13+9-jre"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
$v = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text $pdf 2>nul"
$v | Set-Content "$out\verapdf.txt"
Write-Host "veraPDF: $v"
if (-not ($v -match '^PASS')) { $fail += 'veraPDF' }
$want = python -I -c "import sys; sys.path.insert(0, '.'); import strings_es; print(strings_es.LANG_PDF)"
$lang = python -I -c "import sys, pypdf; print(pypdf.PdfReader(sys.argv[1]).trailer['/Root'].get('/Lang', 'none'))" $pdf
Write-Host "PDF /Lang: $lang"
if ($lang -ne $want) { $fail += "PDF /Lang $lang" }

# 2. axe-core over HTTP (headless Chrome)
if (-not $NoAxe) {
  try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8770/ | Out-Null }
  catch { Start-Process -WindowStyle Hidden python -ArgumentList '-m', 'http.server', '8770', '--bind', '127.0.0.1', '--directory', $root; Start-Sleep 2 }
  Copy-Item "$root\tools\axe\axe.min.js" $html
  $url = 'http://localhost:8770/translations/es/' + ($html -replace '\\', '/') + '/index.html'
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

# 4. numbers through \val (Spanish source files of the build; none while all are English fallbacks)
$nopts = @(); if ($Comma) { $nopts += '--comma' }
python -I tools\numbers_es.py @nopts @prefixes > "$out\numbers.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbers'; Get-Content "$out\numbers.txt" | Select-String -Pattern '^FAIL' -Context 0,3 }
Get-Content "$out\numbers.txt" | Select-Object -Last 1

# 4b. digit groups in the printed text (decimal-point build only; build_flags B1, 2026-11-25):
#     no 15,000 on any page (R14: groups take a thin space); tools/digit_groups_es.py, digit_groups.txt
if (-not $Comma) {
  python -I tools\digit_groups_es.py $pdf > "$out\digit_groups.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'digit groups'; Get-Content "$out\digit_groups.txt" | Select-Object -First 15 }
  Get-Content "$out\digit_groups.txt" | Select-Object -Last 1
}

# 5. numbering as in the English book
python -I tools\labels_es.py $base --aux $auxjob > "$out\labels.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbering'; Get-Content "$out\labels.txt" | Select-Object -First 10 }
Get-Content "$out\labels.txt" | Select-Object -Last 1

# 6. English fallbacks
$fb = Get-Content "$B\gen\fallbacks_$base.txt"
Copy-Item "$B\gen\fallbacks_$base.txt" "$out\fallbacks.txt"
Write-Host "English fallbacks: $(@($fb).Count) (sources $(@($fb | Where-Object { $_ -like 'source*' }).Count), figures $(@($fb | Where-Object { $_ -like 'figure*' }).Count), figure texts $(@($fb | Where-Object { $_ -like 'values*' }).Count))"
if (@($fb | Where-Object { "$_".Trim() -ne '' }).Count) { $fail += 'English fallbacks'; $fb | Select-Object -First 20 }

# 7. English left in the PDF and the HTML (allowlist: checks\english_allow.txt)
$hdir = if (Test-Path $html) { $html } else { '-' }
python -I tools\english_left.py $pdf $hdir --allow checks\english_allow.txt > "$out\english_left.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'English left'; Get-Content "$out\english_left.txt" | Select-String -Pattern '^ENGLISH LEFT' | Select-Object -First 15 }
Get-Content "$out\english_left.txt" | Select-Object -Last 1

if ($fail.Count) { Write-Host "GATE FAILED: $($fail -join ', ')"; exit 1 }
Write-Host "GATE PASSED ($base)"
