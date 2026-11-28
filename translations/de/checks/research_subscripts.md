# Research: German subscript conventions (read-only web survey, 2026-11-22)

Question: how do freely available German sources write symbol subscripts that abbreviate English words, so that the German edition can decide between IUPAC-style English-derived subscripts (E_a, Δ_vap H, T_c, p_ex, ...) and German-derived ones (E_A, Δ_V H, T_krit, p_a, ...)?

Method: de.wikipedia.org pages fetched and read (page-level notation extracted by a fetch tool, so exact typography such as sub/superscript was sometimes not recoverable); German university lecture scripts and lab manuals downloaded as PDF and searched with pdftotext; chemie.de; search snippets for the rest. "Sources" counts distinct documents or sites, not mentions. Counts are small and non-systematic; they show tendencies, not a census.

## Summary of the picture

- Activation energy: German sources mostly write capital E_A (about 8 sources), with E_a in a minority (about 3, two of them mixing both). The IUPAC form E_a is not alien in German.
- Forward/reverse: Hinreaktion / Rückreaktion is the standard wording. Rate-constant labels split: k_hin / k_rück (Wikipedia, 3 sources), k_1 / k_-1 (2 lecture scripts), k_f / k_r (1, in a surface-kinetics section). The labels E_a,hin or E_a,f were not found anywhere.
- Energy maximum: Übergangszustand overwhelmingly (at least 8 sources); aktivierter Komplex is the second name, and one lecture script marks it "veraltet".
- Δ subscripts: German-derived single capitals (Δ_V H, Δ_R H, Δ_B H, ΔH_V) dominate Wikipedia articles, chemie.de and older lab manuals; IUPAC/English-derived lowercase (Δ_vap H, Δ_fus H, Δ_sub H, Δ_r H, Δ_f H) appears in the university lecture script with the most careful notation, in one lab manual, in Wikipedia's Schmelzenthalpie and van't-Hoff articles, and in the commercial-book convention. It is a real split, not a settled German standard.
- No freely visible text of the German Green Book or of DIN 32642 / DIN 1304 about these subscripts was found (see "Not verified").

---

## 1. Activation energy and forward/reverse labels

### 1a. Symbol for activation energy

| Variant | Sources | Evidence (URL) |
| --- | --- | --- |
| E_A (capital) | about 8: Wikipedia Arrhenius-Gleichung ("EA Aktivierungsenergie"), Stoßtheorie, Eyring-Gleichung ("E_A = ΔH‡ + RT"), Reaktionskinetik, Aktivierungsenergie (body text); Wikibooks Formelsammlung Reaktionskinetik; TU Clausthal PC II script; Siegen PC1 slides (snippet) | https://de.wikipedia.org/wiki/Arrhenius-Gleichung ; https://de.wikipedia.org/wiki/Eyring-Gleichung ; https://de.wikibooks.org/wiki/Formelsammlung_Physikalische_Chemie/_Reaktionskinetik ; https://www.pc.tu-clausthal.de/fileadmin/Sites/PC/Documents/Vorlesungen/PC_II_Jul_2025.pdf |
| E_a (lowercase) | about 3: Wikipedia Aktivierungsenergie (diagram caption only; its text uses E_A); KIT script (Elstner/Weis, PC I-B Kinetik, uses "Ea" and "EA" in the same text); Freiburg scripts (Gräber, "Ea") | https://de.wikipedia.org/wiki/Aktivierungsenergie ; https://www.ipc.kit.edu/tcb/downloads/VOR-PC1-1.pdf ; https://www.atpase.uni-freiburg.de/dokumente/lehre/mst2014/vorlesungsskript |
| E_act, E_akt | none seen | |
| E_u, E_k (uncatalyzed / catalyzed) | 1: Wikipedia Katalysator | https://de.wikipedia.org/wiki/Katalysator |

### 1b. Forward and reverse rate constants and energies

