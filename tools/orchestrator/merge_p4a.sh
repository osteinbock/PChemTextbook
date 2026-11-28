#!/bin/sh
# Merge Part IV finals (sections given as args) into book/: sources, scripts, figures; rerun scripts.
cd ./
for sec in "$@"; do
  ch=${sec%.*}; ss=${sec#*.}
  python -I tools/snapshot_section.py $sec sandboxes/s$ch$ss book --into-book | tail -1
done
cd book
for sec in "$@"; do
  ch=${sec%.*}; ss=${sec#*.}
  f=compute/ch$ch/ch${ch}_0$ss.py
  python -I $f > /dev/null 2>/tmp/err_$ch$ss.txt && echo "ran $f" || { echo "FAILED $f"; tail -5 /tmp/err_$ch$ss.txt; }
done
