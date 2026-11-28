# Writer note, Section 25.2 The molecular partition function

Writer, Part V wave, 2026-11-15, sandbox `sandboxes/s252`.

## Storyline (written before drafting)

- **Question:** How many of its states does a molecule use at a given temperature, and why does
  nitrogen stay in its lowest vibrational level while iodine does not?
- **Answer:** The sum of the Boltzmann factors, the partition function *q*, counts the states within
  reach of *k*<sub>B</sub>*T*. It grows from the ground degeneracy toward the total number of states
  as *T* rises. For widely spaced levels it is a short sum: the ground degeneracy for most electronic
  states, and 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>) for a vibration, which is 1.00001 for N<sub>2</sub>
  and about 1.55 for I<sub>2</sub> at room temperature.
- **Entry:** the striking number of the section structure (one number per molecule: how many
  vibrational states N<sub>2</sub> and I<sub>2</sub> use at 298 K), building on 15.3's ratio in a clause.
- **Steps** (one per subsection):
  1. The sum that normalizes the populations (*q* defined over states and over levels; fractions).
  2. How many states are within reach (the two limits, the zero of energy; Math note on e<sup>−*x*</sup>).
  3. Two levels: the chlorine atom (*q*<sub>E</sub>, upper fraction, ceiling; Figure 1; Worked example).
  4. Electronic states (ground degeneracy; O<sub>2</sub>'s triplet and its a state).
  5. An evenly spaced ladder: vibration (*Θ*<sub>V</sub>, Math note on the geometric series,
     *q*<sub>V</sub>, limits; Quick example; Figure 2; Table 1; normal modes; misconception).

The packet's storyline was kept unchanged.

## Files

- `sandboxes/s252/src/ch25_02.tex`, `ch25_02_practice.tex`, `ch25_02_solutions.tex`
- `sandboxes/s252/compute/ch25/ch25_02.py` (writes `compute/out/ch25_02.tex`, 211 values, and the figures)
- `sandboxes/s252/figures/ch25_02_two.{pdf,svg,csv}` (label `fig-ch25-par-two`; Figure 25.1 in the
  sandbox, where 25.1 is a placeholder), `ch25_02_ladder.{pdf,svg,csv}` (`fig-ch25-par-ladder`,
  Figure 25.2 in the sandbox); Table 25.1 (`tab-ch25-par-thetav`)
- Table `tab-ch25-par-thetav`; Example `ex-ch25-par-chlorine`; equations `eq-ch25-par-q`, `-pop`,
  `-two`, `-thetav`, `-vib`, as the packet asked.
- No photographs (none was assigned to 25.2).

## Length

About 2,800 words (`tools/prose_stats.py`: 2,796, boxes included; practice items and solutions not
counted) against the target of 3,200 (2,560–3,840). Median sentence 19 words, 0 short paragraph
openers, 0.7 colons per 1,000 words, "hence" once.

Why below the target: every item of the outline row and of the packet's §10 is covered (definition
over states and levels, fractions, the effective-number reading, both limits, the zero of energy, the
two-level atom with Figure 1 and the Worked example, electronic partition functions with O₂, the
ladder with *Θ*<sub>V</sub>, both Math notes, the Quick example, Figure 2, Table 1, normal modes and the
misconception). The shortfall sits mainly in "The sum that normalizes the populations" (about 380
words against 450) and "Electronic states" (about 330 against 350), and Figure 1 and Table 1 carry
what would otherwise be prose. I added content only where it teaches something new (the iodine terms
summed one by one, the "effectively" reading as 1/*q* per lowest state, water's *q*<sub>V</sub>, the
anharmonic check for N₂ at 2100 K) and stopped there rather than pad.

## First sentences of the paragraphs, in order

1. Every diatomic molecule has an endless ladder of vibrational levels, yet at room temperature it
   uses only the bottom rungs, and how many depends on the molecule.
2. That number is the partition function, and this section shows what it counts.
3. *The sum that normalizes the populations.* The fraction of molecules in a state is its Boltzmann
   factor divided by the sum of the Boltzmann factors of all states, and that sum is the partition
   function.
4. States of equal energy contribute equal terms, so the sum is shorter when written over levels.
5. Dividing Eq. (pop) for level *i* by the same equation for level *j* cancels *q* and returns the
   ratio of Section 25.1, the form that Eq. 22.3 used for the strengths of spectral lines.
6. *How many states are within reach.* The value of *q* depends on where the zero of energy lies, and
   we place it at the lowest level.
7. (Math note) Writing *x* = *ε*/*k*<sub>B</sub>*T* …, its Boltzmann factor is e<sup>−*x*</sup>.
8. With these two behaviors of the Boltzmann factor, the limits of *q* at low and high temperature
   follow at once.
9. The zero of energy is a choice, and moving it changes *q* but no fraction.
10. Between the limits, the terms of *q* sort themselves by how each level compares with *k*<sub>B</sub>*T*.
11. Where the levels are crowded together …, a great many states lie within reach and *q* is large
    (Section 25.3).
12. *Two levels: the chlorine atom.* A chlorine atom shows the simplest real case, two levels close
    enough together to share the atoms between them in a flame.
13. With only two levels, the sum has just two terms, and the zero of energy at the lower level makes
    the first of them simply *g*<sub>0</sub>.
14. The share of atoms in the upper level … is *g*<sub>1</sub>e<sup>−Δ*ε*/*k*<sub>B</sub>*T*</sup>/*q*<sub>E</sub>
    (it approaches one third and never passes it).
15. (Worked example: method, room temperature, flame, the ceiling; Your turn on O<sub>2</sub>'s a state.)
16. *Electronic states.* For most molecules the electronic partition function is simply the
    degeneracy of the ground state, because the first excited state lies too high to contribute.
17. Oxygen, whose ground state is not a single state, puts the rule to a test with a degeneracy above 1.
18. The exceptions are species with a level within a few times *k*<sub>B</sub>*T* of the ground state.
19. *An evenly spaced ladder: vibration.* The levels of a harmonic oscillator, counted from *v* = 0,
    form a ladder with equal steps, and its partition function is a geometric series.
20. (Math note) A geometric series with 0 < *y* < 1 has a finite sum.
21. With *y* = e<sup>−*x*</sup> the sum is the vibrational partition function, the same sum that gave
    the oscillator's mean energy in C13.4, now with a name.
22. (Quick example: N<sub>2</sub> and I<sub>2</sub>.)
23. These are the two numbers of the opening paragraph, and the values of *x* are the ratios of Table 15.3.
24. The same comparison for seven molecules, at room temperature and in the flame of the Worked
    example, fills Table 1.
25. A polyatomic molecule vibrates in several normal modes, and in the harmonic picture of Section
    22.5 the modes are independent.
26. (Misconception) Some students expect the partition function to count all the states a molecule has.

**Share of words before the main result.** The entry gives the two numbers (1.00001 and 1.550) in
the first paragraph; the definition of *q* (the main result) appears after about 330 of the
section's words, about 12 percent.

## Decisions and things I was unsure about

1. **Room temperature is 298 K**, as in Table 15.3. The script asserts that *k*<sub>B</sub>*T* at
   298 K (4.114 × 10⁻²¹ J) and the ratios *Θ*<sub>V</sub>/*T* of N₂ (11.4), O₂ (7.63) and I₂ (1.04)
   match `s153-kT-*` and `s153-tab-*-r`; that the O₂ a state, 0.982 eV, matches `s231-o2-a-ev`; and
   that the CO₂ and H₂O fundamentals and mode counts match `s225-*`.
2. **Flame temperature**: 2100 K, the measured CARS temperature of DLR flame 22
   (`materials.flat_flame_ch4_air`), called "a temperature measured above a flat burner"; C25.1
   compares with the four measured flames (1790–2100 K) and the computed adiabatic 2226 K, as the
   registry notes say (cooled burner).
3. **hc/k<sub>B</sub> printed to six figures (1.43878 K cm)**, said in the text where it is printed:
   with four-figure constants the fourth figure of *Θ*<sub>V</sub> moves (N₂ would give 3394 instead of
   3393). The script asserts, for every *Θ*<sub>V</sub> it prints, that the six-figure constant rounds
   the same as the full value.
4. **Worked example in joules**: Δ*ε* = *hcν̃* from *h* and *c* at four figures (1.753 × 10⁻²⁰ J);
   *k*<sub>B</sub>*T* is printed as a value (as 15.3 does) rather than as *k*<sub>B</sub> × *T*, because
   1.381 × 10⁻²³ × 298 gives 4.115, not 15.3's printed 4.114. The term *g*<sub>1</sub>e<sup>−*x*</sup> is
   printed with all digits of e<sup>−*x*</sup> (1.0924), so that the printed fraction (21.5%) follows
   from the printed inputs.
5. **Figure 1 has two panels.** The upper share could be read from panel (a) as 1 − *g*<sub>0</sub>/*q*<sub>E</sub>,
   but only panel (b) shows the ceiling of one third and the two temperatures of the Worked example
   directly; one message per panel.
6. **Figure labels**: Arial has no Unicode subscript glyphs (₀, ₁, ₂ rendered as boxes), and the
   brief forbids mathtext subscripts, so the axis label *q*<sub>E</sub> is built from three text pieces
   (helper `ylabel_sub` in the script, positioned in axes coordinates), and other labels avoid
   subscripts ("nitrogen", "iodine", "4: the ground level"). Italic Latin letters (*T*, *v*) use
   mathtext italics as earlier chapters do. Both figures rendered and inspected.
7. **The Δ state's two states**: 23.1 says "a π electron contributes … one unit in either sense", which
   supports "its electrons' orbital motion about the axis can run in either sense"; cited for it.
8. **Nitric oxide** is named as an exception without a number (no NO data in the registry), as the
   packet's one sentence asks. The steepest rise of *q*<sub>E</sub> at *Θ*/2 (635 K) follows from
   d(e<sup>−*Θ*/*T*</sup>)/d*T* = (*Θ*/*T*²)e<sup>−*Θ*/*T*</sup>, largest at *T* = *Θ*/2.
9. **Practice set (6 items, 2 challenges).** The packet's "atom with a ground degeneracy above 2" is
   folded into the iodine item (²P₃/₂, *g* = 4): the registry holds atomic levels only for H, He, Li,
   Na, Hg, C (excluded by the packet), Cl and I, and sodium's excited fraction in a flame is already
   18.4's In practice. **The proton-spin Challenge was not written**, because `chl-ch24-nuc-exact`
   already derives the exact two-level excess tanh(*x*/2) for protons; the two Challenges are the
   flame thermometer and the truncated ladder. CO₂ (P25.5) uses the fundamentals that 22.5 printed;
   the solution says that harmonic wavenumbers give 1.084 instead of 1.087.
10. **Anharmonicity**: one clause with a number (N₂ at 2100 K: 1.256 from the levels of Eq. 22.14,
    summed in the script, against the harmonic 1.248), per the chapter convention.
11. **WebBook "Z" flag** on *ω*<sub>e</sub> of HF, N₂, O₂ and I₂ (15.3's registry note): these
    wavenumbers are used to four figures only.
12. **Not done**: the name *Zustandssumme* (no registry source); no historical image; no interactive.
    **Interactive, where it would go:** a temperature slider moving the bars of Figure 2 and the curve
    position in Figure 1, with a choice of molecule; Figures 1 and 2 and Table 1 are its static
    equivalent.
13. **Forward pointer**: one, to Section 25.3 ("crowded levels make *q* large"), which its packet
    delivers. Practice and Example cross-references inside the section are not pointers.
14. **Key idea**: 33 words, slightly over "about 30"; reworded from the packet without change of
    substance.
15. **Registry**: no value added; the flags of `flags_registry.json` (N1–N10) touch nothing used here.

## Symbols (for `spec/notation.md`, Part V)

Used as the packet's §4 asks: *q*<sub>E</sub>, *q*<sub>V</sub> (upright subscripts), *g*<sub>0</sub> (ground
degeneracy), *N*<sub>*i*</sub>, *N*<sub>*i*</sub>/*N*, *ε*<sub>*i*</sub>, Δ*ε*, *β*, *Θ*<sub>V</sub>, and *x* = *Θ*<sub>V</sub>/*T*
(or *ε*/*k*<sub>B</sub>*T*) locally; *y* = e<sup>−*x*</sup> inside the Math note and solutions; *q*<sub>*n*</sub>
and *S*<sub>5</sub> inside single solutions or challenges. *J* is the atomic total angular momentum
quantum number (said in a clause). The ratio of successive terms is never called *q*.

