# Writer note: Section 15.2 Boxes in more dimensions, and tunneling

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s152`. Prompt `work/prompts/writer_common_v4.md`.

## Storyline (written before drafting)

- **Question:** What happens to a confined particle when its box has more than one dimension, and when
  its walls are not infinitely high?
- **Answer:** In a box with several directions the energies add, one direction at a time, so equal
  sides give equal energies and size alone sets the color of a quantum dot. At a wall of finite height
  the wavefunction does not stop but decays exponentially, so a thin barrier lets through a small
  fraction, which changes about tenfold for every 0.1 nm of an electron's vacuum gap: enough to image
  single atoms, to carry hydrogen through an enzyme's barrier, and to let electrons leak through a
  fence of atoms.
- **Entry:** a historical episode, the night of March 16, 1981, when Binnig and Rohrer first saw the
  current across a vacuum gap fall exponentially with the gap. Then a second lead paragraph says that
  the section first adds dimensions to the box of Section 15.1 and then lowers its walls, and returns
  to the microscope. (15.1 opens with dye colors, 15.3 with a puzzle; this one opens with history.)
- **Steps** (one subsection each; step 5 has two subsections, the second its application):
  1. *Energies that add, one direction at a time*: the two-dimensional box by separation of variables
     (Math note 1), `eq-ch15-tun-2d`, nodal lines; the cube in one formula.
  2. *Equal sides, equal energies*: degeneracy in the square and the cube, lifted by a 10 percent
     stretch (Table 15.1); degenerate states can be mixed.
  3. *Color set by size*: quantum dots, Yekimov's 1/radius² as the box's 1/L², the stored CdSe range,
     effective mass named; Quick example (confinement energy across the stored size range).
  4. *Inside a wall*: the finite barrier, the decaying exponential (Math note 2), `eq-ch15-tun-kappa`,
     the classically forbidden region in general words (for 15.3); the limit of the hard wall.
  5. *Through a thin wall* (tunneling, `eq-ch15-tun-trans`, Figure 15.1, misconception) and *A current
     that measures a distance* (STM: barrier height, history, Example 15.1, constant-current imaging).
  6. *Hydrogen through the barrier*: mass in kappa; soybean lipoxygenase-1, hydrogen tunneling, 81 and
     729 at 30 °C.
- **Where the halves meet:** the In practice box "Electrons fenced in by atoms" (Math note 3 inside it,
  Figure 15.2 beside it): a round two-dimensional box whose walls leak.

## Files

- `sandboxes/s152/src/ch15_02.tex`, `ch15_02_practice.tex` (7 practice items, 3 challenges),
  `ch15_02_solutions.tex`.
- `sandboxes/s152/compute/ch15/ch15_02.py` → `compute/out/ch15_02.tex` (all values, alt text, long
  descriptions), `figures/ch15_02_barrier.{pdf,svg,csv}`, `figures/ch15_02_corral.{pdf,svg,csv}`.
  (`python -I compute/ch15/ch15_02.py --png DIR` also writes PNG previews to DIR; not used by the build.)
- Labels: `sec-ch15-tunneling`; `eq-ch15-tun-2d`, `eq-ch15-tun-kappa`, `eq-ch15-tun-trans`;
  `tab-ch15-tun-levels`; `fig-ch15-tun-barrier`, `fig-ch15-tun-corral`; `ex-ch15-tun-stm`;
  `prc-ch15-tun-{cube,rect,dots,gap,mass,arrhenius,corral}`; `chl-ch15-tun-{kappa,kie,fourteen}`.
  `fig-ch15-tun-agcorral` is not used (see the photograph below).

## Length

`tools/prose_stats.py`: 4,321 words of running prose and boxes (displays, figure environments and the
table excluded), median sentence 19 words, 0 short paragraph openers, 1 colon (0.2 per 1,000), no
short pairs, no paragraph over six sentences. With captions and the table caption the section has
about 4,650 words. Target 4,800 (3,840–5,760): about 3 to 10 percent below it, inside the band. I
covered every item of the outline's scope and stopped rather than pad; the missing words are mostly
the Ag(111) photograph and its caption (about 150 words with the caption), which I could not place
(below). Share of words before the main result: the first main result, Eq. 15.1 (energies add), comes
after about 11 percent of the section's words; the second, Eq. 15.2 (kappa), after about 40 percent.

## First sentences of the paragraphs, in order

1. In the night of March 16, 1981, Gerd Binnig and Heinrich Rohrer watched an electric current fall
   exponentially as they widened a vacuum gap.
2. This section takes the box of Section 15.1 in two directions.
3. Consider a particle of mass m that moves freely inside a flat rectangle with sides Lx along x and Ly
   along y.
4. Because each term on the left involves only one direction, we try a product of two of the
   one-dimensional wavefunctions.
5. (Math note 1) A partial derivative with respect to x treats every factor that depends only on y as a
   constant.
6. Each of the two constants is the energy of a one-dimensional box.
7. The wavefunction that belongs to this energy is the product of two sines.
8. A box with a third side Lz adds a third term in the same way.
9. The sum in Eq. 15.1 has a consequence that a one-dimensional box never shows.
10. Two or more states with the same energy are degenerate, and the occurrence is called degeneracy.
11. The shared energy has its origin in the symmetry of the square, which a quarter turn carries onto
    itself.
12. Suppose we stretch the side along y by 10%, so that Ly = 1.1 Lx.
13. A cube has still more symmetry, and its levels are more degenerate.
14. Degenerate states have a property that states of different energy lack.
15. A semiconductor absorbs light when a photon lifts an electron across its band gap.
16. Measurements on crystals of decreasing size show this blue shift and the 1/L² law behind it.
17. Colloidal CdSe particles from about 1.2 to 11.5 nm in size became available through a synthesis
    that Moungi Bawendi's group introduced in 1993.
18. A particle in a cube is a crude model of a dot.
19. (Quick example) Suppose that the smallest stored dots, 1.2 nm, absorb near 3 eV.
20. The walls of Section 15.1 were infinitely high, but real walls are not, and a wall of finite height
    changes the picture qualitatively.
21. The factor on the right is positive, and this decides the shape of the wavefunction.
22. (Math note 2) The function e^(−κx) falls by the factor e each time x grows by 1/κ.
23. The growing exponential e^(+κx) solves the same equation, but in a thick wall it would grow without
    limit.
24. A particle whose wavefunction reaches into the wall can be found there.
25. The decay constant tells how far the wavefunction reaches into the wall, and for an electron it is
    quickly computed.
26. If the wall is thin, the decaying wave still has some amplitude when it reaches the far face.
27. The computed wave in Figure 15.1 shows it for an electron of 2 eV.
28. Over the width d the amplitude falls roughly by the factor e^(−κd).
29. Read term by term, the estimate of Eq. 15.3 makes three predictions that the rest of this section
    uses.
30. (Misconception) It is tempting to think that a particle loses energy as it tunnels.
31. The exponential dependence on width turns tunneling into a ruler for distances smaller than an atom.
32. Binnig and Rohrer measured this barrier in the experiment of 1981 with which this section began.
33. (Example 15.1) How much does the current change when the tip moves closer?
34. The microscope turns this sensitivity into images by holding the current constant.
35. Mass enters the decay constant as m^(1/2), and this makes tunneling a matter mostly for electrons.
36. Deuterium, with twice the mass of hydrogen, tunnels far less readily.
37. Soybean lipoxygenase-1, an enzyme that removes a hydrogen atom from a C–H bond of linoleic acid,
    shows both effects.
38. Feeding the enzyme linoleic acid with two deuterium atoms on that carbon replaces the transferred
    hydrogen by deuterium, and the turnover then falls by a factor of 81.
39. A small activation energy and a large isotope effect are, together, the accepted signature of
    hydrogen tunneling.
40. A double mutant of the enzyme, in which two leucines are replaced by the smaller alanine, turns over
    only 0.021 times a second.
41. (In practice) In 1993, Crommie, Lutz and Eigler at IBM moved 48 iron atoms, one by one, with the
    tip of a scanning tunneling microscope.
42. The ripples are not the wavefunctions of the iron atoms interfering with one another.
43. The iron atoms scatter these electrons, and the ring acts as the wall of a round box.
44. (Math note 3) In a round box the standing waves that vanish at the rim are not sines but Bessel
    functions.
45. For a particle in a circular box of radius r0, the position of that zero fixes the energy.
46. A smaller corral spreads its levels apart, as 1/r0² demands.
47. The circular box reproduces the main rings, but its wall is too perfect.

## Registry check (work/ch15/flags_registry.json): how each finding is handled

- **N2** (lipoxygenase temperatures): handled in the script. The wild type (kcat 297 s⁻¹, Ea, KIE 81)
  is at 30 °C; the double mutant's KIE is the steady-state 729 at 30 °C
  (`KIE_kcat_30C_steady_state`), and its kcat 0.021 s⁻¹ is printed with 30 °C (footnote b of the
  paper). The row's `T_C: 35`, the pre-steady-state 537 and the mutant's Ea are never used.
- **N3** (IBM confirmed): "at IBM" without a hedge.
- **N8**: "hydrogen tunneling" throughout, with a clause saying that a hydrogen atom is a proton and an
  electron moving together; "proton tunneling" never appears.
- **N7**: no effect (locator). **N1, N4, N5, N6**: other sections and registry notes; nothing used here.

## Choices and things I was unsure about

- **The photograph (Figure 2 of the packet) is proposed here, not placed.** I checked the license on
  the article page (PMC7075878, https://pmc.ncbi.nlm.nih.gov/articles/PMC7075878/, read 2026-11-14):
  "This article is licensed under a Creative Commons Attribution 4.0 International License",
  © The Author(s) 2020. The Fig. 1 caption gives no bias or setpoint for panel a (Methods: tip
  stabilized at 1 nA and 50 mV; STM/STS at about 4.7 K). Downloading a file needs the user's explicit
  permission under my operating rules, and I could not ask, so I did not download it. To place it:
  1. Download Fig. 1 (https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f76/7075878/168ff6d812e6/41467_2020_15137_Fig1_HTML.jpg,
     or the full-resolution file from the Nature article page), crop to panel a, look at it for marks
     and damage, save as `figures/thirdparty/li2020_ag111_corral_fig1a.jpg`.
  2. Add an `images.json` entry: file as above; title "Topography of a circular quantum corral of 12 Fe
     adatoms (radius 4.5 nm) on Ag(111), Fig. 1a of Q. Li et al., 'Kondo-free mirages in elliptical
     quantum corrals', Nat. Commun. 11, 1400 (2020), doi:10.1038/s41467-020-15137-8"; creator "Q. Li,
     X. Li, B. Miao, L. Sun, G. Chen, P. Han and H. Ding"; date "2020"; source_page the PMC or Nature
     article page; original_url the image URL; license "CC BY 4.0"; license_url
     https://creativecommons.org/licenses/by/4.0/; date_checked; checked_by; modification "cropped to
     panel a"; release_blockers []; used_in "Section 15.2, Figure 15.3".
  3. Put this before the In practice box (the alt text and long description are already computed,
     keys `s152-fig3-alt`, `s152-fig3-long`):
     ```
     \begin{figure}[!tb]
       \centering
       \figphoto{li2020_ag111_corral_fig1a.jpg}{\val{s152-fig3-alt}}{\val{s152-fig3-long}}
       \caption{Iron atoms placed in a ring on a silver surface fence in its surface electrons, whose
       standing waves show as rings. Scanning tunneling microscope image of a corral of
       \val{s152-ag-n} iron atoms, radius \SI{\val{s152-ag-r0}}{\nano\metre}, on Ag(111), recorded at
       about \SI{\val{s152-ag-T}}{\kelvin} and reported in \val{s152-ag-year}; it is not the IBM corral
       of \val{s152-cr-year}.}
       \label{fig-ch15-tun-agcorral}
     \end{figure}
     ```
     and cite it in the paragraph "A smaller corral spreads its levels apart …" (the Ag(111) corral is
     already described there in words, with its computed levels).
- **Figure 15.2 is computed for the IBM corral** (radius 7.13 nm, m_eff 0.38 m_e, E_F 450 meV above the
  band bottom), not for the Ag corral. Reasons: the photograph is not placed; the text's corral numbers
  are the IBM corral's (as the packet asks); the Ag image's bias is not stated, so "like with like" could
  not be done anyway; and the Ag corral has only one level clearly below E_F (the second, 65.8 meV
  above the band bottom, sits at E_F within the rounding of the stored −65 meV), so its computed map
  would show a center spot and one ring. The density sums all circular-box states with a Lorentzian of
  half-width 20 meV centered at E_F (chosen, said so in the caption).
- **Fermi wavelength of Cu(111):** computed from E0 and m_eff, 2.97 nm ("computed"); the review's 2.95 nm
  is not printed.
- **51 standing waves below E_F** in the IBM corral: counted in the script, each order l ≠ 0 twice (the
  cosine and sine standing waves), spin not counted. The text says "standing waves", which is exact.
- **Quantum-dot sizes** are printed as "particles from about 1.2 to 11.5 nm in size", never as
  diameters (registry note). The Quick example assumes, and says, that the smallest stored dots absorb
  near 3 eV; the two stored values come from different contexts in the Nobel background.
- **STM barrier:** "expected to be about 5 eV" and "more than 4 eV"; the gloss "the typical energy needed
  to remove an electron from a metal" paraphrases the lecture's "characteristic of the average
  workfunctions of tip and sample". κ is computed through ħ²/2m_e = 0.0381 eV nm² (3 s.f.), and every
  printed step follows from the printed inputs (11.5 nm⁻¹ → 2.30 → 10; 10.2 nm⁻¹ → 2.04 → 7.7).
- **Lipoxygenase double mutant:** "two leucines are replaced by the smaller alanine" (from the name
  L546A/L754A); I did not say where they sit, which the registry does not store. "A mutation that holds
  the hydrogen donor and acceptor farther apart probably widens the barrier" rests on the paper's title
  ("… quantify the critical role of barrier width …"), hedged. No barrier height or width for the enzyme
  is used in the text; Challenge C15.2 finds the 2κ_H d that a one-barrier cartoon would need and says
  what the model leaves out. No "classical" isotope effect is computed.
- **Forward pointers:** none.
- **Math note 3 sits inside the In practice box** (a nested mathnote). Print: PDF/UA-2 passes and the
  box breaks across columns cleanly; HTML: see below.
- **Figure 15.1** is the exact solution for a 2 eV electron at a 3 eV, 0.3 nm barrier (chosen), shown as
  Re ψ. With κd = 1.5 the e^(−2κd) estimate is not accurate for it, so the text and caption give only
  the exact transmitted fraction (0.15) for the figure and use the estimate for κd ≫ 1 cases.
- The factor left out of e^(−2κd) is stated as "never exceeds 4" (16(E/V0)(1 − E/V0), value from the
  script); it is not derived.
- **Interactive (not added):** sliders for the barrier height and width that redraw Figure 15.1 and print
  the transmitted fraction would go after Figure 15.1; an aspect-ratio slider that splits the square's
  degenerate pairs would go beside Table 15.1. Static equivalents: Figure 15.1 and Table 15.1.

## Notation used that is not in spec/notation.md (for work/ch15/notation_proposals_ch15.md)

L_x, L_y, L_z (side lengths; 15.1's L); n_x, n_y, n_z; ψ_{n_x,n_y}; V(x), V_0 (barrier height); d (barrier
width and STM gap); Δd (distance moved); κ (decay constant, nm⁻¹), κ_H, κ_D; m_eff (effective mass);
E_F (Fermi energy); r_0 (corral radius; r appears only in the figure's long description and CSV);
λ_F (Fermi wavelength); m_H, m_D (masses of the H and D atoms); k_cat,H/k_cat,D (kinetic isotope
effect). Bessel functions are named in words only. The transmitted fraction has no symbol. Degeneracy is
in words ("twofold degenerate").

## Builds and checks (2026-11-14, final state of the files)

- Print: `build_print.ps1`, veraPDF `PASS … book_print.pdf ua2`; no undefined references; the two
  overfull boxes in the log are in the Chapter 19 and 20 opener stubs. The section prints on pages 5–10
  of the short book (with the practice set). `tools/column_gaps.py --pages 5-10`: 0 columns over 10%.
  Example 15.1 no longer leaves its title alone at a column foot (moved after the history paragraph).
- HTML: `build_html.ps1` without errors. Axe (`tools/axe/audit_all.js`, FILTER for Ch15.S2, Ch15,
  Ch15.Sx*, Chx*, idx; 19 pages, 76 runs): first run showed `empty-table-header` (Table 15.1 had
  math-only header cells) and 320 px overflow from three wide displays and one inline formula in
  solution P15.6; all fixed (table now has a "State" column; displays split into aligned lines). Final
  run: 0 violations; 320 px overflow only on Chx1.html (front matter, known). Because the browser pane
  had no free tab for a long time (nine tabs of other agents), the intermediate runs were made with the
  same script in a headless Chrome over the DevTools protocol; the final run is in the browser pane:
  `{"pages":19,"runs":76,"viol":[],"overflow":["Chx1.html"]}`. `axe.min.js` removed afterward.
- `prose_stats.py`: 0 short paragraph openers, 1 colon, median 19 words. No "hence", "notice", "very",
  "really"; no paragraph over six sentences; no British spellings found.

## Registry values added

None. Every value is read from `registry/data.json` as stored; all derived values are computed in the
script.
