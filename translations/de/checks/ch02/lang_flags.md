# Language and science flags: German edition, Chapter 2

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A, B, C, F, G,
H, I; D and E are outside Chapter 2), `translations/de/termwork/english_gloss_candidates.md` (rows for Chapter 2),
`translations/de/agents/translator_de.md`, `translations/de/checks/lang_flags.md` (pilot), CLAUDE.md rules 1–4, and the
translator's `checks/ch02/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.

Compared paragraph by paragraph: English `book/src/ch02_opener.tex`, `ch02_01.tex` … `ch02_05.tex` with `_practice`
and `_solutions`, against the German files of the same names in `translations/de/src/`. Checked from the LaTeX source,
as the brief asks; figure strings (`strings/ch02_*.py`) and the PDF are out of scope (the strings do not exist yet).

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or reads as wrong math
or physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice).

## Mechanical results

A script compared, file by file, the sequences of `\label`, `\ref`/`\eqref`, `\val`, `\begin{…}`, `\item`, `\term`,
`\includegraphics` and `\input`.

- All 16 files: identical multisets of every command and key. `\label`, `\ref`, `\begin` and `\term` also agree in
  order. Same equations, figures, tables, examples, derivations, practice items and challenges, in the same order.
- `\val` order differs inside single sentences only, from German word order (no key lost or added): `ch02_01`
  (s21-ex-I/t, s21-yt-P/t), `ch02_01_practice` (s21-p1-I/t), `ch02_01_solutions` (s21-p2-wby/qin), `ch02_02`
  (w22-pf/Vf), `ch02_02_practice` (w22-e1-Vi/Vf/p), `ch02_03` (s23-tri-dU/dT), `ch02_03_practice` (s23-e5-dH/Ta/Tb),
  `ch02_03_solutions` (s23-e5-cpmid/Tmid), `ch02_04` (s24-sound/ds-Ti). All correct.
- No „du" (the hits are the labels `prc-ch02-sys-du`, `eq-ch02-dep-du`); no „Sie" in running text; no decimal point
  in German text or math outside `\SI`, `\num`, `\val`; quotation marks „…" throughout; no em dashes.
