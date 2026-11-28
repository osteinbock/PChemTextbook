# Known issues: German edition, version 2.1.1 (draft for OS, 2026-11-25)

Draft in English for OS; the German wording for the release notes follows once OS approves the content.

## What this edition is

- A machine translation of English 2.1.1 by Claude (Anthropic) agents, checked by independent Claude agents for
  meaning, language and fluency, chapter by chapter, and gated by automated checks (PDF/UA-2, axe-core, 320 px reflow,
  every number and label against the English). **No native German reviewer has read it, and none is promised.** The
  editor-in-chief read samples and decided the open questions.
- Everything in the English known-issues list applies here as well (no screen-reader test; equations left at their
  2.1 layout; content items for a later version).

## Specific to the German edition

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
