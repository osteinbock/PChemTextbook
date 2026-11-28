# Fehler in der englischen Quelle, Kapitel 15

Übersetzer Kapitel 15, 2026-11-22. Gelesen: `book/src/ch15_opener.tex`, `ch15_01*.tex`, `ch15_02*.tex`, `ch15_03*.tex`
(commit 976908b), mit den Werten aus `book/compute/out/ch15_01.tex` bis `ch15_03.tex`.

1. **Symbol $a$ zweimal belegt in Abschnitt 15.3.** In der Herleitung „Checking the lowest state" ist
   $a=\mu\omega/(2\hbar)$ (Einheit m⁻², Exponent $ax^2$); in V15.x `chl-ch15-osc-virial` heißt die Breite der
   Gauß-Funktion ebenfalls $a$, mit $a^2=\hbar/(2\mu\omega)$ (Einheit m²), also ein anderer Wert im selben Abschnitt. Die
   Aufgabe sagt selbst, dass $\sigma$ umbenannt wird; ein Leser, der von der Herleitung kommt, kann die beiden $a$
   verwechseln. Übersetzt wie im Englischen. Vorschlag für den Herausgeber: in der Aufgabe beim $\sigma$ aus
   Gl. eq-ch14-bor-gauss bleiben.

Sonst keine Fehler gefunden. Die in Worten genannten Größen passen zu den berechneten Werten (zum Beispiel
`s152-f5-round` = 10 zu „changes about tenfold", `s153-tab-o2-r` = 7,63 als nächstkleinere Stufe nach Iod mit 1,04,
`s151-qe-ratio` = 15 zu „the factor π² higher" gegenüber `s151-ub-ratio` = 1,5).
