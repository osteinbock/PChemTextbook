# Chapter 7 editor log (chapter reader's flags)

Chapter editor, 2026-11-12. Flags: `work/ch07/flags_chapter.json` (17). Working copy:
`sandboxes/c07`. Decisions applied as given by the editor-in-chief through the orchestrator (one
printed form per quantity; 7.5 closes 7.3's pointer on salts; 7.5 cites 7.2 and 7.3; one sentence
where mu_B° changes meaning; one owner per repeated example; 7.3's pointer to 7.4; gamma_B = 1.040
labeled as made up; notation batch deferred; forward pointers at most one per section).

Counts: 15 accepted; 2 accepted in part (C5, whose chapter-wide convention is deferred with the
notation batch; C11, whose exercise half is rejected); none rejected or deferred outright.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | Benzene's vaporization enthalpy printed 30.72 in 7.2 against 30.75 in 3.1, 4.2 and 7.3; decision: 30.75 | `ch07_02.py` computes s72-mc-hb from `C6H6.saturation_enthalpies` at 1 atm (30.75); ratio stays 15 |
| C2 | accept | 7.4 covers simple eutectics, not solid solutions; the pointer named something 7.4 does not deliver, and the new pointer rule allows only one per section | 7.3: sentence "Mixtures in which the second component also enters the solid ..." dropped; the assumption sentence stays |
| C3 | accept | 7.3 promised 7.5's explanation four times and 7.5 never gave it; the Gibbs–Duhem step is short | 7.5: new paragraph after the ionic atmosphere: gamma_pm falls from 1, so the salt's chemical potential rises less than ideal, and by Eq. pmq-gd the water's falls less; activity above the ideal count, smaller depression and osmotic pressure, citing Example col-seawater. 7.3 keeps one pointer (the Worked example, which 7.5 now delivers) and loses three (see pointer list) |
| C4 | accept | 7.5 re-derived 7.2's result | 7.2: last line of the align numbered `eq-ch07-idl-mupa`; 7.5: the two derivation paragraphs replaced by one paragraph citing Eq. idl-mupa and Eq. idl-mu (redisplay of idl-mu removed) |
| C5 | accept (sentence); defer (convention) | The switch of mu_B° from pure gas to solute standard state was silent; the chapter-wide convention belongs to the notation batch | 7.5: one clause after the molality display: mu_B° now stands for the sum of the constants, the solute's standard chemical potential, no longer the pure gas of Eq. idl-mugas. Batch row "mu_B° by state" left for the Part I editor |
| C6 | accept | Opener was the stub, no number, typed section numbers | `ch07_opener.tex`: Why it matters (about 60 words, 50 + 50 mL to 96.5 mL, seawater at −1.922 °C, the 95.6% azeotrope, all through \val); Before you start (about 60 words, eight \ref to Sections 1.1, 2.5, 2.2, 3.1, 5.3, 5.4, 6.2, 6.3); header comment updated |
| C7 | accept | One data set labeled 1 atm in 7.4 and 101.3 kPa in 7.2 and 7.5; decision: 1 atm, bar value only where a calculation needs it | 7.2 text, caption and Example: "1 atm" (Example and exercises co2lake, diver, oxygentemp: "1 atm (1.01325 bar)"); 7.5 text and caption "1 atm"; exr-ch07-act-ethanol and its solution in bar at 1 atm (1.01325 bar), `ch07_05.py` recomputed (a_E 0.487, gamma_E 2.00); new keys s72-atm, s75-atm, s75-atm-bar |
| C8 | accept | Parallel writing left redisplays and section-only citations | 7.4 liquidus display replaced by a citation of Eq. col-lnfp (T-solved form kept); 7.3 and 7.4 cite Eqs. idl-mu and idl-raoult for their (kept) displays; 7.2 cites Eqs. pmq-gsum and pmq-gd; 7.5 cites Eq. pmq-gd; 7.4 phase-rule step cites 7.1 beside 6.2; 7.5's redisplays removed under C4 |
| C9 | accept | Same ethanol–water data shown twice without the link; dilute-point uncertainty stated two ways | 7.5: gamma values tied to the Raoult-line excesses of Figure idl-deviation, and Figure act-ethw described as that figure divided by x; dilute ethanol gamma printed "about 5" (one figure, as 7.2's Henry slope) and named as that slope; 7.2 prints the uncertainty as 30% (new key s72-ew-kslope-e-unc-pct), as 7.5 does; 7.4 cites Figure idl-deviation as the same measurements |
| C10 | accept | 7.5 re-explained 7.3's step; exercise duplicated exr-ch07-col-lnx | 7.5: x_B ≈ b_B M_A cited as the step of Section 7.3, 0.18% kept; exr-ch07-act-solute part (b) dropped, (c) becomes (b), solution trimmed |
| C11 | accept in part; reject the exercise half | Benzene–toluene vapor computed twice (7.4 owns the vapor); bin-vapor (a)–(b) are the steps to the new 7.4 skill in (c), at a different temperature and composition | 7.2: the two sentences on the vapor of the equimolar liquid (0.72 and the pointer to 7.4) removed; exercises unchanged |
| C12 | accept | A and B swapped for benzene–toluene between 7.1's exercise and 7.4 | exr-ch07-pmq-gibbs: benzene (A), toluene (B), amounts swapped in `ch07_01.py` (same answers); solution (b) written for A |
| C13 | accept | Asterisk explained three times, mu_A* redefined | 7.2 "the asterisk marking a pure substance" dropped; 7.3 redefinition of mu_A*(l) dropped; 7.5 redefinition removed and "we drop the label (l) from here on" stated once; 7.1's first definition kept |
| C14 | accept | Decision: one printed form per quantity, as Chapters 1–6 mostly print it (18.0153 in 3.1, 4.1, 4.2, 4.3; 6.007 in 4.2, 6.2, 6.3) | Water 18.0153 g/mol (7.3 text now 0.0180153 kg/mol; 7.4 problem 18.0153), ethanol 46.0684 g/mol (7.4 problem); 6.007 kept, so no note in 7.3. `ch07_03.py` and `ch07_04.py` changed; only s73-e1-rM moved (4.33 to 4.34) |
| C15 | accept | gamma_B = 1.040 is invented | exr-ch07-act-solute: "a value made up for this exercise" |
| C16 | accept | Coinage quoted a second time, with straight quotes | 7.2: "Its escaping tendency (Section 5.4) is therefore set ..." |
| C17 | accept | Index entries | 7.3: \opchemterm{Osmosis}\index{osmosis}; \index{van 't Hoff factor}; 7.5: \index{standard state!of a solute} |

## Forward pointers cut (editor-in-chief, 2026-11-12: at most one per section, delivered)

| Section | Kept | Cut |
| --- | --- | --- |
| 7.1 | Gibbs–Duhem used in 7.5 for the solvent from the solute (delivered by 7.5's new C3 paragraph) | "as they do in an ideal mixture (Section 7.2)"; "Section 7.2 shows how it depends on the composition" |
| 7.2 | none | lead "every later section of this chapter starts from it"; vapor of the equimolar liquid and "Section 7.4 turns into distillation" (with C11); "The colligative properties of Section 7.3 start from Eq. idl-mu ..."; "The choice of a reference state ... is left to Section 7.5"; "The deviations are quantified in Section 7.5, and their most visible consequence appears in Section 7.4" (the azeotrope sentence after it stays) |
| 7.3 | Worked example on seawater, "which Section 7.5 takes up" (delivered) | pointer to 7.4 on solid solutions (C2); "(Section 7.5)" after the NaCl curve; "(Section 7.5)" in the solution to exr-ch07-col-brine |
| 7.4 | none | "Activity coefficients put numbers on both kinds of deviation (Section 7.5)" (7.5 gives no negative-deviation numbers); same sentence in the solution to exr-ch07-bin-ideal-eutectic |
| 7.5 | Chapter 8 (activities in equilibrium constants; packet's one allowed pointer) | none |

## Reflow fixes found by the audit

- 7.2: numbering the align for C4 widened it to 342 px at 320 px; its third line now reads
  mu_A(l) = mu_A*(l) + RT ln(p_A/p_A*) (the form 7.5 cites), which narrows the left column.
- 7.5: Eq. act-salt already overflowed by 11 px in `book/html` (not caused by these edits); its
  second line is now written as RT ln[b+^nu+ b−^nu− / (b°)^nu], the same quantity in one narrower
  fraction (nu = nu+ + nu−). Splitting the bracket over two lines instead pushed the display to the
  next column in print (an 11% gap on page 132), so that version was dropped.

## Deferred to the editor-in-chief

1. The notation batch `work/ch07/notation_proposals_ch07.md` as a whole, including bare nu
   against nu = nu+ + nu− (7.5 keeps its current symbols; no sentence is ambiguous in print) and
   the "mu_B° by state" convention of C5.

## Build and checks (sandboxes/c07, 2026-11-13)

Compute scripts 7.1–7.5 rerun (changed values: s71-e6 amounts swapped; s72-mc-hb 30.75; s73-MA-kg
0.0180153, s73-e1-rM 4.34; s74-ME 46.0684, s74-MW 18.0153; s75-ew-gE0 about 5; exr-ch07-act-ethanol in
bar). Print: PDF/UA-2 PASS (veraPDF), no undefined references. Column gaps, Chapter 7 pages
114–138: none over 10%. HTML: axe-core on 18 pages (Chapter 7, its exercise and solution pages,
index) at 320 and 1000 px, details closed and open, 72 runs: 0 violations, no 320 px overflow.
prose_stats: colons 0.3–0.4 per 1,000 words, at most one short opener per section.
