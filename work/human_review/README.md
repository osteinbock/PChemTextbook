# Human review of the book's weakest spots

Built 2026-11-27 from the GPT evaluation records: the full-book audit of all 101 sections and the 20 matched reruns. All model judgments came from GPT 6.2 Sol at medium effort. The evaluated PDF is byte-identical to the current `book/book_print.pdf` (English 2.1.1), so every PDF page number below is valid as of now.

The GPT verdicts are leads, not facts. A spot check of its "critical" labels on other books found them too harsh, so each item needs a human yes or no.

**Start with `confirmed_issues.md`.** Claude checked the 5 critical and 46 probable items against the pages: 6 need a fix, 5 deserve a sentence, and 40 need no change. A human reviewer only needs to confirm those 11 and read the lowest subsections below.

## Files

- `weak_spots_all_items.csv` has all 266 items GPT upheld in this book: 5 critical, 46 probable, 13 unresolved and 202 noncritical. They are sorted by verdict, then weakest section first. Each row gives the PDF page, where on the page, the printed text (when GPT recorded it) and GPT's finding. Two columns are left blank for the reviewer: `human_verdict` and `human_note`.
- `weak_spots_by_section.csv` has one row per section, weakest first. Each row gives the full-book score, the rerun score where one exists, the weakest subsection and the item counts.

## Suggested review, about a day for one person

**1. The five "critical" items (priority 1 in the CSV).** Decide whether each is a real error, and fix it if so.

| Section | PDF page | Issue in brief |
|---|---|---|
| 5.3 | 112 | The closing sentence gives a temperature window as if it held for every reaction. It depends on the reaction's heat capacity. |
| 14.4 | 292–293 | Example 14.4: the minimum spread and energy are lower bounds. The strict box model gives values π and π² higher. |
| 16.1 | 320 | Benzene as a ring: the spectrum comparison uses a transition that the model's own dipole rule forbids. It counts four ways where only two qualify. |
| 20.2 | 395–396 | The antiaromaticity criterion ("energy above the open chain") conflicts with the book's own eight-carbon ring. |
| 22.2 | 430 | The general wording of the rotational selection rule excludes the observed ΔJ = 0 lines of nonlinear molecules. |

**2. The 46 "probable issue" items (priority 2).** These need a quick yes or no each. Most are about scope or wording.

**3. Read the 10 lowest-scoring subsections in full.** GPT scored them lowest overall, so look for anything it missed:

| Section | Subsection | Score |
|---|---|---|
| 14.4 | 3, From atoms to baseballs | 5.8 |
| 23.3 | 3, What makes laser light special | 6.0 |
| 26.1 | 1, Copies of a sample | 6.0 |
| 19.1 | 4, Bonds along the axis and beside it | 6.2 |
| 9.2 | 4, The glass electrode and pH | 6.3 |
| 18.3 | 4, Filling the subshells | 6.3 |
| 22.2 | 2, Three kinds of rotor | 6.3 |
| 0.3 | 1, Approximations made on purpose | 6.4 |
| 16.1 | 6, Benzene as a ring of electrons | 6.5 |
| 24.1 | 3, A moment that turns about the field | 6.5 |

For scale, the typical subsection scored about 8.

Skip the 202 noncritical items unless time allows.

## Note for the paper

A reviewer of these spots has seen the book closely and should not also serve as a blinded rater.
