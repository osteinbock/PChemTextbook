# Letter, book-wide pass

Items the book-wide pass of version 2 completed in `book/` after the chapter merges (2026-11-22), in the order of
the brief. Chapter 19 was not merged during the pass; its share of each scripted pass is still to run (see the
end). Details and file lines are in `work/v2/changelog/bookwide.md`.

## Scripted passes

**PC-335** — Change (pass 10). Every isotope in the chapters is now one `\isotope{A}{X}`: 260 sites in Chapters 10,
12, 15, 16 and 22–27 (the scan finds none elsewhere), among them H³⁵Cl, ¹²C¹⁶O and the nuclide column of Table 24.1.
The print looks as before; in both editions the mass number is now a prescript of its own atom in the MathML, so a
screen reader no longer hears "H to the 35, Cl". The 217 term symbols of Chapters 17 and 18 are left alone.

**PC-377, PC-707** — Change (pass 11, D26). Inline fractions whose denominator has more than one factor are grouped,
E_a/(RT), h/(2π), γB₀/(2π), 1/(πT₂): 802 sites from the scan, 62 more inside exponents such as e^(−E/(RT)), which the
scan does not enter, and the 40 sites it marks for a decision, all of them quotients by their context (1/(2πτ),
1/(2x_e), 3/(4π), (2/(5N))^½). No factor moved across a fraction bar; 23 sites whose denominator is one factor
(1/ν̃, 1/√2, a/|z|) are unchanged.

