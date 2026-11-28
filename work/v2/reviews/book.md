# Reviews of v1: Whole book or several chapters

Items assigned here: 21 (OS comments first, then GPT in ID order). Reviewer wording is verbatim.

### OS [013] — n/a

Locator: Throughout the book / Style consistency

[013] Throughout the book / Style consistency: Check for consistent use of the Oxford comma, explicitly including chapter titles and section titles as well as the body text. Correct inconsistencies, then perform a separate second pass to recheck the entire book.

### OS [015] — n/a

Locator: p. 207 / Problem P10.13 / Throughout the book
Also: ch10

[015] p. 207 / Problem P10.13 / Throughout the book: Check the spacing between problem labels and the beginning of question text. Longer labels such as "P10.13" may spill into or overlap the text. Increase the separation wherever necessary, keeping the layout compact but ensuring that labels and question text never touch or overlap. Check all problems for this issue.

### OS [016] — n/a

Locator: p. 251 / "In practice" box / Throughout the book

[016] p. 251 / "In practice" box / Throughout the book: Titles such as "In practice Warm bodies glow in the infrared" look awkward without punctuation between the box type and its descriptive title. Proposed house style for approval: "In practice: Warm bodies glow in the infrared" (colon and single following space, retaining sentence case). Check analogous titled boxes across the book and apply one consistent separator once Oli approves; update the book's style/rules file accordingly.

### OS [017] — n/a

Locator: Throughout the book / Box titles (e.g., "A look back")

[017] Throughout the book / Box titles (e.g., "A look back"): Extend the review of colon-versus-dash punctuation to all comparable recurring box headings, not just "In practice". Check the visual effect of any added separator on narrow boxes and long titles: it must not cause an awkward line break, especially a stranded label or punctuation at the end of a line. Choose a consistent convention that looks good in the actual typeset layout; inspect and adjust wrapping as necessary. This supplements the p. 251 comment, with the final rule pending Oli's approval.

### OS [028] — n/a

Locator: p. 17 / Opening box / "Why it matters" / Throughout the book

[028] p. 17 / Opening box / "Why it matters" / Throughout the book: The wording "and when it fails by a factor of two" seems arbitrary or insufficiently motivated; check whether the factor of two has a specific basis in the chapter, and revise or remove it if not. More broadly, review the "Why it matters" text in all chapter-opening boxes for accuracy, clarity, pedagogical relevance, and a convincing link to the chapter content.

### OS [069] — n/a

Locator: P. 244 and elsewhere (e.g., eq. 13.1)

[069] P. 244 and elsewhere (e.g., eq. 13.1): \vu and v look very similar. This could be confusing. How do other books handle this?

### OS [077] — n/a

Locator: Book level

[077] Book level: Check that hbar is defined and we make it clear how to "say" it. I saw it on p. 257, and couldn't recall seeing it earlier

### OS [103] — n/a

Locator: Throughout the book

[103] Throughout the book: Check for missing Oxford commas see comment [013], and find a good rule to bring in more commas after introductory expressions ... improves readability. E.g., "At 𝑛=100 [,] the electron of hydrogen is bound by only ..." (p. 324)

### OS [147] — n/a

Locator: Throughout the book

[147] Throughout the book: we have firm sig figs rules which is good, but I sometimes feel that six sig fig numbers etc in the main text disrupt the flow and make the reading harder. Also sometimes 298.15 K might read better as room temperature (where acceptable). What are your thoughts? Let's discuss ...

### OS [153] — n/a

Locator: [removed] (assignment uncertain)

[153] [removed]

### PC-031 (suggestion) — n/a

Locator: Ex. 3.3, §7.4 Fig. 7.6 worked calculation, and P0.17 solution, C0.4, C1.8, and C6.9 solutions, and Example 5.3 Your turn (source anchors prc-ch00-est-hill, chl-ch00-clc-lj, chl-ch01-vdw-roots, chl-ch06-srf-barrier)
Also: ch03, ch07, ch00, ch01, ch06, ch05

**Section** 3.3  
**Category** rounding

> in good agreement with the tabulated

**Evidence**

On PDF p. 73 (printed 61), the section script rounds Δ_cU before adding the correction, producing −1367 rather than −1368 kJ mol⁻¹ from the original displayed inputs. On p. 150 (138) the script divides by 0.866 rather than 0.8664 bar, yielding y_A=0.718 rather than 0.717.

P0.17's solution on p. 544 (532) uses 0.9408 and prints 0.9533 bar; using 500/8440 in the linear expression yields 0.9532 bar at four decimals. See S01.md and H01.md for the independent calculations and source pointers. These are last-place display differences.

In C0.4 (PDF p. 544) rounding ε before the curvature calculation gives 0.588 rather than 0.587 N m⁻¹. C1.8 (p. 546) claims to use the displayed Table 1.4 inputs but evaluates with an unrounded b, changing ab/p from 0.008743 to 0.008753 and the liquid-like root from 0.0700 to 0.0702 L mol⁻¹. Example 5.3 Your turn (p. 112) rounds 26.93218 and 5.22102 before summing, producing 32.1 instead of 32.2 kJ mol⁻¹. C6.9 (p. 559) reuses rounded radius and kBT in the barrier, giving 8.25 × 10⁵ versus about 8.17 × 10⁵ at S = 1.010 with the prompt basis. See D02, H02 and H03 for script traces.

In Ex. 1.4 (PDF p. 42) the rounded table b gives 0.0994 L mol⁻¹, while the script’s b ≈ 0.042847 L mol⁻¹ and coefficient rounding give 0.0998. Ex. 2.3 (p. 54) adds the displayed 66.7 and −11.6 kJ to obtain 55.1 kJ, while guard digits give 55.0263 kJ, or 55.0. See D01-15 and Additional affected instances.

In C10.4 (PDF p. 569), rounding k[B]₀ and the approximate half-time gives printed 40 s and 39 s. The displayed prompt values give 40.52 and 39.38 s. See H05.

Example 19.2 Your turn (PDF p. 370) rounds each intermediate stage before converting to eV. Guard digits give 3.6038 eV, which rounds to 3.60 rather than the displayed 3.61. Other guard-digit examples are Example 24.3 (832 ms from a pre-rounded T₁ versus 836 ms from the prompt), P25.13 (PDF p. 615, 0.923 versus 0.924), and P27.4 (p. 620, 21.3 versus 21.4 cm⁻¹). See D06, D07 and H09.

H12 found further reproducibility discrepancies in C3.1(a), C4.4(b), C7.5 and C8.7(a–b). H13 confirmed C15.6(b), chl-ch15-tun-fourteen, PDF solution p. 585 (573). The unrounded relative energies are 13.8264463, 13.3057851 and 12.4380165, while the script takes the final sum after rounding 1/1.21.

H14 and fresh V05 confirmed C25.8, chl-ch25-ene-precool, p. 617 (605). The rounded Θ_R/T makes the printed 1419.0 J/mol ortho mean lower than the model's 1419.2788 J/mol minimum. The unrounded mean is 1419.5460 J/mol at 77.35 K. The energy releases at 77.35 K and 20.37 K are 353.4862 and 1061.5347 J/mol.

