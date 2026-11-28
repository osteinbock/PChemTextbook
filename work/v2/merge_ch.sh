#!/bin/sh
# Merge one chapter's checked sandbox into book/ and commit (orchestrator, version 2).
# sh work/v2/merge_ch.sh NN "<commit summary>"
set -e
cd "$(dirname "$0")/../.."
NN=$1; MSG=$2; SB=sandboxes/v2c$NN
BASE=v1.0; [ "$((10#$NN))" -ge 14 ] && BASE=0543112   # Ch. 14-27 sandboxes were copied at 0543112
out=$(python -I tools/v2_registry_merge.py $SB --base=$BASE)
echo "$out" | grep -E "applied|CONFLICT"
if echo "$out" | grep -q "CONFLICT "; then echo "STOP: registry conflicts"; exit 1; fi
python -I tools/v2_registry_merge.py $SB --apply --base=$BASE > /dev/null
python -I tools/v2_merge.py $SB $((10#$NN)) --apply | sed -n '1,2p;/NOT MERGED/,$p'
git add book/src/ch${NN}_* book/src/ch${NN}.tex book/compute/ch$NN book/compute/out/ch${NN}_* book/registry 2>/dev/null || true
git add book/figures/ch${NN}_* book/figures/src/ch${NN}_* 2>/dev/null || true
git add work/v2/changelog/ch$NN.md work/v2/letter/ch$NN.md work/v2/flags/ch${NN}_* work/v2/questions/ch$NN.md 2>/dev/null || true
git commit -q -m "Version 2: Chapter $NN ($MSG)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git log --oneline -1
