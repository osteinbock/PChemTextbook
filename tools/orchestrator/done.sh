#!/bin/sh
# usage: sh done.sh <role> <sec> <agentid> "<editor note line>"  -> ledger, notes, commit
S="<scratchpad>"
cd ./
grep -q "^$1 $2 $3" $S/agents.txt || echo "$1 $2 $3 $(sh pilot/now_et.sh)" >> $S/agents.txt
m=$(python -I $S/dur.py $3 | awk '{print $2}')
python -I $S/led.py $1 $2 $m | tail -1
[ -n "$4" ] && echo "$4" >> $S/ed_$2.txt
ch=${2%.*}; ss=${2#*.}
git add work/ch$ch/$ch-0$ss/flags ledger >/dev/null 2>&1
git commit -qm "Check $2 $1; ledger

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" >/dev/null 2>&1
echo "next: $(sed -n 1p $S/checkqueue.txt)"