- Word-order trap (formula, number or equation number next to another without a word): a token scan of all files
  found none. The only adjacent math pieces are split continuations (`${}\times…$`) inside one expression, as in the
  English. The translator applied the pilot lessons well („ergibt Gl. … den Wert", `\text{Konstante}`,
  „nicht deshalb, weil … sondern").
- Box names (§5), Ü/V labels, „Mathe-Hinweis", „Kurzbeispiel", „Jetzt Sie", „Ergebnis:" all as fixed.
- §3b English glosses: three, as `english_gloss_candidates.md` lists (abgeschlossenes System 2.1, Adiabatenexponent
  2.4, Binnendruck 2.5). §4a: index JT explained once at its first use (2.5). Correct.
- Sentence-initial „Gl." in 2.3:31 and 2.4:40 (see L40).

## Flags

### L1
- **Where:** ch02_05.tex:119–120, 164–165 (Table 2.x note), 176–177 (Example, Vorgehen)
- **Severity:** error
- **Now:** „Wie schnell er steigt, können wir aus $\alpha$ und $\kappa_T$ bestimmen." / „Die letzte Spalte ist die Geschwindigkeit des Druckanstiegs bei konstantem Volumen," / „also steigt sein Druck mit der Geschwindigkeit $(\partial p/\partial T)_V=\alpha/\kappa_T$ von Gl.~\ref{eq-ch02-dep-dpdt}."
- **Proposed:** „Wie stark er pro Kelvin steigt, können wir aus $\alpha$ und $\kappa_T$ bestimmen." / „Die letzte Spalte gibt den Druckanstieg pro Kelvin bei konstantem Volumen an," / „also steigt sein Druck pro Kelvin um $(\partial p/\partial T)_V=\alpha/\kappa_T$ nach Gl.~\ref{eq-ch02-dep-dpdt}."
- **Reason:** „Geschwindigkeit" and „wie schnell" mean a change per unit time; $(\partial p/\partial T)_V$ is a change per kelvin, so the German states the wrong physics (the English "rate" is neutral).

### L2
- **Where:** ch02_02.tex:215–216 (Math note)
- **Severity:** error
- **Now:** „Die Quotientenregel mit $b=1$ und $a=x$ ergibt $\ln(1/x)=-\ln x$."
- **Proposed:** „Mit $b=1$ und $a=x$ ergibt die Regel für den Logarithmus eines Quotienten die Beziehung $\ln(1/x)=-\ln x$."
- **Reason:** „Quotientenregel" is the differentiation rule for $u/v$ (term base B locks it so); the note means the logarithm rule $\ln(b/a)=\ln b-\ln a$ ("ratio rule").

### L3
- **Where:** ch02_01.tex:4, 24–25, 29, 46, 136, 211, 227, 233, 237, 252; ch02_01_solutions.tex:47, 50, 57; ch02_03.tex:32; ch02_04.tex:21, 29, 47
- **Severity:** should-fix
- **Now / Proposed** (each a string replacement):
  - 2.1:4 „Energie überquert die Grenze eines geschlossenen Systems nur als Wärme oder als Arbeit;" → „Energie gelangt über die Grenze eines geschlossenen Systems nur als Wärme oder als Arbeit;"
  - 2.1:24–25 „wird gezählt, während sie diese Grenze überquert." → „wird dort gezählt, wo sie über diese Grenze tritt."
  - 2.1:29 „Systeme fallen in drei Klassen, je nachdem, was ihre Grenze überqueren kann." → „Man unterscheidet drei Arten von Systemen, je nachdem, was über ihre Grenze gelangen kann." (also removes the calque "fall into three classes")
  - 2.1:46 „Energie überquert die Grenze eines geschlossenen Systems auf nur zwei Arten," → „Energie gelangt auf nur zwei Arten über die Grenze eines geschlossenen Systems,"
  - 2.1:136 „Weil Energie seine Grenze nur als Wärme oder als Arbeit überquert," → „Weil Energie nur als Wärme oder als Arbeit über die Systemgrenze gelangt," (also removes the forward-pointing „seine")
  - 2.1:210–211 „keine Wärme überquert die Systemgrenze." → „keine Wärme tritt über die Systemgrenze."
  - 2.1:226–227 „ob die Energie sie als elektrischer Strom (Arbeit) oder wegen eines Temperaturunterschieds (Wärme) überquert." → „ob die Energie als elektrischer Strom (Arbeit) oder wegen eines Temperaturunterschieds (Wärme) über sie gelangt."
  - 2.1:233 „Der Strom überquert die Grenze durch die Zuleitungen der Wendel;" → „Der Strom fließt durch die Zuleitungen der Wendel über die Grenze;"
  - 2.1:237 „Keine Arbeit überquert die Grenze, also" → „Über die Grenze wird keine Arbeit übertragen, also"
  - 2.1:252 „solange sie wegen eines Temperaturunterschieds eine Grenze überquert." → „solange sie wegen eines Temperaturunterschieds über eine Grenze tritt."
  - 2.1 sol:47 „Fragen Sie, was jede Grenze überqueren kann." → „Fragen Sie, was über die jeweilige Grenze gelangen kann."
  - 2.1 sol:50 „also überquert Materie die Grenze," → „also gelangt Materie über die Grenze,"
  - 2.1 sol:57 „überqueren die elektrische Arbeit und die Arbeit am Kolben beide die Grenze," → „werden die elektrische Arbeit und die Arbeit am Kolben beide über die Grenze übertragen,"
  - 2.3:32 „die Grenze überquert." → „über die Grenze gelangt."
  - 2.4:21 „bei dem keine Wärme die Grenze des Systems überquert," → „bei dem keine Wärme über die Grenze des Systems gelangt,"
  - 2.4:29 „die Wärme, die ihre Oberfläche überquert," → „die Wärme, die durch ihre Oberfläche tritt,"
  - 2.4:47 „aber Arbeit überquert nach wie vor die Grenze," → „aber Arbeit wird nach wie vor über die Grenze übertragen,"
  - (2.3:20–21 is covered by L9.)
- **Reason:** „überqueren" is said of streets and rivers; a German text says energy „gelangt/tritt über die Systemgrenze" or „wird über die Systemgrenze übertragen" (source check below). Twenty occurrences make the calque conspicuous.

### L4
- **Where:** ch02_01.tex:48, 155, 161–163 (alt text and long description), 168 (caption)
- **Severity:** should-fix
- **Now:** „ein Paddel, wenn es eine Flüssigkeit umhertreibt" / „mit fallenden Gewichten durch, die Paddel in einem Wassergefäß drehten" / „in dem ein fallendes Gewicht Paddel in einem Wassergefäß dreht." / „und trägt im Inneren Paddel," / „dreht über eine Schnur und eine Rolle Paddel im Wasser"
- **Proposed:** „ein Rührflügel, wenn er eine Flüssigkeit umwälzt" / „mit fallenden Gewichten durch, die Schaufeln in einem Wassergefäß drehten" / „in dem ein fallendes Gewicht Schaufeln in einem Wassergefäß dreht." / „und trägt im Inneren Schaufeln," / „dreht über eine Schnur und eine Rolle Schaufeln im Wasser"
- **Reason:** „Paddel" is a canoe paddle; German descriptions of Joule's apparatus say „Schaufelrad"/„Schaufeln", as the caption itself does („Schaufelradapparat").

### L5
- **Where:** ch02_01.tex:64, 238–239; ch02_03_solutions.tex:62, 65; ch02_04.tex:293–294, 343, 356, 391–392; ch02_04_practice.tex:44; ch02_04_solutions.tex:81, 96
- **Severity:** should-fix
- **Now / Proposed:**
  - 2.1:64 „Endet das Wasser im selben Gleichgewichtszustand, so" → „Erreicht das Wasser am Ende denselben Gleichgewichtszustand, so"
  - 2.1:238–239 „Das Wasser endet in beiden Fällen im selben Zustand," → „Das Wasser erreicht in beiden Fällen denselben Endzustand,"
  - 2.3 sol:62 and 65 „und das Gas endet bei" → „und die Endtemperatur beträgt"
  - 2.4:293–294 „so endet das Gas auf der Isotherme bei \SI{\val{s24-fg-piso}}{\bar}, das Gas auf der Adiabate dagegen bei" → „so erreicht das Gas auf der Isotherme \SI{\val{s24-fg-piso}}{\bar}, das Gas auf der Adiabate dagegen"
  - 2.4:343 „Die Luft endet \SI{\val{s24-ds-margin}}{\kelvin} über der Obergrenze" → „Die Endtemperatur der Luft liegt \SI{\val{s24-ds-margin}}{\kelvin} über der Obergrenze"
  - 2.4:356 „so endet dieselbe Verdichtung bei" → „so führt dieselbe Verdichtung auf"
  - 2.4:391–392 „Die reversible Expansion zwischen denselben Drücken endet bei" → „Nach der reversiblen Expansion zwischen denselben Drücken beträgt sie"
  - 2.4 practice:44 „warum die einstufige Expansion wärmer endet." → „warum das Gas nach der einstufigen Expansion wärmer ist."
  - 2.4 sol:81 „und es endet wärmer." → „und ist am Ende wärmer."
  - 2.4 sol:96 „Die Luft endet bei ihrer Anfangstemperatur;" → „Die Luft kehrt zu ihrer Anfangstemperatur zurück;"
- **Reason:** "ends at / ends up in" is a calque; in German a gas „erreicht" a state, a process „führt auf" a value.

### L6
- **Where:** ch02_01.tex:131 (Math note); ch02_05.tex:73
- **Severity:** should-fix
- **Now:** „für die entlang eines Wegs übertragenen Beträge." / „die kleinen Beträge an Wärme und Arbeit sind"
- **Proposed:** „für die entlang eines Wegs übertragenen Energien." / „die kleinen Wärme- und Arbeitsmengen sind"
- **Reason:** „Betrag" is the absolute value (term base G); $q$, $w$, $\dbar q$, $\dbar w$ carry signs.

### L7
- **Where:** ch02_01.tex:234; ch02_01_solutions.tex:58; ch02_05.tex:285 (caption)
- **Severity:** should-fix
- **Now:** „während die Isolierung $q=0$ hält." / „und die Isolierung hält $q=0$." / „die Isolierung hält $q=0$."
- **Proposed:** „während wegen der Isolierung $q=0$ ist." / „und wegen der Isolierung ist $q=0$." / „wegen der Isolierung ist $q=0$."
- **Reason:** "keeps q = 0" calqued; „hält $q=0$" is not German (2.5:262 already has the idiom „sorgt für $q=0$").