H15 and H16 give additional reproducible cases. P0.7 gives 0.0748 rather than 0.0749 from the stated 8.02 d. P7.10 gives 0.47 and 0.64 mg/L after the exact mole-fraction conversion. P10.11 gives 52 s from the unrounded method, and P15.10(b) is approximately 600 nm instead of 590 via the independently computed gap 2.06667 eV.

E02 and E03 document four additional guard-digit instances. Ex. 7.5 (ex-ch07-act-cacl2, PDF p. 157, printed 145) rounds the limiting-law gamma to 0.920 before the percent comparison (0.86% printed, 0.828% unrounded). Ex. 15.2 (ex-ch15-tun-stm, PDF p. 304, printed 292) uses a rounded inverse length before exponentiation (3.2 printed, 3.1 direct). Ex. 19.2 (ex-ch19-lca-energies, PDF p. 370, printed 358) gives an upper-curve result of 3.61 eV instead of 3.60 eV. Ex. 25.4 (ex-ch25-ene-nitrogen, PDF p. 487, printed 475) compares the rounded ratio to the table, giving 0.5% below instead of roughly 0.4%. The batch reports give exact script sites.

The main-example ledgers E04–E06 give more small display differences. Example 1.1 (ex-ch01-ide-density, PDF p. 30, printed 18) uses rounded RT to print an amount of 0.080183 mol, compared with 0.0801812 mol from the printed original R. Both lead to the same argon identification. Example 13.3 (ex-ch13-dis-graphite, p. 268, printed 256) displays 7.91 J/(mol K) from a rounded factor, versus 7.89829. Example 17.3 (ex-ch17-spi-sodium, p. 341, printed 329) gives the ratio 3.07 using rounded 3.73 cm⁻¹. The stated splitting gives 3.07621, rounding to 3.08. Examples 25.2, 26.3 and 27.2 have small differences documented by the checks in S05 and E06.

Independent B11–B13 add quantified guard-digit examples in P7.26, C8.6(b), P10.22(b), C10.13(a–b), P15.17, C22.8(b), P25.20, and C27.4. They reconfirm P0.7 and the out-of-range ortho mean in C25.8. The batch candidate files give each original number, independent value, and answer page.

In the second independent wave, B21–B23 record additional guard-digit instances in C0.2(c), C7.9(b), C10.6(c), C11.2, P12.14(b), P24.3(b), C24.1(c), P25.11, C25.7(a) and P27.10. The batch comparisons record each displayed value and printed-input calculation.

B31–B33 add exact printed-input differences and source traces in P0.11, C5.10, C6.8, P7.15, C7.13, C9.1, P15.12, C20.7, C22.7, C24.5, P26.2, C26.5, and P27.9, while reconfirming C3.1, C8.7 and C15.6. See the three candidate logs for exact values and locations.

B41, B43 and B45 add C4.4, C5.1, C5.7, C11.1, C19.2 and C20.11 to the guard-digit series. Keep the full final temperature in the C4.4 logarithms, use the source entropy in C5.1, round the C5.7 correction after summation, subtract the original Ea/R and T/2 in C11.1, convert the C19.2 curvature before rounding, and retain 19.9/60.1 through the C20.11 geometric sum. See the candidate records for the exact intermediate and final values.

Independent B51. P0.3 (prc-ch00-uni-green), PDF p. 25 (printed 13), solution p. 543 (printed 531). The B51 independent result gives 224.8619655 kJ mol⁻¹ and 90.708295 using 532 nm and 298.15 K. The printed answer recomputes the ratio after rounding the molar energy to 225 kJ mol⁻¹.

V15 independently confirms that the largest argon fit difference in §26.1 Figure 26.2 (fig-ch26-can-virial, PDF p. 495, printed 483) is about 0.743 cm³/mol; its claimed upper bound “within 0.7” rounds down.

The remaining Challenge comparisons add source-level guard-digit differences in C6.7, C6.10, C7.4, C7.6, C8.10, C9.4, C9.8, C17.2 and C23.6, and reaffirm C7.5. For C6.7 the low-temperature mean-enthalpy prediction is 3.503% high. The reproduced complete root gives 6.79002 for C8.10. C23.6 gives 6.13473 nm before rounding, versus 6.14 nm after scaling the rounded intermediate. The exact values and preparation steps are in the B42, B44 and B46 candidate records.

Independent B53 check. P4.4 (prc-ch04-spo-glucose), P4.13 (prc-ch04-ent-nitrogen), P4.16 (prc-ch04-car-engine) and P4.19 (prc-ch04-car-steps), answer PDF pp. 550–552 (printed 538–540). B53 independently yields 9.04401 kJ/(mol K) for P4.4 using 310.15 K, and 72.139625 J/(mol K) for P4.13 using the actual printed enthalpy and temperature. P4.16 gives cancellation at ±76.9231 J/K, but its rounded cold heat divided by 300 K gives −77.0 J/K. Likewise in P4.19 the exact terms ±5.76315 J/K cancel; the printed arithmetic −1.73 kJ/300 K gives −5.77 instead of −5.76 J/K. The physical conclusions agree throughout.

Independent B54 check. P5.13, prc-ch05-max-cpcv, answer PDF p. 554 (printed 542), Table 2.3 tab-ch02-dep-liquids. The printed water α and κ, together with the stated V_m, give 0.7872647 J mol⁻¹ K⁻¹. Benzene gives 40.3032856 and ratio 51.19. The displayed 0.788 uses a different numerical input basis.

Independent B55. P6.9, P6.10, P6.24 and P7.8, solutions pp. 557, 559 and 560 (printed 545, 547 and 548). Original printed inputs give the P6.9 gap ratio 4.95225, P6.10 pressure difference 40.75 J/mol, P6.24 radius 0.955929 nm, and P7.8 argon term 0.0436500139. Intermediate rounding accounts for the corresponding last-digit differences. P6.24's cluster count is about 120 in the bulk model.

Independent B57. P8.11, P8.17, P8.18, P8.21, P9.10 and P9.15, solutions PDF pp. 564–565 and 567 (printed 552–553 and 555). B57 gives 4570.05 K for P8.11, 1.46940×10⁻⁵ mol/kg for the free-silver value in P8.17(a), −53.69423 kJ/mol for P8.18 from all exact printed concentrations, 9.62146×10⁻⁵ for P8.21 with the unrounded K, 0.3395 V for P9.10 and 28.45066 kJ/mol for P9.15. The latter rounds to 28.5 kJ/mol at the intended three figures.

Independent W12 follow-on check. Examples 5.3, 7.5 and 9.2 Your turn answers (ex-ch05-gtp-ammonia, ex-ch07-act-cacl2, ex-ch09-nrn-copper), PDF pp. 112, 157 and 187 (printed 100, 145 and 175). EX-5.3 uses 26.93218 + 5.22102 = 32.15320 kJ/mol from the displayed inputs. The script ch05_03.py:279–284 rounds the terms before addition, yielding 32.1 instead of 32.2. EX-7.5 uses 10^(−0.510√0.00500) = 0.9203172 and the registry comparator 0.928, giving 0.8279% below it. The 0.86% display follows from rounded 0.920 in ch07_05.py:399–410. Both instances are already in PC-031. Add EX-9.2: the printed inputs −0.44 and +0.771 V give a calculational −1.211 V, so ln K = −94.2681 at 298.15 K. The PDF gives −94.2 because ch09_02.py:294–305 propagates the two-decimal E°. K still rounds to 1 × 10⁻⁴¹.

