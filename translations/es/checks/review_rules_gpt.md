# External review of the Spanish rule package (ChatGPT, pasted by OS, 2026-11-23)

Summary of the review's points, in its order, as the release session read them. Per project practice (review triage
scope): suggestions, not orders; fix real errors minimally, no defensive hedging, no response letter. OS: "I agree on
your main recommendations" (one neutral Latin American-leaning edition, decimal point by default with a comma build,
nosotros/usted, Fisicoquímica).

1. **"Name once" column mixes kinds of information.** It holds true synonyms, different concepts (integral / integral
   definida; ion product of water / autoprotólisis, which names the reaction, not the quantity), other substances
   (hydrogen chloride / fluoruro, bromuro de hidrógeno), two different laws (Wien's / Planck's), explicit wrong senses
   ("puntos de inflexión (wrong sense)" for turning points) and editorial notes ("traslacional, not translacional").
   Translators are told to insert that column at first use. Proposal: columns Preferred | Approved equivalent synonym
   (name once yes/no) | Context or scientific distinction | Avoid / editorial note; split combined rows that are different
   concepts or substances; only approved equivalents go into the text and the regional-variants table.
2. **"Locked" promises more verification than it gives.** Some rows were locked mechanically from an evidence cell that
   supports a different notion (partial charges, whose Wikipedia hit is "Carga formal (different notion)"), or a generic
   page or redirect. Distinguish "approved for this edition" (editor's choice) from "verified in context" (a checked
   source uses the form for the same concept). Wikipedia titles and redirects are leads, not a norm (R10). For regional
   choices count independent courses or institutions, not only occurrences (one Argentine book dominates some counts).
   Use IUPAC's free Spanish summary of the Green Book (iupac.org, "Español-Un-Resumen-Conciso-de-Magnitudes-Unidades-y-
   Símbolos-en-Química-Física", 2022). Reconcile repeated entries: ideal gas (core says never gas perfecto; Chapter 1
   lists it to name once); mean bond enthalpy, degrees of freedom, Debye–Hückel limiting law, parts per million have
   different statuses in different sections. One authoritative row per concept.
3. **Add a rule protecting scientific meaning beyond numbers.** Mappings to check: T_low → T_mín (low is not minimum);
   "Scaled time" → "Tiempo adimensional" (only if the definition makes it dimensionless); "rate → velocidad; never tasa
   or razón" should not govern every mathematical or experimental use; "Statistical mechanics" → "Termodinámica
   estadística" for the part title changes scope. A checker compares English and Spanish for negation and conditions
   (only if, unless, provided that, approximately, in the limit), direction and sign (work on/by, increase/decrease),
   quantitative relations (twice, half, proportional, numerator/denominator), conditions held fixed, and distinctions
   (state vs level, probability vs probability density, heat vs enthalpy, equilibrium vs steady state, order vs
   molecularity). Source-error policy: a suspected error in the English is reported separately, never fixed only in
   Spanish.
4. **Separate Spanish errors from house preferences.** R38: "reportar" (informar) is accepted by the RAE, more common in
   the Americas; "jugar un papel" is established usage (RAE prefers desempeñar); "remover" has accepted removal senses.
   Classify: incorrect translation / context-dependent choice / preferred house form. The "collision" principle should be
   narrow: t½ vs τ matters; ordinary polysemy (solución, julio, celda) is resolved by context and is no reason for
   unusual language. R27: no serial comma in a simple list, not "delete every comma before y".
5. **Titles and feature names reviewable by OS**: a table English → Spanish → literal back-translation → change of
   emphasis (Why it matters → Para qué sirve, which stresses utility; A look back → Retrospectiva / Un poco de historia;
   Before you start → Conocimientos previos; Statistical mechanics → Termodinámica estadística). Drop the claim that
   "Por qué importa" is a calque; choose by what the feature does. Back-translation only for titles, disputed terms and
   changes of emphasis.
6. **Pilot coverage and final acceptance.** The suggested pilot 10.4 has no \sin (item 8: Chapters 0, 13–17, 21); add a
   quantum or math passage with trigonometry, a thermodynamic figure with translated hot/cold or surroundings
   subscripts, and a conceptual argument (state populations, equilibrium conditions). Final acceptance of the whole
   book: completeness; numerical and mathematical agreement; scientific fidelity by an independent reviewer per
   section; Spanish readability of whole passages; rendered output (layout, links, accessibility). A native review of
   several hundred terms plus one section is terminology screening only.
7. **Smaller additions.** Record the exact source revision. One acronym policy (RMN, RPE, CLOA, DFT, HOMO, LUMO: shown
   form, English kept, first-use expansion, searchable alternative). Index rebuilt from Spanish headwords with Spanish
   alphabetization and "see" references from regional or English alternatives. Visible labels vs stable identifiers
   (cross-reference targets, dataset keys, code identifiers, URLs; CSV headers: display text or machine keys?).
   Grammatical templates: placeholders keep identity; agreement beyond un/una (articles, adjectives, plural); glossary
   entries may inflect. Everyday units and analogies (the half-acre): keep and explain, or convert through an approved
   numerical source, never a new number. A production brief (chapter ownership, rule version, who integrates, who
   resolves disputes). Housekeeping: os_review_es.md says 647 locked / 377 open; the term base has 626 / 398 in A–F
   (footer correct) plus 15 unit rows in G; generate summaries from the current decisions.

Release session's addition (from OS's German reading, 2026-11-23): English spans inside the translated text (quotations,
acronym expansions, institution names) must be language-tagged (WCAG 3.1.2); historical customary units (acre, miles,
psi) keep the metric value from `\val` beside them everywhere, including openers.
