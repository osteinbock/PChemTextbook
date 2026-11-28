# Style guide

Version 0.1 (2026-11-11). Draft for the editor-in-chief's approval on sprint days 1–2.

## 1. Reader and register

- The reader is a second- or third-year chemistry major who has taken general chemistry,
  two semesters of calculus and introductory physics. Multivariable calculus and linear algebra
  are introduced where first needed; Chapter 0 reviews the basics. There is no math appendix.
- The register is that of a careful US college textbook: precise, plain and warm. It is not
  a research paper and not a lecture transcript.
- **Quantum ideas stay light before Part III** (OS, 2026-11-11). Thermodynamics and kinetics
  come before quantum mechanics, so where they need a quantum fact (molecules can store energy
  in rotation and vibration; some motions need more energy to get going than others), state it
  in plain words at the general-chemistry level, with a pointer to the later chapter. No
  energy levels, wavenumbers or quantum numbers in Parts I and II unless the outline asks for
  them.

## 2. Voice

The book is written in the editor-in-chief's own voice, adapted for teaching:
`voice_textbook.md` defines it and takes precedence over this section where they differ.
The basics:

- Use **"we"** for reasoning and derivations: "We now show that…", "We can rule out…".
- Use **"you"** only where the student acts: self-tests, practice items and challenges, "Try it" boxes.
- Use the active voice and the present tense. The passive is fine for standard procedures
  ("The sample is cooled at constant pressure").
- Do not anthropomorphize. Molecules do not "want", "like" or "try"; use the physics
  ("the lower-energy arrangement is more probable").

## 3. Sentences and paragraphs

- Aim for a median sentence of about 18 words. Mix long explanatory sentences with short
  declarative ones; never stack fragments for emphasis.
