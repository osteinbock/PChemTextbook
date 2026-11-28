# Hinweise für OS, Kapitel 1

Übersetzer Kapitel 1 (Claude Opus 5.5, `claude-opus-5-5`, hohe Stufe), 2026-11-22. Grundlage: book/src, Commit 976908b.

1. **Gasflasche.** „Gas cylinder“ (Eröffnung), „a cylinder in a welding shop“ (Beispiel 1.1), „laboratory cylinder“
   (V1.6) und „gas cylinder“ (Irrtumskasten 1.4) heißen „Gasflasche“; so sagt es jede deutsche Werkstatt und jedes
   Labor. Nur wo das Englische „steel cylinder“ sagt (Beispiel 1.3, Einleitung 1.4), steht nach Termbank G
   „Stahlzylinder“. Für die Fahrzeuge in 1.3 („a cylinder holds …“) steht „Tank“. Vorschlag: Termbankzeile
   „gas cylinder → Gasflasche“ ergänzen; „Stahlzylinder“ klingt für eine Gasflasche ungewohnt.
2. **Namen der Gasgesetze.** Boyle's law → „Gesetz von Boyle-Mariotte“, Charles's law → „Gesetz von Gay-Lussac“,
   Avogadro's law → „Gesetz von Avogadro“ (Indexeinträge deutsch). Bei Gay-Lussac steht einmal „(im Englischen nach
   Charles benannt)“, weil Studierende sonst in englischer Literatur „Charles's law“ nicht wiedererkennen; das ist
   ein Zusatz in der Art von §3b. Bitte bestätigen oder streichen.
3. **Index c bei T_c.** Bei der ersten Verwendung (1.4) steht „(Index c von engl. *critical*)“. stil_de.md §4a
   führt c für „kritisch“ nicht in der Liste der zu erklärenden Indizes; da „c“ im Deutschen nicht an „kritisch“
   erinnert, habe ich es als neuen Fall behandelt. Bitte entscheiden; Streichen ändert sonst nichts.
4. **\term in der Grundform.** Ich habe Definitionen so gebaut, dass der Begriff im Nominativ ohne Artikel steht
   („heißt \term{hydrostatischer Druck}“, „dann herrscht \term{thermisches Gleichgewicht}“), damit das Register
   die Wörterbuchform erhält. Der Pilot hatte gebeugte Einträge („präexponentiellen Faktor“). Vorschlag für die
   übrigen Kapitel oder für den Prüfer.
5. **Englisch einmal nennen (§3b).** Fünf Stellen: mole fraction (1.1), kinetic model (1.2; das Wort des Buchs,
   nicht „kinetic theory of gases“), root-mean-square speed (1.2), compression factor (1.3), excluded volume (1.3,
   nicht 1.4 wie in `english_gloss_candidates.md`, weil der Begriff in 1.3 eingeführt wird und das Englische ihn
   nirgends als \term setzt). Der Index rms ist in Kapitel 0 erklärt und wird nicht wiederholt; v_w (wahrscheinlichste
   Geschwindigkeit) braucht als deutscher Index keine Erklärung.
6. **⟨v⟩ statt v_mean (D20).** „v_mean = ⟨v⟩ = ∫ v f(v) dv“ wird zu „⟨v⟩ = ∫ v f(v) dv“; im Beispiel 1.2 steht
   ⟨v⟩² für v_mean², das sich gedruckt klar von ⟨v²⟩ unterscheidet, beim Vorlesen aber leicht verwechselt wird.
   Die Spaltenköpfe der Tabelle 1.2 und die Abbildungstexte müssen dieselbe Form erhalten (Zeichenkettenmodul).
7. **Zitate.** Die Sätze von Waterstons Gutachter und von Rayleigh (1.2) sind ins Deutsche übersetzt und stehen in
   „…“, ohne den englischen Wortlaut. Falls OS das Original mit Übersetzung bevorzugt, wäre das eine Ergänzung.
8. **„Notice that“ (D5).** Vier Stellen, umformuliert: „Dabei bestimmt …“ (1.1), „wohlgemerkt“ (1.2, einmal),
   „Dabei kommen … vor“ (1.2), „allerdings“ (1.3, 1.4).
9. **„(the number of moles)“** in 1.1 ist als „(in Mol)“ wiedergegeben; die Termbank verbietet „Molzahl“ außer einmal
   in Kapitel 0, wo die Stoffmenge eingeführt wird.
10. **Freiere Stellen.** „Collisions rarely hand one molecule …“ → „Stöße geben einem einzelnen Molekül selten …“;
   „counts against fast molecules“ → „benachteiligt schnelle Moleküle“; „Read the other way“ → „Umgekehrt gelesen“;
   „guard digits“ → „zwei zusätzliche Stellen“.

## Tools

- `translations/de/strings/README.md` existiert nicht (Stand dieses Laufs); in `translations/de/strings/` liegen nur
  `common.py` und `ch10_04.py`. Die Zeichenkettenmodule `strings/ch01_01.py` … `ch01_04.py` sind daher nicht
  geschrieben.
- `translations/de/BUILD.md` existiert nicht; Kapitel 1 ist nicht gebaut. Ungeprüft sind deshalb: `\Vm` in der deutschen
  Präambel, Unicode-Anführungszeichen in `\figphoto`-Texten, `eqchain`/`\eqbreak` (die englischen Quellen nutzen es seit
  976908b, der Pilot noch nicht) und Überlänge deutscher Komposita in Tabellen (Tabelle 1.4, Spaltenköpfe).
- `build_de.ps1 -Chapters 1` (with figures) stops at ch01_04: the figure runner calls the English script without
  `--trust-english-out`, and that script asserts "run compute/ch01/ch01_03.py first" (infra_B_report.md §4). Workaround:
  run `run_de.py ch01_04 --trust-english-out` by hand, then build with `-NoFigures`. Proposal: let the runner pass the
  option for ch01_04 until the English final build refreshes `book/compute/out`.
- Two `de_ch01` builds ran at once (someone else's job and mine) and corrupted the shared aux file (pass 3:
  "File ended while scanning use of \@newl@bel"). Workaround: `-Job de_ch01_tr`. Proposal: a lock file per job name.
- `strings/common.py`: "Compression factor, $Z$" → „Kompressionsfaktor, $Z$“ contradicts the term base (Realgasfaktor);
  overridden in ch01_03/ch01_04.
