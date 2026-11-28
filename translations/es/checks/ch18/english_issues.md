# English source issues, Chapter 18 (translator, 2026-11-24)

From English 2.1 (`book/src` at 0130b9a0). No source error found (no wrong sign, mislabeled figure or number that
contradicts the text).

- Source wording? `book/src/ch18_03.tex:178-179`: "The same holds for β(1)β(2) and for [α(1)β(2)+β(1)α(2)]/√2, the
  second although each of its terms has opposite values of m_s." "The second" means the second of the two functions
  named in this sentence, but the paragraph has just listed three spin parts, so a reader may count α(1)α(2) as the
  first. The Spanish says *en este último caso* ("in the latter case"). Candidate for English 2.2: "the latter
  although …".

Added by the fixer (2026-11-24), from the checker's "Source wording?" list (`check_flags.md`):

- Source wording? `book/src/ch18_02.tex:155-156`: "the two electrons repel each other on average as strongly as two
  point charges a distance 8a₀/(5Z) apart". What is equal (Eq. 18.8) is the average repulsion energy, not the force;
  "have the same average repulsion energy as" would be exact. The Spanish now says *tienen en promedio la misma
  energía de repulsión que* (flag E9). Candidate for English 2.2.