Independent W13 follow-on check. Example 10.4 Your turn, ex-ch10-arr-two, frozen PDF p. 211 (printed 199), book/src/ch10_04.tex:200–205 and book/compute/ch10/ch10_04.py:221–228. PC-031 extension. From the given points, ln(1.32/0.48)=1.01160091168 and 1/284.4−1/340.7=0.000581040853674 K⁻¹. Their ratio is 1741.015120 K. The script instead computes with displayed 1.012 and 5.810×10⁻⁴ K⁻¹, yielding 1742 K after rounding. The script compares the rounded activation energies 14.5 and 14.3 kJ mol⁻¹ to print 1.4%. An independent least-squares fit to the 14 data rows yields 1720.765945 K, for a two-point excess of 1.176754%. The requested activation energy still rounds to 14.5 kJ mol⁻¹.

Independent W14 follow-on check. ex-ch15-tun-stm, EX-15.2 Your turn answer, PDF p. 304 (printed p. 292). Extend PC-031. Using the stated ℏ²/(2mₑ) = 0.0381 eV nm² and the 5 eV barrier gives κ = 11.4557233 nm⁻¹. The 0.05 nm change gives 2κΔd = 1.1455723 and exp(2κΔd) = 3.1442404, or 3.1 at two significant figures. The printed 3.2 comes from exponentiating the prematurely rounded 1.15.

Independent W15 follow-on check. Examples 19.2 and 22.4 Your turn answers (ex-ch19-lca-energies and ex-ch22-ban-hcl), PDF pp. 370 and 434 (printed 358 and 422). EX-22.4 gives (R(0)+P(1))/2 = 2885.675 cm⁻¹. The printed combination differences give B̃₀−B̃₁ = (62.62−60.80)/6 = 0.303333 cm⁻¹, so the final displayed result is 2885.98 cm⁻¹. book/compute/ch22/ch22_04.py:231–232 and :260–264 uses the rounded B̃ values 10.44 and 10.13, giving 2885.99 cm⁻¹. PC-031 already includes EX-19.2 on PDF p. 370. From its displayed attraction integrals, retaining digits gives V₋−E₁s = 3.60299 eV, which displays as 3.60 eV. The exact-integral route also rounds to 3.60. The PDF's 3.61 is reproduced by the staged rounding in book/compute/ch19/ch19_02.py:283–310.

Independent B56. PC-031 extension to frozen answer pp. 560–563 (printed pp. 548–551), P7.10, P7.11, P7.13, P7.14, P7.16, P7.20, P7.30, P8.2, and P8.4. P7.10(a, b) independently confirms the concentrations already recorded in PC-031, 0.469151 and 0.636491 mg L⁻¹, and adds the corresponding intermediate amount concentrations of 1.066010 × 10⁻⁵ and 1.446243 × 10⁻⁵ mol L⁻¹ (p. 560). P7.11(b) RT/p = 25.43778 L mol⁻¹ (p. 560). P7.13(b) K_b(benzene)/K_b(water) = 2.635034/0.513 = 5.136519 (p. 561). P7.14(a, b) b = 0.09784293 mol kg⁻¹ and ΔT_f(benzene) = 0.4999774 K (p. 561). P7.16(a) 1.344086 mol × 58.443 g mol⁻¹ = 78.55242 g (p. 561). P7.20(c) y_A = 0.31075/0.67810 = 0.4582657 (p. 561). P7.30 at 0.200 mol kg⁻¹ γ_± = 10^(−0.510√0.200) = 0.5914541 (p. 562). P8.2 Δ_rG° + RT ln(0.10²/0.90) = −6.4248348 kJ mol⁻¹ (p. 563). P8.4(a) ln K for N₂O₄ is −39.4468314 (p. 563). P7.11 and P8.4 retain the published final requested values.

Independent B58. Five PC-031 extensions. P10.4(b) prc-ch10-rat-ozone, answer PDF p. 568 (printed 556). P10.9(a) prc-ch10-tim-amox, p. 569 (557). P10.19(a) prc-ch10-seq-tc and P10.20 prc-ch10-seq-euler, p. 570 (558). P10.23(b) prc-ch10-arr-ozone, p. 571 (559). P10.4: Run 3 gives 1.083333333 × 10⁷ L mol⁻¹ s⁻¹ and 1.798917323 × 10⁻¹⁴ cm³ molecule⁻¹ s⁻¹. book/compute/ch10/ch10_01.py:421–423 converts the rounded molar value. P10.9: 61.3 ln(10)/ln(2) gives 203.634192 min and 3.39390320 h. ch10_02.py:318–319 divides the rounded 204 min by 60. P10.19: k₁/(k₂−k₁)=0.1002590258, giving 0.0439582834 at 6 h. ch10_03.py:584–590 uses the rounded prefactor and exponentials. P10.20: two Euler steps with stated inputs give 0.17175 and 0.2955388125. ch10_03.py:611–619 computes with rounded steps. P10.23: the two rates give Eₐ/R=1311.721792 K, A=1.410365870 × 10⁻¹² and k(260)=9.084054420 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹. ch10_04.py:442–452 uses the rounded slope, prefactor and exponent. P10.11's 53 to 52 s is already in PC-031.

Independent B59 check. P10.32–P10.34, P11.6, P11.13, P11.16 and P11.17, PDF solution pp. 572–574 (printed 560–562). P10.32(b), prc-ch10-mec-units, gives 6.87121 × 10⁻³ with √(Nₐ/1000), displayed as 6.87 instead of 6.86. P10.33, prc-ch10-mec-initial, gives 1.69414 and 3.38827 in the 10⁻⁹ mol L⁻¹ s⁻¹ scale, displayed as 1.69 and 3.39 instead of 1.70 and 3.40. P10.34(b), prc-ch10-mec-n2o4, gives 3.25907% at 1 bar, displayed as 3.3% instead of 3.2%. P11.6(a), prc-ch11-cls-trehalose, gives 5.652 × 10⁶ y at 298 K, displayed as 5.7 × 10⁶ instead of 5.6 × 10⁶. P11.13(a), prc-ch11-cat-lb, gives 4.60435 nmol L⁻¹ s⁻¹, 9.64185 μmol/L and 0.460435 s⁻¹ directly from the printed endpoint rates, versus 4.61, 9.63 and 0.461 from the rounded reciprocal endpoints. A straight line can reproduce all five printed rates within rounding. P11.16, prc-ch11-osc-double, gives 0.020/(2.156 × 10⁻⁶) = 9.276 × 10³, displayed as 9 × 10³ at one significant figure. P11.17(b), prc-ch11-osc-lvsteady, gives invariant values −0.3712010 and −0.3712602. The displayed coordinates have been rounded, so the small difference is expected. The published equal four-decimal values result from rounding the individual terms before summing.