### L8
- **Where:** ch02_02.tex:252–253
- **Severity:** should-fix
- **Now:** „Jetzt können wir über die Energie Rechenschaft ablegen, die das Gas als Arbeit abgibt, denn Wärme aus dem Bad ersetzt sie vollständig."
- **Proposed:** „Jetzt sehen wir auch, woher die Energie stammt, die das Gas als Arbeit abgibt: Wärme aus dem Bad ersetzt sie vollständig."
- **Reason:** „Rechenschaft ablegen" means justifying oneself; a calque of "account for".

### L9
- **Where:** ch02_03.tex:20–21
- **Severity:** should-fix
- **Now:** „zählt beide Wege, auf denen Energie die Grenze eines Systems überquert."
- **Proposed:** „erfasst beide Formen, in denen Energie über die Grenze eines Systems gelangt."
- **Reason:** In this chapter „Weg" is the thermodynamic path (path dependence of $q$ and $w$); "ways" here means the two forms, heat and work.

### L10
- **Where:** ch02_05.tex:395–396
- **Severity:** should-fix
- **Now:** „hängt vom Gleichgewicht zwischen Anziehung und Abstoßung seiner Moleküle ab."
- **Proposed:** „hängt davon ab, ob die Anziehung oder die Abstoßung zwischen seinen Molekülen überwiegt."
- **Reason:** In a thermodynamics text „Gleichgewicht" means equilibrium; "balance" here means which force wins (term base G: „die Anziehung überwiegt").

### L11
- **Where:** ch02_05.tex:14
- **Severity:** should-fix
- **Now:** „Solche Reaktionen zeigen, dass"
- **Proposed:** „Solche Abhängigkeiten zeigen, dass"
- **Reason:** In a chemistry book „Reaktionen" are read as chemical reactions.

### L12
- **Where:** ch02_04.tex:143 and 146–147
- **Severity:** should-fix
- **Now:** equation line „\gamma=\frac{C_{p,\mathrm{m}}}{C_{V,\mathrm{m}}}," followed by „das \term{Adiabatenexponent} (Isentropenexponent; engl. \textit{heat-capacity ratio}) heißt und für das $R/C_{V,\mathrm{m}}=(C_{p,\mathrm{m}}-C_{V,\mathrm{m}})/C_{V,\mathrm{m}}$ ${}=\gamma-1$ gilt."
- **Proposed:** „\gamma=\frac{C_{p,\mathrm{m}}}{C_{V,\mathrm{m}}}." and „Dieses Verhältnis heißt \term{Adiabatenexponent} (Isentropenexponent; engl. \textit{heat-capacity ratio}), und mit ihm ist $R/C_{V,\mathrm{m}}=(C_{p,\mathrm{m}}-C_{V,\mathrm{m}})/C_{V,\mathrm{m}}$ ${}=\gamma-1$."
- **Reason:** After the display, „das Adiabatenexponent" reads as a wrong article for a masculine noun (the „das" is a relative pronoun for „Verhältnis"); the term stays in the nominative, as notes.md point 5 wants.

### L13
- **Where:** ch02_04.tex:95–97 (Derivation 2.x); ch02_05.tex:293–295 (Derivation 2.y)
- **Severity:** should-fix
- **Now:** „Wir nehmen ein geschlossenes System ($n$ konstant) aus idealem Gas an, von adiabatischen Wänden umschlossen, dessen Volumen sich reversibel von $V_\mathrm{i}$ auf $V_\mathrm{f}$ ändert, und eine molare Wärmekapazität $C_{V,\mathrm{m}}$, die über den Temperaturbereich konstant bleibt." / „Wir nehmen eine stationäre Strömung an, sodass"
- **Proposed:** „Wir nehmen ein geschlossenes System ($n$ konstant) aus idealem Gas an, das von adiabatischen Wänden umschlossen ist und dessen Volumen sich reversibel von $V_\mathrm{i}$ auf $V_\mathrm{f}$ ändert; seine molare Wärmekapazität $C_{V,\mathrm{m}}$ bleibe über den Temperaturbereich konstant." / „Wir nehmen an: eine stationäre Strömung, sodass"
- **Reason:** After the closing particle „an", further objects („und eine molare Wärmekapazität …"; „; adiabatische Wände …") hang outside the sentence bracket without a verb.

