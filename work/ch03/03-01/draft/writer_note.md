# Writer note: Section 3.1 Enthalpies of physical and chemical change

Writer agent, sandbox `sandboxes/s31`, 2026-11-12. Files: `src/ch03_01.tex`,
`src/ch03_01_exercises.tex`, `src/ch03_01_solutions.tex`, `compute/ch03/ch03_01.py`
(writes `compute/out/ch03_01.tex` and `figures/src/ch03_01_values.tex`),
`figures/src/ch03_01_levels.tex` (TikZ, built to `figures/ch03_01_levels.{pdf,svg}`).

## Length

3,049 words by `tools/prose_stats.py` (target 4 pages × 800 = 3,200; range 2,560–3,840), so
about 5% below the target and well inside the range. The five parts of the scope are covered in
roughly the packet's split (standard states about 500 words, transitions about 900 with the In
practice box, reaction enthalpy about 650 with the misconception, Hess's law about 600 with the
worked example, ΔrH versus ΔrU about 550 with the derivation). I stopped there rather than pad;
the remaining 150 words would have gone to a second worked case, which the four-box limit and
the exercises already cover. In print the section fills about 3.6 pages (pp. 38–41 of the sandbox
PDF). Prose stats: median sentence 22 words, 5 short sentences (1.6 per 1,000), 0 short
paragraph openers, 1 colon (0.3 per 1,000), no short pairs.

## What the section contains

- Subsections: Standard states; Enthalpies of transition; Reaction enthalpy; Hess's law; Reaction
  enthalpy and internal energy.
- Numbered equations: `eq-ch03-trn-reverse` (ΔH reverse = −ΔH forward), `eq-ch03-trn-sub`
  (Δsub = Δfus + Δvap), `eq-ch03-trn-rh` (ΔrH = Σ νB Hm(B)), `eq-ch03-trn-comb`
  (ΔrH° = −Σ νB ΔcH°(B)), `eq-ch03-trn-dnug` (Δνg), `eq-ch03-trn-hu` (ΔrH = ΔrU + Δνg RT, the
  label Section 3.3 asked for).
- Boxes (four): In practice "Dry ice as a coolant"; Common misconception (large negative ΔrH
  read as a fast reaction, methane and air); Worked example 3.1 "The enthalpy of fermentation
  from two combustions" (`ex-ch03-trn-ferment`, glucose → ethanol from two combustion enthalpies,
  Your turn: sucrose); Derivation `der-ch03-trn-hu`. One Math note (stoichiometric sums with
  signed coefficients; reversing and scaling). No Quick example: the ΔvapU = ΔvapH − RT case for
  water is in running text right before the derivation, to stay within four boxes.
- Figure `fig-ch03-trn-levels` (TikZ, drawn to scale from the values file): enthalpy levels of
  ice, liquid and vapor of water at the triple point; the sublimation arrow equals fusion plus
  vaporization. Table `tab-ch03-trn-vap`: normal boiling points and ΔvapH of N2, NH3, benzene,
  methanol, water (all WebBook fluid data at 1 atm).
- Exercises E1–E5 (signed sums and Δνg for hydrogen combustion, labeled Math skill; liquid-nitrogen
  dewar; sublimation of ice in a freezer; ΔcU of ethanol; steam scald), problems P1–P2 (methane
  burning to water vapor; heat load of a fermenter per kilogram of glucose).

## Registry values added (sandbox `registry/data.json`, by text insertion; no existing entry changed)

- `standards.T_conventional` = 298.15 K, exact (273.15 K + 25 K). Source: IUPAC Green Book 3rd
  ed., 2nd printing (2008), Section 2.11.1 (iv), p. 61 (a standard state is specified at any
  temperature), with its tabulated examples at 298.15 K (p. 60–61); CODATA Key Values and
  NIST-JANAF tabulate at 298.15 K.
- `history.standard-pressure-1982`: IUPAC has recommended 100 kPa since 1982; before that the
  standard pressure was usually 1 atm. Green Book Section 2.11.1 (v), p. 62 (text checked in the
  PDF).
