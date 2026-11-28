# Writer note: Section 14.2 What the wavefunction tells us

Writer agent, 2026-11-14. Sandbox `sandboxes/s142`. Prompt: `work/prompts/writer_common_v4.md` and the packet.

## Storyline (written before drafting)

- **Question:** What does the wave of one electron tell us about where that electron will be found,
  and what does quantum mechanics claim about the outcome of a single measurement?
- **Answer:** |ψ|² is a probability density (Born, 1926): the probability of finding the particle in
  a region is the area under |ψ|² there, and the whole area is 1. Only functions that are
  single-valued, finite, continuous (with a continuous slope where V is finite) and normalizable
  qualify; a plane wave is the idealization of a long wave packet. In the Copenhagen view these
  probabilities are all the theory predicts, a measurement gives one outcome, and complementarity
  says which questions an arrangement can answer; Einstein disagreed at Brussels in 1927, and other
  interpretations predict the same measurements.
- **Entry:** a puzzle. The single-electron double slit of Section 13.4: every electron lands whole
  as one dot, yet after hours the dots form fringes. The wave is not the electron smeared out and
  not a property of a crowd. Born's answer in the second paragraph, with the section's route.
- **Steps (one subsection each):**
  1. *Where the particle will be found*: |ψ|² dx is the probability in a strip; P is an area
     (Math note 1, Figure 1); units m⁻¹ and m^−1/2; the dot pattern of 13.4 is |ψ|² sampled one
     electron at a time; stationary states of 14.1 keep it fixed; Born took the idea from
     Einstein's photons. Common misconception: ψ itself as the probability (amplitudes add before
     squaring: 4 and 0).
  2. *The odds add up to one*: normalization; the constant N (Math note 2); the shared Gaussian
     normalized; Worked example (σ = 0.10 nm: N, P within ±σ, beyond ±2σ; tails).
  3. *Which functions qualify*: the four conditions with reasons; the plane wave cannot be
     normalized; wave packets (Figure 2: Re ψ swings in sign, |ψ|² does not).
  4. *What a measurement means*: the Copenhagen interpretation (probabilities fundamental, one
     outcome, complementarity), what it means for an orbital picture; A look back "Brussels,
     1927"; other interpretations in one sentence; close on the consequence.

The storyline held through drafting; the packet's proposal was kept.

## Files

- `sandboxes/s142/src/ch14_02.tex` (section), `src/ch14_02_practice.tex` (P14.1–P14.6, C14.1–C14.3),
  `src/ch14_02_solutions.tex` (full solutions).
- `sandboxes/s142/compute/ch14/ch14_02.py` writes `compute/out/ch14_02.tex` (all `\val{s142-…}`),
  `figures/ch14_02_density.{pdf,svg,csv}` and `figures/ch14_02_packet.{pdf,svg,csv}`.

## Length

`tools/prose_stats.py`: **3,354 words** (math and captions excluded), 163 sentences, median 21 words,
6 short sentences (1.8 per 1,000), 0 short paragraph openers, 1 colon (0.3 per 1,000), no sentence over
40 words, no paragraph over six sentences. Target 4,000 (5 pages × 800), band 3,200–4,800: inside the
band but about 650 words below the target. Why:

- **A look back** (packet: 550 words) is about 330. The three history entries support only the dates,
  chair, topic, the two camps, Einstein's "not yet complete", the thought experiments on position and
  momentum, and Bohr's theory of measurement. With no quotations allowed and no anecdotes, more words
  would have meant padding or unsourced history.
- **No In practice box.** The packet's idea (an X-ray map of electron density) needs a sourced entry,
  and none is stored; I did not add one. One sentence in the chemist paragraph says what such maps show,
  without a number.
- **Copenhagen** stays inside the packet's limits (no measurement postulate in operator form, no
  expectation values, no "leaves the system in an eigenstate"), which caps that subsection near 600
  words including the Quick example.

## First sentences of the paragraphs, in order

