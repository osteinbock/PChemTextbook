# Notizen für OS, Kapitel 12

Übersetzer Kapitel 12 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Höchstens zehn Punkte; je die getroffene Wahl und
ein Satz Begründung.

1. **flux.** `\term{Stoffmengenstromdichte}` (engl. *flux*) für $J_\mathrm{B}$ in mol m⁻² s⁻¹, wie die Termbank für
   Stoffmengen vorgibt; allgemein „Stromdichte", für Impuls und Energie „Impulsstromdichte", „Energiestromdichte", für
   $J_q$ „Wärmestromdichte". Die englische Umschreibung von $J_q$ („energy transferred as heat per unit area and time")
   ist erhalten, der Name „Wärmestromdichte" steht als Apposition dabei, weil ein deutscher Text die Größe so nennt.
2. **encounter.** Durchgehend „Zusammentreffen" (Termbank, und so vermutlich der `\term` in 11.1), nicht „Begegnung";
   „rate of encounters" ist „Geschwindigkeit der Zusammentreffen".
3. **encounter-limited reaction.** Nach der Termbank `\term{diffusionskontrollierte Reaktion}`; daneben
   `\term{diffusionskontrollierte Geschwindigkeitskonstante}`. Der Abschnittstitel heißt deshalb „Diffusion in
   Flüssigkeiten und Diffusionskontrolle"; die englische Unterscheidung „encounter-limited" geht verloren, wie die
   Termbank es will.
4. **cleft height.** „Spaltbreite": Im Deutschen nennt man den Abstand der beiden Membranen die Breite des
   synaptischen Spalts. Die Abbildungstexte (fig2, Kreis „bei der Spaltbreite") müssen das übernehmen.
5. **stick / slip.** „Form für Haften" / „Form für Gleiten" (Strömungslehre: Haft- und Gleitrandbedingung); ein fester
   Lehrbuchname für die beiden Formen der Stokes-Einstein-Beziehung ist mir nicht bekannt.
6. **pair diameter (11.1).** „der Stoßdurchmesser des Paares aus Abschnitt 11.1"; hängt davon ab, wie der Übersetzer
   von Kapitel 11 „pair diameter" wiedergibt (nicht in der Termbank).
7. **Symbole.** $v_\mathrm{mean}$ ist nach D20 durchweg $\langle v\rangle$. $x_\mathrm{rms}$ bleibt (rms international);
   $k_\mathrm{d}$ erscheint im Buch zuerst in 12.2, „d" (Diffusion) ist deutsch lesbar und wird nicht erklärt.
   „root-mean-square displacement" heißt „quadratisch gemittelte Verschiebung" (wie „quadratisch gemittelte
   Geschwindigkeit"), „mean square distance" $\langle r^2\rangle$ „mittleres Abstandsquadrat".
8. **Beispielaufgaben.** Die englischen Imperative der Aufgabenstellung („Estimate …") sind wie im Piloten unpersönlich
   wiedergegeben („Gesucht ist eine Abschätzung …"); „Sie" steht nur in „Jetzt Sie", Übungen und Vertiefungsaufgaben.
9. **Gesetzesnamen ohne `\term`.** „Newton's law of viscosity" → „Newtonsches Reibungsgesetz", „Fourier's law" →
   „Fouriersches Gesetz", „diffusion equation" → „Diffusionsgleichung" (Strömungslehre und Wärmeübertragung; nicht in
   der Termbank, siehe terms_new.md).
10. **Biologie-Wörter.** „saline" → „Kochsalzlösung", „cytoplasm" → „Cytoplasma" (fachsprachliche Schreibung statt
    „Zytoplasma"), „carbonic anhydrase II" → „Carboanhydrase II".

## Tools

- `translations/de/strings/README.md` endet (Stand dieses Laufs) nicht mit `STATUS: READY`, und
  `translations/de/BUILD.md` existiert nicht. Die Figurenmodule `strings/ch12_01.py`, `strings/ch12_02.py` und der Build
  von Kapitel 12 stehen daher aus.
- Kein Werkzeugfehler. Hinweis für Übersetzer: Bash-Heredocs mit `python` verlieren Backslashes (bekannt); Ersetzungen
  in LaTeX besser mit dem Edit-Werkzeug.
