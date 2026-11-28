# Sprachprüfung, Vorspann (deutsche Ausgabe)

Prüfer: Sprachprüfer Deutsch (frische Instanz, nicht der Übersetzer), Claude Opus 5.5 (`claude-opus-5-5`), hohe
Denkstufe, 2026-11-22. Rolle: `translations/de/agents/checker_lang_de.md`. Gelesen: `stil_de.md` §3, §3a, §5, §5a;
Tagebucheintrag „German cover" (`translations/process_diary_translations.md`); die Übersetzernotizen
(`notes.md`, `titles.md`, `english_issues.md`); die sechs Dateien `frontmatter_title`, `_copyright`, `_authors`,
`_preface`, `_instructors`, `_version` englisch (`book/src/`) und deutsch (`translations/de/src/`), Absatz für
Absatz. Kein PDF vorhanden: geprüft an der Quelle. Keine Websuche (keine Grenzfälle, die sie gebraucht hätten).

Auftrag nach Korrektur des Koordinators: nur flaggen; ein eigener Fixer setzt die Flags um.
**Vom Prüfer bereits angewandt:** nichts. Keine Datei geändert.

## Mechanik

- Befehle (Skriptzählung ohne Kommentare: `\url`, `\path`, `\opchem…`, `\item`, `\section*`, `\textbf`, `\emph`,
  `\verb`, `\includegraphics`, `\authorrow`, `\authorname`): in Titel, Copyright, Autoren, Vorwort und „Das Buch
  anpassen" gleich viele wie im Englischen; alle URLs und Pfade wörtlich gleich, in gleicher Reihenfolge.
- `frontmatter_version.tex` (deutsch) liest die englische Datei mit `\input{../../book/src/frontmatter_version}`
  ein, statt die Werte abzuschreiben: richtig nach Regel 1. Der Pfad gilt relativ zu `translations/de/`
  (`build_de.ps1` setzt dort das Arbeitsverzeichnis); im Gesamtbuch-Build, auch mit LaTeXML, prüfen.
- Klammern in allen sechs deutschen Dateien ausgeglichen.
- Register: „wir" für die Autoren, „Sie" für die Leser durchgehend; kein „du". Namen (Personen, Institutionen,
  „Cottrell Family Professor of Chemistry", AAAS, Krischer, Eiswirth, Ertl, Programme) unverändert.
- Kastennamen im Vorwort nach §5 fest (Mathe-Hinweise, Wozu das gut ist, Voraussetzungen, Kernaussage,
  Beispiele mit Vorgehen und Lösung, Herleitungen, Häufiger Irrtum, Aus der Praxis, Rückblick, Übungen,
  Vertiefungsaufgaben). „Statistische Thermodynamik" wie der Teiltitel (`strings_de.py`).
- Titel (§5a): Titelseite und Untertitel wie auf dem Umschlag (OS); die übrigen Titel kurze deutsche
  Nominalgruppen, keiner wörtlich schief. Keine Flags.
- Lizenztext (Copyright-Seite und letzter Absatz von „Das Buch anpassen"): treu, nichts ergänzt, nichts
  weggelassen. Weitergeben und bearbeiten, jeder Zweck, auch kommerziell; Bedingungen „angemessene Urheber- und
  Rechteangaben" (Wortlaut der deutschen CC-Fassung), Link zur Lizenz, Änderungen kenntlich machen; beide
  Lizenzdateien, Schriften, Bilder anderer. Lizenzname englisch belassen (Namen bleiben).
- Einzige inhaltliche Ergänzung: die Zeile zur Übersetzung auf der Copyright-Seite (Z. 27); siehe L2 und „für OS".

## Flags

### L1
- **Where:** `translations/de/src/frontmatter_copyright.tex:44`
- **Severity:** should-fix
- **Now:** `erzeugt ein Skript, das zu den Quelldateien des Buches gehört.`
- **Proposed:** `wird von einem Skript erzeugt, das zu den Quelldateien des Buches gehört.`
- **Reason:** „jede berechnete Zahl erzeugt ein Skript" liest sich zuerst als Subjekt–Verb–Objekt (die Zahl erzeugt ein Skript); Nominativ und Akkusativ sind gleich.

### L2
- **Where:** `translations/de/src/frontmatter_copyright.tex:27`
- **Severity:** should-fix
- **Now:** `Deutsche Übersetzung der zweiten Fassung (Quelle: englische Ausgabe, Commit 976908b).`
- **Proposed:** `Deutsche Übersetzung von Version~\opchemversion{} der englischen Ausgabe (Commit 976908b).`
- **Reason:** Dieselbe Seite sagt „Version" („Version 2.0", „Für Version 2", „Diese Version"); „Fassung" klingt nach etwas anderem, und das Makro hält die Nummer aus dem Text.

### L3
- **Where:** `translations/de/src/frontmatter_copyright.tex:59`
- **Severity:** should-fix
- **Now:** `die Spirale gerade aufzubrechen beginnt.`
- **Proposed:** `die Spirale gerade aufzubrechen begann.`
- **Reason:** Temporales „als" steht nur mit Vergangenheit („…, als die Spirale … beginnt" ist ungrammatisch).