- `history.standard-sign`: the plimsoll and the superscript circle are "equally acceptable".
  Green Book p. 57, note (12), and p. 71, note (16) (text checked in the PDF).

## The plimsoll mention and how ° is read

- The glyph U+29B5 (⦵) is **not** in TeX Gyre Termes Math or TeX Gyre Termes (checked with
  fontTools; only U+2296 ⊖ is there, a circled minus whose bar does not cross the circle). As the
  packet allows, the sign is therefore described in words in both editions: "the plimsoll, a
  small circle crossed by a horizontal bar that reaches beyond it". The one mention is in the
  second paragraph of "Standard states", with the IUPAC usage (both signs equally acceptable).
- History: I did not find a checked source for the ship's load line as the origin of the name,
  so the sentence carries no such claim; the history nod is the change from 1 atm to 1 bar in
  1982 (sourced). If the editor-in-chief wants the load-line story, it needs a registry source.
- Screen readers and `^\circ` in the HTML: LaTeXML writes `p^\circ` as `<msup><mi>p</mi><mo>∘</mo></msup>`, that
  is U+2218 RING OPERATOR, not U+00B0 DEGREE SIGN or a "standard" symbol. Screen readers will
  likely announce it as "p ring operator" or "p composed with" (not tested with NVDA/JAWS here).
  This affects every `^\circ` in the book; a book-wide macro or a postprocess step that maps the
  superscript ring to U+00B0 (or adds an intent/aria label "standard") would fix it. Not done
  here: the packet says to write `^\circ` and define no macro.

## Notation used and proposed (for the Chapter 3 batch, notation.md §9)

- Δtrs (`\Delta_\mathrm{trs}H`, IUPAC "trs") and Δc (`\Delta_\mathrm{c}H^\circ`, IUPAC "c"), as the
  packet asked.
- Δνg (`\Delta\nu_\mathrm{g}`) = sum of νB over gaseous species, a pure number.
- In the derivation I wrote the total amount of gas as *n*<sub>gas</sub> (`n_\mathrm{gas}`), with
  Δ*n*<sub>gas</sub> = Δνg Δξ. This is *n* with a descriptive upright label, not a new letter, but
  it is not in notation.md; propose it, or the editor can rename it.
- νB is written with the formula as label (`\nu_\mathrm{CH_4}`), as notation.md does for species
  labels; ξ (extent of reaction) is defined here with `\term`, since Chapters 1–2 do not use it.
- *H*<sub>m</sub>(B) for the molar enthalpy of species B in Eq. 3.3 (`eq-ch03-trn-rh`).

## Terms (`\term`)

standard state, standard pressure, enthalpy of transition, enthalpy of vaporization (with "often
called the heat of vaporization"), enthalpy of fusion, enthalpy of sublimation, thermochemical
equation, standard enthalpy of combustion, stoichiometric number, extent of reaction, reaction
enthalpy, standard reaction enthalpy, Hess's law. "Standard enthalpy change" is defined in plain
text, not `\term`, in case Section 3.2 wants it.

## Decisions and things I was unsure about

- **Hess example.** The packet's suggestions (graphite to diamond; C + ½O2 → CO from the
  combustions of C and CO) did not fit the registry: there is no diamond entry, and the
  combustion enthalpy of CO is itself derived from ΔfH(CO), so that cycle would return its own
  input. I used the fermentation of glucose, whose two combustion enthalpies are independent
  measurements (WebBook, Ponomarev and Migarskaya 1960; Chao and Rossini 1965). Section 3.2 owns
  ΔfH°; Eq. `eq-ch03-trn-comb` is the combustion analog, which follows from the Math note and does
  not use formation enthalpies.
- **Registry flag N6 (glucose combustion −2805.0 kJ/mol vs the often-quoted −2808).** The worked
  example prints −69.8 kJ/mol, the arithmetic result of the stated inputs; a reader using −2808
  would get about −73. I kept one decimal because the inputs are given in the problem; the
  editor may prefer "about −70".
