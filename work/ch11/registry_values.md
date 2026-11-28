# Chapters 11 and 12 registry values (Sections 11.1–11.3, 12.1–12.2)

Registry agent, 2026-11-13. All values are in the sandbox copy `sandboxes/r11/registry/data.json` with
full source, conditions, `added_by` and `retrieved: 2026-11-13`; this note lists them in short form.
48 entries were added (25 in `species`, 3 in `materials`, 20 in `kinetics`), with one new species key
(`GFP_S65T`; the other species entries are new properties of existing gases and water), one new
`materials` key (`synaptic_cleft`) and nine new `kinetics` keys. A
script compared every existing key with a copy taken before the edit: none was changed or removed. The
file was written with `tools/registry_json.py` `dump()` (re-dump byte-identical, LF endings), parses,
and loads through `book/compute/registry.py` (executed unchanged with its root pointed at the
sandbox). A trial `registry_json.py merge` into a copy of the current book registry adds 37 items
(new properties and new keys) with no conflicts.

**Conventions.** Kinetic and enzyme data go in the `kinetics` group (Chapter 10's conventions: one key
per reaction or process, gas-phase k in molecule units, Arrhenius parameters as `{"A", "E_over_R",
"T_range"}`); transport properties of pure substances go under `species`. Tables from one source are
stored as one table entry (a list of rows), never split into scalars, so each quantity has one key.
Values are copied as printed; where a unit is scaled in the source (10^-4 m2/s, b0 × 10^7) the `unit`
string says so, and SI conversions are in `derive`. `printed` keeps a value as typeset where JSON or a
unit change would alter it. Scanned PDFs (Svehla, Kestin, Boushehri, the Scholarpedia table image) were
read from page images at 2–4× zoom.

All checks: scratch script `r11_check.py` (python -I), reading the values through
`book/compute/registry.py`; R = k_B N_A, p° = 1 bar, 1 kcal = 4.184 kJ (`standards.cal_th`).

## 11.1 Energetic collisions and the activated complex

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.collision_parameters.lennard_jones_svehla | LJ σ and ε/k for H, H2, He, F, O, OH, O2, NO, Ar, CH4, N2, CO2, C2H4 (13 rows, with method codes) | σ 2.551–4.163 | Å; K | Svehla, NASA TR R-132 (1962), Table I(a), pp. 20–23 |
| kinetics.F_CH4.arrhenius_jpl | F + CH4 → HF + CH3, steric factor near 1 | A 1.6e-10, E/R 260, 139–423 K | cm3 molecule-1 s-1; K | JPL Evaluation 20 (2025), Table 1E, p. 1-194 |
| kinetics.F_CH4.k_298_jpl | same, 298 K | 6.7e-11 | cm3 molecule-1 s-1 | same |
| kinetics.F_H2.arrhenius_jpl | F + H2 → HF + H | A 1.4e-10, E/R 500, 77–765 K | same | same, p. 1-194 |
| kinetics.F_H2.k_298_jpl | same, 298 K | 2.6e-11 | cm3 molecule-1 s-1 | same |
| kinetics.OH_CH4.arrhenius_jpl | OH + CH4, steric factor far below 1 | A 2.45e-12, E/R 1775, 178–2025 K | same | JPL Evaluation 20, Table 1D, p. 1-95 |
| kinetics.OH_CH4.k_298_jpl | same, 298 K | 6.3e-15 | cm3 molecule-1 s-1 | same |
| kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden | Eyring data in solution: k(25 °C), Δ‡G, Δ‡H, TΔ‡S for sucrose, trehalose, glucose, fructose and two glycosides (6 rows) | sucrose: 5e-11; 31.4; 27.3; −4.1 | s-1; kcal mol-1 | Wolfenden and Yuan, JACS 130, 7548 (2008), Table 1 |
| species.N2, O2, Ar, He, CO2 .viscosity_298K_1bar (Ch. 1) | hard-sphere diameters from viscosity (Chapter 1 derive) | | | WebBook |
| kinetics.H_OH_recombination.k_25C_eigen (Ch. 10) | diffusion control, in words | 1.4e11 | L mol-1 s-1 | Eigen 1967 |

