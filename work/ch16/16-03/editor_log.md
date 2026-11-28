# Editor log: Section 16.3 Motion on a sphere and the rigid rotor

Editor agent (claude-opus-5-5), 2026-11-15, brief `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Sandbox `sandboxes/s163`; files edited:
`src/ch16_03.tex`, `src/ch16_03_practice.tex`, `src/ch16_03_solutions.tex`,
`compute/ch16/ch16_03.py` (and its outputs). No registry entry was edited.

## Fixed at the root (orchestrator's list)

- **Spherical harmonics defined by a sharp L_z as well** (S1): the eigenfunctions of L̂² are
  eigenfunctions of Ĥ; "those that also have a sharp value of L_z are called the spherical
  harmonics". p_x and p_y are now "not spherical harmonics themselves", sums and differences of
  Y₁^±1 "with the same energy but without a sharp L_z". The false "Nothing in this section has
  mentioned an electron" is gone, and the repeat of the lead is cut to its new point (T6).
- **|Y₂^±1|² in three dimensions** (S2, P4, T5): split into two sentences; four lobes in the plane
  of Figure 16.2, "in three dimensions … two hollow cones of density around z, one above and one
  below the xy plane, not the four separate lobes of a cloverleaf"; m_l = ±2 in its own sentence.
- **CO in the In practice box** (P5): the rigid rotor "places the line 0.46% too high"; the lowest
  state samples a longer average bond "because a real well is softer on the stretched side
  (Section 15.3)", and "a longer bond gives a larger moment of inertia and a smaller step". Hedge
  ("The likely reason") kept.
- **Steps**: ∫sin θ dθ now shows the antiderivative and −cos π + cos 0 = 1 + 1 = 2, and the arc rule
  is cited to 16.1 (P1; the Math note stays at four sentences). r₁ is derived from the two
  conditions, and the I display gains the line with r₁ and r₂ substituted, followed by a sentence
  on the common factor and the cancellation (P2, T7). P16.2 gives the change of limits (P10). One
  sentence on why E = L²/2I holds on a sphere (P11). The gap algebra (l+1)(l+2) − l(l+1) = 2(l+1)
  is shown once (P3).
- **Repeats**: the reduced mass near the lighter atom's mass now cites Section 15.3; P16.5(a)
  asks for the algebra and the two mass ratios instead of the explanation (P6). The 2/J paragraph
  is one sentence citing 16.1 (P9; s163-cp keys removed). C16.3 and P16.4 no longer repeat each
  other: P16.4 is now **nitrogen**, ¹⁴N₂ (registry `species.N2.diatomic_constants_X_huber_herzberg`,
  r_e 109.7685 pm; `nuclides.N-14`), which also supplies the missing item that computes μ and I
  from a bond length and masses (P7, P8). Label renamed `prc-ch16-rot-colevels` →
  `prc-ch16-rot-nitrogen`. Answers: μ 7.00154 u, I 1.40087 × 10⁻⁴⁶ kg m², ħ²/2I 0.24775 meV,
  E₁–E₃ 0.4955, 1.487, 2.973 meV, J = 10 (J(J+1) > 103.7). The script asserts B from r_e
  against N2's B_e (never printed). C16.3 keeps CO and HCl.
- **Numbers**: printed sums are the exact sums of the printed masses, 35.976675 and 37.973725
  (helper `exact_sum`, asserted). k_BT at 298 K prints 25.7 meV. One sentence in Example 16.1 says
  that the masses, the bond length and ħ carry more figures than in 15.3 and 13.2 because I and
  the step are quoted to four. ħ prints 1.05457 × 10⁻³⁴ J s only inside the chains that need six
  figures (Example 16.1; ħ² 1.11212 × 10⁻⁶⁸ in P16.3 and P16.4) and 1.055 × 10⁻³⁴ J s in C16.3,
  where three-figure results allow it. h prints 6.626, N_A 6.022 and e 1.6022 (checker's set; every
  result asserted unchanged). The misconception's steps are multiples of the printed first step,
  2.63, 5.26 and 7.89 meV. μ is written in u, as in 15.3 ("1 u = 1.660539 × 10⁻²⁷ kg"), in
  Example 16.1, the Your turn, the In practice box and the solutions.
- **Style**: serial comma (lead, heading "The shapes behind s, p, and d", p_x sentence, Figure 16.1
  long description); 2l + 1 count, "turns as one mass" and the misconception's double "not" each
  said once; "taking out the common factor" replaced; "0.102 of k_BT" → "0.102 k_BT", "0.02 of k_BT"
  → "0.02 k_BT", "colder than a room" → "colder than room temperature"; connectives now therefore
  2, thus 1, hence 3, accordingly 3.
- **Build**: Figure 16.2's long description cut to 148 tokens (asserted 50–150), with m_l written
  "m sub l"; the stretched line at the l = 1 check reworded and split at the equals sign
  (underfull box gone).

## Registry finding N1 (for the orchestrator to apply at the merge)

`history.co-interstellar-1970`: set the locator to **"p. L43 (abstract and first two
paragraphs)"**, source the ADS scan https://articles.adsabs.harvard.edu/pdf/1970ApJ...161L..43W
(Bell Telephone Laboratories); drop the "title and bibliographic record only" caveat from the
note but keep "do not call it the first detection". The section says only "reported carbon
monoxide in the Orion Nebula from this line" (no "first"), now by surname (T18).

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Y_l^m_l are the eigenfunctions with sharp L_z too; p_x, p_y are wavefunctions of the same energy | definition sentence; p_x/p_y sentence |
| S2 | accept | 3D shape of \|Y₂^±1\|² is two hollow cones, not a cloverleaf | sentence split and 3D clause |
| S3 | accept | "smaller by a factor of 0.78" pointed the wrong way | "would multiply its moment of inertia by 0.78" |
| S4 | accept | J = 0 has no definite orientation | "no definite orientation" |
| S5 | accept | the 0.46% is against the laboratory frequency | lead: "the laboratory frequency of a line that radio telescopes receive …" |
| S6 | defer (not EIC) | outside 16.3: 16.2's pointer promises f shapes; for the 16.2 editor or chapter reader | none here |
| N1 | accept | printed sums must give the printed μ | exact sums 35.976675, 37.973725 |
| N2 | accept | k_BT prints 25.7 meV elsewhere | s163-kT-mev to 3 figures; P16.4 jj from it |
| N3 | accept | keep the figures the four-figure I needs | one sentence in Example 16.1; 19.4's CCCBDB 127.5 pm left to the Chapter 19 reader |
| N4 | accept | ħ as 1.055 where the chain allows; fewer digits elsewhere | ħ 6 figures in chains, 1.055 in C16.3; h 6.626, N_A 6.022, e 1.6022 |
| N5 | accept | printed steps contradicted the printed ratio | steps as multiples of the printed 2.63 meV |
| T1 | accept | serial comma | four places plus Figure 16.1 long description |
| T2 | accept | "holds" is odd for an operator | "contains" |
| T3 | accept | 2l + 1 said twice | general count removed from the second sentence |
| T4 | accept | short setup sentence | "The reason is that …" |
| T5 | accept | hidden "respectively" | split (with S2) |
| T6 | accept | false statement and repeat | sentence deleted; central-field point kept |
| T7 | accept | dangling participle | rewritten with P2 |
| T8 | accept | said twice | merged into one sentence with "hence" |
| T9 | accept | double negation | "Accordingly, the steps of the rotor grow …" |
| T10 | accept | same as S3 | as S3 |
| T11 | accept | decimals with "of" read oddly | products with k_BT; the third instance went with P9 |
| T12 | accept | odd phrase | "colder than room temperature" |
| T13 | accept | connective balance | therefore 2, thus 1, hence 3, accordingly 3 |
| T14 | accept | mechanical clause | names r and the two angles |
| T15 | accept | "area element" used before it was named | named in the Math note |
| T16 | accept | long insertion between subject and verb in the first sentence | split into two sentences |
| T17 | accept | anthropomorphism | "The density is the same for either sign" |
| T18 | accept | the book names people by surname | "Wilson, Jefferts, and Penzias" |
| T19 | accept | clumsy passive | "The model treats rotation apart from …" |
| P1 | accept | ∫sin θ dθ steps missing | antiderivative and 1 + 1; arc rule cited |
| P2 | accept | derivation skipped two steps | r₁ derived; substitution line added |
| P3 | accept | gap algebra unstated | shown once at E_{l+1} − E_l; 2/J sentence names the division |
| P4 | accept | same as S2 | as S2 |
| P5 | accept | direction, mechanism and reason missing | three clauses, citing 15.3 |
| P6 | accept | re-taught 15.3 | cited 15.3; P16.5(a) and its solution changed |
| P7 | accept | no item computes I from r_e and masses | P16.4 rewritten for N₂ |
| P8 | accept | C16.3 repeated P16.4(b) for CO | P16.4 now N₂ |
| P9 | accept | repeated 16.1's argument | one sentence citing 16.1 |
| P10 | accept | change of limits missing | added to P16.2 |
| P11 | accept | E = L²/2I on a sphere needed a clause | one sentence (v ⊥ r, L = mrv) |
| P12 | accept | 15.3 writes μ in u | u throughout |
| B1 | accept | 202 words and "ml" | cut to 148 tokens, "m sub l" (CSV headers keep m_l) |
| B2 | accept | stretched line | split at the equals sign and reworded |

Counts: science 5 accepted, 0 rejected, 1 deferred (S6, outside the section, not a question for
the editor-in-chief); numbers 5/0/0; style 19/0/0; pedagogy 12/0/0; build 2/0/0.

## Builds and checks (final state)

Compute script reruns with every assert passing; si_comma_check 0 hits; build_figures OK;
build_print: `PASS ...\sandboxes\s163\book_print.pdf ua2`, no undefined references, no overfull or
underfull box in the section text (the overfull boxes are in the Chapter 19 opener stub);
column_gaps pp. 12–16 and 21–22: 0 columns; build_html: "Conversion complete: No obvious
problems"; axe (own browser-pane tab, FILTER of the brief): 19 pages, 76 runs, 0 violations,
320 px overflow only Chx1.html (known); axe.min.js removed, tab closed. prose_stats: 2,970 words
(target 3,200, band 2,560–3,840), median 21, 1 short opener, 1.3 colons per 1,000 words.

No heading renamed (the four headings state the physics; the style checker found no commercial
match). Forward pointers: one (Section 17.2). Not changed, not flagged: the P16.1 solution's first
print line is underfull (an unbreakable inline integral).
