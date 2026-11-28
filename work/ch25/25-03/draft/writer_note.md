# Writer note, Section 25.3 Translation and rotation

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s253`. Files: `src/ch25_03.tex`,
`src/ch25_03_practice.tex`, `src/ch25_03_solutions.tex`, `compute/ch25/ch25_03.py` (writes
`compute/out/ch25_03.tex`, `figures/ch25_03_qr.{pdf,svg,csv}`, `figures/ch25_03_para.{pdf,svg,csv}`),
`registry/images.json` (`used_in` of the sphere photo), `audit_s253.js`, `overflow_s253.js` (a 320 px
diagnostic that lists elements wider than the viewport; may be deleted).

## Storyline (written before drafting)

- **Question.** How many translational and rotational states can a molecule reach, why are there so
  few for a cold, light atom, and which rotational states does a molecule with identical nuclei
  actually have?
- **Answer.** The levels lie so close that the sums become integrals: *q*<sub>T</sub> = *V*/*Λ*³,
  millions of states per molecule in room air but only about eight for helium at its boiling point,
  and *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub>, where *σ* counts the rotations of the point group and,
  for hydrogen, stands for two separate sets of levels that nuclear spin keeps apart and that convert
  only slowly.
- **Entry (result first).** One liter of room air: about 10²⁹ translational states for one nitrogen
  molecule, some 8 million per molecule; helium in the vapor over its boiling liquid, about 7.5.
  The Trouton link follows at once; the second lead paragraph says the section goes on to rotation,
  symmetry and nuclear spin.
- **Steps (one subsection each).**
  1. A product of four factors: independent energies multiply Boltzmann factors.
  2. Translation and the thermal wavelength: box levels, a sum turned integral (Math note), the
     Gaussian (Math note), *q*<sub>T</sub> = *V*/*Λ*³ and its meaning.
  3. How many states per molecule: *k*<sub>B</sub>*T*/*pΛ*³; helium (Quick example), hydrogen,
     nitrogen at its boiling point, Trouton.
  4. Rotation: *Θ*<sub>R</sub>, the sum and its integral, Figure 1, the count reading, fractions.
  5. Symmetry numbers: half the levels, *σ* from the point group, nonlinear *q*<sub>R</sub>, Table 1,
     the misconception, then the Worked example (N<sub>2</sub> in room air, both counts, spread over levels).
  6. Two kinds of hydrogen: spin weights, the equilibrium para fraction (Figure 2), slow conversion,
     the In practice (storing liquid hydrogen) with the photograph.

## Length

Running prose by `tools/prose_stats.py`: **2892 words** (displays, captions and the table excluded);
captions, table note and box titles add about 230, so about **3100 words** against the target 3,200
(range 2,560–3,840). Below the target by about 100 words because the packet's scope is covered and the
three figures plus a table already fill the 4 pages: the section runs 3.6 printed pages of the sandbox
(pages 13–16) plus the photograph, which floats to the top of page 17 past the 25.4 placeholder heading
(in the full chapter it will land wherever 25.4's text lets it; it may need `[!b]` or a move ahead of
the In practice box if it drifts further). Median sentence 19 words; 1 short paragraph opener ("Both
counts are sums over energy levels."); 0.3 colons per 1,000 words; "hence" 0 in the text, one "Hence"
removed; no "very", "notice", "really"; no paragraph over six sentences; no sentence opens with a
cross-reference. Words before the main result (*q*<sub>T</sub> = *V*/*Λ*³, Eq. 25.3 in the sandbox):
about 760 of 2892, **26%**.

## First sentences of the paragraphs, in order

1. A nitrogen molecule in one liter of room air can reach about 1×10²⁹ translational states, … or some 8×10⁶ for every nitrogen molecule in the liter.
2. Both counts are sums over energy levels.
3. When a molecule's energy is a sum of independent parts, its partition function is the product of one factor per part.
4. For two parts with states *i* and *j*, the sum over every pair, each pair counted once, is [display] just as the multiplication rule of Section 4.1 counts independent choices.
5. A molecule in a container moves as the particle in a box of Section 15.1.
6. The terms of this sum fall off slowly for any molecule in a container of ordinary size.
7. (Math note) When the terms of a sum change little from one *n* to the next, the sum is nearly an area.
8. (Math note) Replacing the sum by an integral from 0 to ∞ leaves half the area under a Gaussian.
9. With *a* = *h*²/8*mL*²*k*<sub>B</sub>*T*, the factor is … (2π*mk*<sub>B</sub>*T*)<sup>1/2</sup>*L*/*h*. [→ *Λ*, *q*<sub>T</sub>]
10. The thermal wavelength is roughly the de Broglie wavelength of a molecule moving at a typical thermal speed.
11. Heavier molecules and higher temperatures make *Λ* shorter, in proportion to (*mT*)<sup>−1/2</sup>.
12. A gas holds many molecules, and what matters for each of them is how many translational states it has to itself.
13. (Quick example) Helium, which boils at 4.22 K at 1 atm, has atoms of mass …
14. Hydrogen at its boiling point, 20.37 K, does not fare much better.
15. These counts keep the promise of Section 4.2, which left the light molecules boiling at a few kelvin as a special case.
16. A linear molecule turning end over end has the levels of the rigid rotor of Section 16.3 …
17. When *T* is many times *Θ*<sub>R</sub>, the terms again change little from one *J* to the next, and the sum becomes an integral.
18. Read as a count, *T*/*Θ*<sub>R</sub> is roughly the number of rotational states that lie below *k*<sub>B</sub>*T*.
19. The fraction of molecules in each level follows from the populations of Section 22.2.
20. For a molecule with two identical nuclei, such as N<sub>2</sub>, Eq. 25.4 counts twice as many states as exist.
21. The same halving, generalized, is counted by the symmetry number *σ* …
22. For a linear molecule, turns about the molecular axis do not count, because they move no atom.
23. Mirror planes and improper rotations do not count, because no turning of a molecule can produce a reflection.
24. A nonlinear molecule turns about three axes, with a rotational constant for each.
25. (Misconception) A common reading of the symmetry number is that it only corrects the count …
26. With *σ* and both partition functions in hand, we can count the states of the most common molecule in the air.
27. (Worked example: question, Method, Answer) … Rotation offers far fewer states than translation for two reasons. These 51.8 rotational states are spread over many levels …
28. Hydrogen shows best what the symmetry number stands for, because its nuclei are protons.
29. Hydrogen in even levels is para-hydrogen, … and hydrogen in odd levels is ortho-hydrogen.
30. Ortho- and para-hydrogen behave as two gases rather than one, because turning one into the other requires a nuclear spin to change.
31. (In practice) Liquid hydrogen made from room-temperature gas keeps the high-temperature mixture of Figure 2, with an ortho-hydrogen mole fraction of 0.749.

## Figures, table, boxes (sandbox numbers; the chapter build renumbers)

- Figure 25.1 `fig-ch25-trr-qr` (matplotlib, computed): *q*<sub>R</sub> as the sum and as *T*/*Θ*<sub>R</sub>
  against *T*/*Θ*<sub>R</sub> from 0 to 10, heteronuclear rigid rotor; CSV. Plotted against the reduced
  temperature as the packet asks (changed from the section structure's "*q*<sub>R</sub> of N<sub>2</sub>
  against temperature"); the caption places N<sub>2</sub> (104) and HCl (20) at 298 K.
- Figure 25.2 `fig-ch25-trr-para` (matplotlib, computed): equilibrium para percentage, 8–400 K, rigid
  rotor with *B̃*<sub>0</sub> (hydrogen exception, below); dashed 25% limit; boiling points of H<sub>2</sub> and N<sub>2</sub> dotted; the 20
  Woolley–Scott–Brickwedde Table 12 values (≤ 400 K) as open circles, labeled "tabulated values computed
  from the measured levels" (they are computed, not measured); largest gap 0.10 percentage points. CSV with both columns.
- **Figure 25.3 `fig-ch25-trr-sphere`**: the photograph `lh2_sphere_artemis2_lc39b_2026.jpg` via
  `\figphoto`, after the In practice box; alt text and long description name the sphere, its painted
  label, the Artemis II rocket on its pad, the towers and the setting. `registry/images.json` in SB:
  `used_in` set to "Section 25.3, figure fig-ch25-trr-sphere (Figure 25.3 in the short-book sandbox
  s253; final number set by the chapter build)"; the orchestrator should set the final number.
  **Capacity left out of the caption**: the only statement of it (1.4 million gallons, 83 ft) is in the
  images.json `title` text, not a sourced value, and it is in US units; a `materials` entry with a
  source (NASA caption) and liters would allow it.
- Table 25.1 `tab-ch25-trr-rot`: H<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, CO, HCl, NH<sub>3</sub>, CH<sub>4</sub>; point
  group, *Θ*<sub>R</sub>, *σ*, *q*<sub>R</sub>(298 K); "none" for *Θ*<sub>R</sub> of the nonlinear molecules with a
  table note; H<sub>2</sub> note: exact spin-weighted sum 1.92, 10% above *T*/2*Θ*<sub>R</sub>. Water moved to a
  Practice item (it has no Table 22.2 entry, and a seventh row was enough).
- Boxes: Quick example (helium), Common misconception (packet wording, "simply" dropped; opener "A
  common reading of …"), Worked example `ex-ch25-trr-nitrogen` (with HCl Your turn), In practice
  "Storing liquid hydrogen". Two Math notes (sum → integral; Gaussian). No two boxes adjacent; the
  misconception is far from the Quick example.
- Numbered equations: `eq-ch25-trr-product`, `-lambda`, `-qt`, `-qrsum`, `-thetar`, `-qr`, and
  `-qrnl` (nonlinear rotor; numbered because the table note and P25.5 cite it).
- Forward pointers: none to other sections (the entropy numbers are left to 26.2 without a pointer).

## Numbers and the registry

- No registry values added. Keys used: constants h, k_B, c, N_A, m_u, m_e, a_0; standards p_standard,
  atm, T_celsius_zero; He, H2, N2, Ar molar masses; He, H2, N2 saturation_enthalpies; Huber–Herzberg
  constants of N2, O2, CO, HCl, H2, D2; NH3 `rotational_constants_jpl` (not the misprinted CCCBDB A = B);
  CH4 and H2O `rotational_constants_cccbdb`; nuclides H-1, Cl-35, O-16 masses; H-1, H-2, N-14 spins;
  `materials.dry_air` (x(N<sub>2</sub>) = 0.781); H2 `ortho_para_equilibrium_wsb1948` and
  `ortho_para_conversion_liquid_wsb1948` (k1 = 0.0114 h⁻¹, "paramagnetic substances increase the rate");
  lysozyme molar mass, *E. coli* length, body temperature (P25.1).
- Asserted equal to earlier chapters: boiling points 4.22, 20.37, 77.35 K and Δ<sub>vap</sub>*H*(H<sub>2</sub>) =
  0.905 kJ mol⁻¹ (Section 4.2's printed values); NH<sub>3</sub> *B̃*, *C̃* and CH<sub>4</sub> *B̃* agree with 22.2's
  printed values (not reprinted).
- Chapter convention: *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub>, rigid rotor, said in a clause with the
  *B̃*<sub>0</sub> of Table 22.2. **O<sub>2</sub>**: the registry stores only B_bracketed, which is *B̃*<sub>0</sub> (registry
  note); the script uses *B̃*<sub>e</sub> = *B̃*<sub>0</sub> + *α*<sub>e</sub>/2 = 1.4456 cm⁻¹ and checks it against
  *r*<sub>e</sub> with the ¹⁶O mass.
- **Hydrogen uses B̃<sub>0</sub>** (orchestrator, 2026-11-15, matching 25.4): all H<sub>2</sub> levels (Θ<sub>R</sub> = 85.4 K,
  Table 25.1, Figure 25.2, the In practice, P25.6) use B̃<sub>0</sub> = B̃<sub>e</sub> − α<sub>e</sub>/2 = 59.32 cm⁻¹, said in one clause
  in the rotation subsection and in the table and Figure 25.2 captions; every other molecule, D<sub>2</sub> included
  (C25.2), keeps B̃<sub>e</sub>. With B̃<sub>0</sub> the curve meets Woolley's Table 12 within 0.10 percentage points.
- **In practice heat**: rigid rotor with B̃<sub>0</sub>, E(J=1) − E(J=0) = 1.419 kJ mol⁻¹ (the registry notes' 1417.0 J mol⁻¹
  adds D̃). Heat of complete conversion 0.749 × 1.419 = 1.06 kJ mol⁻¹, 20% more than
  Δ<sub>vap</sub>*H* = 0.905 kJ mol⁻¹. Uncatalyzed rate in the liquid k1·x₀² = 0.64% of molecules per hour at
  first, boiling off 1.0% of the liquid per hour (computed from Woolley's k1; Woolley gives the rate, not
  a boil-off figure, as the registry note says).
- Registry numbers check (`work/ch25/flags_registry.json`, final): findings N1–N10 concern other
  sections (history statements, 26.1–27.2, 25.4's isobars); none affects a number here.
- Printed chains follow from printed inputs (Λ from the printed denominator, *q*<sub>T</sub>/*N* from the
  printed *Λ*³ and *N*, the Quick example from printed *m*, *T*, *h*, *k*<sub>B</sub>); asserts compare each chain
  with the unrounded result. Constants at four figures (h, k_B, N_A, hc/k_B = 1.439 cm K).
- `si_comma_check`: 0 siunitx hits; lysozyme's 14,331.2 g mol⁻¹ appears in plain math only.

## Unsure, or for the editors

1. **"Hydrogen for storage is accordingly converted to para-hydrogen over a catalyst while it is
   liquefied"**: standard practice, but the registry holds no source for the industrial step (the
   registry agent found none open). The only sourced statement is Woolley's "paramagnetic substances
   increase the rate of conversion", which the text uses for "paramagnetic substances speed the
   conversion". An editor may want a source for the liquefaction practice or a softer wording ("must
   be converted").
2. N<sub>2</sub> populations use 22.4's 2:1 spin weights written as 2/3 and 1/3 of the share
   (2*J*+1)e<sup>…</sup>/*q*<sub>R</sub>, averaging to 1/*σ*; this makes the "spread over many levels" numbers
   correct for a homonuclear molecule (most populated *J* = 6 at 11%; *J* = 0–15 hold 90%). Without the
   weights the peak would be at *J* = 7 with 8%.
3. The Trouton paragraph splits the helium–nitrogen factor of states per molecule at the boiling points
   into a volume part (18, what 4.2's correction removed) and a *Λ*³ part (about 1500), and says the
   latter "probably accounts for much of the remaining shortfall"; no entropy numbers (26.2's).
4. Matplotlib labels: the packet asks for Unicode subscripts, but Arial has no U+2082 (matplotlib warned
   "Glyph 8322 missing"), so the axis labels use mathtext with the Arial fontset for *q*<sub>R</sub>,
   *Θ*<sub>R</sub> and *T* (as 22.2's figure does for cm⁻¹); the boiling-point labels are words.
5. "Spin one half" and the counts "one antisymmetric", "three symmetric" are written in words, as 18.3
   does; the spin weights 1 and 3, *σ* values, Θ_R, and the methane counts reach the text through `\val`.
6. Chapter opener: the Worked example refers back to it in a clause ("the spread that the chapter opener
   describes"); the stub has no text yet, so the chapter editor should keep the opener's "spread over
   many rotational levels".

## Notation (propose for `spec/notation.md` §7, format of §9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *Λ* | thermal wavelength *h*/(2π*mk*<sub>B</sub>*T*)<sup>1/2</sup> (upright capital Greek, `\Lambda`) | 25.3 | approved for Part V (outline decision 8); used |
| *σ* | symmetry number | 25.3 | approved for Part V; used (mirror planes named in words only) |
| *q*<sub>T</sub>, *q*<sub>R</sub> | translational and rotational partition functions | 25.3 | used |
| *Θ*<sub>R</sub> | characteristic rotational temperature *hcB̃*/*k*<sub>B</sub> (already in §7) | 25.3 | used |
| *Ã*, *B̃*, *C̃* | rotational constants about the three principal axes, cm⁻¹ | 25.3 | proposed (*Ã* new) |
| *q*<sub>para</sub>, *q*<sub>ortho</sub>, *x*<sub>para</sub>, *x*<sub>ortho</sub> | sums over even and odd *J* with spin weights; mole fractions of para- and ortho-hydrogen | 25.3 | proposed |
| *N*<sub>*J*</sub> | number of molecules in rotational level *J* (as 22.2) | 25.3 | used |
| *n*<sub>*x*</sub>-style box quantum number *n*, box side *L* | as 15.1 | 25.3 | used |
| *I* | nuclear spin quantum number (24.1), only in C25.2 | 25.3 | used; the moment of inertia is never printed |

Collisions handled as the packet says: no *β*, no *v* for the vibrational quantum number (*v* appears
only as speed in C25.1), no printed moment of inertia, no σ for mirror planes, spin states named in words.

## Practice items and challenges

P25.1 `prc-ch25-trr-scale` (Λ of an electron, a helium atom and lysozyme at body temperature against
the Bohr radius and an *E. coli* cell; biology), P25.2 `prc-ch25-trr-lamp` (argon in a lamp, fill 0.80
bar at 293 K and 600 K lit, values chosen and said so; lighting), P25.3 `prc-ch25-trr-sigma` (symmetry
numbers of NH<sub>3</sub>, benzene, CO<sub>2</sub>, CH<sub>4</sub>), P25.4 `prc-ch25-trr-level` (N<sub>2</sub> in *J* = 10;
atmosphere), P25.5 `prc-ch25-trr-water` (*q*<sub>R</sub> of water vapor; atmosphere), P25.6
`prc-ch25-trr-ortho` (equilibrium ortho fraction at 77.35 K in a liquefier; cryogenics), C25.1
`chl-ch25-trr-maxwell` (Maxwell–Boltzmann distribution derived from the box levels), C25.2
`chl-ch25-trr-deuterium` (D<sub>2</sub>: spin counts, 2:1 ortho:para, *Θ*<sub>R</sub> = 43.8 K, 98.0% ortho at
20.37 K). Each solution ends with "Answer: …" after `\par`.

## Interactives (none in the text)

Two would fit: a temperature slider for the equilibrium para fraction of Figure 25.2, and one for the
normalized rotational populations of N<sub>2</sub> (with the 2:1 spin weights) at a chosen temperature;
Figure 25.2 and Table 25.1 are their static equivalents.

## Builds (final, 2026-11-15)

- Print: `build_print.ps1`, veraPDF PDF/UA-2 **PASS**; section on sandbox pages 13–16, photo at the top of
  page 17; `column_gaps.py` pages 13–17: 0 columns short by more than 10%.
- HTML: `build_html.ps1`; headless axe (`audit_s253.js`, FILTER as the packet gives): 24 pages, 96 runs,
  **0 violations, no page wider than 320 px** (two overflows found on the way, the *q*<sub>R</sub> sum display and
  long inline chains in the Worked example and solutions, fixed by splitting at relation signs).
  axe.min.js removed afterward.
- `si_comma_check.py`: 0 siunitx hits.
