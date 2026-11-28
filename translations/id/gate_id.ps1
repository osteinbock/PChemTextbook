# Gate of an Indonesian build (checkers): run after build_id.ps1 with the same -Pilot, -Sections or
# -Chapters (and -Point/-Comma, -Job). Copied from the Spanish gate_es.ps1 (2026-11-23) and adapted by
# the Indonesian pilot pipeline (ID-P), 2026-11-26.
#   .\gate_id.ps1 -Pilot -Sections 10.4          .\gate_id.ps1 -Pilot -Sections 10.4 -Point
# Checks, each with its evidence file in <build>\gate\<job>\:
#   1. veraPDF PDF/UA-2 of the print PDF, and its /Lang (strings_id.LANG_PDF, "id")
#   2. the PILOT mark (-Pilot and -Book): in the print PDF every watermark text is an artifact and at
#      least one page has it (tools/check_artifact.py all); the cover PDF (cover\cover_id.pdf) passes
#      veraPDF and has its watermark as an artifact; every text color keeps 4.5:1 on the watermark
#      (tools/watermark_contrast.py); the HTML start page has the aria-hidden mark
#   3. axe-core 4.14 (tools/axe, read only): every HTML page at 320 and 1000 px, details closed and
#      open (WCAG 2.1 A/AA and best practice): 0 violations; needs the project's static server on
#      port 8770 (started here if it is not running)
#   4. reflow at 320 px (tools/v2_reflow_check.py, read only): no page wider than the screen
#   5. numbers: every \val key of the English in the Indonesian, no number typed that the English does
#      not type, no typed decimal comma; in a comma build no bare decimal point outside \num/\SI and
#      no typed English thousands group (tools/numbers_id.py); 5b, point build only: no digit group
#      printed with a comma, 15,000 (tools/digit_groups_id.py); 5c, both builds: no grouped four-digit
#      number (1 721) in the HTML, and in the point build no 15,000 there (digit_groups_id.py --html)
#   6. numbering: every label prints the English book's number (tools/labels_id.py)
#   7. English fallbacks (<build>\gen\fallbacks_<job>.txt): any fallback fails the gate (sources,
#      figures, figure texts, strings of strings_id.py still TODO, the English constants page)
#   8. English left in the output (tools/english_left.py; english_left.txt); allowlist
#      checks\english_allow.txt
# Exit code 1 if any check fails.
param([string]$Sections = '', [string]$Chapters = '', [switch]$Book, [switch]$Pilot, [switch]$Point, [switch]$Comma,
      [switch]$NoAxe, [switch]$NoReflow, [string]$Job = '')
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$root = (Resolve-Path ..\..).Path
if ($Point -and $Comma) { throw 'give -Point or -Comma, not both' }
if ($Point) { $env:OPCHEM_ID_MARKER = 'point' } elseif ($Comma) { $env:OPCHEM_ID_MARKER = 'comma' } else { Remove-Item Env:OPCHEM_ID_MARKER -ErrorAction SilentlyContinue }
$env:PYTHONIOENCODING = 'utf-8'
$cfg = (python -I -c "import sys; sys.path.insert(0, '.'); import strings_id as S; print(S.BUILD_DIR, S.MARKER, S.JOB_SUFFIX or '-', S.LANG_PDF, int(S.COMMA), S.WATERMARK_COLOR)") -split ' '
$B = $cfg[0]; $marker = $cfg[1]; $suffix = $(if ($cfg[2] -eq '-') { '' } else { $cfg[2] }); $want = $cfg[3]
$isComma = $cfg[4] -eq '1'; $wmcolor = $cfg[5]
$secs = @($Sections -split '[,\s]+' | Where-Object { $_ -ne '' })
$chaps = @($Chapters -split '[,\s]+' | Where-Object { $_ -ne '' } | ForEach-Object { [int]$_ })
if ($secs.Count -and $chaps.Count) { throw 'give -Sections or -Chapters, not both' }
if ($Pilot -and -not $secs.Count) { throw '-Pilot needs -Sections' }
if (-not $Book -and -not $secs.Count -and -not $chaps.Count) { throw 'give -Pilot -Sections N.S, -Sections N.S[,N.S...], -Chapters N[,M...] or -Book' }
$stems = @($secs | ForEach-Object { $p = $_ -split '\.'; 'ch{0:D2}_{1:D2}' -f [int]$p[0], [int]$p[1] })
if ($Pilot) {
  $base = 'id_pilot'
  $prefixes = @($stems) + @($stems | ForEach-Object { $_.Substring(0, 4) + '_opener' } | Select-Object -Unique) + @('frontmatter')
} elseif ($Book -and -not $secs.Count -and -not $chaps.Count) {
  $base = 'id_book'; $prefixes = @('ch', 'frontmatter')
} elseif ($secs.Count) {
  $base = 'id_' + (($stems | ForEach-Object { $_.Substring(2) }) -join '_')
  $prefixes = @($stems) + @($stems | ForEach-Object { $_.Substring(0, 4) + '_opener' } | Select-Object -Unique)
} else {
  $base = 'id_ch' + (($chaps | ForEach-Object { '{0:D2}' -f $_ }) -join '_')
  $prefixes = @($chaps | ForEach-Object { 'ch{0:D2}_' -f $_ })
}
if ($Book -and -not $Pilot -and ($secs.Count -or $chaps.Count)) {
  $base = 'id_book_' + $base.Substring(3)
  if ($secs.Count) { $prefixes += 'frontmatter' }
}
$base += $suffix
if ($Job) { $base = $Job }
$frame = $Pilot -or $Book
$pdf = "$base.pdf"; $html = "$B\html_$base"; $auxjob = $base
if ($Book -and -not $Pilot -and -not $secs.Count -and -not $chaps.Count -and -not $Job) { $pdf = "$($base)_print.pdf"; $html = "$B\html"; $auxjob = "$($base)_print" }
$out = "$B\gate\$base"; New-Item -ItemType Directory -Force $out | Out-Null
$fail = @()
Write-Host "Indonesian gate $base (decimal marker: $marker; tree $B\)"