### L14
- **Where:** ch02_04.tex:89–90 (Math note)
- **Severity:** should-fix
- **Now:** „so ergibt $\mathrm{e}$ hoch jede der beiden Seiten $x=y$."
- **Proposed:** „so folgt durch Anwenden der Exponentialfunktion auf beide Seiten $x=y$."
- **Reason:** „e hoch jede der beiden Seiten" is a literal rendering of "raising e to each side"; term base G locks „Anwenden der Exponentialfunktion".

### L15
- **Where:** ch02_03.tex:294–295 (Math note); ch02_03_solutions.tex:23–24
- **Severity:** should-fix
- **Now:** „Zwischen den Grenzen $a$ und $b$ wird jedes Ergebnis bei $b$ minus bei $a$ ausgewertet," / „Bei $x=\val{s23-e3-xb}$ minus bei $x=\val{s23-e3-xa}$ ausgewertet, ergeben die drei Terme"
- **Proposed:** „Zwischen den Grenzen $a$ und $b$ bildet man für jedes Ergebnis den Wert bei $b$ minus den Wert bei $a$," / „Bilden wir jeweils den Wert bei $x=\val{s23-e3-xb}$ minus den bei $x=\val{s23-e3-xa}$, so ergeben die drei Terme"
- **Reason:** "evaluated at b minus at a" copied word for word; „bei b minus bei a ausgewertet" is not a German construction.

### L16
- **Where:** ch02_03.tex:375; ch02_04.tex:150, 355; ch02_04_practice.tex:4
- **Severity:** should-fix
- **Now:** „eine Wärmekapazität, die nahe Raumtemperatur gemessen wurde," / „dessen Schwingungen nahe Raumtemperatur keine Energie aufnehmen," / „nahe \SI{\val{s24-ds-Tf}}{\kelvin}." / „hat nahe Raumtemperatur"
- **Proposed:** „eine bei etwa Raumtemperatur gemessene Wärmekapazität," / „dessen Schwingungen bei etwa Raumtemperatur keine Energie aufnehmen," / „bei etwa \SI{\val{s24-ds-Tf}}{\kelvin}." / „hat bei etwa Raumtemperatur"
- **Reason:** „nahe" as a bare preposition without article is ungrammatical (pilot L23); term base G locks „bei etwa Raumtemperatur".

### L17
- **Where:** ch02_04.tex:13–14
- **Severity:** should-fix
- **Now:** „Ändert sich ein ideales Gas mit konstanter Wärmekapazität reversibel und adiabatisch, so"
- **Proposed:** „Ändert ein ideales Gas mit konstanter Wärmekapazität seinen Zustand reversibel und adiabatisch, so"
- **Reason:** „Ein Gas ändert sich" says the gas itself turns into something else; the English means a change of state.

### L18
- **Where:** ch02_04.tex:357–359
- **Severity:** should-fix
- **Now:** „Trotzdem übersteigt die Luft in einem Dieselzylinder am Ende des Takts \SI{\val{s24-ds-Tlit}}{\kelvin}, weit über dem Selbstentzündungsbereich."
- **Proposed:** „Trotzdem übersteigt die Temperatur der Luft in einem Dieselzylinder am Ende des Takts \SI{\val{s24-ds-Tlit}}{\kelvin} und liegt damit weit über dem Selbstentzündungsbereich."
- **Reason:** Air does not exceed a temperature; its temperature does. The trailing phrase also has no verb.

### L19
- **Where:** ch02_05.tex:402–404
- **Severity:** should-fix
- **Now:** „Die schwache Anziehung in Wasserstoff und Helium legt deren Inversionstemperaturen unter Raumtemperatur, auf \SI{\val{s25-h2-Tinv}}{\kelvin} und \SI{\val{s25-he-Tinv}}{\kelvin};"
- **Proposed:** „Wegen der schwachen Anziehung in Wasserstoff und Helium liegen deren Inversionstemperaturen unter Raumtemperatur, bei \SI{\val{s25-h2-Tinv}}{\kelvin} und \SI{\val{s25-he-Tinv}}{\kelvin};"
- **Reason:** „legt … auf" is a calque of "puts … at" (the pilot's L3 defect).

### L20
- **Where:** ch02_05.tex:186–187 (Example, Lösung)
- **Severity:** should-fix
- **Now:** „Könnte es sich frei ausdehnen, so würde das Wasser um $\alpha\Delta T$ zunehmen, also um \val{s25-ex-frac-pct}\,\%,"
- **Proposed:** „Könnte sich das Wasser frei ausdehnen, so nähme sein Volumen relativ um $\alpha\Delta T$ zu, also um \val{s25-ex-frac-pct}\,\%,"
- **Reason:** „das Wasser würde zunehmen" reads as more water; the English means the volume grows by the fraction $\alpha\Delta T$. The pronoun „es" also points ahead to „das Wasser".

### L21
- **Where:** ch02_02.tex:158–160
- **Severity:** should-fix
- **Now:** „Reale Vorgänge kommen ihr nahe, wenn sie langsam ablaufen im Vergleich zu der Zeit, die das System braucht, um ins Gleichgewicht zurückzukehren, und ohne Reibung."
- **Proposed:** „Reale Vorgänge kommen ihr nahe, wenn sie reibungsfrei ablaufen und langsam sind im Vergleich zu der Zeit, die das System braucht, um ins Gleichgewicht zurückzukehren."
- **Reason:** „und ohne Reibung" dangles after the long comparison and no longer attaches to „ablaufen".

