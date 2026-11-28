# Style and format rules for the Spanish edition (estilo_es.md)

Version 0.4 (2026-11-24), for the full run from English 2.1. Written in English so that OS can approve it without
reading Spanish; Spanish appears only for Spanish forms. Modeled on the German rule file
(`translations/de/spec/stil_de.md`). Open decisions are marked **[OPEN]** with a recommendation and are collected at the
end; the numbered items "OS n" refer to `translations/es/checks/os_review_es.md`. Vocabulary is in
`spec/termbase_es_book.md`; the fixed words of script-generated figure text are in `spec/strings_glossary_es.md`.

**Change of 2026-11-25** (2.1.1 run; OS left the Spanish questions to Claude, 10:23 entry in `work/v2/v211_items.md`):
R38 softened from a ban to "prefer the alternative" for *asumir*, *aplicar a*, *rango*, *tasa* and *en base a*, as
the policy table of the external review of es 2.1 suggests (ChatGPT, 2026-11-25): the first four move from class (b)
to class (c), and the class (c) note on *en base a* changes from "the DPD advises against it" to "admissible, less
recommended". Evidence, as the review gives it: the current DPD for *asumir* (*dar por sentado*), *aplicar* (§3,
nonpronominal use in the Americas) and *en base a* (*base* §5); Fundéu (which recommends *intervalo*) and Latin
American technical usage for *rango*; ordinary usage for *tasa* (growth, dilution, emission and event rates).
Corrected the same day after the 2.1.1 check (ES-K1 K6), which found the first wording overstated the DPD's role.

