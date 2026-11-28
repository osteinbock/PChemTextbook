# All questions from the chapter leads (concatenated 2026-11-22T07:41:11; each lead applied its stated default)

## ch00

1. D49 / PC-212 (MathML grouping trial in Chapter 0): the lead brief skips pass 11, so no Chapter 0 source was changed; default: the pass-11 agent runs the trial on the Chapter 0 sites listed in `work/v2/changelog/ch00.md`.
2. D24 (c), 298.15 K in Section 0.1: kept (RT and the bond enthalpies there are tabulated at the standard temperature, as on the constants page); default: keep, unless you want "room temperature (298 K)" in the RT comparisons, which would change about ten printed ratios in their last digit.
3. PC-031 at v1 P0.11: the synthetic tracer reading changed from 71.1 to 71.0 MBq (now generated with the printed 8.02 d) so that the full-precision chain returns 8.02 d; default: keep 71.0 rather than printing an answer of 8.03 d.
4. D32 "Tools for estimates": the scaling paragraph uses chosen drop sizes (1 mm and 10 µm), not registry data; default: keep them as stated conditions, like the 100 m altitude step of the same section.
5. D47 conceptual items placed in 0.2 and 0.3 (none in 0.1), so P0.1–P0.6 keep their v1 numbers; default: keep.

## ch01

1. Registry edits went into `book/registry/data.json` and `images.json` directly (Edit tool, two entries: new `history.guericke-air-pump`, `date_note` on `history.onnes-vdw-photo-1908`; Fig. 1.9 date and note in `images.json`), because `v2_merge.py` does not copy the registry; the sandbox copy has the same two data.json edits. Default: keep them there.
2. D24 in Chapter 1 prose: five-figure Tc values now print to three figures (304 K, 126 K, 647 K), but the four-figure values that the chapter repeats in its solutions (7.587 mol/L in the 1.4 misconception box, 151.4 K and 228.7 K in the corresponding-states paragraph) stay at four, so one state has one printed value. Default: keep four there.
3. Water's van der Waals a in the 1.4 prose prints as 5.5 (two figures) rather than 5.53, because 5.53 (correct for a = 5.53496) would look like a misprint beside the table's 5.5350. Default: 5.5.
4. Critical opalescence (OS [158], D35, a Chapter 2 item) was written by the Chapter 1 lead, because the file is ch01_04.tex. Default: the Chapter 2 letter points to it.
6. The four checkers could not be started overnight (agent limit); the lead self-checked, and the orchestrator later ran four independent checkers, whose 13 flags are resolved in `work/v2/flags/ch01_editor_log.md`. Default: none open.
5. The two conceptual items (D47) went to Sections 1.2 and 1.3 (kinetic energy against speed; why attractions lower the pressure), which renumbers P1.7–P1.22 by one or two. Default: keep.

## ch02

