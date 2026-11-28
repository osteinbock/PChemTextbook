# Fragen an OS zur deutschen Fachsprache (os_review.md)

Stand 2026-11-22, vom Entscheider (Opus 5.5, high) aus den Recherchen der Sammelagenten. Gehört zu
`spec/termbase_de_book.md` (Termbank) und `spec/stil_de.md` §4a (Indizes).

## Zusammenfassung

- **Termbank**: 777 Zeilen (viele fassen verwandte Begriffe zusammen, etwa 1 000 englische Begriffe und Wendungen). 731
  Zeilen sind gesperrt, davon 22 mit ausdrücklich schwachem Beleg; 46 Zeilen hängen an den 33 Punkten unten und gelten
  bis zur Entscheidung als Vorschlag.
- **Geändert gegenüber `termbase_de.md` v0.1**: 5 Zeilen (Gibbs-Energie und Helmholtz-Energie → freie Enthalpie und freie
  Energie; innere Standardreaktionsenergie → Standardreaktionsenergie; stöchiometrische Zahl → stöchiometrischer
  Koeffizient; Kompressionsfaktor → Realgasfaktor), 1 ergänzt (Hochdruckgrenzwert für k∞), 2 offene Punkte durch die
  Belege geschlossen (Potential, nicht Potenzial; kein Geschwindigkeitskoeffizient). Gründe in Abschnitt H der Termbank.
- **Indizes**: Die Tabelle in `stil_de.md` §4a deckt jetzt alle wortbildenden Indizes des Buches ab (33 Zeilen neu);
  7 davon neu an OS (D17–D23), dazu die schon offenen D15 (E_a) und D16 (i, f).
- **Punkte für OS**: 33, nach Wirkung geordnet (Zahl der Stellen und Kapitel im englischen Buch, Bedeutung des Begriffs).
  Die offenen Punkte D2–D14 in `stil_de.md` (Kastennamen, Zahlenformat) stehen dort und sind hier nicht wiederholt, außer
  D6 (Punkt 8).
