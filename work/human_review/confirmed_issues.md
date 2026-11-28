# Confirmed issues from the GPT evaluation (checked by Claude, 2026-11-27)

I read all 5 items GPT called critical and all 46 it called probable against the printed pages of English 2.1.1 (`book/book_print.pdf`, the PDF GPT evaluated). I recomputed every number below. Page numbers are PDF pages; printed page numbers are 12 lower.

- **Fix (6 items):** real errors or misleading statements, none critical.
- **Worth a sentence (5 items):** correct as printed, but a short addition would prevent a likely misreading.
- **No change (40 items):** wording quibbles that the nearby text already answers. They are listed at the end so a reviewer can see each was looked at.

## Fix, most important first

**1. 22.2, PDF p. 430, "Only polar molecules, one step at a time" (GPT: critical).** The parity argument is stated for all rotors, right after the paragraph that introduces symmetric and asymmetric rotors: "two states with the same J have the same parity, and ΔJ = 0 is excluded." That holds for linear rotors only. Asymmetric tops have ΔJ = 0 lines; the best-known example is water's ground-state line at 556.936 GHz, 1₁₀ ← 1₀₁, where both levels have J = 1. *Fix:* begin the specific-rule paragraph with "For a linear rotor, …", and add one sentence saying that nonlinear molecules also show ΔJ = 0 lines, such as water's at 557 GHz. Everything for CO and OCS stays as it is.

**2. 14.4, PDF pp. 292–293, Example 14.4 (GPT: critical).** The prompt asks for "the smallest spread of momentum … that such an electron can have" and "the smallest kinetic energy." Δp = ħ/(2Δx) with Δx = a₀ is a lower bound that no strictly confined state reaches. The attainable minimum for an electron held within L = 2a₀ is the particle-in-a-box ground state, Δp = πħ/L. That gives K = π²ħ²/(2mL²) = 33.6 eV, against the printed 3.40 eV, about 10 times more. (I recomputed both values.) *Fix:* ask for "the lower bound that the uncertainty principle sets" instead of "the smallest … can have." One sentence after the answer could say that the box of Section 15.1 gives about ten times this energy, and the true kinetic energy of hydrogen, 13.6 eV, lies between the two. The order-of-magnitude conclusion on p. 293 still holds. Check the Your turn on p. 293 and P14.26–27 (pp. 297, 598) for the same wording.

**3. 22.1, PDF p. 425, last paragraph of "Three ways light and a molecule meet."** The passage reads: "The size of the excess decides how much of the absorption survives. It differs by many powers of ten from one ladder of Table 22.1 to another." For the three CO steps of Table 22.1 at 298 K, the share that survives stimulated emission, 1 − exp(−ΔE/k_BT), is 1.8% for the first rotational line and essentially 100% for the vibrational and electronic steps. That is less than two powers of ten. What does span many powers of ten is the upper-to-lower population ratio per state: 0.98, 3 × 10⁻⁵ and 10⁻¹³⁶. *Fix:* "The population ratio differs by many powers of ten from one ladder to another; the share of absorption that survives ranges from about 2% for rotation to nearly all of it for vibration and electronic excitation."

**4. 5.3, PDF p. 112, last paragraph before §5.4 (GPT: critical).** "A reaction enthalpy and a Gibbs energy at 298.15 K accordingly serve within a hundred kelvin or so of room temperature." The correction is ΔrCp° times the bracket of Eq. 5.32, so the rule depends on the reaction. For |ΔrCp°| up to about 50 J K⁻¹ mol⁻¹ the correction stays below 0.8 kJ mol⁻¹ at 400 K. With ΔrCp° = −200 J K⁻¹ mol⁻¹ it is 3 kJ mol⁻¹, which matters when ΔrG° is near zero. GPT's counterexample is contrived, but the sentence does state a general rule from one reaction. *Fix:* add "for reactions with a modest heat capacity change, as for ammonia," or "unless ΔrG° is within a few kJ mol⁻¹ of zero."

