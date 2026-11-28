# Hidden-fix rebuild of the 2.1.1 PDFs (OS: "Yes, prepare it", 2026-11-26): waits until 18:00 ET, then builds the
# print PDFs of English, German, Spanish point and Spanish comma in parallel (no HTML; figures reused), one log each.
$root = '.'
$w = "$root\work\v211"
# OS, 16:38 ET: "we can launch now. the pc will stay on and online" (the wait for 18:00 removed)
"started $(Get-Date -Format s)" | Set-Content "$w\hf_launch.txt"
$jobs = @(
  @{ name = 'en';  dir = "$root\book";             cmd = '& .\build_print.ps1' },
  @{ name = 'de';  dir = "$root\translations\de";  cmd = '& .\build_de.ps1 -Book -NoHtml -NoFigures' },
  @{ name = 'es';  dir = "$root\translations\es";  cmd = '& .\build_es.ps1 -Book -NoHtml -NoFigures' },
  @{ name = 'esc'; dir = "$root\translations\es";  cmd = '& .\build_es.ps1 -Book -Comma -NoHtml -NoFigures' }
)
$procs = @()
foreach ($j in $jobs) {
  $log = "$w\hf_book_$($j.name).log"
  $c = "Set-Location '$($j.dir)'; $($j.cmd) *> '$log'; 'exit ' + `$LASTEXITCODE | Add-Content '$log'"
  $procs += Start-Process powershell -ArgumentList '-NoProfile', '-Command', $c -PassThru -WindowStyle Hidden
  "$($j.name) pid $($procs[-1].Id) $(Get-Date -Format s)" | Add-Content "$w\hf_launch.txt"
  Start-Sleep -Seconds 20
}
$procs | Wait-Process
"all done $(Get-Date -Format s)" | Add-Content "$w\hf_launch.txt"
