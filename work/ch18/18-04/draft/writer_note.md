# Writer note: Section 18.4 Labeling atomic states: term symbols and Hund's rules

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s184` (short book, Part III).
Prompt: `work/prompts/writer_common_v4.md` plus the packet `work/ch18/18-04/packet.md`.

## Storyline (written before drafting)

- **Question.** A carbon atom in its lowest configuration, 2s²2p², has not one energy but five.
  How do we label these levels, and which lies lowest?
- **Answer.** In a light atom the electrons' orbital angular momenta add to a total L and their
  spins to a total S, because the repulsion between the electrons is far stronger than spin–orbit
  coupling; only then do L and S couple to J. Counting the microstates the Pauli principle
  allows sorts carbon's 15 microstates into three terms, ³P, ¹D and ¹S, and five levels; Hund's
  rules pick ³P₀ as the lowest; and the selection rules for L, S and J decide which levels a line
  can join, which splits helium's spectrum into two families and makes each element's lines a
  fingerprint for chemical analysis.
- **Steps (one subsection each).**
  1. Adding the electrons' angular momenta: L, S, J and the term symbol (Russell–Saunders
     coupling; closed shells contribute nothing).
  2. One configuration, several terms: counting microstates (Math note), the carbon Worked
     example with its M_L–M_S table (the main result; the entry resolved).
  3. Which term lies lowest: Hund's rules against carbon's measured levels (Figure 1), the
     misconception (magnetism is too weak), the interval rule and its limit in mercury.
  4. Lines allowed and lines forbidden: selection rules, helium's two families (Figure 2),
     mercury's intercombination line.
  5. Atoms as analytical probes: the In practice box (emission and absorption, the Boltzmann
     fraction of excited sodium atoms).
- **Entry.** A laboratory observation: carbon's five measured levels, three within 43.41 cm⁻¹ of
  one another and two more at 1.26 and 2.68 eV; arrows in boxes cannot tell them apart. The lead
  paragraph ends by saying what the section does (add the angular momenta, count, three rules,
  three selection rules), all on the first printed page. The entry differs from 18.1–18.3's (the
  result, a striking number, a puzzle).

The packet's storyline was kept; the only change is that the arrows-in-boxes picture of the entry
is closed inside the Worked example (the two parallel arrows are the microstate M_L = 1, M_S = 1
of ³P).

## Files

- `sandboxes/s184/src/ch18_04.tex` (section), `ch18_04_practice.tex` (7 practice items,
  3 challenges), `ch18_04_solutions.tex` (10 solutions).
- `sandboxes/s184/compute/ch18/ch18_04.py` writes `compute/out/ch18_04.tex` (all `\val{s184-…}`
  keys), `figures/ch18_04_carbon.{pdf,svg,csv}` and `figures/ch18_04_helium.{pdf,svg,csv}`.
- Labels: `sec-ch18-terms`; `eq-ch18-ter-ls`, `-j`, `-symbol`, `-count`, `-interval`;
  `tab-ch18-ter-micro`; `ex-ch18-ter-carbon`; `fig-ch18-ter-carbon`, `fig-ch18-ter-helium`;
  `prc-ch18-ter-count`, `-ground`, `-jvalues`, `-allowed`, `-infrared`, `-gaps`, `-excited`;
  `chl-ch18-ter-twop`, `-interval`, `-mercury`.

## Length

prose_stats: 3,025 words of running text and boxes (without displays, figure captions and
the table); with captions and the table note about 3,150 words, against the target of 3,200
(4 pages × 800). Printed: the section fills pages 14–17 of the short book (about 3.4 pages),
practice and challenges 1.3 pages. The scope of the outline row is covered; I stopped there.

## Paragraph first sentences, in order

1. A carbon atom in its lowest configuration, 1s²2s²2p², does not have one energy but five.
2. In an atom with several electrons, the repulsion between the electrons is the strongest effect after the attraction of the nucleus.
3. The totals are quantized just as the angular momenta of single electrons are.
4. Spin–orbit coupling then combines L and S. (the one short opener)
5. Filled shells and subshells add nothing to L and S, which keeps the bookkeeping short.
6. The three quantum numbers of a level are collected in its term symbol, which Section 17.3 introduced for a single electron.
7. The vector model alone would allow two p electrons six terms, … with 36 states in all.
8. (Math note) Placing two electrons in six spin–orbitals means choosing which two are filled.
9. For N electrons in a subshell with 2(2l + 1) spin–orbitals, the same reasoning gives the number of microstates (Eq. 18.4).
10. (Example 18.1) Find the terms and levels that arise from the 2p² configuration of the carbon atom, and compare them with its five measured levels. / Method / Answer: In Table 18.1 the largest value, M_L = 2, occurs only with M_S = 0. / By Eq. 18.2, ³P splits into the levels ³P₂, ³P₁ and ³P₀. / The same table explains why the vector model's ³D term is missing. / Your turn (oxygen 2p⁴).
11. The terms of one configuration differ in energy, and three empirical rules, Hund's rules, predict which lies lowest.
12. Carbon's measured levels, drawn in Figure 18.1, follow all three of Hund's rules.
13. The first rule rests on exchange, the consequence of the antisymmetric wavefunction that Section 18.3 describes.
14. (Misconception) A natural guess is that parallel spins lie lowest because the electrons' magnetic moments attract each other when they point the same way.
15. The same spin–orbit energy predicts how far apart the levels of a term lie.
16. Russell–Saunders coupling itself has limits, and heavy atoms show them.
17. A spectral line joins two levels, but only some pairs of levels are joined by strong lines.
18. Helium shows what the spin rule does to a spectrum.
19. Because ΔS = 0, lines join singlets to singlets and triplets to triplets.
20. In heavy atoms the spin rule bends, and mercury shows by how much.
21. Every element has its own set of levels, and the selection rules fix which pairs of them its lines join, so the wavelengths of its lines identify the element.
22. (In practice) Sodium's D lines, at 589.0 nm and 589.6 nm in air, are the yellow of a sodium flame and the doublet of Section 17.3.

**Share of words before the main result** (the terms ³P, ¹D, ¹S first found, in the Answer of
Example 18.1; the Table 18.1 caption states them a little earlier in print): 1,188 of 2,954
counted words, 0.40. The lead paragraph says on page 1 where the section goes.

## prose_stats (final)

`words 3025, sentences 163, median 18, short (<10 words) 9 = 3.0 per 1k; paragraphs 32, short
openers 1, colons 1 = 0.3 per 1k, short pairs 1`. The one short opener is "Spin–orbit coupling
then combines L and S." "hence" once, "Note that" once, "Surprisingly" once, no "notice", "very",
"really"; "therefore" 3 times, "accordingly" 3 times. Longest sentences are about 30 words outside
displays. No number of 10,000 or more without a comma (all go through `\SI` or `\num`).

## Registry check (work/ch17/flags_registry.json): how each finding is handled

Decided in the docstring of `compute/ch18/ch18_04.py`:

- **N1** (sign of the spin moment in `constants.mu_B.derive`): only |μ_B| enters, squared, in the
  misconception's estimate; no effect.
- **N4** (hydrogen's shell-row A values are averages): not used. The two mercury A values are per
  line; only their ratio, 89, is printed, as the packet asks.
- **N6** (He I levels are for ⁴He, bracketed semi-empirical values with uncertainties relative to
  the limit; Hg I levels also re-optimized by Kramida 2010): no printed digit is affected (helium
  differences printed to 0.01 cm⁻¹, uncertainties below 10⁻⁴ cm⁻¹). The text calls helium's
  levels "tabulated" (in the helium paragraph, the caption of Figure 18.2 and P18.6) and carbon's,
  mercury's and sodium's "measured". No source is named in the text.
- **N11** (the `atomic_data` group): only the `ground_level` strings of B–Ne are read; the script
  derives each ground level from Hund's rules and asserts that it equals the stored one.
- N2, N3, N5, N7–N10, N12 concern hydrogen, deuterium, lithium, Stern–Gerlach history and bond
  lengths, which this section does not read.

## Registry values

No values added. Keys read: `species.C.energy_levels_asd`, `species.He.energy_levels_asd`,
`species.Hg.energy_levels_asd`, `species.Hg.resonance_lines_asd`, `species.Na.energy_levels_asd`,
`species.Na.d_lines_asd`, `atomic_data.ionization_energies_asd` (ground levels), constants `h`,
`c`, `e`, `k_B`, `mu_B`, `epsilon_0` (the magnetic constant computed as 1/(ε₀c²), not printed and
not named by symbol). `species.Hg.strong_lines_nist_handbook` was read (253.65 nm carries the
highest printed intensity, 1000, shared with 435.83 nm) to support "among the strongest lines of a
mercury lamp"; the script does not read it, since no number from it is printed.

**Chosen values, said so in the text:** 100 pm for the magnetic estimate ("a distance chosen as a
typical atomic size"); 2500 K and 3000 K for the Boltzmann fractions ("a temperature chosen for
illustration", "a second chosen temperature"). No flame or plasma temperature is stored, and no
analytical method data: the In practice box describes atomic emission and absorption spectrometry
in general terms and names no method, standard, lamp type or detection limit.

## Decisions and things I was unsure about

1. **Bold vectors.** `\boldsymbol` printed as regular italic in print (font warnings), and LaTeXML
   does not know `\symbfit`, so the draft first used `\mathbf`. After the coordinator added
   `\vect` to the sandbox style files, all 11 vectors are `\vect{L}`, `\vect{S}`, `\vect{J}`
   (bold italic in print and MathML); no `\mathbf` or `\boldsymbol` is left.
2. **Term symbols** are typed as `{}^{3}\mathrm{P}_{0}` (upright letter, prescript); the term
   letter S and the spin S are kept apart in one sentence of the text. A command such as
   `\termsym{3}{P}{0}` would make the MathML uniform; not added (style files are not mine).
3. **Term symbols as answers.** The term symbols in P18.2 (B ²P₁/₂, N ⁴S₃/₂, O ³P₂, F ²P₃/₂) and
   in the text are typed as notation; the script derives every one of them by Hund's rules and
   asserts agreement with the registry's stored ground levels, and derives every term of 2p²,
   2p⁴, 1s2s, 1s2p and 2p3p by enumerating microstates. All counts and numbers go through `\val`.
4. **Configuration line in Figure 18.1** is drawn at the average energy of the 15 states
   (0.60 eV, the center of gravity of the configuration), said in the caption. The ³P levels are
   drawn on a scale magnified 100 times, with their energies in cm⁻¹ written beside them.
5. **Helium's 1s2p ³P** is drawn as one level at ³P₁ (spread 1.06 cm⁻¹, said in the caption); it is
   not used for the third rule or the interval rule (the packet's physics trap). The 1s2p
   singlet–triplet gap uses ³P₁, as the registry check does.
6. **Sodium in the In practice box.** The excitation energy is the state-weighted average of the
   two 3p levels, 2.104 eV, printed to four figures so that the printed steps reproduce the printed
   fraction (with 2.10 eV the rounded fraction would print 1.8 × 10⁻⁴ against 1.7 × 10⁻⁴ from the
   full two-level sum; the script asserts the one-energy estimate agrees with the two-level sum
   within 3%).
7. **Mercury lamp claim.** "Atoms excited in the discharge cascade down …, and many of them end in
   ³P₁" explains why a weak-per-atom line is strong in a lamp. It is standard but not sourced in
   the registry; hedged with "many". Cut it if the science checker wants a source.
8. **Rule 2 picture** ("electrons ... circle the nucleus in the same sense ... meet less often")
   is labeled "a rough picture"; rule 3's hole argument is hedged "roughly".
9. **Photon angular momentum** as the reason for ΔL, ΔJ = 0, ±1: one sentence, stated without
   hedging; Part IV owns intensities, not this reasoning.
10. **No history.** Russell, Saunders and Hund appear only in the names of the coupling scheme and
    the rules. No historical image.
11. **Forward pointers:** none.
12. **Misconception opener:** "A natural guess is that …" (the fourth form, as assigned).
13. **Interactive (not added):** the packet's microstate table builder would go after
    Table 18.1: the student drops two electrons into the six 2p spin–orbitals and watches the
    M_L–M_S table fill and split into ¹D, ³P and ¹S; static equivalent Table 18.1 and Example 18.1.

## Notation used that is not in notation.md (for §9)

- *L*, *S*, *J* (total orbital, spin and total angular momentum quantum numbers; Decision 9),
  *M_L*, *M_S*, *M_J* (their z components), *l*₁, *l*₂, *s*₁, *s*₂ (two electrons), *m*_{l,1},
  *m*_{s,1} (z components of electron 1).
- **L**, **S**, **J** bold (vectors; see decision 1).
- Term symbol ^{2S+1}L_J with upright letter; "term" without J, "level" with J.
- *W* for the number of microstates (§7 lists it for Part V; 4.1 uses it) and *N* for the number
  of electrons in a subshell (4.1's N for molecules), in Eq. 18.4.
- *E*(*J*) for the energy of the level with quantum number J in Eq. 18.5; Δ*S*, Δ*L*, Δ*J* for the
  selection rules.
- Not used: μ₀ (said "estimated as for two small bar magnets"), μ_B as a symbol (collides with the
  chemical potential μ_B; written "one Bohr magneton"), g, A, K, ζ.

## Builds and checks

- **Print:** `build_print.ps1` in the sandbox: `PASS ...\sandboxes\s184\book_print.pdf ua2`.
  The two Overfull lines in the log come from the Chapter 19 and 20 opener stubs, not this
  section. `tools/column_gaps.py --pages 14-18`: 0 columns with a gap over 10%. I looked at every
  page of the section, the practice items and the solutions.
- **HTML:** `build_html.ps1`: "Conversion complete: No obvious problems", no `ltx_ERROR` on any
  page. Term symbols come out as MathML `mmultiscripts` with a prescript.
- **axe:** the browser pane had no free tab for the whole session (tab cap reached: nine tabs from
  other agents; `tabs_create` failed six times over about 30 minutes). I ran the same audit
  headless instead: a Node script (scratch, not in the repo) that starts Microsoft Edge headless,
  loads each page from `http://localhost:8770/sandboxes/s184/html/` over the DevTools protocol,
  injects `tools/axe/axe.min.js` and runs `axe.run` with the tags of `audit_all.js`
  (wcag2a, wcag2aa, wcag21a, wcag21aa, best-practice), at 320 and 1000 px, with details closed and
  open, plus the 320 px reflow check, over the pages matched by the FILTER
  `/^(Ch18\.S4|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (19 pages, 76 runs).
  **Result: 0 violations; 320 px overflow only on Chx1.html** (front matter, known, not mine).
  The first runs found an `empty-table-header` on Table 18.1 (headers that were math only; now
  "Orbital, M_L", "Spin, M_S = 1" …) and three displays wider than 320 px (Eqs. 18.1 and 18.2, the
  selection-rule display, the In practice calculation; all now on two or three lines). A run in
  the browser pane with `audit_all.js` is still worth doing by the build checker.
  `axe.min.js` was removed from `html/` afterward.
- **Figures:** both rendered and inspected (labels clear of lines and each other); CSV files cut to
  three or four columns so the data tables fit a phone.