Independent B60 check. PC-031 extension for P13.18 (prc-ch13-dis-halpha), P13.20(b) (prc-ch13-dis-half), and P13.22 (prc-ch13-dis-infrared), PDF p. 579 (printed p. 567). Extend PC-031. For P13.18, dividing the unrounded molar energy 182.35728 kJ mol⁻¹ by RT = 2.47770986 kJ mol⁻¹ gives 73.599125. For P13.20(b), using the unrounded bisection root x = 2.9828671357 gives 77.1070 K for copper and 392.2401 K for graphite. Rounding the root before dividing yields 392.6174 K for graphite. The separate interpretation of the measured comparison in part (c) is already PC-278. For P13.22, the exact constants in the book's table (PDF p. 12) give λ = hc/(k_BΘ_E) = 62.555516 µm. The printed short-form constants used in the answer give 62.540528 µm, so 62.5 µm is reproducible from those constants.

Independent B61 check. P14.13, P15.1 and P15.7, answer PDF pp. 581, 583 and 584 (printed 569, 571 and 572). The exact Gaussian tail gives 455.003 expected events of 10,000 in P14.13. The P15.1 free box gives E₁=1.50412065 eV, E₂=6.01648 eV and λ=274.7656 nm. P15.7 gives n=4.73546×10⁹, relative gap 4.22345×10⁻¹⁰ and 63.35 pm hump width. Rounded intermediate values give 460, E₂=6.00 and λ=276, and a gap 4.3×10⁻¹⁰ and width 64 pm, respectively.

Independent B62 check. PC-031 extension at P15.13(b) prc-ch15-tun-arrhenius, P15.14(b) prc-ch15-osc-argon, and P15.16(b) prc-ch15-osc-nitrogen, answer PDF p. 585 (printed 573), and P15.19 prc-ch15-osc-co, answer PDF p. 586 (574).. P15.13: the unrounded conversion 8.7864 kJ/mol gives Eₐ/R=1056.761020 K and log ratio 0.111426841. book/compute/ch15/ch15_02.py:409–416 uses the displayed 8.8 kJ/mol instead. P15.14: the printed inputs give ω=4.206020810 × 10¹² s⁻¹ and ν=6.694090026 × 10¹¹ Hz. ch15_03.py:424–425 divides the rounded ω. P15.16: the printed table inputs give μω=5.165732457 × 10⁻¹² kg s⁻¹ and x²=2.041475873 × 10⁻²³ m². ch15_03.py:337–340 uses rounded factors. P15.19: the stated μ and ω give μω=4.652908842 × 10⁻¹² kg s⁻¹ and x²=2.266478570 × 10⁻²³ m². ch15_03.py:390–393,433 uses the rounded mass and rounded ℏ. All requested final values agree at the displayed precision. P15.10's 590 to 600 nm case is already in PC-031.

Independent B63 check. P17.4(b), prc-ch17-hyd-lithium, solution PDF p. 589 (printed 577). The full H-based result from the stated 13.5984 eV is 9 × 13.5984 = 122.3856 eV before the mass factor. Multiplying by the printed 1.0005446 gives 122.452251 eV, which rounds to 122.452 and is 0.001749 eV below the 122.454 eV reference. book/compute/ch17/ch17_01.py:344–352 rounds the baseline to 122.386 before multiplying. That gives 122.452651 eV, which prints as 122.453. The gap is then calculated from the rounded result. The direct nonrelativistic 9hcR∞ route differs slightly because the first method uses the evaluated H datum.

Independent B64 check. PC-031 extension at P19.8(b) and P19.9(b, c), prc-ch19-lca-overlap and prc-ch19-lca-quadratic, answer PDF p. 595 (printed p. 583). Extend PC-031. For P19.8(b), S = 0.7526713253 gives (1 + S)/(1 − S) = 7.08640568, or 7.09. For P19.9, the polynomial coefficients 0.78996111, 1.30777610, and 0.52639611 give the discriminant 0.0469485063 and the bonding root −0.964890626 E_h, consistent with the key's direct Eq. 19.11 check. The bonding offset below α is 0.074290626 E_h. Using rounded quadratic coefficients causes the key's discrepancy between its two routes.

Independent B65 check. P19.25(c) prc-ch19-pol-model and P20.12 prc-ch20-huc-gaps, solution PDF pp. 597 and 599 (printed 585 and 587). The exact splitting gives δ=0.608619. The exact 8- and 10-carbon Hückel gaps are 0.69459271 and 0.56925935 in units of |β|. Both answers used the prior rounded quantity before the final operation.

Independent B66 check. PC-031 extension at P22.10(b,c), prc-ch22-rot-hcn, answer PDF p. 605 (printed 593), P22.20(b), prc-ch22-ban-isotope, p. 606 (594), and P22.21(b), prc-ch22-ban-shift, p. 607 (595).. P22.10: the printed geometry and masses give 113953.235994 u pm², 1.892238001 × 10⁻⁴⁶ kg m², and B̃=1.479378787 cm⁻¹ using the printed conversion. The latter is 0.07839068% above 1.47822 cm⁻¹. book/compute/ch22/ch22_02.py:454–464 converts the rounded inertia and computes the percentage from rounded B̃=1.479. P22.20: the stated lines give B̃₁=60.71/6=10.1183333 cm⁻¹ and I₁=2.76656235 × 10⁻⁴⁷ kg m². ch22_04.py:443–444 uses the rounded B̃₁. P22.21: the full first-order ratio 0.9992425426 gives 2.1860070 cm⁻¹, whereas using the rounded ratio 0.999243 gives 2.184687 cm⁻¹ (ch22_04.py:451–458). The exact square-root scaling instead gives 2.1835264 cm⁻¹.

Independent B67 check. P23.15 and P23.17(a), prc-ch23-flu-move and prc-ch23-las-pulse, solution PDF p. 610 (printed 598). P23.15 gives (6.00/6.26)^6 = 0.7752852 and ΦT = 0.5632898. Using the rounded ratio 0.958 in the sixth power produces the printed 0.564. The initial value remains 0.794. In P23.17(a), 1.00 J at 694.3 nm gives 3.495187 × 10¹⁸ photons and 5.803895 × 10⁻⁶ mol. book/compute/ch23/ch23_03.py:379–381 propagates the rounded count 3.50 × 10¹⁸ and displays 5.81 × 10⁻⁶ mol.

