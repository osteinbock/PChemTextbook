# Writer note: Section 6.4 Drops, bubbles, and capillary rise

Writer agent, 2026-11-12. Sandbox `sandboxes/s64/`. Files: `src/ch06_04.tex`,
`src/ch06_04_exercises.tex` (7 exercises, 3 problems), `src/ch06_04_solutions.tex`,
`compute/ch06/ch06_04.py` (every number; writes `compute/out/ch06_04.tex`), figures
`figures/ch06_04_nucleation.{pdf,svg,csv}` (matplotlib) and `figures/ch06_04_capillary.{pdf,svg}`
(TikZ source `figures/src/ch06_04_capillary.tex`).

## Length

3,126 words by `tools/prose_stats.py` against the target of 4 x 800 = 3,200 (98 percent), boxes
included, exercises and solutions excluded. Split roughly as the packet suggested: surface tension
about 650, Laplace pressure about 850 (Math note, Derivation, misconception), capillary rise about
750 (with the Worked example), Kelvin equation and nucleation about 900 (In practice included).
The scope is covered; I did not pad to reach 3,200. In print the section fills about 3.5 pages.

Prose: median sentence 24 words (longer than the 18 of the voice file; the long ones are
equation-carrying sentences), 1 short paragraph opener, 1 colon in running prose, "hence" once,
"accordingly" once, no "notice", "very" or "really", no paragraph over six sentences, no sentence
over 40 words outside equation-bearing ones, no sentence opening with a cross-reference.

## Structure and boxes

Key idea; lead with the Laplace pressure of a 1.0 mm raindrop and a 10 nm drop; subsections
Surface tension (definition gamma = (dG/dA_s)_T,p, force per length, Table 6.x of five liquids,
temperature dependence of water to zero at Tc), Pressure inside drops and bubbles (Math note on
sphere geometry, Derivation of 2 gamma/r and 4 gamma/r, Laplace equation numbered, misconception
"stretched elastic skin" with the two soap bubbles), Capillary rise (contact angle, meniscus radius
r/cos theta, h = 2 gamma cos theta/(rho g r), Worked example water and mercury in a 0.250 mm tube,
Your turn: radius for a 1.00 m rise), Vapor pressure over a curved surface (Kelvin equation built
from V_m Delta p, Section 5.3, the ideal-gas mu, Section 5.4, and equal mu, Section 6.2), Why a new
phase needs a push (Delta G(r), Math note on a maximum, r_crit as the Kelvin radius, Delta G_crit,
supercooling and superheating as metastable, In practice "Boiling chips and bumping",
heterogeneous and homogeneous nucleation). Four boxes: Derivation, Common misconception, Worked
example, In practice. Labels: eq-ch06-srf-laplace, -rise, -kelvin, -nucleus; der-ch06-srf-laplace;
ex-ch06-srf-capillary; tab-ch06-srf-gamma; fig-ch06-srf-capillary, fig-ch06-srf-nucleation.
No historical image (packet). No interactive element. No forward pointer outside Chapter 6; the
rate of nucleation is named as a question for kinetics without a chapter reference.

## Registry values