| Variant | Sources | Evidence |
| --- | --- | --- |
| k_hin / k_rück | 3: Wikipedia Gleichgewichtskonstante (k_hin/k_rück = K_c, nothing else used); Wikipedia Reaktionskinetik; TU Clausthal PC II ("k_hin", "Hin- und Rückreaktion") | https://de.wikipedia.org/wiki/Gleichgewichtskonstante ; https://de.wikipedia.org/wiki/Reaktionskinetik |
| k_1 / k_-1 | 2: KIT script ("Geschwindigkeitskonstanten für die Hinreaktion mit k1 und für die Rückreaktion mit k-1"); Freiburg scripts (k1, k-1) | https://www.ipc.kit.edu/tcb/downloads/VOR-PC1-1.pdf ; https://www.atpase.uni-freiburg.de/dokumente/lehre/pc1/kinetik2014 |
| k_f / k_r | 1: KIT script, only in the surface-adsorption section (A ⇌ B with k_f, k_r) | same KIT PDF |
| k_A / k_B (elementary equilibrium A ⇌ B) | 1: Wikipedia Reaktionskinetik | |
| Activation energy of Hinreaktion / Rückreaktion | 1 explicit source: KIT script Abb. 7 and text: "Bei der Hinreaktion muss eine Barriere der Energie Ea, bei der Rückreaktion der Energie Ea' überwunden werden" (E_a and E_a', ΔH = E_a − E_a'). E_a,hin / E_a,rück / E_a,f / E_a,r were not found. | https://www.ipc.kit.edu/tcb/downloads/VOR-PC1-1.pdf |

Recommendation (item 1): write E_a (IUPAC) in the German edition, because the book's English text uses it and E_a appears in German lecture scripts and Wikipedia captions, while E_A is also common and an editor who prefers E_A would be equally defensible; consistency with the shared symbol registry (one symbol in both editions) is the stronger argument. For directions use the book's own labels translated, not new inventions: k_f / k_r in English become k_hin / k_rück only if the editor accepts the German word subscripts (they are the commonest in Wikipedia); otherwise keep k_f / k_r and say once "f = forward (hin), r = reverse (rück)". Avoid k_1 / k_-1 for forward/reverse unless the book itself uses them for elementary steps of a mechanism (there they are standard in German too). Use the wording "Aktivierungsenergie der Hinreaktion / der Rückreaktion" (attested at least once, and idiomatic).

---

## 2. Process subscripts on Δ