# 1. veraPDF and the document language
$env:JAVA_HOME = "$OpchemTools\jre21\jdk-21.0.13+9-jre"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
$v = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text $pdf 2>nul"
$v | Set-Content "$out\verapdf.txt"
Write-Host "veraPDF: $v"
if (-not ($v -match '^PASS')) { $fail += 'veraPDF' }
$lang = python -I -c "import sys, pypdf; print(pypdf.PdfReader(sys.argv[1]).trailer['/Root'].get('/Lang', 'none'))" $pdf
Write-Host "PDF /Lang: $lang"
if ($lang -ne $want) { $fail += "PDF /Lang $lang" }

# 2. the PILOT mark
if ($frame) {
  python -I tools\check_artifact.py $pdf all --color $wmcolor > "$out\pilot_mark.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark (book)' }
  $vc = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text cover\cover_id.pdf 2>nul"
  "cover veraPDF: $vc" | Add-Content "$out\pilot_mark.txt"
  if (-not ($vc -match '^PASS')) { $fail += 'cover veraPDF' }
  python -I tools\check_artifact.py cover\cover_id.pdf 1 --color $wmcolor | Add-Content "$out\pilot_mark.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark (cover)' }
  python -I tools\watermark_contrast.py | Add-Content "$out\pilot_mark.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark contrast' }
  if (Test-Path "$html\index.html") {
    $start = Get-Content "$html\index.html" -Raw -Encoding UTF8
    $ok = $start -match '<div class="pilot-mark" aria-hidden="true"' -and $start -match 'pilot-note|opchemidpilotnote|PILOT'
    "HTML start page: aria-hidden mark $(if ($ok) { 'present' } else { 'MISSING' })" | Add-Content "$out\pilot_mark.txt"
    if (-not $ok) { $fail += 'PILOT mark (HTML)' }
  }
  Get-Content "$out\pilot_mark.txt"
}

