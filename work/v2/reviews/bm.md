# Reviews of v1: Back matter (answers, solutions, data, credits, index)

Items assigned here: 35 (OS comments first, then GPT in ID order). Reviewer wording is verbatim.

### OS [148] — n/a

Locator: P. 505 (assignment uncertain)

[148] P. 505: Do we require the indent before the opening "This part of the book"? Also a small vertical space before the "Substances" heading is needed. Also a slightly larger vert space between the different substance would make things easier/nicer.

### OS [149] — n/a

Locator: Table D.5

[149] Table D.5: Would it makes sense to note the groundstate term symbols or would it break with the overall registry idea?

### OS [150] — n/a

Locator: P. 527 (assignment uncertain)

[150] P. 527: Add a small vert space before the first entry (currently Archer). Also for the sources: how will this url's (non doi) hold up? should we add one last access date in opening description with a final check of all url's?

### OS [151] — n/a

Locator: How do you feel about adding a few conceptual questions per Chapter (to the problems (assignment uncertain)

[151] How do you feel about adding a few conceptual questions per Chapter (to the problems/challenges). If yes, preface might need to be updated slightly too. Let's discuss.

### PC-076 (suggestion) — n/a

Locator: Table D.4 in Comparison tables (source anchors tab-data-diatomic)

**Section** Data  
**Category** table placement

> Spectroscopic constants of diatomic molecules in their electronic ground states

**Evidence**

Table D.4 floats on its own in the vertical center of PDF p. 537 (printed 525), with large blank areas above and below it. PDF p. 536 has two comparison tables and a large fixed spacing between them. PDF p. 538 has the last comparison table. See A04 item 3.

**Proposed correction**

Let the print comparison tables stack from the top at normal caption and table gaps and share a page when their combined height permits. If D.4 still needs a separate page, top-align it with a continuing Comparison tables heading. Apply to the generated Data template and retain captions, labels and notes.

### PC-077 (should-fix) — n/a

Locator: Table D.5 (source anchors tab-data-ie)

**Section** Data  
**Category** scientific clarity

> the energy rises across each period

**Evidence**

The caption on PDF p. 538 (printed 526) gives an absolute claim. Its own table gives Be 9.323 and B 8.298 eV, and N 14.534 and O 13.618 eV. Source `book/compute/make_data.py`; see A04 item 4.

**Proposed correction**

Use ‘First ionization energies of selected atoms in order of atomic number. Ionization energies generally rise across a period and drop at the start of the next. Compare Be with B and N with O for two exceptions discussed in Chapter 18.’

### PC-204 (suggestion) — n/a

Locator: C card and Table D.1 graphite entries (source anchors tab-data-thermo)
Also: ch05

**Section** Data and §5.3  
**Category** phase and reference-state clarity

> C carbon atom

**Evidence**

PDF p. 518 (printed 506) labels the shared gas/solid card “C carbon atom” and gives solid entropy and molar volume as S°ₘ(s) and Vₘ(s). Table D.1, PDF p. 535 (523), calls the reference-state row “C(s)” while explicitly naming diamond. The generic solid entries refer specifically to graphite in registry species.C.S_298_s and Vm_298_s. In §5.3, PDF p. 110 (98), the pressure correction uses 5.298 cm³ mol⁻¹ for graphite and 3.417 cm³ mol⁻¹ for diamond, so the allotrope determines the input and the sign of the difference. See USGS Bulletin 2131 and the NIST CCCBDB reference-state list.

**Proposed correction**

Change the shared card heading to “C carbon”. Label the graphite entries “S°ₘ(s, graphite)” and “Vₘ(s, graphite)” and name the same allotrope in D.1. Preserve the distinction from C(g) and C(s, diamond).

### PC-206 (should-fix) — n/a

Locator: CO₂, N₂ and O₂ cards, Henry’s law entries (source anchors tab-ch07-idl-henry)
Also: ch07

**Section** Data and §7.2  
**Category** quantity basis and temperature metadata

> Henry’s law solubility in water

**Evidence**

PDF pp. 520, 531–532 (printed 508, 519–520) give Sander’s amount-concentration/partial-pressure solubility in mol m⁻³ Pa⁻¹ without its exact temperature or a named symbol. §7.2 Table 7.1, PDF p. 144 (132), uses the pressure/mole-fraction constant K_H in bar at 298.15 K. Following Eq. 7.13 with the card number directly fails the unit check. For CO₂, 55.34 mol L⁻¹ divided by 0.00034 mol m⁻³ Pa⁻¹ gives 1.63×10³ bar after unit conversion, reproducing Table 7.1. Registry henry_solubility_sander states pure water at 298.15 K, and the CO₂ value counts dissolved molecular CO₂ only. See Sander (2023), Table 1 and §2.4. Source locators for the ranked entry: tab-ch07-idl-henry.

**Proposed correction**

Label the row “Henry solubility Hₛᶜᵖ = c/p (pure water, 298.15 K).” Add a note for these rows “For Eq. 7.13, K_H ≈ c_water/Hₛᶜᵖ in the dilute limit. Use consistent concentration units and convert the resulting pressure to bar.” For CO₂ add “Dissolved CO₂ molecules only.”

### PC-207 (should-fix) — n/a

Locator: Table D.3 caption and standard-pressure note (source anchors tab-data-potentials)
Also: ch09

**Section** Data and §9.1  
**Category** source attribution and reference pressure

> The compilation uses a standard pressure of one atmosphere for gases

**Evidence**

PDF p. 536 (printed 524) leaves “The compilation” unnamed. Bratsch is absent from the Sources list on pp. 539–542 (527–530). The registry materials.standard_electrode_potentials.bratsch_table identifies Bratsch 1989, Table 1, with 1 atm gas fugacity and ideal solute standard states at unit molality. §9.1 before Eq. 9.2, PDF p. 183 (171), uses the book’s 1 bar convention. Combining Cl₂ reduction with hydrogen oxidation consumes one mole each of Cl₂ and H₂ per 2 mol electrons. The ideal-gas pressure contribution to the potential shift is −(RT/F) ln(1.01325) = −0.000338 V at 298.15 K, changing printed 1.3604 V to about 1.3601 V at four decimals. The note acknowledges the fourth-decimal effect but the table presents fourth-decimal data without a named source or the limits of its precision. See Bratsch pp. 1–2 and Table 1.

R24, Figure 9.2 fig-ch09-nrn-harned, PDF 188 (printed 176), book/src/ch09_02.tex:434–482; P9.15 prc-ch09-nrn-silver-entropy, PDF 193 (181), answer 567 (555), book/src/ch09_02_practice.tex:46–52; C9.4–C9.5, PDF 194 (182), book/src/ch09_02_practice.tex:53–74.. Exact anchor “each value lies 0.17 mV lower”. New locators and derivative check for PC-207. Bates–Bower corrected to dry H₂ at 1 atm. For the Harned reaction ΔE°(1 bar minus 1 atm)=−(RT/2F)ln(1.01325), giving −0.15492 mV at 273.15 K, −0.16910 at 298.15 K and −0.20880 at 368.15 K. The missing temperature dependence changes dE°/dT by −0.000567 mV/K and ΔrS° by −0.05472 J/(mol K), with an exact ideal-gas cancellation in ΔrH°. The HCl activity comparison depends on E−E°, in which the offset cancels. P9.15 uses Bratsch's 1-atm Ag⁺/Ag coefficient, which gives −95.424 J/(mol K) as printed to −95.4; converting the coefficient to the book's 1 bar convention gives −95.479 J/(mol K), or −95.5. Primary Bates–Bower https://nvlpubs.nist.gov/nistpubs/jres/53/jresv53n5p283_a1b.pdf and Bratsch https://srd.nist.gov/jpcrdreprint/1.555839.pdf. [Verification report](<Batch Reports/R24-Electrochemical Reference Data.md>)

**Proposed correction**

Add “Source values from Bratsch (1989), Table 1, at 298.15 K, with gas standard fugacity 1 atm and ideal aqueous solutes at unit molality.” Add Bratsch to Sources and retain the source precision in this appendix. State that the chapter’s 1-bar convention can change the last displayed digit and give the Cl₂ example if keeping the precision comparison. Attribute both E° and dE°/dT to Bratsch. Retain the existing PC-032 correction to the chapter’s separate fugacity definition.

R24 follow-up. Give the 0.17 mV offset at 298.15 K and say it scales with absolute temperature. State the 1 atm H₂ reference basis used for the Harned entropy calculation and the Bratsch slope in P9.15. Name the common source basis for C9.4–C9.5 and keep the current enthalpy and activity calculations.

### PC-208 (should-fix) — n/a

Locator: HBr spectroscopic rows and Table D.4 isotopologue and rotational-state basis (source anchors tab-data-diatomic)
Also: ch22

**Section** Data and §22.2  
**Category** isotopologue and quantity basis

> Rotational constant, B̃

**Evidence**

PDF p. 518 (printed 506) gives HBr 8.464884 cm⁻¹ and αₑ = 0.23328 cm⁻¹ without attaching ⁸¹Br to the spectroscopic rows. Table D.4, PDF p. 537 (525), says “HBr” and labels the final column B̃, using the footnote only for HI and O₂. §22.2 Table 22.2, PDF p. 427 (415), explicitly identifies H⁸¹Br and gives B̃₀ = 8.3482 cm⁻¹. At the chapter’s precision the card reproduces the result via 8.464884 − 0.23328/2 = 8.348244 cm⁻¹. Using the card value directly in the rigid-rotor first transition predicts 507.54 GHz rather than the B̃₀ prediction 500.55 GHz, before centrifugal distortion. Huber–Herzberg’s H⁸¹Br source also marks the HBr numbers as Dunham coefficients, with small corrections noted. Registry key species.HBr.diatomic_constants_X_huber_herzberg.

R11, Diatomic CCCBDB registry cards and the HBr card, frozen PDF p. 518 (printed 506), and Table 22.2 tab-ch22-rot-constants, p. 427 (415); book/registry/data.json and book/src/data.tex. Exact anchor “HBr hydrogen bromide”. The registry's common 'r_e or r_0' condition leaves the printed CCCBDB geometry basis unspecified. Direct species pages mark 1.275 Å for H³⁵Cl, 2.361 Å for ²³Na³⁵Cl, and 1.564 Å for ⁷Li¹⁹F as equilibrium distances. The alternative HBr evaluation gives 1.414433 Å, confirming the origin of the rounded 1.414 Å value as an equilibrium distance. CO, HF, HI and KCl also have explicit equilibrium notes on their species pages. The delivered Part IV table already distinguishes equilibrium and ground-vibrational distances. This adds the underlying geometry metadata to PC-208's rotational-basis correction. [Verification report](<Independent Verification/R11-Molecular Geometry and Electrical Data.md>)

**Proposed correction**

Name H⁸¹Br in D.4 and on the Huber–Herzberg rows in the HBr card. Label the D.4 column B̃ₑ with its existing HI/O₂ B̃₀ exceptions made explicit in the note. For the HBr row identify the tabulated Dunham coefficient and reference the source note if retaining all six decimals. Use the registry isotopologue field for other D.4 rows as available.

R11 follow-up. Update the inspected CCCBDB geometry conditions to equilibrium r_e and copy explicit isotope notes from the named species rows where present. Keep the chapter's separate derived r_0 values.

### PC-210 (suggestion) — n/a

Locator: CO₂ card, two 300 K isotherm entries (source anchors sec-ch05-fugacity)
Also: ch05

**Section** Data and §5.4  
**Category** data-series identification and provenance

> Isotherm 300 K

**Evidence**

PDF p. 520 (printed 508) shows two WebBook rows both called “Isotherm 300 K,” both used in §5.4 (PDF pp. 113–115, printed 101–103), with only 27 versus 28 rows distinguishing them in print. Registry isotherm_300K is a 1–600 bar pressure–amount-density series. isotherm_300K_hs starts at 0.01 bar, includes amount density, h and s, and inserts both coexisting phases at about 67.13 bar. These are distinct inputs if a student reproduces the reference enthalpy/entropy departure curve and needs its near-zero-pressure anchor. Both are outputs of the Span–Wagner reference EOS via the WebBook.

A37, Add to PC-210. N₂ cards, Chx5.Sx1.html#p114 and #p115, frozen PDF p. 531 (printed 519), book/src/data.tex:986,998; species.N2.isotherm_300K and isotherm_300K_hs. Exact anchor “Isotherm 300 K”. The two N₂ WebBook tables have the same name. The second carries enthalpy and entropy with a 0.01 bar reference, and the first carries density and phase. This is the N₂ counterpart to the same verified CO₂ collision already in PC-210. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Generate distinct descriptions, for example “300 K isotherm, density (1–600 bar)” and “300 K isotherm, density, h and s (0.01–600 bar).” Preserve phase flags in the exported series and point readers to the corresponding registry keys. Use “reference EOS” in the card provenance, consistent with PC-005.

A37 follow-up. Extend the PC-210 label pattern to N₂. Use 300 K isotherm, density and phase and 300 K isotherm, density, enthalpy and entropy (0.01–600 bar). Keep the registry keys and actual phase flags.

### PC-211 (suggestion) — n/a

Locator: Fig. 25.3 and Fig. 25.8 credits (source anchors fig-ch25-bol-grave, fig-ch25-trr-sphere)
Also: ch25

**Section** Image credits  
**Category** navigation

> Section 25.1 Grave of Ludwig Boltzmann

**Evidence**

PDF p. 622 (printed 610) identifies the last two images by section and description alone, while the preceding six include the figure numbers. The map gives Fig. 25.3 on PDF p. 477 and Fig. 25.8 on p. 484. `book/registry/images.json` has section-only `used_in` values for these photographs. See F01.

**Proposed correction**

Give the two registry entries reference-aware figure labels and regenerate the Image credits page with the numbers and existing attribution text.

### PC-225 (suggestion) — n/a

Locator: C10.14 and the shared Practice and Challenge label macros (source anchors chl-ch10-mec-ssa)
Also: ch10

**Section** Solutions  
**Category** navigation

> C10.14

**Evidence**

C10.14 chl-ch10-mec-ssa on PDF p. 222 (printed 210) has no link to its solution on p. 572 (560). Across the 90 pages containing exercise prompts there is no GoTo into the 79-page Solutions section. In the reverse direction all 922 labels have a working destination on the expected question page. Annotation 454139 on p. 572 links back to the question. PC-002 covers reaching the start of Solutions from the contents. The author’s formatting spec §10 deliberately moves the full solutions to a companion PDF after the short answers are complete. See A10.

A28, HTML Practice and Challenges and Solutions navigation, P1.1 and C10.14. Frozen PDF pp. 44, 222, 544 and 572 (printed 32, 210, 532 and 560). Source labels prc-ch01-ide-units and chl-ch10-mec-ssa. Exact anchor “Express each pressure in bar.”. A28 extends the existing PDF finding to the local matching HTML edition. All 922 Solutions backlinks resolve to the matching prompt ID and displayed problem number. No prompt block has a forward link to its solution or a solution disclosure. For example Ch1.Sx2.html#prc-ch01-ide-units has no link to Chx6.Sx2.html#p1, and Ch10.Sx2.html#chl-ch10-mec-ssa has no link to Chx6.Sx11.html#p49. The prompt sources are book/src/ch01_01_practice.tex:4 and book/src/ch10_05_practice.tex:94. The corresponding answer sources are book/src/ch01_01_solutions.tex:3 and book/src/ch10_05_solutions.tex:152. book/book_html.tex:81–90 emits only the answer-to-prompt hyperlink. book/opchemhtml.sty.ltxml:95–104 emits an anchored prompt with a plain problem number. [Verification report](<Batch Reports/A28-HTML Exercise and Navigation Paths.md>)

A49, P1.1 on HTML Ch1.Sx2.html, prc-ch01-ide-units, frozen PDF p.44 (printed32); corresponding solution backlink in the actual local browser. Exact anchor “Express each pressure in bar”. R10's actual Enter activation reaches the correct P1.1 prompt from its solution. R11 finds the practice page's forward solution route absent, corroborating PC-225 and A28's complete link census. Subsequent Tab from the returned prompt moves to the next actual link in document order. [Verification report](<Batch Reports/A49-Live Keyboard Routes.md>)

**Proposed correction**

When an answer or solution is in the same PDF, give it a named destination based on the existing problem label. Link the problem number or a short “Answer” link to it. Keep the existing return link from the back matter. Verify one round trip early in the book and one near the end after the answers split.

A28 follow-up. Give each answer a stable destination derived from its exercise source label. Place a short link such as ‘Solution for P1.1’ in the matching HTML prompt. Keep the existing reply link from answer to prompt and verify both directions after building.

A49 follow-up. Apply PC-225's forward solution links while preserving the working answer-to-question links.

### PC-356 (suggestion) — n/a

Locator: C₆H₁₂O₆ and C₁₂H₂₂O₁₁ cards, book/src/data.tex:376,432. Figure 7.5 (fig-ch07-col-freezing)
Also: ch07

**Section** Data / Substances and §7.3  
**Category** data lookup

> Osmotic virial

**Evidence**

Both cards on PDF p. 522 (printed 510) show a generic parameter set. Figure 7.5 and the adjacent discussion on p. 148 (136) use molality-based fits to freezing points. Registry species.C6H12O6.osmotic_virial_prickett gives B = 0.044 kg mol⁻¹ and 2.379 mol kg⁻¹ as the highest fitted molality. species.C12H22O11.osmotic_virial_prickett gives 0.125 kg mol⁻¹ and 2.115 mol kg⁻¹. The Prickett conversion returns the printed 0.564 K and 0.578 K depressions at 0.300 mol kg⁻¹. The same regression coefficients require the stated molality basis.

**Proposed correction**

In both generated cards use ‘Fitted osmotic virial coefficient B (aqueous, molality scale)’. Use ‘0.044 kg mol⁻¹ (fit through 2.379 mol kg⁻¹)’ for D-glucose and ‘0.125 kg mol⁻¹ (fit through 2.115 mol kg⁻¹)’ for sucrose.

### PC-357 (should-fix) — n/a

Locator: H₂O card Debye–Hückel rows, book/src/data.tex:783,785. Eq. 7.28 (eq-ch07-act-dh)
Also: ch07, ch08

**Section** Data / Substances and §§7.5, 8.3  
**Category** quantity basis

> Debye–Hückel constant

**Evidence**

PDF p. 528 (printed 516) prints Hamer–Wu 0.5108 without a basis or unit and gives Fernández Aφ as a second unexplained constant. Registry species.H2O.debye_huckel_A_hamer_wu is the 298.15 K molality-scale slope for log₁₀ γ±. species.H2O.debye_huckel_A_phi_fernandez gives the osmotic slope 0.39126 (kg mol⁻¹)¹ᐟ² at 298.144 K and 1 atm. Section 8.3 actually derives its value from the Fernández row. Conversion of that slope gives dimensionless A_DH = (3 Aφ/ln 10)√b° = 0.50977 for Eq. 7.28, matching the chapter’s 0.510. Substituting 0.39126 directly into that equation gives γ± ≈ 0.906 for 0.00100 mol kg⁻¹ CaCl₂ in Example 7.5, versus the intended 0.879.

**Proposed correction**

On the H₂O card use ‘Debye–Hückel slope for log₁₀ γ± (molality scale, 298.15 K)’ for Hamer–Wu and print (kg mol⁻¹)¹ᐟ² with its value. Use ‘Osmotic Debye–Hückel slope Aφ (liquid water, 1 atm)’ for Fernández. Add ‘For Eq. 7.28, A_DH = 3Aφ√b°/ln 10.’ The Fernández row already lists the relevant sections.

### PC-358 (should-fix) — n/a

Locator: H₂O card, pK_w table and formula, book/src/data.tex:787–788. Eq. 8.10 (eq-ch08-eqs-ph) and C8.10 (chl-ch08-cmp-acetic)
Also: ch08

**Section** Data / Substances and §§8.3–8.4  
**Category** notation and reference conditions

> PKw table

**Evidence**

PDF p. 528 (printed 516) has ‘PKw table’ and ‘PKw formula’ with no state or activity basis. Registry species.H2O.pKw_iapws_table and IAPWS R11-24 Table 3 footnote b place the values at 1 bar below 100 °C and on the saturated liquid branch from 100 °C. They use unit molality for the ion standard and pure liquid water for the solvent. At 25 °C the value is 13.99, as C8.10 uses on PDF p. 180 (168), yielding K_w = 1.023 × 10⁻¹⁴. At 100 °C the 12.25 value is at saturation. The §8.3 quick example on PDF p. 171 (159) calls 13.99 measured, though it is calculated from the IAPWS fit.

**Proposed correction**

Change the row labels to ‘pK_w of liquid water (IAPWS correlation)’ and ‘pK_w correlation parameters’. Append to the table row ‘Ions use b° = 1 mol kg⁻¹. States are at 1 bar below 100 °C and on the liquid saturation curve from 100 °C upward.’ In the §8.3 quick example write ‘The IAPWS correlation gives pK_w = 13.99 at 298.15 K and 1 bar.’

### PC-359 (suggestion) — n/a

Locator: H₂O card, body-temperature density, book/src/data.tex:790. Eq. 7.19 (eq-ch07-col-vanthoff)
Also: ch07

**Section** Data / Substances and §7.3  
**Category** quantity basis

> Liquid density body temperature

**Evidence**

PDF p. 528 (printed 516) prints ‘parameter set’. Registry species.H2O.liquid_density_body_temperature is an IAPWS-95 result at 310.15 K and 1 bar, in mol L⁻¹. Multiplying 55.138185 by M(H₂O) = 0.0180153 kg mol⁻¹ gives 0.993331 kg L⁻¹. The plasma paragraph after Eq. 7.19 on PDF p. 149 (137) uses this mass-density basis to turn 0.285 mol kg⁻¹ into 0.283 mol L⁻¹ under the dilute approximation. The two densities have different units and roles.

**Proposed correction**

Use ‘Liquid-water amount density (310.15 K, 1 bar)’ and print ‘55.138185 mol L⁻¹ (0.993331 kg L⁻¹)’. Identify IAPWS-95 through the existing WebBook provenance.

### PC-360 (should-fix) — n/a

Locator: H₂O card, seven-row and three-row frequency records, book/src/data.tex:805–806. Table 20.6 (tab-ch20-cor-freq) and Fig. 22.8 (fig-ch22-nor-modes)
Also: ch20, ch22

**Section** Data / Substances and §§20.4, 22.5  
**Category** quantity and model basis

> Vibrational frequencies

**Evidence**

PDF p. 528 (printed 516) labels two H₂O entries ‘Vibrational frequencies’ and both cite CCCBDB. The seven-row registry key species.H2O.vibrational_frequencies_calc_cccbdb stores computed unscaled harmonic values, including the B3LYP/cc-pVTZ bend at 1640 cm⁻¹. The three-row species.H2O.vibrational_frequencies_cccbdb contains measured fundamentals and experimentally inferred harmonics. Its bend is 1595 cm⁻¹ for the fundamental in Fig. 22.8 on PDF p. 437 (425) and 1649 cm⁻¹ for the harmonic comparison in Table 20.6 on PDF p. 398 (386). Summing the fundamentals in the adjacent worked harmonic zero-point estimate gives 53.9 kJ mol⁻¹ in place of 55.9 kJ mol⁻¹ from the named B3LYP set.

**Proposed correction**

Relabel the seven-row entry ‘Computed harmonic wavenumbers (unscaled)’ and the three-row entry ‘Measured fundamentals and inferred harmonic wavenumbers (gas)’. Keep the recorded method, basis and scale factors in the seven-row export.

### PC-361 (suggestion) — n/a

Locator: O₃ card optical property rows, book/src/data.tex:1111–1112. Example 23.3 (ex-ch23-las-yield) and P23.22 (prc-ch23-las-column)
Also: ch23

**Section** Data / Substances and §23.3  
**Category** property label and provenance

> UV cross section 253nm iupac

**Evidence**

On PDF p. 533 (printed 521) the ozone card gives generic table labels, including ‘O1d quantum yield iupac’. Registry species.O3.uv_cross_section_253nm_iupac supplies the preferred 1.143 × 10⁻¹⁷ cm² per molecule at 298 K and a distinct 220 K row at the same mercury line. Example 23.3 on PDF p. 454 (442) uses the converted ε of 2.99 × 10³ L mol⁻¹ cm⁻¹ and Φ = 0.90 for O(¹D) at 298 K, consistent with species.O3.o1d_quantum_yield_iupac for 220–305 nm. P23.22 on PDF p. 457 (445) uses the 298 K cross section. The raw labels obscure the temperature and which photoproduct is counted. The published data sheet calls these preferred values.

**Proposed correction**

Use ‘Absorption cross section at the 253.7 nm mercury line (298 and 220 K)’ and ‘Primary quantum yield of O(¹D) (298 K)’. In Example 23.3 replace ‘computed by our script from measured absorption data’ with ‘computed from the evaluated cross section at 298 K’.

### PC-362 (suggestion) — n/a

Locator: HD card equilibrium-constant row, book/src/data.tex:575. Figure 26.5 (fig-ch26-equ-exchange)
Also: ch26

**Section** Data / Substances and §26.3  
**Category** reference conditions

> Equilibrium constant ucrl52391

**Evidence**

On PDF p. 524 (printed 512) the report number labels a generic ‘parameter set’. In Fig. 26.5 and its preceding paragraph on PDF p. 503 (491), the printed comparison uses the magnetic-sector data at 25.4 °C. Registry species.HD.equilibrium_constant_measured_ucrl52391 stores both instruments. The sector values 3.24, 3.32 and 3.24 average to 3.27. The quadrupole values give 3.44, about 5% higher. The source locator is Pyper et al., UCRL-52391 Table 5.

V51, Fig. 26.5, fig-ch26-equ-exchange, frozen PDF p. 503 (printed 491), book/src/ch26_03.tex:392–405 and book/compute/ch26/ch26_03.py:565–605. Exact anchor “The open square is the mean of three measurements”. Additional concrete output location for PC-362. The visible figure plots the average of measured K values 3.24, 3.32 and 3.24 at 298.55 K as ln K≈1.185 with a spread. The distributed ch26_03_exchange.csv contains only calculated curve rows at eleven temperatures. At 298.15 K the CSV gives model K=3.261. The graph's measured marker and range have no data rows, so a reader relying on the figure data cannot reproduce the model-to-measurement comparison from the table itself. [Verification report](<Batch Reports/V51.md>)

**Proposed correction**

Relabel the entry ‘Measured K for H₂ + D₂ ⇌ 2 HD (magnetic sector, 25.4 °C)’. Keep both instrument series labeled in the export.

V51 follow-up. Export the sector measurements and aggregate in clearly labeled measured-point rows or columns, as the isotope-effect figure does for its measured marker. Include the temperature and the measured range. Keep the computed curves as separate series.

### PC-521 (suggestion) — n/a

Locator: Substances card ordering, Data heading, Substances, book/src/data.tex:6, PDF p. 517 (printed p. 505)

**Section** Data  
**Category** Copyediting · overlong

> The cards are sorted by formula in Hill order: carbon first, then hydrogen, then the other elements alphabetically (formulas without carbon are alphabetical throughout), with a neutral species before its ions; proteins and biochemical reactants, which have no simple formula, come last, alphabetically by name.

**Evidence**

The order needed for finding a substance has three separate decisions and a parenthetical exception. Give each rule directly.

**Proposed correction**

Cards follow formula order with carbon first, hydrogen second, and other elements alphabetically. Formulas without carbon list the elements alphabetically. A neutral substance comes before its ions. Protein and biochemical cards come last in alphabetical order by name.

### PC-522 (suggestion) — n/a

Locator: Table D.1 caption and interpretation, tab-data-thermo, book/src/data.tex:1233, PDF p. 535 (printed p. 523)

**Section** Data  
**Category** Copyediting · awkward and overlong

> Standard enthalpies of formation and standard molar entropies at 298.15 K, rounded to one decimal place: most compounds lie below their elements in enthalpy and free atoms lie far above them, and a substance has its largest entropy as a gas.

**Evidence**

The caption shifts from table contents to two enthalpy comparisons and then an entropy comparison. “Lie below” leaves the phase and reference-state comparison implicit.

**Proposed correction**

Standard enthalpies of formation and standard molar entropies at 298.15 K are rounded to one decimal place. Most compounds listed have negative standard formation enthalpies, while free atoms lie well above their elements in their reference states. Among the phases listed for a given substance, the gas has the largest entropy.

### PC-660 (suggestion) — n/a

Locator: Sources, McBeath 2020, permanganate absorptivity registry entry

**Section** Data and Sources  
**Category** source link generation

> Analytical quantification of aqueous permanganate

**Evidence**

PDF p. 541 (printed 529). The clickable annotation includes the punctuation at the end of `https://spiral.imperial.ac.uk/handle/10044/1/77983:`. The source string at book/registry/data.json:11491 places a colon immediately after the handle, and book/src/data.tex:1574 encloses it with the destination. The paper and its 3340 M⁻¹ cm⁻¹ value at 525 nm are independently traceable to the published abstract, https://pubmed.ncbi.nlm.nih.gov/32443247/.

**Proposed correction**

Use the verified article link https://doi.org/10.1016/j.chemosphere.2020.126626 or its NLM abstract in the registry citation. If using the institutional record, verify its current address and keep the colon outside the clickable URL. Rebuild Sources and follow the new annotation.

### PC-736 (should-fix) — n/a

Locator: Native HTML table naming across all 79 numbered grids, demonstrated by the two panels of D.1 in Chx5.Sx2.html#Chx5.T1. Frozen PDF p. 535 (printed 523), source label tab-data-thermo, book/src/data.tex:1234

**Section** Appendix D  
**Category** accessibility

> Standard enthalpies of formation and standard molar entropies at

**Evidence**

All 78 numbered table wrappers have a figcaption and tabindex=0, while all 79 nested table elements lack caption, aria-label, aria-labelledby and title. The browser mapping for a table's accessible name looks to its own caption or naming attributes. D.1 contains two grids with identical column names and one outer figcaption, so there is no native table name to distinguish the Ag–Cu and Fe–Zn panels on direct table entry. book/postprocess_html.py:121–128 adds focus to the wrapper only. This is a static markup finding. See https://www.w3.org/TR/html-aam-1.0/#table-element-accessible-name-computation. [Verification report](<Batch Reports/A32-HTML Table Headers and Matrix Structure.md>)

A49, Native focus wrapper and nested table for Ch0.T1 and Ch24.T1; Table24.1, tab-ch24-nuc-nuclei, frozen PDF p.459 (printed447); HTML Ch0.S1.html and Ch24.S1.html. Exact anchor “Each nucleus resonates at its own frequency in one magnet”. The real-keyboard routes reached both wrappers with visible focus. Native AX exposes an empty figure name and an empty table name. A browser-memory naming repair exposes Table0.1 SI prefixes and Table24.1 Nuclear spins and resonance frequencies on the respective wrapper and table. Caption/table content, focused ID and outline are preserved. This supplies runtime evidence for PC-736. It tests native structure and focus behavior. [Verification report](<Batch Reports/A49-Live Keyboard Routes.md>)

**Proposed correction**

Give every numbered native table a short name using a caption or aria-labelledby. Reference its table number and topic. Give the two D.1 grids distinct short names that include their species ranges, such as ‘Table D.1 Thermochemistry, Ag through Cu’ and ‘Table D.1 Thermochemistry, Fe through Zn’.

A49 follow-up. Apply PC-736's meaningful table-name association to both the focusable wrapper and nested table, using the existing numbered caption. Preserve native scrolling and focus indication.

### PC-809 (suggestion) — n/a

Locator: Unnumbered CD₄ data card, frozen PDF p. 518 (printed 506), book/src/data.tex:129.

**Section** Data  
**Category** Copyediting

> CD₄ methane-d4 (tetradeuteromethane, CD4

**Evidence**

The data card opens a parenthesis before “tetradeuteromethane” and reaches the next row without closing it. The formula also appears twice in the title. [Verification report](<Batch Reports/R05-Atomic and Spectroscopic Registry.md>)

**Proposed correction**

Set the card title to “CD₄ methane-d₄ (tetradeuteromethane).”

### PC-810 (should-fix) — n/a

Locator: Data appendix opening and aluminum card, frozen PDF p. 517 (printed 505), book/src/data.tex:3,24–28; aluminum example sec-ch04-thirdlaw; book/compute/make_data.py:69–107 and book/html/registry.json
Also: ch04

**Section** Data appendix and registry exports  
**Category** Registry dependency and student-facing use locators

> the sections whose calculations use it

**Evidence**

All 1124 exported CSV records and all original JSON fields match the registry. The 'Used in' lists come from string matching and are distinct from value accuracy. In §4.4 the verified computation reads species.Al.S_298_s and emits s44-el-al=28.3 for the prose. The Data card and exports omit §4.4 for that value. In the inverse direction, the exported speed of light record lists §4.1 because the script has an unrelated case label 'c'. A trace of all 101 scripts, each regenerating its printed values exactly, found 42 actual c access sections versus 52 stated. The same 42 changed or stopped in the earlier independent half-c stress test. The coverage report lists additional confirmed locations and separates triage from proved errors. [Verification report](<Independent Verification/R07-Registry Exports and Use Locators.md>)

**Proposed correction**

Correct the aluminum entry, the verified extra speed-of-light locations, and the other confirmed links in the report. In the appendix and export descriptions call the current fields source-derived use locators. Have the generator join validated value reads with any deliberate prose and historical references when producing a definitive use list.

### PC-823 (should-fix) — n/a

Locator: Lead C continued card, Chx5.Sx1.html#p14, frozen PDF p. 518 (printed 506), book/src/data.tex:115–116, book/compute/make_data.py:669–707

**Section** Data appendix · C, Cl, H, N, F, O and P cards  
**Category** Isotope-specific lookup

> Nmr ground state iaea

**Evidence**

The two C rows are both headed Nmr ground state iaea, with the same parameter-set placeholder, source and §24.1 use, but they represent ¹²C and ¹³C. H and N repeat the same ambiguity, and H and Cl repeat Spin parity. The generator appends nuclides for scalar rows but omits them in dictionary parameters. A37 inventories nine NMR and seven spin-and-parity rows. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Include the nuclide in each of the 16 nuclear-set headings. Use NMR nuclear ground-state data, ¹³C and Nuclear ground-state spin and parity, ³⁵Cl as the respective patterns. Put this qualifier in the generator’s non-scalar path.

### PC-824 (should-fix) — n/a

Locator: Lead H₂O card, Chx5.Sx1.html#p92, frozen PDF p. 528 (printed 516), book/src/data.tex:805–806. H pp. 525 (513), #p79, data.tex:646,648. Na p. 532 (520), #p119, data.tex:1034,1036.

**Section** Data appendix · H₂O, H and Na cards  
**Category** Property and basis labels

> Vibrational frequencies

**Evidence**

The two adjacent H₂O rows have the same heading, source and §20.4 use. One holds seven computational method and basis results. The other has gas-phase experimental fundamental and harmonic wavenumbers. H Balmer and Na D-line lists similarly hide the resolved components, whole-shell, observed, and Ritz distinctions in the registry. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Use Calculated harmonic wavenumbers by method and Experimental fundamental and harmonic wavenumbers (gas phase) for the water rows. Label the H lists by component versus whole-shell data in air. Distinguish the Na observed air wavelengths and the ASD observed/Ritz list.

### PC-825 (suggestion) — n/a

Locator: Lysozyme card, Chx5.Sx1.html#p141, frozen PDF p. 534 (printed 522), book/src/data.tex:1186–1190, species.lysozyme

**Section** Data appendix · lysozyme  
**Category** Experimental condition labels

> Unfolding midpoint temperature

**Evidence**

The card repeats the temperature and enthalpy labels for different solution and measurement regimes. Seelig uses glycine at pH 2.5. Hinz is a multicenter DSC mean in 0.1 M HCl–glycine at pH 2.4 ± 0.1. The enthalpies are also printed in different units. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Attach buffer and pH to each result family. Name the Hinz values as interlaboratory means and keep the printed units visible for both sets.

### PC-826 (should-fix) — n/a

Locator: Lead normal H₂ card Chx5.Sx1.html#p87, frozen PDF p. 527 (printed 515), book/src/data.tex:728–730, species.H2.ortho_para_conversion_liquid_wsb1948 and field labels in book/compute/make_data.py:692–696

**Section** Data appendix · normal H₂ and photophysical cards  
**Category** Quantity and unit names

> normal hydrogen (continued)

**Evidence**

The printed keys k1_liquid and k1_solid with h⁻¹ omit the liquid mole-fraction rate-law basis and initial-value scope for solid H₂. The key vapor_pressure_rise_nbp hides the normal boiling point and its unit is difficult to read from the HTML identifier. The same dictionary fallback leaves photophysical lookup keys such as lambda_ex and lambda_em_max displayed instead of qualified property names. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Name the uncatalyzed ortho–para conversion coefficients with phase, rate-law basis and initial-value scope. Label the vapor-pressure rise at the normal boiling point of liquid normal H₂ as mm Hg h⁻¹. Add explicit human-readable labels for the photophysical fields listed in the A37 report.

### PC-827 (should-fix) — n/a

Locator: Ag card example, frozen PDF p. 517 (printed 505), PDF title xref 351075 and table 351076, Chx5.Sx1.html#p2, book/book_print.tex:54–71 and book/book_html.tex:102–104

**Section** Data appendix · names for card tables  
**Category** Card table navigation

> Ag silver

**Evidence**

All 146 web tables have an adjacent visible heading but have no caption or name association. All 146 PDF card titles are text-blocks before their tables. Thus the repeated card structures lack a direct substance name at the table node in HTML or a print heading role for heading navigation. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Give the HTML card title a unique stable ID and associate it with the table via aria-labelledby. Nest card headings under Substances and give the print card titles a heading tag while retaining their visual styling.

### PC-828 (suggestion) — n/a

Locator: Lead acetone card, Chx5.Sx1.html#p34, frozen PDF p. 521 (printed 509), book/src/data.tex:308–310 and book/postprocess_html.py:149–178 and book/html/opchem.css:218–225

**Section** Data appendix · one-value cards  
**Category** Responsive table layout

> acetone, propan-2-one

**Evidence**

Exactly 14 single-value web cards, including acetone, use a first header row in tbody with no thead. At 560 CSS px and below, existing card CSS stacks every cell and visually hides only thead. The four headers therefore form a standalone stack before the only property on those cards. All real data rows retain correct scopes and counts. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Move the one-value card header row into a real thead before applying datacard cell labels. Keep the existing column scope and visually hidden narrow-screen header behavior. Check a one-property and a multiple-property card at the narrow breakpoint.

### PC-866 (suggestion) — n/a

Locator: NIST masses, NIST SRD 108, LNHB and IAEA Nuclear Data, frozen PDF pp. 540–541, book/src/data.tex:1546 and 1572–1578; HTML Chx5.Sx3.html

**Section** Data Sources  
**Category** Source lookup

> NIST Atomic Weights and Isotopic Compositions

**Evidence**

The 78 unique Sources destinations agree across editions. Two distinct NIST datasets link to the general NIST physics home page. The two nuclear compilations likewise link to institution home pages. Direct maintained datasets opened and matched the source identity in A42. [Verification report](<Batch Reports/A42-Reading the Source Links.md>)

**Proposed correction**

Link each of the four exact dataset names to its official collection as listed in A42. Keep the more specific per-record references in the registry.

### PC-867 (suggestion) — n/a

Locator: CDMS, frozen PDF p. 539, book/src/data.tex:1504; HTML Chx5.Sx3.html

**Section** Data Sources  
**Category** Source lookup

> CO, v = 0

**Evidence**

The only visible CDMS link is a raw data file, recognized by both complete registry citations as entry 028503. The CDMS entry companion identifies the version, line frequency paper, and separate dipole reference. [Verification report](<Batch Reports/A42-Reading the Source Links.md>)

**Proposed correction**

Add a link to the companion catalog documentation https://cdms.astro.uni-koeln.de/cgi-bin/cdmsinfo?file=e028503.cat alongside the raw data file.

### PC-868 (should-fix) — n/a

Locator: Huber 1979, frozen PDF p. 540 (printed 528), book/src/data.tex:1544; HTML Chx5.Sx3.html; 120 published Data rows

**Section** Data Sources  
**Category** Citation identity

> Huber 1979

**Evidence**

The label covers 120 published rows and 28 distinct complete source strings. The expanded entry gives only the generic Chemistry WebBook name and home page. The original registry cites a named compilation. The publisher verifies K. P. Huber and G. Herzberg's 1979 volume, Molecular Spectra and Molecular Structure IV. Constants of Diatomic Molecules, DOI 10.1007/978-1-4757-0961-2, and the N₂ WebBook table identifies both compilers. [Verification report](<Batch Reports/A43-Data Source Consolidation.md>)

**Proposed correction**

Use one explicit expansion rule for Huber 1979 with the named compilers, book title, year and DOI, plus the free NIST species-data route. Retain the detailed registry citations.


## Cross-references (full text in the primary chapter file)

- PC-205 (suggestion): see book
