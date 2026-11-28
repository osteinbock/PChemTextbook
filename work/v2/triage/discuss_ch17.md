# Chapter 17: items for the editor-in-chief

### OS [102] — 17.1 as a whole; the Laplacian in spherical coordinates (ch17_01.tex:60–72)

The Laplacian in spherical coordinates is derived nowhere in the book: 17.1 states ∇² in r, θ, φ, and 16.3 states L̂²
in the same way ("a long but direct use of the chain rule"). Should version 2 derive it, and where should 17.1 lose
length?

1. **Keep it stated, add one (Math skill) Challenge for the radial part only, and trim 17.1 (recommended).** For a
   function of r alone, ∇²f = (1/r²) d/dr(r² df/dr) follows from the chain rule in half a page of solution, and it is
   all the ground-state Derivation needs; the angular part stays with 16.3. Trim by merging the three passages that
   compare the levels with experiment in parts in 10⁵ (ch17_01.tex:303–306, 419–422, 522–527) into one, about −0.3
   page. Net about −0.3 page in print (the solution goes to the companion PDF).
2. Add a full Derivation box for ∇² in spherical coordinates, extending the 2D polar case of 16.1. About +0.7 page;
   long chain-rule algebra that adds no physics the chapter uses.
3. Leave 17.1 as it is, apart from the PC-609 clarity fix. 0 pages.

### OS [108] — 17.3, one-electron term symbols (ch17_03.tex:278–287)

Term symbols enter in 17.3 for a single electron (²P₃/₂ for sodium's D lines and hydrogen's 2p pair) and in full in
18.4, which OS welcomed in [110]. Keep the one-electron form in 17.3, or label the 17.3 levels without term symbols?

1. **Keep them in 17.3 (recommended).** The section needs a label for each j level (Table 17.4, Fig. 17.8, the D-line
   and selection-rule paragraphs, four practice items), and 18.4 already builds on this introduction
   (ch18_04.tex:70–71, 76) and notes that sodium keeps the one-electron labels (ch18_04.tex:66–68). No change.
2. Use plain level labels in 17.3 (3p₃/₂, 2p₁/₂) and introduce term symbols first in 18.4. About −0.1 page, but it
   touches 17.3 text, Table 17.4, Fig. 17.8 labels and alt text, four practice items and their solutions, and three
   back-references in 18.4.

### PC-072 — 17.3, Eq. 17.16 (eq-ch17-spi-moment): g_e in Part III

`spec/notation.md` §6 and §8 reserve the g-factor for Part IV, but 17.3 defines g_e = −2.0023 (the sign convention
the Part IV queue confirmed) and 24.1 and 24.3 refer back to it. No degeneracy g appears in Part III, so nothing
collides. Change the rule file or the text?

1. **Amend notation.md (recommended):** in §6 and §8 write "g-factor: g_e from Section 17.3 (electron spin), g in
   Part IV; degeneracy g only in Part V", with a CHANGELOG row. No change to the book.
2. Follow the rule as written: print the number −2.0023 in Eq. 17.16 without a symbol and introduce g_e in Part IV.
   Three edits in 17.3 and its practice item, plus a back-reference in 24.1; loses the name students meet again in
   EPR.
