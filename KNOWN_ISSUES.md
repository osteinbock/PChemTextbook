# Known issues, version 2.1.1

Errors and limitations known at the release of version 2.1.1 (November 2026), for each edition. Please report new problems as GitHub issues.

## English edition

The corrections found before release are in 2.1.1. Six
errors found since, by an AI evaluation of the whole book and confirmed by hand, are listed below; none changes a
central result. Report new problems as GitHub issues.

### How the book was checked

- Written by Claude (Anthropic) agents under the editor-in-chief's review; every number comes from a script and the
  data registry. Version 2.1.1 corrects about 40 errors and imprecise statements found by outside reviews (ChatGPT,
  Perplexity, an HTML accessibility audit) and by the editor-in-chief's own reading. More will remain: a textbook of
  650 pages written this fast will contain errors that no review has found yet.
- Accessibility claims cover what automated tests show: PDF/UA-2 (veraPDF), axe-core (0 violations in 964 page runs),
  reflow at 320 CSS px. **No test with a screen reader (NVDA, JAWS, VoiceOver) or with students using assistive
  technology has been done.** The HTML edition is designed to meet WCAG 2.1 AA; it has not been certified.

### Errors found after release (confirmed 2026-11-27)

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

### Layout

- Nine of the 23 multi-line displays the editor-in-chief asked to tighten keep their 2.1 layout, because the joined
  line would not reflow on a 320 px phone screen (pp. 53, 82, 180; Eqs. 11.12, 11.13; pp. 382, 498; Eq. 18.5 and
  Eq. 17.3 were already one line).
- Five wide displays and tables scroll inside their own box on a phone instead of wrapping. At widths below 320 px of
  content (for example a 320 px window with a Windows scrollbar), some inline formulas widen the page slightly.
- Three lines in the print edition run up to 1.4 pt into the margin.
- The "Long description" buttons under figures do not name their figure.
- The HTML edition has no interactive figures yet; they are planned for a later version.

### Content to revisit in a later version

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

## German edition

### What this edition is

- A machine translation of English 2.1.1 by Claude (Anthropic) agents, checked by independent Claude agents for
  meaning, language and fluency, chapter by chapter, and gated by automated checks (PDF/UA-2, axe-core, 320 px reflow,
  every number and label against the English). **No native German reviewer has read it, and none is promised.** The
  editor-in-chief read samples and decided the open questions.
- Everything in the English known-issues list applies here as well (no screen-reader test; equations left at their
  2.1 layout; content items for a later version).

### Specific to the German edition

- The notes on the data sources in the back matter stay in English, as the book states; titles and quotations of the
  sources are original.
- Three photographs carry English labels in the image itself: the red blood cells in Fig. 7.6 ("Hypertonic",
  "Isotonic", "Hypotonic"), the fuel-cell cross section in Fig. 9.3, the hydrogen tank in Fig. 25.8. The captions and
  long descriptions explain them in German.
- Two new terms of 2.1.1 are not yet in the term base: „Parameter der effektiven Ladung" (Fig. 18.2) and the panel
  title „3p_z, geöffnet" (Fig. 17.6).
- Version 2.1.1 rewrote the figure captions into short full sentences (the editor-in-chief found them hard to read);
  one meaning error this pass introduced was found and fixed before release, others may remain.
- Chapter 17 is one page longer than in 2.1 (the six-panel Fig. 17.6).
- The book prints the address of the English HTML edition; the German HTML edition is in the folder `de/` of the
  same site, and the English start page links to it. The German book will print its own address in a later version.
- Section 5.3 says four times (key idea, misconception box, text, chapter summary) that the free enthalpy „sinkt … mit
  einer Steigung, die gleich der Entropie ist"; the slope is −S. Equation 5.25 and the calculations are right. To be
  reworded in a later version (found by ChatGPT's sanity review of 2.1.1).
- The Psi4 version 1.11 is printed as „1,11" in Section 20.4, also in the output of `psi4 --version` (the version
  number passes through the decimal localization); the commands in the listing are unaffected. Later version.
