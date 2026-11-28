# English source issues, Chapter 13 (translator, 2026-11-24)

From English 2.1 (`book/src` at 0130b9a0). No source error found (no wrong sign, mislabeled figure or number that
contradicts the text). No "source wording?" flag either: where the English is idiomatic ("runs away", "starve the
short waves that classical physics overfeeds", "frozen out"), the Spanish states the meaning the section supports.

## Added by the fixer (2026-11-24, from check flags E2, E3 and "Source wording?")

- `book/src/ch13_02.tex:72-73` ("At long wavelengths, far in the infrared beyond the range of Figure ...") and
  `book/src/ch13_02_solutions.tex:115` (challenge `rjlimit`: "the classical law holds only far in the infrared"):
  the wavelengths meant start at the value `s132-c2-lam` computed in the challenge, which is mid-infrared by the usual
  ranges, so "far in the infrared" can be read as the named far-infrared region. Wording only; the numbers are right.
  English 2.2 candidate: "at long infrared wavelengths". The Spanish follows the meant physics: *muy dentro del
  infrarrojo*, not *infrarrojo lejano*, and names no region the English number does not state.
