# Writer note: Section 14.4 Uncertainty, the postulates and Dirac notation

Writer agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch14/14-04/packet.md`, sandbox `sandboxes/s144`.

## Storyline (written before drafting)

- **Question:** Why can the position and the momentum of a particle not both be sharp, and what,
  collected in one place, are the rules of quantum mechanics?
- **Answer:** The operators of position and momentum do not commute, [x̂, p̂] = iħ, so no state
  has Δx Δp < ħ/2. An electron held within the size of an atom has a speed spread of at least
  about 10⁶ m s⁻¹, a baseball's is immeasurably small. The rules fit in a five-row table, and
  Dirac notation writes the same integrals as overlaps of vectors in Hilbert space.
- **Entry:** a striking number. An electron held within a Bohr radius has a speed that cannot be
  pinned down more closely than about a million meters per second; the lead says that this follows
  from the order in which two operators act, and that the section then collects the chapter's rules.
- **Steps, one subsection each:**
  1. When the order of two operations matters: the commutator, [x̂, p̂] = iħ (Math note 1),
     commuting operators and sharp values together.
  2. Why position and momentum cannot both be sharp: the spread ΔA, the Heisenberg relation and
     its general form, the Gaussian at the bound (Figure 1), plane waves and short packets.
  3. From atoms to baseballs: the Worked example (electron within a Bohr radius), the baseball,
     the misconception (not clumsy instruments).
  4. The rules on one page: the postulates in Table 1; the rules at work on one case; uncertainty
     is a consequence.
  5. Wavefunctions as vectors: Math note 2, Hilbert space, bra, ket and bracket, ⟨A⟩ = Σ|cₙ|²aₙ
     in one line; the book keeps writing integrals.

The packet's storyline was kept; the only change is a fifth subsection ("From atoms to baseballs")
split off from step 2 so that each subsection is one step.

## Files

- `sandboxes/s144/src/ch14_04.tex` (section), `ch14_04_practice.tex` (P14.1–P14.6, C14.1–C14.3),
  `ch14_04_solutions.tex` (all nine).
- `sandboxes/s144/compute/ch14/ch14_04.py` → `compute/out/ch14_04.tex` (all `s144-` keys) and
  `figures/ch14_04_packets.{pdf,svg,csv}`.
- No TikZ figure, no third-party image, no registry value added.

## Length

`tools/prose_stats.py`: 2,830 words (each inline math expression counted as one word), median
sentence 21 words, 1 colon (0.4 per 1,000), no short paragraph openers apart from tool artifacts
(the Worked example's display line, the table caption and rows). A plain token count of the source
gives about 2,980. Target 3,200 (range 2,560–3,840): about 10 percent below the target. The scope
of the outline row is covered in full; I did not draw the optional Figure 2 (a state vector with
two components), because a drawing can show only real components and the words and C14.2 carry
the picture, and I did not pad. The median sentence (21) is above 18; the longest sentences were
split, and most of the remaining length comes from sentences that carry an inline equation.

Share of the section's words before the main result (Eq. 14.4, the Heisenberg relation): 28%.

## First sentences of the paragraphs, in order

1. An electron held within the size of an atom, which we take to be the Bohr radius of 52.9 pm, has a speed that cannot be pinned down more closely than 1.09 × 10⁶ m s⁻¹, whatever we do to it.
2. Two operations performed one after the other do not always give the same result in both orders.
3. A commutator is itself an operator, and like any operator it is known once we know what it does to an arbitrary function.
4. (Math note) To evaluate [x̂, p̂], we let both products act on an arbitrary function f(x).
5. The commutator of position and momentum is accordingly [x̂, p̂] = iħ.
6. Whether two operators commute decides whether the two observables can have sharp values at the same time.
7. To say how far from sharp the two must be, we need a measure of how widely the outcomes of a measurement scatter.
8. The spreads describe not a single measurement but many, made on identical copies of a system.
9. For position and momentum, the spreads obey the Heisenberg uncertainty principle, Δx Δp ≥ ħ/2.
10. The shared Gaussian wavefunction of Sections 14.2 and 14.3 sits exactly at the bound.
11. The momentum curves of Figure 14.1 have a simple origin.
12. The two limits of the bound, a perfectly sharp momentum and a perfectly sharp position, are both idealizations.
13. The principle constrains momentum, but its consequences are easiest to judge as speeds.
14. (Example 14.1) How fast must an electron in an atom be moving?
15. The answer to the question in the title is less literal than it sounds.
16. For a baseball, with a mass some 10²⁹ times that of an electron, the same bound gives a number too small to observe.
17. (Misconception) One might suppose that the uncertainty principle reflects clumsy instruments …
18. The first three sections of this chapter introduced the rules of quantum mechanics one at a time, each where it was first needed, and Table 14.1 collects them.
19. The rules work together even in the simplest case, a measurement of momentum on a free particle.
20. The uncertainty principle is not among the rules of Table 14.1, although it is as much a part of quantum mechanics as any of them.
21. Many books and research papers write the integrals of this chapter in a compact shorthand, Dirac notation, which rests on a picture of wavefunctions as vectors.
22. (Math note) A vector 𝒂 is a list of components a₁, a₂, and a₃ along perpendicular axes …
23. In this picture the acceptable wavefunctions of a system form a space of vectors, its Hilbert space …
24. Dirac notation writes the wavefunction ψ as a ket, |ψ⟩, and its complex-conjugate partner as a bra, ⟨ψ|.
25. An operator stands between the two halves of a bracket, and it acts on the ket to its right.
26. The shorthand pays off in derivations, where it keeps track of which function is conjugated.

## Registry and the numbers check

- Keys read: constants h (ħ = h/2π), m_e, m_p, a_0, e, c, k_B, N_A; materials.baseball
  (mass range of the rule) with standards.ounce_avoirdupois; species.H2.molar_mass;
  history.heisenberg-uncertainty-1927 (year, prize year and award year parsed from its statement).
  No value added.
- `work/ch13/flags_registry.json` (N1–N12) read in full: no finding touches a key this section
  uses. N1/N3/N4/N8 (line wavelengths, FIRAS), N5/N6 (Millikan), N9 (Betelgeuse), N10–N12 (sources)
  concern data I do not read; N2 (Bach et al.) and N7 (Wien symbols) concern Sections 13.2 and 13.4.
  Recorded in the docstring of the compute script.
- Baseball mass: the middle of the rule's range, 5⅛ oz = 0.145 kg (3 s.f.), as the registry entry's
  derive field and Section 13.4's packet suggest; the text prints the range (141.7–148.8 g) and
  says that 0.145 kg is taken. I did not read Section 13.4's work folder (rule), so the match with
  13.4's mass choice is assumed from the packet, not checked.
- Chosen values, each said so in the text: Δx = a₀ (the size of an atom); the baseball's position
  to 1 µm; Gaussian widths 0.1 and 0.2 nm; 1 nm for the hydrogen molecule and the electron
  (practice items); 298 K; 5 fm for the nucleus (challenge); the coefficients 3 and 4 of the
  two-wave state (P14.6, the packet's example; 14.3's own coefficients may differ).
- Printed results follow from printed inputs: intermediate values carry one figure more (ħ printed
  as 1.0546 × 10⁻³⁴ J s, Δp as 9.964 × 10⁻²⁵ kg m s⁻¹, 5.450 × 10⁻¹⁹ J), so each printed result
  equals the exact one at its printed precision (asserted in the script). The Your turn uses the
  example's printed Δp.

## Notation (for the chapter reader's batch, `spec/notation.md` §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| [Â, B̂] = ÂB̂ − B̂Â | commutator | 14.4 | proposed |
| ΔA = (⟨A²⟩ − ⟨A⟩²)^½ | spread (standard deviation) of an observable; Δ here is not a change (said once in the text) | 14.4 | proposed |
| \|ψ⟩, ⟨φ\|, ⟨φ\|ψ⟩, ⟨ψ\|Â\|ψ⟩ | ket, bra, bracket (= ∫φ*ψ dx), expectation value; only in 14.4 | 14.4 | proposed |
| *ϕ* (`\phi`, the straight form) | a second wavefunction in a bracket; `\varphi` stays the fugacity coefficient of Part I | 14.4 | proposed |
| 𝒂, 𝒃 (bold italic) with components a₁, a₂, a₃ | vectors in Math note 2 and C14.2 only; 𝒔 for the combined vector in the C14.2 solution | 14.4 | proposed |
| Δv, m | spread of speed; mass of the baseball (and of a general particle) | 14.4 | proposed |

Used as 14.3 writes them (per the packet): Â, B̂, x̂, p̂, ψₙ, cₙ, aₙ, Pₙ, ⟨A⟩; σ for the width of
the shared Gaussian (14.2). No speed-of-light symbol c appears (the speed of light is in words, with
its value). aₙ (eigenvalues, Table 14.1 and the last paragraph) and a₀ (Bohr radius, Worked
example) are in different places; a₁…a₃ appear only in Math note 2.

**Bold vectors.** `\boldsymbol` gave a non-bold substitute in print (TeX Gyre Termes Math has no
bold version: "Font shape TU/texgyretermes-math.otf(1)/b/n undefined"), and `\symbfit` is unknown
to LaTeXML. I wrote the Unicode bold italic letters 𝒂 (U+1D482), 𝒃, 𝒔 directly in math mode; both
editions show them (print: no font warning, PDF/UA-2 passes). A `\vect{}` macro in the style files
would be cleaner if later chapters need vectors; asking here.

**Dirac brackets.** Written with `\langle`, `\vert`, `\rangle`. LaTeXML gives a flat
`<mo>⟨</mo> … <mo>|</mo> … <mo>⟩</mo>` row for `|` and `\vert` (no absolute-value fence around Â
in ⟨ψ|Â|ψ⟩); `\mid` gives U+2223 with fence="true", which screen readers may read as "divides".
I chose `\vert`. A `\braket` macro is not needed for one section. The real absolute value in the
general relation (Eq. 14.5) uses `\left\lvert … \right\rvert`.

## Builds and checks (2026-11-14, final sources)

- Print: `build_print.ps1`, no undefined references, no font warning from this section;
  veraPDF `PASS ...\sandboxes\s144\book_print.pdf ua2`. The two overfull boxes in the log are in
  the Chapter 19 and 20 opener stubs, not here. Section 14.4 is on printed pages 4–8 (PDF pages
  10–14), solutions on page 15; `tools/column_gaps.py --pages 10-14`: 0 columns over 10 percent.
  The postulates table is a `table*` at the top of page 7.
- HTML: `build_html.ps1`, "Conversion complete: No obvious problems". An earlier build warned on
  two solution lines (parentheses split across inline math pieces, and an XMRef in C14.3's
  solution); both rewritten, warnings gone.
- axe (`audit_all.js`, FILTER `/^(Ch14\.S4|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**; at 320 px only `Chx1.html` (front matter, known) is wider
  than the screen. The first run had found Ch14.S4 (3 px, the Worked example's energy fraction) and
  the solutions page (long inline math in C14.1 and C14.2) too wide; fixed by splitting the
  pieces at relation signs and setting the fraction with units outside. The postulates table
  scrolls inside its own container at 320 px; the page body does not.
- MathML checked: ⟨φ|ψ⟩ and ⟨ψ|Â|ψ⟩ come out as flat rows of `<mo>` (no absolute-value grouping);
  the absolute value in Eq. 14.5 is a fenced `|…|` group; [x̂, p̂] is a bracketed row.
- Figure 14.1 rendered and inspected (PDF): labels clear of the curves, panel tags (a) and (b),
  garnet solid and blue dashed with direct labels; CSV written.

## Things to check / unsure

- **Interactive** (not built, per the prompt): a slider for the Gaussian width σ, showing the
  position and momentum densities trading off with the product of the spreads fixed at ħ/2.
  Figure 14.1 is its static equivalent.
- **Figure 14.1**, panel (b): the momentum densities are the Gaussians of spread ħ/2σ; the script
  checks them against a numerical Fourier decomposition (and checks Δx = σ and Δp = ħ/2σ by
  numerical integration). The caption says "agree with a numerical decomposition of each packet
  into plane waves".
- **Two results stated without proof**, as the packet allows: commuting operators share a full set
  of eigenfunctions, and the general relation (Eq. 14.5, no name attached). The one-line argument
  that x̂ and p̂ share no eigenfunction at all is given (if f were an eigenfunction of both, the
  commutator acting on f would vanish, but it is iħf).
- **Worked example energy**: I phrase it as a lower bound on the mean kinetic energy,
  ⟨p²⟩/2mₑ ≥ (Δp)²/2mₑ, which follows from Eq. 14.3 (⟨p²⟩ = (Δp)² + ⟨p⟩²), so the bound is exact for
  motion along x, not only an estimate. 3.40 eV (328 kJ mol⁻¹) is compared in a clause with the
  covalent bond energies of Figure 0.1; hedged ("suggests").
- **Postulates table**: `table*` with p-columns, as in Table 11.x of Section 11.3; it floats to the
  top of the page after the section's start in print. Rule 3 combines the eigenvalue rule and the
  Born rule; the Section column cites 14.1–14.3 by label (placeholders print the right numbers).
- **Section 14.3's two-wave state**: the paragraph "The rules work together …" cites 14.3's
  superposition of e^{±ikx} by label only and refers to P14.6 for the numbers.
- **History**: one sentence (Heisenberg 1927; Nobel Prize for 1932, awarded 1933, "for the
  creation of quantum mechanics", paraphrased as "honored the creation of quantum mechanics").
  Einstein's failed attempts are cited to 14.2's A look back in one clause.
- No forward pointer with a section number; the Postulates paragraph names what later chapters do
  ("particles in boxes, molecules that vibrate and rotate, and atoms") in one clause.
