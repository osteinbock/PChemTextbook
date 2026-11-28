# Known issues: Spanish edition, version 2.1.1 (draft for OS, 2026-11-25)

Draft in English for OS; the Spanish wording for the release notes follows once OS approves the content.

## What this edition is

- A machine translation of English 2.1.1 into neutral Latin American university Spanish by Claude (Anthropic) agents,
  checked by independent Claude agents for meaning, language and fluency, and gated by automated checks (PDF/UA-2,
  axe-core, 320 px reflow, every number and label against the English). Two outside readings by other AI models
  (ChatGPT's review of 2.1, two Perplexity reads) found it natural, competent textbook Spanish and led to the 2.1.1
  corrections. **No native Spanish reviewer has read it, and none is promised.**
- Everything in the English known-issues list applies here as well.

## Specific to the Spanish edition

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
