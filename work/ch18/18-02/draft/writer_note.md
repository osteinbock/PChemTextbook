# Writer note: Section 18.2 Two electrons: estimating the energy of helium

Writer agent, 2026-11-14. Sandbox `sandboxes/s182`. Files: `src/ch18_02.tex`,
`src/ch18_02_practice.tex`, `src/ch18_02_solutions.tex`, `compute/ch18/ch18_02.py` (writes
`compute/out/ch18_02.tex`, `figures/ch18_02_zeff.{pdf,svg,csv}`,
`figures/ch18_02_penetration.{pdf,svg,csv}`).

## Storyline (written before drafting)

- **Question:** How close can the two methods of Section 18.1 bring us to the measured energy of
  helium, the simplest atom with two electrons, and what does the answer say about electrons in
  larger atoms?
- **Answer:** The repulsion term keeps helium's Schrödinger equation from separating. With each
  electron in its own 1s orbital, first-order perturbation theory gives −2.75 E_h, 5.28 percent
  above the measured −2.9034 E_h; the variation principle with an adjustable orbital charge gives
  −(27/16)² E_h, 1.92 percent above, at Z_eff = Z − 5/16. Each electron screens part of the
  nucleus from the other. Screening of this kind is partial and depends on how far an orbital
  reaches inside the inner electrons, and that puts lithium's 2s below its 2p.
- **Entry (a striking number):** the two electrons are bound by 79.0 eV in all; ignoring their
  repulsion predicts 108.8 eV, so the repulsion is worth 29.8 eV, more than a third of the binding.
  The first page says that both methods of Section 18.1 repair the estimate and that the repaired
  orbitals carry over to lithium. (18.1 opens with the result, 18.3 with a puzzle, 18.4 with a
  laboratory observation.)
- **Steps (one subsection each):**
  1. *One term that will not separate*: the Hamiltonian, why the repulsion blocks an exact
     solution, the measured energy as the target.
  2. *Each electron in its own orbital*: the orbital approximation, the no-repulsion estimate,
     percent deviation (Math note).
  3. *Repulsion as a perturbation*: the average repulsion (5/8)Z E_h (Math note on two-electron
     integrals), first order 5.28 percent above.
  4. *Letting each electron see less than two protons*: variation with Z_eff (Worked example,
     the main result) and Figure 1.
  5. *How much of the nucleus each electron hides*: what Z_eff means, the table of estimates,
     the trend with Z.
  6. *Inner electrons and outer ones*: shielding and penetration in lithium (Figure 2), the
     misconception, s < p < d.

The storyline is the packet's with one change: the meaning of Z_eff got its own subsection (step
5), so the section has six subsections.

## Length

`prose_stats.py`: **2,986 words** against the target of 3,200 (range 2,560–3,840); median sentence
20 words, 0 short paragraph openers, 1 colon (0.3 per 1,000 words). The section ends about
7 percent below the target because the packet's scope is covered: every item of the outline row
and of the packet's §10 is in the text, and the numbers that would otherwise have lengthened the
prose (the four energies, their deviations) sit in Table 18.1. I added material only where it
answers a question a student would ask (what the product wavefunction means for the positions,
why kinetic energy grows as the orbital shrinks, why the shallow minimum still helps, why the
2s electron is bound more tightly although its main maximum lies farther out), not to reach the
number.

**Words before the main result.** The lead states the result in words and numbers (within 1.92
percent; screening; lithium) by word 155 of 2,986. The main result itself, Z_eff = 27/16 and
E = −2.8477 E_h in Example 18.1, first appears at word 1,723, about 58 percent of the way through,
after the two estimates it improves on.

**First sentences of the paragraphs, in order** (from `prose_stats`-style processing; X = math):

