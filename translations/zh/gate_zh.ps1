# Gate of a Chinese build (checkers): run after build_zh.ps1 with the same -Sections or -Chapters (and
# -Job). Copied from translations/es/gate_es.ps1 (2026-11-23) and adapted by ZH-P, 2026-11-26.
#   .\gate_zh.ps1 -Sections 10.4
# Checks, each with its evidence file in build\gate\<job>\:
#   1. veraPDF PDF/UA-2 of the print PDF, and its /Lang (strings_zh.LANG_PDF, "zh-Hans")
#   1b. the PILOT mark: on the small-print page, inside /Artifact marked content, and the cover PDF's mark
#       too (tools/artifact_zh.py; artifact.txt); the contrast of the book's text colors on the mark
#       (tools/contrast_zh.py; contrast.txt)
#   1c. line breaking: no line of Chinese text starts with a closing mark or ends with an opening one
#       (zh_lines.lua during the build; the count from the log; lines.txt)
#   2. axe-core 4.14 (tools/axe, read only): every HTML page at 320 and 1000 px, details closed and
#      open: 0 violations; needs the project's static server on port 8770 (started here if needed)
#   3. reflow at 320 px (tools/v2_reflow_check.py, read only): no page wider than the screen
#   4. numbers: every \val key of the English in the Chinese, no number typed that the English does
#      not type (tools/numbers_zh.py); 4b: no digit group printed with a comma (tools/digit_groups_zh.py)
#   5. numbering: every label prints the English book's number (tools/labels_zh.py)
#   6. English fallbacks (build\gen\fallbacks_<job>.txt): sources, figures, figure texts, the cover
#      and the TODO strings of strings_zh.py; any fallback fails the gate
#   7. English left in the output (tools/english_left.py; english_left.txt), allowlist
#      checks\english_allow.txt
# Exit code 1 if any check fails.
param([string]$Sections = '', [string]$Chapters = '', [switch]$NoAxe, [switch]$NoReflow, [switch]$NoFront,
      [string]$Job = '')
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$root = (Resolve-Path ..\..).Path
$env:PYTHONIOENCODING = 'utf-8'
$B = 'build'
$secs = @($Sections -split '[,\s]+' | Where-Object { $_ -ne '' })
$chaps = @($Chapters -split '[,\s]+' | Where-Object { $_ -ne '' } | ForEach-Object { [int]$_ })
if ($secs.Count -and $chaps.Count) { throw 'give -Sections or -Chapters, not both' }
if (-not $secs.Count -and -not $chaps.Count) { throw 'give -Sections N.S[,N.S...] or -Chapters N[,M...]' }
if ($secs.Count) {
  $stems = @($secs | ForEach-Object { $p = $_ -split '\.'; 'ch{0:D2}_{1:D2}' -f [int]$p[0], [int]$p[1] })
  $base = 'zh_' + (($stems | ForEach-Object { $_.Substring(2) }) -join '_')
  $prefixes = @($stems) + @($stems | ForEach-Object { $_.Substring(0, 4) + '_opener' } | Select-Object -Unique)
} else {
  $base = 'zh_ch' + (($chaps | ForEach-Object { '{0:D2}' -f $_ }) -join '_')
  $prefixes = @($chaps | ForEach-Object { 'ch{0:D2}_' -f $_ })
}
if (-not $NoFront) { $prefixes += 'frontmatter' }
if ($Job) { $base = $Job }
$pdf = "$base.pdf"; $html = "$B\html_$base"
$out = "$B\gate\$base"; New-Item -ItemType Directory -Force $out | Out-Null
$fail = @()

# 1. veraPDF and the document language
$env:JAVA_HOME = "$OpchemTools\jre21\jdk-21.0.13+9-jre"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
$v = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text $pdf 2>nul"
$v | Set-Content "$out\verapdf.txt"
Write-Host "veraPDF: $v"
if (-not ($v -match '^PASS')) { $fail += 'veraPDF' }
$want = python -I -c "import sys; sys.path.insert(0, '.'); import strings_zh; print(strings_zh.LANG_PDF)"
$lang = python -I -c "import sys, pypdf; print(pypdf.PdfReader(sys.argv[1]).trailer['/Root'].get('/Lang', 'none'))" $pdf
Write-Host "PDF /Lang: $lang"
if ($lang -ne $want) { $fail += "PDF /Lang $lang" }

