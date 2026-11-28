# German edition: open decisions for OS (2026-11-23)

From Section IX of the Codex audit (`codex_audit_2026-11-23/`) and today's comment round. None blocks a build; each
needs a choice of scope or style, not a correction. Recommendation of the release session after each.

1. **Quellen pages**: the generated source pages keep English locator notes beyond the citation titles. Translate the
   notes, or add one German sentence saying they stay in English? *Recommend: the German sentence (the sources are
   English documents; translating locators adds risk and no value).*
2. **Forbidden-form rules in the term base are too broad**: "Effizienz" (FRET transfer efficiency) and "Flasche" (gas
   cylinder) are correct in context but hit "never" rules. *Recommend: scope the two rules; change no occurrence.*
3. **Preface claim**: it says titles were checked against commercial books, but the German titles were newly written
   and not compared with German commercial books. *Recommend: qualify the sentence for the German edition ("the English
   titles were checked …"), no new comparison.*
4. **Front matter**: German source paths in the instructors' note, and how the German title line relates to the English
   DOI on the copyright page. *Recommend: German paths added; the copyright page names the English edition's DOI as the
   source and says the German edition has none yet.*
5. **"frontal"** for axial overlap (Ch. 19): deliberate. *Recommend: keep.*
6. **"freies Paar"** in compact figure labels (Ch. 20), short for freies Elektronenpaar. *Recommend: keep in labels,
   full form in alt texts.*
7. **Table head "Linear, Rotationen"** (Ch. 21). *Recommend: "Lineare Funktionen, Rotationen" if it fits the column.*
8. **"Fingerprint-Bereich", "bemaltes Bienenstockbrett"** (Ch. 22): weak-evidence terms. *Recommend:
   "Fingerprint-Bereich" stays (common in German teaching); check the second against the English figure.*
9. **"radiativ" beside "strahlungslos"; "Geschwindigkeitsgleichungen" rather than "Ratengleichungen"** (Ch. 23).
   *Recommend: "strahlend"/"Strahlungs-" for radiative, "Ratengleichungen" in photophysics, where it is the usual term.*
10. **"Relaxationsrate"** (Ch. 24, back matter) is the usual NMR term but conflicts with the "never Rate" rule.
    *Recommend: a scoped exception in the term base.*
11. **"Multiplikationsregel" (Ch. 25) against "Abzählregel" (Ch. 4)**; configuration tuples printed with commas.
    *Recommend: one book-wide term, Abzählregel; semicolons in tuples need a `\val` format option, later.*
12. **"aktivierter Komplex" bridged to "Übergangszustand"; statistical mechanics vs statistical thermodynamics** as
    names. *Recommend: keep the bridge; "statistische Thermodynamik" as in German course names.*

Also open from OS's comments: Fig. 1.6 legend position, "Isofläche" (term check), and writing the formula-placement
rule (P4) into stil_de.md.
