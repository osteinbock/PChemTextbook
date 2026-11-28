# Stil- und Formatregeln für die deutsche Ausgabe (stil_de.md)

Version 0.1 (2026-11-22), Entwurf für die Freigabe durch den Herausgeber (OS). Offene Entscheidungen
sind mit **[OFFEN]** markiert und am Ende gesammelt. Diese Datei ergänzt die englischen Regeldateien in
`spec/`; sie ersetzt sie nicht. Sie ist auf Deutsch geschrieben, weil Übersetzer und Prüfer nach ihr
arbeiten; die Begründungen für OS stehen im Pilotbericht (`translations/de/pilot_report.md`).

## 0. Was unverändert gilt

Alle englischen Regeldateien gelten weiter, soweit hier nichts anderes steht. Insbesondere:

- **Zahlen nie von Hand** (CLAUDE.md, Regel 1). Jede Zahl im Text, in Bildbeschreibungen und Lösungen
  kommt über `\val{…}` aus dem englischen Rechenskript; die deutsche Ausgabe rechnet nichts neu. Die
  Übersetzung ändert keine Zahl, keine Rundung, keine signifikante Stelle.
- **Symbole** nach `spec/notation.md` (IUPAC-Grünbuch), unverändert: *k*, *A*, *E*<sub>a</sub>, *R*,
  *T*, *K*<sub>c</sub>, Δ<sub>r</sub>*H*°, °-Zeichen für den Standardzustand. IUPAC-Indizes
  bleiben; buchinterne Abkürzungen englischer Wörter werden deutsch (§4a): *E*<sub>a,hin</sub>,
  *E*<sub>a,rück</sub> statt *E*<sub>a,f</sub>, *E*<sub>a,r</sub> (D1, entschieden OS 2026-11-22).
- **Gliederung, Kastentypen, Nummerierung, Querverweise, Gleichungssatz, Tabellen, Abbildungen,
  Barrierefreiheit** nach `spec/formatting.md` und `spec/figures_and_accessibility.md`.
- **Stimme** nach `spec/voice_textbook.md`, sinngemäß übertragen (§3 unten): Bild vor Gleichung,
  Zahlen tragen die Aussagen, „wir" für das gemeinsame Denken, keine rhetorischen Fragen, ehrliche
  Einschränkungen, kurze Sätze nur als Abschluss oder Wendung.
- **Keine Zitate im Text**, keine Quellenliste am Kapitelende (style_guide.md §10).
- **Keine Formulierungen, Aufgaben oder Kastennamen aus kommerziellen Lehrbüchern** (CLAUDE.md, Regel
  4), jetzt auch aus deutschen (§6 unten).
- **Prüfer markieren, nur Herausgeber ändern**; keine vorsorglichen Abschwächungen.

Was **nicht** übernommen wird: die englischen Rechtschreib- und Zeichensetzungsregeln
(style_guide.md §7, §7a: US-Schreibung, serielles Komma, doppelte englische Anführungszeichen,
Dezimalpunkt, Tausenderkomma, Datumsform). An ihre Stelle tritt §1–2 unten.

## 1. Zahlen, Einheiten, Datum

- **Dezimalkomma**: 14,3 kJ mol⁻¹, 8,3145 J K⁻¹ mol⁻¹, 0,48. Nie ein Dezimalpunkt im Fließtext, in
  Gleichungen, Bildbeschreibungen, Abbildungsachsen und CSV-Spaltenköpfen der HTML-Datentabellen.
  (Die CSV-Dateien selbst behalten den Punkt, weil Tabellenkalkulationen und Skripte sie lesen;
  (entschieden D2, OS 2026-11-22).)
- **Zifferngruppen**: ab fünf Stellen mit schmalem Leerzeichen (U+2009 bzw. `\,`) in Dreiergruppen:
  12 400, 86 400. Vierstellige Zahlen bleiben ungruppiert (1721, 1234), wie im Englischen
  (formatting.md §7) und nach DIN 1333. Nachkommastellen werden nicht gruppiert. Nie ein Punkt als
  Tausendertrennzeichen (das wäre im Deutschen zulässig, verwechselt aber mit dem Dezimalpunkt der
  englischen Ausgabe).
