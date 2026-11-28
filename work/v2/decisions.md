# Version 2: the editor-in-chief's decisions on `discuss.md`

Answers of OS, 2026-11-21 (evening), verbatim where quoted. Options and IDs are in `discuss.md`.

**As recommended (OS: "as recommended: yes"):** D1, D2, D4, D5, D6, D7, D8, D9, D11, D12, D13, D14, D15, D16, D17, D18,
D19, D20, D21, D22, D23, D25, D26, D27, D28, D29, D31, D32, D33, D34, D35, D36, D37, D38, D39, D41, D42, D43, D44,
D45, D46, D47, D48, D49, D50, D51, D52.

- **D40:** OS's list reads "D39, D30, D41"; D30 is answered separately below, so the orchestrator reads this as D40
  (keep the Taylor expansion, with one plain lead sentence), to be confirmed.
- **D47 accepted**, so the projection is about +9 pages (639): no margin left under the +10 warning line.
- **D3:** "as recommended: yes, need help".
- **D10:** "my idea was the opening page of the English translation (a text box might be ok, but less cool)". So:
  the opening page of the English translation of the *Réflexions* (Thurston's translation, 1890; public domain), as
  the figure image, once its scan and license are checked on the file page and OS has seen it. A typeset text box is
  the fallback.
- **D24:** "hesitant yes, but what if the text requires precision? also will one round mean i could still have five
  sig figs?" Pending: the orchestrator answers and proposes the exact rule text for `formatting.md` §7 for OS's ok.
- **D30:** "can i see an example?" Sample: `work/v2/samples/nu_fonts.pdf`. OS: "I like the vu in B (STIX Two) best."
  Decided: the ν glyph (U+03BD, U+1D708) from STIX Two Math, everything else TeX Gyre Termes; the same in the HTML CSS
  and the figure fonts.
- **D10 figure (OS, relayed by the v1 session, 2026-11-21):** "Carnot figure looks good but can be trimmed at the
  top." For the Chapter 4 edit: crop the blank top of `carnot_reflections_1897_p37.jpg` to just above "III." and record
  the crop in `registry/images.json` ("modification"). Caption as in `work/v2/images/carnot/fig4_6_review.tex`; long
  description = full transcription of the page.
- **Evening round before the overnight run (OS, 2026-11-21, answers to four questions):** D24 adopted as written
  (now in `formatting.md` §7). Downloads of the other approved figure candidates: "Yes, all of them" (license checked
  on the file page, recorded, failures listed for the morning, nothing published). Overnight: merge each chapter into
  `book/` after its checks pass, commit locally, never push, run the full builds; stop starting agents at **60%**
  weekly usage; questions go to a morning list and never block. Section 2.1: approved ("Section 2.1 looks good");
  the title gets its serial comma through the book-wide pass ([013] reverses the 2026-11-11 exception); "at rest as
  a whole" stays only at the first statement of the first law.
- **D17 (OS, 2026-11-21, late evening):** the DOE/Los Alamos vials rejected ("bad image. look for a better one");
  of three replacements OS chose the Rice University CdSe vials (Commons `File:CdSe_Quantum_Dots.jpg`, credited to
  Prof. Michael S. Wong, Rice University; CC BY-SA 3.0 with a VRT permission ticket), "but crop off the logo and bottom
  text just below logo and just above CdSe QDs text". A one-time exception to the "unmodified only" rule for CC BY-SA
  in `figures_and_accessibility.md` §1a (the rule itself unchanged): file
  `work/v2/images/qd_candidates/CdSe_Quantum_Dots_Rice_crop.jpg` (3263 × 2085 px, rows 180–2265 of the original);
  credit "cropped to remove the logo and the label", the cropped image stays CC BY-SA 3.0. The caption names CdSe and
  the alt text and long description repeat the five sizes (2.0, 2.5, 3.0, 3.9, 4.2 nm).
- **Page count (OS, 2026-11-22 morning):** "Accept +15". The projected growth of about +15 pages over v1 (data-card
  labels, wider practice-label column, D47, the other decisions) is accepted; no cuts.
- **Morning answers (OS, 2026-11-22):** (1) asked which symbols NEW-ch25-1 means: Λ, σ, κ, K‡, Δ‡E₀, ΔE₀ (approved by
  OS on 2026-11-15, never written into notation.md); awaiting his ok. (2) "fig numbers should be automatic (and
  correct)": the book has no hand-typed figure, equation, table or section numbers (checked: all through \ref); the
  rule file's "Figure 15.5" became "the quantum-corral image in Chapter 15". (3) P9.15: "apply our hopefully correct
  rules": the full-precision value 28.4507 rounds once to 28.5 (D24); the shown step gets guard digits so it reads
  28.451 (book-wide pass). (4) "skip clock, provide article link for ampules": D9 dropped; link sent to OS.
- **OS [012] opalescence (OS, 2026-11-22):** OS supplied Figure 2 of Kalabiński et al. (EPJ E 45, 73, 2022, CC BY 4.0)
  and its original caption; bottom row only (one ampoule at decreasing temperature: opalescence onset, milky near the
  critical temperature, then a meniscus), cropped; placed in 7.4 by an images agent. NEW-ch25-1 symbols: "symbols are
  ok" (now in notation.md §7–§8).
- **eqchain rule and 13.4 boxes (OS, 2026-11-22):** "1. yes approved; 2. keep them": the eqchain line is in formatting.md §6; Section 13.4 keeps its five boxes as an exception to "at most about four".
