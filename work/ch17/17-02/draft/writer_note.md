# Writer note: Section 17.2 Shapes and sizes of orbitals

Writer agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch17/17-02/packet.md`. Sandbox `sandboxes/s172` (short book, Part III).

## Storyline (written before drafting)

- **Question:** Where is the electron of a hydrogen atom, how far from the nucleus, and what do the
  familiar orbital shapes mean?
- **Answer:** The most probable distance is not where the probability density is largest, because a
  distance collects a whole spherical shell; for 1s it is a0/Z. Three quantum numbers label every
  orbital; the radial function sets the size and the radial nodes, so the most probable and the mean
  radius grow as n² (n²a0 for l = n − 1), up to atoms a micrometer across at n = 100 in the
  laboratory and fifty times larger between the stars. The angular part sets the shape; the real p
  and d orbitals chemists draw are combinations of the complex ones, drawn as boundary surfaces of
  probability, not orbits.
- **Entry (a puzzle):** the probability density of hydrogen's 1s electron is highest at the nucleus,
  yet the most probable distance between electron and nucleus is 52.9 pm. Both are true; the lead
  says why in one sentence, and the first subsection works it out. (17.1 opens with a striking
  number, 17.3 with an everyday observation.)
- **Steps (one subsection each):**
  1. *How far from the nucleus*: the shell volume 4πr²dr (Math note 1), the radial distribution
     function of 1s and its peak at a0/Z (Math note 2, Figure 17.1, Quick example). The main
     result, brought first so that the puzzle is resolved on the first page.
  2. *Three labels for every state*: n, l, m_l, their allowed values, the count n², shells,
     subshells and the letters (Table 17.1).
  3. *Where the radial function changes sign*: the radial functions for n ≤ 3 (Table 17.2), radial
     and angular nodes, why 2s needs its node (orthogonality), P(r) for every orbital (Figure 17.2),
     the Worked example on 2p.
  4. *Size grows as n squared*: r_mp = n²a0/Z for l = n − 1, the mean radius, n² growth and 1/Z
     shrinkage (Math note 3).
  5. *Atoms the size of bacteria*: Rydberg atoms at n = 100, level spacing 1/n³, laser experiments
     and interstellar gas (In practice).
  6. *The shapes chemists draw*: real p and d orbitals, radial plus angular nodes, boundary surfaces
     (Figure 17.3), and the misconception of planetary orbits.

Change from the packet's proposal: the radial distribution of 1s comes before the labels. The 1s
function is 17.1's, so the puzzle can be resolved before the labels are introduced, and the main
result appears within the first seventh of the section instead of after the labels and the
radial-function table.

## First sentences of the paragraphs, in order

(Boxes and captions marked.)

1. The probability density of the electron in a hydrogen atom in its ground state is largest at the nucleus itself.
2. Applied to every orbital, the same balance fixes the size of an atom.
3. The ground-state wavefunction of Section 17.1, normalized as Section 14.2 requires, is …
4. To ask how far the electron is from the nucleus, we add up the probability at all points with the same distance.
5. [Math] A thin shell of radius r and thickness dr is a sheet with the area of the sphere, 4πr², and with that thickness, so its volume is 4πr²dr.
6. The probability per unit distance is the radial distribution function, which for 1s is …
7. The two factors of P(r) pull in opposite directions (Figure 17.1b).
8. [Math] Setting a derivative to zero finds every point with a horizontal tangent, … but such a point may be a minimum as well as a maximum.
9. For hydrogen the most probable distance is the Bohr radius, 52.9 pm, and for He⁺ … half as large, 26.5 pm.
10. [Quick example] The probability of finding hydrogen's 1s electron within a sphere of radius 1 pm … is close to the density at the nucleus times the volume of the sphere.
11. The ground state is one of infinitely many solutions of the Schrödinger equation of the hydrogen atom, and each solution carries three labels.
12. The principal quantum number n = 1, 2, 3, … is the label that fixes the energy in Section 17.1.
13. For a given n, each allowed l brings 2l + 1 values of m_l, and the total … is n².
14. Orbitals with the same n form a shell, and those with the same n and l form a subshell.
15. The radial functions of the first three shells are collected in Table 17.2.
16. For an orbital of any shape, the probability of finding the electron between r and r + dr … follows from integrating |ψ|² over the angles.
17. A point where the radial function changes sign is a radial node.
18. The radial node of 2s is not an accident of the algebra but rather a requirement.
19. Figure 17.2 shows P(r) for every orbital of the first three shells.
20. [Example 17.1] At what distance from the nucleus is a 2p electron most likely found?
21. The results for 1s, 2p, and 3d, a0, 4a0, and 9a0, follow one pattern.
22. According to Eq. 17.5, the size of an orbital grows as n², so that the mean radius of 3s … is nine times that of 1s.
23. [Math] When a quantity grows as n², multiplying n by 10 multiplies the quantity by 100, …
24. At large n the electron is far out and loosely bound.
25. Atoms whose electron occupies a state of large n are called Rydberg atoms, and the n² law makes them enormous.
26. The binding energy shrinks just as fast as the size grows.
27. At large n the levels also crowd together, and the gap between neighbors closes faster than the binding energy shrinks.
28. Laboratories make Rydberg atoms by exciting an outer electron with laser light of carefully chosen wavelengths.
29. [In practice] Between the Earth and the remnant of the supernova Cassiopeia A lies cold, thin interstellar gas, and radio telescopes … record weak absorption lines near 26 MHz.
30. The angular part of an orbital gives it its shape.
31. The two complex orbitals have the same energy, so any combination of them is again a solution with that energy, and two combinations are real.
32. The three real orbitals 2p_x, 2p_y, and 2p_z are hence one function pointed along x, y, or z, ….
33. The same recipe turns the five complex d orbitals into five real ones, ….
34. Radial and angular nodes combine in the full orbital of Eq. 17.2.
35. An orbital extends to infinity, so any picture of it must choose where to stop.
36. [Misconception] It is tempting to picture the electron in an atom moving along an orbit, like a planet around the Sun, with the orbital drawing its path. / Two results of this section rule out the planetary picture.

**Share of words before the main result:** the term "most probable radius" and Eq. 17.1
(r_mp = a0/Z) come after 555 of 4,052 words (14%); the lead states the resolution in its third
sentence.

## Length

- `tools/prose_stats.py`: 3,822 words (running prose and boxes; it drops captions, tables and
  displays); with captions and tables about 4,100 words. Target 4,800 (6 pages × 800), range
  3,840–5,760: inside the range on the second count, about 15% under the target.
- Why below the target: Section 1.2 already teaches the two-factor peak, the probability density
  with units and the derivative test, so Math notes 1 and 2 and the 1s derivation are short by
  design (cited, not retaught); the radial functions are given as a table rather than derived. The
  whole outline scope is covered; more words would have been padding. Print: pages 7–11 of the
  short book plus a few lines on 12 (with the chapter summary and practice heading), close to the
  six outline pages including the practice items.
- Prose stats: median sentence 21 words (Sections 1.2 and 5.4 measure 22), 5 short sentences
  (1.3 per 1,000), 0 short paragraph openers, 3 colons (0.8 per 1,000), no short pairs.
- Style words: "hence" 2, "accordingly" 2, "thus" 3, "notice"/"note that" 0, "very"/"really" 0;
  no paragraph over six sentences; no sentence opens with a cross-reference; no section-end summary
  (the section ends on the misconception box).

## Figures

1. `fig-ch17-orb-rdf1s` (ch17_02_rdf1s): two stacked panels, hydrogen 1s density and P(r) with the
   dotted 4πr²|ψ(0)|² curve; CSV of both curves.
2. `fig-ch17-orb-rdf` (ch17_02_rdf): three stacked panels, n = 1, 2, 3, palette colors with the
   matching dash patterns per l (s solid garnet, p dashed blue, d dash-dot dark gold), dots at the
   l = n − 1 peaks; CSV of all six curves.
3. `fig-ch17-orb-shapes` (ch17_02_shapes): 2 × 2 cross-sections of the 90% boundary surfaces of
   2p_x, 2p_z (xz plane), 3d_xy (xy plane), 3d_z² (xz plane). **How rendered:** the real hydrogen
   orbitals are evaluated on a 161³ grid (±16 a0 for 2p, ±36 a0 for 3d); the |ψ| threshold that
   encloses 90% of the probability is found by sorting |ψ|² on the grid (grid normalization within
   0.5%); each panel is the contour of that threshold in the plane, positive lobes gold-tint filled
   with solid garnet outlines and "+", negative lobes hatched with dashed navy outlines and "−",
   nodal planes and the 3d_z² cone dotted. Sign is carried by fill, hatch, line style and the
   printed sign, so it survives gray scale. **No CSV** for this figure (contour data are not a
   useful table); its long description says how it was computed. Contour plots were chosen over
   3D renderings because they stay legible in print and gray scale. Please give it the human
   schematic review the rules ask for.

All three rendered and inspected (labels moved once to clear curves). Captions start with the
finding and say "computed from". Alt text and long descriptions come from the script through
`\val` (keys `s172-f1-*`, `s172-f2-*`, `s172-f3-*`).

## Registry

- Used: constants a_0, R_inf, h, c, e, k_B, m_e, m_p; materials.rydberg_atoms
  (interstellar_carbon_stepkin, laboratory_strontium_ye); materials.escherichia_coli
  .cell_length_bionumbers; materials.visible_light.wavelength_range_nasa (700 nm, one comparison:
  an n = 100 atom is wider than the longest visible wavelength).
- **No registry values added.**
- `flags_registry.json` (12 findings, read before finalizing): N1–N12 concern the spin-moment
  sign, hydrogen and deuterium shell rows and isotope shift, the Li source, A values, He/Hg
  conditions, Stern–Gerlach history and the atomic_data layout. None concerns a key this section
  reads; the compute script's docstring records this, so no handling was needed.
- Measured vs computed: all hydrogen sizes are computed from the hydrogen-like functions (said in
  captions and text); the Rydberg n ranges are the sources' reported values; the E. coli length is
  used as an order of magnitude ("roughly half the length").
- Reduced mass: sizes use a0 (infinite nuclear mass); the text says once that hydrogen's orbitals
  stretch by m_e/m_p = 0.05% (script).

## Decisions and things to check

- **Phase convention for the real p orbitals (for the chapter reader):** the text and C17.2 take
  ψ_{2,1,±1} with the *same positive* constant in front of sinθ e^{±iφ} (no Condon–Shortley
  phase), so p_x = (ψ_{+1} + ψ_{−1})/√2 and p_y = (ψ_{+1} − ψ_{−1})/(i√2), both positive along
  +x, +y. If 16.3 uses the Condon–Shortley phase (Y_1^{+1} with a minus sign), the combinations
  become p_x = (ψ_{−1} − ψ_{+1})/√2 and p_y = i(ψ_{+1} + ψ_{−1})/√2; Eq. 17.6, C17.2 and its
  solution would then need that change.
- **Eq. eq-ch17-orb-product** (ψ = R_nl Y) is numbered here because I cannot see 17.1; if 17.1
  numbers the same product, cite 17.1 instead and drop the label (the 3p sentence in the shapes
  subsection cites it).
- **eq-ch17-orb-rdf** is the general P(r) = r²R_nl² (18.2 will cite it); the 1s form in the first
  subsection is an unnumbered display.
- **Why 2p lies farther out than 1s** (Worked example): the packet suggests angular momentum; I
  give the main reason first, the weaker binding (a quarter, 17.1), and the angular momentum as the
  reason it stays out of the innermost region (P ∝ r⁴). Angular momentum alone does not push 2p
  beyond 2s (⟨r⟩ 5a0 vs 6a0), so the packet's wording would mislead.
- **Effective potential:** one clause cites 17.1's centrifugal term for P(r) ∝ r^{2l+2} near the
  nucleus; if 17.1 does not use the term "effective potential", adjust the clause.
- **Strontium and carbon as hydrogen-like:** one hedged clause each (core of net charge +1);
  shielding is left to 18.2.
- **Typed integers:** the shells table (counts 1, 3, 5; totals 1, 4, 9), the node counts in the
  radial table, and statements such as "nine times" and "four times as far out" are counting or
  exact consequences of the formulas (n², 2l + 1, n − l − 1), not data, and are typed. Every
  measured or computed value goes through `\val`.
- **Degree sign:** the 3d_z² cone angle is written "about 55 degrees" in words, because
  `spec/notation.md` reserves ° for standard states.
- **Possible duplicate terms:** `\term{magnetic quantum number}` (16.1 or 16.3 may term it too);
  `\term{real orbitals}` (optional in the packet). Degeneracy is used without `\term`.
- **Forward pointer:** one, to Section 17.3 for spin ("a fourth label, for the spin of the
  electron, follows in Section 17.3").
- **Common misconception** opens "It is tempting to picture …", as assigned.
- **Interactive (not added):** a rotatable 3D orbital viewer with a slider for the enclosed
  probability of the boundary surface would go beside Figure 17.3, which is its static equivalent;
  a second candidate is a slider for n in Figure 17.2.

## Notation (for the chapter batch, `spec/notation.md` §9)

R_nl(r) (with R_1s, R_2s, R_2p for named orbitals, subshell letter upright; never bare R);
Y_l^{m_l}(θ, φ); ψ_{nlm_l}, written ψ_{2,1,+1} with commas when numbers are given, and ψ_1s,
ψ_{2p_x} for named orbitals; P(r) radial distribution function; r_mp most probable radius; ⟨r⟩ and
⟨r⟩_nl mean radius; ρ = Zr/a0 dimensionless distance (in the table, the text and P17.2, P17.4);
dτ = r² sinθ dr dθ dφ volume element; local symbols only inside items: F(ρ) (P17.4, cumulative
probability), s (C17.1, integration variable), N (C17.2, normalization constant; it collides with
the number of molecules of Part I, but only inside this challenge). Labels: 2p_x, 3d_{xy},
3d_{z²} with upright letters and italic coordinate subscripts.

## Practice items and challenges

P17.1 n = 4 shell and n²; P17.2 (Math skill) radial nodes of 3s from the quadratic; P17.3 Fe²⁵⁺
r_mp and ⟨r⟩ (solution uses a0 = 52.92 pm to four figures so that 52.92/26 = 2.04 pm follows from
the printed input); P17.4 (Math skill) F(ρ) by differentiation, probabilities within a0 and 2a0;
P17.5 (Math skill) n for which 2n²a0 equals the E. coli length; P17.6 Δn = 1 line at n = 1000
(stated as illustrative) against Δn = 4. C17.1 (Math skill) ⟨r⟩ of 1s by integration and the
comparison with Section 1.2's speeds (cited in the text); C17.2 real p orbitals from Euler's
formula; C17.3 n at which binding equals k_BT at an illustrative 100 K. All numbers from
`compute/ch17/ch17_02.py`; each has a full solution.

## Builds

- Figures: compute/ch17/ch17_02.py runs clean (asserts: normalization of the six radial
  functions, node counts, ⟨r⟩ formula against numerical integrals, r_mp = n²a0 for l = n − 1, 2s
  peak positions, orthogonality of 1s/2s/3s and 2p/3p, Quick-example approximations against the
  exact integrals, P17.2 roots, P17.4 values, E. coli n against unrounded a0).
- Print (uild_print.ps1, about 2 minutes on the loaded machine): no undefined references;
  PASS ...\sandboxes\s172\book_print.pdf ua2. Section on printed pages 7–11; overfull boxes in
  the log belong to the Chapter 19 and 20 opener stubs, not this section.
- 	ools/column_gaps.py --pages 7-12: 0 columns with a gap over 10%.
- HTML (uild_html.ps1, 7.7 minutes with four other LaTeXML builds running): "Conversion
  complete: No obvious problems" (image-size warnings only). Ch17.S2.html has three images with
  alt text, the long-description details, CSV tables for Figures 17.1 and 17.2, and readable
  MathML (R_nl as R with subscript n l, Y_l^{m_l} as msubsup, ⟨r⟩ with angle brackets,
  4πr²dr, 2p_x as 2 p with subscript x). Shell-table numeric cells carry the 
um class.
- **axe audit: not run.** The browser pane refused a new tab for about 20 minutes ("tab cap
  reached"; nine tabs held by other agents), and the rules forbid using another agent's tab. The
  audit script with this section's FILTER is ready at the scratchpad path given in the report;
  xe.min.js was removed again from html/. Whoever audits next: copy 	ools/axe/axe.min.js
  into sandboxes/s172/html/ and run 	ools/axe/audit_all.js with FILTER
  /^(Ch17\.S2|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/. Risk points to look at: the
  radial-function table at 320 px (its widest cell is the 3s function) and the align displays.