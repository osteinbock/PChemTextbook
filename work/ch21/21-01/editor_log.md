# Editor log: Section 21.1 Symmetry operations and point groups

Editor agent, 2026-11-15. Brief `work/prompts/part4_checks/21.1_editor.md` (with `editor_common_v4.md` and
`writer_part4_2026-11-15.md`). Sandbox `sandboxes/s211`. Edited only `src/ch21_01.tex`, `_practice.tex`,
`_solutions.tex`, `compute/ch21/ch21_01.py` and the two TikZ sources in `figures/src/`.

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The reflection through the central carbon keeps each H in its own CH2 plane; the draft said the opposite | Allene paragraph: "to the other end but keep it in the plane of its own CH2 group, while the CH2 group at that end is turned by a quarter turn and holds no hydrogen atom there" |
| S2 | accept | An S4 molecule would pass the stated rule | Polarity paragraph: an improper rotation S_n (n ≥ 3) reverses the part along its axis and turns the rest; a dipole survives only without such an axis; "an improper axis" added to the list that leaves no direction free |
| S3 | accept | "so that" drew a group property from the definition; associativity is not read from a table | Math note: "three of them visible in Table 21.1"; inverse clause ends at "undoes it"; ammonia's non-commuting stated once, in the next paragraph, as "do not all commute" |
| S4 | accept | The choice of principal axis decides D2d against D2 | Example: the C=C=C axis "lies in both CH2 planes and is also an S4 axis", plus the rule for axes of equal order (also P7) |
| S5 | accept in part | "nor perpendicular" is wrong (a 90° twist is still C2); interconversion left out (unsourced; orchestrator) | "are not in one plane" |
| S6 | accept | "no fourfold axis" read against its S4 axes | "no fourfold rotation axis, only the improper S4 axes" |

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Plane counts in alt text and long description were typed | `\val{s211-h2o-planes-w}`, `\val{s211-nh3-planes-w}` in both; "The two planes meet" → "The planes meet" |
| N2 | accept | Numerals below ten in prose | C21.3 solution prose uses the `-w` keys; numerals stay in the displayed sum and the Answer line |
| N3 | accept | Orders printed as words and numerals | Orders one to nine as words in prose: allene `s211-h-d2d-w`, D3 `s211-c2-h-w` (new), 1,4-dichlorobenzene `s211-p6-h-para-w` (new) |
| N4 | accept | Table 19.4 has no nitrogen | "while ammonia, with less polar bonds, has one" → "while ammonia has one" (with ST9, P8) |
| N5 | accept | Measured-looking typed model geometries | HCN and the new OCS model from registry bond lengths; ozone model takes the registry SO2 shape; H2O2 half-twist a generic 50°; docstring updated |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| ST1 | accept | 42-word sentence | Split: groups C1, Cn, Dn; then "The rare groups … are chiral too." |
| ST2 | accept | 10-sentence paragraph | Chirality text now two paragraphs (definition and argument; consequences and examples); S_n paragraph split before the methane case |
| ST3 | accept | Said twice | Table paragraph drops its symmetric-table sentence; the Math note carries the commuting point (with P3) |
| ST4 | accept | Repeated the linear definition; two ideas | "Linear molecules fall into two groups of infinite order, written with C∞ for their rotations by any angle."; new paragraph at "At the other end of the chart" |
| ST5 | accept | Clause tacked onto a list | "… in each of its three planes. Unlike those of water, they do not all commute." |
| ST6 | accept | Two unlike relative clauses | "… and multiplying two such matrices gives each entry of Table 21.1. These matrices are where Section 21.2 takes up the story." (the one forward pointer) |
| ST7 | accept | Second forward pointer | Identity sentence: "because combining any operation with E leaves that operation unchanged" |
| ST8 | accept | "needs not" misreads | "requires not polar bonds alone but rather …" |
| ST9 | accept | Odd phrase about the table | "since boron and fluorine differ widely in electronegativity (Table 19.4)"; no extra number (the table prints the values) |
| ST10 | accept | Run of four counts | C60 element counts replaced by the reason for the order (with P2) |
| ST11 | accept in part | "we" rate low | "we take C2 first"; "We now suppose that a molecule has an improper rotation"; no "Notice that" added |
| ST12 | accept | "third" in two senses | "while applying C3 three times, C3^3, …" |
| ST13 | accept | Idiom | "Methane has an improper rotation whose two parts are not symmetry operations on their own." |
| ST14 | accept | "once" ambiguous | "uses one choice of axes throughout" |
| ST15 | accept | Respectively construction | Water and ammonia dipoles in separate clauses, each with its axis |
| ST16 | accept | Key chirality step vague | Rewritten with P4 |
| ST17 | accept | Caption said it twice | Second statement of coverage cut |
| ST18 | accept | Insertion between subject and verb | P21.3 reordered |
| ST19 | accept | "between two forms" | "As ethane turns about its C–C bond, two forms stand out." |
| ST20 | accept | D3 named twice | "make it a D group with n = 3" |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Chart printed a page after its walk-through | figure* moved to just after the Math note; Figure 21.2 now prints at the top of page 5, facing page 4 and with the walk-through |
| P2 | accept | Element counts did not add to 120 | "Its fivefold and threefold axes each carry several rotations, which with the half turns and E make 60, and combining each rotation with the inversion doubles the count." New key `s211-ih-rot` (script asserts 2 × 60 = order) |
| P3 | accept | Math note repeated the table paragraph; commuting said three times | See ST3, S3 |
| P4 | accept | Skipped step | "Read from right to left, the product first turns the molecule by C_n, which changes only its orientation, and then reflects it in σh, which makes its mirror image. Because S_n leaves the molecule indistinguishable, this mirror image matches the molecule as it was, atom for atom." |
| P5 | accept | P21.5 asked what the text derives | P21.5 now: S4 twice is C2, four times E, so S4^3 undoes S4; solution and Answer rewritten; script asserts the matrix powers |
| P6 | accept | C21.1(c) printed its answer | (c) now: complete the row of C3 in the C3v table and check each operation appears once; new keys `s211-c3v-r-*` from the script, which asserts the row is a permutation; the commuting conclusion moved into (b) |
| P7 | accept | No rule for equal-order axes | Rule stated where it is used, in the allene answer: "When several axes share the highest order, the one that differs from the others is the principal axis" |
| P8 | accept | Same as N4 | See N4 |
| P9 | accept | σd had no molecule | "as the planes of the two CH2 groups of allene do (Example 21.1)" |
| P10 | accept | Half turn asserted | "takes each point to the opposite side of the axis at the same height" |
| P11 | accept | Water's dipole not yet printed on page 3 | "close to that of water" cut |
| P12 | reject | Interconversion of H2O2's forms has no registry source; orchestrator: leave out | none |
| P13 | accept in part | HCN's group is printed in the text | P21.1 uses carbonyl sulfide, OCS (registry dipole 0.715 D, `s211-mu-ocs`; script asserts C∞v and polar). No extra group-idea item: P21.5 and C21.1(c) now train combining operations |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | defer | Book-level CSS (orchestrator: leave) | none |
| B2 | accept | Chart text 7.5 pt in print | Chart redrawn with 9 pt questions and group names, 8 pt yes/no, wider boxes and columns, and printed at its natural width (`\columnwidth` set to 465.43 bp inside the figure*); measured in book_print.pdf: 8.97 pt text, 7.97 pt answers, 5.98 pt subscripts. The writer's `\figimagewide` request still stands |
| B3 | accept | Formula hyphenated | `\mbox{CHBrClF}` |
| B4 | accept | Minus signs for bonds | `\mbox{H$_2$N--CH$_2$--CH$_2$--NH$_2$}` |
| B5 | accept | Relation spacing in HTML | `H$_2$C=C=CH$_2$` as text |
| B6 | accept | Break after the dash | `\mbox{O--O}` (twice) and `\mbox{H--O--O--H}` |
| B7 | accept | Label crowded an H atom | Label set in two lines ("C3 axis (z) through N, / toward the viewer"), clear of the H atom and of the σv′ plane |
| B8 | defer | Book-level post-processing (orchestrator: leave) | none |

## Other changes

- Misconception and polarity paragraph tightened by a few words so that the box no longer leaves a one-line
  tail at the top of a column (page 6).

## Checks

- Compute script reruns with all assertions passing (new: OCS, the C3 row of C3v, the 60 rotations of
  I_h, the S4 powers); `build_figures.ps1` builds both schematics, looked at as rendered PDFs.
- `build_print.ps1`: veraPDF `PASS … book_print.pdf ua2`; no Overfull or undefined references. Section on
  printed pages 3–7 (PDF 9–13); Figure 21.2 at the top of page 5 with the walk-through; `column_gaps.py
  --pages 9-13`: 0 columns over 10%. No hyphenated CHBrClF, no break in O–O.
- `build_html.ps1`, then the headless audit (`tools/axe/audit_all.js`, every page of the short book):
  39 pages, 156 runs, 0 violations, 0 pages wider than 320 px; axe.min.js removed.
- `si_comma_check.py`: 0 hits. `prose_stats.py` on the file (Figure 2's long description and Table 21.1
  included, as the writer noted): 3,788 words (writer's draft 3,687), median 19, one "short opener",
  which is the continuation after Eq. 21.1, not a paragraph opener.