- **Wo die Belege am schwächsten sind**: (1) Kapitel 13–20: etwa die Hälfte der Zeilen beruht nur auf dem Wissen des
  Agenten („(k)"); ich habe die tragenden Begriffe an der Wikipedia geprüft, die übrigen sind unstrittige Physikwörter.
  (2) Kapitel 21–27: die Wikipedia-Titel stammten aus dem Gedächtnis, und mehrere waren falsch (Interkombination,
  Absorbanz, Zentrifugaldehnung, Symmetrierasse); alle tragenden Titel sind jetzt per API geprüft. (3) Wendungen: nur 81
  von 494 Zeilen haben eine Quelle. (4) Die Skriptzählungen beruhen auf vier bis acht Skripten je Teil; die großen
  Verhältnisse (55:0, 34:0, 25:2) tragen, kleine (7:5) nicht. (5) Punkte 24, 29 und 31–33 haben gar keinen Beleg; dort
  zählt allein das Sprachgefühl.

Kürzel: „Sk 55:0" = Zählung in freien Vorlesungsskripten; „WP" = deutsche Wikipedia (Titel, Weiterleitung, Einleitung,
am 2026-11-22 per API geprüft); „×n, k Kap." = Vorkommen im englischen Buch.

## Entscheidungen (OS, 2026-11-22)

Alle Empfehlungen angenommen, mit diesen Änderungen:
- **20**: Extinktion, molarer Extinktionskoeffizient; „molarer Absorptionskoeffizient" klingt ebenfalls gut; „Absorbanz"
  klingt seltsam und entfällt.
- **23**: Testfunktion (so gelernt); Index ψ_T, E_T.
- **28**: Übergangsbereich („Fall-off" passt nur, wenn die Kurve wirklich abfällt; Übergangsbereich klingt besser).
- **30**: Symmetrietyp, „Symmetrierasse" einmal nennen.
- **32**: heiße Bande, englisch *hot band* einmal nennen.

## Punkte

**1. Grundsatz: Wenn Wikipedia/Norm und Vorlesungsskripte sich widersprechen, welches Wort gilt?**
Optionen: (a) die Skripte, wenn sie klar überwiegen, außer die WP nennt ihre Form veraltet; (b) immer Norm/IUPAC; (c) Fall für Fall.
Beleg: Ihr Entscheid „Reaktanten statt Edukte" passt zu (a), denn die WP nennt „Edukt" veraltet. Symbole folgen in jedem Fall IUPAC (§4a).
Empfehlung: (a). Daraus folgen die Empfehlungen in 2, 4, 11, 16, 19, 20.

**2. Gibbs-Energie oder freie Enthalpie (G); Helmholtz-Energie oder freie Energie (A)?** (×323, 10 Kap.)
Optionen: (a) freie Enthalpie / freie Energie, Gibbs-/Helmholtz-Energie einmal; (b) Gibbs-Energie / Helmholtz-Energie, „freie …" einmal.
Beleg: Sk 55:0 und 35:0; WP-Titel „Gibbs-Energie (auch freie Enthalpie)", aber „Freie Energie" für A; belegt sind freie Reaktions-, Bildungs-, Aktivierungsenthalpie, Gibbs-Komposita nicht.
Empfehlung: (a); Symbole G und A bleiben. Ändert die Termbank v0.1.

**3. Reaktanten oder Edukte?** (×220, 12 Kap.; von Ihnen entschieden, hier nur die Belege)
Optionen: (a) Reaktanten (Ausgangsstoffe einmal); (b) Edukte.
Beleg: Skripte etwas häufiger Edukte (7 : 5 Quellen); aber der WP-Artikel „Edukt" nennt es jetzt einen „veralteten Ausdruck" und empfiehlt Reaktant oder Ausgangsstoff.
Empfehlung: (a) bleibt.

**4. Stoffmengenanteil oder Molenbruch?** (×154, 9 Kap.)
Optionen: (a) Stoffmengenanteil (Molenbruch einmal); (b) Molenbruch (Stoffmengenanteil einmal).
Beleg: Sk 7:28 (Stoffmengenanteil nur in Freiburg); WP-Titel Stoffmengenanteil, „früher auch als Molenbruch" (DIN 1310); passt zu „Stoffmenge" statt „Molzahl".
Empfehlung: (a), aus demselben Grund wie bei „Edukt".

**5. Symbol der Aktivierungsenergie: E_a oder E_A?** (D15; ×150 Symbole, Kap. 10, 11, 15, 27)
Optionen: (a) E_a (IUPAC, wie im Englischen); (b) E_A.
Beleg: deutsche Quellen etwa 8 : 3 für E_A, mehrere mischen beide; KIT und Freiburg schreiben E_a.
Empfehlung: (a); gleiche Formeln in beiden Ausgaben.

**6. Indizes i, f (Anfangs-, Endzustand) behalten?** (D16; einige hundert Stellen, 12 Kap.)
Optionen: (a) i, f; (b) A, E (Anfang, Ende); (c) 1, 2.
Beleg: A/E nur in einem Sachsen-Skript; A kollidiert mit freier Energie und Fläche, E mit Energie.
Empfehlung: (a).

**7. Gefäße: flask, vessel.** (×160, 13 Kap.; die Frage hinter „Flasche")
Optionen: (a) flask → Kolben, vessel → Gefäß, vacuum flask → Dewar-Gefäß, steel vessel → Stahlbehälter; (b) überall Gefäß; (c) überall Behälter.
Beleg: Das Buch meint meist einen geschlossenen Glaskolben mit Gas („ein 2,0-L-Kolben mit Stickstoff"); WP Rundkolben, Dewargefäß; Sie schlugen für canister „Gefäß" vor.
Empfehlung: (a); canister bleibt „Behälter".

**8. Kohlenstoffdioxid oder Kohlendioxid, Kohlenstoffmonoxid oder Kohlenmonoxid?** (D6; ×303 und ×58, 17 Kap.)
Optionen: (a) Kohlenstoffdioxid, Kohlenstoffmonoxid; (b) Kohlendioxid, Kohlenmonoxid.
Beleg: beide Paare haben WP-Artikel; Glossare führen beide; stil_de D6: die Langform ist die Schulform seit etwa 2000 (nicht geprüft).
Empfehlung: (a), beide gleich gebildet.

**9. „pure number": „reine Zahl"?** (×85, 24 Kap.; trägt das Größenkalkül des ganzen Buches)
Optionen: (a) reine Zahl; (b) dimensionslose Zahl; (c) Zahl ohne Einheit.
Beleg: keine Quelle gezählt; „dimensionslos" ist als Adjektiv üblich.
Empfehlung: (a), „dimensionslos" als Adjektiv daneben.

**10. molares Volumen oder Molvolumen?** (×135, 7 Kap.)
Optionen: (a) molares Volumen; (b) Molvolumen.
Beleg: WP-Titel molares Volumen (Molvolumen leitet weiter); Skripte schreiben häufiger Molvolumen (57, Gegenzahl nicht erhoben).
Empfehlung: (a), parallel zu molare Masse, molare Wärmekapazität, partielles molares Volumen.

**11. stöchiometrische Zahl oder stöchiometrischer Koeffizient (ν_B, mit Vorzeichen)?** (×31, 6 Kap.)
Optionen: (a) stöchiometrischer Koeffizient; (b) stöchiometrische Zahl.
Beleg: Sk 34:0; WP-Titel „Stöchiometrische Zahl", nennt Koeffizient gleichwertig und definiert beide mit Vorzeichen.
Empfehlung: (a), Vorzeichen in der Definition sagen. Ändert die Termbank v0.1.

**12. K_a, K_w, K_sp oder die deutschen K_S, K_W, K_L?** (D19; ×141, Kap. 8, 9, 11)
Optionen: (a) IUPAC behalten, deutsche Form einmal nennen; (b) K_S, K_W, K_L (und pK_S) durchgehend.
Beleg: WP Säurekonstante K_S, Ionenprodukt K_W, Löslichkeit K_L; Schule pK_S; IUPAC K_a, in neueren Texten auch pK_a (nur Agentenwissen).
Empfehlung: (a), aus demselben Grund wie E_a; bei (b) ändern sich auch Formeln und Tabellen.

**13. ΔS_sur, ΔS_tot → ΔS_Umg, ΔS_ges?** (D17; ×112, Kap. 4, 5, 25)
Optionen: (a) Umg, ges; (b) sur, tot behalten.
Beleg: keine IUPAC-Indizes, also buchintern; Clausthal schreibt S_Umgebung.
Empfehlung: (a).

**14. „evaluated" (Daten, Geschwindigkeitskonstanten): empfohlen, bewertet oder evaluiert?** (etwa ×25, 8 Kap.)
Optionen: (a) „empfohlener Wert", „Datenbewertung"; (b) „bewertete Daten"; (c) „evaluierte Daten".
Beleg: keine Form in freien Quellen gefunden; die Bewertungen selbst (IUPAC, NIST, JPL) nennen ihre Werte „recommended". „evaluated at x" (Mathematik) ist „bei x ausgewertet".
Empfehlung: (a).

**15. Geschwindigkeitsindizes v_mp, v_mean, v_rms, v_rel?** (D20; ×175, 8 Kap.)
Optionen: (a) v_w, ⟨v⟩, v_rms, v_rel; (b) alle behalten; (c) WP-Form v̂, v̄, √⟨v²⟩.
Beleg: mp, mean sind buchintern englisch; WP Maxwell-Boltzmann-Verteilung setzt Dach und Strich; rms ist auch im Deutschen üblich.
Empfehlung: (a).

**16. abgeschlossenes oder isoliertes System?** (×10, 4 Kap.)
Optionen: (a) abgeschlossen; (b) isoliert.
Beleg: Sk 25:2; WP-Titel „Abgeschlossenes System" („abgeschlossenes oder isoliertes"); „isoliert" heißt im Alltag wärmegedämmt.
Empfehlung: (a); Wikipedia und Skripte stimmen überein, nur zur Bestätigung.

**17. Molekülschwingungen: Valenz- oder Streckschwingung; antisymmetrisch oder asymmetrisch; bend?** (Kap. 19–22, 25, 27)
Optionen: (a) Valenzschwingung, antisymmetrisch, Deformationsschwingung; (b) Streckschwingung, asymmetrisch, Biegeschwingung.
Beleg: WP Molekülschwingung führt mit „Valenzschwingung (auch Streckschwingung)", „antisymmetrisch", „Deformations- oder Knickschwingung"; Praktika oft „asymmetrisch".
Empfehlung: (a), Streckschwingung und Knickschwingung je einmal.

**18. q_hot, q_cold, T_hot, T_cold (Wärmekraftmaschine)?** (D18; ×229, Kap. 4)
Optionen: (a) w, k (warm, kalt); (b) h, k (heiß, kalt); (c) behalten.
Beleg: Clausthal nennt in einer Fußnote w und k als die deutschen Indizes (schreibt selbst h und c).
Empfehlung: (a).

**19. Realgasfaktor oder Kompressionsfaktor (Z)?** (×47, Kap. 1, 5, 6)
Optionen: (a) Realgasfaktor (Kompressionsfaktor einmal); (b) Kompressionsfaktor (Realgasfaktor einmal).
Beleg: WP-Titel Realgasfaktor, „Kompressionsfaktor" nur Begriffsklärung; Clausthal: „im Grunde besserer Name".
Empfehlung: (a). Ändert die Termbank v0.1.

**20. absorbance: Extinktion oder Absorbanz; molarer Extinktions- oder Absorptionskoeffizient?** (×64, Kap. 10, 22, 23)
Optionen: (a) Extinktion, molarer Extinktionskoeffizient (Absorbanz einmal; Symbol A bleibt); (b) Absorbanz, molarer Absorptionskoeffizient.
Beleg: WP: Absorbanz → „Extinktion (Optik)"; Praktika sehr oft Extinktion; IUPAC-Deutsch und neuere Texte Absorbanz.
Empfehlung: (a), nach Punkt 1; schwach belegt, Ihr Ohr entscheidet.

**21. rigid rotor: starrer Rotor oder starrer Rotator; Kreisel?** (×39, 6 Kap.)
Optionen: (a) starrer Rotor, linearer Rotor, symmetrischer/sphärischer/asymmetrischer Kreisel; (b) Rotator statt Rotor; (c) überall Kreisel.
Beleg: WP-Titel „Starrer Rotator" (Mechanik), „Starrer Rotor" fehlt; Chemie-Skripte sagen Rotor (nur Agentenwissen); Rostock: Kreisel; WP Symmetrischer Kreisel.
Empfehlung: (a).

**22. k_obs (beobachtete Konstante pseudo-erster Ordnung)?** (D21; ×37, Kap. 10, 11, 23)
Optionen: (a) k_eff; (b) k_beob; (c) k_obs behalten; (d) k′.
Beleg: KIT k_eff, Freiburg k*; k_obs und k_beob in keiner Quelle.
Empfehlung: (a), „effektive (beobachtete) Geschwindigkeitskonstante".

**23. trial function: Probefunktion, Testfunktion oder Versuchsfunktion; Index ψ_trial?** (×70, Kap. 15, 18, 19; D23)
Optionen: (a) Probefunktion, ψ_P; (b) Testfunktion, ψ_T; (c) Versuchsfunktion.
Beleg: Bielefeld Probefunktion, HU Berlin Testfunktion, Versuchsfunktion selten; keine WP-Seite.
Empfehlung: (a); „Testfunktion" hat in der Mathematik eine andere Bedeutung.

**24. amount density (n/V eines Gases): Stoffmengendichte?** (×31, Kap. 1, 5, 6)
Optionen: (a) Stoffmengendichte; (b) molare Dichte; (c) umschreiben („Stoffmenge pro Volumen").
Beleg: keine Quelle für eine der Formen; „Stoffmengenkonzentration" passt nicht (Komponente einer Mischung, DIN 1310).
Empfehlung: (a).

**25. non-expansion work: Nicht-Volumenarbeit, Nutzarbeit oder zusätzliche Arbeit; Indizes w_exp, w_nonexp?** (×16, Kap. 5, 8, 9; D22)
Optionen: (a) Nicht-Volumenarbeit, w_vol und w_nvol; (b) Nutzarbeit; (c) zusätzliche Arbeit.
Beleg: kein Skriptbeleg; WP „Volumenarbeit" ist Artikel; „Nutzarbeit" heißt in der Technik etwas anderes.
Empfehlung: (a).

**26. cell potential E: Zellspannung, EMK oder Zellpotential?** (×22, Kap. 9, der Kernbegriff des Kapitels)
Optionen: (a) Zellspannung (EMK einmal); (b) elektromotorische Kraft (EMK); (c) Zellpotential.
Beleg: WP-Artikel Zellspannung und EMK, „Zellpotential" fehlt; Skripte EMK 33.
Empfehlung: (a); „Kraft" für eine Spannung irritiert, EMK ist älter.

**27. heat reservoir: Wärmereservoir oder Wärmebad?** (×47, Kap. 4, 8, 11)
Optionen: (a) Wärmereservoir (heißes, kaltes), Wärmebad nur für eine Umgebung fester Temperatur; (b) überall Wärmebad.
Beleg: Sk 12:17 für Wärmebad; WP hat nur „Wärmebad" (Umgebung fester Temperatur); „heißes Wärmebad" klingt schief.
Empfehlung: (a).

**28. falloff (Druckbereich zwischen den Grenzfällen): Fall-off-Bereich oder Übergangsbereich?** (×19, Kap. 10, 27)
Optionen: (a) Fall-off-Bereich, Fall-off-Kurve; (b) Übergangsbereich.
Beleg: WP Lindemann-Mechanismus (Bildunterschrift) und Spektrum-Lexikon „Fall-off-Kurve"; „Übergangsbereich" nicht gesehen.
Empfehlung: (a).

**29. energy profile: Energieprofil, Energiediagramm oder Reaktionsprofil?** (×4 im Text, Kap. 10, 11, 27, dazu Abbildungen)
Optionen: (a) Energieprofil (Kurve), Energiediagramm (Bild); (b) überall Energiediagramm.
Beleg: Skripte 0 für alle drei; Studyflix und Hamburg „Energiediagramm"; medi-learn „Energieprofil"; WP hat keinen der drei Titel.
Empfehlung: (a).

**30. symmetry species: Symmetrierasse oder nur irreduzible Darstellung?** (Kap. 21–22)
Optionen: (a) Symmetrierasse (kurz Rasse); (b) Symmetrietyp; (c) irreduzible Darstellung.
Beleg: KIT-Seite spricht von Rassen; WP hat keinen Artikel; neuere Skripte sagen oft nur „irreduzible Darstellung".
Empfehlung: (a); falls „Rasse" Ihnen heute unpassend klingt, (b).

**31. level of theory: Theorieniveau?** (×13, Kap. 20)
Optionen: (a) Theorieniveau („auf CCSD(T)-Niveau"); (b) Rechenniveau; (c) umschreiben („Methode und Basissatz").
Beleg: keine Quelle; „Niveau" ist der übliche Begleiter.
Empfehlung: (a).

**32. hot band: heiße Bande oder Hot Band?** (×12, Kap. 22)
Optionen: (a) heiße Bande (Hot Band einmal); (b) Hot Band.
Beleg: keine deutsche Quelle gefunden, WP ohne Artikel.
Empfehlung: (a).

**33. band origin: Bandenursprung, Nulllinie oder Bandenzentrum?** (×17, Kap. 22)
Optionen: (a) Bandenursprung; (b) Nulllinie; (c) Bandenzentrum.
Beleg: keine Quelle; „Nulllinie" ist die ältere Spektroskopieform.
Empfehlung: (a).
