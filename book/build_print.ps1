# Build the tagged print PDF of the book, then validate it with veraPDF (PDF/UA-2).
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$bin = "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64"
# Raise LuaTeX's string pool and control-sequence hash for this process only (2026-11-13).
# MiKTeX reads MIKTEX_<APP>_<SECTION>_<VALUE> before its .ini files; the defaults (500,000
# strings, hash_extra 600,000) overflowed at about 475,000 strings, mostly the two
# control sequences tagpdf creates per structure element. LuaTeX caps both at 2,097,151.
# No format rebuild is needed. See work/string_limit_2026-11-13.md.
$env:MIKTEX_LUALATEX_LUALATEX_MAXSTRINGS = '2000000'
$env:MIKTEX_LUALATEX_LUALATEX_HASHEXTRA  = '2000000'
function Run-Lua { & "$bin\lualatex.exe" -interaction=nonstopmode -halt-on-error book_print.tex | Out-Null
  if ($LASTEXITCODE -ne 0) { Get-Content book_print.log | Select-String -Pattern '^!' -Context 0,4; throw 'lualatex failed' } }
python -I compute\make_credits.py | Out-Null   # image credits from registry\images.json (2026-11-12)
python -I compute\make_constants.py | Out-Null  # constants page from registry\data.json (2026-11-15)
if ($LASTEXITCODE -ne 0) { throw 'make_constants.py failed' }
python -I compute\make_data.py | Out-Null      # data collections from registry\data.json (2026-11-15)
if ($LASTEXITCODE -ne 0) { throw 'make_data.py failed' }   # its label guard was ignored in the v2.0 build (2026-11-22)
Run-Lua
& "$bin\makeindex.exe" -q book_print.idx
Run-Lua
# the index again, from the second pass's page numbers: after the first pass the contents, the
# constants and the floats still move pages, and four entries pointed one page early (PC-706, 2026-11-22)
& "$bin\makeindex.exe" -q book_print.idx
Run-Lua
# the third pass can still move labels (v2.0 final build, 2026-11-22): one more pass if LaTeX asks for it
if (Select-String -Path book_print.log -Pattern 'Label\(s\) may have changed' -Quiet) { Run-Lua }
Get-Content book_print.log | Select-String -Pattern 'Warning|undefined|Overfull' | Select-Object -First 30
$env:JAVA_HOME = "$OpchemTools\jre21\jdk-21.0.13+9-jre"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
cmd /c "$OpchemTools\verapdf\verapdf.bat --flavour ua2 --format text book_print.pdf 2>nul"