No value added. Everything comes from the Chapter 6 registry fill (IAPWS surface tension equation;
Jasper fits for ethanol, hexane, mercury and the benzene table mean; water density, molar mass,
saturation enthalpies, vapor-pressure table; mercury molar mass and molar volume; contact angles;
g_n; k_B, N_A; atm). I read `work/ch06/flags_registry.json` and acted on it:
- N4 (Jasper measurement atmospheres): the text and the table never say "against air"; the table
  caption says only "measured". The registry's `conditions` strings for the four Jasper entries are
  still the uncorrected ones in my sandbox copy; I did not edit them (the registry agent's fix).
- N6 (water contact angle, "room temperature" not in the source): the text says only "close to 0
  degrees" on clean glass; no temperature is attached.
- Mercury contact angle: printed as "about 140 degrees" (registry 139 rounded to two figures in
  code, as the registry note advises), and the calculations use the printed 140 degrees, with the
  mercury depression given to two significant figures.
Table values at 298 K: hexane and ethanol from the Jasper fits at 25 degC, benzene as the mean of
the 20 and 30 degC rows (the registry's derive note), mercury from the 25 degC row, water from the
IAPWS equation. The table note says "interpolated to 298 K ... where needed".

## Notation proposals (for notation.md section 9, same forms as the packet)

gamma surface tension (collision row: heat-capacity ratio Chapter 2 only; activity coefficient
always gamma_B); A_s area of a surface; theta contact angle (no Celsius theta appears in the
section: all temperatures are in kelvin); rho mass density, g acceleration of free fall, h height of
capillary rise (collision rows with Planck h, degeneracy g, g-factor); p* vapor pressure of the flat
pure liquid; r_crit critical radius and Delta G_crit barrier height; Delta G(r) for the Gibbs energy
of forming a drop of radius r. The ratio p/p* is called the supersaturation in words only. In E7 I
used N/V for the number density, as Section 1.2 does.

## Things I was unsure about

- The Kelvin derivation neglects V_m(p - p*), the rise of the liquid's mu from the change of the
  vapor pressure itself; the text says so and gives the ratio V_m(l)/V_m(vapor) = 2.3e-5 at 298 K.
- Delta G(r) treats the liquid in the drop as bulk liquid plus a separate surface (classical
  nucleation theory), stated in one sentence; the text hedges that a nucleus of about 60 molecules is
  hardly a sphere with a sharp surface.
- The explanation of why ethanol's surface tension lies below benzene's (ethyl groups facing
  outward) is hedged as "the likely reason"; no registry source. A science checker may want it
  removed or sourced.
- The temperature dependence of gamma is explained qualitatively (liquid and vapor grow alike); the
  surface-entropy route (d gamma/dT = -(dS/dA_s)) was left out to stay within the outline's math.
- The capillary schematic draws water's contact angle at about 35 degrees so that it can be seen;
  the caption says so. It needs the human editor's review of schematics.
- In the nucleation figure the asterisk of p/p* sits high in matplotlib's mathtext; legible, but a
  figure checker may want a different form.
- Chosen inputs (all stated as chosen in the text or exercises): drop radii 1.0 mm, 1.0 um, 10 nm,
  1.0 nm; tube radius 0.250 mm; supersaturations 2 and 4 (figure), 3.0, 1.010 and 5.00 (exercises);
  bubble radii 1.0 um and 0.10 mm (In practice), 10 um (P6.2); f = 1/4 in E7.
- The In practice superheat uses linear interpolation of ln p in 1/T between rows of the registry's
  vapor-pressure table (no Clausius-Clapeyron, as the packet asks). P2 asks students to interpolate
  p linearly in T between two given rows; the script checks the two methods agree within 0.15 K.

## Build

- The first print build failed at Chapter 1's first \section with a key-value error from
  `\hyphenpenalty=10000` in `opchem-print.sty`; the orchestrator replaced the style file with the
  fixed version (`\hyphenpenalty 10000\relax`), and I did not edit it. (I had confirmed the same fix
  in a scratch copy outside the sandbox before the message arrived.)
- Final print build in the sandbox: "PASS ...\sandboxes\s64\book_print.pdf ua2", no undefined
  references or values. Section 6.4 fills about 3.5 printed pages.
- HTML: axe audit with audit_all.js and the packet's FILTER, 12 pages, 48 runs, 0 violations, no
  page wider than 320 px. The first audit found two 320 px overflows (an inline dG/dr chain in the
  section, and inline chains in the solutions); fixed by splitting them at relation and
  multiplication signs. axe.min.js removed afterward. gamma and theta are MathML identifiers
  (read as "gamma", "theta"); A_s is msub A, s.