1. Example 2.3: ΔU is now 55.0 kJ (was 55.1, the sum of rounded terms), shown as "With one more digit kept in q_p and w, ΔU = 66.67 kJ − 11.64 kJ = 55.0 kJ" while q_p is stated as 66.7 kJ above. Default: keep this guard-digit line.
2. Rising air (2.4): the Quick example's cooling is now 9.71 K (was 9.8, a difference of rounded temperatures); the next sentence, which reused that number as a rate for "every additional kilometer", now says "cools by about as much" instead of giving 9.7 or the textbook lapse rate 9.8 K/km. Default: as written.
3. D24 (c): the six 298.15 K in 2.4 and 2.5 (Table 2.2–2.4 notes, nitrogen's C_p,m, C_V,m and μ_JT, α = 1/T) stay, because they are the conditions of reference data or of a value computed at that temperature. Default: keep 298.15 K there.
4. D47: the two conceptual items (2.2, paths; 2.3, C_p,m − C_V,m = R) carry a "(Concept)" label, like the "(Math skill)" label of other items. Default: keep the label.
5. OS [013]: the new title "Systems, work, and heat" also needs `outline/part1_thermodynamics.md:58`, which is outside the chapter's files. Default: left for the orchestrator.

## ch03

- OS [159]: the link between the plimsoll sign and the ship's load line has only a Wikipedia caption as a source (the Plimsoll facts themselves come from Royal Museums Greenwich); is that enough for the registry? Default: kept, both sources recorded in `history.plimsoll-load-line-1876`.
- Registry: the new history entry was added to `book/registry/data.json` as well as to the sandbox, because `tools/v2_merge.py` does not copy the registry and the Chapter 3 script needs the year. Default: kept in both.
- D47: the two conceptual items sit in Sections 3.1 (why a standard reaction enthalpy is well defined) and 3.3 (Kirchhoff's law from the sign of Δ_rC_p°), none in 3.2, whose misconception box already asks the bond-breaking question. Default: as written.
- PC-033 broad check: the 3.3 Key idea ("ΔU at constant volume and ΔH at constant pressure") is left without "with expansion work only", because it speaks of a calorimeter. Default: no change.

## ch04

One line each, with the default the lead took.

1. D24 in prose: applied, as in Section 2.1, to numbers of five or more figures; four-figure results such as R ln 2 = 5.763 J/(K mol) stay. Default: leave four-figure results (about 80 sites in Chapter 4 alone).
2. D24 guard digits, P4.4(a): 37 °C is printed and used as 310 K (the conversion rule of formatting §7), so the answer stays 9.05 kJ/(K mol), not the 9.04 that 310.15 K gives. Default: keep 310 K.
3. D24 guard digits, P4.13: the script divides the registry's full ΔvapH by 77.355 K (72.13); the printed rounded inputs give 72.14. Default: keep the full-precision 72.13, as D24 (a) asks.
4. OS [048] ripple: the triage asked to point the "We check this below" sentence of 4.2 to 4.3; 4.2 already has its one forward pointer to 4.3 at its end, so the new 4.3 paragraph points back to 4.2 instead. Default: no new forward pointer in 4.2.
5. Key idea length: the new Key ideas of 4.3 (OS [042]) and 4.4 (PC-633) have 35 and 32 words; formatting.md §4 says at most about 30, while style_guide.md §13 gives 40–70 words for the same field. Default: keep them, and let §4 rule; the two rule files should be reconciled.
6. D10 (Fig. 4.6): the crop of the Thurston page and its images.json "modification" are left to the images agent, as the task said, although decisions.md assigns the crop to the Chapter 4 edit. Default: images agent.
7. PC-874 (Giauque and Stout read in the original JACS paper) needs library access; deferred to a registry agent. Default: defer.
8. D47: the two conceptual items are in 4.1 (why ink spreads but never gathers) and 4.4 (why elements have positive standard entropies but zero formation enthalpies). Default: keep these two.

## ch05

1. D24 "a printed value is never fed back": Section 5.1 deliberately computes every reaction quantity from the
   rounded Table 5.1 entries, so a student summing the table gets the book's numbers. Default: kept (only the five
   PC-031 sites were changed); say if you want the table sums carried at full precision too.
2. D24 (c) 298.15 K: Chapter 5 prints 298.15 K about 30 times, nearly all for standard data or for water data that
   enter printed arithmetic (Tα, Tα/κ_T). Default: kept everywhere; switching Section 5.2 to "298 K" would change its
   worked chains.
3. PC-829 registry edit: the new field species.H2.eos.R_series was written to both the sandbox and book/registry
   (the merge tool does not copy the registry). Default: keep both; say if registry edits should go elsewhere.
4. D47 items carry the label "(Concept)", as the Chapter 2 and 3 items do. Default: keep the label.

## ch06

1. PC-232: the NIST WebBook lists no enthalpy of fusion for CO2 and secondary values disagree (9.02 vs 8.65 kJ/mol), so C6.5(c) gives the checked Span–Wagner melting slope (46.8 bar/K) instead of ΔfusS. Default: keep the slope.
2. OS [041]: placed as two paragraphs in 6.3 with dp/dT = Δα/Δκ_T derived in one sentence; one number (He-4 lambda point 2.18 K, BIPM ITS-90 guide); the Curie point of iron is named without a number. Default: keep as written.
3. D24 in prose: five-figure fixed-point data (273.15, 273.16, 373.12, 647.10 K; 220.64 bar; 216.59, 304.13 K) stay, since 6.1–6.3 compare several at the fourth or fifth digit; only 611.657 Pa (→ 612 Pa) and non-standard 298.15 K (→ 298 K) were rounded. Default: keep.
4. D47: the two conceptual items open the practice groups of 6.2 and 6.4, which renumbers P6.8–P6.25 by one or two. Default: keep.
5. Open queue item 16 (degree sign for contact angles in 6.4, Example 6.4 and P6.22) is untouched. Default: no action until you decide.

## ch07

Chapter 7 lead, 2026-11-22. One line each, with the default the lead took overnight.

1. OS [056]: should the other formula subscripts follow x_ethanol (γ_C2H5OH in 7.5, x_C6H6 in Fig. 7.3 and the eutectic text of 7.4, p_C6H6 in P7.9)? Default: no, only the ethanol axis and the five places that name it (plus y in P7.26's same sentence). The style checker (S8) notes the mixed labels this leaves in 7.5:56 and 66 and in the P7.26 solution; they follow your answer.
2. D24: in worked examples the shown intermediates are now rounded results of an unrounded chain, so a printed sum can differ in its last digit from its printed parts (Example 7.1: 140.0 + 439.1 → 579.2 mL; P7.2: 1073.89 − 1062.16 → 11.72 mL). Default: keep, as the rule says; the alternative is one guard digit on the shown intermediates. About twenty steps are affected (list in the letter's D24 entry; P7.16 the largest, 1.34 × 58.443 printed as 78.6 g).
3. D24 (c): Section 7.5 keeps 298.15 K (activity-coefficient and permittivity data at the standard temperature) and 7.2 keeps it in the K_H table and the prompts, where RT is computed; only five narrative sentences of 7.2 now say 298 K. Default: as described.
4. PC-892: the article's own method and pressure (laser scattering, saturation pressure) are recorded only as the reviewer's report, because the ACS page refused automated access. Default: leave the registry note as is until someone reads the abstract.
5. OS [012] and OS [161]: both photographs, and the one sentence on critical opalescence in 7.4, are left to the images agent. Default: as planned in the lead brief.

## ch08

Each line: the question, then the default the lead applied so the night could go on.

1. **C13 (os_queue item 10):** should the prime mark only transformed quantities, with the clinical pK′ of blood (8.3 In practice box) named in words instead? Default: no change; pK′ stays as clinicians write it, and the box already says it is an apparent constant.
2. **C15 (os_queue item 10):** with gas mole fractions now written x_B (PC-069, NEW-ch08-2), Sections 8.3 and 8.4 still use the local pure number x = ξ/mol (8.4) and x for the amount ionized per liter (8.3), so lines such as x_NH3 = 2x/(4 − 2x) appear. Keep the local x, or write ξ/mol in 8.4? Default: kept the local x (the subscript tells them apart; a rename would touch about 60 equations and the solutions).
3. **C18 (os_queue item 10) and D24:** Chapter 8 keeps standard reaction Gibbs energies to 0.01 kJ/mol because they enter exponentials. Default: kept the digits, and one sentence in the 8.1 Math note now says why (0.1 kJ/mol changes K by about 4%), instead of a sentence in every section. Rounding all of them to 0.1 kJ/mol would change about 40 printed values and every K derived from them.
4. **D24 guard digits at the nine PC-031 sites:** all three checkers found that full precision made some shown steps disagree with their own printed intermediates (7 × 5.71 printed = 39.96). Default: every shown step must reproduce its printed result; where one guard digit in the intermediate restores that, the D24 value is used (P8.17(a), P8.21, C8.10 of v1); where the difference is only the fifth figure of RT or a figure that a two-figure input does not justify, v1 stays (P8.2, P8.4(a), P8.11, P8.18, C8.6(b), C8.7(b)). Should the book instead print RT and RT ln 10 with guard digits in solutions, so that every site takes its D24 value?
5. **PC-105 (D36):** the new sentence on chloride complexes uses log β₁ = 3.27 and log β₂ = 5.27 from the USGS WATEQ4F database file (wateq4f.dat in the PHREEQC distribution), read on the file and added to `registry/data.json` under species.AgCl. Is a database file an acceptable source, or should the registry cite a primary compilation (Smith and Martell)? Default: WATEQ4F kept.
6. **PC-814 (charge of H₃O⁺, H₂PO₄⁻ in the HTML MathML):** not edited in Chapter 8; it needs the book-level wrapper or post-processing pass (pass 11). Default: deferred to the infrastructure agent.

## ch09

One line each, with the default the lead took.

1. D24 guard digits: applied at the six PC-031 sites only (Ex. 9.2 Your turn, P9.10, P9.15, C9.1, C9.4, C9.8, v1 numbers); the scripts still feed printed intermediates into later steps elsewhere (e.g. Ex. 9.1's Δ_rG° would become −212.2 instead of −212.3 kJ/mol, Ex. 9.2's ln K 13.90 instead of 13.89). Default: leave them, so displayed arithmetic stays consistent.
2. D24 at the PC-031 sites: where possible the shown step now carries a guard digit so the arithmetic checks (P9.10, C9.4, C9.8); P9.15 sits on a rounding boundary (298.15 × 95.4 = 28.44 and even 298.15 × 95.42 = 28.4495, while the unrounded value is 28.4507), so it prints 28.5 next to a step that gives 28.4 (numbers flag N2). Default: keep 28.5, as D24 (a) asks; the alternative is v1's 28.4.
3. D24 in prose: RT/F = 25.693 mV and F = 96485 C/mol stay at five figures, since the chapter's calculations use them. Default: keep.
4. D34: Bratsch-table differences in Example 9.1, its Your turn, P9.2 and 9.1's "Driving a reaction backward" now say "tabulated" instead of "measured"; the Bates–Bower potentials (Fig. 9.2, C9.4, C9.5) stay "measured". Default: keep.
5. PC-819: the triage wording says "porous membrane"; Daniell's membrane was a piece of ox gullet. Default: keep "porous membrane" (no anecdote added).
6. D47: the two conceptual items are in 9.1 (zero-current reading against voltage under load) and 9.2 (the zero of the hydrogen electrode). Default: keep these two.
7. D12 and D14 (MEA micrograph in 9.3 Fuel cells; corrosion micrographs with two sentences in 9.3 Corrosion): left to the images agent, including the two D14 sentences. Default: images agent.

## ch10

1. D24 guard digits: the Chapter 10 scripts compute worked steps from printed inputs by design. Only the PC-031 sites
   (P10.11, P10.22b, C10.4, C10.6c, Example 10.4 Your turn) were changed; C10.13(a–b) was left at v1 (8.4%, against 8.5% with guard digits), because its solution prints every intermediate ratio. In two of them the printed
   arithmetic no longer reproduces the last digit from the printed intermediates (C10.4: 1.03 × 39 s, now 41 s;
   C10.6c: 8.6 h − 7.5 h, now 1.2 h), so the solutions say that the result comes from the unrounded values. Default:
   kept that way; say if you prefer the v1 values there.
2. PC-364: the triage wording "±0.2 in log₁₀ k or more" does not hold, because the IUPAC reliability of the
   association low-pressure limit is ±0.10. Default: "±0.1 to ±0.3 in log₁₀ k", read from the registry.
3. D47 items carry the label "(Concept)", as Chapter 5's do (Chapters 2 and 3 have none). Default: keep the label.
4. Pass 15 (display line breaks): no display was joined, because each Chapter 10 break was set for the 320 px rule in
   version 1; a measured check of which ones would fit on one line was not run. Default: keep the v1 breaks.
5. PC-705, PC-734, PC-735 are `postprocess_html.py` changes for the whole book. Default: deferred to the book-level
   build; Chapter 10 needs no source change for them.

## ch11

1. OS [060]: the headings "A clock that runs downhill" and "Bromide switches the clock" and the title of Example 11.3 keep "clock" as a metaphor. Default: kept; only the four places that named the BZ reaction a "chemical clock" now say "chemical oscillator".
2. D24 in the scripts: `ch11_01.py` and `ch11_02.py` were written to compute every printed result from printed inputs (v1 rule). Version 2 converted the six PC-031 sites and the recomputed values (trehalase, bromide) to full precision; the rest of both scripts is unchanged. Default: leave the rest (each conversion moves last digits that a reader checks against the printed steps); convert more only if you want the whole chapter on the new rule.
3. PC-893 (registry note on JPL E118 for F + H2): the 10 MB JPL PDF could not be opened in this run. Default: deferred to the registry check; the printed text is not affected.
4. OS [064] photograph: placed by the images agent. Default caption recipe and keys are in `work/v2/changelog/ch11.md` ("Images for the images agent"); the first caption sentence must be written after someone looks at the photo (target patterns, spirals or both).
5. PC-801 / P11.12: the corrected trehalase k_cat (860 s^-1) was measured at 35 degC and pH 6.7, while k_non (Wolfenden and Yuan) is for 25 degC and pH 8.1. Default: the item keeps its instruction to take both constants as valid near room temperature, now with "measured at 35 degC" stated.
6. Conceptual items (D47): Chapter 11's two are in 11.1 (why OH + CH4 wastes most energetic collisions) and 11.3 (closed vial against flow reactor). Default: labeled "(Concept)"; 11.2 has none.

## ch12

1. PC-861: the primary paper for O₂ in water (Jordan, Ackerman and Berger, JACS 1956) is paywalled, so the medium (0.1 M KCl, phosphate) is not recorded in the registry. Default: deferred; can you open the paper (or accept the reviewer's report as the source)?
2. PC-894: the Methods page of Swaminathan et al. 1997 (PMC1184383, scanned) could not be read here, so P12.12 still says "the temperature of the measurement is not stated". Default: deferred until someone reads the Methods page; then change prompt and registry as the triage words it.
3. PC-862: citing Holz et al. 2000 directly needs their Table 1 (paywalled). Default: the unused 37 °C row is dropped now; the citation stays as is (reproducing open paper plus primary reference).
4. D24 (b): 298.15 K → 298 K wherever it only named the data condition (Section 12.1 and its practice items; water's mean speed and viscosity in 12.2); kept where a calculation on the page uses it. Default: as done; say if you prefer "25 °C" in those places.
5. D24 (a): values that a practice item gives as data (e.g., 0.798 mPa s in P12.14, κ in P12.7) are used as given, and only intermediate steps are carried at full precision. Default: as done.
6. Pass 5, opener: "A glutamate molecule diffuses across the synaptic cleft … in about 0.61 µs" → "Glutamate molecules spread across …", to match PC-061 (the 0.61 µs is an rms time, not one molecule's arrival). Default: as done.
7. Outline: `outline/part2_kinetics.md` (lines 32, 64, 116) still has "Diffusion, viscosity and heat flow" and, at 66–67, the wrong "about a millisecond" for the synapse (os_queue #14). Default: left to the orchestrator (not a chapter file).

## ch13

1. OS [018] / D16: Figure 13.11 is redrawn in the head-on geometry, simplified (no wavefront or crest lines, rays that do not cross, Δs = d sin θ labeled); the caption lost its "outgoing crests in step" sentence with the crest lines. Default: as drawn; please look at `sandboxes/v2c13/figures/ch13_04_paths.pdf`.
2. PC-031, P13.22: the exact constants give 62.56 µm, on the rounding boundary; the solution's printed four-figure constants give 62.5. Default: keep 62.5 (changing it would make the printed steps disagree with the answer).
3. D24, Example 13.3 (graphite): its printed chain gives 814 cm⁻¹ (24.4 THz / c); the unrounded value is 813.2. Not a PC-031 site. Default: keep 814 (v1), so the printed steps and the answer agree.
4. D24, 298.15 K in 13.3: changed to "room temperature (298 K)" in two prose places; kept where it names the JANAF row a computation uses (Example 13.3, the graphite step ratio, the fit). Default: as done.
5. PC-882: the published slit geometry (62/272 nm, read on the published PDF) replaces the preprint's 50/280 nm, so 179 → 184 µrad, 11 → 9 fringes, 18% → 23% in the central fringe. Default: as done (the triage asked for the registry check first; it is in `registry/data.json`).
6. D47: the two conceptual items are in 13.2 (why the classical cavity spectrum runs away and Planck's does not) and 13.4 (why the electron does not split at the slits); they renumber the items after them. Default: as written; please read the two answers.
7. os_queue #16 (degree sign for 50° and 360°): still open, `\degree` left in 13.1 and 13.4. Default: unchanged until you decide.
8. Pass 11: the inline ħ = h/2π (13.2 twice, a 13.4 solution) is left for the slash-denominator script; OS [077]'s "read h-bar" is in. Default: as done.

## ch14

- OS [085]: the phase clause belongs in 13.1 (`ch13_01.tex`, Chapter 13 group), which did not add it. Default: 14.1 keeps its own definition of phase (now indexed "phase (of a wave)"); the 13.1 clause is listed under Needed elsewhere.
- OS [086]: the two free constants are written A sin kx + B cos kx, the form and letters of Section 15.1, not A e^{ikx} + B e^{−ikx} as the triage proposed. Default: as written.
- PC-273: the triage keeps the printed 3.86 rad (difference of the printed angles); D24 would compute 3.854 → 3.85, which the printed angles 2.68 and 1.18 do not reproduce. Default: 3.86 kept.
- D47: the two conceptual items sit in 14.1 (zero of energy) and 14.2 (a density can exceed 1), none in 14.3 and 14.4, whose misconception boxes already ask the expectation-value and measurement-disturbance questions. Default: as written.
- OS [019]: the term in 14.1 is now "time-independent Schrödinger equation"; an extra `\index{Schrödinger equation}` keeps the v1 index entry. Default: kept.
- OS [083]: the linearity display does not fit a 320 px phone screen on one line (316 px), so it now breaks at the equals sign rather than before the plus sign; the other short split displays of the chapter do not fit on one line either and keep their v1 breaks. Default: as described.

## ch15

1. PC-831 (D18): the credit line is generated by the book-level `compute/make_credits.py`, which a chapter lead may not edit. Default: left for the infrastructure agent or the orchestrator; the letter records the decision.
2. OS [093] (D17): the cropped Rice CdSe photo, its caption, alt text and long description are placed by the images agent after the merge. Default: no text added in 15.2 now.
3. D24, P15.12(d): with the unrounded κ the hydrogen fraction is 1.3 × 10⁻¹³⁵ (v1 printed 2.3 × 10⁻¹³⁵ from rounded steps); with a width of two figures its first digit means nothing, so the solution now gives "about 10⁻¹³⁵". Default: as done.
4. D24, Example 15.2: κ now prints with one guard digit (11.46 and 10.25 nm⁻¹), so the factors per 0.1 nm become 9.9 and 7.8 (v1 10 and 7.7) and the Your turn 3.1 (v1 3.2); the opener and "between about 8 and 10" keep one figure. Default: as done.
5. D24 (b), prose figures: the H₂ zero-point energy in the opener and in 15.3 prose 26.33 → 26.3 kJ mol⁻¹, iodine's 1.283 → 1.28; Table 15.3 keeps four figures; the D₂ value (18.63) and the difference 7.70 keep their digits because the text subtracts them. Default: as done.
6. Outline: `outline/part3_quantum.md` lines 54, 94 and 103 still carry "Confinement, tunneling and vibration" and "Boxes in more dimensions, and tunneling". Default: left to the orchestrator (not a chapter file).
7. Eq. 15.6 (unchanged since v1) runs into its equation number at 320 px (build flag B1), so the reflow check of Section 15.2's HTML page fails on it. A narrower equation-number column below 400 px in `opchem.css` (3em instead of 4em, tested) fixes it book-wide. Default: left for the book-level CSS; the chapter text unchanged.
8. D24, P15.16, P15.17, P15.19 (numbers flag N2): the four-figure intermediates now come from unrounded values, so a reader recomputing a step from the printed factors can differ by one in the last digit; the answers are unchanged. Default: as done (round once), not restored to v1.
9. Pass 17: Table 15.3's note and 15.3's text call the harmonic wavenumbers "measured", although they are constants fitted to measured spectra (Example 15.3 says "deduced from its vibrational spectrum"). No review item asks for it. Default: no change.

## ch16

1. D47: the two conceptual items are P16.1 (why a ring allows only whole multiples of ħ while a line allows any momentum) and P16.17 (why a molecule with J = 0 is not a rod pointing one way); they renumber the items after them. Default: as written; please read the two answers.
2. PC-445: the CO box now says "r_e, obtained from rotational constants extrapolated to the bottom of the potential well, is the bond length there". Default: as written (it explains the 0.46% without the hedge).
3. D24 / pass 5: the opener gives the CO line as 115 GHz; the In practice box keeps 115.2712 GHz because it compares at the fourth digit. Default: as done.
4. Pass 15: five displays joined (two had a single factor alone on a line, three short chains); the term-by-term lists of Derivation 16.1 kept. Default: as done.

## ch17

- OS [104] book-wide sweep of mid-sentence math: the triage lists four places in Chapter 17 besides the one you named (ch17_01:153–156, the large-r form of the kinetic term; ch17_01:494–498, the linear approximation of 1/(1+x); ch17_02:299–302, the derivative of r^{2n} e^{−2Zr/na₀}; ch17_03:146–149, the current-loop moment). You asked to be consulted on each. Default: no change to these four; only the f(n) sentence you quoted was rewritten.
- D19 (spectroscope engraving in 17.3): left to the images agent, as the lead brief says; its caption draft in `work/v2/images/records.md` §6 names tubes A, B, and C from the engraving, with no registry source yet. Default: the images agent places it with the shorter caption unless a source is added.
- D47: the two conceptual items sit in 17.1 (why a cold hydrogen cloud absorbs Lyman but not Balmer lines) and 17.3 (why "spin parallel or antiparallel to l" misdescribes the two 2p levels); none in 17.2, whose misconception box already asks the orbit-versus-orbital question. Default: as written.
- PC-393 broad check: the 17.2 lead ("Sizes grow as the square of the quantum number n") and the subsection title "Size grows as n squared" keep their wording; only the Key idea and the sentence after Eq. 17.12 say "roughly", as the triage proposed. Default: as written.

## ch18

1. D43, the opener note on postponing 18.1: placed at the end of "Before you start" (a prerequisites field), as
   "Section 18.1 can also be read last, because Section 18.2 restates its main results." Default: kept there.
2. D44: the parenthesis reads "(the German name Hund is pronounced roughly "hoont")", without Hund's first name, so no
   registry entry was needed. Default: kept without the first name.
3. D24 "a printed value is never fed back": three solution chains (P18.19(b), C18.8(b), P18.24(a)) compute each step
   from the printed step before, as a student would; full precision gives the same printed digits everywhere.
   Default: scripts left as they are.
4. D24 prose precision: measured ionization energies (24.587 eV, 75.640 eV), levels and wavelengths keep the
   registry's precision in the prose; only the two computed helium gaps were shortened (6421.47 → 6421 cm⁻¹,
   2048.05 → 2048 cm⁻¹). Default: kept; say if quoted data should also drop to three figures.
5. D47 items carry the label "(Concept)", as in the earlier chapters, and sit first in the 18.1 and 18.3 groups.
   Default: keep.

## ch19

1. OS [115]: Figure 19.5 recolored (N₂ levels garnet, O₂ levels steel blue, arrows slate); layout unchanged. Default: as drawn; please look at `sandboxes/v2c19/figures/ch19_03_mo.pdf`.
2. PC-822: the triage wording ("gaseous H₂, which the tables take as zero at every temperature, is zero") said "zero" twice; written as "That of gaseous H₂ is zero, because the tables take the gas as the reference form of hydrogen at every temperature". Default: this wording.
3. PC-248: the triage wording "as if each ion state were reached at its potential minimum" was inexact (science flag S1); the C19.7(b) key now says "as if A and B had the zero-point energy of X". Default: this wording.
4. D24 in prose: the ammonia and water angles stay at 106.67° and 104.48° in 19.1, as Section 20.1 prints them (the table has 106.7° and 104.5°). Default: keep both chapters as they are.

## ch20

1. D47: the two conceptual items are in 20.1 (why a delocalized orbital has an energy and a localized one has none) and 20.3 (why no basis brings helium's Hartree–Fock energy to the measured value); they renumber the practice items after them (P20.1 → P20.2 …). Default: as written; please read the two answers.
2. PC-053: the cyclobutadiene paragraph now ends on the real molecule ("a rectangle, with alternating short and long bonds and all its electrons paired"), a consensus statement without a number or a registry source. Default: keep it; the arrows of Fig. 20.4 stay as drawn (parallel), with the caption saying the model does not fix them.
3. PC-031 / D24 guard digits: C20.11's printed ratio gains a digit (0.331 → 0.3311) and its estimate moves to −304.2 mE_h (799 kJ/mol); C20.7 prints r = 0.307 instead of 0.31 (tail 0.049); P20.13's gaps become 0.695 and 0.569. Default: as done, so the printed steps reproduce the printed results.
4. Notation batch for Chapter 20 (triage note, from `work/part3_queue_2026-11-14.md`): χ_j for basis functions, ζ for Slater and Gaussian exponents, the unit matrix **1** as an exception to `\vect`, and D_e for a polyatomic atomization energy are used consistently in the chapter but are not in `spec/notation.md`. Default: no text change; record them in the rule file when you approve (a rule-file change).
5. PC-181: Example 20.4 keeps its question (a molecule twice as large) and now states the assumption that the methanol slope carries over, adding that for CCSD(T) this gives a low estimate. The reviewer's alternative (methanol in a basis twice as large) was not taken. Default: as done.
6. OS [116]: the source check rests on the abstracts of the JPC Letters paper and the ChemRxiv preprint (the publisher refused automated access). Default: the "both pictures are right" claim stays as worded, with the PC-041 precision added.
7. Pass 15: six display joins were tried and all undone, because each joined line overflowed its column at 320 px; Chapter 20 keeps every v1 display break. Default: no change.

## ch21

- OS [119]: "1.633 debye" (no plural "debyes", as chemists usually say it), only at the first use in the opener and in 21.1; later dipoles keep "D". Default: as written.
- D24 (pass 8): the measured dipoles stay at four figures as the CCCBDB prints them (1.633, 1.857, 1.476 D), read as data rather than computed results; three figures would be 1.63, 1.86, 1.48 D. Default: four figures kept.
- D47: the two conceptual items sit in 21.1 (why *meso*-tartaric acid is achiral although each central carbon carries four different groups) and 21.3 (why a hydrogen 1s and oxygen's 2p_x have zero overlap although they overlap in space); none in 21.2. Default: as written.
- PC-224 (row headers in the tagged character tables) deferred to the book-level style-file pass, because chapter leads may not edit the style files. Default: deferred.
- D52: seven back-references cut in Chapter 21 (it was far less dense than 24.1); pointers that a step uses all stay. Default: as written.

## ch22

1. D47: the two conceptual items are P22.1 (why a sample at equilibrium always absorbs on balance, and what would make a beam grow) and the first item of 22.5 (a band in both the infrared and the Raman spectrum: no center of inversion, unless the match is accidental); they renumber the items after them. Default: as written; please read the two answers (`ch22_01_solutions.tex`, `ch22_05_solutions.tex`).
2. PC-445 is a Chapter 16 item whose Chapter 16 lead left the 22.2 opening to this chapter: "Starting from the known bond length" → "Starting from the equilibrium bond length". Default: as done.
3. PC-031 / D24: `triage/book.md` column P counts six PC-031 sites in Chapter 22; the PC-031 text names three (Example 22.4 Your turn, C22.7, C22.8(b)), and the numbers checker found a fourth (C22.9) and the Example 22.4 Answer that feeds the same difference. All five now carry full precision (last digit only; C22.9's B_e now equals the measured 10.59). Default: the other scripts keep v1's rule (printed results follow from the printed inputs of the step) unless a checker finds a disagreement.
4. D24, opener: "fixes the length of its bond at 113.09 pm" keeps five figures, because the precision of a spectroscopic bond length is the point of 22.2 (and of its Key idea). Default: kept.
5. D52: 13 back-references that carry no step were dropped in 22.2 and 22.3 (Section 16.3 ×5, 13.1, 1.3, 15.3 ×2, 19.2 ×2, 10.4, one repeated table pointer); every pointer that a step uses stays. Default: as done.
6. PC-389: the rotational transition-strength factor is named in 22.2 with its formula, (J + 1)/(2J + 1), and "falls from 1 for the first line toward ½ at high J" (after science flag S5). Default: as written.
7. PC-884: C22.13's five modes are given in three sentences (two C–H stretches, the C≡C stretch, two bends) rather than a list, because a list inside a practice item is untested in the tagged PDF and the HTML binding. Default: sentences.
8. Pass 15: seven displays tried on fewer lines all widened their pages at 320 px, so the v1 breaks stay. Default: no change.
9. Build flag B1 (v1 defect): the word labels of Eq. 22.3 became "upper-level states" / "lower-level states" so that they fit 320 px. Default: as done.

## ch23

- PC-854: Patterson et al. 1997 (Biophys. J. 73, 2782) could not be read (PMC shows the abstract only; the PDF link returns a download stub), so the GFP yield 0.64 keeps its FPbase source. Default: registry unchanged; a registry agent with browser access records Patterson's Table I later.
- PC-737: the flattened hidden text "Ru(bpy)32+" in the HTML Table 23.1 row headers comes from `postprocess_html.py`, a book-wide build file. Default: listed under "Needed elsewhere" for the infrastructure owner; no chapter change.
- OS [127]: the ruby formula is written Al₂O₃:Cr³⁺ in a parenthesis where 23.3 introduces ruby as a three-level laser ("Ruby (Al₂O₃:Cr³⁺, aluminum oxide doped with chromium(III)), the laser of 1960, …"). Default: keep there; 23.1's ruby paragraph stays in words.
- D24 (pass 8): only the three PC-031 sites were reworked to full precision; the other printed chains of the three ch23 scripts still start from printed values (the v1 design, "a reader who repeats a step gets the printed digits"). Default: leave them, as the other chapter leads did.

## ch24

- OS [061]: the SDBS site (sdbs.db.aist.go.jp) refused the connection, so the OH shift 2.60 ppm (lines at 2.607 and 2.599 ppm, CDCl₃, 90 MHz, SDBS No. 1300) was read in the SDBS peak list that the Yeast Metabolome Database copies (spectrum 2559). Your citation HSP-01-876 is recorded beside it. Default: used as the registry source; please confirm the spectrum code matches if you have SDBS open.
- OS [061]: the figure mixes sources, CH₃ and CH₂ from Fulmer (trace ethanol, 1.25 and 3.72 ppm) and OH from SDBS (an ordinary sample; SDBS itself puts CH₃ at 1.23 and CH₂ at 3.69 ppm). Default: kept as written, the caption says the OH line is at its shift in an ordinary sample.
- D24 (pass 8): Example 24.3 now shows its logarithms and T₁ with one guard digit (−0.1661, −1.1616, 1205.4 ms, ln 2 = 0.69315) so that the null point from the unrounded T₁, 836 ms (v1 832 ms), follows from the printed steps; T₁ itself is 1.21 s (v1 1.20 s). Default: as written.
- D24 (pass 8): P24.3(b) shows h, ν, and R with one guard digit (6.6261, 127.73 MHz, 8.3145) so that the unrounded ΔE = 8.464 × 10⁻²⁶ J and 0.05097 J/mol (v1 8.461, 0.05095) follow from the printed chain. Default: as written.
- D24: in the opening of 24.1, RT is now 2.48 kJ/mol at 298 K (room temperature), not 2.479 at 298.15 K. Default: as written.
- D47: the two conceptual items sit in 24.2 (why ethanol's OH signal is a triplet in some samples and a single line in others) and 24.3 (why a spin echo undoes the loss from an uneven magnet but not transverse relaxation); none in 24.1. Default: as written.
- PC-753: index see-entries added for FID, T₁, and T₂; no acronym (NMR, MRI, EPR, TMS) is indexed anywhere in the book. Default: leave the acronyms to a book-level decision.

## ch25

- D8: the Lagrange-multiplier box sits at the end of "One configuration outweighs the rest" in 25.1 (about 420 words, about half a page), identifies β through dS = dE/T inside the box, and is announced as not needed for the rest of the section. Default: as written.
- D47: the two conceptual items are in 25.1 (why the most probable configuration describes the sample although it holds a tiny share of the microstates) and 25.4 (why chlorine's electronic heat capacity rises and falls while a vibration's stays at R). Default: as written.
- NEW-ch25-1: notation.md §7–§8 still lack the Part V symbols you approved on 2026-11-15 (Λ, σ, κ, K‡, Δ‡E₀, ΔE₀); a rule-file change, so not made by the chapter lead. Default: recorded under "Needed elsewhere" for the spec agent.
- D24 guard digits: several solutions now print one guard digit so that each displayed step reproduces the next (for example h and c to five figures in Example 25.2, 1.3806 × 10⁻²³ J/K in P25.3). Default: as written, following the Chapter 15 lead's practice.
- OS [136]: the opener compares nitrogen (about 5/2 R) with helium (3/2 R) at constant volume, typed as exact fractions as Section 25.4 does. Default: as written.

## ch26

- OS [146]: Sackur's death is told from the Neue Deutsche Biographie ("bei der Erforschung hochbrisanter Sprengstoffe",
  "mit Aufträgen des Generalstabs befaßt"), Tetrode's age 17 and seclusion from Grimus; the housekeeper story was not
  found in any checked source and is left out, and so is "Dutch". Default: as written (closing paragraph of the
  existing A look back box).
- PC-031/D24 in Example 26.3 and P26.15 (v2 numbering P26.16): with full precision the printed three-figure factors no
  longer multiply exactly to the printed result, so the last two factors (count and Boltzmann factor) carry a guard
  figure (1.895 × 10⁵, 1.685 × 10⁻⁸; for chlorine 1.0588 × 10⁶, 1.1191 × 10⁻⁶) and ΔE₀/RT one more figure. Default:
  guard figures in the worked chain only; the running prose keeps three figures.
- D24 (c): every 298.15 K of the chapter is kept, because it is the temperature of standard entropies, JANAF rows or
  the tabulated heat capacities that a calculation uses (Example 26.1 uses argon's C_V at 298.15 K). Default: kept.
- Open from the v1 queue, still open: "the two routes agree for most substances" (26.2) has no example gas, because the
  N₂ and HCl calorimetric entropies are in paywalled papers. Default: unchanged.
- PC-673: the primary pages of Urey 1947 (pp. 578–579) come from the review's verification pass; the paper itself is
  paywalled and was not opened here (DOI and bibliography checked on Crossref). Default: recorded as such in the
  registry note.
- Build flags B1/B2 (deferred): Eq. 26.6's second line and the H₂/HD/D₂ zero-point display are still
  `ltx_math_unparsed` in the HTML, as in v1. Tested source forms that parse are in `work/v2/flags/ch26_build.json`.
  Default: left to the book-level MathML pass (pass 11 / PC-813).

## ch27

- D46, Figure 27.1: the motion over the pass is now a straight forward arrow over a short stretch δ, drawn above the ladder of the complex's levels (v1's curved double arrow sat just over the curve, below the complex's lowest level, the open queue item "OS REVIEW (27.1 S7)"). Default: as drawn; it is a schematic and needs your look.
- D46, C27.1: the oscillator route (the v1 derivation) is kept as Challenge C27.1 with a part (c) that calls ν‡ a counting device; the label is renamed `chl-ch27-rat-box` → `chl-ch27-rat-osc`. Default: keep the challenge (it is how many instructors were taught the factor).
- D24 and P27.8 (v1 numbering): the item states Δ‡S° = −86.0 J K⁻¹ mol⁻¹ as an input, so its answer is computed from that stated value (k = 6.35 × 10⁻¹⁵, the review's figure), not from the unrounded −86.01 (6.34 × 10⁻¹⁵). Default: the stated input, because the student must be able to reproduce the answer from the prompt.
- D24 scope: guard figures and full precision are applied at the seven PC-031 sites only; the other printed chains of the chapter (for example C27.2 and the Quick example of 27.2) keep v1's chains, whose last figures agree with full precision except the Quick example's intermediate factor (3.23 against 3.22 × 10⁻⁵; Δ‡S° −86.0 either way). Default: leave them.
- Notation (style flag Y7): D46 brings δ (the length of the short stretch at the top of the pass) and m (its effective mass) from v1's C27.1 into the text of 27.1, defined there for that section only. Default: no entry in `spec/notation.md`; if you want one, δ goes to §9 as "length of the crossing stretch, Section 27.1 only".
- C27.2 (numbers flag N4, rejected): its chain stays v1's, 1.18/2.54 = 0.46 and corrected P = 0.27; at full precision the ratio would read 0.47 while the corrected P stays 0.27 (0.2735). Default: leave it, since C27.2 is not a PC-031 site.

## fmbm

- D3: the version DOI and the concept DOI print as marked placeholders ("[DOI of this version, to come]") from
  `src/frontmatter_version.tex`, and a build note reminds of them. Default: nothing invented.
- D7: the preface prints "[N] errors and [M] smaller problems" until the reply letter is finished. Which counts?
  Default: from the final letter, N = the outside review's findings confirmed as errors and M = its other findings
  that led to a change (not the reviewer's own ratings, as D7 says); filled by the orchestrator, sentence as written.
- D6: the reviewing model is printed as "ChatGPT (OpenAI)" (copyright page and preface), and both places say you read
  the whole of version 1. Default: as written; replace with the exact model name if you know it.
- D5/D1: `LICENSE` (MIT, © 2026 Oliver Steinbock), `LICENSE-content.md` (CC BY 4.0 notice) and `CITATION.cff` are
  prepared in the sandbox root for the repository root; `CITATION.cff` uses type "software", the only book-like type
  besides "dataset" that CFF allows. Default: copied to the root at the merge.
- D5: the copyright page now licenses "the text, figures, and data collections" under CC BY 4.0 (D5 named data),
  where v1 said "text and figures". Default: as written.
- OS [150]: "All links were checked on …" needs a scripted link check on the release date. Default: the release step
  runs it (a `tools/` script), fixes or reports dead links, and adds the sentence to the Sources lead in
  `make_data.py`.
- OS [148]: the wider card gap (6 → 10 pt, about +0.3 pages) and the fix of the lost space after starred openers are
  in `book_print.tex` and `opchem-print.sty`, outside this edit. Default: left for the book-level step; with the page
  count near the warning line, the card gap could also be dropped.
- PC-736, PC-827, PC-828, PC-810: deferred to the book-level step (HTML post-processor, print wrapper, shared
  `compute/registry.py`). Default: done after the last chapter merge, then the data pages rebuilt.
- D34: the sentence is in the preface and, in parallel wording, in the Data opening. Default: both kept.
