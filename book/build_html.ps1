# Build the HTML edition of the book (one page per section) from the shared source.
# Requires the portable Strawberry Perl + LaTeXML in $OpchemTools\strawberry (see the tool-folder note below).
# Tool folder (portable Strawberry Perl with LaTeXML, JRE 21, veraPDF, CJK fonts): set the environment variable
# OPCHEM_TOOLS to it; without it, the folder 'tools' in your home directory is used.
$OpchemTools = if ($env:OPCHEM_TOOLS) { $env:OPCHEM_TOOLS } else { Join-Path $HOME 'tools' }
$ErrorActionPreference = 'Stop'
$sp = "$OpchemTools\strawberry"
$env:PATH = "$sp\perl\site\bin;$sp\perl\bin;$sp\c\bin;" + $env:PATH
Set-Location $PSScriptRoot
if (Test-Path html) { Get-ChildItem html | Remove-Item -Recurse -Force }
python -I compute\make_credits.py | Out-Null   # image credits from registry\images.json (2026-11-12)
python -I compute\make_constants.py | Out-Null  # constants page from registry\data.json (2026-11-15)
if ($LASTEXITCODE -ne 0) { throw 'make_constants.py failed' }
python -I compute\make_data.py | Out-Null      # data collections from registry\data.json (2026-11-15)
if ($LASTEXITCODE -ne 0) { throw 'make_data.py failed' }   # its label guard was ignored in the v2.0 build (2026-11-22)
cmd /c "`"$sp\perl\site\bin\latexmlc.bat`" --path=. --timeout=2400 --format=html5 --pmml --nodefaultresources --splitat=section --navigationtoc=context --index --dest=html/index.html book_html.tex 2>&1" |
  Select-String -Pattern 'Conversion complete|Fatal|Error:|Warning:'
Copy-Item opchem.css html\
Copy-Item figures\*.csv, figures\*.json, tryit\*.js html\
Copy-Item -Recurse fonts html\fonts
python -I compute\make_data.py --files html | Out-Null   # the whole registry as registry.csv and registry.json
Remove-Item -ErrorAction SilentlyContinue html\LaTeXML.cache
python -I postprocess_html.py html