Independent B69 check. Example 26.3 ex-ch26-equ-iodine and P26.1 prc-ch26-can-argon, P26.8 prc-ch26-ent-pressure, P26.14 prc-ch26-equ-argon, P26.15(a) prc-ch26-equ-chlorine, P27.2 prc-ch27-rat-complex, P27.8(b) prc-ch27-act-dh. Using the prompt values with guard digits gives K=3.193×10⁻³ for Example 26.3 (PDF pp. 501–502) versus 3.18×10⁻³. P26.1 (answer p. 617) gives ln Q=1.031176×10²⁵ with the factorial versus 1.032×10²⁵. P26.8 (p. 618) gives 135.70124 J K⁻¹ mol⁻¹ versus 135.71. P26.14 and P26.15(a) (p. 619) give −39.96984 and −39.95623 kJ mol⁻¹ for the two argon routes, and K=1.18488 for chlorine. P27.2 (p. 619) gives 9.313×10³¹ m⁻³ and q_R=87.52 versus 9.26×10³¹ and 87.3. P27.8(b) (p. 621) gives 6.353×10⁻¹⁵ cm³ molecule⁻¹ s⁻¹ versus 6.41×10⁻¹⁵ using the displayed E_a/R and entropy. In P26.16 use the stated Example 26.3 K until the parent example is rebuilt.

Independent B68 check. PC-031 extension at P24.6(b) (prc-ch24-nuc-magneton), P25.3(b, c) (prc-ch25-bol-solvent), P25.10(b) (prc-ch25-par-five), P25.12 (prc-ch25-par-co2), P25.14(a) (prc-ch25-trr-scale), and P25.19 (prc-ch25-trr-ortho), answer PDF pp. 611–616 (printed pp. 599–604). Extend PC-031. From the printed g factors P24.6 gives |g_e|/g_N = 0.3584496957. P25.3 gives exp[−(2.00 × 10⁻²⁰)/(298 k_B)] = 0.007742319 with the exact tabulated constant. P25.10 gives y = 0.35502379, y⁵ = 0.005640106, and S₅ = 1.54170012. P25.12, using the answer's 1.43878 cm K constant, gives the bend factor 1.04160245 and its square 1.08493566, while the final product still rounds to 1.087. For P25.14 the electron's wavelength is 79.9804 Bohr radii, and the 310 K approximation also gives about 80 with guard digits. The P25.19 unweighted J = 1 term is 3 exp(−2 × 85.35/40) = 0.042050344. Its correction leaves the final ortho fraction 0.112.

V35 (Quick examples in sec-ch25-partition and sec-ch25-transrot) added the following check. V35 adds two Quick example locators. On PDF p. 479 (printed 467), book/src/ch25_02.tex:280–287, the direct Boltzmann factors using the printed Θ_V values and 298 K are 1.135439×10⁻⁵ for N₂ and 0.3550238 for I₂. The text instead uses x rounded to its display precision. On PDF p. 481 (printed 469), book/src/ch25_03.tex:127–135, Λ is 424.803 pm and Λ³ is 7.66592×10⁻²⁹ m³ from the original inputs. Cubing the displayed 425 pm gives the printed 7.68×10⁻²⁹ m³. Both final teaching comparisons survive at their current precision.