1. Taking both electrons away from a helium atom costs 79.0 eV, the sum of its two ionization energies.
2. First-order perturbation theory adds the average repulsion to the estimate made without it.
3. A helium atom consists of a nucleus of charge Ze, with Z = 2, and two electrons.
4. Without the last term, Ĥ would be the sum of two hydrogen-like Hamiltonians, one for each electron.
5. No solution of the helium problem in closed form is known, and the same holds for every atom with more than one electron.
6. The measured energy of the atom is the target for every approximation.
7. Because the repulsion is the term that blocks an exact solution, a first step is to drop it and see how much it matters.
8. The product form has a simple meaning for where the two electrons are found.
9. Each electron in a hydrogen-like 1s orbital has the energy −Z²E_h/2 (Section 17.1), so the two together have …
10. (Math note) The percent deviation of an estimate from experiment is 100 × (E_calc − E_exp)/|E_exp| …
11. Without the repulsion the deviation is −37.77%, so the atom comes out bound far too strongly.
12. Perturbation theory takes the hydrogen-like part of Eq. 18.1 as the unperturbed Hamiltonian Ĥ⁽⁰⁾.
13. (Math note) For one particle, the probability density |ψ|² (Section 14.2) weights each position.
14. Pairs of positions close together contribute most to this average, because 1/r₁₂ grows as the two electrons approach.
15. Its deviation from experiment is +5.28%, so first order overshoots in the other direction and binds the electrons too weakly.
16. Here the two methods meet, and the variation principle can only improve on the first-order result.
17. The unperturbed orbitals belong to an electron alone with the nucleus.
18. We keep the orbital product of Eq. 18.2 as the trial function but replace the charge in each orbital by an adjustable parameter Z_eff …
19. The three averages in the trial energy follow from the size of the orbitals, which shrinks as 1/Z_eff (Section 17.2).
20. The standard integrals give, for both electrons together, the kinetic energy, the attraction, and the repulsion …
21. (Example 18.1) Find the effective nuclear charge that minimizes the trial energy of helium … Z_eff = Z − 5/16 = 27/16; E = −2.8477 E_h, +1.92%.
22. A smaller charge may seem a step in the wrong direction, since a larger charge binds an electron more strongly.
23. The curve of Eq. 18.4 in Figure 18.1 shows how shallow the minimum is.
24. Read physically, Eq. 18.5 says that each electron hides, on average, 5/16 of a proton's charge from the other, at least within this model.
25. The four energies in Table 18.1 move toward experiment with each refinement, and the variational one stays above it.
26. The same calculation for the two-electron ion Li⁺, the Your turn of Example 18.1, comes within 0.79% of experiment.
27. Lithium adds a third electron, which goes into the second shell, 1s²2s¹.
28. An effective charge for each orbital turns these binding energies into a picture of the atom.
29. This charge is a model quantity of a different kind from that of Eq. 18.5.
30. The 2s electron is bound more tightly because it spends part of its time inside the core of the two 1s electrons.
31. Surprisingly, the main maximum of the 2s curve lies farther out than that of 2p, at 5.2 a₀ against 4.0 a₀ in the model.
32. The less an orbital penetrates, the closer its electron comes to the electron of a hydrogen atom.
33. (Misconception) Some students take the effective nuclear charge to be the nuclear charge minus the number of inner electrons, as if each inner electron cancelled exactly one proton.
34. In an atom with more than one electron, then, the energy of an orbital depends on its angular momentum quantum number l as well as on n.

## Boxes, figures, table

- Boxes (4): Math note (percent deviation), Math note (two-electron integrals, in words), Worked
  example 18.1, Common misconception. No two of a type adjacent (the Math notes are in different
  subsections, with text between).
- **Figure 18.1 (`fig-ch18-hel-ladder`)** is the packet's second option: the variational energy
  against Z_eff (1.2 to 2.2) with the minimum, the first-order point at Z_eff = 2 and the measured
  energy as a dotted line. I chose it over the four-line ladder because one curve shows both
  estimates and where the two methods meet (first order is the trial energy at Z_eff = Z); the
  no-repulsion value lies far off the scale and is in Table 18.1 instead. I kept the packet's
  label `fig-ch18-hel-ladder` so that other agents' references do not break; the editor may rename
  it (`fig-ch18-hel-zeff` would describe it better).
