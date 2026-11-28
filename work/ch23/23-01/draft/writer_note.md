# Writer note: Section 23.1 Electronic transitions in molecules

Writer, 2026-11-15, sandbox `sandboxes/s231`. Prompts: `work/prompts/writer_common_v4.md`, `work/prompts/writer_part4_2026-11-15.md`.

## Storyline (written before drafting)

- **Question.** Why does a molecule absorb visible or ultraviolet light in a broad band, often with a comb of shoulders,
  where an atom absorbs in sharp lines (13.3), and what decides where the band lies and how strong it is?
- **Answer.** The electron jumps between molecular states, labeled like atomic terms, only where the selection rules
  allow; it jumps faster than the nuclei move, so one electronic transition is a progression of vibrational lines whose
  Franck–Condon factors measure how much the bond changes; and the kind of orbitals involved, the chromophore, sets the
  wavelength and the strength.
- **Entry.** A striking observation: 20.2 explained β-carotene's color by one Hückel gap, but its measured absorption
  (Figure 2, now stored) is a band tens of nanometers wide with two humps and a shoulder, not a line. By the end of the
  first page the reader knows that nuclei too slow to follow the electron make the band.
- **Steps (one subsection each).**
  1. Labels for molecular states: Σ, Π, Δ from σ, π, δ; 2S + 1; g and u; + and −; N2's ¹Σg⁺; O2's three states.
  2. Rules for electronic jumps: ΔΛ, ΔS, g ↔ u, Σ⁺ ↔ Σ⁺; the Laporte rule; spin–orbit mixing and vibronic coupling;
     O2's forbidden and allowed bands.
  3. Faster than the nuclei: vertical transitions, the Franck–Condon principle and factor (Math note), Figure 1
     (iodine, Morse curves, computed factors), the Worked example (N2+ against I2).
  4. Where color comes from: chromophores, Table 1, π → π*, n → π*, d–d, charge transfer, ruby, β-carotene's band
     (Figure 2), the misconception (complementary color).

## Files

