# Reviews of version 1, split by chapter

Made mechanically by `extract.py` (run with `python -I extract.py`) from two inputs: the GPT review of v1 (`GPT_Review_of_v1_for_Claude.md`) and the editor-in-chief's comments (`HumanReview_112126.txt`). Nothing was judged, shortened or edited; item text is verbatim.

Files: `chNN.md`, `fm.md`, `bm.md`, `book.md` (items for one chapter or area; OS comments first, then GPT items in ID order; items that also touch other chapters appear in full only in the first chapter's file and as a one-line cross-reference in the others); `gpt_general.md` (everything in the GPT file before "Complete findings"); `index.csv` (one row per item).

Counts: GPT 896 unique findings (21 error, 433 should-fix, 442 suggestion); OS 161 comments; assignments marked uncertain: 93.

Chapter assignment: the GPT **Section** field first, then label anchors, file paths and textual locators in the item heading, then the item body (uncertain). More than three chapters named: `book`. OS comments that give only a page or a part name were assigned from printed page numbers seen in the GPT items or from the part name, and are marked uncertain.

| File | OS | GPT error | GPT should-fix | GPT suggestion | Total items | Characters (full text) | Cross-refs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ch00 | 8 | 0 | 12 | 11 | 31 | 34209 | 3 |
| ch01 | 5 | 0 | 11 | 17 | 33 | 48460 | 7 |
| ch02 | 9 | 1 | 15 | 17 | 42 | 38782 | 7 |
| ch03 | 2 | 0 | 13 | 13 | 28 | 26001 | 5 |
| ch04 | 13 | 0 | 11 | 15 | 39 | 33165 | 5 |
| ch05 | 2 | 1 | 13 | 18 | 34 | 34184 | 6 |
| ch06 | 2 | 0 | 14 | 14 | 30 | 37344 | 1 |
| ch07 | 4 | 0 | 23 | 20 | 47 | 46550 | 10 |
| ch08 | 0 | 3 | 20 | 9 | 32 | 47671 | 4 |
| ch09 | 3 | 0 | 21 | 9 | 33 | 35116 | 4 |
| ch10 | 2 | 3 | 22 | 19 | 46 | 48521 | 8 |
| ch11 | 6 | 2 | 13 | 14 | 35 | 38036 | 0 |
| ch12 | 1 | 0 | 7 | 17 | 25 | 27870 | 1 |
| ch13 | 10 | 1 | 15 | 21 | 47 | 42368 | 6 |
| ch14 | 16 | 2 | 15 | 15 | 48 | 34627 | 7 |
| ch15 | 4 | 0 | 10 | 16 | 30 | 29490 | 4 |
| ch16 | 1 | 0 | 5 | 11 | 17 | 17798 | 1 |
| ch17 | 11 | 0 | 8 | 14 | 33 | 21261 | 3 |
| ch18 | 4 | 0 | 14 | 15 | 33 | 30566 | 4 |
| ch19 | 3 | 0 | 14 | 16 | 33 | 26846 | 2 |
| ch20 | 3 | 1 | 16 | 12 | 32 | 36538 | 4 |
| ch21 | 5 | 1 | 6 | 11 | 23 | 17339 | 4 |
| ch22 | 4 | 1 | 25 | 21 | 51 | 55573 | 9 |
| ch23 | 2 | 0 | 21 | 13 | 36 | 37405 | 8 |
| ch24 | 8 | 2 | 17 | 18 | 45 | 47533 | 4 |
| ch25 | 11 | 1 | 20 | 18 | 50 | 45159 | 11 |
| ch26 | 2 | 1 | 19 | 16 | 38 | 37031 | 7 |
| ch27 | 1 | 1 | 11 | 8 | 21 | 24786 | 5 |
| fm | 5 | 0 | 2 | 2 | 9 | 5931 | 0 |
| bm | 4 | 0 | 14 | 17 | 35 | 35908 | 1 |
| book | 10 | 0 | 6 | 5 | 21 | 46980 | 0 |
| all | 161 | 21 | 433 | 442 | 1057 | 1089048 | |
