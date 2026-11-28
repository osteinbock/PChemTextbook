#!/bin/sh
# usage: sh wdone5.sh 25.3 <writer agent id>: snapshot draft, ledger, check briefs, commit
S="<scratchpad>"
cd ./
sec=$1; ch=${sec%.*}; ss=${sec#*.}
python -I tools/snapshot_section.py $sec sandboxes/s$ch$ss work/ch$ch/$ch-0$ss/draft | tail -1
m=$(python -I $S/dur.py $2 | awk '{print $2}'); python -I $S/led.py writer $sec $m | tail -1
sh $S/mkbriefs5.sh $sec >/dev/null
git add work/ch$ch/$ch-0$ss work/prompts/part5_checks ledger
git commit -qm "Writer $sec draft; check briefs; ledger

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git log --oneline -1
