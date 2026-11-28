# Writer note, Section 19.3 Bond order and magnetism in diatomic molecules

Writer agent, 2026-11-14 (prompt `work/prompts/writer_common_v4.md`, packet `work/ch19/19-03/packet.md`).
Sandbox `sandboxes/s193`. Files: `src/ch19_03.tex`, `src/ch19_03_practice.tex`,
`src/ch19_03_solutions.tex`, `compute/ch19/ch19_03.py` (writes `compute/out/ch19_03.tex`,
`figures/ch19_03_pes.{pdf,svg,csv}`), `figures/src/ch19_03_mo.tex` (TikZ schematic).

## Storyline (written before drafting)

- **Question.** Why does taking one electron from N2 weaken and lengthen its bond, while taking one
  from O2 strengthens and shortens it, and why is oxygen magnetic when nitrogen is not?
- **Answer.** The valence electrons of all the second-period diatomics fill one ladder of σ and π
  molecular orbitals built from 2s and 2p, bonding and antibonding; the order differs slightly
  between B2–N2 and O2–F2 because 2s and 2p mix where their energies are close. N2 loses a bonding
  electron and O2 an antibonding one; O2's last two electrons sit unpaired, with parallel spins, in
  two degenerate antibonding π orbitals. Photoelectron energies confirm the order.
- **Entry: a puzzle with numbers** (both ions end at the same bond length, 111.6 pm, one from below
  and one from above). The second paragraph says where the section goes (ladder, bond order, the
  magnet of the chapter opening, photoelectron spectra), all on the first printed page.
