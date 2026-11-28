# Writer note: Section 27.2 Entropy of activation and isotope effects

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s272`; prompt `work/prompts/part5_writers/27.2.md`
with `writer_common_v4.md` and `writer_part5_2026-11-15.md`.

## Storyline (written before drafting)

- **Question.** Why does replacing hydrogen by deuterium slow a reaction several-fold, when the two isotopes have the
  same electrons and form the same bonds, and what else does the count of states in transition-state theory say about
  rates?
- **Answer.** The entropy of activation is R times the logarithm of a ratio of state counts, negative when two
  molecules become one complex, and for a bimolecular reaction it needs a stated standard concentration; in the gas
  E_a = Δ‡H + 2RT whatever standard state is chosen. In k_H/k_D almost everything cancels except the zero-point energy
  of the stretch that becomes the motion over the pass, which is larger for C–H than for C–D; the barrier measured from
  the lowest level is therefore higher for C–D, and the ratio reaches about 6.7 at room temperature and shrinks on
  heating. Tunneling (κ > 1) can push it far beyond that, and the theory fails where complexes recross, reactants are
  out of thermal equilibrium, or no single pass exists.
- **Entry.** The deuterated drug (deutetrabenazine, approved 2017): its active metabolites last about 9–10 h against
  about 5 and 7 h for the ordinary drug's, from two labels; no ratio. Since the electrons are the same, the change can
  come only from how the nuclei move. The lead then says where the section goes (zero-point energy; Δ‡S as a count;
  c°; 2RT; the limit of about 6.7; tunneling; failures), so the reader knows the plan on the first page.
- **Steps (one subsection each).**
  1. What the entropy of activation counts: Δ‡S° as R ln of a ratio of state counts; why c° enters; Eq. bimol.
  2. Bimolecular reactions in the gas: E_a = Δ‡H + 2RT (Math note on d ln k/dT); A in terms of Δ‡S°; Quick example
     (OH + CH4 from its JPL A); the count read: the lost relative translation.
  3. Heavy hydrogen reacts more slowly: what cancels in K‡(H)/K‡(D); the zero-point energy lost; Eq. kie with the
     Math note on the ratio of exponentials; primary and secondary effects; Figure 1; Worked example against the
     measured ethane effect; temperature dependence with Figure 2; the misconception.
  4. Through the barrier: tunneling as κ > 1; lipoxygenase against the limit; the temperature signature.
  5. Where the theory fails: recrossing, nonequilibrium populations, no single pass; the closing balance.

## Files

- `sandboxes/s272/src/ch27_02.tex`, `ch27_02_practice.tex` (6 practice items, 2 challenges), `ch27_02_solutions.tex`
  (each solution ends with a `\par Answer: …` line; `\answer` is not defined in the sandbox).
- `sandboxes/s272/compute/ch27/ch27_02.py` → `compute/out/ch27_02.tex`; figures `figures/ch27_02_zpe.{pdf,svg,csv}`
  and `figures/ch27_02_temperature.{pdf,svg,csv}` (both matplotlib, rendered and inspected).
- `sandboxes/s272/audit_s272.js` (copy of `tools/axe/audit_all.js` with the packet's FILTER).

## Length

About 2,930 words (tools/prose_stats.py) against the target of 3,200 (4 pages × 800), inside the ±20% band
(2,560–3,840). In print the section runs from the chapter's first page to the middle of its fourth page with two
figures. It ends below the target because the optional In practice box ("isotope effects as a test of mechanism")
was left out: the registry holds no measured case other than the Worked example's ethane effect, OH + CD4 (C1) and
the drug (packet §1 change 1). The freed words went to the temperature dependence (Figure 2, the antisymmetric-stretch
check) and to the tunneling and failure subsections, as decision 7 asks. Nothing in the scope is missing.

Prose: median sentence 20 words, 6 short sentences (2.0 per 1k), 1 short paragraph opener ("The choice of stretch
changes the limit little."), 1 colon (0.3 per 1k), "hence" once, "Notice that" once, "accordingly" once, no
"very"/"really". Sentences over 40 words: the two that run on past a display equation (a parsing artifact), the
Worked example's task (42) and the closing sentence (about 40).

Share of words before the main result: the zero-point limit (about 6.7 at room temperature) is stated in the lead,
about 6% in; Eq. 27.4, its derivation, comes at about half of the section, after the entropy-of-activation and
2RT subsections that the outline puts first.

## First sentences of the paragraphs, in order

1. Tetrabenazine, a drug that calms the involuntary movements of Huntington's disease, has a twin in which some of
   its hydrogen atoms are replaced by deuterium.
2. The difference lies in a zero-point energy, and the partition functions of transition-state theory (Section 27.1)
   turn it into a number.
3. When two molecules join into one activated complex, the states of their separate translations and rotations are
   lost, and the entropy of activation is negative.
4. A ratio of numbers of states should be a pure number, and a standard concentration c° supplies the missing volume.
5. Writing Δ‡G° = Δ‡H − TΔ‡S° separates the two parts of K‡, the height of the pass and the count of its states.
6. For a first-order step the count carries no volume, because one molecule becomes one complex, and its sign can go
   either way.
7. Notice that Δ‡S° depends on the choice of c°, while k does not.
8. The temperature dependence of Eq. 27.1 gives the activation energy that an Arrhenius plot measures.
9. (Math note) The logarithm of a product is the sum of the logarithms, and a constant term has zero derivative.
10. The last term, −Δ‡G°/RT, is the logarithm of an equilibrium constant written with a concentration standard state.
11. The condition behind Eq. 27.2 is ideal gases, not a particular standard state.
12. The same result turns a measured pre-exponential factor into an entropy of activation.
13. (Quick example) For OH + CH4 at 298 K, the measured (evaluated) A becomes …
14. The sign and the size are those of a count of states lost.
15. Replacing hydrogen by deuterium changes no electron, so the potential-energy surface, its pass and the height of
    the pass stay the same.
16. In the reactant, the C–H bond vibrates and keeps its zero-point energy.
17. (Math note) The ratio of two exponentials is a single exponential of their difference.
18. An isotope effect from a bond to the isotope that breaks in the reaction is a primary isotope effect.
19. (Worked example, four paragraphs) Estimate the largest primary isotope effect …
20. The choice of stretch changes the limit little.
21. Because the zero-point difference does not change with temperature, the logarithm of the limit falls in
    proportion to 1/T.
22. (Misconception) It is tempting to think that deuterium reacts more slowly because the heavier atom moves more
    slowly over the barrier.
23. As Section 15.2 showed, a light particle can pass through a thin barrier, and deuterium does so far less readily.
24. Soybean lipoxygenase, the enzyme of Section 15.2, shows how far beyond the limit tunneling can take an isotope
    effect.
25. Tunneling also changes how an isotope effect depends on temperature.
26. Transition-state theory rests on three assumptions, and each fails somewhere.
27. The second assumption is that the reactants stay in thermal equilibrium among their own states.
28. The third assumption is a single pass with a well-defined top.
29. Within these limits the theory gives the order of magnitude of A, the sign and size of Δ‡S° and isotope effects up
    to their zero-point limit …

## Boxes, figures, equations

- Boxes: Quick example (Δ‡S° of OH + CH4), Worked example (`ex-ch27-act-kie`), Common misconception (opener "It is
  tempting to think …", separated from the Worked example by two paragraphs and Figure 2). Two Math notes (d ln k/dT
  on the Eyring form; the ratio of exponentials; the square-root mass ratio is said inside the Worked example, no
  extra note). No In practice (see Length), no A look back, no Derivation box, no forward pointer.
- Figure 1 `fig-ch27-act-zpe` (`ch27_02_zpe`): schematic profile (smooth model curve, no numbers) with the computed
  zero-point levels of the C–H and C–D stretches (17.4 and 12.8 kJ/mol) and one shared complex level; caption says
  schematic. Figure 2 `fig-ch27-act-temp` (`ch27_02_temperature`): the zero-point limit (computed) against the
  evaluated ethane fit over its measured range, with the 293 K point and its uncertainty; one job (the measured
  effect falls on heating as the limit does and stays below it). Both rendered and inspected; labels moved off the
  arrows after the first look. CSVs written; alt texts ≤ 150 characters; long descriptions literal Unicode.
- Numbered equations as the packet asks: `eq-ch27-act-bimol` (27.1), `eq-ch27-act-ea` (27.2), `eq-ch27-act-A` (27.3),
  `eq-ch27-act-kie` (27.4); bimol and kie set as aligned lines for 320 px.
- Terms: primary isotope effect, secondary isotope effect (only these two).

## Registry and numbers

- **No registry value added.** All inputs exist in the sandbox registry. Values earlier chapters print are recomputed
  and asserted against `book/compute/out`: 11.1 (T, RT, k_BT/h, A and E/R of OH + CH4, E_min, M(OH), A of F + CH4,
  sucrose Δ‡S, exp(Δ‡S/R), the 0.1 kcal rounding step, 1000 cm³/L), 10.5 (k∞ of N2O5), 15.2 (lipoxygenase 81,
  30 °C, 303 K, double mutant 729), 22.5 (CH4 C–H 2917 and 3019 cm⁻¹), 4.2 (Δ_fus S of water 21.99).
- The approval year (2017) is read in the script from the deutetrabenazine label locator ("Initial U.S. Approval:
  2017"), which the registry stores only inside the source string and `_name`. **Proposal:** store it as a value,
  `materials.deutetrabenazine.us_approval_year_fda_label`, with the same AUSTEDO label source.
- The drug: the two labels' half-lives are printed as "about 9 to 10 hours, against about 5 and 7 hours … as the two
  prescribing labels report from separate studies"; no ratio, no In practice on the drug (prompt). The labels do not
  say where the deuterium sits, so the text says only "some of its hydrogen atoms" and argues from physics that only
  nuclear motion can differ; it does not claim the C–D bonds sit at the site of metabolism.
- The measured primary effect: OH + C2H6/C2D6 (Atkinson 2003, Tully et al.), k_H/k_D = 4.61 ± 0.56 at 293 K and the
  fit 1.01 exp(456 K/T) over 293–705 K. The Worked example therefore uses 293 K as "room temperature" (limit 6.72);
  the lead quotes that value. It is a gas reaction, not the solution case the outline imagined (none in the registry).
- C1 uses the Atkinson OH + CH4 and OH + CD4 expressions (one review, as the registry notes ask), at 298 and 400 K
  only, because the CD4 expression underpredicts the 244 and 250 K data by 20–25% (registry conditions).
- Lipoxygenase's "nearly temperature-independent" isotope effect is stated as reported (registry conditions quote the
  paper); no number for its temperature dependence is printed.

## Registry check (work/ch25/flags_registry.json)

- **N6** (E_a = Δ‡H + 2RT does not depend on the standard state): followed. The text states the condition as ideal
  gases, says a pressure standard state gives the same k and again 2RT, and that only Δ‡G° and Δ‡S° change. The
  script checks 2RT by differentiating ln k numerically for both a concentration and a pressure standard state
  (asserts at 250, 298, 500, 1000 K) and asserts that both routes give the same k.
- **N8** (page locator of Atkinson's Table 1): concerns the registry entry only; no number affected.
- N1–N5, N7, N9, N10 concern other sections' values; none is used here.

## Notation (proposals for spec/notation.md §9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| k_H/k_D | ratio of the rate constants for the light and heavy isotope (as 15.2's k_cat,H/k_cat,D) | 27.2 | proposed |
| ν̃(C–H), ν̃(C–D) (also O–H, O–D) | stretching wavenumber of a bond, the bond written in parentheses with an en dash | 27.2 | proposed |
| Δ‡E_0 | energy of the complex's lowest level above the reactants' lowest levels (27.1's proposal, same form) | 27.1, 27.2 | proposed |
| Δ‡U | internal energy of activation (from the Δ‡ rule of §1) | 27.2 | used once, proposed |
| κ_H/κ_D | ratio of the transmission coefficients for H and D | 27.2 | proposed |
| c° | standard concentration, 1 mol L⁻¹ (the registry notes ask for it in §7) | 10.3, 27.2 | proposed |

Local symbols inside single items: ΔE (P4), W‡/W (C2). The thermal wavelength Λ (decision 8) is used once.

## Unsure, for the checkers

- Δ‡S° as R ln[N_A c° K‡ exp(Δ‡E0/k_BT)] is approximate ("apart from small terms of order R from the thermal
  energies"); the text says so with ≈.
- The reading after the Quick example (relative translation alone counts R ln(V/Λ³) = 88 J K⁻¹ mol⁻¹ against the
  measured −86.0) ends "The free rotations given up and the soft vibrations gained must then roughly balance in this
  reaction." That is an inference from two numbers, not a calculation of the rotations and vibrations.
- "Tunneling would raise the effect most at low temperature and bend the line upward there" and "a pattern that
  zero-point energies cannot produce" (A_H/A_D far from 1) are the standard diagnostics, stated without a source
  value.
- Variational transition-state theory is named in plain text (packet allows), with the rule "keep the smallest rate
  constant over trial dividing positions".
- The misconception's reply says no mass appears in k_BT/h; that is 27.1's statement, cited.

## Interactive (not built; packet §10)

Where one would go: next to Figure 2, the isotope effect against temperature with sliders for ν̃(C–H) and for a
temperature-independent tunneling factor κ_H/κ_D, showing the zero-point limit, the ethane fit and the lipoxygenase
point. Figure 1, the Worked example and Figure 2 are its static equivalent.

## Builds and checks

- `build_figures.ps1`: all Part V compute scripts run; `ch27_02.py` passes all its asserts.
- `si_comma_check.py`: 0 hits in siunitx; the one plain-math hit is in `ch01_01_solutions.tex` (not this section).
- `build_print.ps1`: veraPDF "PASS … book_print.pdf ua2" (final build, 2026-11-15).
- `build_html.ps1` then headless axe (`audit_s272.js`, FILTER as in the packet): 24 pages, 96 runs, 0 violations,
  no page wider than 320 px. The first audit found two 320 px overflows (the reduced-mass fractions in the Worked
  example and in the P27.3 solution); both were split at the division sign and the audit rerun clean. MathML reads
  ‡ as `<mo>‡</mo>` with °, and C–H/C–D as text with an en dash.
- `column_gaps.py --pages 15-19`: 0 columns with a gap over 10%.
- Interim figures were inspected as PNG renders; the Figure 1 arrow labels were moved off the arrows.
