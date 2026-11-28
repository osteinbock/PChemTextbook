# Korrekturen nach dem Sprachprüfer, Kapitel 7

Übersetzer Kapitel 7 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage:
`checks/ch07/lang_flags.md` (50 Flaggen) und die vorläufigen Entscheidungen zu os_items_full.md 25–27.

**Übernommen:** alle 10 Fehler (L1 über die Wortwerte in `strings/ch07_04.py`: vier, acht, acht; L2–L10 im Text),
alle 21 Should-fix (L11–L31) und alle 19 Vorschläge (L32–L50), mit einer Abwandlung:

- **L15 abgewandelt:** „bei einem Stoffmengenanteil von einhalb" wird „bei gleichen Stoffmengen beider Komponenten"
  (7.2) bzw. „bei gleichen Stoffmengen von A und B" (V7.4 und Lösung), nicht „von 0,5": eine getippte Dezimalzahl,
  die das Englische nicht tippt („one half"), verstößt gegen Regel 1 und die Zahlenprüfung; in der binären
  Mischung ist die Aussage dieselbe. „gegenüber" → „verglichen mit" wie vorgeschlagen.

**Abgelehnt:** keine.

**OS-Punkte (vorläufig):** Stoffnamen als Indizes groß bleiben ($x_\mathrm{Ethanol}$); die Glosse
„(engl. *van 't Hoff factor*)" in 7.3 ist gestrichen (fast gleichlautend, §3b); „Fluchttendenz" bleibt;
„Mindestarbeit" durchgehend (7.3: „kleinste Arbeit" ersetzt, dazu „Mindestdruck", „Mindestenergiebedarf").

**Abbildungen:** `strings/ch07_01.py` bis `ch07_05.py` ausgefüllt; alle zehn Vorschauen angesehen. Gekürzt oder
verschoben: Achsentitel in 7.2 (Raoult, Abweichungen) ohne „in der Flüssigkeit" ($x$ bezeichnet nach notation.md die
Flüssigkeit), „Flüssigkeits-\nkurve" zweizeilig und „Flüssigkeit + Dampf" kleiner (7.4), y-Achse in 7.5 zweizeilig.