**Derivations checked.**
- Collision theory with Svehla σ (d_AB = (σ_A + σ_B)/2, A_coll = π d² (8k_BT/πμ)^½) at 298 K:
  A_coll = 3.03e-10 (F + CH4), 4.91e-10 (F + H2), 3.27e-10 (OH + CH4) cm3 molecule-1 s-1; steric factors
  P = A/A_coll = 0.53, 0.29 and 0.0075. Same target molecule (CH4): an F atom reacts on about half of
  the energetic collisions, OH on fewer than 1 in 100. k(298 K) from the JPL expressions: 6.69e-11,
  2.62e-11, 6.34e-15 (table 6.7e-11, 2.6e-11, 6.3e-15).
- Svehla's LJ σ for N2 (0.3798 nm) is larger than Chapter 1's hard-sphere d from viscosity (0.3702 nm):
  one set per table.
- Sucrose (Eyring, thermodynamic form): Δ‡H = 114.2 kJ mol-1, Δ‡S = −4.1 kcal mol-1/298.15 K =
  −57.5 J K-1 mol-1, Δ‡G = 131.4 kJ mol-1 (printed 31.4 kcal); k = (k_BT/h) exp(−Δ‡G/RT) = 6.0e-11 s-1
  against the printed 5e-11 (rounding of the kcal values); t1/2 = 439 years (text: 440).

