# Hinweise für OS, Kapitel 3

Übersetzer Kapitel 3 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **ΔH_reverse, ΔH_forward (Gl. 3.1, eq-ch03-trn-reverse)** stehen als $\Delta H_{\rueck}=-\Delta H_\mathrm{hin}$,
   mit dem Makro `\rueck` aus `macros/common.tex`. Die Indizes sind buchinterne englische Wörter; ich habe D1
   (forward/reverse → hin/rück) übertragen. Die §4a-Tabelle nennt diesen Fall nicht; bitte bestätigen.
2. **Erste Verwendung der englischen Indizes (§4a).** Kapitel 0–2 verwenden keinen Prozessindex; erklärt sind daher in
   3.1 trs, vap, fus, sub, c und r, in 3.2 f und at, jeweils kurz in Klammern („trs von engl. *transition*,
   Umwandlung“). r steht bei der Definition der Reaktionsenthalpie, zwei Absätze nach dem ersten Auftreten von
   Δ_r in der thermochemischen Gleichung, weil der Begriff erst dort definiert wird.
3. **Englisch einmal nennen (§3b):** *mole of reaction* und *extent of reaction* (3.1), *differential scanning
   calorimetry* (3.3), wie `english_gloss_candidates.md` vorsieht. Zusätzlich die Alternativen der Termbank:
   „(Umsatzvariable)“, „(stöchiometrische Zahl)“, „(Hessscher Wärmesatz)“, „(Kalorimeterkonstante)“,
   „oft Verdampfungswärme / Bildungswärme genannt“ (das Englische nennt „heat of …“ selbst).
4. **Ethen, Ethin, Octan** (Tabelle 3.2 und Text) statt Ethylen, Acetylen, Oktan: IUPAC-deutsche Namen nach
   stil_de.md §4. „Acetylen“ ist in der Technik (Schweißen) noch üblich; Alternative: „Ethin (Acetylen)“ einmal.
5. **Nährwertangaben (3.2):** „Food labels count energy in kilocalories“ → „nennen die Energie *auch* in
   Kilokalorien“, weil Nährwertangaben in der EU Kilojoule und Kilokalorien angeben; ohne „auch“ wäre der Satz für
   deutsche Leser falsch.
6. **Brennwert und Heizwert** für „higher and lower heating value“ (3.2): die deutschen Normbegriffe (DIN 5499),
   nicht übersetzt („oberer/unterer Heizwert“ ist veraltet).
7. **Heizrate (3.3, DSC)** statt „Heizgeschwindigkeit“: in der DSC der übliche Begriff (K/min); die Regel
   „Rate nie für Reaktionsgeschwindigkeit“ betrifft ihn nicht. Bitte bestätigen.
8. **Exzesswärmekapazität** für „excess heat capacity“ (3.3, kursiv eingeführt wie im Englischen); in der
   deutschen Biophysik belegt, auch „Überschusswärmekapazität“.
9. **Wortwert `s33-lys-nlabs`** (englisch „six“) erscheint im Satz „Als sechs Labore Lysozym … maßen“; er gehört in
   `strings/ch03_03.py` (deutsch „sechs“), sobald die Zeichenkettenwerkzeuge bereit sind. Bis dahin druckt der Bau
   „six“.
10. **„A careful thermochemist“ (3.1, letzter Satz)** → „Wer sorgfältig thermochemisch arbeitet, …“, um
    weder „Thermochemiker“ noch eine Doppelform zu setzen.