- `sandboxes/s231/src/ch23_01.tex`, `ch23_01_practice.tex` (6 Practice items, 3 Challenges), `ch23_01_solutions.tex`
  (each solution ends with a line "Answer: …" for the orchestrator's `\answer` conversion; the macro is not defined in SB).
- `sandboxes/s231/compute/ch23/ch23_01.py` writes `compute/out/ch23_01.tex`, `figures/ch23_01_fc.{pdf,svg,csv}` and
  `figures/ch23_01_carotene.{pdf,svg,csv}`.
- Boxes: Math note, Worked example, Common misconception (no A look back, see below). Figures: 2, both matplotlib (no
  TikZ schematic, so no schematic review is needed). Table: 1.

## Length

3225 words by `prose_stats.py` (target 3200; this count includes the table body and excludes the two figure captions).
The A look back (150 words in the packet's split) is left out because the registry has no `history` entry for Perkin's
mauveine; Figure 2 and the ruby paragraph took its words.

## Registry values added to `sandboxes/s231/registry/data.json` (for the merge)

All added with `tools/registry_json.py` `dump()`; a diff against a copy taken before shows additions only.

1. `species.C40H56.uv_vis_spectrum_hexane_photochemcad`: the measured band of β-carotene in hexane, 840 rows
   350.24–559.99 nm at 0.25 nm, from the PhotochemCAD data file 041-abs.txt (omlc.org), the same source and scaling as the
   stored λmax and εmax. Read through a web fetch; three ranges were read twice and agreed row for row, and the 450.99 nm
   row equals the cited 139500. **Please let the numbers checker compare it with the file.** This is what makes the
   packet's Figure 2 possible (the packet said to leave Figure 2 out unless the spectrum was stored).
2. `species.C12H10N2.n_pi_star_band_benzene_photochemcad`: rows 420.0–475.0 nm of 117-abs.txt (azobenzene's weak band),
   so that the script can smooth it (flag N2). The 447.5 nm row (567) matches the stored spike.
3. `species.MnO4^-.absorption_mcbeath`: 525 nm, 3340 L mol⁻¹ cm⁻¹, neutral pH, from McBeath, Wilkinson and Graham,
   Chemosphere 251, 126626 (2020), doi:10.1016/j.chemosphere.2020.126626, read in the abstract on the Spiral record
   (the accepted manuscript is a Word file that I did not open, so no further conditions). Flag N8 notes that the value
   is higher than older handbook figures.
4. `materials.ruby.dd_absorption_bands_cook`: ruby's two broad d–d bands, Y (⁴A2g → ⁴T1g) about 25 000 cm⁻¹ in the blue
   and U (⁴A2g → ⁴T2g) about 18 000 cm⁻¹ in the yellow-green, and the red window below about 16 000 cm⁻¹, from R. F. Cook
   and C. A. Michaels, J. Res. Natl. Inst. Stand. Technol. 122, 43 (2017), doi:10.6028/jres.122.043, p. 3 and Fig. 2
   (read in the PDF). **For 23.3 (orchestrator):** the bands are now stored, so 23.3 can cite 23.1 for ruby's color and
   absorption bands; I did not touch the ²E level or the R lines.

## Registry-check findings

- **N2 (azobenzene n → π\*):** the script takes the maximum of a running mean over ±5 nm of the stored rows: 446 nm and
  520 L mol⁻¹ cm⁻¹ (two figures), in agreement with the checker's smoothing; the ratio to the π → π\* band prints as 43.
  The table note says that the value is read from the averaged spectrum.
- **N3 (Ni²⁺):** values used as stored (720 nm, 2.1); the registry entry's source should cite J. Appl. Phys. 103,
  103108 (2008) at the merge. I did not edit the existing entry.
- **N5:** r_e in Å is converted to pm in the script. **N8:** permanganate stored (above). N1, N4, N6, N7 concern
  Chapter 24.
- 15.3's script notes a WebBook "Z" flag on I2's ground-state constants (used there only for comparison). The packet
  recommends iodine, so I used it; the constants enter only computed illustrations.

## Decisions and deviations

- **Math note choice (packet §6):** the text states Eq. 23.fc00 (the 0–0 factor of two displaced harmonic wells), the
  script checks it by numerical integration, and the derivation by completing the square is Challenge
  `chl-ch23-ele-gauss`. No second Math note.
- **Overlap integral variable:** written ∫ψv′ψv″ dR (not dx as in the packet), because the two wavefunctions are centered
  at different R_e and R is the variable of 19.1's curves. The Challenge uses x, the displacement from R_e″.
- **Figure 1** uses curves of the Morse form built from the stored ω_e and ω_e x_e of each state (as 19.1's figure did
  for H2) and computes the factors numerically on a grid (finite differences, scipy `eigh_tridiagonal`). The Morse 0–0
  line reproduces the stored ν00 within 1 cm⁻¹, and the factors over all grid states add to 1 (asserted). Computed
  strongest line v′ = 32 at 528 nm; the vertical line lands at the height of v′ = 37. The Morse depth of the B state
  (ω_e²/4ω_e x_e) is a model quantity, so the bound-level share (0.94) is introduced with "in this model".
- **Worked example:** N2+ B ← X against I2 B ← X with the lower-state frequency (0.66 against 5.6 × 10⁻¹²); the Morse
  values with both frequencies (0.66 and 1.8 × 10⁻⁹) answer "which frequency?". Your turn: N2+ A ← X (0.46). The aurora
  and the color of iodine vapor are not mentioned (no registry source).
- **O2 selection rules:** a ← X breaks three rules (spin, g → g, ΔΛ = 2), not two as the packet says; b ← X also breaks
  three (spin, g → g, Σ⁻ → Σ⁺). The B state (Schumann–Runge) appears in words without a number.
- **Iodine's B state is a triplet (³Π(0+u))**; the text says in one clause that iodine's visible band joins a singlet to
  a triplet state, under strong spin–orbit coupling. I avoided writing a term symbol for it.
- **Vibronic coupling** is `\term`ed and explained in two sentences in "Rules for electronic jumps", as the Part IV prompt
  assigns (23.1 explains it; 21.3 says in one sentence that weak forbidden bands appear). If 21.3 terms it too, the
  chapter reader decides. The Laporte rule is `\term`ed here.
- **Table 1** has seven rows: β-carotene, azobenzene (both bands), benzene's symmetry-forbidden band (one row, cited to
  16.1 in the text, for vibronic coupling), Ru(bpy)3²⁺ (metal to ligand), permanganate (ligand to metal) and
  Ni(H2O)6²⁺ (d–d). No copper(II) or titanium(III) ion is stored, so nickel is the d–d example. Anthracene's progression
  is left to 23.2.
- **Complementary color** is `\term`ed inside the misconception box.
- **One forward pointer**, to Section 23.3 for the ruby laser, as the packet asks.
- **β-carotene's 476 nm hump** is called "probably the 0–0 line" and the bond-alternation reason "presumably": the
  assignment is standard but not in the registry.
- Headings are the packet's working titles; none matches the Atkins 17A subsection names listed in the packet.

## Notation to propose (spec/notation.md §9, Part IV)

| Proposed | Meaning | Note |
| --- | --- | --- |
| Σ, Π, Δ (upright) with 2S + 1 as left superscript, g/u right subscript, ± right superscript | molecular term symbols | `${}^{3}\Sigma_\mathrm{g}^{-}$` |
| *Λ* | quantum number of the component of orbital angular momentum along the axis | used in ΔΛ and as *M*Λ in a Challenge |
| X, A, B; a, b (upright, before the term symbol) | state letters | the text says the upright A is not the italic absorbance *A* |
| *v*′, *v*″, *R*e′, *R*e″ | upper and lower state (one prime for the upper) | |
| Δ*R*e = *R*e′ − *R*e″ | displacement of the two wells | |
| *λ*max, *ε*max | wavelength and coefficient at a band maximum | |
| π\*, n (upright) | antibonding π orbital, nonbonding orbital | the text separates the upright n from the italic *n* |

No new letter for the Franck–Condon factor. Challenge `chl-ch23-ele-progression` uses *s* for the exponent of
Eq. 23.fc00, defined within the Challenge; the editor may prefer to write it out.

## Interactive (not built)

Two harmonic or Morse wells whose displacement and frequencies the student drags, with the Franck–Condon sticks and the
vertical arrow updating; Figure 1 is its static equivalent.

## Style self-check

`prose_stats.py`: 3225 words, median sentence 21 words (above the 18 target; the section defines many labels in
apposition), 1 colon (0.3 per 1,000), no short paragraph openers in the prose (the two listed are table rows), no short
pairs. "hence" 1, "accordingly" 2; "notice", "very", "really" 0. No sentence over 40 words except two that end in a
display and its "where" clause. No paragraph over six sentences. The section ends on the misconception, not a summary.

**Share of words before the main result:** the lead paragraph states it in words at 4% of the section (135 of 3224
words); the Franck–Condon principle and Eq. 23.fc appear at 45% (1436 words), after the labels and the rules.

**First sentences of the paragraphs, in order:**

1. β-Carotene is orange and benzene is colorless, and Section 20.2 traced the difference to the gap …
2. The reason is that an electron jumps to a higher orbital in a time far too short for the nuclei to move.
3. The states of an atom carry the term symbols of Eq. 18.x, built on the total orbital angular momentum …
4. The multiplicity 2S + 1 stands at the upper left, as for atoms, …
5. Closed shells, the commonest case, need little work, because in a filled set of orbitals every electron … is matched …
6. Oxygen needs the full label, because its two 1πg electrons can occupy the two π orbitals in several ways.
7. Spectroscopists also name each state by a letter written before its term symbol.
8. Light joins two states only when the transition dipole moment … differs from zero, …
9. For a molecule or complex ion with a center of inversion, the parity rule carries a name of its own, the Laporte rule, …
10. Oxygen shows both kinds of transition, and its absorption from X to a breaks three rules at once, …
11. A forbidden band is often weak rather than absent, because the rules hold exactly only for idealized states.
12. An electron rearranges within roughly one period of the light wave that drives it, …
13. We follow the spectroscopic convention of one prime for the upper state and two for the lower.
14. The Franck–Condon principle turns this picture into intensities with the help of the Born–Oppenheimer approximation …
15. (Math note) The integral of the product of two functions measures how much they resemble each other.
16. Because the molecule must land somewhere, the factors from one lower level add up to one over all upper levels, …
17. Iodine shows the second limit, with computed factors that … peak at v′ = 32.
18. For two harmonic wells with the same frequency, a short formula captures both limits.
19. (Worked example) In the band B ← X of N2+ the bond shortens …, while in … I2 it lengthens …
20. In a gas at low pressure the lines of a progression stand apart, while in a liquid they merge.
21. The group of atoms in which an electronic transition happens, the chromophore, fixes where the band lies and how
    strong it is, …
22. A π → π\* transition moves an electron from a bonding π orbital to an antibonding π\* orbital spread over the same atoms.
23. An n → π\* transition lifts an electron from a lone pair on a nitrogen or oxygen atom into a π\* orbital; …
24. In a d–d transition an electron moves between the d orbitals of a transition-metal ion.
25. In a charge-transfer transition an electron moves from orbitals mainly on the ligands to orbitals mainly on the
    metal, or back.
26. Ruby shows what d–d bands can do in a crystal, where they give a gem its color.
27. We can now read the band of β-carotene in Figure 2 as a π → π\* progression blurred by the solvent.
28. (Misconception) It is tempting to think that the color of a substance is the color of the light it absorbs.

## Builds (final, 2026-11-15)

- `build_figures.ps1`: compute script runs clean (all asserts pass); `si_comma_check.py`: 0 hits.
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references or overfull boxes. The section
  prints on pages 11–14 of the short book (4 pages, the outline's budget); `column_gaps.py --pages 11-15`: 0 columns
  with a gap over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems" (two MathParser warnings in the solutions were removed by
  rewording a microstate list and an integral step).
- Headless axe (`audit_s231.js`, the packet's FILTER, 19 pages, 76 runs at 320 and 1000 px, details closed and open):
  0 violations, no overflow. Earlier runs caught an empty header cell in Figure 1's CSV table and a 320 px overflow in
  the solutions; both are fixed (CSV columns reordered, long inline chains split at relation signs). `axe.min.js` removed.
- MathML: term symbols come out as `mmultiscripts` with the multiplicity as a prescript; Table 1 has a `thead`, column
  headers, and right-aligned numeric cells.
- Figures rendered and inspected (labels clear of curves after two rounds).