- **Mechanik**: Die gespeicherten Werte (`compute/out/*.tex`) bleiben englisch formatiert. Die deutsche
  Präambel stellt sie um: `\val` ersetzt beim Ausgeben den Dezimalpunkt durch ein Dezimalkomma
  (in Mathematik als gewöhnliches Zeichen, ohne Satzzeichenabstand) und das Tausenderkomma durch ein
  schmales Leerzeichen; siunitx läuft mit `locale=DE` (Ausgabe-Dezimalzeichen Komma). Dadurch sind
  `\SI{\val{…}}{…}`, `\num{\val{…}}` und ein nacktes `\val{…}` in Text und Mathematik gleich formatiert.
  Wörter als Werte (englisch „seven") erhalten einen deutschen Eintrag in der Zeichenkettentabelle
  (`translations/de/strings_de.py`).
- **Einheiten**: wie im Englischen (SI, bar, K, L, kJ mol⁻¹), mit Leerzeichen zwischen Zahl und Einheit.
  Das Liter-Symbol bleibt L. **Prozent mit schmalem Leerzeichen**: 20 %, 2,8 % (DIN 5008; im
  Englischen ohne Abstand). Grad Celsius: 25 °C.
- **Zahlwörter**: eins bis zwölf im Fließtext ausgeschrieben, wenn keine Einheit folgt („sieben
  Temperaturen", „zwei Behälter"); sonst Ziffern.
- **Bereiche**: Halbgeviertstrich ohne Leerzeichen, 200–300 K; im Fließtext auch „zwischen 200 und
  300 K".
- **Negative Zahlen**: echtes Minuszeichen (Mathematikmodus), wie im Englischen.
- **Malpunkt/Kreuz**: wissenschaftliche Notation mit ×: 2,1 × 10⁻¹² (wie im Englischen).
- **Datum**: 22. November 2026 oder 22.11.2026; im Buch selten.

## 2. Zeichensetzung, Rechtschreibung, Silbentrennung

- **Rechtschreibung**: amtliche Regelung (Rechtschreibrat 2024), Duden als Referenz. „ß" nach den
  Regeln, nicht „ss" (Schweizer Schreibung (entschieden D3, OS 2026-11-22), falls eine Schweizer Ausgabe gewünscht ist).
- **Anführungszeichen**: „…" (unten-oben); innen ‚…'. Im LaTeX-Quelltext als Unicode-Zeichen „ und "
  schreiben (U+201E, U+201C), nicht als `"`` oder babel-Kürzel, damit LaTeXML sie unverändert übernimmt.
  Satzzeichen nach deutscher Regel: das schließende Anführungszeichen steht vor Komma und Punkt, wenn
  diese zum umgebenden Satz gehören.
- **Kommas** nach deutscher Grammatik (Nebensätze, Infinitivgruppen mit „um", „ohne", „statt"). Kein
  serielles Komma vor „und".
- **Gedankenstriche**: Halbgeviertstrich mit Leerzeichen, paarweise für Einschübe („– klein bei
  geringer Dichte –"); nie der englische Geviertstrich ohne Leerzeichen.
- **Bindestrich** bei Zusammensetzungen mit Namen, Formeln und Symbolen: Arrhenius-Gleichung,
  van-'t-Hoff-Gleichung, Maxwell-Boltzmann-Verteilung, OH-Radikal, *k*-Wert, 1/*T*-Achse,
  Drei-Parameter-Ausdruck. Zusammengesetzte Fachwörter sonst zusammen: Geschwindigkeitskonstante,
  Aktivierungsenergie, Reaktionsenthalpie.
- **Silbentrennung**: babel `ngerman` (Trennmuster der neuen Rechtschreibung); die HTML-Ausgabe setzt
  `lang="de"` und `hyphens: auto` nur im Fließtext (die englische CSS kennt `hyphens` nicht; der
  deutsche Nachlauf ergänzt es). Lange Komposita dürfen und sollen getrennt werden; in Überschriften
  wird nicht getrennt (wie im Englischen). Bei Problemwörtern Trennstellen im Quelltext mit `\-`
  vorgeben, nie `"-` (babel-Kürzel, das LaTeXML nicht versteht).
- **Großschreibung in Überschriften**: wie im Satz (deutsche Regel: Substantive groß, sonst klein):
  „Ein gerader Verlauf in der inversen Temperatur".
- **Abkürzungen** sparsam; „Gl." für Gleichung, „Abb." für Abbildung, „Tab." für Tabelle,
  „Abschn." nicht – „Abschnitt" ausschreiben. (entschieden D4, OS 2026-11-22): Abbildungen im Fließtext als
  „Abbildung 10.8" (ausgeschrieben, wie im Englischen „Figure") oder „Abb. 10.8"; Vorschlag:
  ausgeschrieben im Fließtext, „Abb." nur in Klammern.
- **Querverweise**: „Gl. 10.21", „Abbildung 10.8", „Abschnitt 10.1", „Beispiel 10.6", „Herleitung 10.2",
  „Ü10.12" bzw. „V10.3" (§5). Nummern mit Punkt (10.4), nicht mit Komma: Gliederungsnummern sind
  keine Dezimalzahlen.

## 3. Register und Stimme

- **„Wir"** im Fließtext, für Autor und Leser, die gemeinsam rechnen und schließen („Wir logarithmieren
  beide Seiten …"). Kein „man"-Stil als Dauerform; „man" nur, wo das Englische ein unpersönliches
  Passiv hat und „wir" falsch klänge.
- **„Sie"** in Übungen, Vertiefungsaufgaben und „Jetzt Sie" („Berechnen Sie …", „Vergleichen Sie …").
  **Nie „du".** Kein „Sie" im Fließtext.
