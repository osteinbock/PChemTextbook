# Language and science flags: German Chapter 1 (Gases)

Checker: German science-and-language checker. A fresh reviewer, not the translator. Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Role file: `translations/de/agents/checker_lang_de.md`.

What I read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md`, `translations/de/checks/lang_flags.md` (the pilot's flags), and CLAUDE.md rules
1–4. I also read `termwork/english_gloss_candidates.md` for the Chapter 1 rows. I compared paragraph by paragraph
`book/src/ch01_opener.tex` and `ch01_01.tex` … `ch01_04.tex`, with their `_practice` and `_solutions` files, against the
files of the same name in `translations/de/src/`. I also read the translator's `notes.md`, `terms_new.md`, `titles.md` and
`english_issues.md` in this folder. There is no German PDF yet, so I checked the LaTeX source. Figure strings do not exist
yet, so they are out of scope. The alt texts and long descriptions written in the `.tex` files were checked.

Line numbers refer to `translations/de/src/` unless another file is named.

Severity:
- **error**: wrong, or reads as wrong math or physics.
- **should-fix**: a native editor would change it.
- **suggestion**: a clear improvement, the editor's choice.

## Mechanical results

- **Counts match.** For all 13 files, a script (`\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\term`, `\index`,
  items/solutions, `\step`, figures, displays) finds equal counts and identical key sets in English and German.
- **Some `\val` keys move, as German word order requires; all correct:**
  - `ch01_01_practice` (e4-V/e4-pi; p2-T moved after the amounts)
  - `ch01_02_solutions` (e3-exact/e3-diff-pct)
  - `ch01_03` (co2-z600/pmax, and the three zmin/pmin pairs)
  - `ch01_03_solutions` (e3-RT/e3-T, e5-dB/e5-dT)
  - `ch01_04` (qe-V/qe-T, cs-n2-prmin before cs-simple-lo/hi)
- **Same order everywhere:** labels, refs, equations, figures, tables, boxes and items.
- **No word-order collision.** A token scan for a formula, value or "Gl. n" directly followed by a formula or value
  found nothing. The script catches all three pilot patterns on a test file. Separable verbs do not span displays.
- **Clean mechanics.** No decimal point in German text or math outside `\SI`/`\val`/labels. No `du`, no straight or
  English quotes, no `---`. "Sie" appears only in examples, practice items, challenges and "Jetzt Sie".
- **Names follow the rules.** Box and step names follow §5. Subscripts follow §4a: ⟨v⟩ and v_w per D20, T_c, V_m, i/f
  and id kept.
- **Term base:** all locked terms are used as locked. Every one-time alternative appears once at the `\term`
  (allgemeine Gasgleichung, allgemeine Gaskonstante, Molenbruch, Anzahldichte, Stoßfrequenz, Kompressionsfaktor,
  ausgeschlossenes Volumen). There are five §3b English glosses: at most two per section.
- **No commercial headings.** I found no headings or box names from German commercial textbooks.

## Flags

### L1
- **Where:** ch01_03.tex:121
- **Severity:** error
- **Now:** „Bei niedriger Dichte weicht $Z$ um einen Betrag von 1 ab, der mit der Dichte wächst."
- **Proposed:** „Bei niedriger Dichte weicht $Z$ von 1 um einen Betrag ab, der mit der Dichte wächst."
- **Reason:** „um einen Betrag von 1" reads as "by an amount of 1". The deviation is from 1, and it is small.

### L2
- **Where:** ch01_01.tex:86
- **Severity:** should-fix
- **Now:** „ein Gas, das $pV=nRT$ bei jedem Druck exakt gehorchen würde."
- **Proposed:** „ein Gas, das der Gleichung $pV=nRT$ bei jedem Druck exakt gehorchen würde."
- **Reason:** „gehorchen" needs a dative noun. The Key idea already says „gehorcht … der Gleichung $pV=nRT$".

### L3
- **Where:** ch01_01.tex:170 (long description of the Guericke engraving)
- **Severity:** should-fix
- **Now:** „Über den Himmel zeigt die Tafel mit dem Titel Iconismus XI den Apparat im Einzelnen:"
- **Proposed:** „Am Himmel zeigt die Tafel mit dem Titel Iconismus XI den Apparat im Einzelnen:"
- **Reason:** This is a calque of "Across the sky". „über den" with the accusative implies motion and does not fit „zeigt".

### L4
- **Where:** ch01_01.tex:181–183
- **Severity:** should-fix
- **Now:** „Eine Säule der Höhe $h$ und der Dichte $\rho$ trägt über jeder Flächeneinheit ihrer Grundfläche die Masse $\rho h$, und …"
- **Proposed:** „Über jeder Flächeneinheit der Grundfläche einer Säule der Höhe $h$ und der Dichte $\rho$ befindet sich die Masse $\rho h$, und …"
- **Reason:** „trägt" means "supports". The English "holds" means "contains". A column does not carry its own mass.

### L5
- **Where:** ch01_01_practice.tex:40–41 (V1.2 b)
- **Severity:** should-fix
- **Now:** „und das Gefäß kehrt auf \SI{\val{s11-p2-T}}{\kelvin} zurück, wobei das Wasser dampfförmig bleibt."
- **Proposed:** „und das Gefäß nimmt wieder die Temperatur \SI{\val{s11-p2-T}}{\kelvin} an, wobei das Wasser dampfförmig bleibt."
- **Reason:** „kehrt auf 298 K zurück" is a calque of "returns to". A vessel returns to a place, not to a temperature.

### L6
- **Where:** ch01_02.tex:43–44
- **Severity:** should-fix
- **Now:** „sodass ihr Eigenvolumen vernachlässigbar ist"
- **Proposed:** „sodass ihr eigenes Volumen vernachlässigbar ist"
- **Reason:** Two quantities would share one term:
  - The term base locks „Eigenvolumen" for the excluded volume. Sections 1.3 and 1.4 use it that way: „$b$ das
    Eigenvolumen pro Mol".
  - For hard spheres that volume is about four times the molecules' own volume, which is what this sentence means.
  - See "For OS", item 2.

### L7
- **Where:** ch01_02.tex:342–343
- **Severity:** should-fix
- **Now:** „Zwei solche Moleküle wechselwirken nicht, bis sich ihre Mittelpunkte auf den Abstand $d$ nähern, und dann prallen sie voneinander ab."
- **Proposed:** „Zwei solche Moleküle wechselwirken erst, wenn sich ihre Mittelpunkte bis auf den Abstand $d$ genähert haben, und dann prallen sie voneinander ab."
- **Reason:** „nicht …, bis" is English syntax ("not … until"). „auf den Abstand nähern" also lacks „bis".

### L8
- **Where:** ch01_02.tex:414–415
- **Severity:** should-fix
- **Now:** „viel größer ist als die Moleküle breit sind, von etwa"
- **Proposed:** „viel größer ist als der Moleküldurchmesser, von etwa"
- **Reason:** The comparative clause is missing its comma and mixes a length with a width clause. The noun is plainer.

### L9
- **Where:** ch01_02_solutions.tex:6–8 (Ü1.7)
- **Severity:** should-fix
- **Now:** „müssen sich die leichteren Heliumatome schneller bewegen, und zwar um die Wurzel aus dem Verhältnis der molaren Massen"
- **Proposed:** „müssen sich die leichteren Heliumatome schneller bewegen, und zwar um den Faktor der Wurzel aus dem Verhältnis der molaren Massen"
- **Reason:** In German, „um X schneller" states a difference. A factor is meant.

### L10
- **Where:** ch01_03.tex:65–67
- **Severity:** should-fix
- **Now:** „Ihre gemeinsame Wirkung erfasst die potentielle Energie des Paares als Funktion des Abstands der Molekülmittelpunkte (Abbildung~\ref{fig-ch01-rea-potential})."
- **Proposed:** „Ihre gemeinsame Wirkung wird durch die potentielle Energie des Paares als Funktion des Abstands der Molekülmittelpunkte erfasst (Abbildung~\ref{fig-ch01-rea-potential})."
- **Reason:** Both noun phrases are feminine, so the default subject-first reading makes the effect capture the energy.
  That is the reverse of the meaning.

### L11
- **Where:** ch01_03.tex:116–117
- **Severity:** should-fix
- **Now:** „Demnach ordnet die Tiefe der Senke in Abbildung~\ref{fig-ch01-rea-z} die Stärke der Anziehung, von …"
- **Proposed:** „Demnach gibt die Tiefe der Senke in Abbildung~\ref{fig-ch01-rea-z} die Rangfolge der Anziehung wieder, von …"
- **Reason:** This calques "ranks". A depth does not „ordnen" a strength.

### L12
- **Where:** ch01_03.tex:273–274
- **Severity:** should-fix
- **Now:** „wo das ideale Gasgesetz für die beiden Gase in entgegengesetzte Richtungen irrt."
- **Proposed:** „wo das ideale Gasgesetz die Stoffmenge des einen Gases unterschätzt und die des anderen überschätzt."
- **Reason:** „in eine Richtung irren" is not German. The proposal matches the next two sentences (methane more,
  hydrogen less).

### L13
- **Where:** ch01_03.tex:302–304 (caption of Figure 1.x, B against T)
- **Severity:** should-fix
- **Now:** „gewonnen aus Dichten bei Drücken von \SI{\val{s13-lowp-min}}{\bar} bis \SI{\val{s13-lowp-max}}{\bar}, die Referenz-Zustandsgleichungen liefern, welche an Messdaten angepasst sind."
- **Proposed:** „gewonnen aus Dichten bei Drücken von \SI{\val{s13-lowp-min}}{\bar} bis \SI{\val{s13-lowp-max}}{\bar}, berechnet mit Referenz-Zustandsgleichungen, die an Messdaten angepasst sind."
- **Reason:** „Dichten …, die Referenz-Zustandsgleichungen liefern" also reads as "densities that supply equations of state".

### L14
- **Where:** ch01_03_solutions.tex:39–40 (Ü1.13)
- **Severity:** should-fix
- **Now:** „steigt $B$ auf \SI{\val{s13-e5-dT}}{\kelvin} um $\val{s13-e5-dB}\ \mathrm{cm^3\,mol^{-1}}$"
- **Proposed:** „steigt $B$ über ein Intervall von \SI{\val{s13-e5-dT}}{\kelvin} um $\val{s13-e5-dB}\ \mathrm{cm^3\,mol^{-1}}$"
- **Reason:** „steigt … auf 100 K" first reads as "rises to 100 K".

### L15
- **Where:** ch01_04.tex:4–5 (Key idea)
- **Severity:** should-fix
- **Now:** „Korrigiert man das ideale Gasgesetz für die Größe der Moleküle und für ihre Anziehung, so erhält man"
- **Proposed:** „Berücksichtigt man im idealen Gasgesetz die Größe der Moleküle und ihre Anziehung, so erhält man"
- **Reason:** „korrigieren für" is an anglicism ("correct for").

### L16
- **Where:** ch01_04.tex:60–61 (Kurzbeispiel)
- **Severity:** should-fix
- **Now:** „hebt das freie Volumen von \SI{\val{s14-qe-free}}{\litre\per\mole} den ersten Term auf \SI{\val{s14-qe-rep}}{\bar}"
- **Proposed:** „erhöht das freie Volumen von \SI{\val{s14-qe-free}}{\litre\per\mole} den ersten Term auf \SI{\val{s14-qe-rep}}{\bar}"
- **Reason:** „hebt … den ersten Term auf" first reads as „aufheben" (to cancel), the opposite of the meaning.

### L17
- **Where:** ch01_04.tex:455–457
- **Severity:** should-fix
- **Now:** „und eine Auftragung von $Z$, die aus ihr berechnet wäre, zeigte durch ihre Konstruktion eine einzige Kurve für jedes Gas."
- **Proposed:** „und eine aus ihr berechnete Auftragung von $Z$ würde schon durch ihre Konstruktion für alle Gase dieselbe Kurve zeigen."
- **Reason:** „eine einzige Kurve für jedes Gas" reads as "each gas has its own curve", the opposite of the point.
  „zeigte" also looks like a past tense.

### L18
- **Where:** ch01_04_practice.tex:30 (V1.7 b)
- **Severity:** should-fix
- **Now:** „Berechnen Sie die Boyle-Temperatur nach Van der Waals, und"
- **Proposed:** „Berechnen Sie die Boyle-Temperatur nach der Van-der-Waals-Gleichung, und"
- **Reason:** The name is written „van der Waals" in running text (capital only in compounds). The equation is what is meant.

## Suggestions

### L19
- **Where:** ch01_01.tex:151–152
- **Severity:** suggestion
- **Now:** „hier sind beide Größen, die wir messen."
- **Proposed:** „hier behandeln wir beide als Größen, die wir messen."
- **Reason:** As written it also reads "here are both quantities that we measure".

### L20
- **Where:** ch01_01.tex:158–159
- **Severity:** suggestion
- **Now:** „indem er die Luft aus einer Kugel aus zwei kupfernen Halbkugeln pumpte, die nur aneinandergesetzt waren."
- **Proposed:** „indem er die Luft aus zwei kupfernen Halbkugeln pumpte, die nur zu einer Kugel aneinandergesetzt waren."
- **Reason:** „aus … aus" in two senses.

### L21
- **Where:** ch01_01.tex:188
- **Severity:** suggestion
- **Now:** „wobei $g$ die Fallbeschleunigung ist, \SI{\val{s11-g}}{\metre\per\second\squared}."
- **Proposed:** „wobei $g=\SI{\val{s11-g}}{\metre\per\second\squared}$ die Fallbeschleunigung ist."
- **Reason:** The value trails after the verb in English order.

### L22
- **Where:** ch01_01.tex:205–206
- **Severity:** suggestion
- **Now:** „ein Reifen, dessen Anzeige null beträgt, enthält also noch immer Luft"
- **Proposed:** „ein Reifen, an dem das Messgerät null anzeigt, enthält daher noch immer Luft"
- **Reason:** A tire has no reading. The sentence also has „also … also".

### L23
- **Where:** ch01_01.tex:226
- **Severity:** suggestion
- **Now:** „wo die Temperatur im idealen Gasgesetz beginnen muss."
- **Proposed:** „wo der Nullpunkt der Temperatur im idealen Gasgesetz liegen muss."
- **Reason:** This is a literal rendering of "must start". German says where a scale has its zero.

### L24
- **Where:** ch01_01.tex:232–233
- **Severity:** suggestion
- **Now:** „Mit sinkendem Druck rückt dieser Schnittpunkt gegen"
- **Proposed:** „Mit sinkendem Druck strebt dieser Schnittpunkt gegen"
- **Reason:** „rücken gegen" is not idiomatic. „streben gegen" is the usual limit phrase.

### L25
- **Where:** ch01_01.tex:315–316
- **Severity:** suggestion
- **Now:** „machen zusammen \val{s11-air-no-pct}\,\% ihrer Stoffmenge aus und damit auch ihres Drucks."
- **Proposed:** „machen zusammen \val{s11-air-no-pct}\,\% ihrer Stoffmenge und damit auch ihres Drucks aus."
- **Reason:** The genitive hangs after the verb particle.

### L26
- **Where:** ch01_01_practice.tex:5 (Ü1.1)
- **Severity:** suggestion
- **Now:** „Wetterstation zeigt \val{s11-e1-torr}~Torr."
- **Proposed:** „Wetterstation zeigt \val{s11-e1-torr}~Torr an."
- **Reason:** An instrument „zeigt … an".

### L27
- **Where:** ch01_01_practice.tex:11–12 (Ü1.2 c)
- **Severity:** suggestion
- **Now:** „dass sich die Einheiten auf Mol reduzieren."
- **Proposed:** „dass sich die Einheiten bis auf Mol wegkürzen."
- **Reason:** „reduzieren" is a calque of "reduce to". The Mathe-Hinweis already uses „bis auf Mol weg".

### L28
- **Where:** ch01_02.tex:61–62
- **Severity:** suggestion
- **Now:** „Der Impuls bleibt erhalten, also erhält die Wand bei jedem Stoß den Impuls $2mv_x$."
- **Proposed:** „Der Impuls bleibt erhalten, also nimmt die Wand bei jedem Stoß den Impuls $2mv_x$ auf."
- **Reason:** „erhalten … erhält" in two senses.

### L29
- **Where:** ch01_02.tex:93
- **Severity:** suggestion
- **Now:** „hat der Druck zwei Zutaten:"
- **Proposed:** „hängt der Druck von zwei Größen ab:"
- **Reason:** „Zutaten" (kitchen ingredients) is a literal rendering of the English metaphor.

### L30
- **Where:** ch01_02.tex:121, 161; ch01_02_solutions.tex:86–87
- **Severity:** suggestion
- **Now:**
  - „Schwere Moleküle tragen bei einer gegebenen Temperatur nicht mehr kinetische Energie"
  - „dieselbe mittlere kinetische Energie tragen"
  - „trägt jedes Atom im Mittel …, die $N$ Atome tragen also"
- **Proposed:**
  - „Schwere Moleküle haben bei einer gegebenen Temperatur nicht mehr kinetische Energie"
  - „dieselbe mittlere kinetische Energie haben"
  - „hat jedes Atom im Mittel …, die $N$ Atome haben also"
- **Reason:** „Energie tragen" calques "carry energy". Molecules „haben" or „besitzen" kinetic energy.

### L31
- **Where:** ch01_02.tex:135–137
- **Severity:** suggestion
- **Now:** „und wenn wir Zähler und Nenner mit $N_\mathrm{A}$ multiplizieren, mit $N_\mathrm{A}k_\mathrm{B}=R$ und $N_\mathrm{A}m=M$, der molaren Masse, wird daraus $3RT/M$, also"
- **Proposed:** „und multiplizieren wir Zähler und Nenner mit $N_\mathrm{A}$, so wird daraus wegen $N_\mathrm{A}k_\mathrm{B}=R$ und $N_\mathrm{A}m=M$ (der molaren Masse) der Ausdruck $3RT/M$, also"
- **Reason:** The two „mit" have different senses. The second reads as more factors to multiply by.

### L32
- **Where:** ch01_02.tex:154–156
- **Severity:** suggestion
- **Now:** „ist die Geschwindigkeit, mit der ein Gas durch ein feines Loch entweicht, der mittleren Geschwindigkeit seiner Moleküle proportional, und die Abhängigkeit wie $1/M^{1/2}$ steckt hinter dem Grahamschen Effusionsgesetz aus der allgemeinen Chemie."
- **Proposed:** „ist die Gasmenge, die pro Zeiteinheit durch ein feines Loch entweicht, der mittleren Geschwindigkeit seiner Moleküle proportional, und die Proportionalität zu $1/M^{1/2}$ steckt hinter dem Grahamschen Gesetz der Effusion aus der allgemeinen Chemie."
- **Reason:**
  - „Geschwindigkeit … der mittleren Geschwindigkeit proportional" sounds circular.
  - German Wikipedia (Effusion (Physik)) names it „Grahamsches Gesetz".

### L33
- **Where:** ch01_02.tex:191–192
- **Severity:** suggestion
- **Now:** „erst das Produkt aus $f(v)$ und einer Breite der Geschwindigkeit ist ein Anteil."
- **Proposed:** „erst das Produkt aus $f(v)$ und der Breite eines Geschwindigkeitsintervalls ist ein Anteil."
- **Reason:** „Breite der Geschwindigkeit" is a literal rendering of "width of speed".

### L34
- **Where:** ch01_02.tex:215
- **Severity:** suggestion
- **Now:** „die kinetische Energie eines Mols von Molekülen"
- **Proposed:** „die kinetische Energie eines Mols Moleküle"
- **Reason:** German says „ein Mol Moleküle", like „ein Liter Wasser".

### L35
- **Where:** ch01_02.tex:246–247 (caption) and 260
- **Severity:** suggestion
- **Now:** „erhöht den Anteil schneller Moleküle steil" / „reagieren steil auf Erwärmung."
- **Proposed:** „erhöht den Anteil schneller Moleküle stark" / „reagieren stark auf Erwärmung."
- **Reason:** „steil" fits a curve, not an increase or a response.

### L36
- **Where:** ch01_02.tex:267 (Häufiger Irrtum)
- **Severity:** suggestion
- **Now:** „überlappen weit."
- **Proposed:** „überlappen sich stark."
- **Reason:** „weit überlappen" is a calque of "overlap widely".

### L37
- **Where:** ch01_02.tex:321
- **Severity:** suggestion
- **Now:** „Alle drei skalieren wie $(T/M)^{1/2}$;"
- **Proposed:** „Alle drei sind proportional zu $(T/M)^{1/2}$;"
- **Reason:** „skalieren wie" is an anglicism.

### L38
- **Where:** ch01_02.tex:343–344
- **Severity:** suggestion
- **Now:** „denn es vernachlässigt das Volumen der Moleküle für den Druck"
- **Proposed:** „denn das Modell vernachlässigt das Volumen der Moleküle für den Druck"
- **Reason:** „es" can refer back to „Das" (this) as well as to the model.

### L39
- **Where:** ch01_02.tex:408
- **Severity:** suggestion
- **Now:** „ein Gemisch zweier Gase braucht den Stoßquerschnitt"
- **Proposed:** „für ein Gemisch zweier Gase braucht man den Stoßquerschnitt"
- **Reason:** A mixture does not need anything; the person calculating does.

### L40
- **Where:** ch01_02.tex:413
- **Severity:** suggestion
- **Now:** „und dienen Abschätzungen."
- **Proposed:** „und dienen zur Abschätzung."
- **Reason:** „dienen" with a bare dative means "serve somebody".

### L41
- **Where:** ch01_02.tex:504 and 512
- **Severity:** suggestion
- **Now:** „folgen beide der Teilchendichte" / „mit $\langle v\rangle$ wächst, wie $T^{1/2}$."
- **Proposed:** „hängen beide von der Teilchendichte ab" / „mit $\langle v\rangle$ wächst, also proportional zu $T^{1/2}$."
- **Reason:** „folgen" calques "follow". „wie $T^{1/2}$" leaves the relation unstated (pilot L30).

### L42
- **Where:** ch01_03.tex:56–57 (caption)
- **Severity:** suggestion
- **Now:** „weil es bei \SI{\val{s13-T300}}{\kelvin} bei \SI{\val{s13-co2-psat}}{\bar} zu einer Flüssigkeit kondensiert."
- **Proposed:** „weil es bei \SI{\val{s13-T300}}{\kelvin} und \SI{\val{s13-co2-psat}}{\bar} zu einer Flüssigkeit kondensiert."
- **Reason:** „bei … bei" back to back.

### L43
- **Where:** ch01_03.tex:98–100
- **Severity:** suggestion
- **Now:** „Der Druckabfall rührt nicht von langsameren Molekülen her, denn die Temperatur legt ihre Geschwindigkeiten nahe der Wand ebenso fest wie überall sonst, sondern von weniger Wandstößen."
- **Proposed:** „Der Druckabfall rührt nicht von langsameren Molekülen her – die Temperatur legt ihre Geschwindigkeiten nahe der Wand ebenso fest wie überall sonst –, sondern von selteneren Wandstößen."
- **Reason:** The „denn" clause separates „nicht" from „sondern". The dashes keep the contrast readable.

### L44
- **Where:** ch01_03.tex:265–266 (Jetzt Sie)
- **Severity:** suggestion
- **Now:** „wo $B=-\val{s13-co2-B320}\ \mathrm{cm^3\,mol^{-1}}$ ist."
- **Proposed:** „wobei unter diesen Bedingungen $B=-\val{s13-co2-B320}\ \mathrm{cm^3\,mol^{-1}}$ ist."
- **Reason:** „wo" refers to a place, not to conditions.

### L45
- **Where:** ch01_03.tex:278–279
- **Severity:** suggestion
- **Now:** „muss die Stoffmenge aus gemessenen Dichten kommen, wie denen, die Abbildung~\ref{fig-ch01-rea-z} zugrunde liegen."
- **Proposed:** „muss die Stoffmenge aus gemessenen Dichten bestimmt werden, etwa aus denen, die Abbildung~\ref{fig-ch01-rea-z} zugrunde liegen."
- **Reason:** A quantity does not „kommen aus" data. „wie denen" is awkward.

### L46
- **Where:** ch01_03.tex:287–288; ch01_03_solutions.tex:6–7
- **Severity:** suggestion
- **Now:** „in der Potentialmulde des anderen" / „in der anziehenden Potentialmulde des anderen"
- **Proposed:** „in der Potentialmulde des jeweils anderen" / „in der anziehenden Potentialmulde des jeweils anderen"
- **Reason:** The plural subject needs „jeweils" for "each other's".

### L47
- **Where:** ch01_03.tex:309–310
- **Severity:** suggestion
- **Now:** „die erste Korrektur zum idealen Gasgesetz"
- **Proposed:** „die erste Korrektur am idealen Gasgesetz"
- **Reason:** This matches the 1.4 title „Zwei Korrekturen am idealen Gasgesetz".

### L48
- **Where:** ch01_03.tex:333
- **Severity:** suggestion
- **Now:** „und gewinnt $B$ aus ihr zurück."
- **Proposed:** „und leitet $B$ aus ihr ab."
- **Reason:** „zurückgewinnen" means "regain". This calques "recovers".

### L49
- **Where:** ch01_03_practice.tex:25–27 (Ü1.15 b)
- **Severity:** suggestion
- **Now:** „(b) Vergleichen Sie das Ergebnis mit dem Realgasfaktor, der aus der Stoffmengendichte folgt, die die Referenz-Zustandsgleichung unter diesen Bedingungen liefert, $\val{s13-e4-rho}\ \mathrm{mol\,L^{-1}}$."
- **Proposed:** „(b) Die Referenz-Zustandsgleichung liefert unter diesen Bedingungen die Stoffmengendichte $\val{s13-e4-rho}\ \mathrm{mol\,L^{-1}}$. Vergleichen Sie Ihr Ergebnis mit dem Realgasfaktor, der daraus folgt."
- **Reason:** Two stacked relative clauses, „die die", and the value dangles at the end.

### L50
- **Where:** ch01_03_solutions.tex:37 (Ü1.15 c)
- **Severity:** suggestion
- **Now:** „Darüber, weil $B<0$ ist, und zwar bei \SI{\val{s13-e4-T}}{\kelvin}: Die"
- **Proposed:** „Darüber, weil $B$ bei \SI{\val{s13-e4-T}}{\kelvin} negativ ist: Die"
- **Reason:** The tacked-on „und zwar bei …" is clumsy.

### L51
- **Where:** ch01_04.tex:33
- **Severity:** suggestion
- **Now:** „Der Zug nach hinten,"
- **Proposed:** „Der Zug zurück ins Innere,"
- **Reason:** „nach hinten" has no reference direction here.

### L52
- **Where:** ch01_04.tex:91–92
- **Severity:** suggestion
- **Now:** „legt ihn aber \val{s14-n2-TB-pct}\,\% zu hoch."
- **Proposed:** „sagt ihn aber bei einer um \val{s14-n2-TB-pct}\,\% zu hohen Temperatur voraus."
- **Reason:** This states what is too high (the temperature), as in pilot L3.

### L53
- **Where:** ch01_04.tex:98–99
- **Severity:** suggestion
- **Now:** „mit wachsendem Volumen stetig ab"
- **Proposed:** „mit wachsendem Volumen monoton ab"
- **Reason:** In a math context „stetig" means "continuous". "Steadily" here means monotonic. At line 147 („Dichte steigt stetig") „stetig" is right.

### L54
- **Where:** ch01_04.tex:197 (alt text)
- **Severity:** suggestion
- **Now:** „Schwarz-Weiß-Fotografie:"
- **Proposed:** „Schwarz-Weiß-Aufnahme:"
- **Reason:** The term base's general rule is "Photo-, nicht Foto-". The neutral word avoids the question.

### L55
- **Where:** ch01_04.tex:316–317; ch01_04_solutions.tex:24
- **Severity:** suggestion
- **Now:** „\val{s14-co2-Vc-ratio}-mal zu groß" / „\val{s14-e3-ratio}-mal zu groß"
- **Proposed:** „um den Faktor \val{s14-co2-Vc-ratio} zu groß" / „um den Faktor \val{s14-e3-ratio} zu groß"
- **Reason:** „1,6-mal zu groß" calques "1.6 times too large". „-mal so groß" or „um den Faktor" is the German form.

### L56
- **Where:** ch01_04.tex:397–398
- **Severity:** suggestion
- **Now:** „den größten Teil des Kohlenstoffdioxids verfehlt"
- **Proposed:** „den größten Teil des Kohlenstoffdioxids nicht erfasst"
- **Reason:** „verfehlen" (to miss a target) is a literal rendering of "misses".

### L57
- **Where:** ch01_04.tex:472–475
- **Severity:** suggestion
- **Now:** „setzt $Z_\mathrm{c}$ auf \val{s14-Zc-vdw}, wo gemessene Werte" / „dient so einer ganzen Familie von Gasen"
- **Proposed:** „setzt $Z_\mathrm{c}$ auf \val{s14-Zc-vdw}, während die gemessenen Werte" / „gilt so für eine ganze Familie von Gasen"
- **Reason:** „wo" used as a contrast is colloquial. „einer Familie dienen" means "serve a family".

### L58
- **Where:** ch01_04.tex:44–45 and 53–54
- **Severity:** suggestion
- **Now:** „so kürzt sich $n$ aus beiden Termen," / „und $a=b=0$ ergibt dasselbe bei jeder Dichte."
- **Proposed:** „so kürzt sich $n$ in beiden Termen heraus," / „und mit $a=b=0$ gilt dasselbe bei jeder Dichte."
- **Reason:** The verb lacks „heraus" (term base G: „fällt heraus; kürzt sich weg"). In the second phrase a bare
  formula is the subject.

## Translator's notes, new terms and titles

**notes.md (10 items):**
1. Gasflasche for gas cylinder: accept. For "steel cylinder", see "For OS", item 1.
2. Gay-Lussac / Boyle-Mariotte / Avogadro, with the remark „(im Englischen nach Charles benannt)": accept.
   - German Wikipedia (Gesetz von Gay-Lussac) also lists „Gesetz von Charles" as a synonym for the constant-pressure
     law. It calls p ∝ T the „Gesetz von Amontons".
   - The remark is accurate and useful.
3. „(Index c von engl. *critical*)": accept. This is a new case under §4a ("Übersetzer ergänzen neue Fälle"); c
   should be added to the §4a list.
4. `\term` in the base form: accept. I recommend it for all chapters, since the index needs the dictionary form.
5. The five English glosses, with excluded volume moved to 1.3: accept. *kinetic model* is the book's word.
   *kinetic theory of gases* would serve readers of the literature better ("For OS", item 4).
6. ⟨v⟩ for v_mean: accept. The figure strings and Table 1.2 must use the same form.
7. Quotations rendered in German only: accept.
8. The "Notice that" renderings: accept. They follow D5, and „wohlgemerkt" is used once.
9. „(in Mol)": accept.
10. Freer renderings („Stöße geben …", „benachteiligt", „Umgekehrt gelesen", „zwei zusätzliche Stellen"): accept all four.

**terms_new.md (17 terms):** accept 16.
- Accepted: Gesetz von Boyle-Mariotte (the Wikipedia title); Gesetz von Gay-Lussac; Gesetz von Avogadro;
  Gasflasche (the title of German Wikipedia's Gasflasche article); Gasthermometer mit konstantem Volumen;
  Druckmessgerät; Reifendruckprüfer (German Wikipedia's Reifendruck article uses „Reifenfüllmessgerät", but
  Reifendruckprüfer is common and clear); Referenz-Zustandsgleichung; Dispersionskräfte; Van-der-Waals-Schleife
  (in German Wikipedia's Van-der-Waals-Gleichung article); Schutzgas; Apnoetaucherin; Heliumverflüssiger;
  Fallbeschleunigung; zusätzliche Stellen; mittlere Relativgeschwindigkeit; kubische Gleichung.
- **Proposed instead:** Graham's law of effusion → „Grahamsches Gesetz (der Effusion)", the form German Wikipedia
  uses (Effusion (Physik)); see L32.

**titles.md:** all titles follow §5a: short noun phrases, written fresh, not literal. Accept all. The one exception
depends on "For OS", item 1: „Methan in einem Stahlzylinder" would become „Methan in einer Stahlflasche".

## Free sources consulted (German Wikipedia, 2026-11-22)

- **Gesetz von Gay-Lussac:** the constant-pressure law is also called „Gesetz von Charles". The constant-volume
  law is „Gesetz von Amontons", also called „2. Gesetz von Gay-Lussac".
- **Gasflasche:** the terms are Gasflasche, Druckgasflasche and Stahlflaschen. „Stahlzylinder" does not appear.
  The vehicle context uses „Tank".
- **Reifendruck:** the device is called „Reifenfüllmessgerät". The reading is an overpressure, as the text says.
- **Effusion (Physik):** the law is „Grahamsches Gesetz". The rate is called „Effusionsgeschwindigkeit" or
  „Effusionsrate".
- **Van-der-Waals-Gleichung:** b is called „Kovolumen" and is about „4fache[s] Eigenvolumen der Moleküle". The
  loop is called „Van-der-Waals-Schleife".

These are six of the allowed 15 searches. The absence of a word on one page is weak evidence.

## For OS

1. **Steel cylinder.** Term base G locks "steel cylinder → Stahlzylinder". For a gas cylinder, German says
   „Stahlflasche" or „Gasflasche".
   - German Wikipedia's Gasflasche article uses „Stahlflaschen"; „Stahlzylinder" sounds like a machine part.
   - Proposal: add "gas cylinder → Gasflasche" and "steel (gas) cylinder → Stahlflasche" to the term base.
   - Then ch01_03.tex:239, 241, 243, 258 and ch01_04.tex:7 change.
2. **„Eigenvolumen" for excluded volume.** German Wikipedia uses „Eigenvolumen" for the molecules' own volume and
   „Kovolumen" for b, which is about four times larger. The locked term thus means something four times smaller in
   standard usage.
   - Options:
     - (a) Keep it and apply L6 so the chapter uses it in one sense only.
     - (b) Lock „ausgeschlossenes Volumen" as the main term, with „(Kovolumen)" once.
   - Option (b) affects ch01_03.tex:106, ch01_04.tex:21, 42 and ch01_04_solutions.tex:13.
3. **Subscript c for "critical"** (note 3): confirm, and add c to the §4a list of explained subscripts.
4. **English gloss for the kinetic model** (note 5): keep *kinetic model*, or name *kinetic theory of gases*, the
   form students meet in the English literature. Editor's choice.
5. **„(im Englischen nach Charles benannt)"** (note 2): the remark is a §3b-style addition. Confirm, or shorten it to
   „(auch Gesetz von Charles)".

## English-source issues

None found that need a change.

One minor looseness, flagged in neither edition: in 1.2 "the exponent at the peak equals 1" uses "exponent" for
Mv²/(2RT), without the minus sign. The book does this consistently ("the exponent Mv²/(2RT)" in the solutions), so it
is a convention, not an error.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 17 |
| suggestion | 40 |
| **total** | **58** |

## Verdict

The physics, signs, limits and numbers of Chapter 1 carry over faithfully. The term base, §4a subscripts, register
and box names are followed. The pilot's main defect, formulas or values meeting with no word between them, does not
occur once. What remains is one misreadable phrase („um einen Betrag von 1", L1), a handful of sentences whose default
German reading inverts or blurs the meaning (L10, L13, L14, L16, L17), and a layer of English calques („korrigieren
für", „irren in Richtungen", „tragen Energie", „Zutaten"). Once the error and the should-fix items are applied, a German
lecturer would read the chapter as native prose; the suggestions are polish.
