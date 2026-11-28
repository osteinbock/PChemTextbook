# Fehler in der englischen Quelle, Kapitel 14

Übersetzer Kapitel 14, 2026-11-22. Gelesen: `book/src/ch14_opener.tex`, `ch14_01*.tex` bis `ch14_04*.tex` (commit
976908b), mit den Werten aus `book/compute/out/ch14_0*.tex`. Keine Fehler in Zahlen, Vorzeichen oder Querverweisen
gefunden; zwei lose Formulierungen:

1. **ch14_04.tex:305** „The electron that Section 14.3 placed in a *mixture* of the plane waves“: Der Zustand ist eine
   Überlagerung (superposition); „mixture“ bezeichnet in der Quantenmechanik einen gemischten Zustand. Deutsch steht
   „Überlagerung“. Vorschlag für das Englische: „superposition“.
2. **ch14_02.tex:267** „a plane wave whose *wavenumber* $k_0$ sets the central wavelength $2\pi/k_0$“: $k_0$ ist die
   Kreiswellenzahl (angular wavenumber, so in 14.1 eingeführt); „wavenumber“ allein ist im Buch $\tilde\nu$. Deutsch
   steht „Kreiswellenzahl“. Ebenso ch14_03.tex:358 „the wavenumber is $k=\hbar k/\hbar$“.
