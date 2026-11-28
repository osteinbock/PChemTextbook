# Editor log: Section 15.1 The particle in a box

Editor, 2026-11-14/15. Prompt: `work/prompts/editor_common_v4.md` plus the orchestrator's points to fix
at the root. Sandbox `sandboxes/s151`. Files edited: `src/ch15_01.tex`, `src/ch15_01_practice.tex`,
`src/ch15_01_solutions.tex`, `compute/ch15/ch15_01.py` (figures and `compute/out/ch15_01.tex`
regenerated). No registry entry added (helium's stored molar mass and `standards.T_conventional`
are existing keys).

## Root fixes (several checkers, one cause)

| Root | Flags | What changed |
| --- | --- | --- |
| 1/m scaling credited to de Broglie | sci S1, style S1 | "Only the first feature follows from the de Broglie relation" (shorter box, shorter wavelengths, larger momenta); the 1/m comes from E = p²/2m, the same momentum divided by a smaller mass |
| Momentum stated flat, then denied; "most likely near ±nh/2L" | sci S2, ped P4, style S7 | Energy derivation now one sentence (de Broglie magnitude nh/2L, E = p²/2m, squared and divided by 2m) and Eq. 15.1, no aligned chain; the momentum paragraph says once what is true: ⟨p⟩ = 0, ⟨p²⟩ = (nh/2L)² is what the de Broglie step fixes exactly, a measurement spreads, for n = 1 the most probable momentum is zero, and only at large n do the peaks approach ±nh/2L |
| Correspondence principle sentence; middle half = 0.500 for every even n; no practice item | sci S3, style S6, ped P2, P8 | Principle stated as agreement in the limit where classical mechanics works, plus "At small n the two disagree" (zero-point energy, hump of Fig. 15.2a); the middle-half numbers replaced by the share of any stretch a to b, (b − a)/L − [sin − sin]/2nπ, which departs from the classical share by at most 1/nπ: 0.32 for n = 1, 0.016 for n = 20 (asserted over a grid in the script); new P15.7 on correspondence |
| P15.7 repeated 14.4's H2 in a 1 nm pore | ped P9 (and sci S8, num N5, N7) | P15.7 replaced: a helium atom in a balloon (box exactly 30 cm, 298 K): E1, typical n from n²E1 = ½k_BT, relative gap, width of one hump against 380 nm. No H2 value, no 1.2 K and no k_B are printed any more |
| 14.4's electron in 1 nm | ped P1 | One sentence after the 4π² remark: the bound gives only about 0.37 k_BT for the Quick example's electron, against the box's 15 k_BT, "so the inequality alone cannot tell whether a confinement energy is small" (no mention of P14.4) |
| β-carotene 22 bonds against the stated end rule | sci S4, ped P11 | The dyes' rule applied: 21 bonds of the chain plus one beyond each end = 23 bond lengths, 3.21 nm, 1480 nm (near infrared), 3.3 times the measured 451.0 nm; P15.5 and its solution compare with the 23-bond box (0.55 of it, about 13 bond lengths) |
| Table 15.1 too wide | build B1 | Header "CH groups"; the log no longer has an overfull box from ch15_01 |

## Flag decisions

### Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | real error | see root fixes |
| S2 | accept | real error (n = 1 peaks at p = 0) | see root fixes |
| S3 | accept | misleading statement of the principle | see root fixes |
| S4 | accept | 22 against the stated rule's 23 | see root fixes |
| S5 | accept | contradicts two electrons per level | "as independent particles in the levels of Eq. 15.1" |
| S6 | accept | 1480 nm is near infrared | "in the near infrared"; the closing "deep in the infrared" sentence removed (style S14) |
| S7 | accept | n from ½k_BT is typical | "gives a typical quantum number"; closing sentence says "quantum numbers in the hundreds of millions" |
| S8 | accept | wording | resolved by replacing P15.7 (P9); no temperature window printed |
| S9 | accept | V = 0 free particle has E ≥ 0 | "any energy from zero upward"; "any positive energy" for the continuum |

### Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | printed results from printed inputs | E1 = 1.50 eV, then E2 = 4E1 = 6.00 eV, E3 = 13.5 eV, ΔE = 4.50 eV, λ = 276 nm, all from the printed 1.50; the 1.504 intermediate removed |
| N2 | accept | five figures from a four-figure input | P15.4 changed (P5); its box is 6 × 139.7 pm = 838.2 pm, four figures |
| N3 | accept | 0.52% is not within 0.5% | "only 0.52% above the measured 582.0 nm" (from the printed 585 nm) |
| N4 | accept | four-digit numbers ungrouped (OS) | 1836, as in 14.1 and 14.4 |
| N5 | accept | consistency | moot: P15.7 replaced (P9), no H2 value printed |
| N6 | accept | precision of a chosen size | "a box exactly 1 cm wide" |
| N7 | accept | consistency | moot: the only k_B print was in the replaced item; key removed |
| N8 | accept | no hand-typed values | T = 298 K from `standards.T_conventional` (298.15 K) rounded with sig() |

### Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | real error | see root fixes |
| S2 | accept | "hold standing waves" | Key idea: "The wavefunction of a particle confined to a length L must be a standing wave with …" |
| S3 | accept | inverted order | "The particle cannot be outside the box, so ψ = 0 there." |
| S4 | accept | vague opener | "Unlike the free particle, whose angular wavenumber can take any value, the particle in the box can have only k = nπ/L." |
| S5 | accept | straw man | "pinned in the same way, by the requirement that …" |
| S6 | accept | straw man, misleading | see root fixes |
| S7 | accept | said three times | see root fixes |
| S8 | accept | anthropomorphism | caption: "the particle is most likely found near the center of the box" |
| S9 | accept | "since" for evidence | three sentences rewritten (hump with figure in parentheses; "predicting 127 and 128 nm"; symmetry sentence, see S21) |
| S10 | accept | undefined term | methine defined; "trimethine, pentamethine and heptamethine cyanines"; dyes named as members of the cyanine family before the Worked example |
| S11 | accept | counts below ten | "seven atoms, five carbons and two nitrogens" (words from the script) |
| S12 | accept | as sci S5 | as sci S5 |
| S13 | accept | mismatched hedge | "probably" removed; the accepted reason stated flat |
| S14 | accept | restating close | last sentence removed; the paragraph ends on the cyanine's nearly equal bonds; "in the blue" moved to the measured maximum |
| S15 | accept | adverb placement | "they give a good description of …" |
| S16 | accept | hidden respectively | "a longer wavelength gives a lower energy" |
| S17 | accept | overuse | "accordingly" removed at the eigenfunction sentence (and at the derivation and the middle-half sentence, both rewritten) |
| S18 | accept | hard to parse | "They are h²/8mL² times the squares of the quantum numbers, 1, 4, 9, 16 and so on" |
| S19 | accept | "times smaller/closer" | "gaps only 1/1836 of the electron's"; "E1 is about 15 times k_BT"; β-carotene "3.3 times the measured maximum" |
| S20 | accept | units sentence | units as symbols; "since 1 J = 1 kg m² s⁻², these reduce to a joule" |
| S21 | accept | idea in the wrong paragraph | symmetry sentence moved into the |ψn|² paragraph |
| S22 | accept | said twice | "because n = 0 gives no wave at all, as the boundary conditions showed" |
| S23 | accept | unclear referent | "The argument shows …" |
| S24 | accept | 42-word sentence | split in two |
| S25 | accept | repeated number | closing sentence without the number |
| S26 | accept | US usage | "farther" |
| S27 | accept | idiom | "Applying the free-electron model unchanged"; solution "Applied unchanged" |
| S28 | accept | hard to parse | "Compared with the trimethine dye, this dye has two more atoms on its path and two more π electrons" |
| S29 | accept | overstatement | "reproduces the steady shift toward the red" |
| S30 | defer | notation proposal (plain italic d for the bond length) | none; for the chapter's notation batch (`work/ch15/notation_proposals_ch15.md`) and the editor-in-chief |
| S31 | accept | as build B2 | as build B2 |

### Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | contradiction with 14.4 left unexplained | see root fixes |
| P2 | accept | coincidence, not the classical limit | see root fixes |
| P3 | accept | 13.1 terms node and counts the ends | "Such a point is a node, as on the string of Section 13.1. Leaving out the two walls, where every ψn vanishes, ψn has n − 1 nodes."; \term removed |
| P4 | accept | say once what is true | see root fixes |
| P5 | accept | answer printed in Table 15.1 | P15.4 now asks for the trimethine dye with a box ending at the nitrogens (L = 6d): 257 nm, ultraviolet, against 458 nm in the table and 485.0 nm measured; the solution draws the lesson on the end allowance (λ ∝ L²). The Worked example's sentence on a shorter box cites it |
| P6 | accept | two expansions asserted | "because (n + 1)² − n² = 2n + 1"; "since the bracket, N²/4 + N + 1 − N²/4, equals N + 1" |
| P7 | accept | bond count missing | "The seven atoms of the trimethine path are joined by six bonds, and the two extra bond lengths make eight, as many as the π electrons. Each added CH=CH unit adds two bonds and two electrons, so for every dye of the series L = Nd" |
| P8 | accept | correspondence not practiced | new P15.7 (see root fixes) |
| P9 | accept | repeat of 14.4 | P15.7 replaced (see root fixes) |
| P10 | accept | slope condition of 14.2 unaddressed | one sentence: the slope may change abruptly at a wall, because the slope condition holds only where the potential energy is finite |
| P11 | accept | as sci S4 | as sci S4 |
| P12 | accept | three π electrons from two nitrogens unexplained | resonance structures: the C=N⁺ nitrogen gives one π electron, the neutral one its lone pair; the second structure exchanges the roles |
| P13 | accept | three skipped steps | "squaring nh/2L and dividing by 2m"; "since ħ = h/2π makes ħ²π² = h²/4"; "Taking the positive root, A = (2/L)^½" |
| P14 | accept | cited item does not show the claim | citation of P15.1 removed; the claim now carries the model's own number: a chain with one CH group would absorb near 331 nm |
| P15 | reject | P15.1, P15.4–P15.7 already carry chemical contexts; reading the nodes of ψ3 checks the n − 1 rule just stated, which P3 made more pointed | none |
| P16 | accept | technique not taught in Chapter 0 | C15.1(b) gives the rule: integrate by parts, ∫u dv = uv − ∫v du, with u = x |
| P17 | accept | re-teaches 13.1 | the "one hump, in two, in three" string sentence cut; the citation of 13.1 does the work |

### Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | real error | header "CH groups"; no overfull box from ch15_01 (the two left in the log are the Chapter 19 stub opener's) |
| B2 | accept | axis label | one shared label for both panels, "Probability density, |ψn|²L", subscript n in mathtext (Arial) |
| B3 | accept | palette pairing | panel (b) dashed; caption and long description say "dashed" |
| B4 | defer | LaTeXML parses every inline a/bc in the book this way; a build-wide question, not this section's | none; for the build maintainers and the editor-in-chief |
| B5 | accept | OS decision: four-digit numbers ungrouped | 1836 and 1480 nm ungrouped (1480 now goes through \SI); 1397 pm and 838.2 pm consistent |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 9 | 0 | 0 |
| Numbers | 8 | 0 | 0 |
| Style | 30 | 0 | 1 (S30) |
| Pedagogy | 16 | 1 (P15) | 0 |
| Build | 4 | 0 | 1 (B4) |

Deferred questions for the editor-in-chief: (1) S30, the bond length of the model as a plain italic
*d* (in the chapter's notation batch); (2) B4, LaTeXML's MathML for inline slash fractions such as
ħ²/8mL² (book-wide).

No heading renamed. Forward pointers: one (the oscillator of Section 15.3, delivered there).

## Checks after editing

- Compute script: 160 values; every `\val` key in the three files is defined (scratch check);
  `si_comma_check`: 0 hits.
- Figures rebuilt and inspected (Figure 15.2: shared y label, dashed n = 20 curve, no overlaps).
- Print: `PASS ...\sandboxes\s151\book_print.pdf ua2` (veraPDF, PDF/UA-2); no overfull box from
  ch15_01 (the two in the log come from the Chapter 19 stub opener); column gaps on the section's
  PDF pages 11–16: 0 over 10 percent.
- HTML: "Conversion complete: No obvious problems". axe (FILTER
  `/^(Ch15\.S1|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs, 0 violations;
  320 px overflow only on `Chx1.html` (front matter, known). `axe.min.js` removed; my tab closed.
- prose_stats: 3790 words, 174 sentences, median 22, 0 short paragraph openers, 1 colon
  (0.3 per 1,000), 0 short pairs.