- **Figure 18.2 (`fig-ch18-hel-penetration`)**: radial distributions from hydrogen-like
  functions, core 1s² for Z − 5/16 = 2.6875 (as in Li⁺), drawn at one tenth of its height and
  shaded; 2s and 2p both for a charge of 1, the charge a fully shielded electron would feel, so
  that only the shapes differ. Caption says "a model with stated charges". No real lithium orbital
  is plotted.
- **Table 18.1 (`tab-ch18-hel-estimates`)**: four rows, E/E_h (4 decimals), E/eV (1 decimal),
  Deviation/% (2 decimals); the measured row has no deviation cell entry (empty cell). In HTML the
  numeric cells are right-aligned (class num) and carry a true minus sign (checked in Ch18.S2.html).
- Both figures rendered and inspected; labels moved twice in Figure 18.2 (the "2s inner maximum"
  leader first crossed the 2p curve, then touched the 2p label).

## Numbers, rounding and the registry findings

- Every number reaches the text through `\val{s182-…}`; printed results follow from printed
  inputs, and the script asserts this for every displayed computation (it fails if a rounding
  breaks the chain).
- **Precision choices forced by "printed from printed":** the measured helium energy is printed
  as −79.005 eV (three decimals, from the IEs 24.587 and 54.418 eV) = −2.9034 E_h with
  E_h = 27.2114 eV; with two decimals (79.01 eV) the conversion would give −2.9036. The table's eV
  column has one decimal (−108.8, −74.8, −77.5, −79.0), which follows from the E_h column times
  27.2114 eV; the entry uses the same one-decimal values. Deviations have two decimals everywhere
  (37.77, 5.28, 1.92; Li⁺ 0.79, 2.13), so text, table and solutions print one value per
  quantity. The Li⁺ energy is printed only in E_h, to five decimals (−7.27984), because the
  conversion from its two IEs with the printed hartree does not reproduce the fifth decimal and
  four decimals would make the 0.79 percent come out as 0.78 from the printed inputs. In the
  Worked example the three averages at the minimum are not printed as decimals (four-decimal
  roundings of 729/256, 27/4 and 135/128 do not add up to the four-decimal total); the example
  goes through the algebra to E = −Z_eff² E_h instead, and C18.2 prints them as exact fractions.
- **Exact fractions** (27/16, 729/256, 32/27, 43/16, 11/16, 121/256, 135/128, 729/128) come from
  `fractions.Fraction` or are asserted in the script.
- **Registry numbers check (`work/ch17/flags_registry.json`), findings that touch this section:**
  - **N3 (should-fix; Li I level source):** handled. No lithium level is printed with more than
    four figures: levels and binding energies are printed in eV to 0.001 eV (1.848, 3.544, 3.879,
    1.513; P18.3: 2.019, 1.557, 1.513), never in cm⁻¹ to 0.01. The text says nothing about the
    source. For P18.3 the 3s and 3p binding energies are given directly (from the stored values),
    because subtracting the four-figure level from 5.392 eV would change the last digit of the 3p
    value (1.558 instead of 1.557).
  - **N5 (He II IE is an evaluated theoretical value):** the sum is called "the measured energy",
    as the packet allows; precision is not discussed. The H-atom energy in C18.1 is the model's
    −E_h/2, not the stored H I ionization energy, so the HDEL/SRD 142 point does not arise.
  - **N6 (He I levels refer to helium-4; the IE table's isotope clause unsupported):** no He I
    level is used. The nuclear-motion factor is computed for helium-4 (m_alpha), 0.999863, and
    printed only as "about 0.01%" (`s182-mu-pct`), which holds for either isotope.
  - **N11 (cm⁻¹ table duplicates the eV table):** not used; wavenumbers are converted with hc/e.
  - N1, N2, N4, N7–N10, N12 concern other sections' data (spin moment, deuterium, Lyman A values,
    Stern–Gerlach, bond lengths) and do not touch this section.