**Changes from 0.3** (OS's decisions of 2026-11-24, before the full run):

- Decided by OS: *energía libre de Gibbs* (OS 7, term base); *joule*, *watt*, with *julio* and *vatio* named once at
  the first use (OS 9, R18); *semivida*, with *tiempo de vida media* named once at the first use (OS 13, term base).
- For every other open item (OS 2, 6, 8, 10–12, 14–29) OS said "I trust you": each recommendation (a) is now the rule,
  marked "recommendation adopted (OS: 'I trust you', 2026-11-24)". Affected here: R10, R17, R26, R32, R46, §6a (dir/inv,
  caliente/frío, *ent*), §9 (feature names), R50a (subtitle and part titles, Part V *Mecánica estadística*), R55,
  R59b. The questions for the native reviewer (`os_review_es.md` Part B) stay open; the preferred form is used meanwhile.
- R0: the full run translates English 2.1. R43d: rows for values and ranges in alt texts and long descriptions (read
  aloud), from the pilot (S10-4). R55 and R59d describe what the pilot build does (spanish.ldf, `\en{}`). R63.1: no
  English left in the output (gate checks 6 and 7, `tools/english_left.py`), after the pilot's two English openers.
- From the external reading of the pilot (`checks/review_pilot_gpt.md`, ChatGPT, 2026-11-24; suggestions, used as
  patterns): R43e (calqued verb combinations), R43f (referents of appositions), R43g (precise terms), four rows in
  R43d (*cuántas veces supera*, *cuesta el factor*, integer populations, *onda más larga*), and a note in R43c on
  ambiguous English wording.

**Changes from 0.2** (after the pilot check, `checks/pilot_check.md`, 2026-11-23): new R43d, a table of quantitative
phrasings (factor, ratio, *n* times, by what factor, increase/decrease by, percent, only if, returns, solved for).

**Changes from 0.1** (after the external review, `checks/review_rules_gpt.md`, and OS's decisions of 2026-11-23):

- Decided by OS (2026-11-23): one neutral Latin American-leaning edition (R8, R11, R12); decimal point by default with
  a comma build switch (R13); *nosotros* in running text, *usted* in exercises (R34); the title *Fisicoquímica* (R50a).
- New: R0 (exact source revision); §5a scientific fidelity (R43a–R43c, with the source-error policy); §13a acronyms
  (R59c); §13b English spans (R59d); §13c customary units (R59e); §14 identifiers (R60); §15 grammatical templates (R61);
  §16 index (R62); §18 final acceptance (R63).
- Narrowed or corrected: R10 (counts by institution; Wikipedia titles are leads; the collision clause only for real
  symbol or quantity collisions); R27 (serial comma); R29 (example *energía del punto cero*, as the term base); R38
  (three classes: incorrect, context-dependent, house preference); R40 (reason for *cubeta*); §6a (*T*<sub>low</sub>
  is not a minimum; "locked" replaced); §9 (feature names chosen by function; the "calque" claim dropped; the
  reviewable table is in `os_review_es.md` Part C).

Rules are numbered R0–R63 (R43, R59 in parts) so that checkers can cite them in flags.

- **R0. Source revision.** The full Spanish run (from 2026-11-24, 20:00 ET) translates English version 2.1
  (`book/src` at tag `v2.1`; the last commit that changed `book/src` before the run is `0130b9a0`, 2026-11-24). The
  orchestrator records the tagged commit in `agents/full_run_brief.md` at the start; every translated file records it
  in its first comment line. The pilot (10.4, 14.1, 25.1) translated `v2.0` (commit `5d6c71d5`) and is redone or
  diffed against 2.1 in the run. A later change to the English source reaches the Spanish edition only as a diff
  against the recorded commit, translated and checked like new text.

Evidence tags: "norms §n" = `termwork/research_norms.md`, section n (Opus agent; sources opened unless marked);
"p0-1", "p2", "p3", "p4-5", "phrases" = the four term files and the phrases file; "V" = checked by the decider this
session (es.wikipedia API, OpenStax es pages). "Memory" = not verified, and never the sole basis of a rule.

## 0. What carries over unchanged

- **R1. Numbers never by hand** (CLAUDE.md rule 1). Every number in text, figures, alt texts, long descriptions and
  solutions comes through `\val{…}` from the English compute scripts (about 28,000 `\val` calls in `book/src`). The
  Spanish edition computes nothing, changes no rounding and no significant figure.
- **R2. Symbols** follow `spec/notation.md` (IUPAC Green Book) unchanged: *k*, *E*<sub>a</sub>, *R*, *K*, Δ<sub>r</sub>*H*°,
  the ° sign for the standard state. Word subscripts follow §6 below.
- **R3. Structure** (chapter and section anatomy, box types, numbering, equations, tables, figures, accessibility) follows
  `spec/formatting.md` and `spec/figures_and_accessibility.md`.
- **R4. Voice** follows `spec/voice_textbook.md`, carried over in sense (§5 below): picture before equation, numbers carry
  the claims, "we" for shared reasoning, no rhetorical questions, honest limits, short sentences only to close or turn.
- **R5. No citations in the chapters**, no end-of-chapter source list (style_guide.md §10).
- **R6. No wording, problems or box names from commercial textbooks** (CLAUDE.md rule 4), now including the Spanish
  editions (§10 below).
- **R7. Checkers flag; only editors edit**; no defensive hedges added in translation.

What does **not** carry over: the US spelling and punctuation rules of style_guide.md §7 and §7a (serial comma, US
quotation marks, decimal point and thousands comma, date form). §3–4 below replace them. The project's rule "US English
everywhere" still applies to everything written in English for OS, including this file.

## 1. Variety: one neutral international edition (OS 1, decided)

- **R8. One edition** for Spain, Latin America and US Hispanic students, in neutral international Spanish leaning to
  Latin America (the larger readership). No *vosotros* forms anywhere (norms §1: *vosotros* "carecen de uso en América",
  DPD via search summary; strong). No *vos* (Rioplatense) forms. Decided by OS, 2026-11-23.
- **R9. Pan-Hispanic vocabulary.** Where everyday words split by region, use the word understood everywhere or avoid the
  word: *tomar* (never *coger*, vulgar in much of Latin America), *computadora* only if a computer must be named (prefer
  *programa*, *cálculo numérico*), *teléfono*, *automóvil*, *combustible*. Lexical traps list in norms §1 (memory; a
  native reviewer extends it).
- **R10. Regional split in technical terms** (OS 2, recommendation adopted (OS: 'I trust you', 2026-11-24)): the form of the larger student population, unless
  the evidence clearly favors another; norm against classroom: the classroom form when it clearly prevails, unless the
  norm or Wikipedia calls it wrong, outdated or a confusion, or it would collide with another quantity or symbol the book
  needs (the semivida case: "vida media" is used for both t½ and τ). The collision clause is only for such real
  collisions: ordinary polysemy (*solución*, *celda*, *julio*) is resolved by context and is no reason for an unusual
  word. Evidence is weighed by independent courses or institutions, not by occurrences (one Argentine book dominates
  many "AR" counts). A Wikipedia title or redirect is a lead, not a norm. The term base applies this row by row and
  states the counts.

## 2. Regional variants: named once, and listed in the back matter

- **R11.** Where the term base gives an approved equivalent marked "[once: yes]", it appears once, in parentheses, at the definition
  (`\term`): "el entorno (en España también los alrededores)" is too long; write simply "el entorno (también
  alrededores)". Never again after that, in that chapter or later.
- **R12.** A back-matter table "Variantes regionales" lists every pair (preferred form, equivalent, where it is used,
  section of first use), generated from the term base equivalents marked "[once: yes]" (about 245 pairs in term base
  0.2; in print about three pages). Only approved equivalents go into the text and this table; the term base's
  "Context or distinction" and "Avoid / note" columns never do. It replaces any footnote about regional usage. Decided
  by OS, 2026-11-23.

## 3. Numbers, units, decimal marker, grouping

- **R13. Decimal marker: a build switch, default the point** (OS 3, decided by OS, 2026-11-23). `\val` prints the
  stored English value; the Spanish preamble only regroups thousands (default build) or also swaps point for comma
  (comma build), exactly as the German preamble does. Reasons for the **point** by default: the RAE/ASALE *Ortografía* (2010) recommends the point
  for the whole Spanish-speaking world (via es.wikipedia "Separador decimal" and search summaries; norms §3); Mexico,
  Central America, the Caribbean and US Hispanic students use it; university materials in comma countries often print
  it (4 of 7 counted sources); figures, CSV files and calculators match; the German build had several conversion bugs a
  point build cannot have. Against it: Spain's decree (comma "preferiblemente"), most South American standards,
  es.wikipedia and OpenStax es (V: OpenStax §12.4 "0,200 mol/L") use the comma. Evidence split; principle choice.
- **R14. Digit groups**: from five digits, groups of three separated by a thin no-break space (U+202F in plain text,
  `\,` in TeX): 12 400, 86 400. Four-digit numbers ungrouped (1721), as in English and German. **Never a point or a comma
  between digit groups** (CGPM 2003, RAE, Spain RD 2032/2009, Mexico NOM-008 all agree; norms §3), even though
  OpenStax es prints "1.000". Decimals are not grouped.
- **R15. CSV files** of figure data keep the point in every build (as German decision D2); the HTML data tables show the
  build's marker.
- **R16. Units** as in English (SI, bar, K, L, kJ mol⁻¹), with a space between number and unit; °C preceded by a space
  (25 °C; Spain's decree, opened by the norms agent). The liter symbol stays L. Unit symbols take no plural and no period.
- **R17. Percent with a thin no-break space**: 20 %, 2.8 % (UCM style guide, opened; babel-spanish adds the space; norms
  §4). Unlike the English 20%. OS 19, recommendation adopted (OS: 'I trust you', 2026-11-24).
- **R18. Unit names in words** (alt texts, long descriptions, rare in text): the SI names *joule, watt, hertz,
  kelvin* (plural *joules, watts, kelvins*), as in Mexico's NOM-008 (joule 48, julio 0; opened) and Argentina's SIMELA
  (secondary source). *julio* is named once, in parentheses, at the first use of the word joule in the book, and
  *vatio* at the first use of watt ("en joules (también julios)"; R11), and both go into the back-matter table of
  regional variants; *hercio* is not named. Decided by OS, 2026-11-24 (OS 9). Evidence was split: es.wikipedia writes
  "kilojulios" 39 times against "kilojoules" 4 (V); "julio" also means July. The electronvolt keeps the term-base form
  *electronvoltio* (open for the native reviewer, Part B 20); the pilot's "en joules y en electronvoltios" (S14-4)
  stands until the reviewer answers.
- **R19. Numerals**: one to nine written out in prose when no unit follows ("siete temperaturas"), digits otherwise,
  as in English. A computed number word carries gender: *un/una*, *veintiún/veintiuna* (strings table holds both).
- **R20. Ranges**: en dash without spaces (200–300 K) in tables and parentheses; in prose "entre 200 y 300 K" or
  "de 200 a 300 K".
- **R21. Negative numbers**: true minus sign; scientific notation with ×: 2.1 × 10⁻¹² (comma build: 2,1 × 10⁻¹²).
- **R22. Large numbers in words**: English *billion* (10⁹) is *mil millones*; Spanish *billón* is 10¹² and never
  translates *billion* (norms §10; 3 occurrences in the English book).
- **R23. Dates**: "22 de noviembre de 2026" (months lowercase); short form 22/11/2026. Rare in the book.
- **R24. Section and equation numbers keep the point** (10.4, Ec. 13.23) in every build: they are not decimals.

## 4. Punctuation, quotation marks, capitalization, hyphenation, cross-references

- **R25. Opening ¿ and ¡** always; accents kept on capitals (Í, Á in headings and labels). *solo* and demonstratives
  without accent (Ortografía 2010, memory; any native confirms).
- **R26. Quotation marks**: “…” with ‘…’ inside (Latin American practice, OpenStax es, babel's `mexico` option; norms
  §4); OS 10, recommendation adopted (OS: 'I trust you', 2026-11-24). Not «…», which the RAE prefers for print (via Universidad de
  Piura, opened). Written as Unicode in the source, never as babel shorthands. The period goes after the closing mark: “…”.
- **R27. No serial comma in a simple list**: "la presión, el volumen y la temperatura", not "…, el volumen, y la
  temperatura" (RAE rule, memory; universal in all sources read). A comma before *y*, *o*, *e*, *u* stays where Spanish
  needs it: when the conjunction starts a new clause with another subject, after an inserted phrase that closes before
  it, or when the last element is not part of the series. The rule is not "delete every comma before y".
- **R28. Dashes**: the raya (—) for parenthetical insertions, opened and closed, attached to the inserted words
  (—como aquí—); never the English unspaced single em dash for a pause.
- **R29. Hyphens** join compounds with names and formulas as Spanish does: *ecuación de Clausius-Clapeyron*,
  *distribución de Maxwell-Boltzmann*, *radical OH*, *energía del punto cero* (English "zero-point energy"; the form of the term base). Spanish does not hyphenate ordinary
  compound nouns; prefixes join the word (*preequilibrio*, *antienlazante*, *seudoprimer*/*pseudoprimer* per term base).
- **R30. Hyphenation**: Spanish patterns (`hyph-es`, installed; norms §6); HTML `lang="es"` with `hyphens: auto` in body
  text only, not in headings (as German). Break hints in the source with `\-`, never `"-`.
- **R31. Capitalization in titles and headings: sentence case** (only the first word and proper names; UCM style guide,
  opened). Capitalizing every word is an anglicism. Names of laws and equations are lowercase in the sentence: *la ley de
  Raoult*, *la ecuación de van der Waals*.
- **R32. Cross-references** (OS 18, recommendation adopted (OS: 'I trust you', 2026-11-24)): lowercase in the sentence, word in full: "la figura 4.6", "la tabla 3.1",
  "la sección 2.1", "el ejemplo 10.6", "la deducción 10.2", "el capítulo 3", "la ecuación 13.23"; "ec. 13.23" only inside
  parentheses (as German "Gl." / "Abb."). Box labels themselves are capitalized ("Ejemplo 10.6: …"). Practice items
  P3.4 and challenges R3.2 (§9). Never start a sentence with a bare number.
- **R33. Abbreviations** take a period and keep their accent (*pág.*, *ec.*); no abbreviations of *capítulo*, *sección*,
  *figura* in running text.

## 5. Register and voice; modern usage over literal translation

- **R34. Running text in *nosotros*** ("Tomamos logaritmos en ambos lados…", "vemos que…"): every expository source read
  does this (OpenStax es, Alicante, UNLP; norms §2). **Exercises, Your turn and Try it in *usted* imperative**
  ("Calcule", "Explique", "Compare"), as OpenStax es, UNAM and Colombian problem sets (norms §2 table, 10 sources). Never
  *tú*, *vos* or *vosotros*. No *usted* in running text. Decided by OS, 2026-11-23 (OS 4).
- **R35. Impersonal passive**: English "is calculated" becomes *se calcula*, not *es calculado* (memory; standard).
- **R36. Sentence length**: Spanish runs about 15–25 percent longer than English; aim for a median of 20–22 words, upper
  limit about 40. Split rather than pile up relative clauses; prefer verbs to nominal chains ("calculamos la energía de
  activación", not "la realización del cálculo de la energía de activación").
- **R37. Connectives** of the English voice: "Accordingly" → *por lo tanto*, *en consecuencia* (vary); "Hence" → *así*,
  *por eso*; "Note that" → in exercises "Observe que"; in running text rephrase or use *conviene notar que* sparingly;
  "Not X but rather Y" → *no …, sino …*; "In good agreement with" → *en buena concordancia con*.
- **R38. Anglicisms and false friends, in three classes** (phrases research; RAE/Fundéu pages could not be opened, so
  sources are secondary or memory as marked there). A checker flags class (a) as an error, class (b) only where the
  sense is the wrong one, and class (c) as style, which the editor may leave; a house preference alone is never a
  reason to rewrite a correct sentence.
  - **(a) Incorrect** (the meaning changes, or the form is not Spanish): *actualmente* for "actually" (*en realidad*;
    *actualmente* = "currently"); *eventualmente* for "eventually" (*finalmente*; *eventualmente* = "possibly,
    occasionally"); *billón* for "billion" (R22); *la data* (*los datos*); *plotear, fitear* (*representar, ajustar*).
  - **(b) Context-dependent** (correct in one sense, wrong in another): *remover* has accepted removal senses (RAE)
    and is usual in the Americas, but reads as "to stir" in Spain, so in this one edition *quitar, eliminar, retirar*;
    *evidencia* is accepted for proof but reads as "obviousness" to many readers (*pruebas, indicios*).
  - **(c) House preference** (correct and established; the book prefers another form): *reportar* (RAE accepts it as
    "informar"; more common in the Americas) → *informar, dar, comunicar*; *jugar un papel* (established; the RAE
    prefers *desempeñar*) → *desempeñar un papel*; *chequear/checar* → *comprobar*; *en orden a* → *para*. Also these
    five, four of which 0.4 listed as wrong senses and one (*en base a*) as advised against by the DPD
    (softened 2026-11-25; the external review of es 2.1 cites the current DPD for *asumir*, *aplicar* and *en base
    a*, and Fundéu and Latin American technical usage for *rango*; *tasa* rests on ordinary usage): *suponer* for a working hypothesis is preferred, but *asumir* in the sense
    *dar por sentado* is valid and not by itself an error; *se aplica a* or *es válido para* for a law is preferred,
    but the American nonpronominal *la ley aplica a* is not ungrammatical; *intervalo* for an interval of values is
    preferred (*rango* is also the statistical range and the rank of a matrix), but *rango* for bounded values is
    Latin American technical usage; *velocidad* (*velocidad de reacción*, term base "rate") is the book's term for
    the rate of a reaction, but *tasa* is ordinary Spanish for growth, dilution, emission and event rates, and each
    rate, speed or diffusivity gets the wording of its own quantity, not one compulsory word for every "rate";
    *a partir de, con base en* are preferred, but *en base a* is admissible (the DPD calls it less recommended). A
    checker flags any of these five only as style (class c), never as an error.
- **R39. Current university usage over old textbook vocabulary.** Where a word was usual in older Peninsular textbooks
  and is now rare (*gas perfecto*, *estado normal*, *entalpía libre*, *electrodo normal* for the standard electrode),
  use the current form; in doubt ask the term base and propose new rows there.
- **R40. Objects named by function, not by literal translation.** A gas canister is *recipiente* ("recipiente A"), not
  *bote*, *lata* or *botella*; a sample cuvette is *cubeta* (the laboratory word; Mexico's *celda* is named once); a flask is
  *matraz*; a steel cylinder of gas is *cilindro*. The checker asks for every everyday or laboratory object: would a
  Spanish-speaking lecturer in Mexico, Bogotá or Madrid say exactly this word?
- **R41. Never two formulas, numbers or equation numbers side by side without a word between them** (German lesson L1,
  L2): "a 1234 K, el valor es 4.34 × 10⁻¹²", not "a 1234 K 4.34 × 10⁻¹²".
- **R42. Name operations, not their results**: *tomando logaritmos*, *aplicando la exponencial*; not "el logaritmo de
  ambos lados da".
- **R43. Translate the sense, not the sentence.** Sentence boundaries may move; content, numbers, order of arguments and
  paragraphs stay. Nothing added, nothing dropped.

## 5a. Scientific fidelity: meaning beyond the numbers

R1 protects the numbers; these rules protect what the sentences claim. A fluent Spanish sentence that states a
different condition, direction or relation is a translation error, however good it reads.

- **R43a. What must survive translation unchanged.** A scientific-fidelity checker compares each English sentence with
  its Spanish version for:
  1. **Conditions and qualifiers**: negation; *only if*, *unless*, *provided that*, *if and only if*; *approximately*,
     *about*, *at most*, *at least*; *in the limit*, *for small x*, *at low pressure*; *usually* against *always*.
  2. **Sign and direction**: work done *on* against *by* the system; heat absorbed against released; increase against
     decrease; forward against reverse; *from* A *to* B; the sign convention of ΔG, *w*, *q*, the cell potential.
  3. **Quantitative relations**: *twice*, *half*, *n times*, *proportional to*, *inversely proportional*, *scales
     as*, *of the order of*; which quantity is the numerator and which the denominator; *per mole*, *per molecule*,
     *per mole of reaction*.
  4. **Conditions held fixed**: constant pressure against constant volume, isothermal against adiabatic, closed against
     isolated, at equilibrium against at a given composition.
  5. **Distinctions the book draws**: state against level (and degeneracy), probability against probability density,
     heat against enthalpy (*calor de reacción* only where the English says heat), equilibrium against steady state
     (*estado estacionario* also names a quantum stationary state: context decides), order against molecularity, rate
     against rate constant, half-life against lifetime, amount against concentration, mean against most probable, the
     two senses of *degrees of freedom*. The term base's "Context or distinction" column lists the pairs it knows.
- **R43b. Symbols and words agree.** A subscript, an axis label and the running text name the same thing: if the
  English says *T*<sub>low</sub> is "the lowest temperature at which the heat capacity has been measured", the Spanish
  subscript and words say that, not "the minimum temperature" (§6a).
- **R43c. Errors in the English source** are reported, never fixed only in Spanish. A translator or checker who suspects
  an error in the English (a wrong sign, a mislabeled figure, a claim that contradicts a number) writes a flag
  "source error?" with the English file and line; the editor-in-chief's team decides; if the English changes, both
  editions change from the same fix (R0). Until then the Spanish translates what the English says. Where the English
  wording is only ambiguous (the pilot's "costs a factor", "a sum of the two states", "lowest four populations",
  "energetic collisions"), the Spanish states the meaning the English section supports, in plain words, and the flag
  "source wording?" goes to the English 2.2 candidate list; a proposal that would change what the English says is
  not taken.
- **R43d. Quantitative phrasings.** English quantitative idioms are the commonest calques (pilot check, 2026-11-23).
  Use the forms in the middle column; the right column lists what to avoid and why. Keep the direction word (rises,
  falls) when the English has one, and keep the scope of *solo* on the phrase it restricts (R43a.1).

  | English | Use | Avoid |
  | --- | --- | --- |
  | by a factor of *n* (smaller, larger) | *menor / mayor en un factor de n*; *aumenta / disminuye en un factor de n* | *por un factor de n* (calque) |
  | by what factor …? | *¿en qué factor …?*; *calcule el factor por el que …* | *¿por qué factor …?* (read first as "why") |
  | find by what factor *A* exceeds *B* (a ratio) | *calcule el cociente entre A y B*; *¿cuántas veces es A el valor de B?* | *cuántas veces A supera a B* (reads as the excess A − B, counted in units of B) |
  | a jump of *k*<sub>B</sub>*T* costs a factor *e* | say what changes and how: *por cada k*<sub>B</sub>*T de energía más, la población se divide por e* | *cuesta el factor e* (neither the quantity nor multiply or divide) |
  | populations in whole molecules (integers) | *un número entero de moléculas*; *poblaciones enteras* only beside "número" | *moléculas enteras* ("intact molecules") |
  | a shorter / twice as long wave | *una longitud de onda menor / el doble de la longitud de onda* | *la onda es más corta / el doble de larga* (reads as the extent of the wave, not its wavelength) |
  | *n* times larger, faster, as large | *n veces el valor de …*; *aumenta en un factor de n*; *el doble, el triple* | *n veces más grande / más rápido / más lento* (read as *n* or *n* + 1; term base "times larger") |
  | *n* times too fast | *demasiado deprisa, en un factor de n*; *n veces más deprisa de lo debido* | *n veces demasiado rápido* |
  | falls by the factor *f* (*f* < 1) | *disminuye, multiplicándose por el factor f* | *se multiplica por f* without the direction word |
  | the ratio of *a* to *b*; hold in the ratio | *el cociente entre a y b*; *el cociente de las poblaciones es …* | *razón* beside *cociente* in one section (term base "ratio") |
  | increase / decrease by *x* (an amount) | *aumenta / disminuye en x* | *aumenta por x* |
  | *x* percent; by *x* percent | *x %* (R17); *aumenta un x %*, *en un x %* | *x por ciento* in running text (alt texts may spell it out for speech) |
  | only if | *solo si* | *solo* before the verb when it restricts a later phrase (*La regla solo es una guía para …* → *La regla es una guía solo para …*) |
  | returns (a function, a value) | *da*, *reproduce* | *devuelve* (programming calque) |
  | solved for *x* | *con x despejada*; *despejar x* | *despejada para x* |
  | (alt text, long description) runs from −30.1 at 250 kelvin to −24.0 at 1234 kelvin | *va desde #11, a #12 kelvin, hasta #13, a #14 kelvin*; a comma between the value and its temperature | *vale #11 a #12 kelvin*, *de #11 a #12 kelvin* (read aloud as a range "from #11 to #12") |
  | (alt text) reaches *y* at *x* | *hasta alcanzar #17, a #18 kelvin* | *hasta alcanzar #17 a #18 kelvin* |
  | (alt text) a range of values, from *a* to *b* | *entre #0 y #1 kelvin*; *de #0 a #1 kelvin* only where both numbers are of one quantity (R20) | a range whose two ends are different quantities |

- **R43e. Calqued verb combinations.** A noun and verb that each translate an English word but that no Spanish chemist
  puts together are flagged as B should-fix, with the Spanish collocation. From the pilot reading:

  | Calque | Spanish |
  | --- | --- |
  | *microestados que realizan una configuración* (realize) | *microestados que corresponden a una configuración* |
  | *entra completo en el resultado* (enters in full) | *se traslada íntegro al resultado*; *aparece sin reducir en el resultado* |
  | *está en una suma de los dos estados* (is in a sum) | *está en una superposición de los dos estados* |
  | *un ajuste solo por los siete puntos* (a fit through) | *un ajuste a los siete puntos* (*por* reads as "through" or "because of") |
  | *contiene moléculas en proporción a* (holds) | *su población es proporcional a* |
  | *la mayor parte del resto de la parte III la resuelve* (fronted object) | *casi todo lo que queda de la parte III consiste en resolverla* |
  | *jugar un papel*, *tomar lugar*, *hacer sentido* | *desempeñar un papel*, *tener lugar*, *tener sentido* |

  The checker asks for each verb: would a Spanish lecture say exactly this verb with this noun?
- **R43f. Referents of appositions and pronouns.** An apposition, a relative clause or a pronoun must name the quantity
  the English names, never another one beside it: "la pendiente es −*E*<sub>a</sub>/*R*, una energía" makes the
  slope an energy (write "la pendiente es −*E*<sub>a</sub>/*R*, de modo que da la energía de activación"); "las
  poblaciones se acercan al cociente" confuses the populations with their ratio (write "el cociente de las poblaciones
  se acerca a …"); "seguido en un solo punto, el giro traza un círculo" confuses a point of space with the value of Ψ
  there (write "el valor de Ψ en un punto fijo traza un círculo en el plano complejo"). Same test as the fluency
  pronoun rule: no relative pronoun or clitic that can point to two nouns.
- **R43g. Precise terms over general words.** Use the term the book defines, not a general word that covers it:
  *operador*, not *una magnitud que actúa sobre una función*; *nivel* (with its degeneración) against *estado* exactly
  where the English says level or state; *superposición* for a sum of states; *longitud de onda* for the size of a
  wave; *colisiones con energía suficiente* (or *por encima del umbral*) where the English means collisions above a
  threshold, not *colisiones energéticas*; *las poblaciones de los cuatro niveles más bajos* (lowest in energy),
  not *sus cuatro poblaciones más bajas* (reads as the four smallest populations); *la dependencia de k respecto de la temperatura*, naming the quantity
  that depends.

## 6. Subscripts and symbols: what is translated and what is not

Principle (as in German §4a): **IUPAC subscripts are international and stay; book-specific abbreviations of English
words become Spanish.** A finding specific to Spanish: most IUPAC process subscripts already read as Spanish words
(vap = vaporización, fus = fusión, sub = sublimación, at = atomización, r = reacción, f = formación, c = combustión,
trs = transición, eq = equilibrio, rev = reversible, ex = externo, cat = catalizada, vib = vibración, ads/des =
adsorción/desorción, abs/em = absorción/emisión, ref = referencia, mem = membrana, ind = inducido, calc = calculado,
corr = correlación, obs = observada). So the list of subscripts that need an explanation is much shorter than in German.

- **R44.** Each quantity is named once in Spanish at its first use in a chapter ("la entalpía de vaporización
  $\Delta_\mathrm{vap}H$").
- **R45.** A kept subscript that does **not** read as Spanish is explained once at its first use in the book, in
  parentheses ("$\Delta_\mathrm{mix}G$ (mix, del inglés *mixing*: mezcla)"), and appears in a front-matter table
  "Subíndices del inglés" next to the constants page. Affected: mix (40 occurrences in the English book), rms, IC, ISC,
  JT (name), b and m in *T*<sub>b</sub>, *T*<sub>m</sub>, unf, mp, f (freezing, *K*<sub>f</sub>; 7.3), even (even
  split; 4.1), app (apparent; 11.2), u and l (upper and lower; 22.1), in (incident; 22.4), q (quenching; 23.2), p
  (pump; 23.3), ph (photon; 23.3), w (white matter; 24.3). Counts from `stil_de.md` §4a, which counted the same
  English source. The subscripts from f on were added in the book-wide pass of 2026-11-25 (orchestrator's brief),
  from the explanations the chapters give ("del inglés").

**§6a. Subscript table** (counts in the English book from stil_de.md §4a).

| English | Spanish | Reason | Status |
| --- | --- | --- | --- |
| Δ_vap, Δ_fus, Δ_sub, Δ_r, Δ_f, Δ_c, Δ_trs, Δ_at, Δ‡ | stay | IUPAC; read as Spanish | by principle |
| Δ_mix | stays, explained once | IUPAC; "mix" is not Spanish | by principle |
| E_a | stays | IUPAC | by principle |
| E_a,f, E_a,r; k_f, k_r (forward, reverse; about 150) | *E*<sub>a,dir</sub>, *E*<sub>a,inv</sub>; *k*<sub>dir</sub>, *k*<sub>inv</sub> (directa, inversa), explained once | the obvious one-letter forms *k*<sub>d</sub>/*k*<sub>i</sub> collide: in the notes "kd" is desorption or deactivation and "ki" initiation or inhibition (p2 finding 7); Spanish notes write *k*<sub>1</sub>/*k*<sub>−1</sub> for mechanism steps (63 hits in 12 of 16 files), which stays; "k_f/k_r" occurs in one Argentine book (41). No source uses dir/inv (memory only), so the alternative was to keep f/r and explain them | adopted (OS 16) |
| T_c, p_c, V_c (critical) | stay | IUPAC | by principle |
| i, f (initial, final) | stay | read as *inicial*, *final* | by principle |
| id, m (ideal, molar) | stay | IUPAC | by principle |
| T_b, T_m | stay, explained once | Spanish notes also write T_eb, T_f, but f collides with final and formation | by principle |
| K_a, K_w, K_sp, pK_a | stay; name *K*<sub>ps</sub> (producto de solubilidad, Spanish school form) once | IUPAC, as German D19 | by principle |
| Δ_unf (protein unfolding, 12) | stays, explained once | the word is *desplegamiento* (term base row of 2026-11-25, from the es 2.1 review L01; es 2.1 wrote *despliegue*) | OPEN (native) |
| ΔS_sur, ΔS_tot (112) | ΔS_ent, ΔS_tot | follows "entorno" (OS 12); tot = total | adopted (OS 12) |
| q_hot, q_cold, T_hot, T_cold (229) | the full words *caliente*, *frío* (q<sub>caliente</sub>, T<sub>frío</sub>) | c/f collide with critical (T_c) and final (T_f); OpenStax Física keeps English h/c (V); Spanish physics notes often write T_C/T_F (memory) | adopted (OS 15) |
| T_low (Ch. 4.4: "the lowest temperature at which the heat capacity has been measured"; the Debye law extends below it) | T_baja, explained once ("la temperatura más baja a la que se midió la capacidad calorífica") | 0.1 had T_mín, but T_low is not the minimum of the problem: the Debye extrapolation runs from 0 K up to it (R43b) | OPEN (native) |
| C_cal, C_w | C_cal, C_agua | cal = calorímetro | by principle |
| n_gas, b_acid | n_gas, b_ácido | | by principle |
| w_exp, w_nonexp | w_exp, w_noexp | follows "trabajo distinto del de expansión" | OPEN (native) |
| r_crit, [Br⁻]_crit | stay | read as *crítico* | by principle |
| v_mp, v_mean, v_rms, v_rel | v_mp (más probable), ⟨v⟩, v_rms (explained once), v_rel | mp reads as *más probable*; ⟨v⟩ as German | by principle |
| k_obs | stays | *observada* | by principle |
| k_cat, k_non | k_cat, k_nocat | | by principle |
| A_coll | A_col | colisión | by principle |
| Θ_R, Θ_V | stay | rotación, vibración | by principle |
| q‡_full, q_V,new, q_R,lost | q‡_compl, q_V,nueva, q_R,perd | | by principle |
| T_eff, Z_eff, m_eff | stay | international; Spanish texts also write Z_ef (memory) | by principle |
| x_tp (turning point) | x_r | punto de retorno | OPEN (native) |
| ψ_trial, E_trial | ψ_p, E_p | función de prueba (term base, high) | by principle |
| E_upper, E_lower | E_sup, E_inf | | by principle |
| λ_calc, λ_meas | λ_calc, λ_med | medida | by principle |
| E_corr, E_so | E_corr, E_eo | espín-órbita | by principle |
| y_left, y_right | y_izq, y_der | | by principle |
| [J]_in, [J]_out | [J]_int, [J]_ext | interior, exterior | by principle |
| N_cell, x_cm | N_celda, x_cm | cm = centro de masas | by principle |
| A_red, A_ir | A_rojo, A_IR | | by principle |
| B_loc, ads, des, abs, em, ref, mem, ind, k_F, k_IC, k_ISC | stay (IC, ISC explained once) | | by principle |
| ortho, para | orto, para | Spanish spelling of the prefixes | by principle |

"By principle" (0.1: "locked") means "follows mechanically from the principle"; the principle and the forward/reverse
and hot/cold forms are adopted (OS 15, 16; recommendation adopted (OS: 'I trust you', 2026-11-24)). The macros `\kdir`, `\kinv`, `\Eadir`, `\Eainv`
exist in `macros/common.tex` (BUILD.md). Rows marked OPEN (native) use the form shown until the reviewer answers.

- **R46. Math operator names** (OS 8, recommendation adopted (OS: 'I trust you', 2026-11-24)): *sen* for the sine (every Spanish teaching source opened writes sen:
  OpenStax Física sen ~18 vs sin 0, UNAM, Alicante, es.wikipedia; norms §5), *tan* for the tangent (Latin America,
  OpenStax; Spain writes tg); *cos, ln, log, exp* unchanged; *arcsen*, *arctan*. Implemented by redefining `\sin` in the
  Spanish overlay (382 uses; `\tan` 5, `\arctan` 5), so the English source stays untouched. *lim, max, min*
  unaccented (babel's accented forms break under LuaTeX, norms §6).

## 7. Chemical names and formulas

- **R47.** IUPAC names in the Spanish form used in university teaching: *metano*, *radical hidroxilo*, *monóxido de
  nitrógeno* for NO (*óxido nítrico* once; OS 26), *dióxido de nitrógeno*, *tetraóxido de dinitrógeno* (N₂O₄),
  *pentaóxido de dinitrógeno*, *óxido nitroso* for N₂O (the common name; *monóxido de dinitrógeno* once), *dióxido de
  carbono*, *monóxido de carbono*, *amoníaco*, *cloruro de hidrógeno* (gas) / *ácido clorhídrico* (aqueous), *sulfato de
  cobre(II)*. Term base section F.
- **R48.** Formulas as in English (upright, `\mathrm{CH_4}`); phase labels (g), (l), (s), (aq) stay (IUPAC; Spanish
  texts also use (ac), which is not used here).
- **R49.** Element names in the RAE/IUPAC Spanish form (*cesio*, *aluminio*, *azufre*, *sodio*, *potasio*, *wolframio*
  only if needed). Scientists' names unchanged (Gibbs, van der Waals, Boltzmann); possessives become *de*: "la ley de
  Raoult", "la escala de Pauling".

## 8. Titles are written fresh, not translated

- **R50.** Chapter, section, subsection and box titles are rewritten from what the section does, as short noun phrases
  (two to six words) in sentence case, the way Spanish lecture notes title their topics ("Termoquímica", "Equilibrio
  químico y constante de equilibrio"). Standard names of the field may be titles (CLAUDE.md rule 4). Every Spanish title
  goes to OS (he cannot judge the Spanish; a native reviewer reads the list once). Before approval titles are checked
  against the contents pages of the Spanish Atkins, Levine, Castellan, Engel & Reid and Chang (task for a human with
  access; not done in this draft).
- **R50a. Book title: *Fisicoquímica*** (decided by OS, 2026-11-23); *química física* (Spain's course name) named once
  in the preface. Subtitle *Un libro de texto vivo y adaptable*; part titles *Termodinámica*, *Cinética*, *Mecánica
  cuántica*, *Espectroscopia*, *Mecánica estadística*; Chapter 0 *Fundamentos* (`os_review_es.md` Part C; OS 29, recommendation adopted (OS: 'I trust you', 2026-11-24); the accent of *Espectroscopia* is a native-reviewer question, Part B 20).

## 9. Box and feature names

Fixed names (OS 17, recommendation adopted (OS: 'I trust you', 2026-11-24)), chosen by what each feature does (`spec/formatting.md` §3–5a), not by
avoiding a literal rendering: a literal form is fine when it reads naturally. The reviewable table for OS (English,
Spanish, literal back-translation, change of emphasis) is `os_review_es.md` Part C; where the two differ, Part C is
newer. None matches a commercial or OpenStax es feature name that the norms agent could find, but the commercial books'
feature lists could not be inspected (only publisher pages and catalogs), so "no match" is weak evidence.

| English | Spanish | Note |
| --- | --- | --- |
| Derivation | Deducción | numbered "Deducción 10.2: …"; *derivación* also means differentiation; *Justificación* is Atkins's |
| Worked example | Ejemplo | numbered "Ejemplo 10.6: …" |
| – Method / Answer / Your turn | Método / Resolución / Ahora usted | the Answer step holds the working as well as the result, which *resolución* (the solving) names; "Ahora usted" matches German "Jetzt Sie" and the usted register |
| – Answer: … (in Your turn) | Resultado: … | |
| Quick example | Ejemplo breve | avoids Atkins's *Ilustración breve* |
| Common misconception | Idea errónea frecuente | 0.1 had "Error frecuente" (a slip, not a wrong idea); Spanish didactics says *concepción alternativa*, too technical for a label; openers "Algunos estudiantes piensan que …", "Es tentador pensar que …" (never "Muchos estudiantes") |
| In practice | En la práctica | title "En la práctica: …" |
| A look back | Una mirada al pasado | 0.1 had "Retrospectiva"; see Part C |
| Math note (label "MATH") | Nota de matemáticas, run-in label **Matemáticas** | never "Mate" (a drink in South America) or "Mates" (Spanish slang) |
| Key idea | Idea clave | |
| Why it matters | Por qué importa | 0.1 had "Para qué sirve", which stresses usefulness; the feature says why the chapter is worth learning; see Part C |
| Before you start | Conocimientos previos | the standard term of Spanish course guides (memory) |
| Sections (opener list) | Secciones | |
| Chapter summary | Resumen del capítulo | |
| Practice and challenges | Práctica y retos | labels P (práctica) and R (reto): P10.4, R10.2; *Ejercicios y problemas* would recreate the Atkins pair OS removed |
| (Concept), (Math skill) | (Concepto), (Técnica matemática) | |
| Solutions / Answers (back matter) | Soluciones / Respuestas | |
| Try it (HTML) | Pruébelo | usted register |
| Show answer / Show solution (HTML) | Mostrar respuesta / Mostrar resolución | |
| Long description (and data) | Descripción detallada (y datos) | |
| Figure, Table, Equation | Figura, Tabla, Ecuación (ec.) | "Tabla", not babel's Spain default "Cuadro" |
| Section, Chapter, Part | Sección, Capítulo, Parte | |
| Contents / Index | Contenido / Índice alfabético | *Índice* alone means the contents in Spain and the index in parts of Latin America (memory) **[OPEN, native]** |

## 10. Commercial Spanish texts whose wording must be avoided

Named as evidence of use only, never quoted or paraphrased (norms §9): Atkins & de Paula, *Química física*
(Panamericana, 8.ª ed., 2008; publisher page opened); Engel & Reid, *Química física* (Pearson, 2006); Levine,
*Fisicoquímica* and *Principios de fisicoquímica* (McGraw-Hill); Castellan, *Fisicoquímica*; Chang, *Fisicoquímica*;
Ball, *Fisicoquímica*; Bertrán Rusca et al., *Química física*; Díaz Peña & Roig Muntaner, *Química física* (the last six
from memory). Also avoid the Spanish renderings of Atkins's rubrics (*Justificación*, *Ilustración*, *Autoevaluación*,
*Caja de herramientas del químico*, *Lista de conceptos*; memory), and, to keep the book's names its own, OpenStax es's
feature names (*Compruebe lo aprendido*, *Enlace al aprendizaje*, *Retrato de un químico*; opened; CC BY, so not
forbidden). Problems, numbers and example reactions are never taken from any of them.

## 11. Figures and accessibility

- **R51.** Figures come from the English compute scripts; the Spanish script layer replaces only words and the number
  format (`translations/es/compute/`, mirroring German). No number, curve or axis range changes.
- **R52.** Axis labels in Spanish with quantity calculus as in English: "Temperatura, *T*/K", "Temperatura inversa,
  1000 K/*T*", "Constante de velocidad, ln[*k*/(cm³ molécula⁻¹ s⁻¹)]" (molécula⁻¹ in units, as German D12). Fixed words
  in `strings_glossary_es.md`; every figure string draws on it so that figures match the term base.
- **R53.** Alt texts and long descriptions in Spanish from templates, with the English script's numbers in the build's
  format; alt text at most about 150 characters (Spanish runs longer: shorten the wording, not the content).
- **R54.** Document language: PDF `lang=es` (or `es-419` if OS prefers to mark Latin American Spanish; the BCP 47 tag
  changes screen-reader voices on some systems, untested), HTML `lang="es"`. Every English span is language-tagged
  (R59d).

## 12. Technical settings: babel, siunitx, LaTeXML (to be tested before translation starts)

- **R55. babel** (OS 27, recommendation adopted (OS: 'I trust you', 2026-11-24); what the pilot build does): babel-spanish (`spanish.ldf`
  5.0q) turned out to be installed already, and `\babelprovide[import]` loaded it anyway with its shorthands, so the
  build loads it directly with `es-noshorthands` (which includes `es-nodecimaldot`), `es-nolayout`, `es-tabla` and
  `\unaccentedoperators` (no download; settings in `strings_es.py`). Captions as in §9 (Tabla, Contenido, Índice
  alfabético, Figura). PDF/UA-2 passed in the pilot.
- **R56. siunitx 3.6.7** reads the babel ini at `\begin{document}` and silently switches to a decimal comma for `es`
  (norms §6). The overlay therefore sets the marker explicitly: `\sisetup{output-decimal-marker={.}, group-separator={\,},
  group-minimum-digits=5}` (default build) or `{,}` (comma build).
- **R57. LaTeXML** has no Spanish binding; the HTML wrapper loads no babel (as English and German); Spanish words come
  from an overlay and the post-processor (`postprocess_es.py`, copied from the German one), and `\sen` is defined in the
  binding. Hyphenation in HTML through CSS.
- **R58. Tests first** (one section, before any translation at scale): (1) PDF/UA-2 with veraPDF, including the
  redefined `\sin` and the overridden captions in tagged MathML (does luamml emit "sen" as an `<mi>` operator?); (2)
  LaTeXML build, axe-core 0 violations and 320 px reflow; (3) the decimal switch in both positions, in text, tables,
  figures and long descriptions; (4) `¿ ¡ « » “ ”` and accented capitals in headings, bookmarks and the PDF outline;
  (5) Spanish hyphenation of long words in two-column print; (6) the `%` spacing in tables; (7) the English-span tag
  (R59d) in the PDF structure tree and the HTML. The pilot (sections 10.4, 14.1, 25.1) is planned in
  `translations/es/pilot_plan.md`.

## 13. Spanish in the English original; English in the Spanish edition

- **R59a.** The English book explains a few German words (14.3 "eigen" is German for "own"; 18.3 Aufbau; 18.4 Hund's
  pronunciation; 19.3 g/u from *gerade*/*ungerade*; 13.3 Fraunhofer's German labels). In Spanish these explanations
  stay (the reader does not know German either), translated: "*eigen*, en alemán 'propio'" then fits the Spanish term
  *valor propio* well. Spanish words or places in the English book (if any) are not glossed back; translators flag any
  they find.
- **R59b.** The English term once, in parentheses and italics, at the definition, where students will meet the English
  word in literature, software or instrument menus, or where the Spanish term is not self-explanatory (*rate-determining
  step*, *basis set*, *chemical shift*, *quenching*, *stopped-flow*, *turnover number*), as the German edition does
  (§3b there; about 60 terms; the German list in `translations/de/spec/termbase_de_book.md` section I is the starting
  list). Written in `\en{…}` (R59d). OS 28, recommendation adopted (OS: 'I trust you', 2026-11-24).

## 13a. Acronyms

- **R59c. One shown form per acronym**, fixed in the term base row of the concept (Preferred column), expanded at its
  first use in each chapter, and searchable under both forms in the index (R62). Which form is shown: a Spanish acronym
  where Spanish teaching sources use one (RMN, RPE, CLOA; the English acronym named once as an approved equivalent:
  NMR, EPR, LCAO); the English acronym where it is the international form in Spanish sources and software (DFT, HOMO,
  LUMO, SOMO, STM, CCSD(T)), expanded in Spanish ("HOMO, el orbital molecular ocupado de mayor energía"), with the
  English expansion only where the letters need it ("DFT, del inglés *density functional theory*", tagged as English,
  R59d). Unsettled cases (SCF or CAC, MRI or IRM) are term-base rows open for the native reviewer; until then the term
  base's preferred form is used. Acronyms take no plural *s* in Spanish (los HOMO) and no periods.

## 13b. English spans in the Spanish text

- **R59d. Every English span is language-tagged** (WCAG 2.1 SC 3.1.2, Language of Parts): the English term named once
  (R59b), English acronym expansions (R59c), English quotations, titles of English works, and English institution or
  program names that stay untranslated. The source marks them with one macro, `\en{…}`, which prints
  `\foreignlanguage{american}{…}` in the tagged PDF (a `Lang` attribute en-US in the structure tree; tested in the
  pilot) and `<span lang="en">` in the HTML. Names of people, units and chemical symbols are not tagged. The build and
  accessibility checker lists untagged English words it finds (a check against a Spanish word list, then a look at each
  hit).

## 13c. Customary units and everyday analogies

- **R59e. Historical and customary units stay with their metric value.** Where the English book quotes a customary
  unit (Franklin's "half an acre" in 0.3; miles, pounds per square inch, degrees Fahrenheit), the Spanish keeps the
  quotation and gives the metric value that the English computes through `\val` (for the acre, the area in square
  meters) at every occurrence, including chapter openers and practice items. An everyday analogy may be kept and
  explained, or replaced by one Spanish readers know, but only with numbers from an approved numerical source (the
  English compute script or `registry/data.json`); the translation never introduces a new number (R1).

## 14. Identifiers and visible labels

- **R60. Visible labels are translated; stable identifiers are not.** Translated: everything a reader sees or hears:
  running text, captions, axis labels, legend entries, alt texts, long descriptions, HTML data-table headers, and the
  **header row of the figure-data CSV files**. Reason: that row is display text. It becomes the column heads of the
  HTML data table (`postprocess_html.py` reads the CSV and prints row 1 as the header), the downloaded file is read by
  students, and no script reads the CSV by column name; the German build translates the same row through its strings
  module. The values in the CSV keep the decimal point in every build (R15). Never translated: `\label`/`\ref` targets
  and HTML ids, `\val` keys, file names (CSV, PNG, PDF), Python identifiers, the keys of `registry/data.json`, URLs,
  registry keys, and code in Try it boxes (comments and printed messages inside the code are visible text and are
  translated).

## 15. Grammatical templates

- **R61. Templates for generated text** (alt texts, long descriptions, CSV and figure strings): each placeholder (`#0`,
  `#1`, …) appears exactly once and keeps its identity (the same English number), though the order may change; a
  template never contains a typed digit. A placeholder that stands for a word or a computed noun carries agreement
  beyond *un/una*: the article (*el/la, los/las*), adjectives (*la curva discontinua*, *los puntos rellenos*) and number
  (*1 punto*, *3 puntos*); the strings module supplies the inflected forms. A term-base form may appear inflected in
  the text (plural, contracted *del/al*, an adjective in agreement) without counting as a departure from the term base.

## 16. Index

- **R62. The Spanish index is rebuilt from Spanish headwords**, not translated entry by entry: each `\term` maps to the
  base form of its term-base preferred form (singular, without article; the German build's `tools/index_forms.py` and
  `tools/index_de.py` are the model). Sorting follows Spanish alphabetical order (ñ a letter after n; accents ignored
  for order; *ch* and *ll* not separate letters since the 2010 *Ortografía*); a leading number sorts by its value.
  "Véase" references lead from every approved equivalent named once (R11), from the English terms named once (R59b)
  and from acronyms in the other language (R59c) to the Spanish headword.

## 17. Limits of this draft

- Only the pilot (10.4 with the Chapter 10 opener, 14.1, 25.1) has been translated, checked, fixed and built through
  the gate (2026-11-23); the book build (front and back matter, `-Book`) is untested.
- The decider does not read Spanish as a native and none of the agents is a native chemist. About 290 term-base rows
  rest on memory only (none approved); about 50 rows are marked for a native reviewer; RAE and Fundéu pages refused every
  automated fetch, so all RAE statements come through secondary pages or search summaries.
- The lecture-note corpus is small and uneven: one Argentine book dominates "AR" counts; Chile, Peru and Colombia are
  thin or absent for Parts II–V; Spain is often one university (Valencia).
- Box names and titles have not been checked against the feature lists of the Spanish commercial books.
- An independent Opus verifier re-checked 60 locked rows of term base 0.1 blind (2026-11-22): 0 wrong, 3 acceptable
  alternatives, 2 row defects (`termwork/verify_result.md`). That measures the error rate of the chosen forms, not
  whether each row's evidence supports it; term base 0.2 therefore separates approved from verified.
- IUPAC's Spanish summary of the Green Book (2022) could not be opened by any automated fetch (HTTP 403 on 2026-11-22
  and 2026-11-23, no archived copy), so quantity and unit names were not cross-checked against it.

## 18. Final acceptance of the whole book

- **R63.** The Spanish edition is accepted only when all five hold for every chapter:
  1. **Completeness**: every English file at the source revision (R0) has its Spanish counterpart, and every paragraph,
     equation, figure, table, box, practice item, solution, alt text and long description is present (a script compares
     the structures). No English is left in the output: zero English fallbacks (gate check 6, which fails every build,
     chapters included) and zero unallowed hits of `tools/english_left.py` on the PDF text, the HTML text, `alt`
     attributes and long descriptions (gate check 7; allowlist `checks/english_allow.txt`, each line with a reason).
     The pilot showed why: the openers of Chapters 14 and 25 stayed English and the section gate passed.
  2. **Numerical and mathematical agreement**: every number comes from `\val` (zero typed digits in the Spanish source,
     by script); every equation is the English equation.
  3. **Scientific fidelity**: an independent reviewer per section, not the translator, compares English and Spanish
     under R43a–R43c and signs off.
  4. **Spanish readability of whole passages**: a native Spanish-speaking chemist reads whole sections, not term lists,
     and flags what sounds translated, regional or old-fashioned. A native review of a few hundred terms plus one
     section is terminology screening, not acceptance.
  5. **Rendered output**: print and HTML built; PDF/UA-2 passes; axe-core 0 violations; no horizontal scroll at 320 px;
     links and cross-references resolve; layout checked page by page (the German book needed 16 label fixes).

## Decided by OS (2026-11-23)

| Rule | Decision |
| --- | --- |
| R8, R11, R12 | one neutral international edition, Latin American-leaning; no *vosotros*; the other regional form named once; back-matter table of regional variants (OS 1) |
| R13 | decimal point by default; a comma build by switch (OS 3) |
| R34 | *nosotros* in running text, *usted* in exercises (OS 4) |
| R50a | title *Fisicoquímica* (OS 5) |

## Decided by OS (2026-11-24)

| Rule or row | Decision |
| --- | --- |
| term base "Gibbs energy" | *energía libre de Gibbs*; *energía de Gibbs* named once; compounds drop "de Gibbs" (OS 7) |
| R18 | *joule*, *watt*; *julio* and *vatio* named once at the first use (OS 9) |
| term base "half-life" | *semivida*; *tiempo de vida media* named once at the first use; *tiempo de vida* for τ (OS 13) |

## Recommendations adopted (OS: "I trust you", 2026-11-24)

These were the open decisions of 0.3; each recommendation is now the rule (details and evidence in
`checks/os_review_es.md`). The questions for the native reviewer (Part B there) stay open.

| Rule | Question | Rule now |
| --- | --- | --- |
| R10 | Regional principle | larger population unless the evidence clearly favors another; collisions only for real symbol or quantity clashes (OS 2) |
| R17 | Percent spacing | 20 % with thin space (OS 19) |
| R26 | Quotation marks | “ ” with ‘ ’ inside (OS 10) |
| R32 | Cross-references | lowercase, words in full, "ec." only in parentheses (OS 18) |
| R46 | sen, tan | sen, tan (OS 8) |
| §6a | Forward/reverse, hot/cold subscripts | dir/inv; caliente/frío (OS 15, 16) |
| §9 | Box and feature names | as in `os_review_es.md` Part C (OS 17) |
| R50a | Subtitle and part titles, including Part V | `os_review_es.md` Part C (OS 29) |
| R55 | babel route | ini file, no download; test first (OS 27) |
| R59b | English terms named once | yes, as in German (OS 28) |