**OS [069]** — Change (D30). The Greek ν of the figures now comes from STIX Two Math, as in the text: the 27 TikZ
setups of Chapters 1–27 (the one TikZ figure that draws a ν, Fig. 22.1's processes, rebuilt) and six matplotlib
figures (the cosmic background spectrum of 13.2, the sodium and hydrogen levels of 17.3, the HCl band and the Raman
spectrum of 22.4, the Earth's emission and the normal modes of 22.5). Each figure was looked at; the PDF's ν
carries its Unicode value, and the SVG keeps it as text.

## Chapter edits deferred to the pass

**NEW-bm-8 (Eq. 23.9)** — Change. The quantum yield of a reaction is written Φ = n/n_ph, and "n is the amount of
reactant used or product formed" moved into the sentence after it, so the display fits a 320 px screen. The other
320 px edits the infrastructure log named (Eq. 22.3, Eq. 27.5, the two inline chains of the solutions) had already
been made by their chapter leads; Eq. 19.x waits for Chapter 19.

**PC-362** — Change. The data file of Figure 26.5 now holds the measured point it plots: a row at 298.55 K with the
mean ln K of the three measurements and the lowest and highest of them, next to the computed terms.

**PC-358** — No change in this pass: Section 8.3 already says "The IAPWS correlation gives pK_w = …" (Chapter 8 lead).

**PC-031** (P9.15) — Change (D24, OS 2026-11-22). In the solution, the heat step now multiplies 298.15 K by the
entropy with guard digits from the script, −95.424 J K⁻¹ mol⁻¹, so the shown product, 28.451 kJ mol⁻¹, visibly
rounds to the printed 28.5. The entropy itself is still given as −95.4 J K⁻¹ mol⁻¹.

## The HTML edition (`postprocess_html.py`, `opchem.css`)

**PC-705** — Change. A figure's "Long description and data" disclosure now follows the figure element instead of
sitting inside it after the caption, so the caption is the figure's last child. Wide figures keep their side-scrolling
image.

**PC-734** — Change. The run numbers of Table 10.1 and the M_L values of Table 18.3 are now row headers
(th scope="row"), recognized by the column heading, although they are numbers. Tables whose header row LaTeXML left in
the body, as Table 18.3, now get row headers too.

**PC-735** — Change. In the body of a table, a cell that LaTeXML guessed as a second row header ("Straight plot" in
Table 10.2, "Color seen" in Table 13.1, "Sample" in Table 16.1) is now a data cell.

**PC-737** — Change. The hidden text of a math-only header keeps its scripts as Unicode sub- and superscripts:
"Ru(bpy)₃²⁺", "MnO₄⁻", "Ni(H₂O)₆²⁺" in Table 23.1, instead of "Ru(bpy)32+".

**PC-814** — Change. In the HTML MathML, the charge of a polyatomic ion now takes the whole formula as its base:
H₃O⁺, H₂PO₄⁻, Ni(H₂O)₆²⁺ and Ru(bpy)₃²⁺ are each one superscript structure, so a screen reader hears the ion's
charge, not the last atom's. A coefficient, an operator or a state label ends the formula; the print is unchanged.

**PC-896** — Change. The link to the book's start page is now `index.html` instead of "./", which opened a directory
listing when the HTML edition is read from a downloaded folder.

**PC-736** — Change. Each numbered table is named by its caption (aria-labelledby). The two halves of Table D.1 are
named "Table D.1, rows Ag(s) to Cu²⁺(aq)" and "Table D.1, rows Fe(s) to Zn²⁺(aq)".

**PC-827** — Change in part. In the HTML each data card's table is named by the card's title. The print half (the
card title as a tagged heading) is not done: the card is a minipage with tagging suspended for its measuring pass,
and it needs its own veraPDF trial.

**PC-828** — Change. The header row of a one-row data card is now in a thead, as on the other cards, so it no longer
stacks as data on a phone.

**D27, build flag B1 of Chapters 10 and 23** — Change. The step labels of the mechanism displays, "(1, −1), fast",
now stand 2 em clear of their reactions in the HTML.

**Eq. 15.6 at 320 px (Chapter 15 build flag)** — Change. Below 400 px the equation-number column is 3 em instead
of 4 em, which gives the display back its room.

## The print edition

**PC-224** — Change. A table whose first column names its rows says so with `\tablerowheaders` (no-op in the HTML,
which already marks row headers): Tables 10.2, 21.1, 21.3 and 24.1 and every data card. In the tagged PDF their first
cells are now row headers.

**PC-863** — Change. The titles of derivations, worked examples, misconceptions, In practice and A look back boxes
are now H5 headings in the tagged PDF, as they are headings in the HTML; Quick examples keep their run-in title as
text. Checked in a short build of Chapters 9, 10, 11, 18, 21 and 23: 61 box titles, 61 H5 headings, veraPDF
PDF/UA-2 PASS, the page look unchanged.

**PC-363** — No change in this pass: `\tagpdfsetup{float/here}` is already in `opchem-print.sty` (infrastructure).

**PC-706** — Change. `build_print.ps1` runs makeindex a second time, after the second LuaLaTeX pass, then LuaLaTeX
again, so the index uses the final page numbers.

**OS [148]** — Change in part (the rest is in the front- and back-matter letter). Data cards now stand 10 pt apart
instead of 6 pt. The space lost above the first heading after a starred chapter opener (Preface, Changing this
book, Data) is still set by hand.

## Cross-chapter items

**PC-128** — No change in this pass. The Chapter 1 lead already rewrote the Math note of Section 1.4 in step with
Chapter 0: "because a negative value marks a maximum and a positive value a minimum".

**PC-139** — Change. The caption of Figure 0.3 now reads "while its volume doubles slowly at constant temperature",
as the Chapter 2 triage asked, so that the area under the curve is the work of a reversible expansion.

**OS [089]** — Change. Five prose mentions of "the Worked example" now refer by number: Example 4.4 (the
n-heptane entropy, Section 4.4), Example 5.3 in the steam-at-1000 K challenge of Section 5.3, Example 7.3 in the
desalination box of Section 7.3 (reworded to "In Example …, seawater has …", because no sentence opens with a
cross-reference), and Example 16.2 in Section 16.2. Chapter 25 had already made its eight changes. The mention in
Section 21.1 now reads "as Example 21.1 shows".

**PC-117** — Change. The caption of Figure 6.7 now gives its axis as "against 1000 K/T", as the plot and its CSV
show, with the 1000 from a new key in the Section 6.3 script. Figure 27.3 had already been fixed by the Chapter 27
lead.

**PC-119, PC-120, PC-688** — No change in this pass. The Chapter 27 lead already made the three Chapter 11 fixes in
Sections 27.1 and 27.2: "P, from A/A_coll" in Table 27.1, "a standard concentration would cancel in the same way",
and "E_a and A here are taken at the temperature of the measurements".

**PC-121** — Change. The Key idea of Section 10.3 now opens "A first-order reaction that runs both ways …", the limit
that the Chapter 11 fix placed on the sum k_f + k_r. The chapter summary, built from the Key ideas, follows.

**PC-012** — Change. P6.13 and its solution now say "melting point" for "melting temperature". Chapter 8 has no
gas-only y_B or K_y left (PC-069, NEW-ch08-2, done by the Chapter 8 lead; checked in the text, the scripts and the
generated files).

**OS [013]** — Change. The outline files now carry the titles as the book prints them, with the serial comma:
0.1, 0.2, 2.1, Chapters 11, 12, 14 and 15, 13.1, 14.4 and 24.3. Section 15.2 is "Boxes in more dimensions and
tunneling", without the comma the outline had, because that is its title in the book. The plan-doc discussion in
the Part II outline keeps its original wording.

**D8** — Change. Decision 3 of the Part V outline ("no Lagrange multipliers anywhere in Part V") stays as written and
is now followed by a dated note that D8 (OS, 2026-11-21) reversed it: an optional Derivation box with Lagrange
multipliers in Section 25.1, with the reservoir route still the main line and a challenge part that repeats the
result with the multipliers.

**PC-752** — Change. The index now routes SALC, FRET, DSC, NMR and MRI to their defined terms, as the Chapter 20 lead
did for SCF. FID already had its entry. Each see-target is the headword of the existing term, so MRI points to
"Magnetic resonance imaging" with its capital.

**PC-499, OS [126], PC-350** — No change in this pass. The Chapter 20 lead rewrote the β-carotene sentence, the
Chapter 22 lead fixed the alt text of Figure 22.2, and the Chapter 23 lead gave Figure 23.1 its back-reference to
Figure 22.2, dropped "at room temperature", and set the ε scale at the maximum, 451.0 nm, through `\val`.

**PC-045** — Change. The misconception box of Section 21.3 now gives the symmetric stretch of methane "its zero-point
energy, with a stationary spread of bond lengths", says that it lacks "not the vibration but rather a changing
dipole", and describes the mode as "a displacement along this mode lengthens or shortens all four C–H bonds
together". The zero-dipole conclusion stays.

**PC-157** — Change. C25.5(a) and its solution now speak of "the root-mean-square momentum nh/(2L)" of a box state,
as Section 15.1 does. Example 14.3 needs no change: the Chapter 14 triage found that its plane waves over whole
wavelengths do have sharp momenta.

**PC-563** — Change. The misconception box of Section 17.1 now says "Its mean kinetic energy is positive" in place of
"Its kinetic energy is positive, as every kinetic energy is", which the zero-energy ring state of Section 16.1
contradicts.

**PC-065** — Change. Section 20.2 now states the electron count of its neutral chain: "has one π electron per carbon,
so its N electrons fill its levels up to n = N/2".

**PC-647** — Change. Section 4.1 now says that "the fraction on the left concentrates more narrowly around one half"
in place of "the even split takes over", and the first sentence of the Figure 4.2 caption reads "the more narrowly
its microstates crowd around the even split". The exact even split becomes less probable as N grows; the band
around it is what takes over.

**PC-403, PC-195** — Change. The Chapter 25 lead had already brought the quotation in Section 25.4 in line with the
new sentence of Section 2.3. The two paraphrases of the old sentence in Sections 13.2 and 13.3 now read "take up more
energy per kelvin as the temperature rises", the Section 2.3 wording.

**PC-389** — Change. Section 25.2 now calls the Boltzmann ratio "the population ratio in Eq. 22.3", because line
strengths also depend on the transition strength.

**PC-297** — Change. P25.12 and its solution no longer call 1333 cm⁻¹ a measured fundamental: the symmetric stretch is
"the value deduced for it alone from two Raman bands", the wording of Section 22.5. The numbers are unchanged.

**PC-047** — Change. Section 24.1 now says "in the vector model" at its two spin-cone statements, the stationary
state on its cone and the α spin at 54.7° in the misconception box, as Section 16.2 does for orbital angular
momentum. Table 24.1 was not touched.

**PC-445** — No change in this pass. The Chapter 22 lead already wrote "Starting from the equilibrium bond length of
carbon monoxide" at the opening of Section 22.2.

**PC-160** — Change. The caption of Figure 15.7 now reads "Probability density per unit of the scaled displacement y,
against y: (a) the ground state …", because ψ₀ is normalized per unit of x and the plot shows the density per unit
of y.

**PC-837** — No change in this pass. The Chapter 18 lead already added the marked row "1.6875 (variational minimum,
filled circle)" to the Figure 18.2 CSV from the script's own value.

**OS [114]** — Change. The C20.6 solution now writes its two inline derivatives with a slash, dζ^{1/2}/dζ and dE/dζ,
as Chapter 19 did.

**PC-751** — Change. The index now routes "hydrogen-like" to "hydrogenic" and "azimuthal quantum number" to "orbital
angular momentum quantum number", the two "also called" names of Chapter 17.