# 1b. the PILOT mark: an artifact, in the book PDF (small-print page) and in the cover PDF; contrast
if (-not $NoFront) {
  python -I tools\artifact_zh.py $pdf --color E8E8E8 --min-pages 1 > "$out\artifact.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark (book)' }
  python -I tools\artifact_zh.py cover\cover_zh.pdf --color 808080 --min-pages 1 >> "$out\artifact.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark (cover)' }
  $vc = cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text cover\cover_zh.pdf 2>nul"
  "cover veraPDF: $vc" | Add-Content "$out\artifact.txt"
  if (-not ($vc -match '^PASS')) { $fail += 'veraPDF (cover)' }
  Get-Content "$out\artifact.txt" | Select-String -Pattern '^artifact_zh|^cover veraPDF'
  python -I tools\contrast_zh.py E8E8E8 > "$out\contrast.txt"
  if ($LASTEXITCODE -ne 0) { $fail += 'PILOT mark contrast' }
}

# 1c. line breaking (zh_lines.lua: "ZH line check: N lines, M bad" in the log)
$lc = Select-String -Path "$base.log" -Pattern 'ZH line check: (\d+) lines, (\d+) bad' | Select-Object -Last 1
if (Test-Path "$B\gen\lines_$base.txt") { Copy-Item "$B\gen\lines_$base.txt" "$out\lines.txt" }
if (-not $lc) { $fail += 'line check (not run)'; Write-Host 'line check: no result in the log' }
else {
  Write-Host $lc.Line.Trim()
  if ([int]$lc.Matches[0].Groups[2].Value -ne 0) { $fail += 'line check'; Get-Content "$out\lines.txt" | Select-String 'BAD' | Select-Object -First 10 }
}

# 2. axe-core over HTTP (headless Chrome)
if (-not $NoAxe) {
  try { Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 http://localhost:8770/ | Out-Null }
  catch { Start-Process -WindowStyle Hidden python -ArgumentList '-m', 'http.server', '8770', '--bind', '127.0.0.1', '--directory', $root; Start-Sleep 2 }
  Copy-Item "$root\tools\axe\axe.min.js" $html
  $url = 'http://localhost:8770/translations/zh/' + ($html -replace '\\', '/') + '/index.html'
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

# 4. numbers through \val (Chinese source files of the build; none while all are English fallbacks)
python -I tools\numbers_zh.py @prefixes > "$out\numbers.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbers'; Get-Content "$out\numbers.txt" | Select-String -Pattern '^FAIL' -Context 0,3 }
Get-Content "$out\numbers.txt" | Select-Object -Last 1
python -I tools\digit_groups_zh.py $pdf > "$out\digit_groups.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'digit groups'; Get-Content "$out\digit_groups.txt" | Select-Object -First 15 }
Get-Content "$out\digit_groups.txt" | Select-Object -Last 1

# 5. numbering as in the English book
python -I tools\labels_zh.py $base > "$out\labels.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'numbering'; Get-Content "$out\labels.txt" | Select-Object -First 10 }
Get-Content "$out\labels.txt" | Select-Object -Last 1

# 6. English fallbacks
$fb = Get-Content "$B\gen\fallbacks_$base.txt"
Copy-Item "$B\gen\fallbacks_$base.txt" "$out\fallbacks.txt"
Write-Host "English fallbacks: $(@($fb).Count) (sources $(@($fb | Where-Object { $_ -like 'source*' }).Count), figures $(@($fb | Where-Object { $_ -like 'figure*' }).Count), figure texts $(@($fb | Where-Object { $_ -like 'values*' }).Count), strings $(@($fb | Where-Object { $_ -like 'string*' }).Count), other $(@($fb | Where-Object { $_ -like 'generated*' -or $_ -like 'cover*' }).Count))"
if (@($fb | Where-Object { "$_".Trim() -ne '' }).Count) { $fail += 'English fallbacks' }

# 7. English left in the PDF and the HTML (allowlist: checks\english_allow.txt)
$hdir = if (Test-Path $html) { $html } else { '-' }
python -I tools\english_left.py $pdf $hdir --allow checks\english_allow.txt > "$out\english_left.txt"
if ($LASTEXITCODE -ne 0) { $fail += 'English left'; Get-Content "$out\english_left.txt" | Select-String -Pattern '^ENGLISH LEFT' | Select-Object -First 5 }
Get-Content "$out\english_left.txt" | Select-Object -Last 1

if ($fail.Count) { Write-Host "GATE FAILED: $($fail -join ', ')"; exit 1 }
Write-Host "GATE PASSED ($base)"