- Long sentences are fine; runaway ones are not. Avoid long insertions that separate a verb
  from its object or a subject from its verb ("It gathers in one place, each with a physical
  case, the tools that later chapters use" → "It gathers the tools that later chapters use in
  one place and provides for each a physical case"). A short phrase or clause before the
  subject ("While …", "At high pressure, …", "Accordingly, …") is welcome, and so is variety in
  sentence shape. When three or more clauses are strung together with "and", consider
  splitting the sentence. This is a gentle rule for drafting and editing, not a reason for
  checkers to flag long sentences (editor-in-chief, 2026-11-14).
- No rhetorical questions.
- One idea per paragraph, 3–6 sentences. The first sentence states the point; evidence and
  interpretation follow.
- Do not announce what a section will say or summarize what it just said. The chapter
  opener and the closing checklists do that job.

## 4. Claims, numbers and hedging

- Every claim about behavior carries a number, an equation or a figure reference.
  Never replace a number with "large", "small" or "significant".
- Hedge interpretations and approximations, never measured data. State an approximation's
  condition explicitly ("for p ≪ p_c", "when b/V_m ≪ 1").
- Values come from the data registry with their stated precision; computed results are
  rounded in code to the significant figures the inputs justify.

## 5. How an explanation is built

Follow this order wherever it fits:

1. the physical picture, in words;
2. the equation, introduced in words and with every symbol defined right after it
   ("where …");
3. what the equation means;
4. its limiting cases (the ideal gas, T → ∞, a → 0, and so on);
5. a number: a quick example or worked example.

- Derivations show every step, including elementary ones, and name the rule an elementary step
  uses ("using ln(a/b) = ln a − ln b"). State the assumptions before the first line and check
  dimensions at the end.
- Analogies must be concrete and physical, never motivational.
- Use "Notice that" or "Note that" to guard against a specific misreading, sparingly.
  Never use them as filler.

## 5a. The reader's mathematics

Use mathematics actively and without apology: equations carry the argument. But do not assume
the reader has retained it. Three decades of teaching physical chemistry show that many students
arrive rusty in elementary calculus, such as the integral of 1/x and the rules for logarithms.

- Explain each technique where it is first used in a chapter, in a MATH note
  (`formatting.md` §5a): integrals such as ∫dx/x = ln x, logarithm and exponential rules,
  the chain rule, partial derivatives, exact differentials, series expansions.
- Never skip "obvious" algebra; a reader who already knows it loses a second, a reader who does
  not loses the thread.
- Chapter 0 is a real refresher, with no self-check: its "Before you start" says that students
  comfortable with units, logarithms, derivatives and integrals can skim it and come back when
  a Math note sends them (OS, 2026-11-12). Practice items and challenges train the
  math the section uses, inside chemical questions; there is no fixed number of math-skill
  items, and a "(Math skill)" label appears only where it really helps (OS, 2026-11-12).

## 6. Terms

- A new term is set in **bold** where it is defined (`\term{…}`, which also makes its index
  entry), defined once, and in plain text after that. There is no glossary; the index points to
  the definition.
- Use IUPAC terms and names (see `notation.md`). When a common alternative exists, mention it
  once at first use: "standard enthalpy of formation (often called the heat of formation)".

## 7. Spelling and punctuation

- American spelling, following Merriam-Webster: behavior, vapor, color, labeled, modeling,
  percent, liter, meter.
- Use the serial comma.
- Put a comma after an introductory phrase or clause of four or more words, and after any
  introductory phrase that ends in a symbol, a number or an equation ("For *l* = 0, the …")
  (OS, 2026-11-21).
- Em dashes only in pairs, around a parenthetical qualification. No single dash for a
  dramatic pause.
- Spell out numbers one to nine in prose unless they carry a unit (3 K, 5 bar).
- US punctuation: double quotation marks, with commas and periods inside them; dates as
  November 11, 2026.

### 7a. British usage common in physical chemistry texts, and the US form we use

| Avoid (British / Atkins) | Use (US) |
| --- | --- |
| perfect gas | ideal gas |
| eqn 2.3 | Eq. 2.3 |
| dm³, mol dm⁻³ | L, mol L⁻¹ (M after it is defined) |
| ⦵ (plimsoll standard-state sign) | ° (one mention where the standard state is introduced; `notation.md` §1) |
| boiling temperature, melting temperature (as names) | boiling point, melting point |
| behaviour, vapour, colour, centre, fibre, grey | behavior, vapor, color, center, fiber, gray |
| litre, metre, tonne | liter, meter, metric ton |
| licence, practise (verb), programme, catalogue | license, practice, program, catalog |
| labelled, modelling, travelled | labeled, modeling, traveled |
| analyse, catalyse, hydrolyse | analyze, catalyze, hydrolyze |
| aluminium, caesium, sulphur | aluminum, cesium, sulfur |
| per cent | percent |
| maths | math |
| whilst, amongst, learnt, spelt | while, among, learned, spelled |
| 'single quotes', punctuation outside | "double quotes," punctuation inside |
| 11 November 2026 | November 11, 2026 |

IUPAC names that US texts also use stay: Gibbs energy and Helmholtz energy, with "Gibbs free
energy" mentioned once at first use; amount of substance, with "number of moles" mentioned
once.

## 8. Words and constructions to avoid

- Throat-clearing: "it is worth noting", "it is important to note", "it turns out",
  "in this section we will".
- Condescending words: "simply", "obviously", "clearly", "of course", "it is easy to see".
- Business or inflated vocabulary: leverage, robust, landscape, ecosystem, delve, harness,
  crucial, pivotal.
- Vague attributions ("studies show", "scientists believe"); name the source or drop the claim.
- "Very", "really" and stacked intensifiers.
- Idioms and culture-specific references that a non-native reader might not know.

## 9. Misconceptions the text must not reinforce

The *Common misconception* box addresses these directly. Elsewhere the text must simply
never imply them. Part editors extend this list.

The box's italic statement names who holds the wrong idea with "Some students …", never
"Many students …" (OS, 2026-11-13), or opens another way ("It is tempting to think that …",
"A common reading of … is …"); vary the opener so that the boxes of one chapter do not all
start alike.

- Entropy as "disorder". Use the number of accessible microstates, or the dispersal of energy
  among them.
- Breaking a chemical bond releases energy. (It always requires energy; energy is released
  when new bonds form.)
- A body "contains heat". Heat is energy transferred because of a temperature difference.
- A catalyst shifts an equilibrium. It changes the rate, not K.
- A negative ΔG means a fast reaction. Thermodynamics says nothing about rates.
- Le Chatelier's principle as an explanation. It is a qualitative summary; the reasoning
  goes through Q and K.
- Electrons move in orbits like planets.
- All motion stops at absolute zero. Zero-point energy remains.

## 10. History, sources and citations

Students read past citations, so sources stay out of the book's chapters but remain fully
traceable in the repository (decided 2026-11-11).

- **No citations in the running text, captions or table footnotes**, and no "Sources and
  further reading" section at the chapter ends. The front matter states once where data come
  from (mainly the NIST Chemistry WebBook, CODATA and IUPAC).
- **Every source is still recorded and checked**: data values in `registry/data.json` (printed
  with the data collections in the back matter), sources of historical statements in the
  registry, image credits in `registry/images.json` (printed on the credits pages, which CC BY
  requires). Each entry is checked (the DOI resolves, title and authors match).
- **Captions still say how a figure was made** when that affects how far to trust it
  ("computed from the van der Waals equation"). That is content, not a citation.
- **History:** name people and dates only when a checked source confirms them, and record that
  source in the registry. No anecdotes without a source.

## 11. Captions

- The first sentence says what the figure shows, as a finding, not a topic: "Z falls below 1
  when attractions dominate", not "Compression factor of five gases".
- Then the details needed to read it: conditions, what the line styles mean, the data source.
  A caption must make sense without the surrounding text.

## 12. Practice and challenges

- **Practice items** test one idea and have one unambiguous answer. **Challenges** take several steps
  or combine ideas.
- Every answer is computed by the section's script; the printed answer and the solution
  manual come from the same code. The exception is the two conceptual items per chapter, which
  carry a written answer (`formatting.md` §10; OS, 2026-11-21).
- Use realistic data from the registry. Vary contexts across biology, the atmosphere,
  materials, energy and the laboratory.
- No trick questions, and no wording, numbers or setups taken from commercial textbooks.

## 13. Length budgets

| Unit | Target |
| --- | --- |
| Section (the unit of work) | the outline's pages × 800 words, ± 20 percent, including boxes (a 5-page section: 3,200–4,800 words) |
| "Why it matters" / "Key idea" / "Before you start" | 40–70 words each |
| Derivation box | as long as the derivation needs; no prose padding |
| Quick example | 3–5 lines |
| Practice items per section | 4–8, plus 1–3 challenges |

**How the section target works** (decided 2026-11-11 after the Section 2.2 pilot).
The outline's page counts stay the planning unit, because they add up to the book's page
budget. Writers work to the word target, which is calibrated: the pilot section measured about
800 words per printed page with one figure and four boxes. Practice items, challenges and solutions do
not count (they print elsewhere). The target is not a floor. A writer who has covered the outline's
scope in fewer words stops; the editor then checks that nothing in the scope is missing, and
the unused pages return to the chapter. Over the upper end, cut. Twenty percent is a wide
margin: aim for the target itself, and a writer who ends below it says why in the writer note
(OS, 2026-11-12, after four of six wave-1 sections ended below the lower edge). The 800 is recalibrated from
the first five sprint sections; the average matters for the page budget, not any single
section.
