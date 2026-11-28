# Editor log: Section 8.1 Reaction Gibbs energy and the equilibrium constant

Editor agent, 2026-11-12. Sandbox `sandboxes/s81/`; files edited: `src/ch08_01.tex`,
`src/ch08_01_exercises.tex`, `src/ch08_01_solutions.tex`, `compute/ch08/ch08_01.py`. Before the
build, `book/opchem-print.sty` (breakable boxes, display breaks) was copied over the sandbox's older
copy, as the orchestrator asked; no other style or build file was touched.

## Decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | "Always starts to react" needs the products to mix; it fails for pure condensed phases (the section's own quicklime) | Condition clause "When the products mix with the reactants, as gases or in solution"; one sentence that the argument fails for pure solids and liquids, which can run to completion or not start |
| S2 | accept | 7.5 measures the solvent from the pure liquid at the same T and p (a = 1 for the pure solvent); K needs the p° reference | Solvent paragraph now states 7.5's reference and a = 1 first, then that K uses the pure liquid at p°, where the two agree, before the next paragraph makes it pressure-dependent |
| S3 | accept | K_c "holds for dilute solutions" contradicted 7.5's misconception box on ions | K_c equals K for dilute neutral solutes; for ions only at much higher dilution (Section 7.5) |
| S4 | accept | 7.2 and notation.md write gas mole fractions y_B | x_B to y_B for every gas mole fraction in text, Q, slope argument, P8.1 and its solution; x_H2O of the solvent stays |
| S5 | accept | "dominate any equilibrium mixture" ignores pressure and Δν | The sentence is now about a reaction A ⇌ B (almost all B at −30 kJ/mol, almost all A at +30) |
| S6 | accept | Graphite's small V_m does not carry to every liquid | "At ordinary pressures pure solids and liquids hence drop out of K" |
| S7 | accept | The catalyst clause implied a room-temperature reaction with catalyst | "... even with the industrial iron catalyst the reaction needs a high temperature to run at a useful rate" |
| S8 | accept | One factor is enormous, the other tiny | Merged with Y17: "what remains when an enormous factor and a tiny one nearly cancel, because the two exponents are almost equal in size" |
| N1 | accept | Table 8.1 used the unrounded RT; the +30 row printed 5.5×10⁻⁶ against 5.6×10⁻⁶ from the printed RT | Table computed with the printed RT (only the +30 row changes, to 5.6×10⁻⁶); span unchanged (21) |
| N2 | accept | Header source list wrong for CaO, silent on mixed sources | Header rewritten: NO2, N2O4, NO JANAF; NH3, N2, H2, O2, CO2, CaO, H2O CODATA; CaCO3 and graphite USGS; E8.1's JANAF NO with CODATA N2, O2 and the limestone mix stated, as in Section 5.1 |
| N3 | accept | 23 keys printed nowhere | Dropped CO and H2O(g) from the species list and every unused val.add; a check script shows 0 unused and 0 undefined keys |
| Y1 | accept | "The Gibbs energy of a reacting mixture" is one word from Engel & Reid §6.4 "The Gibbs Energy of a Reaction Mixture" | Renamed "A minimum between reactants and products" (standing title rule; see below) |
| Y2 | accept | Surplus forward pointer (8.3) that also opened a sentence with a reference | Sentence deleted |
| Y3 | accept | Surplus forward pointer (8.2) | Clause cut; the sentence ends "at a lower temperature." |
| Y4 | accept | Surplus pointer to Chapter 9 with z, F and E undefined | Cell sentence cut; "accordingly" now follows the formation-reaction sentence it belongs to |
| Y5 | accept | Derivation repeated the K and Q/K steps the text had just taken | Derivation's third paragraph cut; the box now runs from μ_B to ln Q and the dimension check, retitled "From chemical potentials to the reaction quotient"; the K and Q/K steps live once, in the text |
| Y6 | accept | Appositive restated by the next two sentences | One sentence joined with "because"; the restated half dropped (a short-opener split was avoided) |
| Y7 | accept | Dangling modifier | "If Δr were read as a finite difference, ..." |
| Y8 | accept | The paragraph guards against a real misreading; no "Notice that" in the section | "Notice that the symbol Δr here stands for a derivative" |
| Y9 | accept | Derivative-as-slope citation came two paragraphs late | Cited at the definition of Δ_rG (merged with P15); later sentence now "The slope itself is plotted in Figure 8.1b" |
| Y10 | accept | Tangled negative | "shows that pure products are not stable either" |
| Y11 | accept | 40-word chained sentence | Split into two sentences as suggested |
| Y12 | accept | Only one bracket | "The bracket is ..." |
| Y13 | accept | "based on the atmosphere" misreads | "Referred to 1 atm, ..." and "a table referred to 1 atm" |
| Y14 | accept | Vague "to the accuracy of the scales above" | "within the 0.3% by which the molality and concentration scales differ in water" (merged with S3) |
| Y15 | accept | "often" twice | Second becomes "usually" |
| Y16 | accept | Restated the Derivation's pure-number check | "Because every activity is a ratio to a standard state, the pure number K depends on the standard states chosen." |
| Y17 | accept | Same as S8 | See S8 |
| Y18 | accept | "small ... small"; awkward "first departs" | "the molar volume of a condensed phase is so small that the effect stays slight"; "stays within a percent of 1 up to about 48 bar" |
| Y19 | accept | Ambiguous "it" | "above that temperature ... at 1 bar" |
| Y20 | accept | Closing sentence restated the paragraph's opener | Sentence deleted (it also held one "thus") |
| Y21 | accept | Stacked "of"; a mixture does not "obey" a number | "settles at a nitrogen dioxide mole fraction of 0.32"; last lead sentence split so the equilibrium composition satisfies K |
| Y22 | accept | "therefore"/"thus" outnumbered "accordingly"/"hence" | Now accordingly 3, hence 3, therefore 1, thus 0 |
| Y23 | accept | Sentence opened with a table reference | "Over the range from −60 to +60 kJ/mol in Table 8.1, K spans 21 powers of ten." |
| Y24 | accept | Y-axis labels lacked quantity names | "Gibbs energy, [G(ξ) − G(0)]/kJ" and "Reaction Gibbs energy, ΔrG/(kJ mol⁻¹)", each on two lines |
| Y25 | accept | Bare n as a multiplier collides with amount | "Doubling an equation doubles ΔrG° and squares K, and multiplying it by any factor raises K to that power"; E8.7 hint uses the \val exponent |
| Y26 | accept | Activities carry species labels | K = a_H2O(g)/a_H2O(l) |
| Y27 | accept | "two moles" was hand-typed | \SI{\val{s81-n0-no2}}{\mole}, computed as 2 × n0 in the script |
| Y28 | accept | Exercises address the student | "which of these equations you use" |
| P1 | accept | "Subtracting Eq. k from Eq. drg" is a substitution | Text now replaces ΔrG° by −RT ln K, shows ΔrG = RT ln Q − RT ln K = RT ln(Q/K) and names ln Q − ln K = ln(Q/K) |
| P2 | accept | Same as Y5 | See Y5 |
| P3 | accept | Why RT ln 10 changes K tenfold was not said | "because it changes the exponent −ΔrG°/RT by ln 10, and e^(ln 10) = 10" |
| P4 | accept | The first G(ξ) display skipped the insertion and the collection of standard terms | New display G(ξ) = n_N2O4(μ° + RT ln y) + n_NO2(μ° + RT ln y); a sentence collecting the standard terms and G(0) before the existing display |
| P5 | accept | K_c relation asserted | Shows p_B = c_B RT, a_B = (c_B/c°)(c°RT/p°), why the factor is a pure number, and why one factor survives for N2O4, giving K = K_c c°RT/p° |
| P6 | accept | a^(−n) = 1/a^n unnamed; product jumped to fraction | Rule named; ammonia display starts with a_N2^(−1) a_H2^(−3) a_NH3^2 |
| P7 | accept | Two steps to K = exp(−ΔH/RT) exp(ΔS/R) skipped | Exponent written out (T cancels), then "the exponential of a sum is a product" |
| P8 | accept | Same as Y2 | See Y2 |
| P9 | accept | Same as Y3 | See Y3 |
| P10 | accept | Same as Y4 | See Y4 |
| P11 | accept | No exercise on K of a sum | New E8.4 (exr-ch08-rgk-sum): formation constants of NO2 and N2O4 from the registry's JANAF ΔfG°, then K of the dissociation as their combination (0.15, the Example's K); one source, values from the script |
| P12 | accept | Isomerization solution skipped the chain-rule step | Solution (b) writes d(n_A ln y_A)/dξ with the chain rule (Section 1.2), the cancellation n_A/y_A = 1 mol, and the cancelling −1 and +1 |
| P13 | reject | Suggestion only; the box already corrects the misconception with numbers, and the extra composition (Q = 1) would add a computed point the section does not need | none |
| P14 | accept | Sealed tube against the constant-pressure setup | Example asks about "the gas at a total pressure of 1 bar"; "in the tube" dropped from the answer |
| P15 | accept | First partial derivative of the chapter, notation not tied back | Clause at Eq. 8.1: "the partial derivative of G with respect to ξ with T and p held fixed (Section 2.5)" |
| P16 | accept | Math-skill item was bare arithmetic | E8.7 now asks for ΔrG° of an isomerization that leaves one molecule in 10⁶ unreacted (and the reverse) |
| B1 | accept | Gap caused by the old unbreakable misconception box | Book's opchem-print.sty copied into the sandbox; column gaps rerun (see Builds) |
| B2 | accept | "(b)" touched the 10 tick | Panel labels moved to (0.06, 1.0) in axes coordinates; rendered and checked |
| B3 | accept | Scientific notation broke after × in print | Every m×10^e built from \val keys grouped in braces, {m\times10^{e}} (with the unit inside the group for p_CO2 and in E8.6), which TeX cannot break; chosen over \num because it keeps MathML's <mo>×</mo> and needs no siunitx parsing of \val in LaTeXML. E8.6's two \SI{5.298e-6}... values also broke after × (\SI allows it) and now use mantissa and exponent keys in the same grouped form. Checked on the rendered pages: no break after × in the section, exercises or solutions |
| B4 | reject | Decimal alignment is wanted "if the table setup allows"; it does not | Tried a left-aligned K column (every mantissa has one digit before the point, so the points align in print), but LaTeXML then marks the first column as row headers and axe reports empty-table-header (7 nodes) on Ch8.S1.html. Reverted to `rr`; true alignment needs an S column or a style-file change, outside the section's files |