| Quantity | English-derived variant (sources) | German-derived variant (sources) | Notes and URLs |
| --- | --- | --- | --- |
| Vaporization | Δ_vap H: TU Clausthal PC I script ("molare Verdampfungs-Enthalpie ΔvapH", also T_vap); Mainz Praktikum "Dampfdruck eines Reinstoffes" (Δ_vap H_m, Δ_vap S_m, Δ_vap V_m); Jena Praktikum (ΔvapH per search snippet); DocCheck Flexikon (ΔHvap). About 4 | Δ_V H / ΔH_V / ΔH_v: Wikipedia Verdampfungsenthalpie (ΔH_v, "Δ_V H" and "Δ_vap H" do not appear); Wikipedia Sublimationsenthalpie and Standardbildungsenthalpie (ΔH_V); chemie.de Enthalpie (ΔVH); KIT Praktikum A3 (ΔH_V); Rostock Praktikum V12 (ΔH_v). About 5 | https://www.pc.tu-clausthal.de/fileadmin/Sites/PC/Documents/Vorlesungen/PC_I_WS_2025.pdf ; https://interaktiv.chemie.uni-mainz.de/vpcgp/pdf/dd.pdf ; https://de.wikipedia.org/wiki/Verdampfungsenthalpie ; https://www.ipc.kit.edu/download/A3_02_2017.pdf |
| Fusion | Δ_fus H: Wikipedia Schmelzenthalpie (names Δ_fus H as the IUPAC symbol, calls it a deviation from its own H_fus / H_m,fus); TU Clausthal (ΔfusH, T_fus). 2 | Δ_Schmelz H / Δ_S H: chemie.de Enthalpie ("ΔSchmelzH"). 1. Δ_schm H: not found | https://de.wikipedia.org/wiki/Schmelzenthalpie |
| Sublimation | Δ_sub H: 1 (Sachsen OPAL PC script, "Standardsublimationsenthalpie ΔsubH°") | none found; Wikipedia Sublimationsenthalpie gives no symbol | https://bildungsportal.sachsen.de/opal/oer/7HAMS2OvGsQ0 |
| Mixing | Δ_mix: not found with a German source | Wikipedia Mischungsenthalpie only uses h^E (excess/mixing heat, no Δ_mix); also names it Exzessenthalpie | https://de.wikipedia.org/wiki/Mischungsenthalpie |
| Reaction | Δ_r H: Wikipedia Van-'t-Hoff-Gleichung (Δ_r H°, Δ_r G°, Δ_r S° ...); 1 (a CRH-like symbol in Clausthal PC I could not be decoded) | Δ_R H: Wikipedia Reaktionsenthalpie (ΔH_R); Wikipedia Gleichgewichtskonstante (Δ_R G, never Δ_r G); Sachsen OPAL script (Δ_R H°). 3 | https://de.wikipedia.org/wiki/Van-%E2%80%99t-Hoff-Gleichung ; https://de.wikipedia.org/wiki/Reaktionsenthalpie ; https://de.wikipedia.org/wiki/Gleichgewichtskonstante |
| Formation | Δ_f H: Wikipedia Standardbildungsenthalpie (ΔH_f°; also names Δ_B H°); chemie.de (ΔHf°); Clausthal (ΔfH). 3 | Δ_B H: Sachsen OPAL script ("Standardbildungsenthalpie ΔBH"); Wikipedia as alternative. 2 | https://de.wikipedia.org/wiki/Standardbildungsenthalpie |
| Combustion | Δ_c H°: Wikipedia Standardbildungsenthalpie / Sublimationsenthalpie (also, in a garbled form, "ΔV_H°", apparently a German "Verbrennung" variant). 1 | Δ_V H (V = Verbrennung) would collide with V = Verdampfung; where seen it is flagged as an error by the same article | https://de.wikipedia.org/wiki/Standardbildungsenthalpie |
| Activation | Δ‡G, ΔG‡, ΔH‡, ΔS‡: Wikipedia Eyring-Gleichung; MEDI-LEARN scripts (ΔG‡). Dagger used by all sources that name it; German name freie Aktivierungsenthalpie | | https://de.wikipedia.org/wiki/Eyring-Gleichung |
| General transition | Δ_tr H: Clausthal PC I (ΔtrH, T_tr) | | Clausthal PC I |

Observation worth noting: in the Clausthal script the choice is explained in the text ("Das Subskript fus (von englisch 'fuse') steht für das Schmelzen"), so a German lecturer can use the English-derived subscript and simply define it. The Wikipedia Standardbildungsenthalpie, Sublimationsenthalpie, Schmelzenthalpie and van't-Hoff pages show that German articles themselves mix both families.

Recommendation (item 2): use the IUPAC lowercase subscripts upright in the German edition (Δ_vap H, Δ_fus H, Δ_sub H, Δ_mix H, Δ_r H, Δ_f H, Δ_c H, Δ‡G). Reasons: a single symbol set for both editions, Δ_V H is ambiguous (Verdampfung vs. Verbrennung vs. Volumen), Δ_S H is ambiguous (Schmelzen vs. Sublimation vs. Entropie), and Δ_R H / Δ_B H are not standard outside German. Define each subscript once at its first use with the German word ("vap von engl. vaporization = Verdampfung"), as the Clausthal script does.

---

## 3. Other subscripts

