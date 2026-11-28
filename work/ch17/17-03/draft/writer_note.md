# Writer note: Section 17.3 Electron spin and the fine structure of spectra

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s173`; prompt
`work/prompts/writer_common_v4.md` with the packet `work/ch17/17-03/packet.md`.

## Storyline (written before drafting)

- **Question:** Why is the yellow light of sodium two lines, and what is missing from the hydrogen
  atom of Sections 17.1 and 17.2, whose levels depend on n alone?
- **Answer:** The electron carries an angular momentum of its own, spin with s = 1/2, and a
  magnetic moment of almost one Bohr magneton; Stern and Gerlach saw its two orientations as two
  traces. In an atom the spin couples to the orbital motion, so every level with l > 0 splits into
  j = l + 1/2 and j = l − 1/2, by 17.2 cm⁻¹ in sodium's 3p and 0.366 cm⁻¹ in hydrogen's 2p. A
  level is labeled by a term symbol, and only transitions with Δl = ±1 and Δj = 0, ±1 give lines.
- **Steps (one subsection each):**
  1. *Two spots where theory allowed an odd number*: the Stern–Gerlach experiment as physics
     (energy −μ_z B, force in a nonuniform field, smear against 2l + 1 spots against two); then
     the A look back box with the story.
  2. *An angular momentum of its own*: s, m_s, magnitude and z component; why a half-integer is
     possible for spin and not for orbital motion; the orbital moment and the Bohr magneton; the
     spin moment g_e μ_B m_s (sign of flag N1); the misconception.
  3. *When spin meets orbit*: the field of the orbiting nucleus in the electron's frame;
     j = l ± 1/2 (Math note on adding two angular momenta, with the state count); l·s from
     squaring j = l + s, and the angle between l and s; the spin–orbit energy and its constant ζ;
     one-electron term symbols.
  4. *Doublets in hydrogen and sodium* (the main result measured): hydrogen's 2p splitting set by
     α², the relativistic estimate beside the measured value, the 2s trap; sodium's 3p, 47 times
     larger; D2 and D1 and their brightness; Worked example on sodium; Figure 17.2.
  5. *Which lines appear*: Δl = ±1 (the photon's angular momentum and parity) and Δj = 0, ±1,
     tested on the stored sodium levels (Table 17.1); hydrogen's 2s.
- **Entry (an everyday observation):** the yellow light of a sodium flame is two lines 0.6 nm
  apart, and the one-electron atom of 17.1–17.2 has nothing that would split a level in two. The
  second paragraph says where the section goes. 17.1 opens on a striking number and 17.2 on a
  puzzle (packet); the history is in the box, not at the start.

**One change from the packet's storyline:** the one-electron term symbols moved from step 5 to the
end of step 3, right after j, because Figure 17.2, the doublet text and the Worked example all use
the labels ²P₁/₂ and ²P₃/₂. Step 5 is now the selection rules alone, with Table 17.1 of term
symbols as its evidence.

## Paragraph first sentences, in order

1. A sodium flame glows yellow, and a spectroscope resolves its light into two lines 0.6 nm apart, the double D line of Section 13.3.
2. What the model lacks is a fourth label, for an angular momentum that the electron carries in addition to its orbital motion.
3. A small magnet, such as a loop of current, has a magnetic moment.
4. Otto Stern and Walther Gerlach built such a sorter in Frankfurt (Figure 17.1).
5. Classical physics expected the beam to widen into a continuous smear.
6. The space quantization of Section 16.2 changes this expectation, because an orbital angular momentum with quantum number l takes only 2l + 1 orientations.
7. Silver makes the conclusion sharper still, because its atom has no orbital angular momentum at all.
8. (A look back) The deposit of silver on the plate was so thin that, in the early runs, the two physicists saw nothing on it at first.
9. (A look back) Stern had by then moved to Rostock, and Gerlach ran the decisive experiment alone in Frankfurt.
10. (A look back) The result was read as a triumph for Bohr's theory, in which the angular momentum of an orbiting electron takes only certain orientations.
11. Whatever its orbital motion, every electron carries an angular momentum of its own, called electron spin or simply spin.
12. A half-integer quantum number is something that orbital motion cannot produce.
13. The magnetic moment that goes with an angular momentum follows from a classical picture first.
14. The moment that goes with spin is about twice as large as this rule predicts.
15. Silver's two traces fit this picture of a spin with its own moment.
16. (Misconception) A common reading of spin is that the electron is a tiny charged ball turning about its own axis.
17. (Misconception) Spin is not the rotation of anything we could picture but rather an intrinsic angular momentum.
18. In an atom the spin's moment does not sit in empty space.
19. Under the coupling, l and s no longer keep fixed orientations of their own.
20. (Math) In the vector model of Section 16.2, two angular momenta with quantum numbers l and s add to a total whose quantum number j runs from l + s down to |l − s|.
21. The dot product follows from j, l and s alone.
22. The spin–orbit energy is proportional to this dot product, and we write it as Eq. 17.5.
23. For a p electron, with l = 1 and s = 1/2, the bracket is 1 for j = 3/2 and −2 for j = 1/2.
24. A level of one electron is labeled by its term symbol, such as ²P₃/₂.
25. Hydrogen shows the splitting on its smallest scale, in the measured levels of its 2p electron.
26. The size of hydrogen's fine structure is set by the fine-structure constant.
27. Spin–orbit coupling explains why 2p splits, but not everything in Figure 17.2b.
28. Sodium shows the same doublet on a far larger scale.
29. The two 3p levels give the two D lines, the yellow sodium doublet of Section 13.3.
30. In a hot, dilute source such as a flame, D2 is about twice as bright as D1, although an excited atom emits at nearly the same rate in either line.
31. (Example 17.1) The 3p ²P₁/₂ and 3p ²P₃/₂ levels of sodium lie 16,956.17025 and 16,973.36619 cm⁻¹ above the ground level. (Method, Answer, check, "Both lines look yellow …", Your turn follow.)
32. Not every pair of levels is joined by a line, and two conditions decide which are.
33. Together the two conditions give the selection rule Δl = ±1.
34. The levels of sodium in Table 17.1 show the rule at work.
35. The rule on j thins the lines further, as the two 3d levels show.
36. Hydrogen offers the starkest case of a forbidden jump, in its 2s level.

(The paragraph on the angle between l and s, inside step 3, opens "The dot product also fixes the
angle between the two vectors"; it is a continuation of item 21 in the source.)

**Share of words before the main result.** The splitting of a p level into j = 3/2 and 1/2 first
appears at item 23, after about 58% of the section's prose words (2,064 of 3,589 by my count,
which leaves out displays). The measured doublets (item 25) start at about 66%. The Key idea and
the second paragraph state the result on the first page.

## Length

`tools/prose_stats.py` (final): 3,714 words (target 4,000; range 3,200–4,800), 174 sentences,
median 21 words, 8 short sentences (2.2 per 1,000), 1 short paragraph opener ("Together the two
conditions give the selection rule Δl = ±1."), 1 colon (0.3 per 1,000). "hence" 2, "accordingly"
3, "notice", "very", "really" 0. No sentence over 40 words and no paragraph over six sentences in
my check (scratch script). No numbers of 10,000 or more without commas (all through `\num`/`\SI`).

**Why 300 words below the target.** The packet's scope is covered in full; I added substance
where it served a step (why spin can be half-integer while orbital motion cannot; the angle
between l and s in the two levels, against the "parallel and antiparallel" reading; what α means
for the size of fine structure, with the 1s electron's rms speed αc; hydrogen n = 3 obeying "n and
j alone"; the Sun's double D line; the 4s cascade; the selection rule argued from the vector
addition of the Math note). The split the packet suggested ran long in the A look back box (450
words) and the misconception (350): both are shorter (about 330 and 260) because the registry
supports only so much history, and I did not want to pad either. The median sentence, 21 words,
is above the 18 the voice file aims for; the long sentences are mostly in the physics paragraphs
of steps 3 and 4. An editor may want to split a few.

## Registry check (work/ch17/flags_registry.json): how each finding is handled

- **N1 (sign of the spin moment):** the text writes μ_z = g_e μ_B m_s with g_e = −2.0023 (CODATA's
  negative sign) and says the moment points against the spin. The script asserts that μ_z < 0 for
  m_s = +1/2 and that μ_z/μ_B = −1.00115965218046; the derive string of constants.mu_B is not used.
- **N2 (H shell rows):** only the fine-structure rows (2s, 2p, 3p, 3d) are used; the bare-n rows
  never enter a number.
- **N4 (averaged A values):** only the per-line sodium A values (species.Na.d_lines_asd) are used;
  no hydrogen A value or lifetime is printed (the 2s sentence has no number).
- **N7 (widths):** "1.1 mm long and only about 0.1 to 0.2 mm across" (both widths of the paper),
  and "a fraction of a millimeter" in the Figure 17.1 caption.
- **N8 (10 percent):** "A second paper by Gerlach and Stern that spring put the moment of the silver
  atom at one Bohr magneton, within about 10%." Not tied to the plate.
- **N10 (cigar episode):** told as Stern's later recollection, in my own words, with no date
  ("in the early runs"); not tied to February 1922 and not quoted. The split trace is described as
  developed, never as made visible by smoke.
- **N9:** irrelevant to the text. **N3, N5, N6, N11, N12:** concern entries I do not use.
- **History statements used, each asserted in the script against the registry wording:** the night
  of February 7 to 8, 1922; Gerlach alone in Frankfurt, Stern in Rostock; eight-hour exposure; no
  undeflected atoms; developed deposit; length 1.1 mm, widths 0.11 and 0.20 mm; postcard to Bohr
  (no date given in the text, as advised); paper received March 1, 1922, presented as direct
  evidence for space quantization; read then as confirming Bohr's theory, today as spin. Names:
  Otto Stern, Walther Gerlach, Niels Bohr only. "Fraunhofer's dark D line" names 13.3's topic, no
  date.
- **Vacuum and air:** every wavelength printed is a vacuum wavelength from the stored levels
  (589.158 and 589.756 nm, 0.598 nm apart, said once with its medium in the Worked example); the
  script checks the stored air wavelengths against them (ratio 1.00026–1.00029). No air value is
  printed.
- **Measured against computed:** levels and splittings are called measured; the relativistic
  estimate α²R∞/16 = 0.365 cm⁻¹ and ζ are presented as computed.

**No registry value added.** Everything comes from the Chapter 17–18 entries and existing
constants (h, c, e, ε₀, m_e, k_B).

**Possible cross-section mismatch (for the chapter reader).** The packet says 13.1 prints the D-line
photon energies as D2 2.1050 eV and D1 2.1029 eV from the Handbook's air wavelengths. Photon energies
from the levels (vacuum) are 2.1044 and 2.1023 eV (my P17.4). If 13.1 computed E = hc/λ with air
wavelengths, its values are 0.03% high; the main text here prints only "2.10 eV", so nothing
conflicts on the page, but P17.4 and 13.1 would differ in the fourth decimal.

## Notation (for the Chapter 17 batch to spec/notation.md §9)

Used as the packet proposed: m_j; μ_B (Bohr magneton; collision with the chemical potential μ_B of
Part I to record, no species B appears here); μ_z (z component of a magnetic moment; no bold μ);
B (magnetic flux density, "magnetic field" in prose; collision with the virial coefficient, Part I);
α (fine-structure constant only); g_e (electron g-factor, used as a symbol with its negative CODATA
sign: **propose widening notation §6/§8 "g-factor only in Part IV" to "the electron g-factor g_e
also in Section 17.3"**; no degeneracy g appears); ζ, the spin–orbit coupling constant as a
wavenumber in cm⁻¹, energy E_so = ½hcζ[j(j+1) − l(l+1) − s(s+1)] (Eq. 17.5, printed with the
three terms on three lines, ½hcζ j(j+1) − ½hcζ l(l+1) − ½hcζ s(s+1), because the one-line bracket
overflowed 320 px in HTML and a bracket split across lines breaks LaTeXML's math parser; the text
calls the bracket "the combination j(j+1) − l(l+1) − s(s+1)"); **new: E_so** for the
spin–orbit energy (descriptive upright subscript); Δν̃ in Figure 17.2 for a level relative to the
weighted mean of the p pair; r_e (classical electron radius, misconception and C17.2 only);
L and L_z (orbital angular momentum of the classical ring, one paragraph; Section 16.2's L).

**Vectors.** notation.md asks for bold italic vectors. The book has no command for them yet:
`\boldsymbol` prints non-bold italic in the print build (unicode-math; tested), and `\symbfit` does
not exist in LaTeXML. I typed the Unicode mathematical bold italic letters 𝒍, 𝒔, 𝒋 (U+1D48D, U+1D494,
U+1D48B) in math mode: bold italic in print, `<mi>` with the same characters in HTML (tested).
**Request:** a book-wide macro (for example `\vect{l}`) in both style files, so that Chapter 16's
**L** and these letters look alike; 16.2's writer may face the same problem.

Term symbols are written `{}^{2}\mathrm{P}_{3/2}`; LaTeXML makes an `mmultiscripts` element with
the 2 as a prescript (checked in a test conversion), which is how MathML marks a prescript.
μ_B = eħ/(2m_e) is written with parentheses so that MathML does not read (eħ/2)m_e.

## Terms (\term)

Stern–Gerlach experiment, electron spin, spin quantum number, spin magnetic quantum number, Bohr
magneton, electron g-factor, spin–orbit coupling, total angular momentum quantum number, term symbol,
fine structure, fine-structure constant, parity, selection rule. Section 18.4 should cite this
section for the one-electron term symbol and Eqs. 17.4 (`eq-ch17-spi-j`) and 17.5
(`eq-ch17-spi-so`).

## Forward pointer (one)

"Each orbital of Section 17.2 thus comes in two spin states, and Section 18.3 shows how this sets
the number of electrons that an orbital can hold" (delivers 17.2's pointer to a fourth label;
Section 18.3 owns the Pauli principle). No other pointer forward. Deliveries: 17.1's clause (spin
and relativity: the lead and "Doublets", including the α² estimate of why the Schrödinger equation
does so well), 17.2's pointer (four quantum numbers), and the "why" of 13.3's double D line
(including the solar absorption lines).

## Figures and table

- **Figure 17.1 `fig-ch17-spi-sg`** (TikZ, `figures/src/ch17_03_sg.tex`): side view of oven, slits,
  magnet (sharp and grooved poles) and plate with the beam splitting; below, the magnet seen along
  the beam and two plate views, (a) expected continuous band, (b) observed two traces that meet at
  their ends. Schematic, no numbers. Rendered and checked by eye; needs the human schematic review
  (figures_and_accessibility §1). Unsure: the lens shape of the classical band is my inference
  (widest where the gradient is strongest, at the middle of the slit), stated only in the alt text
  and long description, not as a claim in the prose.
- **Figure 17.2 `fig-ch17-spi-levels`** (matplotlib from the stored levels, CSV written): (a) sodium
  3p, levels relative to the weighted mean, D2 and D1 arrows with vacuum wavelengths; (b) hydrogen
  n = 2, 2p pair and 2s. Separate scales, stated in the axis ticks and the caption.
- **Table 17.1 `tab-ch17-spi-sodium`**: the eight lowest sodium levels with l, j, term symbol and
  E/hc. Its note states that sodium's 3d pair is inverted (²D₅/₂ 0.05 cm⁻¹ below ²D₃/₂), which in
  Eq. 17.5 means a small negative ζ; I give no reason for the inversion (beyond the section).

## Proposed historical image (not added; spec §1a)

- **What:** the photograph of the split silver deposit as published in W. Gerlach and O. Stern,
  "Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld", Z. Phys. 9, 349–352 (1922),
  doi:10.1007/BF01326983, received March 1, 1922; English translation by M. Bauer,
  arXiv:2301.11343 (2023). The registry cites the translation's pp. 2–5 and its Fig. 5 for the
  widths a and b; I could not confirm from the registry which figure number holds the photograph
  itself, so the scan should be checked against the journal page before use.
- **Why it is not in the section:** it is not on Wikimedia Commons, so there is no file page whose
  license I could read (figures_and_accessibility §1a). The postcard is not proposed (protected).
- **License analysis (outline decision 2):** published in 1922, so public domain in the US
  (published before 1931). In Germany a simple photograph (Lichtbild, §72 UrhG) is protected for
  50 years from publication, which expired in 1972; if a court treated it as a photographic work
  (Lichtbildwerk, §2), protection would run 70 years after the death of the author, to 2050
  (Gerlach died in 1979, Stern in 1969, from memory; not in the registry, to be checked). A scientific record of a deposit is very probably a simple
  photograph, but that is not certain. We would scan the figure from the journal ourselves and record
  the analysis in `registry/images.json`.
- **Where it would go:** a third figure after Figure 17.1 (a comment marks the place in
  `src/ch17_03.tex`); the A look back box tells the story in words and reads well without it. It
  would be Chapter 17's one historical image.
- **Caption (proposed):** "Gerlach's plate of February 1922 shows the silver beam split into two
  traces with no deposit between them. The photograph as published by Gerlach and Stern in 1922;
  the split deposit is about 1.1 mm long and 0.1 to 0.2 mm across." (All numbers through `\val`.)
- **Alt text (proposed):** "Photograph of a silver deposit: two curved traces that separate in the
  middle and meet at both ends, like a pair of lips."
- **Long description (proposed):** "A dark, elongated deposit on a light background, about five
  times as long as it is wide. Along most of its length the deposit consists of two separate curved
  bands, one above the other, bowed apart most widely at the middle, with a clear gap between
  them. At the left and right ends the two bands converge and merge, where the atoms passed far
  from the sharp pole and were barely deflected. No deposit lies in the middle of the gap, where
  undeflected atoms would have landed." (To be checked against the actual scan.)

## Interactive candidate (none added)

The vector model of spin–orbit coupling: l and s precessing about j, with a slider for l (0 to 3)
and a toggle for j = l ± 1/2, showing the angle between l and s (65.9° and 144.7° for l = 1) and
the two levels with their 2j + 1 states beside it. Static equivalent: a vector diagram; the text
gives the angles in words, so no figure is needed now.

## Builds and checks

- Print (final): `build_print.ps1`, veraPDF `PASS ...\sandboxes\s173\book_print.pdf ua2`; no
  undefined references or warnings from my files. Section on pages 13–17 of the short book (about
  4.3 pages). `tools/column_gaps.py --pages 13-18`: 0 columns with a gap over 10%.
- HTML (final): "Conversion complete: No obvious problems". axe (`tools/axe/audit_all.js`, FILTER
  `/^(Ch17\.S3|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs, **0
  violations**; at 320 px only Chx1.html overflows (known front matter). Earlier runs found an
  `empty-table-header` (math-only headings l, j and E/hc in Table 17.1; fixed with text headings
  "*l*", "*j*", "Level, (E/hc)/cm⁻¹") and 320 px overflow from four displays and two solution lines
  (all split). The browser pane had no free tab for a while (tab cap, other agents' tabs), so one
  diagnostic run used headless Edge on a temporary runner page in `html/` (since deleted by the
  rebuild); the final audit ran in the browser pane in my own tab, now closed. axe.min.js removed.
- Observation, not mine to fix: LaTeXML's siunitx turns \num{16956.17025} into MathML
  `<mn>16</mn><mo>,</mo><mn>956.17025</mn>`, so a screen reader may read the thousands comma as a
  list separator. This affects every grouped number in the book.

## Unsure

- "Seen from the electron, the nucleus circles it … the spin's moment has a lower energy along this
  field" gives the right sign (j = l + 1/2 above for positive ζ); the factor of 2 from the
  electron's own rotating frame is left out, as the packet asks (no derivation of ζ).
- The misconception's "surface speed about 170 times c" uses the uniform sphere and the
  nonrelativistic L = (2/5)mr²ω; both assumptions are stated (C17.2 derives it).
- "In a hot, dilute source such as a flame, D2 is about twice as bright as D1" is stated without a
  stored intensity ratio; it rests on the 4:2 states and the equal A values (both from the
  registry) and the thermal-energy comparison. An editor may want a source or a hedge.
- The 4s → 3p wavelength (1140 nm) and the other non-D wavelengths are computed from the stored
  levels (Ritz principle), not stored lines; the text calls them lines "near" these wavelengths.
