# Outline, Chapter 0 Foundations (15 pages)

Draft 0.2, 2026-11-12, approved by the editor-in-chief (a revision of draft 0.1 of 2026-11-11:
three sections instead of two, no self-check, every example a physical situation; see
`spec/CHANGELOG.md`). The section titles, scope and math notes are binding; page counts are
targets (± 1 page per section). Writers start after Part I, together with Part II. Book total
with this chapter: about 594 pages.

**How pages are counted.** As in Part I (`outline/part1_thermodynamics.md`): a section is
3–6 printed pages here (`spec/style_guide.md` §13 asks for 4–6; Section 0.3 is 3 pages by the
editor-in-chief's decision). The three sections take 12 pages; the opener, chapter summary and Practice and Challenges take
about 3 pages, as in other chapters (the editor-in-chief raised Chapter 0 from 13 to 15 pages,
2026-11-13).

**Math notes.** Chapter 0 is the refresher that every later Math note points to when a
technique needs more than four sentences (`spec/formatting.md` §5a). Its Math notes column
lists what each section teaches, not what it explains in passing.

**Throughout the chapter.**

- No self-check. The opener's "Before you start" says plainly that students comfortable with
  units, logarithms, derivatives and integrals can skim the chapter and come back when a Math
  note sends them there.
- No bare math examples anywhere: every example is a simple physical chemistry, physics or
  science situation.
- Statistics and error propagation stay out (laboratory courses teach them).

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 0 | Foundations | 3 | 12 | 3 | 15 |
| | **Chapter 0** | **3** | **12** | **3** | **15** |

---

## Chapter 0 Foundations (15 pages)

*Why it matters (a candidate, for example):* in 1774 Benjamin Franklin reported that a
teaspoonful of oil calmed about half an acre of a pond. Two numbers and one assumption turn that
observation into the size of a molecule (Section 0.3).

**The named examples are candidates, not requirements** (editor-in-chief, 2026-11-12). Franklin's
oil film, Rayleigh and Pockels, Fermi's Trinity estimate, Caesar's last breath and the opener
above are there to inspire. The writer of 0.3 picks the strongest set: estimates that make a
student say "you can figure that out with almost no information?", rooted in chemistry where
possible, with every number verified. The structure, scope and page counts stand as approved.

*Before you start:* students comfortable with units, logarithms, derivatives and integrals can
skim this chapter and come back when a Math note sends them.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 0.1 | Units, constants, and the size of things | 4 | Powers of ten taught through SI prefixes, with real scales: pm for bond lengths, nm for the wavelength of light, fs for laser pulses, MJ for the energy of a meal; the 2019 SI with a bit of history: seven fixed constants, the meter through *c*, the kilogram through *h* (the Paris cylinder retired), the mole as exactly 6.02214076 × 10<sup>23</sup> entities, no longer tied to 12 g of carbon-12; units in equations, tables and graphs, in plain words (a heading or axis label such as *p*/bar; logarithms only of pure numbers; do not use the term "quantity calculus"); checking the units of a result; energy scales compared with *RT* | Powers of ten and scientific notation; converting units by multiplying by one; checking the units of an equation |
| 0.2 | Functions, derivatives, and integrals in physical chemistry | 5 | Each technique with a physical picture: exponentials and logarithms (radioactive decay, drug elimination, pH and the factor 2.303); derivatives (speed, a reaction rate from a concentration curve, the chain rule through a temperature that changes in time, *T*(*t*)); integrals (work as the area under *p*(*V*); ∫d*V*/*V* for a volume that doubles); partial derivatives (the pressure of a gas against temperature at fixed volume, a first look; Section 2.5 develops them); straight-line plots (half-lives on a semi-log plot) | Taught here: the rules for exponents and logarithms, ln against log<sub>10</sub>; the derivative as a slope and a rate, with the sum, product, quotient and chain rules and the derivatives of *x*<sup>*n*</sup>, e<sup>*ax*</sup> and ln *x*; the integral as an area and as the inverse of the derivative, ∫*x*<sup>*n*</sup>d*x*, ∫d*x*/*x*, ∫e<sup>*ax*</sup>d*x*, definite integrals; partial derivatives, a first look; linearizing an exponential |
| 0.3 | Estimates and approximations | 3 | Why approximations are deliberate in physical chemistry, and why knowing when they hold is part of the answer (the ideal gas, the steady state, dilute solutions); a Worked example that estimates a molecular size or count from almost no information, for example Franklin's oil film, thickness *d* ≈ *V*/*A* ≈ 1 nm from a teaspoon (a few mL) spread over half an acre (about 2,000 m<sup>2</sup>), the one assumption being a film one molecule thick; Franklin did not make that inference, and Rayleigh (1890) and Agnes Pockels (1891) later turned it into measurement; Fermi problems in two or three sentences (for example, named after Fermi's estimate at the Trinity test, 1945: paper scraps, about 10 kt against an official yield of about 20 kt); Your turn estimates, for example Caesar's last breath, the water molecules in a glass, the mean free path in air; linear approximations e<sup>*x*</sup> ≈ 1 + *x* and ln(1 + *x*) ≈ *x* with physical cases (pressure against altitude near the ground, a small-angle pendulum), a short note on the Taylor series behind them, and how large *x* can be before the error exceeds 1 percent | Order-of-magnitude estimates; linear approximations near a point; the Taylor series, a short note |

**Sources and images.** Every number in the chapter goes in the registry with a primary or
reliable secondary source. If the writer uses the candidates above: Franklin's wording and
numbers are checked in his 1774 letter, Rayleigh's film thickness in his 1890 paper, Pockels's
work in her 1891 letter in *Nature*, and the Trinity numbers (Fermi's estimate and the official
yield) in a reliable source. A historical image is welcome if a free one exists
(`spec/figures_and_accessibility.md` §1a), for example a page of Franklin's letter or Pockels's
trough, never a bare portrait.

---

## Title check

Draft 0.1 was checked on 2026-11-11 against the contents pages listed in the Title check section
of `outline/part2_kinetics.md`. The titles of draft 0.2 are the editor-in-chief's own
(2026-11-12).

| No. | Title | Closest title found (draft 0.1 check) | Action |
| --- | --- | --- | --- |
| 0 | Foundations | none close | kept |
| 0.1 | Units, constants, and the size of things | "Quantities and units" (Atkins, Resource section 2) | editor-in-chief's title |
| 0.2 | Functions, derivatives, and integrals in physical chemistry | "Differentiation and Integration" (Engel & Reid, Math Essential 2); "Integration", "Differentiation" (Atkins, Resource section 1) | editor-in-chief's title |
| 0.3 | Estimates and approximations | not checked in draft 0.1 (new section) | editor-in-chief's title |

## Decisions recorded (2026-11-12)

1. **Heavier techniques** (exact differentials, linear differential equations, complex numbers,
   matrices, the Fourier transform, probability) are taught in the section that first needs
   them, as the other outlines do; Chapter 0 covers single-variable calculus, a first look at
   partial derivatives, and estimates.
2. **No self-check** and no separate "What physical chemistry is"; the opener carries the
   motivation (Franklin's oil film is a candidate, not a requirement).
3. **Statistics and error propagation** stay out of Chapter 0.