V34 (Quick example, sec-ch00-units, book/src/ch00_01.tex:93–106, frozen PDF p. 15 (printed p. 3) / Quick example, sec-ch01-ideal, book/src/ch01_01.tex:328–337, frozen PDF p. 32 (printed p. 20) / Quick example, sec-ch02-adiabatic, book/src/ch02_04.tex:352–361, frozen PDF p. 57 (printed p. 45) / Quick example, sec-ch06-diagrams, book/src/ch06_01.tex:164–171, frozen PDF p. 121 (printed p. 109)) records the additional location or check. Four additional Quick example occurrences. In §0.1 the box’s c and ν yield 555.185185 nm and 3614.48688 bond lengths, versus 3614.58333 after rounding λ to 555.2 nm. Both require 3615 complete bonds to reach at least one wavelength. In §1.1 guard digits through the Torr conversion give 0.07066552 bar for oxygen, or 0.07067. In §2.4 the stated endpoint pressures give 278.487 K and cooling of 9.66286 K. Even using the printed rounded ratio 0.887 gives a drop of 9.70437 K before rounding. In §6.1 the 1.00 kPa phase boundaries are 273.15997 and 280.12048 K using the two IAPWS correlations, giving 6.96051 K versus 6.94 K from the displayed rounded endpoints. [IAPWS ice melting curve](https://www.iapws.org/relguide/MeltSub.html), [IAPWS water saturation pressure](https://www.iapws.org/relguide/Supp-sat.html)

**Proposed correction**

Use guard digits in the section scripts through the dependent result and round once at display precision. Show enough intermediate digits for reproduction, such as −1365.3 kJ mol⁻¹ and 0.8664 bar. Update the linked generated values and solution text together. In C1.8 either generate the solution from exactly the displayed a and b or tell students to regenerate them from the tabulated critical constants with guard digits. Apply the same explicit input policy to the other examples. Give the guard digits used in Ex. 1.4 and the exact basis in Table 1.4. Compute the Ex. 2.3 sum before rounding and show enough intermediate digits. In C10.4 display 40.5 and 39.4 s for the few-percent comparison. Use the unrounded basis at each added location and round only the final displayed quantity. Apply the same display-boundary rule in ch15_02.py and ch25_04.py, retaining full Θ_R/T and both energies through the rotor moments and subtraction. Regenerate s254-c2-n-eo, -n-qo, -n-en and -n-rel and their low-temperature counterparts. Preserve enough guard digits for a reader to reproduce the displayed subtraction. See the exact H12 cases for how to align displayed inputs with their answers. Apply the same retain-then-display change to the corresponding solution keys and show sufficient input precision. See H15/H16 for exact source labels. In Ex. 7.5 retain guard digits through the percent comparison and report about 0.8%. In Exs. 15.2, 19.2 and 25.4 compute the stated derived quantity before rounding the display. Apply the same guidance to the main examples named in E04–E06. Preserve the displayed precision where it matters for following the computation. Apply the same input and display policy to the B11–B13 locations and regenerate the linked result values together. Apply the guard-digit policy to the B21–B23 instances. Carry the same guard digits through the B31–B33 steps and update their generated comparison values.

Divide the full-precision molar energy by RT, then give 90.7 RT. Keep the displayed 225 kJ mol⁻¹ and 2.33 eV per photon. For the Figure 26.2 fit use “within 0.75 cm³ mol⁻¹.”

Retain 310.15 K through P4.4, use the P4.13 displayed inputs consistently and give 72.14, and show the reversible heat/T cancellation symbolically or keep enough heat digits for both divisions. Preserve the rounded energy and efficiency results.

Use 0.787 from the displayed inputs, or give the unrounded coefficients used. Keep the ratio 51.

Keep guard digits through the comparisons and nonlinear operations, yielding 5.0, about 41 J/mol, 0.956 nm and 0.0437 at the matched precisions. Report about 120 molecules.

Carry the printed inputs and guard digits through the final operation and distinguish the precise calculated 0.3395 V in P9.10 from its independently tabulated 0.339 V comparison. Preserve the scientific conclusions.

Use full intermediate digits until the final display. Use 32.2 kJ/mol for the corrected EX-5.3 result, about 0.8% (or 0.83%) for EX-7.5, and −94.3 for ln K in EX-9.2. Keep the two-decimal E° and one-significant-figure K in EX-9.2.

Calculate the two-point slope and the fit comparison from unrounded values, then display 1741 K, 14.5 kJ mol⁻¹ and about 1.2% above the fit.

Keep guard digits in 2κΔd through exponentiation. Give the current ratio as approximately 3.14, or 3.1 at the current answer's two significant figures.

Use the unrounded difference of the two EX-22.4 combination differences, and display it as 0.3033 cm⁻¹ in the substitution. Print the origin as 2885.98 cm⁻¹. Apply the existing guard-digit correction to the upper EX-19.2 curve and display 3.60 eV.

Compute from unrounded intermediates. At the current display precision use 0.47 and 0.64 mg L⁻¹, 25.4 L mol⁻¹, 5.14, 0.0978 mol kg⁻¹, 0.500 K, 78.6 g, 0.458, 0.591, −6.42 kJ mol⁻¹, and −39.447, respectively. If displaying three figures in the P7.10 intermediate amount concentrations, use 1.07 × 10⁻⁵ and 1.45 × 10⁻⁵ mol L⁻¹.

Keep full precision through each dependent calculation. At the existing display precision use 1.80 × 10⁻¹⁴ cm³ molecule⁻¹ s⁻¹ in P10.4, 3.39 h in P10.9, 0.0440 (with prefactor 0.1003) in P10.19, 0.2955 in P10.20 and 9.08 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹ in P10.23. Retain extra intermediate digits where needed so the displayed arithmetic reproduces the last digit.

Keep working digits in the conversion, rates, fraction, half-life, fit, bromide threshold and logarithmic sums. Use the recomputed displays. In P11.13 say that the five points lie on a line within their input rounding and keep the method specified in the solution. In P11.17, show the guard-digit values or compare both at about −0.371 and attribute the small difference to coordinate rounding.

Keep the unrounded quantities through each calculation. Give 73.6 in P13.18, 392 K for graphite at whole-kelvin precision in P13.20(b), and 62.6 µm at three significant figures in P13.22 if using the exact constants column. Keep the bisection result in part (a) as 2.98 at the requested precision.

Carry the exact tail probability, E₁ and n until the final operation. Report about 455 events, 6.02 eV and 275 nm, and 4.2×10⁻¹⁰ and about 63 pm at the corresponding precisions.

Retain guard digits in the dependent calculations and regenerate the displayed working together. At current precision the intermediate corrections are 1057 K and 0.111 in P15.13, 6.69 × 10¹¹ Hz in P15.14, 5.166 × 10⁻¹² kg s⁻¹ and 2.041 × 10⁻²³ m² in P15.16, and 4.653 × 10⁻¹² kg s⁻¹ and 2.266 × 10⁻²³ m² in P15.19.

Keep 122.3856 eV within the calculation and retain it as a guard-digit value in the substitution. Report 122.452 eV and a gap of about 0.002 eV from the evaluated Li²⁺ value. Keep the published part (a) display and the comparison of the physical effects.

Keep S and the quadratic coefficients at working precision. At the current final precision give 7.09 for the first P19.8 factor, −0.9649 E_h for the P19.9 bonding root by either route, and 0.0743 E_h for its distance below α.

Use 0.609 for δ and 0.695 and 0.569 for the gaps at the existing precision after carrying guard digits. Keep the relative comparisons.

Keep unrounded intermediates and update the displays together. In P22.10 display 1.892 × 10⁻⁴⁶ kg m² and about 0.08% above the reference. In P22.20 display 2.767 × 10⁻⁴⁷ kg m². In P22.21 use 2.19 cm⁻¹ for the first-order result, or explicitly label 2.18 cm⁻¹ as the exact uniform square-root estimate.

Carry the distance ratio through the sixth power and the photon count through the conversion to moles. Display 0.563 after the distance change and 5.80 × 10⁻⁶ mol per pulse. Keep the other numerical answers.

Keep guard digits in each of these calculation chains, round the displayed finals once, and refresh dependent examples and answers together.

Use the given g factors directly and keep guard digits through exponentiation, multiplication, and division. At current display precision use 0.3584, 7.74 × 10⁻³, 1.542, 1.0416 and 1.0849, about 80 Bohr radii, and 0.0421, respectively.

V35 follow-up. Evaluate both subcalculations with guard digits, then print 1.14×10⁻⁵, 0.3550, and 7.67×10⁻²⁹ m³. Preserve the displayed partition functions and q_T/N = 7.5.

V34 follow-up. Round once after the dependent calculation. Use 3.614 × 10³ for the continuous bond-length ratio and keep 3615 for the minimum whole number. Print 0.07067 bar for Everest oxygen. At the stated endpoint pressures use about 278.5 K and a 9.7 K drop for the parcel. Use 7.0 K for the liquid-water interval at 1.00 kPa and keep the displayed crossing temperatures.

### PC-069 (should-fix) — n/a

Locator: Eqs. 7.7–7.9, Figure 7.2, gas-only definitions and cross-reference (source anchors fig-ch07-idl-mixing, eq-ch07-idl-mugas)
Also: ch07, ch08, ch10, ch26

**Section** 7.2, 8.1–8.2, 8.4, 10.1, 26.2  
**Category** notation

> Its pressure is then its partial pressure

**Evidence**

`spec/notation.md` §3 uses x_B for general mole fractions and reserves y_B for the vapor in a liquid–vapor pair. §7.2 uses y_B for a single gas phase on PDF pp. 141–142 (printed 129–130), including the Fig. 7.2 axis. The same convention switches on PDF pp. 162, 174, 201 and is explicitly acknowledged in §26.2 on p. 499 (487). See N02-01 for verified occurrences. P7.9(c) on PDF p. 560 (printed 548) explicitly reintroduces the switch with “with x written for y.” See H04.

**Proposed correction**

Use x for the gas-only mole fraction, with the same species subscript, in text, equations, Fig. 7.2 and its descriptions, and the affected practice and solutions. Retain x/y for genuine liquid–vapor pairs. Shorten the §26.2 cross-reference to ‘the entropy of mixing of Eq. 7.9.’ Preserve any different locally defined bare x. Remove the x-for-y replacement in the P7.9 solution when Eq. 7.8 adopts consistent gas-only x notation.

### PC-078 (suggestion) — n/a

Locator: PDF logical page labels (source anchor book/book_print.tex and the Semester 1 divider) (assignment uncertain)

**Section** Cover and Semester 1  
**Category** navigation

> PHYSICAL CHEMISTRY

**Evidence**

PDF p. 1 (cover) and p. 2 (blank) share logical labels `1` and `2` with PDF pp. 13 and 14 from the Semester 1 divider to Foundations. PyMuPDF returns both page destinations when asked for either logical label. See A04 item 5.

**Proposed correction**

Give the cover and front blank unique display labels in the PDF PageLabels entries. Preserve Roman front-matter labels and the Semester 1 print numbering.

### PC-205 (suggestion) — n/a

Locator: Table D.2 and state labels on gas and water cards (source anchors tab-data-cp)
Also: bm, ch02, ch12, ch26

**Section** Data and §§2.4, 12.1, 26.1  
**Category** temperature and rounding metadata

> Gases at 298 K and 1 bar (the real gas); liquid and solid as on their cards.

**Evidence**

PDF p. 536 (printed 524) and Ar card p. 517 (505) explicitly say 298 K. Registry cp_298K_1bar and cv_298K_1bar for Ar, CO₂, He and N₂ specify 298.15 K and 1 bar, as do the NIST WebBook requests. The same applies to the liquid H₂O heat capacity on p. 527 (515) and Ar’s WebBook viscosity, thermal conductivity and transport isotherm on p. 517. Table 2.2 (PDF p. 56, printed 44), Fig. 12.1 (p. 245, printed 233), and Ex. 26.1 (p. 494, printed 482) specify 298.15 K. D.2 rounds Ar to 20.8 and 12.5, giving γ = 1.664 versus 1.670 using the card readings 20.834492 and 12.479213. The comparison table and the exact inputs serve different tasks.

**Proposed correction**

Use 298.15 K for these verified states and read the registry conditions when generating card and comparison labels. Add to D.2 “Values are rounded to 0.1 J K⁻¹ mol⁻¹ for comparison. Use the species cards for calculations that need more digits.” Keep the 300 K transport comparison as a separate lookup.

### PC-335 (should-fix) — n/a

Locator: Table 1.4 (tab-ch01-vdw-critical), Ex. 22.2 (ex-ch22-rot-co), P23.2 (prc-ch23-ele-o2rules), and sec-ch24-nuclear
Also: ch01, ch22, ch23, ch24

**Section** 1.4, 22.2, 23.3 and 24.1  
**Category** accessibility

> The γ of ¹⁵N is negative

**Evidence**

In PDF p. 43 (printed 31) the text ‘H’ in a gas label is followed by a separate math subscript based on an empty row. On PDF pp. 426, 455 and 458 (printed 414, 443 and 446), the mass in ¹³C, the multiplicity in ³Σg⁻ and the mass in ¹⁵N sit on empty bases in the emitted MathML. This leaves the affected chemical or spectroscopic symbol structurally separate from its script. All 1,015 empty-base script instances across 124 pages were decoded. The counts include other uses. The exact checked instances and structure object IDs are in A16.

A27 adds a web-specific association error. In Example 22.2, Ch22.S2.html#Ch22.example2.p5.m1 (frozen PDF p. 426, printed 414, ex-ch22-rot-co, book/src/ch22_02.tex:241–243), “the electrons see the same nuclear charges” follows the adjacent isotope labels. HTML MathML sets 13 as a prescript and 16 as a postscript on carbon, with oxygen separate. The scan of 241 pages found 11 instances on seven pages. The local LaTeXML 0.8.8 probe reproduced that output and generated correctly associated prescripts after adding an empty group before the second mass. [Exact HTML entries and probe](<Batch Reports/A27-HTML Accessibility Sample.md>)

A37, Add to PC-335. Lead hydrogen phosphate card, Chx5.Sx1.html#p84 and formula #m95, frozen PDF p. 526 (printed 514), book/src/data.tex:694 and book/compute/make_data.py:186–194. Exact anchor “hydrogen phosphate ion, aqueous”. Seven web card titles put ordinary formula text outside a MathML mmultiscripts group with an empty base. The HPO₄²⁻ title has HPO outside and both the charge and the 4 inside the detached prescripts. Its visible PDF rendering shows the correct formula. This adds a generated HTML source to the empty chemical script-base problem in PC-335. [A37 card audit](<Batch Reports/A37-Data Appendix Cards.md>) [Verification report](<Batch Reports/A37-Data Appendix Cards.md>)

**Proposed correction**

Tag each chemical formula as a complete unit. In Table 1.4 replace text followed by isolated math subscript with grouped formula markup. Give nuclides and spectroscopic terms a semantic prescript for the mass number and multiplicity. If the current converter cannot deliver that structure, provide a complete formula-level accessible reading and test the generated PDF before rolling the fix out.

For the adjacent isotope labels, insert an empty group before the second mass in shared TeX, e.g. `$^{13}\mathrm{C}{}^{16}\mathrm{O}$`. Verify that LaTeXML gives C the left 13 and O the left 16 and that both isotopes remain correct in the rebuilt tagged PDF.

A37 follow-up. Generate the complete formula as one math group with its stoichiometric subscripts and charge. Preserve the neighboring chemical name. Verify the seven delivered scripts have their real formula or element bases after rebuild.

### PC-428 (suggestion) — n/a

Locator: Short teaching-box tails in sec-ch07-binary, sec-ch10-time, sec-ch15-oscillator, and sec-ch25-energy
Also: ch07, ch10, ch15, ch25

**Section** 7.4, 10.2, 15.3, and 25.4  
**Category** page layout

> to 0.05%.

**Evidence**

PDF pp. 152–153 (printed 140–141), book/src/ch07_04.tex:251, leave ‘azeotrope with water and carries it away’ alone at the next page's top. On PDF p. 204 (printed 192), book/src/ch10_02.tex:355, the next column begins ‘every concentration and after every dose.’ On p. 308 (printed 296), book/src/ch15_03.tex:312, the next column starts ‘tion vanishes’ inside the Math callout. On pp. 487–488 (printed 475–476), book/src/ch25_04.tex:348, only ‘to 0.05%.’ remains on p. 488. All four appear directly before the unrelated prose or heading on the new column or page. The render checks and related existing records are in A19.

**Proposed correction**

Shorten the final lines or keep each final observation together. In §7.4 use ‘or add a third liquid that carries water away in a new azeotrope.’ In §10.2 use PC-560’s corrected first-order model sentence and recheck its column break. In §15.3 use ‘The integral of an odd function over a symmetric interval is zero because the positive and negative contributions cancel.’ In §25.4 use ‘At room temperature, the uncorrected nitrogen heat capacity is within 0.05% of the tabulated value.’ Recheck the column breaks after rebuilding.

### PC-432 (should-fix) — n/a

Locator: Destinations for ex-ch05-fug-methane, ex-ch07-pmq-rinse, der-ch09-cel-drg, ex-ch13-dis-graphite, der-ch14-ope-real, ex-ch23-flu-gfp, ex-ch24-shi-ester, ex-ch25-par-chlorine, and ex-ch27-act-kie
Also: ch05, ch07, ch09, ch13, ch14, ch23, ch24, ch25, ch27

**Section** 5.4, 7.1, 9.1, 13.3, 14.3, 23.2, 24.2, 25.2, and 27.2  
**Category** PDF navigation

> Example 5.4 Fugacity of methane in a cylinder

**Evidence**

Nine example and derivation targets land a page before their visible titles, with 16 current incoming links to six targets. Actual destination → title PDF pages: Example 5.4 114→115, Example 7.1 139→140, Derivation 9.1 182→183, Example 13.3 267→268, Derivation 14.2 285→286, Example 23.2 449→450, Example 24.2 463→464, Example 25.2 478→479, and Example 27.2 513→514. Printed pages are these values minus 12. The counter and link are currently created by the breakable box code in book/opchem-print.sty:425–430. A20 checked the rendered title locations and the actual PDF destination names.

**Proposed correction**

Attach each existing destination to the first visible title fragment after the box is laid out. Keep its numbering and label. On the next build, compare all example and derivation targets against their title pages and spot-check clicks into the nine affected passages.

### PC-738 (should-fix) — n/a

Locator: Example 23.1 ex-ch23-ele-fc, frozen PDF pp. 446–447 (printed 434–435), book/src/ch23_01.tex:285–289. Also §14.1 PDF pp. 277–278, P7.13 prc-ch07-col-benzene pp. 560–561, C10.4 chl-ch10-tim-unequal pp. 569–570, C18.5 chl-ch18-hel-gain pp. 592–593, and C22.5 chl-ch22-rot-hfhcl pp. 605–606
Also: ch23, ch14, ch07, ch10, ch18, ch22

**Section** 23.1, 14.1 and Solutions  
**Category** Print layout and continuity of calculations

> the same steps give

**Evidence**

Example 23.1 ends the right column with μω/ℏ = 4.037 ×. The next left column resumes with 10²² m⁻² below unrelated full-width Table 23.1. The corresponding HTML formula Ch23.S1.html#Ch23.example1.p3.m19 contains the whole value. Five other page breaks begin a new page with the rest of a short calculation. The report gives both fragments, the longer solution breaks, and visual evidence for the main example. [Verification report](<Independent Verification/R03-Published Numeric and Layout Fidelity.md>)

**Proposed correction**

Keep the mantissa and power of ten in one inline math group in Example 23.1. Keep short identities and ratios together in the related examples. Where the solution calculations need line breaks, break between complete steps or put the calculation on its own line. Check the surrounding floats and the shared math output after rebuilding.

### PC-813 (should-fix) — n/a

Locator: Shared math grouping in local HTML. Lead: sec-ch17-orbitals, Ch17.S2.html#Ch17.Ex37.m1, frozen PDF p. 335 (printed 323), book/src/ch17_02.tex:203–213. Remaining exact anchors are in the first A36 table.
Also: ch14, ch17, ch25, ch26, ch27

**Section** 14.1, 17.2, 25.3, 26.2–26.3, 27.2  
**Category** HTML MathML script and expression grouping

> the double integral is 1

**Evidence**

The lead web MathML square attaches only to the closing bar in the angular integral of |Y|². Example 25.3 separately puts the 1/2 exponent on an empty mi after splitting the product over three math elements. The analogous zero-point calculation in §26.3 leaves the cm⁻¹ exponent over an empty mi. Eq. 27.9 splits a single exponential argument over unparsed HTML elements. Eight proven locations and controls are recorded. An isolated LaTeXML 0.8.8 probe verified the affected bars, power, unit, and exponential grouping. PC-212 is in the tagged PDF pipeline, and PC-707 addresses inline slash scope. [A36 report](<Batch Reports/A36-HTML Script and Charge Grouping.md>) [Verification report](<Batch Reports/A36-HTML Script and Charge Grouping.md>)

A39, Add to PC-813. Lead acid reaction, sec-ch08-solution, Ch8.S3.html#SSx1.p1.m1 and #SSx1.p1.m2, frozen PDF p. 170 (printed 158), Formula objects 113841 and 113847, book/src/ch08_03.tex:23–25. Also Zn/Cu p. 181 and FKN row R3 p. 238.. Exact anchor “An acid HA in water”. Both the PDF and HTML acid relation place HA(aq) in a separate formula. The next math element begins with the harpoon arrow and contains the products. The visible relation is intact. A math node containing the arrow has no left operand that identifies the reactant. The same source split was verified in the Zn/Cu reaction and FKN R3. The isolated HTML probe joined the acid relation through the arrow with a controlled math break. [A39 verification](<Batch Reports/A39-MathML Operators and Relations.md>) [Verification report](<Batch Reports/A39-MathML Operators and Relations.md>)

**Proposed correction**

Use explicit paired bars for the angular magnitude and keep a complete operand together inside one TeX math unit. Break after complete factors or use a short local definition for long brackets, the thermal wavelength product, and the isotope activation exponent. Keep the numerical registry values and equation labels. Verify full script bases and operation grouping at the cited HTML nodes after rebuilding.

A39 follow-up. Extend PC-813 to the cited reactions. Keep reactants, arrow and products in one math group. Use \allowbreak inside that unit where line breaking is needed. Verify both tagged PDF and native HTML group the complete reactions in the subsequent build.

### PC-845 (should-fix) — n/a

Locator: Operator and function application in HTML. Lead §14.1, eq-ch14-sch-ham, Ch14.S1.html#Ch14.E2.m1, frozen PDF p. 277 (printed 265), Formula 192230, book/src/ch14_01.tex:84–94. Additional sites and probes in A39.
Also: ch14, ch00, ch15, ch17, ch21, ch22

**Section** 14.1, 0.3, 15.3, 17.2, 21.2 and 22.2  
**Category** HTML MathML operator and function application

> The hat marks a quantity that acts on a function

**Evidence**

The native HTML inserts U+2062 between Ĥ and ψ, which encodes multiplication at the place the text defines operator action. The same pattern encodes f′(x₀), V″(rₑ), and F̃(J) as products in the cited HTML trees. V″ times length would have the wrong force constant units. Isolated LaTeXML verified that the operator-name forms produce U+2061 and preserve the actual scalar multiplication in Eψ. [A39 verification](<Batch Reports/A39-MathML Operators and Relations.md>) [Verification report](<Batch Reports/A39-MathML Operators and Relations.md>)

**Proposed correction**

Use a genuine operator or function form for the verified applications. In isolated TeX, \operatorname{\hat H}\psi and \operatorname{\mathit{V}}^{\prime\prime}(r_e) give the intended native math tree. Apply the same semantic treatment to the cited derivatives and named functions, using the existing italic and bold forms. Verify the repaired Apply Function marker and preserve actual products such as Eψ.

### PC-878 (suggestion) — n/a

Locator: Lead C9.4(b), chl-ch09-nrn-gamma, frozen PDF p. 194 (printed 182), book/src/ch09_02_practice.tex:53–62, Ch9.Sx2.html#chl-ch09-nrn-gamma. Also P1.10 p. 44, C23.4 p. 457 and Table 0.2 caption p. 15.
Also: ch00, ch01, ch09, ch23

**Section** 0.1, 1.2, 9.2 and 23.2  
**Category** PDF term search across line breaks

> Compare each value with the Debye

**Evidence**

The printed Debye–Hückel wraps at the dash. PyMuPDF and pypdf both return Debye– plus a newline plus Hückel. Literal search finds zero at the sole occurrence on p. 194, while a space after the dash finds the two physical fragments. The same behavior occurs for the sole Maxwell–Boltzmann and Stern–Volmer occurrences on the two exercise pages. The printed cesium-133 caption has the same split. All four HTML passages contain the contiguous names. [A45 verification](<Batch Reports/A45-PDF Symbol and Term Extraction.md>) [Verification report](<Batch Reports/A45-PDF Symbol and Term Extraction.md>)

**Proposed correction**

Keep each full name together at the four named print locations, using a nonbreaking group such as \mbox{Debye--Hückel} or a short nearby rephrasing. Preserve the existing punctuation and wording of the names. Verify literal search and line fit in the next PDF.

