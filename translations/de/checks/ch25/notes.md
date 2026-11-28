# Chapter 25: notes for OS

Translator, 2026-11-22 (Claude Opus 5.5, claude-opus-5-5). At most ten items; each with my choice and one line of reason.

1. **W_sur, N_upper/N_lower.** I wrote W_Umg (analog to ΔS_sur → ΔS_Umg, D17) and, in 25.1 solution P (laser),
   N_o/N_u (analog to E_upper/E_lower → E_o, E_u, §4a), with "für das obere und das untere Niveau" in the same
   sentence. Neither index is in the §4a table yet.
2. **"heaviest configuration"** is „Konfiguration größten Gewichts" (or „mit dem größten Gewicht"), not the calque
   „schwerste Konfiguration"; the term base has Gewicht (statistisches Gewicht).
3. **"falls by the factor exp(−Δε/k_BT)"** (several places, 25.1, 25.2) is rendered „wird mit dem Faktor …
   multipliziert" or „schrumpft auf das …-Fache": German „sinkt um den Faktor e^{−x}" means division by a number
   below 1, that is, a rise. Same in the long description of Figure 25.ladder.
4. **"Answer:" lines of the solutions** are „Ergebnis:" (stil_de.md §5 names „Ergebnis" for the Your-turn answer;
   Chapters 0–21 had no solution answer lines, so there was no precedent).
5. **Schottky heat capacity.** „die Schottky-Wärmekapazität, auch Schottky-Anomalie oder Zwei-Niveau-Wärmekapazität
   genannt": the term base asks for „Schottky-Anomalie" once; I merged it with the English's own alternative.
6. **Photo of the hydrogen sphere (Fig. 25.sphere), long description.** The red sign is quoted in English,
   „Liquefied hydrogen, flammable gas", with a German gloss in parentheses, following the 13.3 rule (render the
   label as it is). The English's "pipes marked hydrogen" became „als Wasserstoffleitungen beschriftet".
7. **Figure 25.weights tick labels** "6,0,0,0,1" read as decimal commas in German; the strings module writes them
   with a space after each comma (smaller font for the two long ones). In Figure 25.n2 the label „Schwingung"
   is set at 6 pt so that it fits inside its band.
8. **Numbers gate false positive.** `tools/numbers_de.py` reports "2.9 typed in German, not in the English" for
   ch25_04_solutions: the English "x=2.9" is removed by the tool's version-string exemption (`\w+=\d+.\d+`, meant for
   python=3.12), the German "x=2{,}9" is not. The German is correct; the tool needs a fix (I did not touch it).
9. **Register in the opener.** "the air around you" became „in der Luft um uns herum" (no „Sie" in running text);
   the example statement "Use Θ_V = …" became „Gegeben ist Θ_V = …" for the same reason.
10. **"normal hydrogen"** is „Normalwasserstoff" (n-H₂), not in the term base; see terms_new.md.