### L22
- **Where:** ch02_02_solutions.tex:14–15
- **Severity:** should-fix
- **Now:** „hat $w$ immer dann das entgegengesetzte Vorzeichen wie die Volumenänderung, wenn"
- **Proposed:** „hat $w$ immer dann das zur Volumenänderung entgegengesetzte Vorzeichen, wenn"
- **Reason:** „entgegengesetzt wie" is ungrammatical; „entgegengesetzt" takes „zu".

### L23
- **Where:** ch02_01_solutions.tex:6–7
- **Severity:** should-fix
- **Now:** „der starre, verschlossene Behälter dehnt sich nicht aus und führt weder einen Strom noch einen Rührer, also ist $w=0$."
- **Proposed:** „der starre, verschlossene Behälter dehnt sich nicht aus, und weder ein Strom noch ein Rührer führt dem Kaffee Arbeit zu, also ist $w=0$."
- **Reason:** One can „Strom führen" but not „einen Rührer führen"; "carries a stirrer" was rendered word for word.

### L24
- **Where:** ch02_03.tex:104
- **Severity:** should-fix
- **Now:** „Die meiste Chemie findet nicht in verschlossenen Gefäßen statt, sondern"
- **Proposed:** „Die meisten chemischen Vorgänge laufen nicht in verschlossenen Gefäßen ab, sondern"
- **Reason:** „die meiste Chemie" is a colloquial calque of "most chemistry".

### L25
- **Where:** ch02_03.tex:141 (Common misconception)
- **Severity:** should-fix
- **Now:** „Häufig wird die Enthalpie als die Wärme gelesen, die ein Stoff enthält,"
- **Proposed:** „Häufig wird die Enthalpie als die Wärme aufgefasst, die ein Stoff enthält,"
- **Reason:** „gelesen" is a calque of "a reading of"; German says „auffassen" or „deuten".

## Suggestions

### L26
- **Where:** ch02_01.tex:9
- **Severity:** suggestion
- **Now:** „indem er die Flüssigkeit umherschiebt."
- **Proposed:** „indem er die Flüssigkeit in Bewegung versetzt."
- **Reason:** „umherschieben" is said of furniture; a stirrer sets a liquid in motion.

### L27
- **Where:** ch02_01.tex:118–119
- **Severity:** suggestion
- **Now:** „Jeder Weg vom Fuß zum Gipfel gewinnt dieselbe Höhe,"
- **Proposed:** „Auf jedem Weg vom Fuß zum Gipfel überwindet man denselben Höhenunterschied,"
- **Reason:** A path does not „gewinnen"; the hiker covers the height difference.

### L28
- **Where:** ch02_01.tex:142–143
- **Severity:** suggestion
- **Now:** „denn keine Messung hat je gefunden, dass Energie erzeugt oder vernichtet wird,"
- **Proposed:** „denn keine Messung hat je ergeben, dass Energie erzeugt oder vernichtet wird,"
- **Reason:** A measurement „ergibt" something; „finden" needs a person as subject.

### L29
- **Where:** ch02_01.tex:155–156
- **Severity:** suggestion
- **Now:** „und er fand den Temperaturanstieg direkt proportional zu der Arbeit, die die Gewichte verrichtet hatten"
- **Proposed:** „und er stellte fest, dass der Temperaturanstieg der Arbeit, die die Gewichte verrichtet hatten, direkt proportional war"
- **Reason:** "found X to be" construction; the German version is clearer.

### L30
- **Where:** ch02_01.tex:187–188
- **Severity:** suggestion
- **Now:** „eine Maschine, die aus nichts für immer läuft,"
- **Proposed:** „eine Maschine, die ohne Energiezufuhr ewig läuft,"
- **Reason:** „aus nichts für immer laufen" is a literal rendering of "runs forever on nothing".

### L31
- **Where:** ch02_02.tex:6, 16, 282
- **Severity:** suggestion
- **Now:** „die meiste Arbeit" (twice) / „die wenigste Arbeit"
- **Proposed:** „die größte Arbeit" (twice) / „die geringste Arbeit"
- **Reason:** Matches the subsection title „Größte Arbeit auf dem reversiblen Weg"; „die wenigste Arbeit" is colloquial.

### L32
- **Where:** ch02_02.tex:96–97 (Common misconception)
- **Severity:** suggestion
- **Now:** „Schiebt dasselbe Gas einen belasteten Kolben über dieselbe Volumenänderung,"
- **Proposed:** „Schiebt dasselbe Gas bei derselben Volumenänderung einen belasteten Kolben hinaus,"
- **Reason:** "through the same change in volume" calqued; one does not push „über eine Volumenänderung".

### L33
- **Where:** ch02_02_practice.tex:22–24 (Ü, prc-ch02-area c)
- **Severity:** suggestion
- **Now:** „warum die reversible isotherme Arbeit, die das Volumen eines idealen Gases verdoppelt, nicht vom Anfangsvolumen abhängt."
- **Proposed:** „warum die reversible isotherme Arbeit für die Verdopplung des Volumens eines idealen Gases nicht vom Anfangsvolumen abhängt."
- **Reason:** Work does not double a volume; it is the work of the doubling.

### L34
- **Where:** ch02_02_solutions.tex:57–58 (V, chl-ch02-steps)
- **Severity:** suggestion
- **Now:** „Ein Schritt gewinnt \val{w22-p1-pct1}\,\% der reversiblen Arbeit, drei Schritte gewinnen"
- **Proposed:** „Ein Schritt liefert \val{w22-p1-pct1}\,\% der reversiblen Arbeit, drei Schritte liefern"
- **Reason:** A step „liefert" work (as in 2.2:15, 273); „gewinnt" with a step as subject is odd.

