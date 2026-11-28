# Watchdog for the hidden-fix rebuild: exits (and so wakes the orchestrator) when every build is done, or when one
# running build's own logs (its step log and its LuaLaTeX log) have not changed for 15 minutes (the stall rule).
$root = '.'
$w = "$root\work\v211"
while (-not (Test-Path "$w\hf_launch.txt")) { Start-Sleep -Seconds 60 }
$tex = @{ en = "$root\book\book_print.log"; de = "$root\translations\de\de_book_print.log";
          es = "$root\translations\es\es_book_print.log"; esc = "$root\translations\es\es_book_comma_print.log" }
Start-Sleep -Seconds 300
while ($true) {
  Start-Sleep -Seconds 60
  if (Select-String -Path "$w\hf_launch.txt" -Pattern 'all done' -Quiet) { "ALL DONE $(Get-Date -Format s)"; exit 0 }
  foreach ($n in 'en', 'de', 'es', 'esc') {
    $log = "$w\hf_book_$n.log"
    if (-not (Test-Path $log) -or (Select-String -Path $log -Pattern '^exit ' -Quiet)) { continue }
    $t = @($log, $tex[$n]) | Where-Object { Test-Path $_ } | ForEach-Object { (Get-Item $_).LastWriteTime } |
         Sort-Object -Descending | Select-Object -First 1
    if (((Get-Date) - $t).TotalMinutes -gt 15) { "STALL: $n, no log change since $t; $(Get-Date -Format s)"; exit 2 }
  }
}