**5. 16.1, PDF p. 316, chapter opening "Why it matters."** It says the ring model "places the first ultraviolet absorption of benzene near 212 nm." Benzene's first, lowest-energy absorption is the weak band at 254.8 nm, as Table 16.1 on p. 320 shows. The model's 212 nm falls among the three bands. *Fix:* "places benzene's ultraviolet absorption near 212 nm in a simple ring model" (delete "first").

**6. 4.2, PDF p. 86, end of the Trouton paragraph.** "Light molecules boiling at a few kelvin": hydrogen boils at 20.3 K, helium at 4.2 K. *Fix:* "light molecules that boil within about 20 K of absolute zero."

## Worth a sentence

- **16.1, PDF p. 320, "Benzene as a ring of electrons" (GPT: critical, but GPT is wrong).** The book's account is right: the four HOMO-to-LUMO excitations combine into the three bands. GPT objected that only two of the four ways are dipole-allowed. That point is real, but it supports the book rather than refuting it. Only the two that keep the sign of m (+1 → +2 and −1 → −2, Δm = ±1) absorb strongly, giving the strong band at 178 nm. The other two (Δm = ±3) give the two weak bands. Adding that sentence would turn GPT's complaint into a teaching point. The m = 0 → ±2 excitation is also dipole-forbidden, which only strengthens "the model places nothing else in the range."
- **20.2, PDF pp. 395–396, "Rings that close a shell" (GPT: critical, overstated).** The book defines antiaromatic by energy above the open chain, which is Breslow's criterion and is legitimate. Under that definition, Hückel puts planar C₈ 0.139|β| below octatetraene, so it is not antiaromatic, and the book calls it "not aromatic," which is consistent. Many courses call planar cyclooctatetraene antiaromatic by electron count alone, though. One sentence on why the two criteria disagree for eight electrons would head off a student's question. (I checked both Hückel sums, 9.657β and 9.518β.)
- **13.2, PDF p. 264, photoelectric effect.** "These observations contradict the picture of light as a wave." Strictly, they contradict a classical picture in which electrons soak up energy continuously from the wave. A classical field acting on quantum electrons also explains the threshold. This is optional, but it is the kind of point a careful physical chemist reviewer would raise.
- **22.2, PDF p. 430, first full paragraph.** "A light molecule has a large B̃" would read better as "a molecule with a small moment of inertia." HCl is the example, and its B̃ comes from the light H atom, not the total mass.
- **4.1, PDF p. 82, after Eq. 4.7.** "The entropy produced … grows with the temperature difference" would be exact as "grows with the temperature difference at a given temperature." The factor 1/(T_hot T_cold) also matters.

## No change (40 items)

Each passage is correct as printed, or its qualification already appears in the same paragraph or the next one. By the numbering of the probable items in `weak_spots_all_items.csv`: 0.2 (two items, ibuprofen label and limit wording), 0.3.1, 1.1.1, 1.2 (two items), 1.4.4 (C1.8: I recomputed the cubic roots, 0.0700, 0.124 and 1.010, and they are correct), 2.2 (three items), 2.3 (two items), 2.5.1, 4.3.6 (two items; the 765 J K⁻¹ lower bound is correct, since hotter combustion and colder cooling water only make the sum more negative), 5.1.3, 6.1.3, 7.2.3, 7.5.1, 8.3.3, 9.1.1, 13.1.5, 13.4 (two items), 14.1.4, 14.3.4, 14.4.2, 16.1.1, 18.1.1, 18.2.6, 19.1.4, 21.2.4, 22.1 (stimulated emission sign), 22.3.5, 22.4.4, 23.2 (two items: GFP heat and quencher ratio), 24.1.2, 24.2.2 and 26.1.1.

## Missing pieces GPT scored low (not errors)

GPT's lowest subsection scores mostly reflect gaps rather than mistakes:
- 9.2, "The glass electrode and pH," and 22.2, "Three kinds of rotor," have no figure (figure score 0). A diagram of the electrode, and one of the three principal axes, would help.
- 26.1, "Copies of a sample," has no exercise (practice score 0).
- 23.3, "What makes laser light special": GPT says the 30.0 cm cavity example overstates what fixes the number of oscillating modes (p. 459). Worth a look; I did not check it.

The 202 noncritical items in the CSV were not read individually.