| Item | English-derived (sources) | German-derived (sources) | URLs |
| --- | --- | --- | --- |
| Critical point | T_c, p_c, V_m,c: Wikipedia Kritischer Punkt (body); Clausthal PC I (T_c, p_c); about 2 | T_krit, V_krit, p_krit: TUM Praktikum "Zustandsgleichung realer Gase" (1). Wikipedia caption uses t_k, v_k (1, in a figure caption only). T_k as a body-text symbol not found | https://de.wikipedia.org/wiki/Kritischer_Punkt_(Thermodynamik) ; https://academics.nat.tum.de/fileadmin/w00bzl/nat/studium/org/labs/ph-ap/ap1/ZUS.pdf |
| Molar | V_m: Wikipedia Molares Volumen, Kritischer Punkt (V_m,c), Mainz (Δ_vap V_m). Universal; no German alternative (V_mol) seen | | https://de.wikipedia.org/wiki/Molares_Volumen |
| External pressure | p_ex: Sachsen OPAL script ("-p_ex dV", "Expansion gegen äußeren Druck"); Graz PC1 exercise ("p_ex ist nicht konstant"); BOKU Wien slides (snippet). 3. p_ext: Potsdam paper (snippet). 1 | p_a (außen): not found | https://bildungsportal.sachsen.de/opal/oer/7HAMS2OvGsQ0 ; https://static.uni-graz.at/fileadmin/_files/_project_sites/_nano-lab/unigrazform/Lehrveranstaltungen/PC-1-Ubungsblatt-9-SS20.pdf |
| Initial / final state | i, f: not verified in a German text. | A, E (Anfang, Ende): Sachsen OPAL script (V_A, V_E in w = -p_ex(V_E - V_A); "Zustand A" and "E"). 1. Word-only "Anfangs-/Endzustand", "Anfangsdruck/Enddruck" in Graz (no symbols). 1, 2 (1, 2 are also common for states in thermodynamic Skripte but I did not isolate a source) | same Sachsen PDF |
| Reversible | q_rev, η_rev, dq_rev: Sachsen OPAL ("dS = dq_rev / T"); Clausthal (η_rev). 2 | q_r, q_umk: not found | |
| Ideal | id: not verified | | |
| Gas (Δν_g) | not verified | | |
| Joule-Thomson | μ_JT: Wikipedia Joule-Thomson-Effekt (also "isenthalpe Drosselkoeffizient"); Clausthal PC I (μ_JT). 2 | μ_JT is the form in both; no German-derived alternative seen | https://de.wikipedia.org/wiki/Joule-Thomson-Effekt |
| Boiling point / temperature | T_b: Hamburg PC handout (T_b, T_m); Mainz Praktikum ("Siedetemperatur T_b", with subscript b). 2 | T_Sied: Wikipedia Siedepunkt ("Normalsiedetemperatur T_Sied", elevation ΔT_Sdp). 1. T_S, T_sd, T_V: not found in text read | https://de.wikipedia.org/wiki/Siedepunkt ; https://interaktiv.chemie.uni-mainz.de/vpcgp/pdf/dd.pdf ; https://www.chemie.uni-hamburg.de/studium/chemie-im-nebenfach/c082/vorlesung-082/inhalt/nebenfach-pc-handouts.pdf |
| Melting point / temperature | T_m: Hamburg handout. 1. T_fus: Clausthal. 1 | T_schm, T_S, T_f: not found | same Hamburg PDF ; Clausthal PC I |