- **Registry values added: none.** All inputs were already stored: He I, He II, Li I, Li II,
  Li III, Na I ionization energies; Li I levels; the H electron affinity (Chapter 19's registry
  entry, `species.H.electron_affinity_cccbdb`, 0.754 eV); constants E_h, a_0, R_inf, m_e,
  m_alpha, h, c, e, epsilon_0, N_A. The Na I IE (P18.4) is the registry's 5.13907696 eV
  (printed 5.139).
- Model results ignore nuclear motion and are in units of the infinite-mass hartree, as the
  packet asks; the text says so once (with the 0.01 percent).

## Notation (for the chapter batch, `spec/notation.md` §9)

Used as the packet asks: Z_eff (`Z_\mathrm{eff}`); r_1, r_2, r_12; ∇₁², ∇₂² (with −ħ²/2m_e, as
the packet says 17.1 writes ∇²; if 17.1 avoids ∇², the editor can switch to "the kinetic-energy
operators"); ψ(1,2), ψ_1s(1), ψ_1s(2) (subshell label upright); E^(0), E^(1), Ĥ^(0), Ĥ^(1);
E_exp (upright "exp"); E_h, a_0, hcR_∞.

**Proposed, new:**
- ***E*<sub>b</sub>** (upright b), the energy needed to remove an outer electron from a given
  orbital, its binding energy, in Eq. 18.6 (`eq-ch18-hel-zeffie`) and P18.3. The packet asked for
  "ionization energy" in words and no "IE" in display math; the 2p and 3d electrons of lithium
  are not removed from the ground state, so "ionization energy" would be wrong for them, and a
  symbol was needed in the display. Alternative if E_b collides elsewhere: write the display with
  the words "binding energy".
- ***n*\*** (effective quantum number), in P18.3 and its solution only.
- **E_calc** (upright "calc") in the percent-deviation Math note only.

Configurations: written `$\mathrm{1s^22s^1}$`, with the superscript 1 (decided once for the
section; 18.3 should match or the chapter reader should decide).

## Cross-references and pointers

- 18.1's pointer delivered: the section applies both methods to helium (lead, subsections 3–4).
  Cited only as `Section~\ref{sec-ch18-approx}`; the Math note on minima is cited in words ("the
  Math note on minima in Section 18.1"), the bound and the first-order energy likewise. When 18.1
  exists, its equation labels (`eq-ch18-app-trial`, `eq-ch18-app-bound`, `eq-ch18-app-first`) can
  replace the words.
- One forward pointer: "Section 18.3 explains why" two electrons can share 1s with opposite
  spins (18.3's packet delivers it). The closing sentence on the filling order has no pointer.
- 18.2 says "The second-order correction that Section 18.1 names … for a ground state that
  correction is never positive." If 18.1 does not mention second order after all, cut the two
  sentences that follow "Here the two methods meet".
- Cited by label: 17.1 (hydrogen-like energies, E_h, zero of energy, Z_eff²hcR∞/n²), 17.2
  (1/Z scaling, most probable radius a_0/Z, the 2s inner maximum, r⁴ near the nucleus), 17.3
  (fine-structure splittings), 15.1 (box, 1/L²), 15.2 (separation of variables), 14.2 and 14.3
  (probability density, averages), 0.1 (units, molar energy), 0.2 (integrals), 0.3 (judging an
  approximation by its error). I assumed 17.2 states the most probable radius a_0/Z of a 1s
  orbital and the r⁴ growth of 2p near the nucleus, as the packet's owner table says.
- No "exchange", "Slater determinant", "correlation" (as a term), Hartree–Fock, excited helium
  or names of people.

## Interactive candidate (not built; no `\tryit`)

A slider for Z_eff (1.0 to 2.2) that moves a point along the variational energy curve of
Figure 18.1, with the measured energy as a fixed line and the 1s radial distribution redrawn for
each value, a readout of the three averages (kinetic, attraction, repulsion) and their sum.
Static equivalent: Figure 18.1. All values could come from `compute/ch18/ch18_02.py`.

## Things I was unsure about

- **The physical reason for the smaller Z_eff.** The packet's suggested answer ("the smaller charge
  spreads the orbitals and reduces the repulsion more than it costs in attraction") is not what
  the numbers say: from Z_eff = 2 to 27/16 the attraction weakens by 1.25 E_h while the repulsion
  falls by only 0.195 E_h; the kinetic energy falls by 1.15 E_h. The correct statement is that
  near Z_eff = Z the kinetic energy and the attraction balance (their sum is stationary there),
  so a small expansion costs them nothing to first order while the repulsion falls in proportion.
  The example says this; the script asserts the energy bookkeeping.
- "Classical mechanics has the same difficulty, since three bodies that pull on one another, such
  as the Sun, Earth, and Moon, have no general solution in closed form either" is a standard
  statement (no registry source needed, no history); cut it if the editor finds it a detour.
- P18.4 (sodium): "Sodium's value is probably larger because its 3s orbital has two inner maxima
  and reaches inside a core of ten electrons around a nucleus of charge 11" is hedged; the packet
  asked for one hedged sentence.
- The Your turn answer (Li⁺, 0.79 percent) is used again in the text two paragraphs later for the
  trend with Z, with a pointer to the Your turn; the packet asked for both.
- P18.6 (fraction of the first-order error removed) is simple; the text deliberately does not state
  the 64 percent, so the item is not a repeat.

## Builds and checks

- **Print:** `build_print.ps1` (three LuaLaTeX runs, makeindex, veraPDF):
  `PASS ...\sandboxes\s182\book_print.pdf ua2`. No undefined references; the two overfull boxes in
  the log are in the Chapter 19 and 20 opener stubs, not this section. The section prints on
  pages 8–11 of the short book, its items on pages 11–12 and the solutions on page 15.
- **Column gaps:** `tools/column_gaps.py` on the section's pages (PDF 14–18) and the solutions
  (21–22): 0 columns with a gap over 10 percent.
- **HTML:** `build_html.ps1`: "Conversion complete: No obvious problems"; no `not_parsed` math
  (a first version split the parentheses of Eq. 18.4 across two lines and LaTeXML could not
  parse it; the display now breaks between terms instead).
- **axe** (`tools/axe/audit_all.js`, FILTER `/^(Ch18\.S2|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own browser tab): **19 pages, 76 runs, 0 violations**; only `Chx1.html` (front matter, known)
  is wider than 320 px. Earlier rounds, run in headless Edge through the DevTools protocol while
  the browser pane had no free tab (same script, same FILTER), found and I fixed: an
  `empty-table-header` (a header cell holding only MathML; now text-mode italics, as in Table
  1.4) and 320 px overflow from three wide displays and several inline chains with two or more
  equals signs (split at the relation signs) on Ch18.S2 and the solutions page.
- MathML: Z_eff, r_12, E_h and ∇₁² come out as msub/msubsup with the right bases and indices;
  5/16 is an mfrac. Table numeric cells are right-aligned (class `num`) with true minus signs.
- Figures rendered and inspected (PNG of the PDFs); SVG and CSV present in `html/`.
- `prose_stats.py`: 2,986 words, median 20, 0 short openers, 0.3 colons per 1,000 words. Style
  checks: "hence" once, "accordingly" twice, "thus" twice, no "notice", "very" or "really", no
  paragraph over six sentences, no sentence over 40 words (the only counts above 34 come from the
  tool joining a sentence with a display), no sentence opening with a cross-reference, no number
  of 10,000 or more in the section (P18.1 prints 7,623 with a comma, outside `\SI`).
