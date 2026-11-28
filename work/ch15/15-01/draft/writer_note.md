# Writer note: Section 15.1 The particle in a box

Writer, 2026-11-14. Sandbox `sandboxes/s151`. Prompt: `work/prompts/writer_common_v4.md` plus the
packet `work/ch15/15-01/packet.md`. Files: `sandboxes/s151/src/ch15_01.tex`, `ch15_01_practice.tex`,
`ch15_01_solutions.tex`, `compute/ch15/ch15_01.py`, `figures/ch15_01_{levels,classical}.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question:** Why does confining a particle make its energy come in steps, and what sets their size?
- **Answer:** Between two impenetrable walls only standing waves that vanish at both walls survive, so the
  wavelength is 2L/n and the energy n²h²/8mL²: steps that widen as the box shrinks or the particle gets
  lighter, a lowest energy that never reaches zero, steps far too fine to notice for a gas molecule in a
  flask, and, for the π electrons of a dye about a nanometer long, a gap that puts the absorption in the
  visible.
- **Entry:** an observation. Three oxacarbocyanine dyes whose chains differ by one CH=CH unit absorb at
  485.0, 582.0 and 687.5 nm. The lead says that the simplest confined system accounts for this and promises
  only what the section delivers: a box, its energy ladder, and a return to the dyes. (15.2 opens with a
  historical episode and 15.3 with a puzzle, so the entries differ.)
- **Steps** (one subsection each):
  1. *Two walls, and a wave that must vanish at both*: the free particle of 14.1 between walls; continuity
     (14.2) makes ψ vanish at the walls; Math note 1 (boundary conditions); λ = 2L/n, the guitar string.
  2. *Energies on an n² ladder*: p = h/λ and E = p²/2m give Eq. eq-ch15-box-energy; a one-line check in the
     Schrödinger equation; the gaps (2n + 1)h²/8mL²; limits L → ∞ and heavy m; Quick example (an electron
     in 1 nm, against k_BT).
  3. *Nodes and the shape of each state*: Eq. eq-ch15-box-psi with Math note 2 (∫sin²); n − 1 nodes and
     curvature; |ψ₁|² at the center; orthogonality in a clause; ⟨p⟩ = 0, ⟨p²⟩ = (nh/2L)²; Figure 1.
  4. *An energy that cooling cannot remove*: zero-point energy, its reason from 14.4's inequality, 4.4's
     vibrating crystal; Common misconception.
  5. *Large quantum numbers look classical*: correspondence principle, Figure 2, nitrogen in a 1 cm flask.
  6. *Dyes whose color is set by their length*: free-electron model, Worked example (pentamethine),
     Table 1, then where the box fails (β-carotene).

The storyline was kept as planned; the six subsections carry the packet's suggested headings.

## Paragraph first sentences, in order

1. Three oxacarbocyanine dyes whose chains carry three, five and seven CH groups differ only by one CH=CH
   unit from one to the next.
2. A trend this regular asks for a simple cause, and the simplest system of quantum mechanics supplies it.
3. A free particle, one on which no force acts, can have any energy at all (Section 14.1).
4. We now enclose this particle between two walls a distance L apart.
5. Inside the box the potential energy is zero, and the Schrödinger equation of Section 14.1 keeps the
   form it has for the free particle, … where m is the mass of the particle and E its energy.
6. (Math note 1) At x = 0, sin 0 = 0 and cos 0 = 1, so ψ(0) = B, and the first condition sets B = 0.
7. The boundary conditions have done what the free particle never did, because they allow only the
   angular wavenumbers k = nπ/L.
8. A wavelength fixes a momentum.
9. The same result follows directly from the Schrödinger equation inside the box.
10. Unlike the rungs of an ordinary ladder, the energy levels of the box are not evenly spaced.
11. Two features of Eq. 15.1 carry the physics of this chapter.
12. In the limits of a long box and a heavy particle, the classical picture returns.
13. (Quick example) An electron in a box exactly 1 nm long, chosen as the size of a small molecule, has
    the lowest energy … 0.376 eV.
14. The energies tell us how far apart the states lie, and the wavefunctions tell us where the particle is
    found in each.
15. (Math note 2) The square of a sine is rewritten with the identity sin²θ = ½(1 − cos 2θ).
16. The normalized wavefunctions of the particle in a box are therefore … and ψn = 0 outside the box.
17. The nodes and the energy rise together for a reason we can see in the Schrödinger equation.
18. The probability density |ψn|² shows where the particle is likely to be found.
19. The momentum of a state in the box needs more care than its energy.
20. It would be wrong to conclude that a measurement of the momentum returns exactly +nh/2L or −nh/2L.
21. The lowest state of the box has n = 1, not n = 0, and its energy … is not zero.
22. The uncertainty principle (Section 14.4) shows why the zero-point energy cannot vanish, whatever the
    shape of the confinement.
23. This is the first reason the book can give for a remark made in Section 4.4, that the atoms of a
    crystal keep vibrating about their places even at absolute zero.
24. (Misconception) Some students expect that at absolute zero every particle comes to rest, so that
    cooling could remove all of a system's energy.
25. A classical ball bouncing between two walls at constant speed spends equal time in every part of the
    box, …
26. The energy levels show the same approach to classical behavior at large n.
27. To see how large n is in everyday conditions, we put a nitrogen molecule in a box 1 cm wide, a size we
    choose.
28. The π electrons of a conjugated chain are shared along the whole chain rather than held in one bond, …
29. The oxacarbocyanine dyes of the opening are good candidates for the model.
30. To build the box we make two choices, and they are choices rather than measured facts.
31. Each level holds at most two electrons, so the N π electrons fill the lowest N/2 levels.
32. (Worked example) The oxacarbocyanine dye whose chain carries five CH groups absorbs most strongly at
    582.0 nm in ethanol. / Method / Answer / A student may well ask why the box runs past the nitrogens. /
    Your turn.
33. The close agreement for the pentamethine dye owes something to the end allowance we chose, and the
    whole series is a fairer test.
34. Each CH=CH unit lengthens the box by two bond lengths and adds two electrons.
35. The model also explains why molecules of this size are colored at all.
36. The same model fails for β-carotene, an orange pigment whose conjugated chain holds 11 C=C bonds, …

**Share of words before the main result.** Eq. 15.1 (`eq-ch15-box-energy`) appears after about 700 of
the section's 3,560 prose words (prose_stats count), about 20 percent; the boundary conditions that produce
it (λ = 2L/n) appear at about 14 percent.

## Length

- `prose_stats.py`: **3,570 words** (math replaced by one token per formula; captions and displays not
  counted), 164 sentences, median 22 words, 1 short paragraph opener ("A wavelength fixes a momentum."),
  1 colon (0.3 per 1,000), no short pairs, "hence" 2, "notice" 1, no "very" or "really".
- The whole section as typeset (heading to the 15.2 heading in the print PDF, captions, table and every
  math token included): about 4,230 words, and it fills about 4.4 printed pages.
- Target 4,000 (3,200–4,800). By the prose count the section sits 11 percent below the target. I stopped
  there because the outline's scope is covered completely (free particle, boundary conditions, energies,
  wavefunctions and normalization, nodes, zero-point energy with its misconception, correspondence, the
  cyanine dyes and β-carotene) and the remaining budget would have gone to padding; the typeset length is
  close to the five planned pages once the figures and table are counted. The median sentence length (22)
  is above the voice target of 18, mostly because of sentences that carry a formula and its numbers.

## Registry, flags and model choices

- **Registry values added:** none. Every value comes from existing keys: `constants.h`, `c`, `e`, `k_B`,
  `m_e`, `m_p`, `N_A`; `materials.cyanine_dyes.oxacarbocyanine_series_photochemcad`;
  `species.C40H56.uv_vis_absorption_hexane_photochemcad` (and the "11 conjugated C=C" of its `_name`,
  parsed by the script); `species.C6H6.bond_length_CC_cccbdb` (stored in Å, printed only in pm);
  `species.N2.molar_mass`; `species.H2.molar_mass`; `materials.visible_light.wavelength_range_nasa`.
- **Registry numbers check (`work/ch15/flags_registry.json`, N1–N8):** read in full before finalizing.
  None of the eight findings concerns a value this section uses (N1 CO history, N2 lipoxygenase
  conditions, N3 corral affiliation, N4 nuclides note, N5 CO wavelength, N6 H2/D2 trailing zeros, N7 STM
  locator, N8 "hydrogen tunneling"). The checker verified the cyanine and β-carotene maxima against the data
  files. The compute script uses all stored values as stored and records this decision in its docstring.
  (N6 concerns H2's diatomic constants, not its molar mass, which is the only H2 value used here.)
- **Atom count of the dyes, checked:** PubChem's record for 3,3′-diethyloxacarbocyanine iodide
  (C21H21IN2O2) gives the SMILES `CCN1C2=CC=CC=C2OC1=CC=CC3=[N+](C4=CC=CC=C4O3)CC.[I-]`. The conjugated
  path N1–C(ring)=C–C=C–C(ring)=N+ holds 5 carbons and 2 nitrogens, 7 atoms, as the packet says; the
  registry's conditions confirm benzoxazole end groups and count C3, C5, C7 as the methine carbons. With one
  π electron per carbon and three from the two nitrogens, N = 8, 10, 12. No full chemical name is printed
  (the N-alkyl groups of the measured dyes are not stated in the source).
- **Model choices, said so in the text:** L = N d with d = 139.7 pm (benzene's C–C bond) and one bond
  length beyond each nitrogen; β-carotene with 22 carbons and 22 π electrons, L = 22 d. The text hedges the
  pentamethine agreement ("owes something to the end allowance we chose") and the β-carotene explanation
  ("probably opens a gap").
- **Chosen sizes:** an electron in a box exactly 1 nm long (Quick example; treated as exact so that E₁ is
  printed to three figures, 0.376 eV, rather than the packet's rounded 0.38 eV); a nitrogen molecule in a
  flask 1 cm wide at 298 K; n = 20 in Figure 2; Practice items with 0.500 nm and a 1.0 nm channel.
- **One deviation from the packet's rough check:** for the gas in a flask I compare n²E₁ with ½k_BT, the
  mean energy of motion along one direction (a third of 1.2's (3/2)k_BT), rather than with k_BT, because
  the box is one-dimensional. This gives n ≈ 4.2 × 10⁸ instead of the packet's 6 × 10⁸; either makes the
  point.
- **Printed results follow from printed inputs:** the script asserts this for every worked step
  (`same()`), which is why hc is printed to five figures (1.9864 × 10⁻²⁵ J m), h²/8m_e to four, and the
  trimethine box length as 1117.6 pm (the exact product 8 × 139.7 pm).

## Notation used that is not in spec/notation.md (for `work/ch15/notation_proposals_ch15.md`)

- *L*, length of the box (Chapter 15 only); *V*(*x*), potential energy; *E*ₙ and ψₙ(*x*); *k*, angular
  wavenumber; Δ*E*, transition energy; *N*, number of π electrons ("where N counts electrons here");
  *d*, the bond length of the model (a plain italic d in this section; the packet allowed `d_\mathrm{CC}`,
  I used *d* because no other d appears and the subscript cluttered the formulas);
  λ_calc and λ_max, computed and measured absorption wavelengths (Table 15.1 headings, proposed forms);
  HOMO and LUMO, spelled out once and termed.

## Terms

`\term`: particle in a box, boundary condition, quantum number, node, zero-point energy, correspondence
principle, free-electron model, HOMO, LUMO. Not termed (Chapters 13–14): wavefunction, normalization,
eigenfunction, Hamiltonian, standing wave, free particle, uncertainty principle. If the chapter reader
finds "quantum number" termed in Chapter 13 or 14, the term here should become plain text.

## Boxes, figures, table

- Boxes in order: Math note 1, Quick example, Math note 2, Common misconception, Worked example
  (`ex-ch15-box-cyanine`). No two of one type adjacent. No In practice box, no historical image (nothing in
  the registry fits).
- Figure 15.1 `fig-ch15-box-levels` (levels and wavefunctions, nodes marked) and Figure 15.2
  `fig-ch15-box-classical` (two panels, n = 1 and n = 20, with the classical 1/L): both rendered and
  checked for overlaps; alt text, long description and CSV from the script.
- Table 15.1 `tab-ch15-box-dyes`: five columns, quantity-calculus headings, marked header row.
- Numbered equations: `eq-ch15-box-energy` (15.1), `eq-ch15-box-psi` (15.2), `eq-ch15-box-gap` (15.3).
- **Interactive (not built, per the rules):** a slider for n and L that redraws ψₙ and |ψₙ|² beside the
  classical uniform density, with a readout of Eₙ for an electron; its static equivalents are Figures 15.1
  and 15.2.

## Cross-references and pointers

- Cited by label only (placeholders in the sandbox): 13.1 `sec-ch13-waves` (k = 2π/λ, standing waves),
  13.2 `sec-ch13-photons` (hν = hc/λ), 13.4 `sec-ch13-matterwaves` (p = h/λ), 14.1
  `sec-ch14-schrodinger` (free particle, equation, second derivative of the sine, Euler form of the sine),
  14.2 `sec-ch14-born` (continuity, normalization), 14.3 `sec-ch14-operators` (eigenfunctions,
  orthogonality), 14.4 `sec-ch14-uncertainty` (the inequality), 0.2 `sec-ch00-calculus`, 1.2
  `sec-ch01-speeds`, 4.4 `sec-ch04-thirdlaw`. The chapter reader should check that 14.1 indeed shows the
  second derivative of sin kx and writes sin kx through e^{±ikx}, as the packet's owner table says.
- **One forward pointer**, as the packet allows: in the zero-point subsection, "the quantized vibration of
  Section 15.3 has its own zero-point energy, of the same origin" (15.3 delivers the oscillator's zero-point
  energy).

## Practice items and challenges

P15.1 electron in 0.500 nm (energies, 1→2 wavelength, ultraviolet); P15.2 (Math skill) middle third for
n = 1 and 2; P15.3 maxima and zeros of |ψ₃|²; P15.4 trimethine dye with the model; P15.5 the box length
β-carotene's maximum would need; P15.6 box length with E₁ = k_BT at 298 K, and the factor √10; P15.7 H₂ in
a 1.0 nm channel (illustrative), with the temperature at which k_BT = E₁. C15.1 (Math skill) orthogonality
of ψ₁, ψ₂ and ⟨x⟩ = L/2; C15.2 Δx Δp for n = 1 (0.568ħ); C15.3 the dye series λ = λ₀N²/(N + 1) and its step.
Every solution's numbers come from the script. In P15.7 the zero-point energy is carried to three figures
as an intermediate (said in the solution), and the answers to two.

## Unsure about / for the editors

- The sentence on why light of lower energy cannot be absorbed ("a level that is already full") states
  the Pauli restriction at the general-chemistry level; Chapter 14 has not introduced spin.
- In the lead, "the first dye takes up blue-green light" (485 nm) is my reading of the wavelength, not a
  registry statement; the registry gives only the wavelengths and the visible range.
- `\SI` reads "1,350" as a decimal comma, so the β-carotene model wavelength is set as `\val{...}~nm`
  without `\SI`. A book-wide note for the editor: any `\SI` with a comma-grouped value has this problem.
- Table 15.1's second header reads "π electrons, N": a header cell holding only the math N failed axe's
  empty-table-header rule (the MathML gives it no text), so the cell carries words as well.
- For the 320 px reflow, Eqs. 15.1 and 15.2 carry their ranges (n = 1, 2, 3, …; 0 ≤ x ≤ L) in the text
  after the display, the normalization integral is two aligned lines, and the long numeric chains in
  the Quick example and the solutions are split into separate math pieces at "/" and "×".

## Build and checks

- **Print** (`build_print.ps1`, about 1.7 minutes): `PASS ...\sandboxes\s151\book_print.pdf ua2`
  (veraPDF, PDF/UA-2). No undefined references. The two overfull boxes in the log come from the stub
  openers of Chapters 19 and 20, not from this section. Section 15.1 runs from printed page 5 to page 9.
- **Column gaps** (`tools/column_gaps.py --pages 5-9`): 0 columns with a gap over 10 percent.
- **HTML** (`build_html.ps1`, about 5 minutes): "Conversion complete: No obvious problems" (an earlier
  build showed 14 MathParser warnings from inline math pieces with unbalanced parentheses; they were
  rewritten so that every piece is balanced).
- **axe** (`tools/axe/audit_all.js`, FILTER `/^(Ch15\.S1|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**. The 320 px reflow check lists only `Chx1.html` (the front-matter
  page that `work/short_sandbox_2026-11-14.md` already names as too wide). `Ch15.S1.html` and the
  solutions page `Chx4.Sx1.html` no longer overflow. The first run found one empty-table-header
  violation and overflow on both pages; both were fixed (see above).
- **MathML** checked in the built page: E_n, n², the fraction n²h²/8mL² (mfrac) and the normalization
  constant read as structured MathML.
- Figures rendered and inspected; labels do not overlap the curves.
- `axe.min.js` removed from `html/` after the audit; the browser tab I opened is closed.