## 11.2 How catalysts and enzymes lower the barrier

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.sucrose_hydrolysis.k_acid_30C_vyas | acid-catalyzed sucrose hydrolysis, rate = k[H+][sucrose], 30 °C | 4.0e-4 | L mol-1 s-1 | Vyas and Nidetzky, Biochemistry 62, 1953 (2023) (from Torres et al. 1994) |
| kinetics.sucrose_hydrolysis.Ea_acid_vyas | its activation energy (±2.0) | 99 | kJ mol-1 | same, Table 1 |
| kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden (11.1) | uncatalyzed rate, for rate enhancement | 5e-11 | s-1 | Wolfenden and Yuan 2008 |
| kinetics.glycoside_hydrolases.wolfenden_2008_table2 | kcat, K_m, kcat/K_m, k_non, proficiency for invertase (Michaelis and Menten's enzyme), trehalase, β-amylase | invertase: 1.0e4; 2.5e-2; 4.2e5 | s-1; mol L-1; L mol-1 s-1 | Wolfenden and Yuan 2008, Table 2 |
| kinetics.carbonic_anhydrase_II.kcat_angeli | human CA II, CO2 hydration, 25 °C | 1.4e6 | s-1 | Angeli et al., J. Enzyme Inhib. Med. Chem. 34, 1178 (2019), Table 1 |
| kinetics.carbonic_anhydrase_II.K_M_angeli | same | 9.3 | mmol L-1 | same |
| kinetics.dihydropteroate_synthase.venkatesan_2023_table1 | K_M(pABA), kcat, K_i of sulfamethoxazole (competitive) for E. coli DHPS and resistance enzymes Sul1–3 (6 rows), 37 °C, pH 7.5 | Ec DHPS: K_M 7.82, K_i 5.15 | µmol L-1 | Venkatesan et al., Nat. Commun. 14, 4031 (2023), Table 1 |
| kinetics.langmuir_zeolite_Y.ssl_parameters_azzan | single-site Langmuir n_sat, b0, −ΔU_b for CO2, N2, H2 on H–Y, Na–Y, NaTMA–Y (9 rows) | CO2/H–Y: 5.86; 370.44 (×1e-7); 23.31 | mol kg-1; bar-1; kJ mol-1 | Azzan et al., J. Chem. Eng. Data 68, 3512 (2023), Table 8 |
| materials.haber_bosch.* (Ch. 8, reuse) | operating 350–500 °C and 150–300 bar over iron, 176 Mt NH3 a-1, energy share, H2 source | | | Royal Society 2020 |
| species.NH3.janaf_gibbs_table (Ch. 8, reuse) | K of N2 + 3 H2 ⇌ 2 NH3 (catalyst leaves K unchanged) | | | JANAF |

**Derivations checked.**
- CA II: kcat/K_M = 1.4e6/9.3e-3 = 1.5e8 L mol-1 s-1; the diffusion limit 8RT/(3η) at 298.15 K
  (species.H2O.viscosity_298K_1bar) is 7.4e9 L mol-1 s-1, 49 times larger (the textbook "near the
  diffusion limit" is within two orders of magnitude here; real encounter rates also depend on size and
  charge).
- Invertase: kcat/K_m = 1.0e4/2.5e-2 = 4.0e5 (printed 4.2e5, source rounding); trehalase 3.9e6, β-amylase
  2.0e7 (printed values reproduced); rate enhancement kcat/k_non = 2.0e14 (invertase); proficiency
  (kcat/K_m)/k_non = 8.0e15 (printed 8e15).
- Acid catalysis: k′ = k_acid[H+] = 4.0e-5 s-1 at pH 1 (t1/2 = 4.81 h); at pH 7 the paper's 4.0e-11 s-1,
  near the uncatalyzed 5e-11 s-1 at 25 °C.
- Sulfamethoxazole, competitive: K_M,app = K_M(1 + [I]/K_i) = 7.82 × (1 + 50/5.15) = 83.7 µM at 50 µM SMX;
  Sul1 K_i/Ec K_i = 143 (the resistance mechanism). kcat/K_M(Ec, pABA) = 0.38/7.82 µM = 48.6 s-1 mM-1
  (printed 48.59).
- Langmuir, CO2 on H–Y at 298.15 K: b = b0 exp(−ΔU_b/RT) = 3.7044e-5 × exp(23310/(R × 298.15)) =
  0.449 bar-1; θ(1 bar) = 0.310, n = 1.82 mol kg-1; half coverage at 2.23 bar. N2 on H–Y: b = 1.88e-3
  bar-1 (Henry regime at 1 bar). The paper says this simple model fits CO2 on H–Y and N2, H2 on all three
  zeolites well, CO2 on Na–Y poorly near saturation.

## 11.3 Oscillating reactions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| kinetics.BZ_reaction.recipe_songsaeng | batch BZ recipe (final): H2SO4 0.9, KBrO3 0.077, KBr 0.020, malonic acid 0.100, Ce(NH4)2(NO3)6 0.008, ferroin 0.05% w/v | | mol L-1 | Songsaeng, Goddard and Gupta, RSC Adv. 13, 30002 (2023), Sect. 2.3 |
| kinetics.BZ_reaction.period_stirred_songsaeng | period, stirred 3 mL vial (±0.017) | 1.143 | min | same, Sect. 3.1 |
| kinetics.BZ_reaction.period_unstirred_songsaeng | period, unstirred vial (±0.006) | 0.894 | min | same |
| kinetics.BZ_reaction.fkn_rate_constants_field | FKN steps R1–R6 (with R5a), forward and reverse rate constants | e.g. k_R2 3e6 M-2 s-1, k_R5 42 M-2 s-1 | as printed | Field, Scholarpedia 2(5), 1386 (2007), Table 1 |
| kinetics.BZ_reaction.oregonator_parameters_field | Oregonator model values: A = 0.06, B = 0.02, [H+] = 0.8 M, k1–k4, kc = 1, f = 1, ε, ε′, q, x0 = y0 = z0 = 1 | | as printed | same, Dynamic Equations and Fig. 2 caption |

**Derivations checked.**
- Oregonator rate constants from the FKN table at [H+] = 0.8 M: k1 = k_R3[H+]² = 1.28, k2 = k_R2[H+] =
  2.4e6, k3 = k_R5[H+] = 33.6, k4 = k_R4[H+] = 2400 (all reproduce the printed values). Scaled
  parameters: ε = k_cB/(k3A) = 9.92e-3 (printed 9.90e-3), ε′ = 1.98e-5, q = 7.62e-5; time unit
  1/(k_cB) = 50 s.
- BZ period: 1/(0.875 min-1) = 1.143 min = 68.6 s (stirred).
- Lotka–Volterra and Brusselator: model parameters only; nothing stored (store the writer's parameter
  choices as model values if asked).

## 12.1 Fluxes driven by gradients in gases

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.{N2,O2,Ar,He,CO2}.thermal_conductivity_298K_1bar | κ at 298.15 K, 1 bar | 0.025834682; 0.026339839; 0.017745133; 0.15530795; 0.016631825 | W m-1 K-1 | NIST WebBook fluid (Lemmon and Jacobsen 2004; Hands and Arp 1981; Huber et al. 2016) |
| species.{N2,O2,Ar,He,CO2}.viscosity_298K_1bar (Ch. 1, reuse) | η at 298.15 K, 1 bar (same WebBook rows) | 17.804568 (N2) | µPa s | WebBook |
| species.{N2,Ar,He}.transport_isobar_1bar | ρ, η, κ at 1 bar, 200–700 K in 50 K steps (11 rows) | N2 300 K: 17.889921 µPa s, 0.025968247 W m-1 K-1 | K; mol L-1; µPa s; W m-1 K-1 | WebBook fluid |
| species.{N2,Ar,He}.transport_isotherm_298K | ρ, η, κ at 298.15 K, 0–50 bar in 5 bar steps (11 rows) | N2: η 17.791606 → 18.648392 | bar; mol L-1; µPa s; W m-1 K-1 | WebBook fluid |
| species.Ar.self_diffusion_300K_1atm | self-diffusion, 300 K, 1.01325 bar (±0.7%) | 1.839e-5 | m2 s-1 | Kestin et al., JPCRD 13, 229 (1984), Table 3 |
| species.N2.self_diffusion_300K_1atm | same (±1.0%) | 2.146e-5 | m2 s-1 | Boushehri et al., JPCRD 16, 445 (1987), Table 1 |
| species.He.diffusion_3He_4He_300K_1atm | helium table's D column, read as 3He–4He interdiffusion (see Missing) | 1.82e-4 | m2 s-1 | Kestin et al. 1984, Table 1 |
| species.{He,Ar,N2}.viscosity_300K_kestin | η from the same table rows | 20.04; 22.83; 18.02 | µPa s | Kestin 1984; Boushehri 1987 |
| species.{He,Ar}.thermal_conductivity_300K_kestin | λ from the same rows | 156.66; 17.83 | mW m-1 K-1 | Kestin 1984 |
| kinetics.collision_parameters.lennard_jones_svehla (11.1) | σ for mean free paths | | Å | Svehla 1962 |

One source per table: for a one-source η–κ–D table use the Kestin rows (He, Ar: η, λ, D; N2 has no λ in
Boushehri et al.), or the WebBook 300 K rows for η and κ with D from Kestin, saying so.

**Derivations checked.**
- Schmidt number ρD/η from the Kestin rows (ρ = pM/RT at 1 atm, 300 K): Ar 1.307, N2 1.355 (Chapman–Enskog
  theory about 1.3); He 1.477 (see Missing). D at 1 bar = 1.01325 × D(1 atm): Ar 1.863e-5, N2 2.174e-5,
  He 1.844e-4 m2 s-1.
- Monatomic gases, Eucken check λm/(k_B η) (Chapman–Enskog 15/4 = 3.75): He 3.763, Ar 3.752.
- Kestin η against WebBook at 300 K: He 20.04 vs 19.930, Ar 22.83 vs 22.741, N2 18.02 vs 17.890 µPa s
  (within 0.7%).
- Elementary estimate D = v̄λ/3 with λ = k_BT/(√2 πσ²p), Svehla σ, 300 K, 1 bar: Ar 9.88e-6, N2 1.03e-5,
  He 6.02e-5 m2 s-1, about half the measured values (the factor the section discusses).
- Pressure: η(50 bar)/η(0) = 1.048 (N2), 1.050 (Ar), 1.009 (He) while the density rises from 0 to about
  2 mol L-1. Temperature: least-squares exponent of η ∝ T^n over 200–700 K: N2 0.741, Ar 0.795, He 0.690
  (hard spheres: 0.5).

## 12.2 Diffusion in liquids and encounter-limited reactions

| Registry path | What | Value | Unit | Source (short) |
| --- | --- | --- | --- | --- |
| species.H2O.self_diffusion_holz | water self-diffusion at 25, 30, 37 (extrapolated) °C | 2.299; 2.597; 3.100 | 10^-9 m2 s-1 | Holz, Heil and Sacco, PCCP 2, 4740 (2000), as reproduced in Maneval et al., J. Phys. Chem. B 127, 5055 (2023), Table 1 |
| species.H2O.viscosity_298K_1bar | η of water, 298.15 K, 1 bar | 890.02267 | µPa s | WebBook fluid (IAPWS 2008) |
| species.H2O.viscosity_310K_1bar | η of water, 310.15 K (37.0 °C) | 691.30346 | µPa s | same |
| species.H2O.viscosity_isobar_1bar | η and κ of liquid water, 275–370 K in 5 K steps (20 rows) | | K; µPa s; W m-1 K-1 | same |
| species.O2.diffusion_water_25C_bionumbers | O2 in water, 25 °C | 2120 | µm2 s-1 | BioNumbers BNID 115123 (primary: Jordan et al. 1956; MacDougall and McCabe 1967) |
| species.GFP_S65T.diffusion_saline_swaminathan | a protein (GFP, about 27 kDa) in saline; cytoplasm/water relative viscosity 3.2 in conditions | 8.7e-7 | cm2 s-1 | Swaminathan, Hoang and Verkman, Biophys. J. 72, 1900 (1997), abstract |
| materials.synaptic_cleft.glutamate_D_free_37C | glutamate in free solution, 37 °C, "≈" | 1.0 | µm2 ms-1 | Savtchenko and Rusakov, PNAS 104, 1823 (2007), App. 5 |
| materials.synaptic_cleft.glutamate_D_cleft | glutamate inside the cleft | 0.33 | µm2 ms-1 | same, Results (citing Nielsen et al. 2004) |
| materials.synaptic_cleft.cleft_height_em | cleft height by electron microscopy | 15–25 | nm | same, Results and Discussion |
| kinetics.H_OH_recombination.k_25C_eigen (Ch. 10, reuse) | H+ + OH−, diffusion-controlled | 1.4e11 | L mol-1 s-1 | Eigen 1967 |

**Derivations checked.**
- k_d = 8RT/(3η) = 7.43e9 L mol-1 s-1 at 298.15 K and 9.95e9 at 310.15 K; H+ + OH− is 19 times faster
  (charge attraction and proton hopping; the section can say so).
- Stokes–Einstein: water molecule r = k_BT/(6πηD) = 0.107 nm (stick), 0.160 nm (slip); GFP r = 2.82 nm at
  298.15 K (the GFP temperature is not stated in the abstract).
- Random walk ⟨x²⟩ = 2Dt: water rms displacement 67.8 µm in 1 s; O2 across 10 µm 23.6 ms; GFP across 10 µm
  0.57 s in water, 1.84 s in cytoplasm (D/3.2 = 2.72e-7 cm2 s-1).
- Glutamate across the cleft, t = x²/(2D): 0.61 µs for 20 nm with D = 0.33 µm2 ms-1 (0.34–0.95 µs for
  15–25 nm; 0.20 µs with the free D). **The Chapter 12 opener idea "a neurotransmitter crosses a synapse in
  about a millisecond" does not follow from diffusion:** crossing takes under a microsecond; the
  millisecond scale of synaptic transmission comes from release and receptor kinetics. The writer should
  not attribute the millisecond to diffusion across the cleft.

## Missing or uncertain

- **Helium self-diffusion:** Kestin et al. validate helium diffusion only against 3He–4He binary data
  (deviation plot D5), and the table's ρD/η (1.48) is 8–13% above Ar and N2, as expected for 3He–4He
  interdiffusion (mass factor 1.08). The value is stored as `diffusion_3He_4He_300K_1atm`; no source for
  pure 4He self-diffusion was found. Use Ar and N2 for the D comparison, or show He with this caveat.
- **Erratum to Boushehri et al. 1987** (JPCRD 17, 255 (1988)) exists and was not read (publisher copy
  refused automated access); its content is unknown. The N2 and CO tables share η and D by construction
  (same potential, stated in the paper).
- **Collision diameter of O3:** not in Svehla's table, so the classic "far below 1" alkene + O3 example
  (JPL: O3 + C2H4, A = 1.2e-14) cannot be compared with collision theory from one source; OH + CH4
  (P = 0.0075) is the low example instead. Svehla's σ for H, F, O, OH are estimates (methods 2, 13, 16),
  not fits to data on those species; Svehla is a NASA technical report, not a journal paper.
- **Self-diffusion of water:** the primary paper (Holz et al. 2000, PCCP) refused automated access; the
  value is taken from an open CC BY paper that reproduces Holz's table with citation. The 37 °C value is
  marked extrapolated there.
- **O2 diffusion in water:** taken from BioNumbers; neither primary paper (Jordan et al. 1956;
  MacDougall and McCabe 1967) is open, and the BioNumbers range field is the only printed value.
  **Oxygen diffusion in tissue** (MacDougall and McCabe give tissue values) was not stored for the same
  reason.
- **Small solutes other than O2 and glutamate** (glucose, sucrose, urea in water): no open primary source
  found; the CRC Handbook table was not available to read. **A second protein** (lysozyme, BSA): not
  stored; GFP is the protein example.
- **Fluorescence quenching rate constant in solution:** no open paper with a clean, conditions-stated
  bimolecular quenching constant was found; H+ + OH− (Chapter 10) and CA II kcat/K_M are the
  encounter-limited examples. A search hit (Ru(bpy)3 2+ + O2 in water, glycerol, ethylene glycol,
  J. Fluoresc. 2012) was not checked for open access.
- **BZ temperature:** Songsaeng et al. do not state the temperature (laboratory conditions), and the recipe
  uses cerium and ferroin together. A cerium-only recipe at 30 °C with period 39.0 s exists (Molecules 30,
  3210 (2025), open), but it gives stock concentrations whose final values after mixing are ambiguous;
  not stored. No historical BZ image was sought.
- **Michaelis–Menten data set for fitting** (initial rates at several [S]): not stored. Johnson and Goody's
  translation of the 1913 paper (Biochemistry 50, 8264 (2011), free in PMC) reproduces Michaelis and
  Menten's progress-curve table (sucrose 20.8–333 mM) and their K_S = 16.7 mM; it could be added if the
  writer wants a historical fit.
- **Acid-catalyzed rate constant:** the stored k_acid (sucrose, 30 °C) is calculated by Vyas and Nidetzky
  from Torres et al. 1994 (not open); no direct open measurement found. **CA II** kcat and K_M are the
  literature values quoted in an open 2019 paper (from a review), not a new measurement; the assay pH of
  the quoted values is not given.
- **Wolfenden Table 1 vs text for glucose:** the table's TΔ‡S = −2.5 kcal mol-1 (Δ‡S = −8.4 cal K-1
  mol-1) disagrees with the text's Δ‡S = −0.4 cal deg-1 mol-1; flagged in the entry. Invertase kcat/K_m is
  printed 4.2e5 while kcat/K_m from the printed kcat and K_m is 4.0e5.