### L35
- **Where:** ch02_03.tex:59 (Math note), 89 (caption); ch02_03_solutions.tex:34–35
- **Severity:** suggestion
- **Now:** „gleich dem Zuwachs $\Delta y$ geteilt durch den Abstand $\Delta x$" / „als Höhe geteilt durch Breite." / „ist der Zuwachs geteilt durch den Abstand,"
- **Proposed:** „gleich der Änderung $\Delta y$ geteilt durch die Änderung $\Delta x$" / „als Quotient aus Höhe und Breite." / „ist der Quotient der beiden Änderungen,"
- **Reason:** "rise over run" has no fixed German pair; school mathematics says „Δy durch Δx" on the Steigungsdreieck, and „Abstand" suggests a distance between points, not a coordinate difference (see terms_new row 5).

### L36
- **Where:** ch02_03.tex:66
- **Severity:** suggestion
- **Now:** „denn die doppelte Probe braucht für denselben Temperaturanstieg die doppelte Wärme."
- **Proposed:** „denn eine doppelt so große Probe braucht für denselben Temperaturanstieg die doppelte Wärme."
- **Reason:** „die doppelte Probe" also reads as "the duplicate sample".

### L37
- **Where:** ch02_03.tex:358–359 (Example, Lösung)
- **Severity:** suggestion
- **Now:** „Mit einer weiteren Stelle in $q_p$ und $w$ ist $\Delta U=q_p+w$"
- **Proposed:** „Rechnen wir in $q_p$ und $w$ mit einer Stelle mehr, so ist $\Delta U=q_p+w$"
- **Reason:** "With one more digit kept" calqued; the German leaves unsaid that the digit is kept in the calculation.

### L38
- **Where:** ch02_03_practice.tex:36 (V, chl-ch02-cap-co2heat c)
- **Severity:** suggestion
- **Now:** „und erklären Sie, warum diese Abschätzung so nahe herankommt."
- **Proposed:** „und erklären Sie, warum diese Abschätzung dem Ergebnis aus (a) so nahe kommt."
- **Reason:** „herankommen" needs an object (an was?).

### L39
- **Where:** ch02_04.tex:51
- **Severity:** suggestion
- **Now:** „ändert sich seine Temperatur"
- **Proposed:** „ändert sich ihre Temperatur"
- **Reason:** The subject is „eine Probe … Argon" (feminine).

### L40
- **Where:** ch02_03.tex:31; ch02_04.tex:40
- **Severity:** suggestion
- **Now:** „Gl.~\ref{eq-ch02-cap-qv} gilt allerdings nur," / „Gl.~\ref{eq-ch02-adi-w} gilt dabei für jede"
- **Proposed:** „Gleichung~\ref{eq-ch02-cap-qv} gilt allerdings nur," / „Gleichung~\ref{eq-ch02-adi-w} gilt dabei für jede"
- **Reason:** German typesetting writes abbreviations out at the start of a sentence (pilot L29).

### L41
- **Where:** ch02_04.tex:119
- **Severity:** suggestion
- **Now:** „Zwei Logarithmen sind gleich, also sind ihre Argumente gleich,"
- **Proposed:** „Die beiden Logarithmen sind gleich, also auch ihre Argumente,"
- **Reason:** „Zwei Logarithmen" reads as a general rule or "two of them"; the derivation means these two.

### L42
- **Where:** ch02_04.tex:271
- **Severity:** suggestion
- **Now:** „Die Steigungen der beiden Kurven fassen diesen Unterschied in eine Zahl."
- **Proposed:** „Die Steigungen der beiden Kurven beziffern diesen Unterschied."
- **Reason:** "put a number on" calqued; „beziffern" is the German verb.

### L43
- **Where:** ch02_04.tex:388–389
- **Severity:** suggestion
- **Now:** „eine Gleichung für die Endtemperatur, die \ref{chl-ch02-adi-irrev} am Ende des Kapitels herleitet."
- **Proposed:** „eine Gleichung für die Endtemperatur, die in \ref{chl-ch02-adi-irrev} am Ende des Kapitels hergeleitet wird."
- **Reason:** Printed, „die V2.6 … herleitet" reads first as article plus label ("the V2.6").

### L44
- **Where:** ch02_04.tex:390
- **Severity:** suggestion
- **Now:** „gegen konstante \SI{\val{s24-ir-pf}}{\bar} expandiert,"
- **Proposed:** „gegen einen konstanten Außendruck von \SI{\val{s24-ir-pf}}{\bar} expandiert,"
- **Reason:** „gegen konstante 1,00 bar" is clipped spoken style.

### L45
- **Where:** ch02_04.tex:398–399
- **Severity:** suggestion
- **Now:** „erwärmt eine reversible Kompression auf einen gegebenen Druck es am wenigsten."
- **Proposed:** „erwärmt eine reversible Kompression auf einen gegebenen Druck das Gas am wenigsten."
- **Reason:** The pronoun „es" after a long subject is awkward and has its antecedent a sentence back.

### L46
- **Where:** ch02_04.tex:367–369 (Kurzbeispiel)
- **Severity:** suggestion
- **Now:** „fällt der Druck von \SI{\val{s24-qe-pi}}{\bar} auf Meereshöhe auf \SI{\val{s24-qe-pf}}{\bar} in einer Höhe von"
- **Proposed:** „fällt der Druck von \SI{\val{s24-qe-pi}}{\bar} auf Meereshöhe bis auf \SI{\val{s24-qe-pf}}{\bar} in einer Höhe von"
- **Reason:** „auf Meereshöhe auf" makes the reader parse two „auf" in a row; „bis auf" marks the end value.

