# Build every figure of the book into figures/:
#  - compute scripts (matplotlib plots, CSV data, values for the text)
#  - TikZ/chemfig standalone files in figures/src: LuaLaTeX -> PDF (print);
#    XeLaTeX with TikZ's dvisvgm driver -> XDV -> dvisvgm -> SVG with real text (web)
$ErrorActionPreference = 'Continue'  # native tools write progress to stderr
Set-Location $PSScriptRoot
$bin = "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64"
# a script that fails a check (a listing that differs from its input file, a value out of range)
# must stop the build, not scroll past (build check of 20.4, 2026-11-15)
$failed = @()
Get-ChildItem compute -Recurse -Filter 'ch*.py' | ForEach-Object {
  python -I $_.FullName | Out-Null
  if ($LASTEXITCODE -ne 0) { $failed += $_.Name }
}
if ($failed.Count -gt 0) { throw "compute scripts failed: $($failed -join ', ')" }
New-Item -ItemType Directory -Force figures\src\xdv | Out-Null
Push-Location figures\src
foreach ($f in Get-ChildItem *.tex | Where-Object { $_.BaseName -notlike '*_svg' -and $_.BaseName -notlike '*_values' }) {
  $n = $f.BaseName
  & "$bin\lualatex.exe" -interaction=nonstopmode -halt-on-error "$n.tex" | Out-Null
  if ($LASTEXITCODE -ne 0) { throw "lualatex failed on $n" }
  Set-Content -Encoding ascii "$($n)_svg.tex" "\def\pgfsysdriver{pgfsys-dvisvgm.def}`n\input{$n.tex}"
  & "$bin\xelatex.exe" -interaction=nonstopmode -halt-on-error -no-pdf -output-directory=xdv "$($n)_svg.tex" | Out-Null
  if ($LASTEXITCODE -ne 0) { throw "xelatex failed on $n" }
  & "$bin\dvisvgm.exe" --font-format=woff2 --exact-bbox -o "..\$n.svg" "xdv\$($n)_svg.xdv" 2>$null | Out-Null
  Copy-Item "$n.pdf" "..\$n.pdf"
  "{0,-14} PDF + SVG ({1} text elements)" -f $n, ((Select-String -Path "..\$n.svg" -Pattern '<text' -AllMatches).Matches.Count)
}
Pop-Location