- **Flag N2 (methane).** The section uses only the measured ΔcH°(CH4) = −890.7 ± 0.4 (Pittam and
  Pilcher) and never compares it with the value derived from formation enthalpies, so the
  JANAF-versus-Pittam difference does not arise.
- **Flag N4 (fusion at 273.16 K).** The section states the triple point explicitly wherever the
  fusion, vaporization and sublimation enthalpies of water appear (figure, text, E3), so no
  conversion to 273.15 K is implied. Dry ice's 333 kJ/kg comparison for ice uses the same value.
- Flags N1, N3, N5, N7 concern Sections 3.2 and 3.3 only.
- **Real gas versus ideal-gas standard state** (nitrogen, about 6 J/mol at 1 bar and 298.15 K):
  estimated as −Cp μJT p from the registry's Cp and μJT at 1 bar, assuming (∂H/∂p)T is constant
  between 0 and 1 bar. The text says "about".
- **Liquid volume in ΔvapU of water:** the registry has liquid densities only near 298 K, so the
  18.07 mL/mol is the room-temperature value and the text says so. The hot liquid is somewhat
  less dense, so the true fraction at the boiling point is slightly larger than the printed
  0.06%, still negligible; a liquid density at 373 K would make this exact if a checker asks.
- **Normal boiling points** are defined at 1 atm; the table and text say so. ΔvapH values at
  1 atm come from saturation data, not standard states; the text contrasts the two at 298.15 K
  (43.99 vs 44.00 kJ/mol) and says that every transition enthalpy belongs to a temperature, with
  one pointer to Section 3.3. No vapor pressures, no Trouton, no Kirchhoff.
- **"No experiment measures H_m(B)"**: one pointer to Section 3.2 for relative molar enthalpies.
  Pointers outside Chapter 3: none (apart from back-references to Chapters 1–2).
- The Math note covers what the packet listed; the reversal rule appears also as
  Eq. `eq-ch03-trn-reverse` for transitions, before the Math note, because the transitions come
  first. Hess's combination rule is stated in words, without a symbol for the multipliers
  (the obvious letter *c* is taken).
- Steam scald: the text claims that a scald from steam is worse; E5 quantifies it (about 9.5
  times the heat of the same mass of boiling water cooling to 310 K).

## Builds

All in PowerShell from the sandbox, each run waited for to the end (other sandboxes were building
at the same time, so each build took 5–8 minutes).

- `build_figures.ps1`: all figures, including `ch03_01_levels` (PDF + SVG, 33 text elements).
  Rendered and inspected: no overlapping labels, no line crossing a label; checked again in the
  HTML page (SVG with real text).
- `build_print.ps1` (final run): veraPDF `PASS ... book_print.pdf ua2`; no undefined references,
  no Overfull boxes, no missing characters. Section 3.1 fills pp. 38–41 of the sandbox PDF;
  exercises p. 42, solutions p. 54.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch3.S1 has 4 box titles, 0
  leftovers.
- axe-core over `http://localhost:8770/sandboxes/s31/html/` with FILTER
  `/^(Ch3\.S1|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`: 9 pages, 36 runs (320 and 1000 px,
  details closed and open), **0 violations, no page wider than 320 px**. Two earlier runs found
  0 violations but horizontal overflow at 320 px (the fermentation display, the ΔrH° sum, the
  ΔH = ΔU + Δ(pV) chain, the reverse-sign equation, and inline chains in four solutions); fixed by
  splitting displays into `align*` lines and inline chains at relation signs, and by writing the
  reverse-sign equation as ΔH_reverse = −ΔH_forward. `axe.min.js` removed afterward; my browser
  tab closed.
- `prose_stats.py`: 3,049 words, median sentence 22, 0 short paragraph openers, 0.3 colons per
  1,000 words.

## Unused computed keys

`s31-ch4-M`, `s31-p1-g`, `s31-w-dvapU-pct` are written by the compute script but not printed
(left over from drafts; harmless, the editor may delete them).
