# Chapter 20 editor log: chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch20/flags_chapter.json` (34). Working copy:
`sandboxes/c20` (Chapters 0-20); files changed only in Chapter 20. Decisions follow the
orchestrator's brief of 2026-11-15. Psi4 1.11 rerun for both listings (20.4 B3LYP/cc-pVTZ
optimization and frequencies, 20.3 HF/cc-pVTZ and HF/6-31G listing runs): every stored result is
identical to the previous runs to the printed digits; the 20.4 run took 27.6 s (printed as about
30 s).

Counts: 31 accepted, 0 rejected, 3 deferred (C20, C21, C22, to the editor-in-chief through the
notation batch). C4's 19.1 half is passed to Chapter 19's editor. C6, C7, C16 and C23 are accepted inside
Chapter 20 and their symbols also stay in the notation batch for the editor-in-chief.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The two earlier run times were typed into the JSON by hand and their outputs were not kept | `ch20_04_psi4.py` rerun (`listing`), so the JSON holds only what the helper writes; `ch20_04.py` no longer reads `earlier_runs_wall_time_s` (keys `s204-run-n`, `s204-run-max-min` gone); 20.4 prints only the stored run's time on the book's desktop and says in words that times vary with the computer and its load |
| C2 | accept | Opener fields were placeholders | Why it matters (66 words) with the stored run time `\val{s204-run-s}` on a desktop (no laptop claim); Before you start (62 words) as `\ref`s to 14.3, 15.1, 16.1, 18.1-18.3, 19.1-19.3, 3.2, 10.1 |
| C3 | accept | The symmetry argument (which orbitals can combine) is in 19.3, lines 59-64 | 20.1 cites `sec-ch19-diatomics` |
| C4 | accept (20.1 part); 19.1 part to Chapter 19's editor | 19.1 prints 104.5 in its table and 104.48 in its text, so "19.1 rounds it" is half true | 20.1's Example now says the angle is given to two decimals because the s characters are computed from it; no claim about 19.1. Chapter 19's editor may align 19.1 line 383 |
| C5 | accept | A rough check value should use the chapter's 0.1 degree | New key `s204-exp-th-1` (104.5) in the In practice box and in the reference values of the `prc-ch20-cor-run` solution; Tables 2 and 4 and `prc-ch20-cor-small` keep 104.48 beside computed angles given to 0.01 degree, and both captions now say why (deviations of tenths of a degree; run and CCCBDB differ by 0.06 degree) |
| C6 | accept in 20.4; symbol to the batch | R is the gas constant in 20.4's RT; the bond length must not share it | 20.4 writes the bond length in words: text, Table 2 and Table 4 headings ("Bond length/pm"), captions, `prc-ch20-cor-small` and two solutions; no `R_e` left in 20.4 |
| C7 | accept in 20.4; symbol to the batch | D_e for water's atomization needs to say how it extends 19.1's diatomic well depth | One clause: it extends the well depth of a diatomic molecule (19.1) from one bond to the whole molecule, so that for water it covers both O-H bonds |
| C8 | accept | One input form for 20.3 and 20.4 | 20.4's listing uses 20.3's `set { ... }` block and the basis name `cc-pVTZ`; helper rerun, stored input and output are the printed ones; `ch20_04.py`'s character-by-character check passes; text says "the set block ... as in Section 20.3" |
| C9 | accept | Unit of the molecule block explained twice | 20.4 drops the angstrom explanation and gives the starting values as 0.96 angstrom (96 pm) and 104.5 degrees |
| C10 | accept | Two run commands and one file name for both inputs | Both sections run `psi4 -n 2 name.in`; `-n 2` explained once (20.3's In practice box); files `water_hf.in` (20.3, its Practice item and solution) and `water_b3lyp.in`/`.out` (20.4); 20.3's helper rerun (`--run listing`) with that command; `ch20_03.py` and `ch20_04.py` assert that the printed command is the one run |
| C11 | accept | Correlation's physical picture belongs to 20.4, which opens on it | 20.3's closing subsection keeps helium's gap; its picture paragraph shrinks to one sentence, and the section ends on its one pointer sentence; the repeated "matters wherever electrons pair up" sentence is cut (20.4 says it) |
| C12 | accept | The hartree is defined in 17.1 | 20.3 cites `sec-ch17-hydrogen` |
| C13 | accept | H2S's valence orbitals have their own numbering | "its deepest valence orbital, the counterpart of water's 2a1" |
| C14 | accept | Calculated reference data named one way | 20.4 names "the CCCBDB of Section 20.3" at first use and "the CCCBDB" in text, captions, Table 4's column head, Practice items and solutions; 20.3's "database's values" also reads "CCCBDB's values" |
| C15 | accept | `prc-ch20-cor-atom` asked for what the text printed | 20.4's text no longer prints MP2's atomization enthalpy or its difference from CCSD(T); it says MP2 comes closer, as the Practice item shows, partly by luck; the item now also asks for the comparison with the text's CCSD(T) result, which its solution gives |
| C16 | accept in 20.2; symbol to the batch | n was both the chain index and the 4n+2 count in 20.2 | The rule is stated in words ("two more than a multiple of four") and 4n+2 kept only as its name; the cyclopentadienyl solution no longer writes n = 1 |
| C17 | accept | Same geometric series in two Challenges | `chl-ch20-cor-limit` (b) uses the series of `chl-ch20-har-ladder` by reference; its solution no longer re-derives the sum |
| C18 | accept | The box comparison appeared three times in 20.2 | `prc-ch20-huc-gaps` asks only for the Hückel gaps relative to ethene's and their trend; the box ratios stay in the text and `chl-ch20-huc-gap` |
| C19 | accept | `chl-ch20-hyb-rotate` (a) repeated `prc-ch20-hyb-ortho` | Part (a) cut; the Challenge states the property by reference to the Practice item; parts relabeled (a), (b) in item and solution |
| C20 | defer | Rotation angle alpha (20.1 Challenge) and Coulomb alpha (20.2) are in different sections, which notation.md §8 allows; renaming is a chapter-wide symbol choice | No change; in the notation batch |
| C21 | defer | zeta (20.3) against 18.1's alpha and 17.3's zeta: one symbol within each section; the Challenge already names zeta for 18.1's Gaussian | No change; in the notation batch |
| C22 | defer | chi in Chapter 20 against 19.2's varphi_A: consistent inside Chapter 20 and 20.2 says so | No change; in the notation batch |
| C23 | accept | Water's orbital labels set two ways | 20.3's text, Example, Practice item and solution use `$1\mathrm{b}_1$` etc., as 20.1 |
| C24 | accept | Basis names set two ways | All 20.4 basis names (text, captions, tables, Practice items, solutions) set as 20.3's `$\mathord{\text{...}}$`, levels of theory as `HF/$\mathord{\text{STO-3G}}$`; no `\mbox` basis name left in Chapter 20 |
| C25 | accept | An orthogonal change of orbitals keeps the determinant up to its sign | "keeps its value, up to its sign, when ..." |
| C26 | accept | Two values a paragraph apart for water's correlation energy | 722 kJ/mol now says "At the measured structure, from the same Psi4 runs, water's CCSD(T) correlation energy is ..." |
| C27 | accept | Section 3.2 as the yardstick repeated through the chapter | 20.1's lead compares the 2.2 eV gap with a photon of green light near 560 nm (new key `s201-gap-nm`, `eq-ch00-uni-photon`); 20.3 compares helium's gap with RT at 298.15 K, 44 RT (new keys `s203-gap-RT`, `s203-T`; Section 0.1); 20.2 and 20.4 keep theirs |
| C28 | accept | 20.3's In practice box taught the method/basis notation | 20.4 cites "the method line of Section 20.3" where it terms the level of theory |
| C29 | accept | No laptop run is measured | "on a personal computer" |
| C30 | accept | Counts typed by hand | New keys `s202-car-cc` (11) and `s202-car-N` (22) from the registry entry's name, as 15.1's script reads them; text, Table `tab-ch20-huc-levels` and `chl-ch20-huc-gap` use them |
| C31 | accept | Chapter 16's Challenge already derived the closed-shell count | One clause: "as the ring model of Section 16.1 already showed (`chl-ch16-rin-fourn`)" |
| C32 | accept | 16.1 credits two effects for the splitting | 20.2 now says 16.1 traced the splitting to electron repulsion and to the pull of the six atoms |
| C33 | accept | Three |beta| values in Part III | One sentence: 19.4 fitted a third, quite different |beta|, for hydrogen and fluorine orbitals, to the dipole moment of HF; 20.2's is fitted to benzene's stability, 19.2's computed |
| C34 | accept | 19.1 met the s character first, as a percentage | Clause at 20.1's `\term`: "(Section 19.1 gave it as a percentage)" |

## Deferred questions for the editor-in-chief

1. C20: rename 20.1's rotation angle alpha (a Challenge) so that alpha means only the Coulomb integral in Chapter 20?
2. C21: keep zeta for the Slater and Gaussian exponents in Chapter 20 (18.1 writes the Gaussian exponent alpha; 17.3 uses zeta for spin-orbit coupling), and record both in notation.md §8?
3. C22: chi_j for atom-centered basis functions in Chapter 20 although 19.2 writes varphi_A?
4. From the batch, now applied locally and awaiting a book-wide decision: the 4n+2 count (C16), R_e beside RT (C6), D_e for a polyatomic atomization energy (C7), and the orbital-label form (C23).
5. C4: 19.1 prints water's angle as 104.5 (table) and 104.48 (text); for Chapter 19's editor.

## Files changed (sandboxes/c20)

`src/ch20_opener.tex`, `src/ch20_01.tex`, `src/ch20_01_practice.tex`, `src/ch20_01_solutions.tex`,
`src/ch20_02.tex`, `src/ch20_02_practice.tex`, `src/ch20_02_solutions.tex`, `src/ch20_03.tex`,
`src/ch20_03_practice.tex`, `src/ch20_03_solutions.tex`, `src/ch20_04.tex`,
`src/ch20_04_practice.tex`, `src/ch20_04_solutions.tex`, `compute/ch20/ch20_01.py`,
`compute/ch20/ch20_02.py`, `compute/ch20/ch20_03.py`, `compute/ch20/ch20_03_psi4.py`,
`compute/ch20/ch20_03_psi4.json`, `compute/ch20/ch20_04.py`, `compute/ch20/ch20_04_psi4.py`,
`compute/ch20/ch20_04_psi4.json`, `compute/ch20/ch20_04_water.in`, `compute/ch20/ch20_04_water.out`,
`compute/ch20/ch20_03_water_cc-pVTZ.out`, `compute/ch20/ch20_03_water_6-31G.out` (the last three
are the stored outputs of the rerun listings), and the regenerated `compute/out/ch20_0N.tex` and
figures.

## Builds and checks

- Compute: `ch20_01.py` to `ch20_04.py` rerun, exit 0 (the listing checks of 20.3 and 20.4 pass, and both assert the printed run command); `tools/si_comma_check.py`: 0 hits; `build_figures.ps1`: exit 0.
- Print: `build_print.ps1`, veraPDF PDF/UA-2 PASS (after the fix-up round below). Chapter 20 is printed pages 371-392.
- Column gaps, pages 370-393: first build, page 377 L ended 11% short; cause: the paragraph before 20.2's listing ended inside the group `{\small\interlinepenalty=10000 ...}`, so the whole paragraph became unbreakable (and took the small leading). Fix: `\par` before the group in 20.2, and before the `{\small` groups of the 20.3 and 20.4 listings (same leading issue). Rebuild: 0 columns over 10%.
- HTML (LaTeXML with `--timeout=2400`, built before the `\par` fix, which changes only print line breaking): axe-core on 42 pages (Ch20, its sections, the practice and solution pages, front and back matter, index) at 320 and 1000 px, details closed and open, 168 runs: 0 violations; only Chx1.html (front matter, known) wider than 320 px. Both Psi4 listings render as `pre.ltx_verbatim` in Consolas/monospace with straight quotes.
- prose_stats: 20.1 0 short openers, 0.7 colons per 1k; 20.2 1, 1.1; 20.3 0, 0.8; 20.4 1, 0.9.
