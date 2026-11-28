# English 2.1.1: items per lead (orchestrator, 2026-11-25)

Source: `book/` as at tag `v2.1` (no source change since). Authoritative scope: `work/v2/v211_items.md` and
`work/v2/v211_run_plan.md`; the item texts (S, N) are in ChatGPT's review,
`<paper-folder>/OpenPChem_Spanish_v2_1_Review_for_Claude_2026-11-25.md` (it gives
Spanish files and lines; find each place in `book/` by content). Page numbers in
the equation list refer to `releases/OpenPChem_v2.1_2026-11-24.pdf`.

Four leads, each owning only the files below (no two leads share a file). A lead that finds it needs a file owned by
another lead writes the change under "Needed elsewhere" in its changelog and does not make it.

## T1: Chapters 0–8 (files `book/src/ch00_*` … `ch08_*`, `book/compute/ch00`–`ch08` except `ch04/ch04_03.py`)

- S01 Maxwell exponent (ch01_02, three places, and the practice answer if it repeats it).
- S02 work and the pressure's variation with volume (ch02_04).
- S03 Fig. 7.12 caption: the slope grows in magnitude with |z₊z₋| (ch07_05; alt text and long description if they
  say the same).
- N06 the wrong orientation of a conversion factor leaves kcal²/kJ, which is still an energy unit (ch00_01).
- N13 Fig. 7.8 long description: "below/above the azeotrope" → ethanol mole fractions below/above the azeotropic one
  (`compute/ch07/ch07_04.py`).
- N15 logarithm in any base a > 0, a ≠ 1 (ch00_02).
- Dense passage, p. 99: the paragraph before "Integrating Eq. 5.30 from T1 to T2 gives" (ch05_03): rewrite lightly.
- Equations: p. 53 (ch03_01:180), p. 62 (ch03_03:280), p. 82 (ch04_04:67), p. 99 (ch05_03:321), p. 114
  (ch06_02:312), p. 132 (ch07_02:283). See the equation rules.

## T2: Chapters 9–16 (files `ch09_*` … `ch16_*`, `book/compute/ch09`–`ch16` except `ch15/ch15_02.py`)

- S04 P9.4: 100% current efficiency, not "each electron reduces one copper ion" (ch09_01_practice).
- S05 R9.8 (ch09_03_practice): against the concentration gradient and the electrical driving force.
- S06 the absolute value of the slope has fallen (ch10_01 and the Fig. 10.1 long description in
  `compute/ch10/ch10_01.py`).
- S07 the exponent is −E/(RT) (ch11_01).
- Eyring, Section 11.1 (ch11_01): Δ‡G belongs to an equilibrium constant from which one degree of freedom of the
  activated complex (the motion along the reaction path) has been removed and turned into the factor k_BT/h; pointer to
  Section 27.1. Words "degree of freedom". Lead T3 fixes S21 in 27.1; the two must agree: in 27.1 K‡ is the equilibrium
  constant without that degree of freedom.
- S08 flow (total, through the sphere) vs. flux (per area), ch12_02.
- Fig. 9.4 caption, alt text and long description: "pits" → short grooves along the grain boundaries
  (intergranular attack, not pitting), ch09_03:257–270.
- S09 Rayleigh–Jeans primitive tends to −∞ at the lower limit (ch13_02).
- S22 consecutive same-phase points (ch13_01).
- S10 operator definition without "instead of multiplying it" (ch14_01).
- S11 the minimum spread the uncertainty relation allows (ch14_04).
- N01 P10.33 solution: the overall rate is the rate of step 2, not "the slow step" (ch10_05_solutions).
- N02 sucrose: k_dir/k_inv has concentration units here; proportional to K at a fixed standard state, not equal to the
  dimensionless K (ch11_02 and ch11_02_solutions; qualify the general product-of-ratios statement nearby).
- N04 P15.15 solution: Eq. 15.11 is the wavefunction; its density |ψ₀|² is what does not change with time
  (ch15_03_solutions).
- N09 P14.26: "a pore 1.0 nm wide in a porous solid" (ch14_04_practice).
- 16.1 (ch16_01:289): split the overloaded sentence "Its m_l = 0 state spreads evenly … pays no kinetic energy for it,
  and its sharp L_z = 0 …" in two.
- Equations: p. 178 (ch09_03 "The enthalpy follows from Eq. 9.8 in the same way,"), p. 180 (ch09_03:49), Eq. 11.2
  (ch11_01), p. 225 (ch11_03:229), "after n steps reads" (ch11_03:268), p. 298 (ch15_03:275).

## T3: Chapters 17.1 and 18–27 (files `ch17_01*`, `ch18_*` … `ch27_*`, `book/compute/ch17/ch17_01.py`, `ch18`–`ch27`)

