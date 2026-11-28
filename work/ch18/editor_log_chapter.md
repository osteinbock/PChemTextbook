# Editor log, Chapter 18: chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch18/flags_chapter.json` (24, checker "chapter").
Working copy: `sandboxes/c18` (Chapters 0–18 merged). Decisions follow the orchestrator's
instructions of 2026-11-15; files changed are Chapter 18's only.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener still printed the stub text | `src/ch18_opener.tex`: "Why it matters" (69 words: the two rules, 34 of 36 configurations reproduced, lithium's 5.392 eV against 14.0 times as much for the next electron, all through `\val{s183-…}`; no history, since no registry entry supports dates); "Before you start" (62 words) as references only, to 14.3, 15.1, 15.3, 16.2, 17.1, 17.2, 17.3, 1.4 and 4.1 |
| C2 | accept | Interim Part III rule: measured ionization energies at 0.001 eV, as stored | `compute/ch18/ch18_03.py`: `ie()` and the CSV print three decimals (text, Figure 18.x CSV, long description, practice items and solutions follow); 18.2's sentence "We keep three decimals … one more than usual …" deleted, since three decimals are now the rule |
| C3 | accept | One printed value of E_h/2 in the chapter | 18.1 `s181-ex-EeV` now −13.606 eV (was −13.61); 18.3 `s183-c2-half-eh` now 13.606 eV (was 13.6057), so C18.8's ratios use the same value as 18.2; no chain in the chapter needs more digits (checked: Z_eff of the alkali metals is unchanged at three figures) |
| C4 | accept | Same Li 2s–2p gap as 18.2 | `s183-li-2s2p` to four figures, 1.848 eV (was 1.85); four figures is the N3 limit for lithium levels |
| C5 | no change here (Chapter 19 item) | Chapter 19's editors keep 19.2's E₊ for the bonding level and add a sentence that 18.1 names its lower root E₋ | none; 18.1 left as it is |
| C6 | no change here (Chapter 19 item) | The repeated derivation is in 19.2 | none |
| C7 | no change here (Chapter 19 item) | Spin-function notation in 19.1 | none; 18.3 keeps α, β |
| C8 | no change here (Chapter 19 item) | Misdirected citations are in 19.1 and 19.3 | none |
| C9 | reject for Chapter 18 | 18.3's hedged statement on exchange is right and stays; any rewording is 19.1's | none |
| C10 | no change here (Chapter 20 item) | 20.1 must cite 18.3 only for the determinant and explain the invariance itself | none |
| C11 | accept | 18.3's challenge repeated 18.2's sodium Z_eff | `chl-ch18-pau-alkali` part (b) now asks for potassium, rubidium and cesium and takes sodium's value from P18.x (`\ref{prc-ch18-hel-sodium}`); solution rewritten to match; the script asserts that its sodium value equals the one 18.2 prints (1.84) |
| C12 | accept | P18.2 repeated 15.1's first practice item | `prc-ch18-app-electron` rewritten: E_1 of the 1.00 nm box is given; the student finds the gap of the trial function, scales it as 1/L² to a 10.0 nm quantum well (new context, model stated as chosen) and explains why the percent error does not change; solution and script (`s181-p2-L2`, `-fac`, `-gap2`) added |
| C13 | accept | P18.x(a) only doubled 17.2's count of the n = 4 shell | `prc-ch18-pau-shells` (a) now asks for the n = 5 shell and its subshells, including 5g (l = 4); solution adds the subshell split and one sentence on 5d, 5f, 5g; script keys `s183-p2-n5`, `s183-sub-g` |
| C14 | accept | 18.2 repeated 18.1's point that the second electron blocks separation | 18.2 now cites 18.1 ("as Section 18.1 noted") and gives the passage a new job: Eq. (helium Hamiltonian) shows which term is to blame, its last term with r₁₂; 18.1 unchanged (first place, two sentences) |
| C15 | accept | 18.4 copied 18.3's sentence word for word, without its hedge | Sentence "Electrons with parallel spins keep apart, and the energy is lower." deleted; the pointer to 18.3 carries the explanation |
| C16 | accept | Configurations typeset three ways | One form in all four sections, the 18.3 script's: upright letters, braced superscripts, explicit superscript 1, thin spaces (`1\mathrm{s}^{2}\,2\mathrm{s}^{1}`). 18.2: four places in the text, caption and practice; 18.4: text, practice and solutions (helium's 1s2s and 1s2p, mercury's 6s6p and carbon's 2p3p now carry superscript 1), figure labels (mathtext with thin space), long descriptions, alt text and CSVs in Unicode superscripts with a space between subshells, as 18.3's CSV and long description already did; 18.2's CSV header "1s2 core" now "1s² core" |
| C17 | accept | Half bond lengths at two precisions within 18.3 | The text now prints the table's values (`s183-tab-*-half`, 0.1 pm); the three-figure keys `s183-half-*` removed from the script |
| C18 | accept (air, with the reason) | 18.4 cites 17.3's doublet but prints air wavelengths | In practice box: the D lines stay in air (the analyst's values), with a clause that 17.3 gives the slightly longer vacuum wavelengths and a sentence on why analysts quote air wavelengths. Mercury's 253.65 nm (air) stays at five figures, against 13.2's 253.7: at four figures the air and vacuum values (253.65, 253.73) would print alike |
| C19 | defer to the editor-in-chief (notation batch) | E_b against Chapter 19's I | none; within Chapter 18, E_b and "the first ionization energy" in words are used consistently |
| C20 | defer to the editor-in-chief (notation batch) | Gaussian exponent α (18.1) against a (15.3) and ζ (20.3) | none; within Chapter 18 α is the exponent only in 18.1 and its practice items |
| C21 | defer to the editor-in-chief (notation batch) | S as overlap (18.1 C18.2) and total spin (18.4) | none; different sections, as notation.md §8 allows |
| C22 | accept (already satisfied in Chapter 18) | All Chapter 18 determinants use `\left|…\right|` | none in Chapter 18 (no `vmatrix` found); 19.2 and 20.2 are their chapters' items |
| C23 | accept | J was the one quantum number of the term symbol without `\term` | 18.4: `\term{total angular momentum quantum number}` at J (17.3 terms the same phrase for j; the index lists both places) |
| C24 | accept (Chapter 20 item, by the C2 rule) | 20.3 prints helium's first ionization energy at 0.01 eV | none in Chapter 18; Chapter 20 follows the 0.001 eV rule |

