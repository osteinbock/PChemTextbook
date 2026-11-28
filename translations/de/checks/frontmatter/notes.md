# Notizen für OS, Vorspann

Übersetzer Vorspann (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Übersetzt: Titelseite, Copyright-Seite, Über die
Autoren, Vorwort, Das Buch anpassen, Angaben zur Version (`translations/de/src/frontmatter_*.tex`, aus `book/src`,
Commit 976908b). Die Konstantenseite erzeugt die Infrastruktur. Stellen, an denen ich unsicher war; jeweils meine
Wahl und ein Satz Begründung.

1. **Ergänzte Zeile zur Übersetzung** (einzige Ergänzung gegenüber dem Englischen): „Deutsche Übersetzung der zweiten
   Fassung (Quelle: englische Ausgabe, Commit 976908b).“ Das Englische sagt nirgends, welche Ausgabe oder Sprache
   vorliegt; es nennt seine Version auf der Titelseite, im Zitiervorschlag und im Vorwort. Ich habe die Zeile nur
   auf die Copyright-Seite gesetzt, direkt nach dem Zitiervorschlag, und die Titelseite unverändert gelassen (wie
   beim Umschlag, wo Sie „Deutsche Ausgabe“ gestrichen haben). Das Buch sagt sonst „Version 2.0“; wenn Ihnen
   „der Version 2.0“ lieber ist als „der zweiten Fassung“, ist das eine Wortänderung.
2. **Zitiervorschlag, Internetadresse und DOI sind die der englischen Ausgabe.** Ich habe den Buchtitel im
   Zitiervorschlag deutsch gesetzt (wie auf Umschlag und Titelseite), die DOI und die HTML-Adresse aber nicht
   geändert, weil es für die deutsche Ausgabe noch keine gibt. Bitte entscheiden, ob die deutsche Ausgabe eine eigene
   DOI und Adresse bekommt; dann ändert sich nur `src/frontmatter_version.tex`.
3. **`src/frontmatter_version.tex` liest die englische Datei ein**, statt sie abzuschreiben: Sie enthält nur Werte
   (Version, Datum, Adresse, DOI, die Zahlen 20 und 357 aus D7), keinen Text. So wird keine Zahl von Hand getippt
   (Regel 1), und jede Änderung der englischen Werte erreicht die deutsche Ausgabe. „November 2026“ schreibt sich im
   Deutschen gleich.
4. **Lizenzname englisch, Lizenzbedingungen sinngemäß.** „Creative Commons Attribution 4.0 International (CC BY
   4.0)“ bleibt (Namen bleiben); der offizielle deutsche Name wäre „Creative Commons Namensnennung 4.0
   International“. „MIT License“ steht als „MIT-Lizenz“ (nur das Substantiv übersetzt, wie „Lizenz Creative
   Commons …“). Die Bedingungen („angemessene Urheber- und Rechteangaben machen, einen Link zur Lizenz angeben und
   kenntlich machen, was Sie geändert haben“) sind vollständig und ohne Zusatz übertragen.
5. **Versionsbezeichner behalten den Punkt**: Claude Opus 5.5, CC BY 4.0, WCAG 2.1, Version 1.0 und 2.0 sind Namen
   bzw. Gliederungsnummern, keine Dezimalzahlen (stil_de.md §2). `tools/numbers_de.py` meldet sie und den
   Commit-Hash als FAIL (Fehlalarme); das Buch-Gate prüft nur die Kapiteldateien.
6. **„Das Buch anpassen“ nennt nur die englischen Pfade** (`book/src/`, `spec/`, `agents/` …), wie das Original. Die
   deutschen Quellen (`translations/de/src/`, `spec/stil_de.md`, die Termbank) erwähnt die Seite nicht; ich habe
   nichts ergänzt. Wenn deutsche Leser darauf hingewiesen werden sollen, wäre das ein Satz von Ihnen.
7. **Vorwort: „Die Titel … wurden mit den Inhaltsverzeichnissen der gängigen kommerziellen Lehrbücher
   verglichen.“** Für die englischen Titel stimmt das; die deutschen Titel sind neu formuliert, aber noch nicht gegen
   die deutschen Ausgaben von Atkins und Wedler geprüft (stil_de.md §6). Treu übersetzt; die Prüfung steht aus.
8. **Wortwahl**: „voice“ als „Tonfall“ (für Studierende verständlicher als „Stimme“ in stil_de.md);
   „two-semester undergraduate course“ als „zweisemestrige Vorlesung des Bachelorstudiums“; „calculus“ als
   „Differential- und Integralrechnung“; „Fotografien“, „Foto“ wie in den Kapiteln (die Termbank-Regel „Photo-“
   gilt für Fachwörter wie Photon); Namen mit deutschem Original in deutscher Form („Universität Göttingen“,
   „Bessel-Forschungspreis“), „Dortmund, Germany“ als „Dortmund“; „Cottrell Family Professor of Chemistry“ bleibt.