- S12 divide the energy difference by hc (ch17_01).
- S13 P18.13: the effective charge of the model is fixed at 1, not the nuclear charge (ch18_02_practice).
- S14 absorption starts from the ground level, so the lines used connect it with an excited level (ch18_04).
- S16 principal axes of inertia, not "fixed by a symmetry axis" (ch22_02).
- S17 the usual linear cavity, not "in every laser" (ch23_03).
- S18 magnetic equivalence: each nucleus outside the group couples equally to all members of the group (ch24_02, and
  the P24.10 answer).
- S19 OCH₃: the methyl group without resolved coupling to other protons (Example 24.2, ch24_02).
- S20 stationary point vs. maximum (ch25_01).
- S21 K‡/A_col (ch27_01:331–334, 452): compare prefactors, not K‡ with A_col, and keep the Boltzmann factor apart.
  Must agree with T2's Eyring sentence in 11.1.
- 25.2 level vs. state (ch25_02:220): "its ground level is not a single state. The level X … consists of … states".
- N03 the electron's contribution to the charge assigned to each atom, not the atom's charge (ch19_04 math note).
- N07 N⁻ is not a bound anion; the table lists atoms that form stable anions (ch19_04 table note).
- N10 P18.3: the energy computed with the trial function x(L−x) (ch18_01_practice).
- N11 Fig. 26.1 short description: the peak "near the mean", not "at the mean" (`compute/ch26/ch26_01.py`).
- N16 Fig. 18.2: "effective-charge parameter, Z_eff" for "orbital charge" (axis, annotation, caption, CSV header,
  alt text, long description; `compute/ch18/ch18_02.py`, ch18_02).
- N17 Fig. 20.5 long description: the total energy of helium, not the orbital's (`compute/ch20/ch20_03.py`).
- Dense passage, p. 420 (ch22_02:276): "Taking out the common factor …": rewrite lightly.
- Equations: Eq. 17.3 (ch17_01), Eq. 18.5 and 18.6, p. 370 (ch19_04:238), p. 382 (ch20_02:144), p. 468
  (ch25_01:166), p. 478 ("sum carrying its spin weight", Ch. 25 or 26), Eq. 26.11, p. 498 (ch26_03:363), Eq. 27.4,
  p. 507 (ch27_02:66).

## F: figures (files `book/compute/ch17/ch17_02.py`, `book/src/ch17_02*`, `book/compute/ch04/ch04_03.py`, `book/compute/ch15/ch15_02.py` (Fig. 15.5), `book/figures/thirdparty/` (the two photos), `book/registry/images.json`, `work/v2/images/`)

- Fig. 17.6, six panels (`v211_items.md` item 1): 1s, 2p_z / 3p_z cut open (front quarter removed) / 3d_z2, 3d_xy /
  4f_xyz; common viewpoint (elevation 6° for 1s, 2p_z, 3p_z; azimuth −45° for all); full column width as now, height
  3.42 → 5.05 in; version 3 = `work/v2/samples/fig17_6_test/six_tail_c.py` with `orbext.py`, image
  `orb3d_six_v3.png`. Into `compute/ch17/ch17_02.py`: surfaces, sign labels, ray CSV rows, axis values, alt text, long
  description; caption (both kinds of node, the cut, axis reach for 3p and 4f).
- Text at Fig. 17.6 (ch17_02:469, item 2): list all six orbitals; the 3p_z surface is cut open to show the inner
  lobes inside its nodal sphere; in 4f_xyz (l = 3) the three angular nodes are the planes xy, yz, xz, which divide it
  into eight lobes of alternating sign. Correct the "none of these has a radial node" claim for 3p_z.
- Figs. 7.6 and 7.9 a little brighter, 7.9 gently, from the kept unbrightened originals with
  `work/v2/images/brighten_os_rc.py` (one compression); registry modification text with the new gamma; credits keep
  "brightened".
- Fig. 15.5: λ/arrow features moved up a little, aligned minimum to minimum.
- Fig. 4.3 (`compute/ch04/ch04_03.py:526–527`): the two "adiabat" labels get their own key entries (one sits on its
  curve now).
- N08 Fig. 4.5 alt text (`ch04_03.py:309`): a heat pump delivers as heat the energy of the work it receives plus the
  heat it draws from outdoors.
- A list for the translators: every figure string you add or change (key, old English, new English), in your report
  file.

## Equation rules (T1, T2, T3)

For each display in OS's list (run plan table): try the requested layout. Keep it only if (1) in print the line fits
the column (no overfull box in the log for that display, no visible overhang in a render of the page), and (2) the
HTML still reflows at 320 px (`tools/v2_reflow_check.py` FAIL 0 on that page; a new OVERHANG on that page counts as a
failure). The book's tools: `eqchain`/`eqchain*` with `\eqbreak` (one line in print, aligned lines in HTML) and
ordinary aligned displays (`spec/formatting.md` §6). Where the request does not fit, do the nearest smaller merge (fewer
lines than now), or leave it, and say which in the changelog. Do not change any equation's content, numbering or
label. OS: "be mindful with tighter eqs in html".
