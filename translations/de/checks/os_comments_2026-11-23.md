# OS's comments on the German edition, 2026-11-23 (sample reading), sorted by pattern

OS: "Try to see this a sample that aims to reveal patterns." Page numbers are
those of the German whole-book PDF of 2026-11-22. Each pattern gets a book-wide fix or a checker rule, not only the
places OS saw. English-source items are at the end and go to English 2.1, not to the German alone.

## P1. US units and US everyday references (book-wide scan, replace or convert through `\val`)

- p. 2, Chapter 0 opener: "einem halben Acre beruhigte" means nothing to German readers → "rund 2000 Quadratmeter"
  (OS's preference; the value from `\val{s03-fr-A}`, so no typed number), or "etwa 0,2 Hektar".
- p. 13: "Nehmen Sie als Glas eine Tasse („cup") einer US-Nährwertangabe, 240 mL" → a quarter liter or another German
  household measure; the number must come from a German string value of the compute script, not typed.
- p. 13: Fermi's "zehn Meilen (16 km)": keep the historical figure only if it reads naturally; otherwise km first.
- Book-wide: acre, mile, foot, inch, cup, gallon, pound, ounce, psi, °F, and US-only references (US nutrition labels,
  US curricula). A scan on 2026-11-23 found acre (0.3, opener), miles (0.3), psi (6.3, text and practice).

## P2. Curriculum assumptions that are American

- Front matter and Chapter 0 mention two semesters of calculus. German curricula differ (and the Abitur after 13
  years): name "Analysis" (and what is used from it), without semester counts.

## P3. Fluency: sentences that read like translations (needs a fluency checker)

- p. 13 (Fermi, Trinity 1945): correct but complicated, with "die die"; split into two sentences.
- Chapter 0: "Dennoch verfehlt das Gesetz für Stickstoff bei 1 bar und 300 K den Druck nur um 0,02 %, weil die Moleküle
  bei niedrigem Druck weit voneinander entfernt sind, verglichen mit ihrer Größe und mit der Reichweite ihrer
  Anziehung." OS's model: "Dennoch weicht der berechnete Druck für Stickstoff bei 1 bar und 300 K nur um 0,02 % vom
  tatsächlichen Wert ab. Bei niedrigem Druck sind die Abstände zwischen den Molekülen groß gegenüber der Molekülgröße
  und der Reichweite der Anziehungskräfte."
- p. 365: "… als R_H, die Rydberg-Konstante des Wasserstoffs, 109677,58 cm⁻¹": the ", die" apposition is awkward.
- p. 365: "Mit n₁=2 und Z=1 ist Gl. 17.6 die Formel aus Abschnitt 13.3, und ihre Konstante ist nun erklärt." → "ergibt
  Gl. 17.6 …; ihre Konstante ist damit nun erklärt" (OS).
- p. 367: "Die Wahrscheinlichkeitsdichte des Elektrons in einem Wasserstoffatom im Grundzustand ist am Kern selbst am
  größten." → "In einem Wasserstoffatom im Grundzustand ist die Wahrscheinlichkeitsdichte des Elektrons am Kern am
  größten." (OS; without the comma after Grundzustand).
- p. 370: "Er ist der Erwartungswert ⟨r⟩ = ∫ r P(r) dr von r im Sinne von Abschnitt 14.3, …": "von r" is redundant.
- p. 405: "Im Bild des Elektronenpaars bildet ein Atom eine Bindung für jedes ungepaarte Elektron, das es anbieten
  kann, und Wasserstoff mit einem solchen Elektron bildet eine Bindung." Split after "kann" ("Wasserstoff zum
  Beispiel …").
- Proposal: a fluency checker role (German only, never the English): it reads each paragraph as a German professor
  would and flags sentences whose structure comes from English: long chains joined by ", und", trailing appositions
  (", die …"), nested relative clauses ("die die"), "verglichen mit" tails, information in English order instead of
  German theme–rheme order. OS's rewrites above are its model answers.