**Counts.** Science 8 accepted, 0 rejected, 0 deferred. Numbers 3, 0, 0. Style 28, 0, 0. Pedagogy
15, 1 (P13), 0. Build 3, 1 (B4), 0.

**Forward pointers.** Four in the draft (8.4, 8.3, 8.2, Chapter 9). Kept one: the real-gas activity
at converter pressures (Section 8.4), which 8.4's packet delivers ("ammonia synthesis at converter
conditions and the departure from ideal gases there"). The other three were cut, not reworded.

**Heading rename (standing title rule).** Subsection "The Gibbs energy of a reacting mixture"
(one word from Engel & Reid 1st ed. §6.4 "The Gibbs Energy of a Reaction Mixture", confirmed by the
style checker on the Library of Congress contents page) renamed "A minimum between reactants and
products". Also the Derivation's title changed with its content (Y5), to "From chemical potentials
to the reaction quotient". For the orchestrator: a `spec/CHANGELOG.md` row like those for 5.1, 5.2,
6.3 and 7.5 ("OS standing approval"); I did not edit the spec.

**Notation in new text.** The new exercise avoids a K_f symbol (not in notation.md) and names the
formation constants in words. Nothing to propose.

## Builds and checks (final source, 2026-11-13)

- `compute/ch08/ch08_01.py`: runs; all asserts hold; every key written is used and every key used
  is written (check script).
- `build_figures.ps1`: exit 0; `ch08_01_gxi` rendered and inspected (named y labels on two lines,
  "(b)" clear of the 10 tick).
- `build_print.ps1`: 0 undefined references; veraPDF `PASS ...\sandboxes\s81\book_print.pdf ua2`.
  Section 8.1 on printed pages 113–117, exercises 117–118, solutions 137–138.
- `tools/column_gaps.py --pages 113-120` and `--pages 137-140`: 0 columns with a gap over 10%
  (B1's 19.3% gap on the old page 118 is gone with the breakable misconception box).
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe (`audit_all.js` method, FILTER `/^(Ch8\.S1|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab, closed afterward; `axe.min.js` removed): 14 pages, 56 runs, 0 violations, no overflow at
  320 px.
- prose_stats: 3,610 words (target 4,000, band 3,200–4,800), median sentence 21, 1 short paragraph
  opener, 0.3 colons per 1,000 words.
