# Discuss items, Chapter 21

### OS [008] — Part IV, Bunsen–Kirchhoff spectroscope engraving

Should the book add the Commons engraving (top panel, text cropped), and where? Section 13.3 already tells the
Kirchhoff–Bunsen sodium-flame story but holds its one historical image (Fraunhofer's spectrum), the rule's maximum.

- **Recommended: Section 17.3, beside its opening ("a spectroscope resolves its light into two lines").** No
  rule exception; the caption carries one sentence of history from the existing registry entry
  `kirchhoff-bunsen-solar-sodium-1860`. Before use: confirm on the file page that it reproduces a pre-1931
  publication (US public domain by date) and that the creators died more than 70 years ago, look at the scan for
  watermarks, record it in `registry/images.json`; about +0.3 page.
- Section 13.3, as a second image next to the story: the natural home, but needs OS to waive "at most one per
  section".
- Do not add: the book already shows spectroscopy history through Fraunhofer's plate.

### OS [122] — 21.3, Common misconception on infrared-inactive vibrations

OS asks whether this is really a common misconception. Keep the box with a reworded opener, or cut it?

- **Recommended: keep, and reword the opener so it claims no frequency**, for example "It is easy to assume that
  a vibration missing from the infrared spectrum does not happen at all." The box's content (the mode still holds
  zero-point energy and takes up heat) prepares the vibrational heat capacity of Part V, and students who count
  bands to count modes do make this slip. The other two Chapter 21 boxes open "It is tempting" and "Some
  students", so this opener keeps them varied.
- Cut the box (about −0.1 page): the point is made in one sentence elsewhere and the section has three other
  boxes.

### NEW-ch21-1 — spec/notation.md, group-theory symbols

Chapter 21 uses χ(R), Γ, **D**(R), h (order of the group), n(Γᵢ) and R, none listed in `spec/notation.md`, and h
collides with Planck's constant (they never meet in one Chapter 21 section). Add them?

- **Recommended: add a "Molecular symmetry (Chapter 21)" row group to §6 and an h row to §8** ("order of a group
  in Chapter 21 only; Planck constant elsewhere"), logged in `spec/CHANGELOG.md`. No text changes.
- Leave the notation file as is: the symbols are standard and defined where used, but this leaves hard rule 2
  unmet for one chapter.