### L4
- **Where:** `translations/de/src/frontmatter_copyright.tex:40`
- **Severity:** suggestion
- **Now:** `Oliver Steinbock las Stichproben davon`
- **Proposed:** `Oliver Steinbock prüfte Stichproben davon`
- **Reason:** Englisch „reviewed samples" (hier, anders als im Vorwort „read samples"): prüfen, nicht nur lesen.

### L5
- **Where:** `translations/de/src/frontmatter_copyright.tex:62`
- **Severity:** suggestion
- **Now:** `das griechische $\nu$ aus STIX Two`
- **Proposed:** `mit dem griechischen $\nu$ aus STIX Two`
- **Reason:** Der lose angehängte Nominativ („Gesetzt mit …, das griechische ν aus …") hat keinen Anschluss; „mit dem" stellt ihn her wie im Englischen.

### L6
- **Where:** `translations/de/src/frontmatter_preface.tex:27`
- **Severity:** should-fix
- **Now:** `berechnet ein kurzes Skript aus diesen Werten.`
- **Proposed:** `wird von einem kurzen Skript aus diesen Werten berechnet.`
- **Reason:** Wie L1: „jedes Beispiel … berechnet ein kurzes Skript" liest sich zuerst so, als berechne das Beispiel ein Skript.

### L7
- **Where:** `translations/de/src/frontmatter_preface.tex:26`
- **Severity:** suggestion
- **Now:** `und jedes Beispiel, jede Lösung und jede Datenabbildung`
- **Proposed:** `und jedes Beispiel, jedes Ergebnis und jede Datenabbildung`
- **Reason:** „answer" meint hier die Ergebnisse der Übungen; „Das Buch anpassen" (Z. 21) sagt für dieselbe Aufzählung „Ergebnisse", und „Lösung" ist im Vorwort schon der Teil des Beispiels (Z. 43) und der Name der ausgearbeiteten Lösungen.

### L8
- **Where:** `translations/de/src/frontmatter_preface.tex:56`
- **Severity:** should-fix
- **Now:** `mit dem sich zu unterrichten lohnt`
- **Proposed:** `nach dem es sich zu lehren lohnt`
- **Reason:** „mit dem sich zu unterrichten lohnt" ist grammatisch schief (Lehnübersetzung von „worth teaching from"); an der Hochschule lehrt man „nach" einem Buch.

### L9
- **Where:** `translations/de/src/frontmatter_preface.tex:74`
- **Severity:** should-fix
- **Now:** `dauerte etwa vier Tage.`
- **Proposed:** `entstand in etwa vier Tagen.`
- **Reason:** Ein Entwurf „dauert" nicht; Lehnübersetzung von „took about four days".

### L10
- **Where:** `translations/de/src/frontmatter_preface.tex:82`
- **Severity:** should-fix
- **Now:** `Einige Fehler werden dennoch in diese Seiten gelangt sein`
- **Proposed:** `Einige Fehler werden dennoch auf diese Seiten gelangt sein`
- **Reason:** Falsche Präposition: Text steht auf Seiten, nicht in ihnen.

### L11
- **Where:** `translations/de/src/frontmatter_preface.tex:20`
- **Severity:** suggestion
- **Now:** `alle Studierenden funktionieren,`
- **Proposed:** `alle Studierenden nutzbar sein,`
- **Reason:** „für jemanden funktionieren" ist Lehnübersetzung von „work for"; der Satz meint Barrierefreiheit, also Nutzbarkeit.

### L12
- **Where:** `translations/de/src/frontmatter_preface.tex:24`
- **Severity:** suggestion
- **Now:** `die Farben wurden auf Kontrast und für Menschen mit Farbsehschwäche`
- **Proposed:** `die Farben wurden nach ihrem Kontrast und mit Rücksicht auf Menschen mit Farbsehschwäche`
- **Reason:** „auf Kontrast ausgewählt" ist keine deutsche Fügung (Lehnübersetzung von „chosen for contrast").

### L13
- **Where:** `translations/de/src/frontmatter_preface.tex:36`
- **Severity:** suggestion
- **Now:** `Viele Jahre mit dieser Vorlesung haben gezeigt,`
- **Proposed:** `Die langjährige Erfahrung mit dieser Vorlesung hat gezeigt,`
- **Reason:** „Jahre mit einer Vorlesung zeigen" ist eine schiefe Fügung; gemeint ist die Lehrerfahrung („years of teaching").

### L14
- **Where:** `translations/de/src/frontmatter_preface.tex:46`
- **Severity:** suggestion
- **Now:** `bevor wir es besser lernten`
- **Proposed:** `bevor wir es besser wussten`
- **Reason:** „es besser lernen" ist Lehnübersetzung von „learned better"; die deutsche Wendung ist „es besser wissen".