Recommendation (item 3): T_c, p_c, V_c (critical); V_m (molar); p_ex (external, attested in three German lecture sources); i and f for initial and final (IUPAC and book; A/E is a minority German habit, and A would clash with Helmholtz energy and area); q_rev; "id" and Δν_g kept as in the English text (not found, hence no evidence to change); μ_JT; T_b and T_m or T_fus (T_b and T_m attested; keep the book's English symbols), not T_S, T_V, T_schm, which are ambiguous. T_krit is the one common German-derived alternative; a one-time sentence "kritische Temperatur T_c" removes the need to adopt it.

---

## 4. Wording: Hin-/Rückreaktion and the energy maximum

### 4a. "Aktivierungsenergie der Hinreaktion / Rückreaktion"

- Hinreaktion / Rückreaktion as paired terms: Wikipedia Katalysator ("beschleunigt ... die Hin- und Rückreaktion gleichermaßen"), Wikipedia Gleichgewichtskonstante, Wikipedia Reaktionskinetik, Freiburg scripts (chapter "Hin- und Rückreaktion"), KIT script, TU Clausthal PC II. At least 6 independent sources.
- Exact phrase "Aktivierungsenergie der Hinreaktion": not found as such; the KIT script says the Hinreaktion barrier has energy E_a and the Rückreaktion barrier E_a'. Wikipedia Aktivierungsenergie and Hammond-Postulat do not use the terms.
- Not seen: Vorwärtsreaktion / Gegenreaktion in the sources read (not searched specifically).

### 4b. Names for the energy maximum

| Term | Sources | Evidence |
| --- | --- | --- |
| Übergangszustand | at least 8: Wikipedia Aktivierungsenergie ("Die energetisch höchste Position repräsentiert den Übergangszustand"), Übergangszustand, Eyring-Gleichung, Hammond-Postulat, Katalysator, Reaktionskinetik; chemie.de Lexikon ("Der Zustand maximaler Energie wird Übergangszustand genannt"); TU Clausthal PC II ("Übergangszustand (veraltet: 'aktivierter Komplex')") | https://de.wikipedia.org/wiki/Aktivierungsenergie ; https://www.chemie.de/lexikon/%C3%9Cbergangszustand.html |
| aktivierter Komplex | 4: Wikipedia Übergangszustand (second name), Eyring-Gleichung, Hammond-Postulat (once), Clausthal (marked veraltet) | https://de.wikipedia.org/wiki/%C3%9Cbergangszustand |
| aktivierter Zustand | 1: Clausthal (distinct from "stoßangeregter Zustand") | Clausthal PC II |
| Sattelpunkt | 2: Wikipedia Reaktionskinetik ("Der Sattelpunkt ist der Ort der höchsten freien Enthalpie"); Wikipedia Übergangszustand ("Sattelpunkt erster Ordnung", mathematical sense) | https://de.wikipedia.org/wiki/Reaktionskinetik |
| Profilmaximum | 1: Wikipedia Katalysator ("erstes Profilmaximum") | https://de.wikipedia.org/wiki/Katalysator |
| Barriere / Aktivierungsbarriere | 3: KIT ("Reaktionsbarriere"), Clausthal PC I and PC II (the barrier, not the state) | |
| Energiemaximum, Scheitelpunkt, Gipfel, Spitze der Barriere | none as a standing term | |

Recommendation (item 4): "Übergangszustand" for the state at the maximum (symbol ‡), "Aktivierungsbarriere" or "Barriere" for the height, "Aktivierungsenergie der Hinreaktion / der Rückreaktion" for the two barriers; mention "aktivierter Komplex" once as the older name; use "Sattelpunkt" only for the saddle point on a potential energy surface.

---

## Not verified / limitations

- No freely visible text of the German Green Book (Grössen, Einheiten und Symbole in der Physikalischen Chemie, VCH 1996, trans. Hausmann, ed. Homann) was found; only catalog records. Its authorship by IUPAC translation implies it carries the English-derived subscripts (vap, fus, sub, mix, r, f, c), but this is an inference, not read evidence. DIN EN ISO 80000-9 (German version of ISO 80000-9, 2020-02, with an amendment 2025) is paywalled; only tables of contents were visible. DIN 32642 and DIN 1304 text on these subscripts was not found.
- Several lecture-script PDFs lost Greek letters and subscripts in text extraction (Freiburg thermodynamics script, Clausthal PC I partly), so exact typography (e.g. whether "CRH" is Δ_r H or Δ_c H) could not be confirmed. Wikipedia notation was read through a summarizing fetch tool and may have flattened sub/superscripts.
- Not found in any German source read: Δ_mix H with a German source, Δν_g, "id" for ideal, i/f for initial/final, T_S / T_sd / T_V for boiling point, T_schm / T_S / T_f for melting point, E_a,hin / E_a,f.
- Some items rest on search snippets only (Siegen slides E_A; Jena Δ_vap H; BOKU p_ex; Potsdam p_ext; DocCheck). Spektrum.de returned HTTP 403 and was not read. LEIFIphysik was not consulted (physics school level, little overlap).
- Commercial German textbooks: not read, as instructed. Search snippets mention that the Freiburg thermodynamics script lists Atkins (German edition) and Wedler/Freund as recommended texts; Wedler's "Lehrbuch der Physikalischen Chemie" is the widely referenced German textbook and is generally associated with German-derived conventions, but this was not verified here.
- Sample size is small (about 25 documents); counts are indicative only.
