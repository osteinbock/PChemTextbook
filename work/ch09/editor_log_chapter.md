# Chapter 9 editor log: chapter reader's flags

Chapter editor, 2026-11-13. Flags: `work/ch09/flags_chapter.json` (checker "chapter", C1–C23).
Working copy: `sandboxes/c09`; only Chapter 9's files were edited (`src/ch09_opener.tex`,
`src/ch09_0N*.tex`, `compute/ch09/ch09_0N.py`, the regenerated `figures/ch09_03_nerve.*`).
Orchestrator decisions applied: one printed form per quantity (Nernst slope 59.16 mV and its half
29.58 mV; RT/F at 298.15 K as 25.693 mV; ATP's ΔrG′° as 8.3 prints it, −32.49 kJ/mol at 298.15 K);
9.2's blood-pH citation fixed; the iron Your turn K from the printed E°; cell-diagram bars kept as
`\mathrel{|}` and `\mathrel{\|}`; no forward pointers beyond Chapter 9 (none were found to remove;
9.1 and 9.2 hold no pointer to a later section); notation decisions deferred.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener said corrosion turns Gibbs energy into work, which 9.3 denies, and had no number | "Why it matters" rewritten (68 words): batteries and fuel cells, electrolysis backward (aluminum), rusting iron as a short-circuited cell whose Gibbs energy leaves as heat, a nerve cell resting about 70 mV negative (`\val{s93-rest-m}`) |
| C2 | accept | Prerequisites must be specific sections by `\ref` | "Before you start" rewritten (61 words) in the "We use …" form of the Chapter 7 and 8 openers: 2.1, 3.2, 4.4, 5.1, 5.3, 7.5, 8.1, 8.3 |
| C3 | accept | One printed Nernst slope at 298 K (59.16 mV) and its half from the same value | `ch09_03.py`: `s93-cc-1/2/4` from the printed 59.16 → 59.16, 29.58, 14.79 mV |
| C4 | accept | RT/F at 298.15 K was printed as 25.7 mV, 0.025693 V and 25.693 mV | One form, 25.693 mV: `s91-RTF` 25.7 → 25.693 (and `s91-e6-ratio` from it); 9.2's text now prints `\SI{\val{s92-RTF-mV}}{\milli\volt}` = 25.693 mV, its calculations keep the same value in volts, 0.025693 V |
| C5 | accept | 8.3 says nothing about blood pH and temperature; it shows that neutral water's pH moves with temperature | 9.2 In practice: "because pH values change with temperature, as these buffers and the pH of neutral water (Section 8.3) show" |
| C6 | accept | ln K rounded to −94 before exponentiating gave 2×10⁻⁴¹; the printed E° = −1.21 V gives 1.2×10⁻⁴¹ | `ch09_02.py`: K from the unrounded ln K of the printed E°; ln K printed to 0.1 (−94.2); K ≈ 1×10⁻⁴¹ (asserted) |
| C7 | accept | Body-temperature constants printed at two precisions; R as 8.3145 and 8.314 | 9.3's slope at 310 K printed 61.51 mV as in 9.2 (`s93-slopeB`); 9.1's exercise now prints R = 8.3145 (`s91-R`); its RT/F at 310 K is gone (C15) |
| C8 | accept (partly deferred) | JSON dropped CODATA's trailing zeros | 9.2: S°(H₂) 130.680, S°(K⁺) 101.20; 9.1: S°(Cl⁻) 56.60, S°(OH⁻) −10.90 (decimals from the CODATA uncertainty). ΔfH°(H₂O, l) stays −285.83, as the registry and CODATA give it; that 3.2 and 5.1 print −285.8 is for the part editor |
| C9 | accept | 9.3 printed −32.5 against 8.3's −32.49 and compared a 298.15 K value with a pump at 310 K | Problem exr-ch09-app-pump: (c) computes ΔrG′° = −32.49 kJ/mol at 298.15 K "and the pH, pMg, and ionic strength of Section 8.3", then compares 8.3's 310 K value, −32.55 kJ/mol, with the pump, saying it is the value for the pump's temperature; (d) uses the 310 K value. `ch09_03.py` recomputes both from the registry with 8.3's rounding and asserts equality with 8.3's printed values; `need` 12.4 kJ/mol, Q′ ≤ 8×10⁻³ |
| C10 | accept in part | Re-displays of 9.1's and 9.2's equations in 9.3 say a thing twice; 9.2 should cite Eq. eq-ch09-cel-drgstd | 9.3 lead: display replaced by "ΔrG = −zFE (Eq.~\ref{eq-ch09-cel-drg})" in the sentence; 9.3 corrosion: Nernst display replaced by "Eq.~\ref{eq-ch09-nrn-nernst}"; 9.2 cites Eq. eq-ch09-cel-drgstd (copper reaction) and Eqs. eq-ch09-cel-drg and drgstd (Nernst step). Rejected: replacing 9.2's display of 8.1's ΔrG = ΔrG° + RT ln Q, the first line of the Nernst derivation, which the 9.2 packet asked for |
| C11 | accept | The neutrality argument is 9.1's | 9.2's first paragraph keeps its first sentence (citing 9.1) and goes straight to the agreed zero |
| C12 | accept | "E does not scale with the coefficients" taught five times | Dropped the parenthesis in 9.2's Your turn and the last sentence of 9.1's Your turn answer |
| C13 | accept | The glass electrode's response and 9.3's membrane physics were not connected | 9.3, after Eq. eq-ch09-app-mem: "The glass membrane of Section 9.2 responds to hydrogen ions alone, and the same equation with z_J = 1 gives its Nernst slope." (backward reference) |
| C14 | accept | The figure showed the Your turn's answer (−91 mV) before the question | Chloride bar removed from Figure fig-ch09-app-nerve (plot, CSV, long description "Four short horizontal bars …"), its caption sentence on chloride removed; the text's chloride sentence now points to the Your turn instead of the figure. Rendered and checked |
| C15 | accept | RT/F at 310 K duplicated 9.3's Worked example | exr-ch09-cel-rtf part one now at the smelter's 1233 K (`s91-al-T`): RT/F = 106.3 mV, about 4.1 times 25.693 mV; part two unchanged |
| C16 | accept | The text gives the fluoride and calcium slopes | exr-ch09-nrn-ise now asks for a nitrate electrode (well water, z_J = −1) and a magnesium electrode (clinical analyzer, z_J = 2); solution reworded |
| C17 | accept | 9.2 set whole reactions in one `\mathrm`, with `2e^-`, no state labels in places, and no break point for 320 px | Every running-text reaction in `ch09_02.tex`, its exercises and solutions now in 9.1's form: each species in its own `\mathrm` with state, `2\,\mathrm{e^-}`, split at the arrow. The table's text-mode rows unchanged (documented LaTeXML choice) |
| C18 | accept | Literal "°C" and "K" after `\val` in 9.2 | `\SI{…}{\celsius}` and `\SI{…}{\kelvin}` in 9.2's text (four places) and exercises (two) |
| C19 | accept | 9.3 could now cite 9.2's table; Sn²⁺/Sn is not in it | "the table" and "the compilation … this chapter uses" → Table~\ref{tab-ch09-nrn-series}; Sn²⁺/Sn "in the compilation behind Table 9.x". Ni²⁺/Ni (9.1 exercise) needs no change: the exercise gives the measured cell potential |
| C20 | accept | "Open-circuit voltage" undefined | "the same cell potential at zero current (Section 9.1), its open-circuit voltage" |
| C21 | accept | Subscripts 1, 2, 3 not assigned | The three iron half-reactions are named half-reaction 1, 2 and 3 where written, with states |
| C22 | accept | Key idea of 34 words | Reader's wording (29 words), without the equation |
| C23 | accept | `\term{Corrosion}` indexed with a capital | `\opchemterm{Corrosion}\index{corrosion}` |

Counts: 23 flags; 21 accepted, 2 accepted in part (C8, C10; the parts not taken are one deferral
and one rejection), 0 rejected outright, 0 deferred outright.

**Deferred to the editor-in-chief / part editor**
1. ΔfH°(H₂O, l): CODATA and the registry give −285.83 kJ/mol (9.1's exr-ch09-cel-brine prints it so);
   Sections 3.2 and 5.1 print −285.8. One form for the book is a Part I decision (C8).
2. The Chapter 9 notation batch (`work/ch09/notation_proposals_ch09.md`) is untouched: every proposal
   waits for the part editor; nothing was decided here.

**Rejected part:** C10's replacement of 9.2's display of ΔrG = ΔrG° + RT ln Q by a reference. It is the
first line of the Nernst derivation that the 9.2 packet asked to display once, unnumbered; a
derivation starting from a shown equation is not a repetition.

**Checks after the edits (2026-11-13, sandboxes/c09).** Compute scripts rerun through
`build_figures.ps1`; the nerve figure was rendered and looked at (four bars, labels clear). Print:
veraPDF `PASS book_print.pdf ua2`, no undefined or multiply defined references. Column gaps on
Chapter 9's pages (156–171): 0 columns over 10%. HTML: axe-core on Ch9, Ch9.S1–S3, Ch9.Sx1–Sx2,
the solution pages and the index (18 pages, 72 runs at 320 px and 1000 px, details closed and open):
0 violations, no page wider than 320 px. Prose stats: 9.2 has 0 short openers and 0.6 colons per
1,000 words; 9.3 has 0 and 0.3.