# 3. axe-core over HTTP (headless Chrome)
if (-not $NoAxe) {
  try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8770/ | Out-Null }
  catch { Start-Process -WindowStyle Hidden python -ArgumentList '-m', 'http.server', '8770', '--bind', '127.0.0.1', '--directory', $root; Start-Sleep 2 }
  Copy-Item "$root\tools\axe\axe.min.js" $html
  $url = 'http://localhost:8770/translations/id/' + ($html -replace '\\', '/') + '/index.html'
  node "$root\tools\axe\headless_axe.mjs" $url "$root\tools\axe\audit_all.js" "$out\axe.json" | Select-Object -Last 3
  Remove-Item "$html\axe.min.js"
  $axe = Get-Content "$out\axe.json" -Raw | ConvertFrom-Json
  Write-Host "axe: $($axe.runs) runs, $(@($axe.viol).Count) violations, $(@($axe.overflow).Count) pages wider than 320 px"
  if (@($axe.viol).Count -or @($axe.overflow).Count) { $fail += 'axe'; $axe.viol | Select-Object -First 20 }
}

# 4. reflow at 320 px
if (-not $NoReflow) {
  python -I "$root\tools\v2_reflow_check.py" $html --json "$out\reflow.json" > "$out\reflow.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'reflow' }
  Get-Content "$out\reflow.txt" | Select-Object -Last 3
}

# 5. numbers through \val (Indonesian source files of the build; none while all are English fallbacks)
$nopts = @(); if ($isComma) { $nopts += '--comma' }
python -I tools\numbers_id.py @nopts @prefixes > "$out\numbers.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbers'; Get-Content "$out\numbers.txt" | Select-String -Pattern '^FAIL' -Context 0,3 }
Get-Content "$out\numbers.txt" | Select-Object -Last 1

# 5b. digit groups in the printed text (decimal-point build only): no 15,000 on any page
if (-not $isComma) {
  python -I tools\digit_groups_id.py $pdf > "$out\digit_groups.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'digit groups'; Get-Content "$out\digit_groups.txt" | Select-Object -First 15 }
  Get-Content "$out\digit_groups.txt" | Select-Object -Last 1
}
# 5c. digit groups in the HTML (both builds; build_check B1, ID-F 2026-11-26): no four-digit integer
#     grouped (1 721) in a MathML number or the text; point build also no comma group (15,000)
if (Test-Path $html) {
  $hopts = @('--html', $html); if (-not $isComma) { $hopts += '--point' }
  python -I tools\digit_groups_id.py @hopts > "$out\digit_groups_html.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'HTML digit groups'; Get-Content "$out\digit_groups_html.txt" | Select-Object -First 15 }
  Get-Content "$out\digit_groups_html.txt" | Select-Object -Last 1
}

# 6. numbering as in the English book
python -I tools\labels_id.py $base --aux $auxjob > "$out\labels.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbering'; Get-Content "$out\labels.txt" | Select-Object -First 10 }
Get-Content "$out\labels.txt" | Select-Object -Last 1

# 7. English fallbacks
$fb = Get-Content "$B\gen\fallbacks_$base.txt"
Copy-Item "$B\gen\fallbacks_$base.txt" "$out\fallbacks.txt"
Write-Host ("English fallbacks: $(@($fb).Count) (sources $(@($fb | Where-Object { $_ -like 'source*' }).Count), " +
  "generated $(@($fb | Where-Object { $_ -like 'generated*' }).Count), figures $(@($fb | Where-Object { $_ -like 'figure*' }).Count), " +
  "figure texts $(@($fb | Where-Object { $_ -like 'values*' }).Count), strings $(@($fb | Where-Object { $_ -like 'string*' }).Count))")
if (@($fb | Where-Object { "$_".Trim() -ne '' }).Count) { $fail += 'English fallbacks' }

# 8. English left in the PDF and the HTML (allowlist: checks\english_allow.txt)
$hdir = if (Test-Path $html) { $html } else { '-' }
python -I tools\english_left.py $pdf $hdir --allow checks\english_allow.txt > "$out\english_left.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'English left' }
Get-Content "$out\english_left.txt" | Select-Object -Last 1

if ($fail.Count) { Write-Host "GATE FAILED: $($fail -join ', ')"; exit 1 }
Write-Host "GATE PASSED ($base)"