## Build results

- `build_figures.ps1`: compute script runs with every assertion passing (216 values); both figures
  rendered and inspected (PDF at 200 dpi).
- `build_print.ps1`: veraPDF `PASS … book_print.pdf ua2`; no undefined references. The section is on
  PDF pages 13–17; `tools/column_gaps.py --pages 13-17`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems". Headless axe with `audit_s252.js`
  (FILTER as in the packet; 24 pages, 96 runs): 0 violations, no page wider than 320 px. Two earlier
  320 px overflows were fixed (the Worked example's first display line and an inline chain in the
  C25.2 solution, both split at a relation sign). `axe.min.js` removed afterward; the result is in
  `sandboxes/s252/axe_s252.json`.
- MathML: the term symbols (²P₃/₂, X ³Σ<sub>g</sub>⁻, a ¹Δ<sub>g</sub>) come out as prescripted
  `mmultiscripts`, the sums with their limits as `munderover`/`munder`, and
  e<sup>−*Θ*<sub>V</sub>/*T*</sup> and *q*<sub>V</sub> as nested superscripts and subscripts. Table 1 has a
  `th scope="col"` header row and right-aligned numeric cells (`num`).
- `tools/si_comma_check.py`: no siunitx hit in 25.2's files (the one plain-math hit is in Chapter 1).
- `tools/prose_stats.py`: 2,796 words, median 19, short openers 0, colons 0.7 per 1,000.