1. The single-electron double slit of Section 13.4 leaves a puzzle that the wave picture alone cannot settle.
2. Max Born proposed the answer in 1926, in his papers on collisions.
3. Born's reading is now called the Born interpretation of the wavefunction.
4. (Math note 1) The speeds of Section 1.2 used the same idea, with f(v) dv the fraction of molecules in a narrow range of speeds.
5. The units of |ψ|² give the most useful check in this section, and they fix the units of ψ as well.
6. A probability density is not itself a probability, and it can be larger than 1.
7. With this rule, the fringes of Section 13.4 can be read exactly.
8. The same density also gives averages over many measurements, such as the mean position, in the way that f(v) gave the mean speed of Section 1.2.
9. Born did not invent the idea from nothing; by his own account he carried it over from Einstein's reading of light waves (Section 13.2).
10. (Misconception) It is tempting to read the wavefunction itself as the probability, so that a negative or complex value of ψ would make no sense.
11. A particle described by ψ is certain to be found somewhere, so the probabilities of all the strips along the whole line must add up to 1.
12. (Math note 2) If a solution ψ gives ∫|ψ|² dx = I, then Nψ with N = I^−1/2 is normalized, because the constant comes out of the integral squared.
13. This chapter uses one wavefunction as its standard example, the Gaussian exp(−x²/4σ²) before normalization.
14. Normalization sets the scale of the density but not its shape.
15. Normalization leaves one choice open, because it fixes only the size of N and not its sign.
16. (Worked example) An electron that moves along x is described by the Gaussian wavefunction of Eq. 14.3 with σ = 0.10 nm, a width we choose to be comparable with the size of an atom.
17. The probabilities of the Worked example hold for a Gaussian of any width.
18. The Born interpretation decides which solutions of the Schrödinger equation can describe a particle, and four conditions follow from it, each for a physical reason.
19. The other two conditions come from the Schrödinger equation itself.
20. The Gaussian of Eq. 14.3 passes all four tests, since it is single-valued, finite and smooth everywhere, and the area under its square is finite.
21. The free particle of Section 14.1, e^ikx, passes the first, third and fourth tests but fails the second.
22. The packet of Figure 14.2 is the Gaussian of Eq. 14.3 multiplied by e^ik0x, a plane wave whose wavenumber k0 sets the central wavelength 2π/k0.
23. The Gaussian of Eq. 14.3 and this packet have the same density, yet they are not the same state.
24. A packet much longer than its wavelength looks, over any stretch of a few wavelengths, almost like a plane wave, and yet it remains normalizable.
25. Born's rule says how to calculate probabilities, but it does not say what they mean.
26. The first claim is that the probabilities are fundamental, so that only the probability of a result can be predicted.
27. The second claim is that a measurement gives one definite outcome.
28. (Quick example) A short program can imitate the build-up of a dot pattern for the density of Figure 14.1.
29. The third claim concerns complementarity, the term of Section 13.4 for the wave and particle aspects that no single arrangement shows together.
30. The fringes also rule out the simplest picture of definite but unknown paths.
31. For a chemist the Born interpretation changes how an orbital picture should be read.
32. (A look back) The meaning of the probabilities was disputed almost as soon as Born proposed them.
33. Einstein held that quantum mechanics was not yet complete, and the conference did not win him over.
34. The exchange that began in Brussels continued for years, and it was fought with experiments carried out in thought rather than in a laboratory.
35. Other interpretations of quantum mechanics exist, some of them with hidden variables and some with branching worlds.

**Share of words before the main result:** the result (|ψ|² is a probability density) is stated in
words in the second paragraph, after about 150 words (5 percent of the section); its equation,
Eq. 14.1 (`eq-ch14-bor-prob`), follows after about 330 words (10 percent).

## Boxes, figures, items