### L47
- **Where:** ch02_04_solutions.tex:51
- **Severity:** suggestion
- **Now:** „Die adiabatische Kompression hinterlässt ein größeres Volumen,"
- **Proposed:** „Die adiabatische Kompression führt zu einem größeren Volumen,"
- **Reason:** "leaves a larger volume" calqued.

### L48
- **Where:** ch02_05.tex:11
- **Severity:** suggestion
- **Now:** „reagiert auf seine Bedingungen:"
- **Proposed:** „reagiert auf geänderte Bedingungen:"
- **Reason:** "responds to its conditions" calqued; what it responds to is the change.

### L49
- **Where:** ch02_05.tex:113–114
- **Severity:** suggestion
- **Now:** „Flüssigkeiten sind weit steifer,"
- **Proposed:** „Flüssigkeiten lassen sich weit schwerer zusammendrücken,"
- **Reason:** „steif" is said of solids; "stiffer" calqued.

### L50
- **Where:** ch02_05.tex:134–135
- **Severity:** suggestion
- **Now:** „und das ergibt auch unmittelbar das Ableiten von $p=nRT/V$ bei konstantem $V$."
- **Proposed:** „und dasselbe ergibt sich unmittelbar, wenn wir $p=nRT/V$ bei konstantem $V$ ableiten."
- **Reason:** With „das … das" subject and object cannot be told apart.

### L51
- **Where:** ch02_05.tex:142–143 (Math note)
- **Severity:** suggestion
- **Now:** „und ohne es würde eine erwärmte Flüssigkeit"
- **Proposed:** „und ohne dieses würde eine erwärmte Flüssigkeit"
- **Reason:** „ohne es" is clumsy German.

### L52
- **Where:** ch02_05.tex:180
- **Severity:** suggestion
- **Now:** „Aus den Daten hinter Tabelle~\ref{tab-ch02-dep-liquids} folgt"
- **Proposed:** „Aus den Daten, auf denen Tabelle~\ref{tab-ch02-dep-liquids} beruht, folgt"
- **Reason:** "the data behind" calqued.

### L53
- **Where:** ch02_05.tex:259
- **Severity:** suggestion
- **Now:** „strömt ein Gas stetig von hohem zu niedrigem Druck"
- **Proposed:** „strömt ein Gas stationär von hohem zu niedrigem Druck"
- **Reason:** "steadily" means a stationary flow, the word the derivation uses (line 293); „stetig" means continuous.

### L54
- **Where:** ch02_05.tex:325–326
- **Severity:** suggestion
- **Now:** „und $\mu_\mathrm{JT}$ als $\Delta T/\Delta p$ genommen."
- **Proposed:** „und $\mu_\mathrm{JT}$ gleich $\Delta T/\Delta p$ gesetzt."
- **Reason:** "taken as" calqued.

### L55
- **Where:** ch02_05.tex:364 (Table caption)
- **Severity:** suggestion
- **Now:** „Stickstoff kühlt sich bei Drosselung bei Raumtemperatur ab,"
- **Proposed:** „Stickstoff kühlt sich bei Raumtemperatur durch Drosselung ab,"
- **Reason:** „bei … bei" in a row.

### L56
- **Where:** ch02_05.tex:417, 420–421
- **Severity:** suggestion
- **Now:** „Ein einziger Durchgang bei Raumtemperatur bleibt weit hinter einer Verflüssigung zurück." / „während der Durchgang des Kurzbeispiels nur \SI{\val{s25-qe-dT-n2-mag}}{\kelvin} abführt."
- **Proposed:** „Ein einziger Durchgang bei Raumtemperatur reicht bei Weitem nicht aus, um ein Gas zu verflüssigen." / „während der Durchgang des Kurzbeispiels das Gas nur um \SI{\val{s25-qe-dT-n2-mag}}{\kelvin} abkühlt."
- **Reason:** One stays behind a target value, not behind an event (the locked phrase of term base G does not fit here); kelvins are not „abgeführt".

### L57
- **Where:** ch02_05.tex:32 (Math note); ch02_05.tex:94–95
- **Severity:** suggestion
- **Now:** „die Steigung einer Funktion mehrerer Variablen nach einer von ihnen," / „pro Einheit Druckanstieg"
- **Proposed:** „die Steigung einer Funktion mehrerer Variablen bezüglich einer von ihnen," / „pro Einheit des Druckanstiegs"
- **Reason:** „Ableitung nach x" is idiomatic, „Steigung nach x" is not; „pro Einheit Druckanstieg" lacks its article (term base F: „pro … einheit").

## Translator's notes (notes.md, 10 items)

| # | Choice | Verdict |
| --- | --- | --- |
| 1 | „Glaskolben" for laboratory flask where „Kolben" (piston) is on every page; „Gefäß" for a mere container | Accept. Sensible, and the term-base supplement is worth adding (OS item 3). |
| 2 | „Gasflasche" for gas cylinder; „Stahlzylinder" stays per G | Accept. |
| 3 | Three §3b glosses | Accept; the 2.4 sentence needs the restructuring in L12. |
| 4 | Index JT explained once in 2.5 | Accept (§4a list names JT). |
| 5 | `\term` in the nominative | Accept as practice; it causes the garden path in 2.4 (L12). |
| 6 | Word values „unter/über" (dative) and „drei Mal so großes Volumen" | Accept; both follow stil_de §3a. |
| 7 | „spezifische Wärmekapazität" for the mass-based "specific heat" | Accept; correct physics. |
| 8 | „L bar" as unit name | Accept. |
| 9 | Title 2.5 „Innere Energie und Enthalpie realer Stoffe" | Accept; it names the section's point (the ideal-gas cases are the contrast). See OS item 2. |
| 10 | „verschenkt" for "gives up" (lost work) | Accept; idiomatic and avoids the energy-loss reading. OS item 4 gives the alternative. |

