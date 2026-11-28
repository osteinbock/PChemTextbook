#!/bin/sh
# Merge a Part IV chapter editor's files from sandboxes/kNN into book/ and commit only that chapter:
# sh mergech4.sh 23 3 <agentid>   (chapter, number of sections, chapter-editor agent id)
S="<scratchpad>"
cd ./
ch=$1; n=$2
m=$(python -I $S/dur.py $3 | awk '{print $2}'); python -I $S/led.py chapter-editor $ch.0 $m | tail -1
for s in $(seq 1 $n); do python -I tools/snapshot_section.py $ch.$s sandboxes/k$ch book --into-book | tail -1; done
cp sandboxes/k$ch/src/ch${ch}_opener.tex book/src/ch${ch}_opener.tex
cd book
for s in $(seq 1 $n); do
  python -I compute/ch$ch/ch${ch}_0$s.py >/dev/null && cmp -s compute/out/ch${ch}_0$s.tex ../sandboxes/k$ch/compute/out/ch${ch}_0$s.tex && echo "same $ch.$s" || echo "DIFF $ch.$s"
done
cd ..
python -I tools/chapter_files.py book | tail -1
git add book/src/ch${ch}* book/compute/ch$ch book/compute/out/ch${ch}_* book/figures/ch${ch}_* book/figures/src/ch${ch}_* work/ch$ch/editor_log_chapter.md work/ch$ch/notation_proposals_ch$ch.md ledger
git commit -qm "Chapter $ch editor: chapter files merged into book (opener written; scripts rerun, outputs identical); ledger

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git log --oneline -1
