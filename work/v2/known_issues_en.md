# Known issues: English edition, version 2.1.1 (draft for OS, 2026-11-25)

Draft for the GitHub release notes and the Zenodo record. The corrections found before release are in 2.1.1. Six
errors found since, by an AI evaluation of the whole book and confirmed by hand, are listed below; none changes a
central result. Report new problems as GitHub issues.

## How the book was checked

- Written by Claude (Anthropic) agents under the editor-in-chief's review; every number comes from a script and the
  data registry. Version 2.1.1 corrects about 40 errors and imprecise statements found by outside reviews (ChatGPT,
  Perplexity, an HTML accessibility audit) and by the editor-in-chief's own reading. More will remain: a textbook of
  650 pages written this fast will contain errors that no review has found yet.
- Accessibility claims cover what automated tests show: PDF/UA-2 (veraPDF), axe-core (0 violations in 964 page runs),
  reflow at 320 CSS px. **No test with a screen reader (NVDA, JAWS, VoiceOver) or with students using assistive
  technology has been done.** The HTML edition is designed to meet WCAG 2.1 AA; it has not been certified.

## Errors found after release (confirmed 2026-11-27)

Found by a GPT evaluation of all 101 sections and checked by hand against the printed pages; every number below was
recomputed. Page numbers are printed page numbers. The full record is in `work/human_review/confirmed_issues.md`.

- **Section 22.2, p. 418, rotational selection rule.** The parity argument that excludes ΔJ = 0 is stated for all
  rotors, right after symmetric and asymmetric rotors are introduced. It holds for linear rotors only; nonlinear
  molecules have ΔJ = 0 lines, such as water's 1₁₀ ← 1₀₁ line at 556.936 GHz. The paragraph should begin "For a
  linear rotor" and say that nonlinear molecules also show ΔJ = 0 lines.
- **Section 14.4, pp. 280–281, Example 14.4.** The example calls Δp = ħ/(2Δx) "the smallest spread of momentum" an
  electron within one Bohr radius can have, and 3.40 eV its smallest kinetic energy. These are lower bounds that no
  confined state reaches; the particle in a box of width 2a₀ gives π times the spread and 33.6 eV. The
  order-of-magnitude conclusion stands. The same wording appears in the Your turn and in P14.26–P14.27 and their
  solutions (pp. 285, 586).
- **Section 22.1, p. 413, end of "Three ways light and a molecule meet."** The text says the share of absorption
  that survives stimulated emission "differs by many powers of ten" across the ladders of Table 22.1. For CO at
  298 K that share runs from 1.8% for the first rotational line to nearly 100%. What spans many powers of ten is the
  population ratio of the two levels: 0.98, 3 × 10⁻⁵ and 10⁻¹³⁶.
- **Section 5.3, p. 100, last paragraph.** "A reaction enthalpy and a Gibbs energy at 298.15 K accordingly serve
  within a hundred kelvin or so of room temperature" is stated as a general rule. It holds for reactions with a
  modest heat capacity change, such as the ammonia synthesis of the example; with ΔrCp° = −200 J K⁻¹ mol⁻¹ the
  correction at 400 K is 3 kJ mol⁻¹.
- **Chapter 16 opening, p. 304.** The ring model is said to place "the first ultraviolet absorption of benzene near
  212 nm." Benzene's first absorption is the weak band at 254.8 nm (Table 16.1, p. 308); "first" should go.
- **Section 4.2, p. 74, Trouton's rule.** "Light molecules boiling at a few kelvin" does not fit hydrogen, which
  boils at 20.3 K. Better: "light molecules that boil within about 20 K of absolute zero."

## Layout

- Nine of the 23 multi-line displays the editor-in-chief asked to tighten keep their 2.1 layout, because the joined
  line would not reflow on a 320 px phone screen (pp. 53, 82, 180; Eqs. 11.12, 11.13; pp. 382, 498; Eq. 18.5 and
  Eq. 17.3 were already one line).
- Five wide displays and tables scroll inside their own box on a phone instead of wrapping. At widths below 320 px of
  content (for example a 320 px window with a Windows scrollbar), some inline formulas widen the page slightly.
- Three lines in the print edition run up to 1.4 pt into the margin.
- The "Long description" buttons under figures do not name their figure.
- The HTML edition has no interactive figures yet; they are planned for a later version.

## Content to revisit in a later version

- Section 20.4 compares correlation energies computed at geometries optimized separately for each method, so the
  differences also contain a small geometry-relaxation part (kept as is: the comparison is the usual practical one).
- The NO-oxidation rate constants in Section 10.5 follow the 2004 IUPAC evaluation, which the book cites; a newer
  data sheet recommends different values.
- About 150 wording items found by the German and Spanish translators and checkers, none an error of science or
  number (`translations/es/checks/english_22_candidates.md`, `translations/de/checks/fluency_for_os.md`), and
  ChatGPT's Spanish-review items that start in the English wording (for example "the s electrons penetrate the inner
  electrons", "a g state combines only with a u state", the title "collision frequency" for a pre-exponential factor
  in Example 11.1).
- Three photographs (Figs. 7.6, 9.3, 25.8) carry English labels in the image itself; this matters for the translations.
- Constants page: the relative uncertainty is defined as the standard uncertainty divided by the constant; for the
  constant with a negative value, the electron g-factor g_e, it should be divided by the magnitude
  of the constant (found in ChatGPT's reviews of the Chinese and Indonesian pilots, 2026-11-26). Candidate for 2.2.
