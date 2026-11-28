#!/bin/sh
# usage: sh mkeditor4.sh 24.2 -> work/prompts/part5_checks/<sec>_editor.md from the root-point notes ed_<sec>.txt
S="<scratchpad>"
cd ./
sec=$1; ch=${sec%.*}; ss=${sec#*.}; sb="s$ch$ss"
title=$(python -X utf8 -I -c "import json;p=json.load(open('work/ch$ch/chapter_plan.json',encoding='utf-8'));print([s['title'] for s in p['sections'] if int(s['ss'])==$ss][0]);print(p['title'])")
st=$(echo "$title" | sed -n 1p); ct=$(echo "$title" | sed -n 2p)
f=work/prompts/part5_checks/${sec}_editor.md
{
echo "You are the editor of Section $sec \"$st\" of an open, accessible undergraduate physical chemistry textbook written by supervised AI agents (Part V Statistical mechanics, Chapter $ch \"$ct\"). First read work\prompts\editor_common_v4.md and follow it exactly, then ROOT\work\prompts\writer_part5_2026-11-15.md (where they differ, the second wins: the headless audit replaces the browser pane, every solution ends with an \"Answer:\" line on its own paragraph, no Lagrange multipliers, earlier chapters' values computed and asserted in the script); both are part of this brief. Section $sec, chapter $ch (NN = $ch, SS = 0$ss, n = $ch, s = $ss; axe: the headless audit at http://localhost:8770/sandboxes/$sb/html/index.html, every page of the short book). SB = ROOT\\sandboxes\\$sb (a short book of Part V: print builds take about a minute, HTML a few minutes; never pipe a build script into Select-Object -First). WORK = ROOT\\work\\ch$ch\\$ch-0$ss. Use only uniquely named files in your scratch folder. Never end a turn while a background command is still running. Chapters 0–24 are final in ROOT\\book\\src; drafts of the other Part V sections are in ROOT\\work\\chNN\\NN-0S\\draft."
echo ""
echo "Points to fix at the root (several checkers may have flagged the same thing; fix the cause once):"
cat $S/ed_$sec.txt
echo ""
echo "Then the remaining flags as the common block says. Forward pointers: very sparingly. Rebuild print and HTML at the end."
} > $f
wc -c $f