- **Glutamate and cleft values** were read from the PNAS full text through a web-page extraction (Europe
  PMC has no XML for this article); the numbers checker should confirm the quoted sentences.
- **Haber–Bosch catalyst:** no new data; reuse Chapter 8's `materials.haber_bosch` (temperature, pressure,
  production, energy share) and `species.NH3.janaf_gibbs_table`. No activation energy over iron was
  sought.

## New keys (for the merge)

New species key: `GFP_S65T` (with `_name`). New materials key: `synaptic_cleft` (with `_name`).
New kinetics keys (each with `_name`): `collision_parameters`, `F_CH4`, `F_H2`, `sucrose_hydrolysis`,
`glycoside_hydrolases`, `carbonic_anhydrase_II`, `dihydropteroate_synthase`, `langmuir_zeolite_Y`,
`BZ_reaction`.

Properties:
- species.N2: thermal_conductivity_298K_1bar, transport_isobar_1bar, transport_isotherm_298K,
  self_diffusion_300K_1atm, viscosity_300K_kestin
- species.Ar: thermal_conductivity_298K_1bar, transport_isobar_1bar, transport_isotherm_298K,
  self_diffusion_300K_1atm, viscosity_300K_kestin, thermal_conductivity_300K_kestin
- species.He: thermal_conductivity_298K_1bar, transport_isobar_1bar, transport_isotherm_298K,
  diffusion_3He_4He_300K_1atm, viscosity_300K_kestin, thermal_conductivity_300K_kestin