- Boxes: Common misconception ("It is tempting to read …", the chapter's assigned opener), Worked
  example `ex-ch14-bor-gauss`, Quick example (dots drawn at random from Figure 14.1's density),
  A look back "Brussels, 1927" (the chapter's one, no image, per decision 2); two Math notes. No two of a
  type adjacent.
- Figures: `fig-ch14-bor-density` (shaded area 0.683 labeled in words on the plot, dotted bounds) and
  `fig-ch14-bor-packet` (real part of ψ thin, |ψ|² thick, direct labels). Both rendered and inspected;
  alt text, long descriptions and CSVs through the script. Text-mode "|" turns into an em dash in
  LaTeXML, so the alt texts and long descriptions say "probability density" instead of |ψ|².
- Practice P14.1–P14.6 (`prc-ch14-bor-areas`, `-cusp`, `-units`, `-qualify`, `-slits`, `-packet`) and
  Challenges C14.1–C14.3 (`chl-ch14-bor-sum`, `-scale`, `-time`), each with a full solution.
- Labels the packet suggested are all used: `eq-ch14-bor-prob`, `eq-ch14-bor-norm`, `eq-ch14-bor-gauss`,
  `ex-ch14-bor-gauss`, `fig-ch14-bor-density`, `fig-ch14-bor-packet`.
- Pointers delivered: 13.4's dot pattern read as |ψ|² sampled one electron at a time; 14.1's stationary
  states keep the probabilities fixed in time. One forward pointer, to Section 14.4 (the uncertainty
  principle, in the A look back), as the packet allows.
- Terms: Born interpretation, probability density (first `\term`: 1.2 uses the phrase only in a Math
  note, not as a term), normalized, normalization constant, square-integrable, wave packet, Copenhagen
  interpretation.

## Registry

- Keys read: `history.born-probability-1926` (1926, Nobel 1954 and its motivation, the Einstein link),
  `history.solvay-conference-1927` (fifth conference, Brussels, October 24–29, 1927, Lorentz, the
  camps, Einstein; the photograph's 2033 from the entry's note), `history.bohr-einstein-debate`,
  `materials.double_slit_electrons.parameters_bach2013` (about one electron per second detected, about
  two hours, 600 eV), `constants.h`, `m_e`, `e` (the 600 eV wavelength, 50.1 pm). Years and dates are
  parsed from the stored statements in the script, with asserts.
- **No registry values added.** The 0.10 nm width and the 0.050 nm packet wavelength are chosen and
  the text says so.
- **Registry numbers check** (`work/ch13/flags_registry.json`, 12 findings), read in full: none touches
  the keys above. N2 (Bach et al.: 1 Hz is the detection rate in the pattern; the 2.3e6 m spacing is the
  authors' estimate) is respected: the text says "detected at a rate of about one per second" and
  prints no spacing between electrons. N8 (floats drop printed zeros) does not arise here. Recorded in
  the script's docstring.

## Notation (for the chapter batch, `spec/notation.md` §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *P* | a probability, P(a ≤ x ≤ b) (steric factor *P* is Part II) | 14.2 | proposed (packet form) |
| *N* | normalization constant (counts of molecules are other parts) | 14.2 | proposed (packet form) |
| *σ* | width of the Gaussian wavefunction (cross-section *σ* is Chapters 1, 11, 12) | 14.2 | proposed (packet form) |
| *k*<sub>0</sub> | central wavenumber of a wave packet | 14.2 | proposed (packet form) |
| *b* | a fixed length in e^(−\|x\|/b), one sentence of the text and P14.2 only (van der Waals *b* is Part I) | 14.2 | proposed |
| *V*(*x*) | potential energy in the Schrödinger equation, as 14.1 writes it (not listed in §5; *V* is volume in Part I) | 14.2 | to confirm with 14.1 |

*u* in the solution of C14.2 is a dummy substitution variable. *λ* (wavelength), *Ψ*, *ψ*, *ψ*\*, *E*,
*ħ*, *h* are listed.

## Unsure, for the editor

- The sentence that the light analogy "suggests why the rule … takes the square of ψ" (intensity grows
  with the square of the amplitude) is hedged; Born's lecture supports the photon reading, not this
  gloss.
- A look back: "Not complete is not the same as wrong. His objection, in this form, left the predicted
  probabilities standing …" is my reading of "not yet complete", not a sourced statement. Cut it if it
  reads as history. The optional sentence on the photograph (not free to use until 2033) is included,
  neutrally.
- The chemist paragraph's last sentence (X-ray maps of electron density show the same kind of quantity,
  summed over all electrons) carries no number and no registry source.
- The "definite but unknown paths" paragraph argues only against paths unaffected by the other slit;
  it is worded so as not to rule out hidden-variable theories in general.
- The Quick example's counts (67 of 100, 6,871 of 10,000) come from a seeded random draw
  (`numpy.random.default_rng(14002)`); they change if the seed changes.
- Your turn answer 0.341 is half of the unrounded 0.6827; a student halving the printed 0.683 gets
  0.3415.

## Interactive (not built; no `\tryit`)

A Gaussian density with two draggable limits and a live readout of the probability between them
(static equivalent: Figure 14.1); and a "dot build-up" sampler that draws positions one at a time
(static equivalent: the Quick example).

## Builds and checks

- `build_figures.ps1`: both figures (PDF, SVG, CSV); rendered and inspected (labels clear of curves;
  −σ/+σ labels moved off the axis label after the first render; the packet's real part drawn as a thin
  solid line, because a dashed line on a 50 pm oscillation was unreadable).
- `build_print.ps1`: no undefined references;
  `PASS sandboxes\s142\book_print.pdf ua2`.
  The log's two overfull boxes are in the Chapter 19 and 20 stub openers, not in this section.
  Section on PDF pages 10–14, solutions on page 21.
- `tools/column_gaps.py` on pages 10–15 and 21–22: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems". An earlier build reported six
  MathParser warnings from `\bigl[ … \bigr]` split across `align*` rows in the solution of C14.3; the
  display was rewritten without brackets across rows.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch14\.S2|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  final build, 19 pages, 76 runs (320 px and 1000 px, details closed and open), **0 violations**;
  the only page wider than 320 px is Chx1.html (front matter). `axe.min.js` removed afterward.
- 320 px reflow: the first audit found Ch14.S2 (the display of N in the Worked example) and Chx4.Sx1
  (an inline formula in the solution of C14.3) wider than 320 px; both now set as `align*` lines, and
  neither page overflows. Chx1.html (front matter) overflows, as recorded in
  `work/short_sandbox_2026-11-14.md`.
- MathML: |ψ|² is an `msup` of a `|ψ(x)|` row, ψ\* reads as a superscript asterisk, integral limits
  are `msubsup`, and m^−1/2 is a unit with a fraction exponent.
- Text-mode "|" in the first alt texts became an em dash in the HTML long descriptions ("—ψ—²"); the
  alt texts and long descriptions now use words.
