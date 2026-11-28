# Writer note: Section 25.1 The Boltzmann distribution

Writer agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s251`. Prompt: `work/prompts/part5_writers/25.1.md`
with `writer_common_v4.md` and `writer_part5_2026-11-15.md`.

## Storyline (written before drafting)

- **Question.** Why do the populations of molecular levels fall exponentially with energy, with the
  factor exp(−Δε/k_BT) that Sections 11.1, 13.2, 22.1 and 24.1 used as a rule, and why does the same
  factor hold for any kind of level?
- **Answer.** Among all the ways that many molecules can share a fixed energy, one configuration has
  overwhelmingly the most microstates. Its shape follows from counting the surroundings: lifting a
  molecule by Δε costs the surroundings the entropy Δε/T, which divides their count of microstates by
  exp(Δε/k_BT), so every pair of populations stands in that ratio, whatever the levels belong to.
- **Entry.** The puzzle (four sections used the rule, none proved it); the two questions; the answer
  in one sentence by the end of the lead.
- **Steps (one subsection each).**
  1. *Two dice*: ordered pair = microstate, sum = macrostate, W of a sum decides its probability;
     bridge to molecules on levels sharing a fixed energy (Section 4.1 counted the same way).
  2. *Molecules on a ladder of levels*: configuration, weight W = N!/∏N_i!, the two constraints; Eq. 4.1
     recovered for two levels.
  3. *One configuration outweighs the rest*: Worked example (seven molecules, four quanta), Figure 2;
     why the compromise wins; Stirling (Math note), ln W ∝ N, Figure 3 (the ground population becomes
     sharp), the mole; most probable configuration.
  4. *Populations from a ratio*: one molecule and large surroundings; Derivation (ratio of the
     surroundings' counts, Eq. 4.8, exp and ln as inverses); limits.
  5. *Where the 1/T comes from*: each k_BT given up divides the surroundings' count by e; β = 1/k_BT as
     the slope of ln W_sur; the misconception (a molecule has no temperature).
  6. *Ratios of many populations*: the Boltzmann distribution with the sum written out; per state
     against per level; 11.1, 13.2, 22.1, 24.1 recovered; the 700-molecule check of the ratio against the
     count; A look back with the grave.

## Files

- `sandboxes/s251/src/ch25_01.tex` (section), `src/ch25_01_practice.tex` (P25.1–P25.6, C25.1–C25.2),
  `src/ch25_01_solutions.tex` (each ends with `\par Answer: …`).
- `sandboxes/s251/compute/ch25/ch25_01.py` (new folder `compute/ch25/`) writes `compute/out/ch25_01.tex`
  (201 values, keys `s251-…`), `figures/ch25_01_weights.{pdf,svg,csv}` and
  `figures/ch25_01_narrow.{pdf,svg,csv}`.
- `sandboxes/s251/registry/images.json`: the grave entry's `used_in` changed from "Section 25.1 (planned)"
  to **"Section 25.1, Figure 25.3"** (as built). The orchestrator merges it.
- `sandboxes/s251/audit_s251.js` (copy of `tools/axe/audit_all.js` with the FILTER of the packet).

## Length

3,048 words by `tools/prose_stats.py` (boxes included, figures and practice excluded) against the target
3,200 (band 2,560–3,840): 95% of the target. I stopped there because every step of the outline row and
the packet is covered and the section prints on just under four pages with three figures (pages 3–6 of
the short book); adding more would have meant a second worked case or restating the Derivation. Median
sentence 21 words, 3.6 short sentences per 1,000 words, 0 short paragraph openers, 0.7 colons per
1,000 words, no "hence", "notice", "very", "really".

**Share of words before the main result.** The ratio Eq. 25.2 first appears after 1,679 of 3,048 words
(55%). The answer is stated in words at the end of the lead (one configuration dominates; the
surroundings' count falls by exp(−Δε/k_BT)), so the reader knows the destination on the first page; the
dice, the weight and the dominance argument are the outline's required steps before the ratio.

## First sentences of the paragraphs, in order

- Four earlier sections relied on a rule that none of them proved, namely that a state of energy ε holds
  molecules in proportion to exp(−ε/k_BT).
- A pair of dice shows the counting in its simplest form.
- The sums run from 2 to 12, but they are far from equally likely.
- The step to molecules replaces each part of the dice by its molecular counterpart.
- A configuration says how many molecules occupy each level, and many microstates belong to each
  configuration.
- Not every configuration is allowed, because two conditions restrict the populations.
- The configurations that share one total energy carry widely different weights, even in a system of a
  few molecules.
- (Example 25.1) Seven molecules sit on the sites of a model crystal …
- The heaviest configuration is a compromise between two tendencies that pull in opposite directions.
- The dominance grows rapidly with the number of molecules, and a logarithm shows why.
- (Math note) Stirling's approximation … is poor only for the few molecules of the Worked example.
- The consequence for the population of the ground level appears in Figure 25.2.
- Accordingly, the populations of a macroscopic sample are sharp, because the most probable configuration
  and those close to it hold nearly all the microstates.
- The shape follows from a shortcut that never lists configurations at all.
- (Derivation 25.1) We assume three things. … With the molecule in one given state …
- The ratio of Eq. 25.2 behaves as it should in its limits.
- The temperature in the exponent is that of the surroundings, and it enters through Eq. 4.8.
- The combination 1/k_BT recurs in every formula of statistical mechanics, and it has its own symbol.
- (Misconception) It is tempting to think of temperature as a property of each molecule …
- Because Eq. 25.2 holds for every pair of levels, it fixes all the populations at once.
- Per state, the populations of the Boltzmann distribution always fall with energy …; per level they
  need not fall.
- The rule of the four earlier sections is this distribution.
- The populations that the ratio predicts agree with those found by counting.
- (A look back) In 1877 Ludwig Boltzmann related the entropy of a gas to the number of ways …

## Boxes, figures, labels

- Boxes (four): Worked example `ex-ch25-bol-ladder` (seven molecules, four quanta; five configurations;
  Your turn with five quanta), Derivation `der-ch25-bol-ratio` (with the exp/ln Math note nested, as
  13.2 nests one), Common misconception (opener "It is tempting to think …", separated from the
  Derivation by two paragraphs), A look back "Boltzmann's count". Math notes: Stirling (in the flow),
  exp and ln as inverses (inside the Derivation). No Quick example, In practice or tryit.
- Equations: `eq-ch25-bol-weight` (25.1), `eq-ch25-bol-ratio` (25.2), `eq-ch25-bol-beta` (25.3),
  `eq-ch25-bol-dist` (25.4, with the sum written out, as two align lines).
- Figures: **25.1** `fig-ch25-bol-weights` (weights of the five configurations, matplotlib, CSV);
  **25.2** `fig-ch25-bol-narrow` (relative number of microstates against N0/N for 7, 70 and 700
  molecules at 4 quanta per 7 molecules; peak sharpens at 0.636, the Boltzmann value, dotted line;
  caption cites Figure 4.2); **25.3** `fig-ch25-bol-grave` (photograph, `\figphoto[0.55]`, caption says
  that "log" on the stone is ln, as was usual in Boltzmann's time). The dice figure was dropped (packet
  §10 allows it): the dice counts are in two sentences, and three figures is what the packet prefers for
  four pages. Both plots rendered and inspected; labels moved once in Figure 25.2 to clear the curves.
- Terms (`\term`, once each): configuration, weight, most probable configuration, Boltzmann distribution.
  Not marked: microstate, macrostate, Boltzmann factor (not a term in 11.1), degeneracy, Stirling,
  population inversion.
- Forward pointer: one, to Section 25.2 for the name "partition function" of the normalizing sum. I did
  not add the 25.4 pointer for the 3/2 k_BT check (packet: at most one).

## Registry and the registry check

- No registry values added. Inputs: `constants.{k_B, h, c, N_A}`, `species.C.energy_levels_asd` (P25.3,
  P25.4). Everything else is counted or chosen (chosen values said so in the items).
- Values printed by earlier chapters are recomputed and asserted against the book's compute/out files:
  hc/k_B = 1.4388 cm K (22.2, `s222-c2`) and carbon's ³P₁ and ³P₂ at 16.42 and 43.41 cm⁻¹ (18.4,
  `s184-c-p1`, `s184-c-p2`).
- **Flag N1** (tombstone entry claims "in Vienna"): handled by printing only what the SEP sentence
  supports. The box says the formula "is engraved on his tombstone … although Boltzmann never wrote it in
  this form"; no place is named in the text, caption, alt text or long description (the image file name
  contains "vienna" but is never printed; the credit line comes from images.json, whose title names the
  Vienna Central Cemetery: the orchestrator may want to check that the credits page is acceptable under
  N1, since the photograph's own file page is the source for the location there, not the history entry).
- Not printed because no registry entry confirms them: that the constant k was named for Boltzmann after
  his death, that he divided energy into equal small parts, that 1877 preceded quantum levels. The box
  states only the 1877 counting (history.boltzmann-1877-counting) and the tombstone sentence
  (history.boltzmann-tombstone). The line "log … means the natural logarithm … as was usual in
  Boltzmann's time" is the editor-in-chief's request in the packet, not a registry statement.
- N2–N10 concern values this section does not use.

## Decisions and things I was unsure about

- **What the Derivation proves about 1/T.** It uses Eq. 4.8 as an input, so it does not independently
  prove Section 4.1's claim that the surroundings' entropy goes exactly as 1/T. I wrote that the
  Derivation shows "what that statement means in terms of counts" (each k_BT given up divides the
  surroundings' count by e) rather than that it proves it, and gave β the reading "increase of ln W_sur
  per joule the surroundings take up". The independent check against 3/2 k_BT is 25.4's; I left the
  pointer out (one forward pointer only). A science checker may want to look at this wording.
- **The 700-molecule check.** The script finds the exact most probable configuration of 700 molecules
  sharing 400 quanta by dynamic programming over the levels (verified against the enumerations of the
  Worked example and Your turn): 444, 163, 59, 22, against 445.5, 162.0, 58.9, 21.4 from the Boltzmann
  distribution at k_BT = 0.989 Δε (the temperature that gives the same mean energy, e^(−βΔε) = 4/11).
  The normalizing sum is "added term by term" (1.57); I avoided the geometric-series closed form, which
  is 25.2's Math note.
- **The mole number.** "Microstates whose ground population lies 1% of the molecules below the most
  probable one are fewer by a factor of 10^(1.6×10^20)" is computed with Stirling's form of the
  binomials (large-deviation exponent per molecule × N_A) and checked against exact log-gamma values at
  700,000 molecules (agreement within 1%).
- **Counting assumption.** Molecules are counted as distinguishable by their sites (crystal, surface);
  I did not add the clause pointing to 26.1's identical molecules.
- **Small counts in words.** Setup numbers (seven molecules, four quanta, three molecules sharing one
  quantum, "six molecules crowded") are spelled out, as 4.1 does ("four molecules"); every computed count,
  weight and probability is a `\val`.
- **Figure labels.** The packet asks for plain Unicode subscripts in matplotlib, but Arial has no
  subscript digits (matplotlib warned of missing glyphs), so the axis labels use mathtext with the custom
  Arial fontset of `spec/figures_and_accessibility.md` §3 (`$N_0$`), as Part IV scripts do. No ° or *
  in these figures.
- C25.2 uses 300 quanta: with 400 the two ratios N1/N0 and N2/N1 computed from the printed populations
  rounded to different third figures (the script asserts that they agree).
- The weight display in the Worked example writes W(6, 0, 0, 0, 1) for the weight of a configuration
  labeled by its populations; a notation used only inside the box.

## Notation used (approved for Part V, decision 8; not yet in spec/notation.md)

N_i (population of level i), N (total), N_i/N; ε_i (energy of level i), Δε (difference of two levels or
the ladder step), ε_0 for the ground level in Eq. 25.4; E total energy; β = 1/k_BT; W weight, W_sur the
surroundings' count (Derivation), P_i (probability of one state, Derivation only); ∏ explained in a clause.
g_i degeneracy (listed). No new symbols proposed.

## Interactives (none in the text; where they would go)

Populations on an evenly spaced ladder with a temperature slider (static equivalent: Eq. 25.4 and the
fractions of the last subsection), and the multiplicities of the sums of two to four dice (static
equivalent: the dice counts and P25.6). A third candidate: the histogram of Figure 25.2 with an N slider.

## Builds and checks

- `python -I compute/ch25/ch25_01.py`: 201 values; all asserts pass (enumeration totals equal the
  binomial counts, DP reproduces the enumerations, earlier chapters' printed values match).
- `build_print.ps1`: veraPDF **PASS** (PDF/UA-2), no undefined references. The section prints on pages
  3–6 of the short book (physical 13–16); `tools/column_gaps.py --pages 13-16`: 0 columns with a gap.
- `build_html.ps1`: "Conversion complete: No obvious problems". Photograph, alt text, long description
  and credit (Chapter "Image credits", Bautsch, CC0) present in the HTML.
- Headless axe audit with `audit_s251.js` (24 pages, 96 runs): **0 violations**. The first run found
  two 320 px overflows of mine (the written-out sum of Eq. 25.4 and three displays/inline chains in the
  solutions of P25.3, P25.4 and C25.2); fixed by moving the written-out sum to its own two-line display
  and splitting the chains. Final run: 0 violations, no page wider than 320 px.
- `tools/si_comma_check.py`: 0 siunitx hits; two plain-math values with thousands commas in C25.2's
  solution (90,000 and 2,530,000), which the rules allow.
- `tools/prose_stats.py`: 3,048 words, median 21, 0 short openers, 0.7 colons per 1,000 words.