- **Steps (one subsection each).**
  1. Orbitals along the axis and around it: σ and π pairs from 2s and 2p; g and u.
  2. When 2s and 2p mix: the two orderings (Figure 19.1, the opener's one diagram).
  3. Counting bonds from orbitals: bond order against R_e and D_0 (Table 19.1), B2 and F2 as the
     honest exceptions.
  4. Two unpaired electrons in oxygen: paramagnetism of O2 and B2 (misconception box).
  5. Taking one electron away: the ions (Worked example 19.1), closing the entry's puzzle.
  6. Measuring orbital energies with light: photoelectron evidence (Figure 19.2).

## Length

3,590 words by `tools/prose_stats.py` counting (body, boxes, table caption and note; figure captions
and alt text not counted), against the target of 4,000 (5 pages × 800); −10 percent, inside the
±20 percent band. Below the target because the scope is covered: the misconception box needed about
110 words, not the 300 of the packet's split, and I did not pad it; the In practice box was left
out (see below). In print the section fills about 3.8 pages of the short book (pages 9–12, with
the chapter opener on page 9). Prose stats: median sentence 19 words, no short paragraph openers,
0.3 colons per 1,000 words, no sentence over 40 words, "hence" twice, "notice" never.

## Paragraph first sentences, in order

1. Taking an electron away from a molecule would seem to weaken its bond in every case, since fewer
   electrons are left to hold the nuclei together.
2. The answer lies in the molecular orbitals of Section 19.2, extended from hydrogen to the atoms
   of the second period.
3. A hydrogen atom brings one orbital to a bond, and the two 1s orbitals of H2+ combine into one
   bonding and one antibonding orbital (Section 19.2).
4. Of the 2p orbitals, the two 2p_z orbitals point along the axis, toward each other.
5. The 2p_x and 2p_y orbitals stand perpendicular to the axis, and they overlap side by side.
6. Some pairs of atomic orbitals cannot combine at all, whatever their energies.
7. A second label records how an orbital behaves under inversion through the center of the molecule.
8. Orbitals of each kind are numbered upward in energy, counting the 1s pair.
9. If each orbital came from one pair of atomic orbitals alone, two rules would fix the order of
   the levels.
10. The rule that each molecular orbital comes from one pair of atomic orbitals is, however, too
    strict.
11. Across the second period the 2s level falls farther below the 2p level, probably for the reason
    that puts 2s below 2p in the first place (Section 18.3).
12. With the ladder in place, we fill it as we filled the orbitals of atoms.
13. An electron in a bonding orbital holds the nuclei together, and one in an antibonding orbital
    pushes them apart. (bond order, Eq. 19.1)
14. (Quick example) Fluorine adds two more electrons, which fill the 1πg pair.
15. A bond order of zero means that two atoms form no chemical bond, as for helium.
16. Table 19.1 sets the bond orders of the five molecules beside their measured bond lengths and
    their dissociation energies D_0, …
17. The correlation is good but not exact, and its exceptions are instructive.
18. The liquid oxygen of the chapter opening hangs between the poles of a magnet because two of its
    electrons are unpaired.
19. In N2 every electron is paired, the spin moments cancel, and the ground state is a singlet.
20. Two singlet states of O2, in which the two 1πg electrons have paired spins, confirm the picture.
21. (Misconception) A common reading of the Lewis structure of O2 … is that oxygen has no unpaired
    electrons.
22. Boron provides the strongest evidence that the order of the levels changes along the period.
23. Carbon, with eight valence electrons, fills the 1πu pair, and C2 is a singlet with a double bond
    made of two π pairs.
24. The ladder now answers the question of the first paragraph.
25. (Example 19.1) Does taking an electron away strengthen or weaken the bond?
26. For oxygen the signs reverse, because the electron that leaves is held less tightly in the
    molecule than in the atom.
27. The ladder of Figure 19.1 would remain a model if its levels could not be measured.
28. The photoelectron spectrum of N2 shows three bands in the valence region, …
29. The bond lengths of the three ion states tell what each orbital contributed to the bond.
30. For O2 the first ionization energy, 12.07 eV, is 3.51 eV lower than that of N2, because the
    electron comes from the antibonding 1πg, the HOMO of O2.
31. Each value in Figure 19.2 is the energy needed to reach the lowest vibrational level of an ion
    state from the lowest level of the molecule.

**Share of words before the main result.** The bond order (Eq. 19.1, the section's central
relation) first appears after 40 percent of the words (1,430 of 3,580); the answer to the opening
puzzle (subsection 5) begins at 73 percent, as the storyline intends (the puzzle needs the ladder,
the order and the filling first). The first page already states both answers in words.

## Registry numbers check (`work/ch19/flags_registry.json`): how the script handles each finding

- **N1 (O2+ X row, T_e only as "197.3 [26]").** The script sets T_e = 0 for the X state, the lower
  spin–orbit component from which the a, A, b term values and I(O2) = 12.070 eV are measured
  (comment in the script); nothing about the splitting is printed.
- **N2 (I + T_e is minimum to minimum).** The script computes the energy needed to reach each ion
  state from the neutral's v = 0 as I + [T_e + G_state(0) − G_X+(0)] hc/e, with
  G(0) = ω_e/2 − ω_e x_e/4. Note: the zero-point terms are those of the ion state and of the
  **ion's** ground state X+ (I(M2) already runs from the neutral's v = 0 to the ion's v = 0); the
  packet's wording "the ion state and the neutral" would be wrong by the difference of the two
  zero-point terms. Checks (asserts): N2+ A and B reproduce the WebBook ν00 (9015.57, 25566.04 cm⁻¹)
  to 0.1 cm⁻¹ and the checker's 16.699 and 18.751 eV; O2+ a and b give 16.103 and 18.170 eV
  (checker about 16.10 and 18.17). **O2+ A gives 17.050 eV, against the checker's 17.038 eV** from
  the printed A–X ν00 (40068.1 cm⁻¹), which is 98.6 cm⁻¹ below T_e + ΔG(0), about half the X-state
  spin–orbit splitting; ν00 is probably referred to a different spin–orbit component. I therefore
  print the two O2 states from 1πu only to the nearest eV ("near 16 and 17 eV"), O2's 3σg state to
  0.1 eV (18.2), and N2's three states to 0.01 eV (the ±0.008 eV of I(N2)). The CSV of Figure 19.2
  lists 0.01 eV values (17.05 for the A state). The text says "the energy needed to reach each
  state of the ion", never "vertical".
- **N3–N10** do not touch this section (N4 is 19.1's reduced mass; N6 concerns history entries I do
  not use).

## Numbers and rounding (decisions)

- **D_0 printed from the 0 K formation enthalpies,** kJ/mol to 0.1 and eV to 0.001, the eV value
  computed from the printed kJ/mol value. Consequence: F2 prints 1.601 eV (154.5/96.485), while the
  registry derive says 1.602 (from 154.54). N2 9.759, O2 5.117, H2 4.478 agree with 19.1's keys.
- **B2 and C2 (rule in the script):** combined uncertainty u = [(2 u_atom)² + u_molecule²]^½ (the two
  atoms are the same species, so their errors add); where u ≥ 10 kJ/mol the value is rounded to
  10 kJ/mol and 0.1 eV. B2: u = 18 kJ/mol (the packet says ±16, which treats the two atom errors as
  independent), 290 kJ/mol, 3.0 eV. C2: u = 10, 600 kJ/mol, 6.2 eV. The table note says so.
- **Ion cycle with printed values:** D_0(N2+) = 9.759 + 14.534 − 15.581 = 8.712 eV (the registry
  derive, from unrounded inputs, says 8.713); D_0(O2+) = 6.665 eV.
- **3.2's O=O dissociation enthalpy** is not repeated; the text gives only its difference from
  D_0(O2), 4.7 kJ/mol, recomputed from `species.O.dHf_298_g`.
- Counts (valence electrons, bond orders, unpaired electrons, bonding and antibonding electrons)
  come from a filling routine in the script with asserts, not typed. "0 K" is printed through a
  `\val` (s193-zeroK) to keep the rule literally.

## Notation (not in spec/notation.md; please add in §9 or §5)

| Proposed | Meaning | Status |
| --- | --- | --- |
| 2σ_g, 2σ_u, 3σ_g, 3σ_u, 1π_u, 1π_g (upright g, u subscripts; numbered with 1σ_g, 1σ_u as the 1s pair) | homonuclear diatomic molecular orbitals | used, per packet |
| (2σ_g)²(2σ_u)²… | molecular configurations, parentheses as 18.3 writes atoms | used |
| *I*(X) | ionization energy of species X (collides with moment of inertia *I*, Chapter 16, not in this section) | used; chapter reader harmonizes with 17–18 |
| ω_e, ω_e x_e | vibrational wavenumber and anharmonicity constant (P19.4, C19.1; 15.3's symbols) | used in practice items only |
| *T*_e | term energy of an ion state (C19.1 only, defined there in words) | used in one challenge |
| *S* | overlap integral (listed, §5) | cited once from 19.2 |

Bond order is written in words, no symbol. Spins: arrows in Figure 19.1, "parallel" and "paired" in
words. No term symbols are printed (singlet, triplet in words).

## Terms

`\term`/`\opchemterm`: σ orbital, π orbitals, gerade (index "gerade and ungerade (g and u labels)"),
s–p mixing, bond order, paramagnetic (index "paramagnetism"), diamagnetic (index "diamagnetism"),
photoelectron spectroscopy, highest occupied molecular orbital (HOMO). The σ and π index entries are
spelled "sigma orbital" and "pi orbital" (a math symbol in an index key may sort oddly).

## Boxes, figures, practice

- Boxes: Quick example (F2 and Ne2 bond orders), Common misconception (Lewis structure of O2, opener
  "A common reading of …", as the packet gives), Worked example 19.1 (N2+, Your turn O2+). Never two
  of a type adjacent.
- **In practice (singlet oxygen) left out:** it needs a sourced registry entry for the application
  and the emission wavelength, which I could not add from the sandbox. P19.3 mentions "singlet
  oxygen" of photochemistry in a clause and estimates the photon wavelength (1263 nm) from the stored
  T_e, called an estimate.
- **No historical image.** Proposal for the editor-in-chief: a photograph of liquid oxygen held
  between the poles of a magnet would teach the opener's point directly; I did not search or verify
  a license (Wikimedia Commons is the place to look; it must be PD, CC0 or CC BY on the file page).
- Figure 19.1 (`fig-ch19-dia-mo`): TikZ schematic, both diagrams side by side at column width
  (labels about 7.8 pt after scaling), no numerical axis, "Schematic, not to scale" in the caption;
  long description lists every level and its electrons. **Needs the human editor's review** (every
  schematic does). Atomic electrons are not drawn (only the atomic levels), to keep the column-width
  figure readable; correlation lines between atomic and molecular levels are left out for the same
  reason.
- Figure 19.2 (`fig-ch19-dia-pes`): ion-state energies as levels on an inverted eV axis (so that
  the order matches Figure 19.1), not a spectrum; CSV written.
- Practice: 6 items (anions O2−/O2²−, D_0 of F2 and B2 with its uncertainty, singlet O2 energy and
  wavelength, ω_e of N2/N2+ and O2/O2+, C2 in both orders and N2's indifference to the order, F2+);
  2 challenges (N2's three ion states from T_e and zero-point terms, with bond lengths; D_0 per unit
  bond order and the antibonding asymmetry of 19.2). All solutions from the script.
- **Interactive (not added):** an orbital diagram in which the student adds electrons one at a time
  for B2 to Ne2 and toggles s–p mixing, with bond order and unpaired electrons updating; Figure 19.1
  and Table 19.1 are its static equivalent.

## Cross-references and things for the chapter reader

- Cited by label only: 19.1 (`sec-ch19-pairbond`: R_e, D_0, σ/π bonds, the 0 K vs 298.15 K
  difference), 19.2 (`sec-ch19-lcao`: LCAO, S, the asymmetry), 18.3 (`sec-ch18-pauli`: filling, and
  why 2s lies below 2p, hedged "probably"), 18.4 (`sec-ch18-terms`: Hund, singlet, triplet), 17.3
  (`sec-ch17-spin`), 13.2 (`sec-ch13-photons`), 15.3 (practice only), 3.1, 3.2, 11.2, 0.1 (Eq. 0.1 in
  P19.3). One forward pointer, to 19.4 (`sec-ch19-polar`), in the last sentence ("whose atomic
  orbitals start at different energies"), which 19.4 delivers per its packet.
- I cite 18.3 for "the reason that puts 2s below 2p" (penetration); if 18.3 does not explain it,
  the clause should point elsewhere or explain it in place.
- I cite 19.2 for "the overlap integral S" of a 2s and a 2p_x orbital being zero by symmetry; the
  symmetry argument itself is given here.
- Chapter opener stub: the text refers to "the liquid oxygen of the chapter opening"; the opener's
  final Why it matters must mention it.
- The chapter-opener title overflows the band in print (Overfull hbox 95 pt in `ch19_opener.tex`,
  and 27 pt in Chapter 20's); not this section's, but the chapter editor should see it.

## Builds

- Print (short book): `build_print.ps1`, veraPDF `PASS …\sandboxes\s193\book_print.pdf ua2`; no
  undefined references; the only overfull boxes are the two opener titles above.
  `tools/column_gaps.py` on pages 15–19: 0 columns with a gap over 10 percent.
- HTML: LaTeXML builds without errors. The first build's MathParser warnings on the bond-order
  equation (parentheses split across align rows) were fixed by rewriting Eq. 19.1 as
  "½ × bonding electrons − ½ × antibonding electrons" on two rows.
- axe (FILTER `/^(Ch19\.S3|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs at
  320 and 1000 px, details closed and open): first run 2 violations (scrollable-region-focusable on
  Ch19.S3 from the too-wide Eq. 19.1) and 320 px overflow on Ch19.S3 and Chx4.Sx1 (a long inline
  sum in the P19.2 solution). After the fixes: **0 violations**; Ch19.S3 still overflowed at 320 px
  from Eq. 19.2 inside the Example box, now split over two rows. **Final run: 19 pages, 76 runs,
  0 violations; at 320 px only Chx1.html (the known front-matter page) is too wide.** axe.min.js
  removed afterward. Final print build after the last edits: veraPDF PASS (ua2), column gaps 0.
- Coordinator's note on `\vect`: this section uses no vectors (the inversion sentence is in words),
  so nothing to switch.