- species.O2: thermal_conductivity_298K_1bar, diffusion_water_25C_bionumbers
- species.CO2: thermal_conductivity_298K_1bar
- species.H2O: viscosity_298K_1bar, viscosity_310K_1bar, viscosity_isobar_1bar, self_diffusion_holz
- species.GFP_S65T: diffusion_saline_swaminathan
- materials.synaptic_cleft: glutamate_D_free_37C, glutamate_D_cleft, cleft_height_em
- kinetics.collision_parameters: lennard_jones_svehla
- kinetics.F_CH4: arrhenius_jpl, k_298_jpl
- kinetics.F_H2: arrhenius_jpl, k_298_jpl
- kinetics.OH_CH4 (existing key): arrhenius_jpl, k_298_jpl
- kinetics.sucrose_hydrolysis: uncatalyzed_wolfenden, k_acid_30C_vyas, Ea_acid_vyas
- kinetics.glycoside_hydrolases: wolfenden_2008_table2
- kinetics.carbonic_anhydrase_II: kcat_angeli, K_M_angeli
- kinetics.dihydropteroate_synthase: venkatesan_2023_table1
- kinetics.langmuir_zeolite_Y: ssl_parameters_azzan
- kinetics.BZ_reaction: recipe_songsaeng, period_stirred_songsaeng, period_unstirred_songsaeng,
  fkn_rate_constants_field, oregonator_parameters_field

`tools/registry_json.py merge` (trial into a copy of the book registry, 2026-11-13): 37 items added
(whole new keys plus new properties of existing species and of kinetics.OH_CH4), no conflicts.
