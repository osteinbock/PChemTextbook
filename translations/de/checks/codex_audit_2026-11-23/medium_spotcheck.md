# Spot check of the 41 medium-confidence edits (commit 947f7a24), 2026-11-23

Independent check by Claude Opus 5.5 (claude-opus-5-5): 10 items spread over `medium_decisions.md`, old and new German compared in context (`git show 947f7a24`); English consulted for S05 and M22. Nothing edited.

Result: 8 BETTER, 2 EQUAL, 0 WORSE. The judge's "apply all" was not too eager on this sample.

| Item | Verdict | Why |
| --- | --- | --- |
| H01 (ch00_02) | BETTER | Old "dass eine Kurve, die ... multipliziert ist, schließt ... ein" broke dass-clause word order and had the curve "enclose a product"; new is grammatical and says area. |
| H23 (ch04_03) | BETTER | "anhand ihrer Leistungszahl ..., also des Verhältnisses ... zu der Arbeit, die wir aufwenden" fixes the ungoverned apposition and the anglicism "Arbeit bezahlen". |
| H32 (ch07_02) | BETTER | "reinen Stoffstrom" removes the electric-current reading of bare "Strom". |
| H47 (ch07_05) | BETTER | "sodass auf X mol Wasser Y mol Ionen kommen" is the native ratio phrasing; old "sich die Flüssigkeit mit ... teilen" was a calque. |
| H64 (strings ch07_05) | BETTER | "weichen ... nach oben von ihr/ihnen/ihrer Geraden ab" replaces odd "biegen darüber ab"; referents check out at all three sites. |
| M09 (ch03_03_solutions) | BETTER | "ändern sich mit der Temperatur fast gleich stark" is unambiguous; old "ändern sich fast gleich mit der Temperatur" could read as "almost the same". |
| M22 (strings ch04_02 alt) | BETTER | Repeating "Flüssigkeiten" kills the "leichte Säuren" misreading; matches English "acids and light ones below". |
| S05 (ch10_02) | EQUAL | Cleaner sentence, but it drops the English "the reactant must pass through something in limited supply" (the bottleneck idea the checkout analogy rests on); not wrong. |
| S15 (ch11_01) | BETTER | "des gemessenen präexponentiellen Faktors zum vorhergesagten" fixes the genitive/dative clash on the shared noun. |
| G01 (ch25_01) | EQUAL | Clearer than "mit ihrem Faktor ... pro Stufe", but "Die sieben Moleküle ..., deren Besetzung" loosely gives the molecules an occupation (the levels have it); a wash. |