## New terms (terms_new.md, 19 rows)

| English | German | Verdict |
| --- | --- | --- |
| flask (chapters with pistons) | Glaskolben | accept |
| gas cylinder | Gasflasche | accept |
| perpetual motion machine of the first kind | Perpetuum mobile erster Art | accept |
| specific heat | spezifische Wärmekapazität | accept |
| slope triangle; rise over run | Steigungsdreieck; Zuwachs/Abstand, Höhe/Breite | accept „Steigungsdreieck"; for "rise over run" propose „Δy durch Δx" or „Quotient aus Höhe und Breite" (L35) |
| heater coil | Heizwendel | accept |
| constant-temperature bath | Thermostatbad | accept |
| compressed-air energy store | Druckluftspeicher | accept |
| air compressor | Luftkompressor | accept |
| autoignition temperature | Selbstentzündungstemperatur | accept |
| compression stroke; compression ratio | Verdichtungstakt; Verdichtungsverhältnis | accept |
| U.S. Standard Atmosphere | US-Standardatmosphäre | accept |
| fair-weather cloud | Schönwetterwolke | accept |
| heat exchanger; counterflow | Wärmeübertrager; Gegenstromwärmeübertrager | accept (DIN form; „Wärmetauscher" is the everyday word) |
| porous plug | poröser Pfropfen | accept (weak evidence) |
| upstream, downstream side | Zuströmseite, Abströmseite | accept |
| pressure-reducing valve | Druckminderventil | accept |
| liquefier | Verflüssigungsanlage | accept |
| liter-bar | L bar | accept |

Also worth a term-base row (from L3): "cross the boundary" → „über die Systemgrenze gelangen/treten", „über die
Systemgrenze übertragen werden"; not „überqueren". And (from L4) "paddles (Joule)" → „Schaufeln, Schaufelrad".

## Titles (titles.md, stil_de.md §5a)

All 39 titles are short German noun phrases written from the content, none a word-for-word rendering; standard
terms used as titles („Der erste Hauptsatz", „Enthalpie", „Adiabaten und Isothermen", „Drosselung eines Gases") are
allowed. Accept all. The only long one, the derivation title „Temperatur und Volumen bei reversibler adiabatischer
Zustandsänderung" (seven words), is acceptable for a box title. Not checked against the German Atkins and Wedler
contents pages (no access; stil_de §6 assigns this to a human).

## Free sources consulted (role file point 6)

1. "cross the system boundary": the Schülerlexikon article „Thermodynamische Systeme" (lernhelfer.de) writes
   „über die Systemgrenze hinweg … erfolgt", „durch die Systemgrenze hindurch", „wird dem System Wärme
   zugeführt"; no „überqueren". A search for „die Systemgrenze überschreitet" found textbook excerpts but no clear
   wording. Absence of „überqueren" is weak evidence; the proposed verbs in L3 rest on the lernhelfer wording.
2. Joule's paddles: a Swiss Federal Office of Energy teaching text („Versuchsanlage mit einem Schaufelrad in einem
   Wasserbecken") and a digitized 19th-century physics text, Paderborn („ein messingnes Schaufelrad, das aus acht …
   Flügeln besteht") both use „Schaufelrad"; neither uses „Paddel".

## For OS (unsure; at most 5)

1. **„überqueren" throughout (L3).** Twenty occurrences in Chapter 2, probably more in later chapters. Adopt
   „über die Systemgrenze gelangen/treten" book-wide as a term-base phrase, or accept „überqueren" as plain German?
2. **Title 2.5.** „Innere Energie und Enthalpie realer Stoffe" (translator) against the English emphasis on the
   dependence on conditions; an alternative would be „Abhängigkeit von Volumen und Druck". Both fit §5a.
3. **Term-base row "flask".** Add „Glaskolben in Kapiteln mit Kolben (piston)" as the translator proposes (note 1)?
4. **„verschenkt" (2.2 caption, note 10).** Idiomatic; German technical thermodynamics would say „verlorene Arbeit".
   I accept „verschenkt"; the choice is yours.
5. **"rate" against a non-time variable (L1).** The term base maps "rate" to „Geschwindigkeit", which is right for
   kinetics but wrong for $(\partial p/\partial T)_V$. A one-line term-base note („rate per kelvin, per bar: ‚wie
   stark … pro Kelvin', nie ‚Geschwindigkeit'") would keep Chapters 3–9 from repeating it.

## English-source issues

None found. (The English "rate of pressure rise" in the 2.5 table note is correct English; only its German rendering
is wrong, L1.)

## Counts

| Severity | Count |
| --- | --- |
| error | 2 |
| should-fix | 23 |
| suggestion | 32 |
| **total** | **57** |

## Verdict

The German carries the physics of Chapter 2 faithfully: signs, inequalities, conditions and limits mean what the
English means, the structure and every `\val` key are intact, and the pilot's word-order lessons were applied, so
not one formula collides with a number or equation reference. The two errors come from single words: „Geschwindigkeit"
for a change per kelvin (L1), and „Quotientenregel" for the logarithm rule (L2). The should-fix items are mostly
recurring calques („überqueren", „enden", „hält $q=0$", „Beträge" for signed amounts) plus a few clumsy
constructions. With those fixed, a German lecturer would accept the chapter as native writing.