## P4. A formula or value placed after the wrong noun (German word order)

- Ü16.4, p. 359: "… in einem Kasten, dessen Länge gleich dem Umfang eines Rings ist, 2πr, …": 2πr belongs right after
  "Umfang" ("dem Umfang 2πr eines Rings").
- p. 363: "Die tiefste Energie sollte zu dem Zustand ohne Winkelbewegung gehören, l = 0, …": l = 0 belongs after
  "Zustand" or "Winkelbewegung".
- OS: "This seems to be a pattern ... ask an agent to review German pchem text to formulate a rule if possible."
  Draft rule for stil_de.md: an appositive formula or value stands directly after the noun it names, or in
  parentheses there; never at the end of a clause after the verb, where German order pushes it in a literal
  translation of an English trailing apposition.

## P5. Word repetition

- p. 42: "Arbeit wird nur gegen eine Gegenkraft verrichtet": "gegen … Gegenkraft"; e.g. "nur bei einer Gegenkraft"
  (OS). Possibly a pattern: same stem twice in a clause.

## P6. Hyphenation and layout

- p. 19 (and Chapter 2) opening boxes: the section list breaks inside entries ("1.3 Reale Gase und Realgasfaktor"
  split badly; "Enthalpie" belongs on the earlier line). Probably the overlay's list in the opener: entries should not
  break inside, only at the separators. A build fix, book-wide.
- Table 1.1 footnote: no good hyphenation; "Kohlenstoff-dioxid" needed. Book-wide: hyphenation points for long
  compounds in narrow places (table notes, captions, box titles).
- Fig. 1.6: the legend and stick for "Anziehung: …" could sit closer to the curve (farther left). Figure strings.

## P7. Terms

- p. 8 and everywhere: "Änderungsgeschwindigkeit" → "Änderungsrate" (shorter, better; check every occurrence; a
  term-base change).
- p. 371, "Aus der Praxis: Riesenatome zwischen den Sternen": "Kohlenstoffrumpf" is unclear. The English says "the
  carbon core", the C⁺ ion left by the outer electron; German "Ionenrumpf" or "Atomrumpf" ("der Ionenrumpf C⁺").
- p. 372: "Isofläche (engl. boundary surface)": "boundary surface" is the standard English term (17.2), so the gloss is
  right; is "Isofläche" the best German term? (Term-base check.)

## P8. Front matter

- "Das Buch anpassen": runs past one page by "dieses Buch nennen, auf die Lizenz verlinken und angeben, was Sie
  geändert haben." Compress a few phrases so it fits on one page.
- "Vorwort": longer than the English one page, which is fine. Add after its last paragraph a short part "Zur
  deutschen Übersetzung" (1–2 paragraphs): how the translation was made (agents, term base from free German sources,
  language and build checks, OS's reading).

## Items that come from the English (go to English 2.1, then to both translations)

- p. 368, Kurzbeispiel (17.2): `dr` is used for a finite shell thickness (`\mathrm{d}r = … a_0` with a number), which
  reads as a differential. In English too (ch17_02.tex lines 101–106): Δr, and P(a₀)Δr as an approximation (≈).
- p. 370, Math box "Wächst eine Größe …": the English math note (ch17_02.tex line 330) is itself the source ("Such a law
  is easiest to use as a ratio" …); rewrite in English first.
- p. 374, ring condition: OS asked whether "the wavefunction must return to its own value after one full turn" misses a
  half wavelength that returns to the same value with a kink. The English (17.3 line 156) is correct: the condition is
  that ψ(φ + 2π) = ψ(φ) at every angle, not at one point. For half-integer m, e^{imφ} becomes −ψ after a full turn
  (e^{iπ} = −1), and a real standing wave sin(φ/2) changes sign everywhere except at its nodes, which is the kink OS
  describes. A clause "at every angle" would make that explicit; optional.