- **Satzbau**: deutsche Sätze werden länger als englische; Ziel ist ein Median um 18–20 Wörter, Obergrenze
  etwa 40. Lange Satzklammern vermeiden: Das Verb soll nicht erst nach 20 Wörtern Einschub kommen;
  lieber zwei Sätze. Nominalstil („die Durchführung der Bestimmung der Aktivierungsenergie") vermeiden;
  Verben verwenden („wir bestimmen die Aktivierungsenergie").
- **Konnektoren** der englischen Stimme: „Accordingly" → „Demnach" oder „Folglich" (nicht immer
  dasselbe); „Hence" → „also", „daher", „somit" (mitten im Satz, wie im Englischen); „Notice that",
  „Note that" → „Beachten Sie" nur in Aufgaben; im Fließtext klingt „Man beachte, dass …" steif und wird schnell
  zur Formel – stattdessen „Dabei ist wichtig, dass …" oder ein „allerdings", oft genügt ein „wohlgemerkt"
  (entschieden D5, OS 2026-11-22) (Vorschlag: „Wohlgemerkt" sparsam, sonst umformulieren). „Not X but rather Y" →
  „nicht …, sondern …". „In good agreement with" → „in guter Übereinstimmung mit".
- **Bewertende Wörter** sparsam wie im Englischen: „überraschend", „bemerkenswert", nur an einer
  konkreten Beobachtung.
- **Keine Anglizismen**, wo ein eingeführtes deutsches Fachwort existiert: „Auftragung" statt „Plot",
  „Ausgleichsgerade" statt „Fit-Linie"; „Fit" nur als „Anpassung" oder „Ausgleichsrechnung" (siehe
  Termbank). Eingeführte Lehnwörter der Fachsprache bleiben (Radikal, Profil, Extrapolation).
- **Übersetzt wird der Sinn, nicht der Satz.** Satzgrenzen dürfen sich verschieben; Inhalt, Zahlen,
  Reihenfolge der Argumente und Absätze bleiben. Nichts hinzufügen, nichts weglassen, keine
  zusätzlichen Erklärungen oder Abschwächungen.
- **Bekannte Stolperfallen**: „Rate" (engl. *rate*) ist im Deutschen die Geschwindigkeit
  („Reaktionsgeschwindigkeit"), nie „Rate"; „rate constant" → „Geschwindigkeitskonstante";
  „barrier" → „Energiebarriere" oder „Barriere"; „collision" → „Stoß"; „encounter" → „Zusammentreffen"
  oder „Begegnung"; „evaluated" (Datensammlung) → „empfohlen" oder „ausgewertet" (Termbank).

## 3a. Übersetzungsanpassungen: zeitgemäße Wörter statt wörtlicher oder veralteter

Vom Herausgeber am Piloten festgestellt (OS, 2026-11-22) und als allgemeine Regel übernommen:

- **Zeitgemäße Hochschulsprache vor älterem Lehrbuchwortschatz.** „Reaktanten" (oder „Ausgangsstoffe"),
  nicht „Edukte", das veraltet klingt. Wo ein Wort in Lehrbüchern der 1980er und 1990er Jahre üblich
  war, heute aber altmodisch wirkt, gilt die heutige Form; im Zweifel die Termbank fragen und neue
  Fälle dort vorschlagen.
- **Gegenstände nach ihrer Funktion benennen, nicht nach der wörtlichen Übersetzung.** Die englische
  „canister" der Methanmessungen wird „Behälter" („Behälter A", „Behälter B"), nicht „Flasche" oder
  „Gasflasche", die im Satz seltsam klingen, und nicht „Gefäß", das nach Laborglas klingt. Der Prüfer
  fragt bei jedem Alltags- oder Laborgegenstand: Würde eine deutsche Dozentin genau dieses Wort
  verwenden? Wenn die Quelle (Registereintrag) nicht mehr verrät als das Englische, wird das
  neutralste passende Wort gewählt.
- **Wörter als Werte tragen Grammatik.** Ein berechneter Wert, der ein Zahlwort ist (englisch „four"),
  erscheint im Deutschen klein und frei stehend („vier Mal so steil", nicht „vier-mal", nicht „das
  vierfache"); Ziffernwerte werden mit Bindestrich angeschlossen („2,8-mal so groß").
- **Solche Anpassungen gelten für alle Stellen**: Fließtext, Bildbeschriftungen, Alternativtexte,
  ausführliche Beschreibungen, CSV-Spaltenköpfe (über `strings_de.py`) und TikZ-Beschriftungen.
- **Nie zwei Formeln, Zahlen oder Gleichungsnummern ohne Wort dazwischen.** Die deutsche
  Verbzweitstellung stellt leicht eine Formel neben einen Wert („von OH + CH4 0,50 × 10⁻¹⁴",
  „Gl. 10.19 −Ea/R", „bei 1234 K 4,34 × 10⁻¹²"); gedruckt liest sich das als Rechnung. Ein Wort
  dazwischen setzen („gleich", „den Wert", „ergibt sich ... der Wert") oder umstellen. Trennbare Verben
  nicht über eine abgesetzte Gleichung spannen („sagt ... [Gleichung] voraus" lässt „voraus." allein
  stehen). Gefunden vom Sprachprüfer des Piloten (L1, L2, L5–L8, L18).
- **Rechenoperationen benennen, nicht ihr Ergebnis**: „Logarithmieren beider Seiten ergibt", „wenden wir
  die Exponentialfunktion an"; nicht „der Logarithmus beider Seiten ergibt" (Lehnübersetzung von
  "taking the logarithm of both sides"). „Kehrwert" statt „inverses Quadrat".
- **Eigennamen-Komposita mit Bindestrich** und großem Anfangsbuchstaben auch mitten im Satz:
  „Van-’t-Hoff-Gleichung", „Van-der-Waals-Gleichung" (Duden).

## 4a. Indizes und Symbole: was übersetzt wird und was nicht

Entschieden nach den Einwänden von OS (2026-11-22) und einer Recherche in freien deutschen Quellen
(Wikipedia, Vorlesungsskripte aus Clausthal, Mainz, KIT, Freiburg, Karlsruhe, Graz, Lexika; Belege in
`translations/de/checks/research_subscripts.md`). Grundsatz: **IUPAC-Indizes sind international und
bleiben; buchinterne Abkürzungen englischer Wörter werden deutsch.** Jede Größe wird bei ihrer ersten
Verwendung im Kapitel einmal auf Deutsch benannt („die Verdampfungsenthalpie $\Delta_\mathrm{vap}H$").

| Englisch | Deutsch | Begründung |
| --- | --- | --- |
| Δ_vap, Δ_fus, Δ_sub, Δ_mix, Δ_r, Δ_f, Δ_c | bleiben | IUPAC; in neueren deutschen Skripten üblich. Δ_V H, Δ_S H, Δ_R H, Δ_B H (ältere deutsche Schreibweise) sind mehrdeutig oder nur deutsch |
| Δ‡ (Aktivierung) | bleibt | in allen Quellen |
| E_a | bleibt (entschieden D15, OS 2026-11-22) | IUPAC; deutsche Quellen schreiben häufiger E_A (etwa 8 gegen 3). Vorschlag: E_a, gleiche Formeln in beiden Ausgaben |
| E_a,f, E_a,r; k_f, k_r (forward, reverse) | E_a,hin, E_a,rück; k_hin, k_rück | keine IUPAC-Symbole; k_hin/k_rück stehen in deutschen Wikipedia-Artikeln. Makros `\Eahin`, `\Earueck`, `\khin`, `\krueck`. Für Teilschritte eines Mechanismus bleiben k_1, k_−1 |
| T_c, p_c, V_c (kritisch) | bleiben | Wikipedia, Clausthal; „T_krit" nur vereinzelt |
| V_m, q_rev, μ_JT, p_ex | bleiben | einzige in deutschen Quellen gefundene Formen |
| i, f (initial, final) | bleiben (entschieden D16, OS 2026-11-22) | keine deutsche Form belegt außer A, E (ein Skript), die mit Helmholtz-Energie A und Energie E kollidieren |
| id (ideal), g in Δν_g | bleiben | IUPAC-Konvention; keine deutsche Gegenform gefunden |
| T_b, T_m (Siede-, Schmelzpunkt) | bleiben (oder T_fus) | T_S, T_V, T_schm nicht belegt und mehrdeutig |
| c für Konzentration (K_c), m (molar), r in Δ_r | bleiben | IUPAC |

Erweiterung auf das ganze Buch (Entscheider, 2026-11-22; Bestand aus allen aufrechten Indizes der englischen Quellen
`book/src/ch*.tex`, `spec/notation.md` und den Recherchen `termwork/research_*.md`). Zahlen in Klammern: Vorkommen im
englischen Buch und Kapitel. Indizes, die Stoffe, Teilchen oder Zustände bezeichnen (B, H₂O, Ag⁺, 1s, HF, D₂, HA,
Kapitelmarken R2, R5), bleiben ohnehin.

| Englisch | Deutsch | Begründung |
| --- | --- | --- |
| Δ_trs, Δ_at, Δ_c (Umwandlung, Atomisierung, Verbrennung) | bleiben | IUPAC wie Δ_vap; TUC1 schreibt Δ_tr, ebenfalls aus dem Englischen |
| Δ_unf (Proteinentfaltung, 12, Kap. 3) | Δ_entf | buchintern; schwacher Beleg (Biochemie schreibt oft Δ_U oder Δ_D) |
| ΔS_sur, ΔS_tot (Umgebung, gesamt; 112, Kap. 4, 5, 25) | ΔS_Umg, ΔS_ges | buchintern, nicht IUPAC; TUC1 schreibt S_Umgebung. (entschieden D17, OS 2026-11-22) |
| q_hot, q_cold, T_hot, T_cold (229, Kap. 4) | q_w, q_k, T_w, T_k | buchintern; TUC1 nennt w/k (warm/kalt) als die deutschen Indizes. (entschieden D18, OS 2026-11-22) |
| T_low (Untergrenze der Messung, Kap. 4) | T_min | lateinisch, in beiden Sprachen lesbar |
| C_cal (Kalorimeter), C_w (Wasser) | C_Kal, C_W | buchintern; „Kalorimeterkonstante" im Praktikum |
| n_gas, b_acid (Kap. 3, 8) | n_Gas, b_Säure | Wort; „gas" und „Gas" gleich |
| w_exp, w_nonexp (Volumen- und Nicht-Volumenarbeit; Kap. 5, 9) | w_vol, w_nvol | buchintern; folgt dem Begriff (OS-Liste Punkt 25). (entschieden D22, OS 2026-11-22) |
| T_B, p_r, V_r, T_r, Z_c, μ_JT, A_DH | bleiben | Namen (Boyle, Joule-Thomson, Debye-Hückel) oder IUPAC; r = reduziert auch deutsch |
| r_crit, [Br⁻]_crit (kritisch; 20, Kap. 6, 11) | r_krit, [Br⁻]_krit | buchintern; WP Kelvingleichung schreibt r_krit. T_c, p_c, V_c bleiben (IUPAC, s. oben) |
| K_a, K_w, K_sp, pK_a (Säure, Wasser, Löslichkeit; Kap. 8, 9, 11) | bleiben | IUPAC wie E_a; deutsche Schulform K_S, K_W, K_L (WP Säurekonstante) einmal nennen. (entschieden D19, OS 2026-11-22) |
| K_b, K_f (ebullioskopisch, kryoskopisch; Kap. 7), K_H | bleiben | IUPAC-Symbole; deutsche Quellen uneinheitlich (WP: E_n) |
| γ (Adiabatenexponent), θ (Celsius-Temperatur), Q_r | bleiben | notation.md; deutsche Physik schreibt κ und ϑ, beide kollidieren im Buch (κ_T) |
| v_mp, v_mean, v_rms, v_rel (Geschwindigkeiten; 175, Kap. 0, 1, 11–14, 17, 26) | v_w, ⟨v⟩, v_rms, v_rel | mp, mean buchintern englisch (WP: v̂, v̄); rms international (auch im Deutschen „RMS"), rel lateinisch; ⟨v⟩ definiert das Englische selbst als v_mean. (entschieden D20, OS 2026-11-22) |
| k_obs (beobachtet; 37, Kap. 10, 11, 23) | k_eff | buchintern; KIT schreibt k_eff, keine Quelle mit k_obs oder k_beob. (entschieden D21, OS 2026-11-22) |
| k_cat, Δ‡G_cat; k_non (unkatalysiert, Kap. 11) | k_cat, Δ‡G_cat bleiben; k_unkat | k_cat ist das internationale Enzymsymbol (KIT, MZ); „non" buchintern |
| K_M, K_M,app, K_I, v_max, E_min, max, min, rel, ads, des | bleiben | IUPAC, Biochemie-Standard oder lateinisch |
| A_coll (Stoßtheorie, Kap. 11, 27), d_AB, σ_AB | A_Stoß; d_AB, σ_AB bleiben | „coll" buchintern; AB sind Teilchenlabel |
| Θ_R, Θ_V (343, Kap. 25–27); Γ_vib | bleiben | R und V lesen sich auch deutsch (Rotation, Vibration); deutsche Quellen schreiben Θ_rot, Θ_vib, also ebenfalls nicht deutsch |
| q‡_full, q_V,new, q_R,lost (Kap. 27) | q‡_voll, q_V,neu, q_R,verl | buchintern |
| T_eff, Z_eff, m_eff; E_k,max (kinetisch) | bleiben | „effektiv", „kinetisch" auch deutsch |
| x_tp (Umkehrpunkt, 33, Kap. 15) | x_U | buchintern |
| ψ_trial, E_trial (Kap. 18) | ψ_T, E_T | buchintern; folgt dem Begriff Testfunktion (OS, 2026-11-22, Punkt 23) |
| E_upper, E_lower (Kap. 13, 25) | E_o, E_u | buchintern |
| λ_calc, λ_meas (Kap. 15, 17, 18) | λ_ber, λ_gem | buchintern |
| E_corr (Korrelation), E_so (Spin-Bahn), E_HF, E_el, E_ea, μ_ion, ε_HOMO | E_korr, E_SB; die übrigen bleiben | corr und so buchintern englisch; HF, el, ea, ion, HOMO lesen sich deutsch oder sind Namen |
| y_left, y_right (Trapezregel, Kap. 5, 9) | y_links, y_rechts | buchintern |
| [J]_in, [J]_out, E_mem (Membran, Kap. 9) | [J]_innen, [J]_außen; E_mem bleibt | buchintern |
| N_cell (Kap. 4), x_cm (Schwerpunkt, Kap. 22) | N_Zelle, x_S | buchintern |
| A_red, A_ir (Pulsoximetrie, Kap. 22) | A_rot, A_IR | buchintern; „rot" kollidiert in Kap. 22 mit keinem Index |
| B_loc (lokales Feld, Kap. 24) | B_lok | buchintern |
| k_F, k_IC, k_ISC, τ_DA, n_ph, ν̃_abs, ν_ref, μ_ind, K_cd, c_ibu | bleiben | international (Photophysik, SI) oder deutsch lesbar |
| ortho, para (Wasserstoff) | bleiben | auch deutsch |

Kapitel 21 und 22 verwenden keine weiteren wortbildenden Indizes; Symmetrierassen (A₁, B₂, E, T₂g) bleiben als
Mulliken-Symbole.

**Englische Indizes, die bleiben, werden erklärt** (OS, 2026-11-22). Ein deutscher Leser entschlüsselt „vap" nicht
wie ein englischer „vaporization". Jeder beibehaltene Index, der ein englisches Wort abkürzt, wird deshalb bei
seiner ersten Verwendung im Buch einmal erklärt, kurz in Klammern: „die Verdampfungsenthalpie
$\Delta_\mathrm{vap}H$ (vap von engl. *vaporization*)"; bei der ersten Verwendung in einem späteren Kapitel genügt der
deutsche Name der Größe. Dazu kommt eine Übersichtstabelle „Indizes aus dem Englischen" in den Vorspann der
deutschen Ausgabe, neben der Konstantenseite, erzeugt aus dieser Tabelle. Betroffen (Häufigkeit im englischen Buch,
erstes Kapitel): trs (109, Kap. 3, transition), vap (88, Kap. 3), fus (87, Kap. 3, fusion), sub (13, Kap. 3),
at (11, Kap. 3, atomization), ads, des (10, 9, Kap. 11), cat (82, Kap. 11, catalyzed), coll (16, Kap. 11, collision), vib (13,
Kap. 21), abs, em (Kap. 23), IC, ISC (Kap. 23), ref (Kap. 24), corr (Kap. 20, correlation), calc, meas
(calculated, measured), mem (Kap. 9, membrane), ind (Kap. 22, induced), JT (Joule–Thomson, ein Name, nur bei der
ersten Verwendung); r, f, c (reaction, formation, combustion) werden bei Δ_r, Δ_f, Δ_c ebenfalls einmal erklärt,
weil f und c im Deutschen nicht an Bildung und Verbrennung erinnern. Nicht erklärt werden Indizes, die im Deutschen
gleich lesbar sind (min, max, rel, eff, m für molar, id für ideal, ortho, para, und nach OS, 2026-11-22, auch mix,
rev, eq, ex). Liste aus `book/src` gezählt
(2026-11-22); Übersetzer ergänzen neue Fälle.

## 3b. Deutsch im englischen Original, Englisch in der deutschen Ausgabe

Beides vom Herausgeber angeregt (OS, 2026-11-22).

**Deutsche Wörter, die das Englische erklärt, werden nicht zurückübersetzt.** Das englische Buch erklärt an einigen
Stellen deutsche Wörter für englische Leser; im Deutschen entfällt die Erklärung, der Inhalt bleibt.
Bestand (book/src, 2026-11-22):

| Stelle | Englisch | Deutsch |
| --- | --- | --- |
| 14.3 | "eigen" is German for "own" | Erklärung entfällt; höchstens „ein Wert, der dem Operator eigen ist" |
| 18.3 | building-up principle, also called the Aufbau principle after the German word | „Aufbauprinzip" (ein Begriff, kein Zusatz) |
| 18.4 | the German name Hund is pronounced roughly "hoont" | entfällt; „Hundsche Regeln" |
| 19.3 | g from German *gerade* (even), u from *ungerade* (odd) | „g (gerade) und u (ungerade)", ohne Übersetzung |
| 13.3, Bildunterschrift und Beschreibung | Fraunhofer's labels "written in German script", "the German color names read red, …" | die Beschriftung direkt wiedergeben (Kurrentschrift, Farbnamen wie im Original) |
| 4.3 | heat pumps in Germany | bleibt (Inhalt) |

Übersetzer prüfen jeden Abschnitt auf „German", deutsche Kursivwörter und Aussprachehinweise; ein neuer Fund kommt
in diese Tabelle.

**Englische Fachwörter einmal nennen, wo es dem Lernen dient.** Bei der Definition (`\term`) steht der englische
Begriff einmal in Klammern, kursiv mit „engl.": „die Wechselzahl (engl. *turnover number*)". Nur in zwei Fällen:
(1) Studierende begegnen dem englischen Wort in Fachliteratur, Software oder Gerätemenüs, und es weicht vom deutschen
ab (*rate-determining step*, *basis set*, *steady state*, *chemical shift*, *absorbance*); (2) der deutsche Begriff ist
nicht selbsterklärend, der englische schon (*turnover number* für Wechselzahl, *mole of reaction* für Formelumsatz,
*compression factor* für Realgasfaktor). Nicht bei Wörtern, die in beiden Sprachen gleich oder durchsichtig sind
(Entropie, Enthalpie, Fugazität) und nicht bei Begriffen, die im Deutschen ohnehin englisch bleiben (HOMO, LUMO,
Intersystem Crossing). Sparsam: höchstens ein oder zwei je Abschnitt, etwa 100 im Buch. Die Termbank markiert sie
(Spalte „engl. nennen").

## 3c. Formeln und Werte stehen bei ihrem Bezugsnomen (OS, 2026-11-23)

Formeln, Symbole und Werte, die ein Nomen identifizieren oder näher bestimmen, stehen unmittelbar hinter diesem
Bezugsnomen oder dort in Klammern: „dem Umfang $2\pi r$ eines Rings", „dem Zustand ohne Winkelbewegung ($l=0$)". Sie
stehen nicht erst hinter dem Verb am Satz- oder Teilsatzende, wie es bei einer wörtlichen Übersetzung der englischen
nachgestellten Apposition („…, $2\pi r$,") geschieht.

Nicht betroffen sind Formeln oder Werte, die selbst das Prädikat, ein Rechenergebnis oder eine vollständige Aussage
bilden: „Der Umfang ist $2\pi r$", „Die Rechnung ergibt $3{,}2\ \mathrm{kJ\,mol^{-1}}$." Ebenso eine abgesetzte
Gleichung direkt neben ihrem Nomen („Diese Summe, [Gleichung], ist …").

Prüffrage: Identifiziert die Formel ein zuvor genanntes Nomen, oder bildet sie selbst die Aussage beziehungsweise das
Ergebnis? Im ersten Fall gehört sie nach vorn; steht zwischen Bezugsnomen und Formel ein Verb oder ein anderes Nomen,
ist die Stellung zu prüfen. (Regel aus OS' Stichproben, Wortlaut nach einer externen Prüfung durch ChatGPT verfeinert;
erste Anwendungen: 14.4, 16.1, 19.1, 24.1, 27.1.)

## 4. Chemische Namen und Formeln

- **Namen nach IUPAC, deutsche Form** (wie im deutschen Hochschulunterricht üblich): Methan,
  Hydroxylradikal (Hydroxyl-Radikal), Stickstoffmonoxid (für NO; „Stickoxid" ist ungenau),
  Stickstoffdioxid, Distickstofftetroxid (N₂O₄), Distickstoffpentoxid (N₂O₅), Nitratradikal (NO₃),
  Ozon, Sauerstoff, Wasser, Kohlenstoffdioxid (nicht „Kohlendioxid" (entschieden D6, OS 2026-11-22): beide üblich;
  Vorschlag: Kohlenstoffdioxid, wie im Schulunterricht seit den 2000er Jahren).
- Formeln wie im Englischen gesetzt (aufrecht, `\mathrm{CH_4}`). Phasenangaben (g), (l), (s), (aq)
  bleiben.
- Elementnamen: Natrium, Kalium, Schwefel, Aluminium, Caesium (IUPAC-deutsch, nicht „Cäsium"
  (entschieden D7, OS 2026-11-22): Duden lässt beide zu).

## 5a. Titel werden neu geschrieben, nicht übersetzt

Kurze englische Titel wörtlich übersetzt klingen im Deutschen schief (OS, 2026-11-22: „und die Schritte
dahinter", „Verbreiteter Irrtum"). Kapitel-, Abschnitts- und Unterabschnittstitel und Kastentitel werden
deshalb aus dem Inhalt neu formuliert: kurze Nominalgruppen (zwei bis sechs Wörter), mit „und" oder
Komma verbunden, selten mit Doppelpunkt, wie in deutschen Vorlesungsskripten (29 Beispiele in
`checks/research_terms.md`). Ein Standardbegriff darf Titel sein („Gekrümmte Arrhenius-Diagramme").
Jeder deutsche Titel geht an OS, wie die englischen.

## 5. Namen der Kästen und Bausteine

Diese Namen sind fest. Sie übersetzen die englischen Namen (formatting.md §3–5a) sinngemäß und
vermeiden die Kastennamen deutscher Lehrbücher (§6).

| Englisch | Deutsch | Anmerkung |
| --- | --- | --- |
| Derivation | Herleitung | nummeriert: „Herleitung 10.2: …" |
| Worked example | Beispiel | nummeriert: „Beispiel 10.6: …" (englisch gedruckt als „Example") |
| – Method / Answer / Your turn | Vorgehen / Lösung / Jetzt Sie | (entschieden D8, OS 2026-11-22): „Jetzt Sie" (knapp, Sie-Register) oder „Selbst versuchen" |
| Quick example | Kurzbeispiel | |
| Common misconception | Häufiger Irrtum | (OS, 2026-11-22; kein fester Name in freien Quellen; die Didaktik sagt „Fehlvorstellung") |
| In practice | Aus der Praxis | Titel: „Aus der Praxis: Methan in kalter Luft" |
| A look back | Rückblick | |
| Math note (label „Math") | Mathe-Hinweis (Etikett „Mathe") | (entschieden D9, OS 2026-11-22): „Mathe" ist umgangssprachlich; Alternative „Rechnen" oder „Mathematik" |
| Key idea | Kernaussage | |
| Why it matters | Wozu das gut ist | ohne Fragezeichen (indirekter Fragesatz); entschieden D10, OS 2026-11-22 |
| Before you start | Voraussetzungen | |
| Sections (opener list) | Abschnitte | |
| Chapter summary | Zusammenfassung des Kapitels | |
| Practice and challenges | Übungen und Vertiefungsaufgaben | (entschieden D11, OS 2026-11-22) |
| Practice item P10.4 | Übung Ü10.4 | Etikett Ü; (entschieden D11, OS 2026-11-22): P/C behalten erleichtert den Austausch zwischen den Ausgaben |
| Challenge C10.2 | Vertiefungsaufgabe V10.2 | Etikett V |
| (Concept), (Math skill) | (Konzept), (Rechentechnik) | |
| Solutions | Lösungen | |
| Answer: … (in Your turn) | Ergebnis: … | |
| Try it | Ausprobieren | nur HTML |
| Long description (and data) | Ausführliche Beschreibung (und Daten) | HTML-Details |
| Figure, Table, Equation | Abbildung, Tabelle, Gleichung (Gl.) | |
| Section, Chapter, Part | Abschnitt, Kapitel, Teil | |

## 6. Wortlaut deutscher kommerzieller Lehrbücher vermeiden

Wie CLAUDE.md, Regel 4, für die englischen Bücher. Zu prüfen sind mindestens: Atkins/de Paula,
*Physikalische Chemie* (Wiley-VCH, deutsche Ausgabe) und *Kurzlehrbuch Physikalische Chemie*; Wedler/
Freund, *Lehrbuch der Physikalischen Chemie*; Engel/Reid, *Physikalische Chemie* (Pearson); Kuhn/
Försterling, *Principles of Physical Chemistry* (nur englisch, aber deutsche Tradition).

- **Nicht übernehmen**: Kastennamen und Rubriken dieser Bücher, insbesondere die deutschen Fassungen
  der Atkins-Rubriken („Illustration", „Begründung", „Selbsttest", „Werkzeugkasten",
  „Mathematischer Exkurs", „Checkliste der Konzepte", „Was Sie wissen sollten"); Wedlers
  Kapitelüberschriften und Merksätze im Wortlaut; Aufgaben, Zahlen und Beispielreaktionen in deren
  Formulierung.
- **Erlaubt**: Standardbegriffe des Faches (Arrhenius-Gleichung, Aktivierungsenergie, Stoßtheorie,
  Übergangszustand), auch wenn sie in diesen Büchern als Überschrift stehen (wie CLAUDE.md, Regel 4,
  für Standardnamen).
- Überschriften der Kapitel und Abschnitte werden vor der Freigabe gegen die Inhaltsverzeichnisse der
  deutschen Atkins- und Wedler-Ausgaben geprüft (Aufgabe für einen menschlichen Prüfer oder einen
  Agenten mit Zugang zu den Inhaltsverzeichnissen; im Piloten nicht geprüft).

## 7. Abbildungen und Barrierefreiheit

- **Achsen mit Dezimalkomma**, Beschriftungen auf Deutsch, Größenkalkül wie im Englischen:
  „Inverse Temperatur, 1000 K/*T*", „Temperatur, *T*/K", „Geschwindigkeitskonstante,
  ln[*k*/(cm³ Molekül⁻¹ s⁻¹)]". (entschieden D12, OS 2026-11-22): „Molekül⁻¹" in Einheiten (deutsche Lehrbücher und die
  IUPAC-Grünbuch-Übersetzung schreiben teils „Molekül⁻¹", teils lassen sie es weg: cm³ s⁻¹).
  Vorschlag: „Molekül⁻¹" in Text und Abbildungen, wie das Englische „molecule⁻¹".
- **Bildunterschriften in kurzen ganzen Sätzen** (OS, 2026-11-25, 12:40; ersetzt die Doppelpunkt-Regel für
  Legenden vom 2026-11-24). Der erste Satz, die Aussage der Abbildung oder Tabelle, bleibt, wie er ist. Alles
  Weitere steht in kurzen ganzen Sätzen mit Verb, nicht als Nominalgruppe der Bedingungen: „Die Kurve zeigt den
  Druck von 1 mol Gas bei 300 K“, „Gezeigt ist …“, „Aufgetragen ist … gegen …“, „Die Tabelle nennt …“, nicht
  „Druck von 1 mol Gas bei 300 K, berechnet …“. Kein Satz über etwa 25 Wörter; ein längerer wird geteilt.
- **Strichpunkte nur zwischen ganzen Sätzen**, nie in Parameterlisten: „(24,9 L, 1,00 bar, 300 K)“, nicht
  „(24,9 L; 1,00 bar; 300 K)“. Eine Liste nackter Dezimalzahlen, die mit Kommas mehrdeutig würde, bekommt an
  jeder Zahl die Einheit oder wird umgestellt („bei 1,02 h, 2,04 h und 3,07 h“; „0,32 für die durchgezogene,
  0,10 für die gestrichelte Kurve“). In Bildunterschriften ersetzt das die Strichpunkt-Regel für
  Dezimalzahllisten aus `agents/translator_de.md` (v1.1).
- **Legenden werden kurze Sätze**: „Die durchgezogene Kurve ist die Adiabate, die gestrichelte die Isotherme.“
  statt „Durchgezogene Kurve: Adiabate; gestrichelte Kurve: Isotherme“; „Die Kreise sind Messwerte.“ statt
  „Kreise: gemessen“. Kurze Klammerangaben zur Linien- oder Symbolart („(gestrichelt)“, „(Kreise,
  durchgezogen)“) und der Zusatz „Schema, nicht maßstabsgetreu.“ bleiben.
- Werte (`\val`), Beschriftungen, Symbole, Querverweise und Alternativtexte bleiben dabei unverändert. Die
  englischen Bildunterschriften behalten ihre Form; Fließtext, Alternativtexte und ausführliche Beschreibungen
  bleiben Prosa. Grund: OS fand die deutschen Bildunterschriften schwer lesbar, mit Ketten aus Kommas und
  Strichpunkten; sie trugen die englische Form (Aussage, verblose Nominalgruppe, Legendenfragmente) ins Deutsche
  (`process_diary_v2.md`, 2026-11-25, 12:25 und 12:40).
- Die Abbildungen entstehen aus dem englischen Rechenskript; das deutsche Skript ersetzt nur Texte und
  Zahlformat (`translations/de/compute/`). Keine Zahl, keine Kurve, kein Achsenbereich ändert sich.
- **Alternativtexte und ausführliche Beschreibungen** auf Deutsch, aus Vorlagen der
  Zeichenkettentabelle (`strings_de.py`), mit den Zahlen des englischen Skripts im deutschen Format.
  Alternativtext höchstens etwa 150 Zeichen (wie im Englischen).
- **Sprache des Dokuments**: PDF `lang=de-DE`, HTML `lang="de"`. Englische Einsprengsel (selten:
  Eigennamen) werden nicht ausgezeichnet.

## 8. Einschränkungen dieses Entwurfs

Die Regeln sind am Abschnitt 10.4 entwickelt. Für Thermodynamik (Teil I), Quantenmechanik und
Spektroskopie wird die Termbank wachsen; neue Begriffe werden dort vorgeschlagen und von OS (oder
einem deutschsprachigen Teilherausgeber) freigegeben, wie neue Symbole in `spec/notation.md`.

## Offene Entscheidungen für OS

| Nr. | Frage | Vorschlag |
| --- | --- | --- |
| D1 | Indizes f/r (forward/reverse) | entschieden (OS, 2026-11-22): übersetzen, hin/rück (§4a) |
| D2 | CSV-Dateien der Abbildungsdaten mit Dezimalpunkt | entschieden: Punkt behalten; HTML-Tabelle mit Komma (OS 2026-11-22) |
| D3 | Schweizer Schreibung (ss) | entschieden: nein, deutsche Standardschreibung (OS 2026-11-22) |
| D4 | „Abbildung" ausgeschrieben im Fließtext | entschieden: ja; „Abb." nur in Klammern (OS 2026-11-22) |
| D5 | Ersatz für „Notice that/Note that" im Fließtext | entschieden: umformulieren, „wohlgemerkt" sparsam (OS 2026-11-22) |
| D6 | Kohlenstoffdioxid oder Kohlendioxid | entschieden: Kohlenstoffdioxid (OS 2026-11-22) |
| D7 | Caesium oder Cäsium | entschieden: Caesium (OS 2026-11-22) |
| D8 | „Your turn" | entschieden: „Jetzt Sie" (OS 2026-11-22) |
| D9 | Etikett des Math-Kastens | entschieden: „Mathe" (Kasten: „Mathe-Hinweis") (OS 2026-11-22) |
| D10 | „Why it matters" | entschieden: „Wozu das gut ist", ohne Fragezeichen (OS 2026-11-22) |
| D11 | „Practice and challenges", Etiketten P/C | entschieden: „Übungen und Vertiefungsaufgaben", Ü/V (OS 2026-11-22) |
| D12 | „Molekül⁻¹" in Einheiten | entschieden: ja (OS 2026-11-22) |
| D13 | Prozent mit schmalem Leerzeichen (20 %) | entschieden: ja (DIN 5008) (OS 2026-11-22) |
| D15 | E_a oder E_A (deutsche Mehrheit) | entschieden: E_a (IUPAC) (OS 2026-11-22) |
| D16 | Indizes i, f (initial, final) | entschieden: behalten (OS 2026-11-22) |
| D17 | ΔS_sur, ΔS_tot (§4a) | entschieden: ΔS_Umg, ΔS_ges (OS 2026-11-22) |
| D18 | q_hot, q_cold, T_hot, T_cold (§4a) | entschieden: w, k (warm, kalt) (OS 2026-11-22) |
| D19 | K_a, K_w, K_sp oder deutsch K_S, K_W, K_L (§4a) | entschieden: IUPAC behalten, deutsche Form einmal nennen (OS 2026-11-22) |
| D20 | v_mp, v_mean, v_rms, v_rel (§4a) | entschieden: v_w, ⟨v⟩, v_rms, v_rel (OS 2026-11-22) |
| D21 | k_obs (§4a) | entschieden: k_eff (OS 2026-11-22) |
| D22 | w_exp, w_nonexp (§4a) | entschieden: w_vol, w_nvol (OS 2026-11-22) |
| D23 | ψ_trial, E_trial (§4a) | entschieden: ψ_T, E_T (Testfunktion; OS 2026-11-22) |
| D14 | Die 10-K-Faustregel im Irrtumskasten einmal als „RGT-Regel" benennen (so kennen sie deutsche Schüler, meist als „Verdopplung bis Vervierfachung") | entschieden: ja, einmal in Klammern (OS 2026-11-22) |
