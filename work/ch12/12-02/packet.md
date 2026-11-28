# Section packet: 12.2 Diffusion in liquids and encounter-limited reactions

Chapter 12 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapters 0, 10 and 11
are being written in parallel. You work only in your sandbox `sandboxes/s122/` (called SB below), a
copy of `book/` prepared by the orchestrator. Section 12.1 is written at the same time in
`sandboxes/s121/`; the orchestrator merges both into `book/` afterward. In SB, Chapters 1–9 are real;
Chapters 0, 10 and 11 may be placeholders, and Section 12.1 is a heading-only placeholder. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files differ,
the rule files win. Part II belongs to semester 1, and quantum mechanics stays out (outline header).
This section closes Part II.

## 1. Assignment

- **Section:** 12.2 *Diffusion in liquids and encounter-limited reactions*, Chapter 12 *Diffusion,
  viscosity and heat flow*, the second of two and the last section of Part II.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 500 words on Fick's second law (text, Derivation, Math notes 1 and 2);
  450 on the spreading Gaussian with Math note 3 and the figure; 450 on the random walk and
  ⟨*x*²⟩ = 2*Dt*; 300 on the misconception; 400 on the Worked example (the synapse); 550 on the
  Stokes–Einstein relation and the viscosity of liquids; 700 on the diffusion-controlled rate constant
  and the encounter-limited reactions; 300 on diffusion times in cells (GFP); 350 on the In practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 12.2 | Diffusion in liquids and encounter-limited reactions | 5 | The diffusion equation (Fick's second law) read as "change in time equals curvature in space"; the spreading Gaussian profile; the random walk and ⟨*x*<sup>2</sup>⟩ = 2*Dt*; the Stokes–Einstein relation and the viscosity of liquids; the diffusion-controlled rate constant, *k*<sub>d</sub> = 8*RT*/3*η*, outlined; diffusion times in cells and across a synapse | The second derivative as curvature; a partial differential equation in words; the Gaussian function and its width |

  The title was renamed by the title check (it was "Diffusion in liquids and diffusion-controlled
  reactions", close to Atkins 18B and Engel & Reid "Diffusion-controlled reactions"). Avoid these
  subsection headings (Atkins 16B–16C and 18B, Engel & Reid 17, from memory, not from a checked contents
  page; the style checker checks): "Diffusion-controlled reactions", "Reactions in solution", "The
  diffusion equation" alone, "Diffusion probabilities", "The statistical view of diffusion", "Molecular
  motion in liquids", "Mass transport in solution", "The Einstein relation". Standard names ("Fick's second
  law", "The Stokes–Einstein relation") are acceptable under the title principle (`spec/CHANGELOG.md`,
  2026-11-12); headings that state the physics are better ("Curvature drives change", "Distance grows as
  the square root of time", "How viscosity slows a molecule", "When meeting is the slow step").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch12_opener.tex` is the
  orchestrator's, do not edit it): "oxygen crosses the lungs, a neurotransmitter crosses a synapse in
  about a millisecond, and a drop of dye spreads in still water over hours; each time is set by one
  quantity, the diffusion coefficient." **The synapse clause is wrong.** The registry agent found, and the
  numbers check confirmed, that a glutamate molecule crosses the synaptic cleft by diffusion in under a
  microsecond (0.34–0.95 µs for a cleft 15–25 nm high with the diffusion coefficient measured inside the
  cleft; 0.20 µs for 20 nm with the free value); the millisecond does not come from diffusion across the
  cleft. The orchestrator will correct the opener. **Your text must say the correct time, with numbers
  from your script, and must not attribute a millisecond to diffusion across the cleft.** Do not say
  what does take a millisecond in synaptic transmission (release, receptor kinetics): no value for it is
  in the registry, so leave it out or add a sourced value first. The rest of the idea stands: the dye clause
  has no stored dye, so use a small molecule in water (O<sub>2</sub>) for "hours over a centimeter".

## 2. Neighbors

**Who owns what in Chapter 12.** Both sections are written at the same time. In SB, Section 12.1 is a
placeholder holding only its heading and label, so refer to it only as `Section~\ref{sec-ch12-gases}`,
never to its equations, figures or boxes. Chapters 10 and 11 are being written in parallel as well; cite
them only by section label, never their equations, figures or `\val` keys.

| Topic | Owner |
| --- | --- |
| *v*<sub>mean</sub> and the Maxwell–Boltzmann distribution; the mean free path in a gas | 1.2 |
| A second derivative's sign at a maximum and a minimum (in the van der Waals critical point) | 1.4 |
| Partial derivatives (`sec-ch02-dependence`) | 2.5 |
| Pure water's ion concentrations and pH | 8.3 |
| H⁺ + OH⁻ recombination: *k* = 1.4 × 10¹¹ L mol⁻¹ s⁻¹ at 25 °C, "among the fastest reactions in water", the number only (10.3 was told not to explain why: you do) | 10.3 |
| The Arrhenius plot (if you plot ln *η* against 1/*T* for water, cite it) | 10.4 |
| The solvent cage, encounters and diffusion control, in words; **the encounter ceiling in water at 25 °C as a number with a pointer to you** ("Section~\ref{sec-ch12-liquids} derives it": you deliver it) | 11.1 |
| Michaelis–Menten; *k*<sub>cat</sub>/*K*<sub>M</sub> of carbonic anhydrase II, about 50 times below the ceiling (you may compare again, citing 11.2) | 11.2 |
| Flux and gradient; **Fick's first law *J*<sub>B</sub> = −*D* d*c*<sub>B</sub>/d*x*** and the term diffusion coefficient; the Math notes on the gradient and the sign of a flux; the gas-phase estimates of *D*, *η*, *κ*; viscosity of a gas | 12.1 |
| **Fick's second law from the first and the conservation of matter (Derivation), read as "change in time equals curvature in space" (Math notes on curvature and on a partial differential equation in words); the spreading Gaussian and its width (Math note); the random walk and ⟨*x*²⟩ = 2*Dt* (and 6*Dt* in three dimensions); diffusion is slow over long distances (misconception); the Stokes–Einstein relation and the viscosity of liquids (water's viscosity against temperature, the opposite of a gas); the diffusion-controlled rate constant *k*<sub>d</sub> = 8*RT*/3*η*, outlined (term), with H⁺ + OH⁻ and carbonic anhydrase against it; diffusion times in cells (O<sub>2</sub>, GFP in water and cytoplasm) and across a synapse (Worked example); oxygen supply to tissue (In practice)** | **12.2** |

So in this section: cite 12.1 for Fick's first law and *D* (one clause; do not re-teach the gradient or the
sign of the flux, which are 12.1's Math notes), 11.1 for the cage and the encounter idea, 10.3 for the
H⁺ + OH⁻ constant, 11.2 for carbonic anhydrase's *k*<sub>cat</sub>/*K*<sub>M</sub>. Display Fick's first law once,
unnumbered, citing 12.1. Number Fick's second law (suggested `eq-ch12-dif-fick2`), the Gaussian profile
(`eq-ch12-dif-gauss`), ⟨*x*²⟩ = 2*Dt* (`eq-ch12-dif-msd`), the Stokes–Einstein relation (`eq-ch12-dif-se`),
the encounter rate constant 4π*d*<sub>AB</sub>*D*<sub>AB</sub>*N*<sub>A</sub> (`eq-ch12-dif-smol`) and *k*<sub>d</sub> =
8*RT*/3*η* (`eq-ch12-dif-kd`); later chapters may cite them.

**Chapter 12's shared examples, so that no calculation is done twice.** Yours: everything in liquids
(water's viscosity and self-diffusion, O<sub>2</sub> in water, GFP, glutamate in the synaptic cleft, *k*<sub>d</sub>,
H⁺ + OH⁻ and carbonic anhydrase against *k*<sub>d</sub>). 12.1's: all gas-phase transport data.

**One set of rules for the whole chapter** (both packets carry them):

- **Units.** *D* in m² s⁻¹ (scientific notation in math mode; the registry stores 10⁻⁵ cm² s⁻¹ = 10⁻⁹ m² s⁻¹
  for water, µm² s⁻¹ for O<sub>2</sub>, cm² s⁻¹ for GFP and µm² ms⁻¹ for glutamate: convert in the script, and you
  may print µm² s⁻¹ beside m² s⁻¹ once where biology reads more easily so); *η* in mPa s for liquids (the
  registry stores µPa s); rate constants in L mol⁻¹ s⁻¹; distances in nm, µm, mm, cm as the scale calls
  for; times in µs, ms, s, h as the scale calls for.
- **Temperatures as stored.** Water's viscosity at 298.15 K and 310.15 K and on a 5 K grid from 275 to
  370 K; water's self-diffusion at 25 °C and 30 °C (the 37 °C row is not usable, flag N3); O<sub>2</sub> in water
  at 25 °C; glutamate at 37 °C (free) and in the cleft (temperature as the source gives it: the entry does
  not state one for the cleft value; say "at body temperature" only if the source says so); **GFP's
  temperature is not stated** (flag N6). Never print a temperature the registry does not hold.
- **Measured against computed.** Diffusion coefficients and viscosities are measured; times from
  ⟨*x*²⟩ = 2*Dt*, Stokes–Einstein radii and *k*<sub>d</sub> are computed; captions and text say which. Profiles
  are computed from the Gaussian solution, "computed for a diffusion coefficient of …".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **2.5** (`sec-ch02-dependence`) introduced the partial derivative ("the slope of a function of several
  variables with respect to one of them"); your Math note 2 cites it and adds only what a partial
  differential equation is.
- **1.4** (`sec-ch01-vdw`) used the second derivative (negative at a maximum, positive at a minimum); your
  Math note 1 cites it in a clause and adds the reading as curvature.
- **1.2** (`sec-ch01-speeds`): the mean speed of a molecule depends only on its mass and the temperature,
  in a liquid as in a gas (classical result; say "the same distribution of speeds as in a gas" in a clause,
  citing 1.2); use it in the misconception, not as a new derivation.
- **7.x**: osmosis and colligative properties are equilibrium topics (7.3); do not discuss membranes or
  osmotic flow.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) covers
derivatives and the exponential; Section 0.3 (`sec-ch00-estimates`) estimates. You may cite one of them
once; never its content.

**What Chapters 10–12 will establish** (written in parallel; cite only by section label): 10.3: the
H⁺ + OH⁻ constant at 25 °C. 11.1: the solvent cage and encounters; that a reaction which succeeds at almost
every encounter is diffusion controlled; the ceiling for neutral molecules in water at 25 °C, about
7 × 10⁹ L mol⁻¹ s⁻¹, computed there without the formula, "derived in Section 12.2". 11.2: carbonic anhydrase
II's *k*<sub>cat</sub>/*K*<sub>M</sub> = 1.5 × 10⁸ L mol⁻¹ s⁻¹, about 50 times below the ceiling. 12.1: *J*<sub>B</sub> =
−*D* d*c*<sub>B</sub>/d*x*, the term diffusion coefficient, the sign of a flux, self-diffusion in gases, the viscosity of
gases rising with temperature.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
- 2.5 (`sec-ch02-dependence`): "In a real substance $U$ and $H$ depend on volume and pressure as well as on
  temperature, and a throttled real gas changes its temperature because its enthalpy depends on
  pressure." (Only for the partial derivative it introduced.)
- 8.3 (`sec-ch08-solution`): "Acid constants, solubility products, and the Gibbs energy of ATP hydrolysis
  all follow from $\Delta_\mathrm{r}G^\circ=-RT\ln K$ written with activities; a cell runs on its distance
  from equilibrium." (Only if you mention pH.)

**After this section (forward links).** None: this section closes Part II. You **deliver** 11.1's pointer
(the encounter ceiling derived here: say so in a clause, "the ceiling quoted in Section 11.1") and 12.1's
possible pointer (how a concentration profile changes in time). No pointers to Parts III–V.

## 3. Prerequisites the reader brings

General chemistry: diffusion as a word; viscosity as "thickness" of a liquid. Biology at the level of a
chemistry major: cells, capillaries, synapses, neurotransmitters, proteins (GFP named, explained in a
clause). Calculus: derivatives, second derivatives, exponentials, the chain rule (Chapter 0 is the
refresher). Chapters 1–2: the Maxwell–Boltzmann distribution (1.2), the second derivative at a maximum
(1.4), partial derivatives (2.5). Chapters 10–11 (parallel): rate constants of second-order reactions, the
encounter ceiling, H⁺ + OH⁻, carbonic anhydrase. Section 12.1 (parallel): flux, gradient, Fick's first law,
*D*.

## 4. Notation (`spec/notation.md`)

**Listed:** ***D*** diffusion coefficient, ***η*** viscosity (§4); ***c*<sub>B</sub> or [B]** (§3); ***T***,
***p***, ***V*** (§3); ***k*<sub>B</sub>, *R*, *N*<sub>A</sub>** (§2); ***k*** rate constant (§4); *v*<sub>mean</sub> as
1.2 writes it; ***∂*** partial derivatives as 2.5 writes them.

**Not in notation.md; use these forms and list them in your note** (both Chapter 12 writers use the same
forms; the chapter reader collects one batch in the format of `spec/notation.md` §9; the outline's
Decision 7 names *J* and *k*<sub>d</sub>):

- ***J*<sub>B</sub>**, the flux of B (12.1's form).
- ***c*<sub>B</sub>(*x*, *t*)**, the concentration of B at position *x* and time *t* (never a bare *c*, the speed
  of light). For the Gaussian, write the profile relative to its center, *c*<sub>B</sub>(*x*, *t*)/*c*<sub>B</sub>(0, *t*)
  = exp(−*x*²/4*Dt*), and say in words that the center value falls as 1/*t*<sup>1/2</sup> because the amount is
  fixed; this avoids a symbol for the amount per unit area. If you need it, propose one in your note.
- **⟨*x*²⟩** (`\langle x^2\rangle`), the mean square displacement along one direction;
  ***x*<sub>rms</sub>** = ⟨*x*²⟩<sup>1/2</sup> (`x_\mathrm{rms}`), the root-mean-square displacement, which is also the
  width of the Gaussian, (2*Dt*)<sup>1/2</sup> (no separate width symbol: not *σ*, which is the collision
  cross-section of 1.2 and 11.1, and not *s*). In three dimensions ⟨*r*²⟩ = 6*Dt* (one sentence).
- **Random walk:** step length *l* (italic; propose; *l* is a quantum number only in Part III), a number of
  steps *N* (say once that *N* counts steps here, not molecules), a time per step Δ*t* (10.3's symbol, a
  different chapter).
- ***r*<sub>A</sub>** (`r_\mathrm{A}`), the radius of a molecule or particle A in the Stokes–Einstein relation
  (the hydrodynamic radius, term or plain words); ***d*<sub>AB</sub>** = *r*<sub>A</sub> + *r*<sub>B</sub>, the distance of
  centers at contact (the same meaning as 11.1's collision diameter of a pair, (*d*<sub>A</sub> + *d*<sub>B</sub>)/2:
  say so in a clause); ***D*<sub>AB</sub>** = *D*<sub>A</sub> + *D*<sub>B</sub>, the diffusion coefficient of their relative
  motion. **Never write *R* for a radius or a contact distance**: *R* is the gas constant, and *k*<sub>d</sub> =
  8*RT*/3*η* has it.
- ***k*<sub>d</sub>** (`k_\mathrm{d}`), the diffusion-controlled rate constant (the outline's symbol).
- **The drag on a moving particle** in words or as 6π*ηr*<sub>A</sub> times its speed; no friction-coefficient
  symbol (*f* is fugacity in Part I).

**Collisions:**

- ***v* speed against *v* rate (notation.md §8: never two in one section):** this section needs speeds (the
  drift of a particle under a force; *v*<sub>mean</sub> in the misconception), so it writes **no rate symbol
  *v***. Write the rate of an encounter-limited reaction as "the rate, *k*<sub>d</sub>[A][B]" or in words.
- ***D* against *D̃*:** *D* is diffusion only.
- ***R* gas constant against radii:** radii are *r*, contact distances *d*<sub>AB</sub>.
- ***σ*:** not used (see above).
- ***η* of a liquid against *η* of a gas (12.1):** the same quantity; say "the viscosity of the liquid".
- **Species A, B upright** as labels in *r*<sub>A</sub>, *D*<sub>AB</sub>, [A]; no italic *A* (the pre-exponential factor
  does not appear here).
- ***T* temperature and *t* time;** keep them apart in the Gaussian and the random walk (Δ*t*, *t*).
- **° only for standard states;** °C for everyday and body temperatures with kelvin alongside, following
  `spec/formatting.md` §7 (25 °C becomes 298 K; 37.0 °C would be 310.2 K: the stored 310.15 K viscosity is at
  37.0 °C exactly, so print "37.0 °C (310.15 K)" or "body temperature, 310.15 K" consistently).

**Terms** (`\term` once each): Fick's second law (or "diffusion equation", named once as the alternative),
random walk, mean square displacement, Stokes–Einstein relation, hydrodynamic radius (if used),
diffusion-controlled rate constant, encounter-limited (or "encounter-controlled") reaction if it reads
well. Do not `\term` diffusion coefficient, flux, Fick's first law (12.1), viscosity (12.1), solvent cage,
encounter, diffusion control (11.1), specificity constant (11.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 11 and 12 values are in the registry (merged 2026-11-13). Read **in full**
`work/ch11/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch11/flags_registry.json` (0 errors, 6 should-fix, 5 suggestions;
every finding concerns every section; decide in your script how to handle any that touch you, and say so
in your note). For orientation: N1 the Oregonator *k*<sub>4</sub>; N4 the FKN constants; N7–N9 suggestions on
the sugar and collision data. **Yours:**

- **N2 (should-fix):** carbonic anhydrase II's *k*<sub>cat</sub>/*K*<sub>M</sub> is about 50 times **below**
  *k*<sub>d</sub>, between one and two orders of magnitude; never "within an order of magnitude" (the
  registry's `derive` string says so: do not copy it).
- **N3 (should-fix): water's self-diffusion at 37 °C** (3.100 × 10⁻⁹ m² s⁻¹) is an extrapolation of
  unknown origin, about 2 percent above what Holz's own fit gives (3.04 × 10⁻⁹). **Do not use the 37 °C
  row.** Use 25 °C and 30 °C only; for body temperature, scale from 25 °C with Stokes–Einstein (*D* ∝ *T*/*η*,
  with the stored viscosities) and say that it is an estimate, or leave body temperature out.
- **N5 (should-fix):** the carbonic anhydrase values have no known pH or temperature; print none (cite
  11.2 for the number).
- **N6 (should-fix): GFP's measurement temperature is not stated.** A Stokes–Einstein radius from its *D*
  depends on the assumed temperature (2.82 nm at 298.15 K, 2.59 nm at 295 K, 3.78 nm at 310.15 K in the
  check). Either keep the GFP radius out of the text, or state the temperature you assume, as an
  assumption, beside the number. Optional: the full text of Swaminathan et al. (Biophys. J. 72, 1900 (1997))
  is free in PMC; if its Methods give the temperature and the saline, add them to SB's registry entry with
  the source and use them; say in your note.
- **N10 (suggestion): O<sub>2</sub> in water** (2120 µm² s⁻¹, from BioNumbers, primary not checked): round to two
  figures in the script, 2.1 × 10⁻⁹ m² s⁻¹, and never print four.

Your keys:

- **Water:** `species.H2O.viscosity_298K_1bar` (890.02 µPa s at 298.15 K), `viscosity_310K_1bar` (691.30 µPa s
  at 310.15 K), `viscosity_isobar_1bar` (*η* and *κ* of liquid water, 275–370 K in 5 K steps, 20 rows),
  `self_diffusion_holz` (2.299 and 2.597 × 10⁻⁹ m² s⁻¹ at 25 and 30 °C; ±1 percent; not the 37 °C row),
  `liquid_density_isotherm_298K` (for the volume per molecule, if you compare the Stokes–Einstein radius with
  the size of a water molecule; check the key's structure). Registry derive: Stokes–Einstein radius of a
  water molecule from its self-diffusion, *r* = *k*<sub>B</sub>*T*/(6π*ηD*) = 0.107 nm (stick); 0.160 nm with the
  slip boundary (4π instead of 6π; name it only if you explain it in a clause); rms displacement in 1 s,
  67.8 µm (one dimension).
- **Small solute:** `species.O2.diffusion_water_25C_bionumbers` (2.1 × 10⁻⁹ m² s⁻¹ after rounding). Registry
  derive: across 10 µm, 23.6 ms with four figures; with the rounded *D*, 24 ms (print what follows from the
  printed *D*); across 1 cm, about 6.6 h; across 1 m, years (script).
- **Protein:** `species.GFP_S65T.diffusion_saline_swaminathan` (8.7 × 10⁻⁷ cm² s⁻¹ = 8.7 × 10⁻¹¹ m² s⁻¹ in
  saline; in the cytoplasm of cultured cells the same method gave a viscosity relative to water of 3.2).
  Registry derive: across 10 µm, 0.57 s in water and 1.84 s in cytoplasm (*D*/3.2). Say "green fluorescent
  protein, a protein of about 27 kDa" once (the entry's own description); the factor 3.2 is the
  cytoplasm's apparent viscosity relative to water for this probe, measured in one cell type: hedge any
  generalization.
- **Synapse:** `materials.synaptic_cleft.glutamate_D_free_37C` (about 1.0 µm² ms⁻¹, printed "≈"),
  `glutamate_D_cleft` (0.33 µm² ms⁻¹, inside the cleft; the source cites an earlier measurement for it),
  `cleft_height_em` (15–25 nm, by electron microscopy). Registry derive: *t* = *x*²/(2*D*) = 0.61 µs for 20 nm
  with the cleft *D*; 0.34–0.95 µs over 15–25 nm; 0.20 µs for 20 nm with the free *D*. The registry note
  asks the numbers checker to confirm the quoted sentences; the check did (match). The one-dimensional
  formula fits a crossing from one membrane to the other (say why in a clause).
- **Encounter-limited reactions:** `kinetics.H_OH_recombination.k_25C_eigen` (1.4 × 10¹¹ L mol⁻¹ s⁻¹ at 25 °C;
  10.3's number, cite); `kinetics.carbonic_anhydrase_II.kcat_angeli` and `K_M_angeli` (11.2's numbers,
  cite; recompute *k*<sub>cat</sub>/*K*<sub>M</sub> = 1.5 × 10⁸). Registry derive: *k*<sub>d</sub> = 8*RT*/(3*η*) =
  7.43 × 10⁹ L mol⁻¹ s⁻¹ at 298.15 K and 9.95 × 10⁹ at 310.15 K; H⁺ + OH⁻ is 19 times faster than *k*<sub>d</sub>
  (the attraction between opposite charges and the transfer of protons along hydrogen-bonded water
  molecules, which moves H⁺ and OH⁻ faster than ordinary diffusion: hedge as the accepted explanation,
  without numbers the registry lacks); carbonic anhydrase 49 times slower (not every encounter meets the
  active site; hedged).
- **Constants:** `constants.k_B`, `constants.N_A`.

**Missing.** No glucose, sucrose or urea diffusion coefficients (no small organic solute besides
glutamate; no dye, so the opener's dye is represented by O<sub>2</sub>, a small molecule in water); no second
protein (lysozyme, BSA); no O<sub>2</sub> diffusion coefficient in tissue (the registry agent could not read the
primary source), so the In practice box uses water's value and says so; no capillary spacing or tissue
dimension; no fluorescence-quenching rate constant (so H⁺ + OH⁻ and carbonic anhydrase are the
encounter-limited examples); no water self-diffusion at 37 °C (flag N3). A value you need that is not there
is proposed in your note with its source and added to SB's registry with full source, never typed into the
text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s122-…}`
from `compute/ch12/ch12_02.py`. Values earlier chapters printed are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

1. **The second derivative as curvature**, at Fick's second law: ∂²*c*<sub>B</sub>/∂*x*² measures how the slope of
   the profile changes along *x*; where the profile bends upward (a dip) it is positive, where it bends
   downward (a hump) negative, and on a straight stretch zero (1.4 used the same signs at a minimum and a
   maximum: cite in a clause). So the equation says that a hump flattens, a dip fills, and a straight
   profile stays as it is. One to four sentences.
2. **A partial differential equation in words**, in the same place: *c*<sub>B</sub> depends on both *x* and *t*;
   ∂/∂*t* is the rate of change at a fixed place, ∂/∂*x* the slope at a fixed instant (2.5's partial
   derivative, cite); the equation ties the two, and its solution is a whole profile that changes in time,
   fixed by the starting profile. One to three sentences; no methods of solution.
3. **The Gaussian function and its width**, at the spreading profile: exp(−*x*²/2*w*²) is a bell centered at
   *x* = 0 that falls to about 61 percent of its peak at *x* = ±*w* and to about 14 percent at ±2*w* (from the
   script); here *w*² = 2*Dt*, so the width grows as the square root of time while the area under the
   profile, the amount, stays the same. One to four sentences. (*w* appears only inside the Math note to
   state the general shape; in the text use (2*Dt*)<sup>1/2</sup> or *x*<sub>rms</sub>; if a checker objects to *w*,
   write the general form with (2*Dt*)<sup>1/2</sup> directly.)

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (a kinetic-theory calculation and a figure with alt text and long description
through `\val`; the mean speed), `book/src/ch01_04.tex` (the second derivative at a maximum and a minimum),
`book/src/ch02_05.tex` (the Math note on partial derivatives), `book/src/ch07_03.tex` (a biological
application with numbers), `book/src/ch05_04.tex` (an In practice box), `book/src/ch04_03.tex` (a
Derivation box), their practice and solution files, and `book/compute/ch01/ch01_02.py`. The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9. Do not borrow the
voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch12_02.tex` | replace the placeholder; starts `\section{Diffusion in liquids and encounter-limited reactions}\label{sec-ch12-liquids}` (numbers as 12.2) |
| `SB/src/ch12_02_practice.tex` | `\practicegroup{sec-ch12-liquids}`, then `\practiceitem{prc-ch12-dif-…}{…}` and `\challengeitem{chl-ch12-dif-…}{…}` |
| `SB/src/ch12_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch12/ch12_02.py` | every number; writes `SB/compute/out/ch12_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch12_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch12/12-02/draft/writer_note.md` | your note |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P12.n and C12.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `dif-`: `eq-ch12-dif-…`, `fig-ch12-dif-…`,
`tab-ch12-dif-…`, `ex-ch12-dif-…`, `der-ch12-dif-…`, `prc-ch12-dif-…`, `chl-ch12-dif-…`. `\val` keys start
with `s122-`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do
not edit the chapter file `SB/src/ch12.tex`, the placeholder for 12.1, the opener, Chapters 0–11, the
style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`,
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s122/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch12\.S2|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s122/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s122/src/ch12_02.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener,
about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. Wide displays: Fick's second law with its partial derivatives, the Gaussian with its exponent, the
chain 4π*d*<sub>AB</sub>*D*<sub>AB</sub>*N*<sub>A</sub> → 8*RT*/3*η* and any line with numbers and units; set them as `align`
lines and check the 320 px reflow. Any table (for example diffusion coefficients and crossing times:
species, medium, *D*/(m² s⁻¹), distance, time) needs a marked header row, at most five or six columns, and
quantity-calculus headings; check that its numeric cells right-align in HTML. Check that MathML reads ∂,
⟨*x*²⟩, *x*<sub>rms</sub>, *k*<sub>d</sub>, µs and the fraction 8*RT*/3*η* sensibly. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Curvature drives change: Fick's second law, as text with a Derivation and Math notes 1 and 2.** Lead
  with a concrete case and a number: a thin layer of dissolved oxygen in still water spreads about 65 µm (rms) in
  a second but needs hours to spread a centimeter (script, with the rounded O<sub>2</sub> *D*; one dimension). Then
  the equation (`eq-ch12-dif-fick2`), its reading as "change in time equals curvature in space" (Math notes
  1 and 2), and the limiting case of a straight profile (steady flux, 12.1's situation, nothing changes).
- a **Derivation** (`der-ch12-dif-fick2`, "From a flux to a change in time"; may be skipped on a first
  reading). Assumptions first: diffusion along *x* only; *D* independent of concentration and position; no
  reaction. A thin slab between *x* and *x* + Δ*x* with area *A*: the amount in it changes by what flows in
  at *x* minus what flows out at *x* + Δ*x*; divide by *A*Δ*x* and let Δ*x* shrink; ∂*c*<sub>B</sub>/∂*t* =
  −∂*J*<sub>B</sub>/∂*x*; insert Fick's first law (12.1, cite) to obtain *D*∂²*c*<sub>B</sub>/∂*x*². Name the rule at
  each step (the definition of the derivative; constant *D* taken out). Units check at the end. If you use
  *A* for the area, it is defined in the box only.
- **The spreading Gaussian, as text with Math note 3 and Figure 1.** For a thin layer placed at *x* = 0 at
  *t* = 0, the solution is the Gaussian (`eq-ch12-dif-gauss`, written relative to its center, see §4); check
  by substitution in one sentence or leave the check to a Challenge; its width (2*Dt*)<sup>1/2</sup>; the center
  falls as *t*<sup>−1/2</sup>. Meaning: to spread twice as far takes four times as long. Notice that the profile
  never has a sharp edge: a few molecules are always far out (one clause, against a common picture of a
  front).
- **Distance grows as the square root of time: the random walk, as text.** The molecular picture: a
  molecule in a liquid is jostled by its neighbors and moves in steps of random direction; after *N* steps of
  length *l* in one dimension, the displacements add like a sum of random signs, the cross terms average to
  zero and ⟨*x*²⟩ = *Nl*² (show the two-line argument, or leave it to a Challenge); with *N* = *t*/Δ*t*,
  ⟨*x*²⟩ = 2*Dt* (`eq-ch12-dif-msd`) with *D* = *l*²/2Δ*t*, the same width as the Gaussian. In three
  dimensions ⟨*r*²⟩ = 6*Dt* (one sentence). Number: water's own molecules, from the measured self-diffusion
  at 25 °C, move about 68 µm (rms, one direction) in a second, while their mean speed is hundreds of meters
  per second (1.2's mean speed for water, computed). No step length for water: none is stored, and a guessed
  one would mislead.
- a **Common misconception** worded as the wrong idea: "Many students expect diffusion to be fast over any
  distance, because molecules move at hundreds of meters per second." Reply with the square law and three
  numbers for O<sub>2</sub> in water (script): across a cell-sized 10 µm in tens of milliseconds, across 1 cm in
  hours, across 1 m in years. The speed is high, but the direction changes at nearly every step, so the
  molecule mostly wanders back and forth. "Not X but rather Y" if it reads naturally.
- a **Worked example** (`ex-ch12-dif-synapse`): "How long does a neurotransmitter take to cross a synapse?"
  Glutamate, released on one side of a cleft 20 nm high (the middle of the measured 15–25 nm, said so), with
  the diffusion coefficient measured inside the cleft: *t* = *x*²/2*D* in µs (script), and the range for 15 and
  25 nm. What the student would ask: why one dimension? (The question is how long until a molecule reaches
  the opposite membrane, a distance along one axis.) Your turn: the same crossing with the free-solution
  value at 37 °C (answer in brackets: about 0.2 µs). At most one sentence after the box, saying that crossing
  the cleft takes under a microsecond; do not mention a millisecond at all (§1).
- **How viscosity slows a molecule: the Stokes–Einstein relation and the viscosity of liquids, as text
  with Figure 2.** The relation (`eq-ch12-dif-se`), *D* = *k*<sub>B</sub>*T*/(6π*ηr*<sub>A</sub>), stated as the balance of
  the random push of thermal motion against the drag a sphere of radius *r*<sub>A</sub> feels in a liquid of
  viscosity *η* (the drag force 6π*ηr*<sub>A</sub> times the speed; no derivation). Assumptions: a sphere much
  larger than the solvent molecules, the liquid sticking to its surface. Numbers: the radius it gives for a
  water molecule from water's own self-diffusion, about 0.11 nm (script), smaller than the radius of the
  volume a molecule occupies in the liquid (from the stored density, script): the relation stretches past
  its assumptions at molecular size (hedged); for a protein it works better (GFP, with flag N6's rule: no
  radius without a stated temperature). Viscosity of liquids: water's viscosity falls nearly sixfold between
  275 K and 370 K (script, from the stored isobar), the opposite of a gas (12.1, cite), because in a liquid a
  molecule must squeeze past its neighbors rather than carry momentum across a free path (hedged), so *D* of a
  solute rises steeply with temperature; one number: the 25 °C to 30 °C rise of water's self-diffusion against
  the Stokes–Einstein prediction *D* ∝ *T*/*η* (interpolate *η* at 303.15 K from the isobar, log-linear, and
  say so; or compare at the stored grid points only).
- **When meeting is the slow step: the diffusion-controlled rate constant, outlined, as text.** Picture:
  B is a sphere that reacts with every A that touches it; A molecules diffuse toward it from a solution of
  concentration [A], and at steady state the flux into the sphere of contact radius *d*<sub>AB</sub> is
  4π*d*<sub>AB</sub>*D*<sub>AB</sub>[A] (stated, as the result of Fick's first law around a sphere; "outlined" means
  this step is not derived); B moves too, so *D*<sub>AB</sub> = *D*<sub>A</sub> + *D*<sub>B</sub>; per mole, the rate constant is
  4π*d*<sub>AB</sub>*D*<sub>AB</sub>*N*<sub>A</sub> (`eq-ch12-dif-smol`). With Stokes–Einstein for both partners and equal
  radii, *r* cancels and *k*<sub>d</sub> = 8*RT*/3*η* (`eq-ch12-dif-kd`; show the three lines of algebra: *D*<sub>AB</sub> =
  2*k*<sub>B</sub>*T*/6π*ηr*, *d*<sub>AB</sub> = 2*r*, *k*<sub>B</sub>*N*<sub>A</sub> = *R*; units to L mol⁻¹ s⁻¹ with the factor
  10³ L m⁻³). Meaning: a bigger molecule moves more slowly but is a bigger target, and the two effects cancel;
  only the viscosity and the temperature remain. Numbers: *k*<sub>d</sub> in water at 25 °C, about
  7 × 10⁹ L mol⁻¹ s⁻¹, the ceiling 11.1 quoted (deliver its pointer in a clause), and at 37 °C, about 1 × 10¹⁰
  (script). Against it: H⁺ + OH⁻ (10.3's constant) runs 19 times faster (opposite charges attract, and protons
  pass along hydrogen-bonded water faster than ordinary diffusion; hedged); carbonic anhydrase (11.2's
  *k*<sub>cat</sub>/*K*<sub>M</sub>) about 50 times slower, flag N2 (only part of the enzyme's surface leads to reaction;
  hedged). Limits: unequal radii raise the encounter constant above 8*RT*/3*η* (a Challenge); charges change
  it in either direction (one clause, no formula).
- **Diffusion times in cells, as text** (may merge with the In practice box if the section runs long):
  green fluorescent protein crosses a 10 µm cell in about half a second in water and about three times longer
  in cytoplasm (script, with the hedged factor 3.2); O<sub>2</sub> in tens of milliseconds; a cell can rely on
  diffusion inside itself, not over millimeters.
- an **In practice** box (`\begin{practice}{…}`, for example "Why oxygen needs a bloodstream"): diffusion
  alone would bring oxygen 10 µm in tens of milliseconds but a centimeter only in hours (script, with the
  value in water: say that tissue values are not used here); hence every cell of a large animal must lie close
  to a capillary, and convection by the blood carries oxygen over the long distances (in words). Give the time
  for one or two stated distances (chosen, said to be illustrative) and no capillary spacing (none stored). No
  medical claims beyond this.

Box count: Derivation, Common misconception, Worked example, In practice, plus three Math notes; no two of
a type adjacent.

**History.** None needed, and no historical image. Names (Fick, Einstein, Stokes, Smoluchowski, Perrin)
only as the names of laws, or with a checked `history` entry for any statement about what they did.

Figures (two):

1. **A spreading bell** (`fig-ch12-dif-gauss`): *c*<sub>B</sub>(*x*, *t*) relative to the center value at the
   earliest time, against *x* in µm, for O<sub>2</sub> in water at three stated times spanning a factor of 100
   (for example 0.01 s, 0.1 s and 1 s, chosen), computed from the Gaussian solution with the rounded *D*; the
   width (2*Dt*)<sup>1/2</sup> marked on each curve. Message: tenfold more time spreads the profile only about
   threefold further, while its peak falls. Brand colors with distinct dash patterns; labels on the plot;
   "computed for a diffusion coefficient of …".
2. **Time grows with the square of distance** (`fig-ch12-dif-times`): the diffusion time *t* = *x*²/2*D* against
   distance on logarithmic axes from 10 nm to 1 m for glutamate in the synaptic cleft, O<sub>2</sub> in water and GFP
   in cytoplasm (three straight lines of slope 2), with markers at the cleft height, a cell (10 µm, chosen) and
   1 cm, and time-scale guides (1 µs, 1 s, 1 h, 1 year) as thin horizontal lines with labels. Message: crossing
   a synapse takes under a microsecond, crossing a cell a fraction of a second, and crossing a centimeter
   hours. Three series: the brand palette with fixed dash patterns (`spec/figures_and_accessibility.md` §3).
   The long description must give the key numbers in words.

A third figure (water's viscosity against temperature, from the stored isobar, with the gas trend of 12.1
for contrast) only if it carries a message the text cannot; prefer a Practice item.

Each figure with caption (finding first; "computed from the measured diffusion coefficients"), alt text and
long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the rms displacement of a water molecule in 1 ms and in 1 min at 25 °C,
and the time to wander 1 mm (Math skill: the square law); the time for O<sub>2</sub> to cross a stated distance in
water, and the distance it covers in the time of one heartbeat (chosen, said to be illustrative); the time for
GFP to cross a 10 µm cell in water and in cytoplasm; *k*<sub>d</sub> at 37.0 °C (310.15 K) against 25 °C, and which
factor, *T* or *η*, matters more; the ratio of H⁺ + OH⁻ to *k*<sub>d</sub>; the Stokes–Einstein radius of GFP at a
stated assumed temperature, with a sentence on why the assumption matters (flag N6); at what distance from a
thin layer of O<sub>2</sub> the concentration after 1 s is one tenth of the center value (Math skill: ln of the
Gaussian); ln *η* of water against 1/*T* from the stored isobar, read as an Arrhenius-like plot, with the
slope from the script (cite 10.4). Challenges 1–3, for example: show by substitution that the Gaussian
solves Fick's second law (Math skill: the chain rule and the product rule for ∂/∂*t* and ∂²/∂*x*²); derive
⟨*x*²⟩ = *Nl*² for a one-dimensional random walk and connect it with 2*Dt*; for a small molecule A meeting a
protein B ten times larger in radius, show from 4π*d*<sub>AB</sub>*D*<sub>AB</sub>*N*<sub>A</sub> and Stokes–Einstein that
*k* = (2*RT*/3*η*)(*r*<sub>A</sub> + *r*<sub>B</sub>)²/(*r*<sub>A</sub>*r*<sub>B</sub>), evaluate the factor relative to 8*RT*/3*η*,
and say what it means for an enzyme meeting a small substrate. Each with a full worked solution whose numbers
come from the compute script. Vary contexts (biology and medicine, the environment, the laboratory). Avoid
gas-phase transport (12.1), reaction mechanisms (Chapter 10), enzyme kinetics beyond the one comparison
(11.2), and membranes and osmosis (Chapter 7).

**Orchestrator note (2026-11-14):** Common misconception boxes open with "Some students …", never "Many students …", or another opener ("It is tempting to think that …"), varied within the chapter (spec/style_guide.md §9, editor-in-chief's decision 2026-11-13); where this packet suggests "Many students", the spec wins. Mole fraction: x_B is the general symbol (spec/notation.md, 2026-11-13).
