# Kapitel 0: Notizen für OS

Übersetzer Kapitel 0 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Each item: the choice, then one line of
reason.

1. **Subscripts explained at first use in the book (stil_de.md §4a).** Δ_r in 0.1: „(Index r von engl.
   *reaction*)"; v_rms in 0.2: „(Index rms von engl. *root mean square*)"; V_i, V_f in 0.2: „(Indizes i und f
   von engl. *initial* und *final*)". Reason: Chapter 0 is the first use of all three; r is on the §4a list,
   rms and i/f are kept English abbreviations that the list does not name either way. Drop i/f if you count
   them among the self-explanatory ones.
2. **A_s (surface area of the oil film: Example 0.3 and the solutions of `prc-ch00-est-teaspoon`,
   `prc-ch00-est-rayleigh`)** kept, explained once: „(Index s von
   engl. *surface*)". Reason: a book-specific English subscript missing from the §4a table; changing it to
   A_O would be a new symbol. Proposed for the §4a table (terms_new.md).
3. **Franklin's quotations and the label's "virtually complete"** are given in German in „…“ („nicht mehr
   als ein Teelöffel voll“, „vielleicht einen halben Acre“, „praktisch vollständig“). Reason: an English
   quotation in a German text needs a translation anyway; the source is named in the text.
4. **US "Calories"** appear once in quotation marks („Calories“), then as „Kalorien“. Reason: the English
   capital-C distinction (Calorie = kcal) cannot be shown in German, where every noun is capitalized.
5. **"decades per day" → „Größenordnungen pro Tag"**, also „senkt die Gerade um 0,301 Größenordnungen".
   Reason: locked in termbase G; „Dekaden" would be the lab-jargon alternative.
6. **"sealed flask of nitrogen" (0.2, chain rule) → „verschlossenes Gefäß"**, not „Kolben". Reason: the
   next subsection's piston is also „Kolben"; the term base allows „Gefäß" for a bare container.
7. **"U.S. Standard Atmosphere" → „US-Standardatmosphäre"**. Reason: a proper name; German
   „Normatmosphäre" usually means the ISA/DIN atmosphere, which is a different table.
8. **Example statements** with English imperatives ("Decide …", "Estimate …") are written „Zu entscheiden
   ist …", „Gesucht ist …", as in the pilot; „Sie" only in „Jetzt Sie" and the practice items.
9. **The antiderivative is not named.** The English writes "Such a function is written ∫f dx" without a
   name; the German follows it. Every German student knows „Stammfunktion“ (term base B, Kap. 0); adding
   it once would be a one-word addition for you to decide.
10. **Brunswick → Braunschweig; "specific gravity" → „relative Dichte"; "bulk oil" → „gewöhnliches
    flüssiges Öl"; "cup of a food label" → „Tasse („cup“) einer US-Nährwertangabe"**. Reason: the German
    names of the place and the quantity; „bulk" has no short German counterpart outside materials science.
    In Table 0.2 the row "Luminous efficacy" reads „Strahlungsäquivalent“ (the full „photometrisches
    Strahlungsäquivalent“ stands in the text): the full name made the table 46 pt too wide (build check).

## Tools

- `translations/de/strings/README.md` exists but does not end with `STATUS: READY` (checked 2026-11-22), so
  `strings/ch00_01.py`, `ch00_02.py`, `ch00_03.py` (four figures: alt texts, long descriptions, labels,
  CSV headings) are not written yet.
- `tools/numbers_de.py` reported a typed number "02" in `ch00_02.tex` that is not there: in German mode it
  deletes `\,` before counting, so `$N=N_0\,2^{-t/t_{1/2}}$` (copied from the English) reads as `N_02`.
  Worked around with a space, `N_0\, 2^{…}` (no change in print); the tool should replace `\,` by a space
  rather than delete it, or only between digits.