Counts: accepted 15 (C1–C4, C11–C18, C22, C23, C24), rejected 1 (C9), deferred 3 (C19–C21),
other chapters' items with no change here 5 (C5–C8 Chapter 19, C10 Chapter 20).

Deferred questions for the editor-in-chief (notation batch, `work/ch18/notation_proposals_ch18.md`):
1. C19: *I* for an ionization energy (Chapter 19) and *E*<sub>b</sub> for an orbital binding energy
   (18.2, 18.3), linked by one sentence in 18.2?
2. C20: one symbol for a Gaussian exponent in Part III (*α*, *a* or *ζ*)?
3. C21: a §8 row for *S* (overlap integral, total spin, entropy; never two in one section)?

## Builds and checks

- Compute scripts 18.1–18.4 rerun (all assertions pass); every `\val` key used in the Chapter 18
  sources is defined; `tools/si_comma_check.py sandboxes/c18`: 0 hits.
- `build_figures.ps1`: all compute scripts pass. The two 18.4 figures were rendered and inspected
  (new configuration labels fit, nothing overlaps).
- `build_print.ps1`: veraPDF `PASS … book_print.pdf ua2`. Chapter 18 is on PDF pages 330–343.
  `tools/column_gaps.py --pages 330-344`: 0 columns with a gap over 10 percent.
- HTML (LaTeXML with `--timeout=2400`): conversion complete. axe audit of Ch18, Ch18.S1–S4, Chx*,
  Chx*.Sx* and idx (32 pages, 128 runs at 320 and 1000 px, details closed and open): 0 violations.
  Wider than 320 px: Chx1.html (known) and Chx3.Sx2.html, a front-matter page ("The rule files"),
  where the long typewriter path `spec/figures_and_accessibility.md` does not wrap; not Chapter 18's.
- Not built: in this sandbox the generated `src/ch18.tex` inputs only the sections, and
  `src/solutions.tex` has no Chapter 13–18 entries, so the Practice items, Challenges and solutions
  of Chapter 18 (P18.2, P18.x shells, C18.8 changed here) are not typeset in either edition, and
  the three in-text references to practice items (`chl-ch18-app-tilt`, `prc-ch18-pau-parallel`,
  `chl-ch18-pau-alkali`) print as undefined, as do 51 such references in Chapters 13–17. The
  merged book must build them; all their `\val` keys exist.
- `prose_stats`: 18.2, 0 short openers and 0.3 colons per 1,000 words; 18.4, 1 short opener
  (unchanged from the draft) and 0.3 colons per 1,000 words.