- HTML, for screen readers only: the contents lists on 13 pages carry the label "Contents: …" in English, and a few
  data-table headers speak subscripts as "m sub l" (the English word), because the shared HTML post-processor runs
  before the edition sets the page language (found by the Chinese pipeline agent, 2026-11-26). Fixed by running the
  language step first; later version.
- HTML, for screen readers only: a decimal inside a quantity's spoken label can read "298 , 15 K" (the comma split from
  the digits); found by the Indonesian build checker, 2026-11-26. Later version.
- Constants page: the relative uncertainty is defined as the standard uncertainty divided by the constant; for the
  constant with a negative value, the electron g-factor g_e, it should be divided by the magnitude
  of the constant (found in ChatGPT's reviews of the Chinese and Indonesian pilots, 2026-11-26). Candidate for 2.2.

## Spanish editions

### What this edition is

- A machine translation of English 2.1.1 into neutral Latin American university Spanish by Claude (Anthropic) agents,
  checked by independent Claude agents for meaning, language and fluency, and gated by automated checks (PDF/UA-2,
  axe-core, 320 px reflow, every number and label against the English). Two outside readings by other AI models
  (ChatGPT's review of 2.1, two Perplexity reads) found it natural, competent textbook Spanish and led to the 2.1.1
  corrections. **No native Spanish reviewer has read it, and none is promised.**
- Everything in the English known-issues list applies here as well.

### Specific to the Spanish edition

- Regional vocabulary varies across Latin America; the book uses one neutral form and lists the regional
  alternatives in an appendix. Some choices are open questions for a native reader (59 rows of the term base), among
  them three terms new in 2.1.1: *parámetro de carga efectiva* (Fig. 18.2), "3p_z, en corte" (Fig. 17.6) and
  *núcleo ajeno al grupo* (Section 24.2).
- Three photographs carry English labels in the image itself: the red blood cells in Fig. 7.6, the fuel-cell cross
  section in Fig. 9.3, the hydrogen tank in Fig. 25.8. The captions and long descriptions explain them in Spanish.
- Some worked examples give their Method in the usted imperative, others with nosotros; both are normal in Latin
  American textbooks and were left as they are.
- Version 2.1.1 rewrote the figure captions into short full sentences; meaning errors this pass introduced were looked
  for and fixed before release, others may remain.
- Chapters 11 and 22 are one page longer than in 2.1.
- A decimal-comma edition is published alongside the decimal-point edition; its content is identical, and the two
  HTML start pages link each other.
- The book prints the address of the English HTML edition; the Spanish HTML editions are in the folders `es/` and
  `es-coma/` of the same site, and the English start page links to them. The Spanish books will print their own
  addresses in a later version.
- In the decimal-comma edition the Psi4 version 1.11 is printed as "1,11" in Section 20.4, also in the output of
  `psi4 --version`; the commands in the listing are unaffected. Later version.
- Printed page 475 (Chapter 22, PDF page 489) holds only the last two lines of a practice problem; the page break is to
  be tightened in a later version. A few other exercise tails also leave a page mostly empty (printed pp. 252, 265,
  546). Found by ChatGPT's sanity review of 2.1.1.
- HTML, for screen readers only: the contents lists on 13 pages carry the label "Contents: …" in English, and a few
  data-table headers speak subscripts as "m sub l" (the English word), because the shared HTML post-processor runs
  before the edition sets the page language (found by the Chinese pipeline agent, 2026-11-26). Fixed by running the
  language step first; later version.
- HTML of the decimal-comma edition, for screen readers only: a decimal inside a quantity's spoken label can read
  "298 , 15 K"; found by the Indonesian build checker, 2026-11-26. Later version.
- Constants page: the relative uncertainty is defined as the standard uncertainty divided by the constant; for the
  constant with a negative value, the electron g-factor g_e, it should be divided by the magnitude
  of the constant (found in ChatGPT's reviews of the Chinese and Indonesian pilots, 2026-11-26). Candidate for 2.2.