### L15
- **Where:** `translations/de/src/frontmatter_preface.tex:73`
- **Severity:** suggestion
- **Now:** `sobald ein Problem wiederkehrte`
- **Proposed:** `wann immer ein Problem wiederkehrte`
- **Reason:** „whenever" heißt „jedes Mal, wenn"; „sobald" heißt „as soon as".

### L16
- **Where:** `translations/de/src/frontmatter_preface.tex:19`
- **Severity:** suggestion
- **Now:** `ihre eigene Ausgabe bauen.`
- **Proposed:** `ihre eigene Ausgabe erstellen.`
- **Reason:** „bauen" für „build" ist Entwicklerjargon; Lehrende „erstellen" eine Ausgabe (gleich in L17, L20, L21).

### L17
- **Where:** `translations/de/src/frontmatter_preface.tex:58`
- **Severity:** suggestion
- **Now:** `selbst neu bauen und pflegen`
- **Proposed:** `selbst neu erstellen und pflegen`
- **Reason:** Wie L16.

### L18
- **Where:** `translations/de/src/frontmatter_instructors.tex:30`
- **Severity:** should-fix
- **Now:** `Ein Neubau geht`
- **Proposed:** `Das Neuerstellen geht`
- **Reason:** „Neubau" ist ein neues Gebäude; gemeint ist der erneute Build.

### L19
- **Where:** `translations/de/src/frontmatter_instructors.tex:53`
- **Severity:** should-fix
- **Now:** `Einige Arbeitsweisen haben den Unterschied gemacht.`
- **Proposed:** `Einige Arbeitsweisen waren entscheidend.`
- **Reason:** „den Unterschied machen" ist Lehnübersetzung von „made the difference".

### L20
- **Where:** `translations/de/src/frontmatter_instructors.tex:57`
- **Severity:** suggestion
- **Now:** `und bauen Sie`
- **Proposed:** `und erstellen Sie`
- **Reason:** Wie L16 („erstellen Sie das Buch nach jeder Änderung neu").

### L21
- **Where:** `translations/de/src/frontmatter_instructors.tex:74`
- **Severity:** suggestion
- **Now:** `Ihre Ausgabe bauen können`
- **Proposed:** `Ihre Ausgabe erstellen können`
- **Reason:** Wie L16.

### L22
- **Where:** `translations/de/src/frontmatter_instructors.tex:76`
- **Severity:** suggestion
- **Now:** `als Pull Request zurückgeben`
- **Proposed:** `als Pull Request anbieten`
- **Reason:** Englisch „offer yours back": ein Pull Request ist ein Angebot, das die Herausgeber annehmen oder nicht.

Alle 22 Now-Texte per Skript geprüft: jeder kommt in seiner Datei genau einmal vor.

## Urteil

Treue und Register stimmen: keine Aussage ist verschoben, der Lizenztext ist vollständig und ohne Zusatz, Namen und
Titel sind richtig, wir/Sie sitzen. Die Mängel sind sprachlich: zwei doppeldeutige Satzstellungen (L1, L6), ein
falsches Tempus (L3) und eine Handvoll Lehnübersetzungen (L8, L9, L18, L19). Keine Fehler; 9 should-fix,
13 Vorschläge.

## Für OS

1. **Die ergänzte Zeile zur Übersetzung** (Copyright, Z. 27) ist die einzige Ergänzung gegenüber dem Englischen.
   Ob sie bleiben soll, und ob sie den Commit 976908b nennen soll oder lieber das veröffentlichte englische Release
   (Tag oder Versions-DOI), entscheiden Sie; L2 ändert nur den Wortlaut.
2. **Zitiervorschlag mit deutschem Titel und englischer DOI:** Die DOI und die HTML-Adresse führen zur englischen
   Ausgabe mit englischem Titel. Ein Zitat „Physikalische Chemie: Ein lebendiges, anpassbares Lehrbuch …, DOI der
   englischen Ausgabe" passt nicht zusammen, bis die deutsche Ausgabe eine eigene DOI hat (Übersetzernotiz 2).
3. **Vorwort, Titelprüfung:** „Die Titel der Kapitel und Abschnitte wurden mit den Inhaltsverzeichnissen der gängigen
   kommerziellen Lehrbücher verglichen" gilt für die englischen Titel; die deutschen sind neu formuliert und noch
   nicht gegen die deutschen Ausgaben geprüft (stil_de.md §6; Übersetzernotiz 7). Prüfen lassen oder den Satz anpassen.
4. **„Das Buch anpassen" nennt nur englische Pfade und Regeldateien;** die deutschen Quellen
   (`translations/de/src/`, `stil_de.md`, Termbank) fehlen (treu übersetzt; Übersetzernotiz 6). Ein Satz von Ihnen,
   wenn deutsche Leser sie finden sollen.

## Fehler im englischen Original

Keine im gedruckten Text. Die veralteten Kommentare (DOI- und Zählungs-„placeholders") hat der Übersetzer schon
gemeldet (`english_issues.md`); ohne Wirkung auf PDF und HTML.
