# Version 2: rule-file changes from your decisions of 2026-11-21

Every change carries "(OS, 2026-11-21)" in the file and a row in `spec/CHANGELOG.md`. D24 (precision) is not
written: §7's precision text is unchanged until you answer. No version numbers were changed.

## formatting.md

- **§1, back matter (D28):** "… diatomic constants, ionization energies, character tables)" → "… ionization
  energies). Character tables stay in Section 21.2, where they are used."
- **§3, chapter end (D47):** "Practice and challenges … (no fixed number of math-skill items; see §10)" → adds
  "and two conceptual items per chapter (§10)".
- **§5, box titles (D22):** In practice row: title printed as "In practice" plus the title → "In practice:" plus the
  title. New bullet: every box title is label, colon, title ("Example 10.2: …", "In practice: …") in both
  editions, with a no-break space after the colon so the label never ends a line alone.
- **§6, new bullet (D26):** in inline math a denominator of more than one symbol is grouped: 1/(πT₂), E_a/(RT),
  never 1/πT₂ (ISO 80000-2; MathML otherwise reads a/bc as (a/b)c).
- **§6, new bullet (D27):** step labels follow the reaction in a second aligned column, plain numbers:
  "A + M ⇌ A* + M (1, −1)"; a remark joins with a comma, "(1, −1), fast".
- **§7, numbers (D25):** "commas for thousands in prose (12,400)" → "in prose, four-digit numbers stay ungrouped
  (1000) and commas group thousands from 10,000 (12,400)".
- **§10, solutions (D29):** adds "Version 2 defers the answers-only edition: print keeps the full solutions, and in
  the HTML each item links forward to its solution."
- **§10, new bullet (D47):** two conceptual practice items per chapter, answered in words; each first in the
  practice group of its section; written answer of at most about 60 words, no script function; checked like a
  Common misconception box; "(Concept)" only where it helps; never "Discussion questions".
- **§11, fonts (D30):** "math: TeX Gyre Termes Math." → "… except the Greek ν (U+03BD, U+1D708), taken from STIX Two
  Math so that it never reads as an italic v, in print, in the HTML CSS and in the figures."

## figures_and_accessibility.md

- **§1, table (D21):** new row "Modern scientific images (micrographs, spectra, photographs of samples and
  instruments, such as the quantum corral of Figure 15.5) | third-party images under §1a | as supplied".
- **§3, fonts (D30):** adds "The Greek ν (U+03BD, U+1D708) comes from STIX Two Math in every figure, as in the text."

## style_guide.md

- **§7, punctuation (D23):** new bullet "Put a comma after an introductory phrase or clause of four or more words,
  and after any introductory phrase that ends in a symbol, a number or an equation ("For l = 0, the …")."
- **§12, practice (D47):** "Every answer is computed by the section's script …" → adds "The exception is the two
  conceptual items per chapter, which carry a written answer."

## notation.md

- **§1, typography (D30):** adds "The Greek ν is set from STIX Two Math so that it never looks like the italic v;
  the symbols stay as listed."
- **§3, [B] (D31, PC-070):** "amount concentration" → adds "in gas kinetics [B] may be a number concentration in
  molecule cm⁻³, the unit then always stated".
- **§6, g (D31, PC-072):** "nuclear or electron g-factor (degeneracy g is Part V only)" → "nuclear or electron
  g-factor: g_e from Section 17.3 (electron spin), g in Part IV; degeneracy g only in Part V".
- **§6, new group (D31, NEW-ch21-1):** "Molecular symmetry (Chapter 21)": R (operation), **D**(R) (matrix
  representative), χ(R) (character), Γ, Γᵢ (representation, species), h (order of the group), n(Γᵢ).
- **§7, new row (D8):** α, the Lagrange multiplier of the condition ΣNᵢ = N in Section 25.1 (β is that of the
  energy condition). Not in the orchestrator's list, but D8's option 1 names it.
- **§8, collisions (D31):** g row "Degeneracy only in Part V, g-factor only in Part IV" → "Degeneracy only in
  Part V; g-factor in Part IV, and g_e from Section 17.3 on". New row h: "Order of a group in Chapter 21 only;
  Planck constant elsewhere".

## Left for you

- `CLAUDE.md` still says the full solutions are a companion PDF and collapsible in the HTML (D29 defers that).
  Outside `spec/`, so not edited. The page-target history in `formatting.md` §1 ("about 525 once the full
  solutions moved to a companion PDF") is also left as written.
- `voice_textbook.md` §4 model passage has "At still higher pressures the repulsive cores take over", a four-word
  opener without the comma D23 now asks for. Not edited.
- Added by the orchestrator after this summary: a collision row for *α* in `notation.md` §8 (expansion coefficient in
  Part I, Coulomb integral and spin function in Part III, Lagrange multiplier in Section 25.1 only), because D8's new
  symbol meets existing uses.
- D24 (approved later the same evening): `formatting.md` §7 gains the precision rule (scripts round once, at printing; prose at most three significant figures unless the argument needs more; tables, data cards, Method lines and solutions keep full precision; "room temperature (298 K)" or 25 °C where 298.15 K is not meant).
