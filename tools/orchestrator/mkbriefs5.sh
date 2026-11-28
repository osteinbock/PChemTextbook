#!/bin/sh
# usage: sh mkbriefs4.sh 24.2  -> writes work/prompts/part5_checks/<sec>_<role>.md
S="<scratchpad>"
cd ./
for r in science numbers style pedagogy build; do
  python -X utf8 -I $S/chk5.py $1 $r | grep -v "^===" > work/prompts/part5_checks/$1_$r.md
done
ls work/prompts/part5_checks | grep "^$1_" | tr '\n' ' '
