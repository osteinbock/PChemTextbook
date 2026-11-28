# Spanish edition: language and typesetting norms (research_norms.md)

Research agent: norms (Opus 5.5, high effort), 2026-11-22. Brief: `translations/es/termwork/BRIEF.md`. Model for
the questions: `translations/de/spec/stil_de.md`. About 55 web requests, plus local checks of the installed MiKTeX,
siunitx, babel locale files and LaTeXML bindings.

**How to read the evidence.** "Opened" means I fetched the page or PDF and read it (for PDFs: text extracted with
`pdftotext`, counts made by a script over the text). "Search summary" means only the search tool's summary of top
hits, which is weaker (a count of 0–1 there is weak evidence of absence). "From memory, not verified" is labeled as
such. Several authoritative sites refused automated fetches (rae.es: HTTP 403 on every page; the IUPAC Spanish
summary PDF: 403); where I cite the RAE, the wording comes through a search summary or a secondary page that quotes
it, and I say so.

**Counting caveat for verb forms.** In the problem-set counts, the tú imperative ("calcula", "determina") is spelled
like the third-person indicative ("el valor que determina…"), and the infinitive ("calcular") also appears inside
prose ("para calcular"). The counts are therefore upper bounds for tú and infinitive; the usted forms ("calcule",
"determine") are unambiguous.

---

## 1. Variety: which Spanish

**Findings**

- **Plural "you".** Search summary of the RAE *Diccionario panhispánico de dudas* (DPD), entries *vosotros* and
  *usted* (rae.es/dpd/vosotros, rae.es/dpd/usted; pages not fetchable): forms with *vosotros* "carecen de uso en
  América" and in western Andalusia and the Canary Islands, where *ustedes* is the only plural address, formal and
  informal. So *vosotros* is Peninsular only; *ustedes* is understood everywhere, including Spain (as formal).
- **OpenStax Spanish editions** (produced at Rice University, US; opened: *Química 2ed* §1.4, ch. 12 exercises, §12.3,
  preface; *Física universitaria* vol. 1 ch. 1 problems and §2.2): formal *usted* throughout ("podrá", "Haga clic",
  "Visite"; "Usted mueve el puntero del ratón"), *nosotros* forms in exposition ("Podemos derivar…", "vemos que…"),
  neither *ustedes* nor *vosotros* found. The preface names no target region and no conventions (opened). Lexicon is
  Latin American-leaning ("ratón" is pan-Hispanic; no "ordenador" seen). Decimal comma (§3 below).
- **LibreTexts Español** (opened: *Química Física (Fleming)* ch. 3): section title "La energía de celosía y el ciclo
  Nacido-Haber" ("Born" translated as "nacido") shows it is unedited machine translation. Not a model for anything.
- **"Español neutro"** (search summary of academic papers, e.g. riunet.upv.es, revistas.unc.edu.ar): the term is
  contested; also called "español internacional", "panespañol"; its use in translation is described as largely
  commercial (one translation for all markets). No style manual for it was found.
- **Lexical traps between regions** (from memory, not verified; well known to any native editor): *coger* is vulgar in
  much of Latin America (use *tomar*, *tomar una muestra*); *computadora* (Am.) / *ordenador* (Spain); *jugo/zumo*,
  *refrigerador/nevera/heladera*, *carro/coche*, *papa/patata*, *celular/móvil*, *manejar/conducir*,
  *gasolina/nafta/bencina*. A neutral text avoids these words or picks the pan-Hispanic one (*teléfono*, *automóvil*,
  *combustible*). In Argentina and Uruguay the informal "you" is *vos* ("calculá"), so the tú imperative ("calcula")
  is not neutral either (from memory, not verified).
- **Unit names differ by country** (opened; strong): Spain's Real Decreto 2032/2009 (boe.es, BOE-A-2010-927) uses the
  Spanish-adapted names *julio, vatio, voltio, amperio, hercio* (plus *newton, pascal*); Mexico's NOM-008-SCFI-2002
  (opened PDF from platiica.economia.gob.mx) uses *joule* (48 occurrences), *watt* (26), *ampere* (13), *coulomb* (18),
  *hertz* (5), *volt* (6), and never *vatio, voltio, amperio, hercio, culombio* (0 each). The book mostly writes
  symbols (J, W, Hz), so this matters only where a unit is named in words.

**Regional variants**: Spain: *vosotros* (informal plural), *julio/vatio*, *ordenador*. Latin America: *ustedes*
only, *joule/watt* (Mexico; other countries from memory similar), *computadora*. Rioplatense: *vos*.

**Options**

- A. Neutral (international) Latin American-leaning Spanish: *ustedes* for any plural address (rare in a textbook),
  no *vosotros*, pan-Hispanic vocabulary, regional words avoided; unit names in words as the SI names (*joule*,
  *watt*), with the Spanish forms noted once. This is what OpenStax does.
- B. Peninsular Spanish (Spain) with *vosotros* and *julio/vatio*. Excludes most of the readership.
- C. Two editions (es-ES, es-419). Doubles checking cost for little gain in a book that addresses the reader rarely.

Evidence strength: **strong** that *vosotros* is Peninsular only and that OpenStax chose a neutral, *usted*-based
Spanish; **strong** for the unit-name split (two national standards opened); **weak** (memory) for the lexicon list.

## 2. Register: running text and exercises

**Findings** (counts from problem sets I opened; see the counting caveat above)

| Source (country) | usted imp. | tú imp. (upper bound) | infinitive (upper bound) | Notes |
| --- | --- | --- | --- | --- |
| OpenStax *Química 2ed*, ch. 12 exercises (US, for Latin America) | ~20 openings | 0 | 2 | ~11 questions; "Escriba", "Describa", "Explique" |
| OpenStax *Física universitaria* 1, ch. 1 problems | ~30 | 0 | 0 | "Halle", "Calcule", "Estime"; "Supongamos" |
| UNAM, Facultad de Química, Termodinámica, 1st law set (Mexico) | 16 | 1 | 0 | "Calcule" ×15 |
| UNAM, same course, 2nd/3rd law set (Mexico) | 13 | 1 | 1 | "Calcule" ×11 |
| Universidad de América, Bogotá, Guía 5 Gibbs/Helmholtz (Colombia) | 4 | ≤8 | ≤27 | "Calcule ∆S para la expansión…" |
| UBA, Física Teórica 3, Guía 1 thermodynamics (Argentina, physics) | 9 | ≤2 | ≤7 | "Demuestre", "Encuentre" |
| UNLP, *Termodinámica. Notas de clase* (Argentina, open book) | 1 | ≤24 | ≤51 | "Hallar el cambio en S…"; 60 *nosotros* verb forms ("Calculemos", "Hallemos", "Supongamos" ×6) |
| Universidad de Valladolid, Termodinámica química problems (Spain) | 1 | 0 | ≤21 | "calcular" ×17 |
| Universidad Politécnica de Madrid, Termodinámica, ejercicios adicionales (Spain) | 0 | ≤25 | 0 | "Determina" ×21 |
| Universidad Pablo de Olavide, Hoja 5 (Spain) | 0 | ≤3 | ≤6 | "Ordena por puntos de ebullición…" |

- **Running text**: first-person plural is the norm in every expository source I opened: OpenStax ("Podemos derivar",
  "vemos que"), Universidad de Alicante quantum notes web.ua.es ("Vemos que", "Podemos ver", "podremos comprobar"),
  UNLP notes (60 forms). This matches the English "we" and the German "wir".
- **Pattern**: Mexico, Colombia, the US-produced OpenStax and the Argentine physics guide use *usted*; Spain uses tú
  or the infinitive; the Argentine lecture notes use the infinitive. No source used *vosotros*.
- The infinitive as an instruction ("Calcular el volumen") is accepted in instructions and exercise statements and
  criticized only as an order addressed to people (from memory of the DPD entry *infinitivo*, not verified: rae.es
  refuses fetches).

**Options**

- A. Running text *nosotros*; exercises, Your turn and Try it in *usted* imperative ("Calcule", "Explique", "Compare")
  (like German "Sie"). Neutral across all regions, OpenStax's choice, Mexican and Colombian practice; to Spaniards it
  reads formal but correct.
- B. Exercises in the infinitive ("Calcular…", "Explicar…"): neutral too, common in Spain and Argentina, but cannot
  carry "Your turn" or a running instruction, and mixes poorly with questions.
- C. tú ("Calcula"): Spain's informal norm; reads as Peninsular, and is not the informal form in Argentina/Uruguay.

Evidence strength: **medium–strong** (10 sources counted; the regional split is clear, the sample per country small).

## 3. Decimal marker and digit grouping (the hard one)

**Norms (opened unless marked)**

- **CGPM 2003, Resolution 10** (bipm.org): "the symbol for the decimal marker shall be either the point on the line
  or the comma on the line"; groups of three may be separated, "neither dots nor commas are ever inserted in the
  spaces between groups". ISO 80000-1 follows the same rule (from memory).
- **RAE/ASALE, *Ortografía* 2010** (rae.es, not fetchable; wording via search summary and the es.wikipedia article
  "Separador decimal", which quotes it): "se recomienda el uso del punto como signo separador de los decimales", with
  the aim of unification; the earlier DPD (2005) recommended the comma. Both remain correct. Thousands: only a small
  space ("solo se admite hoy el uso de un pequeño espacio en blanco").
- **Spanish Astronomical Society, terminology commission** (sea-astronomia.es, Sept. 2015, opened): until 2010 the
  Academies recommended the comma, now the point; the commission leaves the choice free ("dar libertad a cada uno"),
  but insists on a space (or half space) for thousands; four-digit numbers may omit the space.
- **FundéuRAE** (via swissinfo.ch, opened): "Los miles se separan con espacio, no con punto ni coma"; in four-digit
  numbers "es frecuente y válido omitir el espacio".
- **Spain, Real Decreto 2032/2009** (boe.es, opened): decimal separator "Preferiblemente se utilizará la coma", point
  allowed; groups of three "separadas por un espacio", never by points or commas.
- **Mexico, NOM-008-SCFI-2002, Table 21** (opened): "El signo decimal debe ser una coma sobre la línea (,) o un punto
  sobre la línea (.)" [modification of 24 Sept. 2009]; groups separated "por un pequeño espacio, nunca con una coma,
  un punto". (Superseded by NOM-008-SE-2021 in 2024, per search summary; not checked.)

**Country usage** (es.wikipedia "Separador decimal", opened; one secondary source, so medium):

| Decimal point | Decimal comma |
| --- | --- |
| Mexico, Guatemala, Honduras, El Salvador, Nicaragua, Panama, Dominican Republic, Puerto Rico (and the US) | Spain, Argentina, Chile, Colombia, Venezuela, Ecuador, Peru (official; point "popular"), Bolivia (point for money), Uruguay, Paraguay, Costa Rica, Cuba |

Mexico alone has roughly a quarter of all native Spanish speakers (from memory, not verified); the comma countries
together have more students.

**What teaching materials actually print** (opened, counted)

| Source | Marker | Example |
| --- | --- | --- |
| OpenStax *Química 2ed* and *Física universitaria* (US for Latin America) | comma; thousands with a **point** (also four digits) | "11,3 g/cm3", "0,775"; "1.000 m", "25.000", "298.000 kilogramos" |
| es.wikipedia "Cantidad de sustancia" | comma | "6,02214179(30)", "58,44 g" |
| UNAM Facultad de Química problem sets (Mexico) | point | "4.184 J", "25.35" |
| UNAM statistical-thermodynamics notes (Mexico) | point, one comma | "12.604", "0,1" |
| Universidad de América, Bogotá (Colombia, official comma) | point | "2.00 moles", "15.0 L", "1.00 bar" |
| UNLP notes (Argentina, official comma) | point (few data) | "2.5 kJ" |
| Universidad de Valladolid (Spain) | comma (106 tokens) | "-241,8 KJ/mol" |
| UPM Madrid (Spain) | comma | "129,6" |
| Universidad Pablo de Olavide, Seville (Spain) | point | "10.3 g", "285.8" |
| Universidad de Alicante quantum notes (Spain) | point | "0.7071" |

So the norm and the lecture hall differ, as in the German round: comma countries' university materials often print
the point (4 of the 7 university sources above), and the official national norms of Spain and Mexico now allow both.
No source supports a point or comma as the thousands separator in science; OpenStax's "1.000" contradicts the SI,
the RAE and both national standards.

**Technical note.** The `\val` mechanism makes the marker a build switch (the German preamble already swaps point for
comma). A point edition is byte-identical to the English numbers and avoids the conversion bugs the German checkers
found (figure numbers given decimal commas, plus-signed values).

**Options**

- A. **Decimal comma** (Spain, South America, Cuba, Costa Rica; es.wikipedia; OpenStax es; Spain's decree
  "preferiblemente"). Thin-space groups from five digits (12 400), as in German.
- B. **Decimal point** (RAE/ASALE 2010 recommendation for the whole Spanish-speaking world; Mexico, Central America,
  Caribbean, US Hispanic students who learn on US calculators; widespread in university materials even in comma
  countries). Thin-space groups from five digits. Identical to the English figures and CSVs.
- C. Both, as two builds (es-419 with point, es-ES with comma). Low technical cost, but two PDFs and HTML trees to
  check and host.

In every option: never a point or comma between digit groups; four-digit numbers ungrouped (1721), as in English
and German; section numbers keep the point (10.4).

Evidence strength: **strong** for the norms (CGPM, two national standards opened, RAE via two secondary sources);
**medium** for country usage (one Wikipedia table) and for teaching practice (10 sources, small per country).

## 4. Quotation marks, capitals, units, dates, abbreviations, serial comma

- **Quotation marks.** RAE *Ortografía* 2010 (via Universidad de Piura's *Castellano Actual*, udep.edu.pe, opened):
  in printed texts "en primera instancia las comillas angulares", then English double, then single. Practice in Latin
  America is mostly “ ” : OpenStax es uses “ ” (no « » found; opened); babel-spanish's own `mexico` option replaces
  « » by “ ” (spanish.pdf §8.1, opened); the babel ini for Spanish lists `delimiters.quotes = «»“”‘’` and the Mexican
  ini adds `delimiters.quotes.A = “”‘’` (local MiKTeX files, opened). Periods go after the closing mark ("…«¿Días
  singulares?».", udep). Options: « » with “ ” inside (RAE, Spain) or “ ” with ‘ ’ inside (Latin American practice,
  OpenStax). Write them as Unicode in the source (as for German). Evidence: **strong** for the RAE preference,
  **medium** for Latin American practice.
- **Capitals in titles and headings.** Sentence case: only the first word and proper names ("solo empieza con
  mayúscula la primera palabra", Ediciones Complutense style guide, ucm.es, opened; same rule in a search summary of
  El Universo/Fundéu). Capitalizing every word is an anglicism (babel-spanish calls its `es-uppernames` option "un
  anglicismo", opened). Accents are kept on capitals (from memory; RAE rule, not verified). **Strong.**
- **References in running text**: the RAE's base rule is lowercase unless a rule prescribes a capital (DPD
  *mayúsculas*, search summary); the UCM guide's example is "tabla 7, pág. 3" (opened); OpenStax physics writes "las
  ecuaciones 2.17 y 2.18" (opened) but OpenStax chemistry writes "La Tabla 12.1", "el Ejemplo 12.4" (opened; a calque
  of English). So: "la figura 4.6", "la ecuación 13.23", "la sección 2.1", "el ejemplo 10.6", "el capítulo 3",
  lowercase in the sentence; box labels themselves capitalized ("Ejemplo 10.6: …"). **Medium.**
- **Abbreviations.** The UCM guide: no abbreviations of words like "capítulo" or "páginas" in running text (opened);
  abbreviations always take a period and keep their accent ("pág."). "fig." and "ec." are the usual forms for figura
  and ecuación (from memory, not verified). Options: write "ecuación 13.23" in full (like "figura"), or "ec. 13.23"
  (lowercase, like German "Gl."). Spanish physics texts often write "ec. (13.23)" with parentheses (from memory).
  **Weak–medium.**
- **Units and symbols.** Spain's decree (opened): always a space between number and unit, except °, ′, ″ for angles;
  °C "debe ir precedido de un espacio" (25 °C); the unit name of °C is "grado Celsius"; unit names are common nouns in
  lowercase and may take a plural. UCM guide: "35 °C". Mexico NOM-008: unit symbols are never pluralized. Percent:
  UCM guide requires a thin space ("espacio fino") before % (opened); babel-spanish's `\%` adds `\,` automatically
  (opened). So 20 % in Spanish, unlike English 20%. Typographic trap found in the sources: Spanish materials often type
  the ordinal indicator º (U+00BA) instead of the degree sign ° (UPO 3 of 3, UPM 10 of 10 occurrences); checkers must
  flag it. **Strong.**
- **Dates.** "22 de noviembre de 2026" (babel ini `date.long = [d] de [MMMM] de [y]`, opened; UCM "20 de marzo";
  months lowercase); short form 22/11/2026. Rare in the book. **Strong.**
- **Serial comma.** Spanish puts no comma before *y*/*o* in a series (RAE rule, from memory, not verified); a comma
  before *y* is used only when the last element is not part of the series. **Medium** (universal in my reading).
- **Dashes.** Spanish uses the raya (—) for parenthetical insertions, opened and closed, attached to the inserted text
  (—como aquí—), not the English spaced or unspaced em dash (from memory; babel-spanish shows the pattern "~---o…---"
  in its hyphenation section, opened). Ranges: en dash or "de 200 a 300 K". **Medium.**

## 5. Math typography

- **sen vs sin.** Every Spanish teaching source with trigonometry that I opened writes *sen*: OpenStax *Física
  universitaria* §2.2 (sen ~18, sin 0; "la función seno (sen)"), UNAM statistical-thermodynamics notes (sen 9;
  "ψ(x) = c1 sen kx + c2 cos kx"), Universidad de Alicante quantum notes ("sen nπx/a"), es.wikipedia "Función
  trigonométrica" (sen ~35, sin 1, only in a table listing "sen, sin"). Search summary: Spanish secondary-school
  materials (Andalusia, Basque Country) use sen and tg; a UOC module says tg and tan are used interchangeably.
  ISO 80000-2 specifies sin (from memory). babel-spanish adds `\sen`, `\tg`, `\arcsen`, `\arctg` but does **not**
  redefine `\sin` or `\tan` (spanish.dtx, opened).
- **tg vs tan.** Spain and es.wikipedia: tg (~15 vs 1); OpenStax (Latin America): tan and tan⁻¹ (opened). Split.
- **ln, log, exp, cos**: unchanged in all sources (cos in all; ln/log from memory).
- **lím, máx, mín**: babel-spanish by default accents `\lim`, `\max`, `\min`, `\inf` (lím, máx, mín, ínf) and spaces
  "arc sen" (opened). Spanish tradition (from memory). The book's max/min are mostly upright subscripts
  (`v_\mathrm{max}`), which no package touches.
- **Decimal marker in math** follows §3. In a comma edition the comma needs `{,}` (or `\mathord{,}`) so that TeX does
  not add punctuation space, as the German preamble does; babel-spanish's alternative (a "." in math followed by a
  digit printed as a comma) is discussed in §6.

**Options**: (a) *sen* and *tan* (teaching practice in both regions for sine; Latin America for tangent); (b) *sen*
and *tg* (Spain); (c) *sin* and *tan* as in the English book and ISO (identical formulas; reads as an anglicism to
every Spanish student). Evidence strength: **strong** for sen; **medium** for the tan/tg split.

## 6. LaTeX: babel, siunitx, hyphenation, LuaLaTeX tagging, LaTeXML

**Checked locally**

- **babel-spanish is not installed** in the per-user MiKTeX (no `spanish.ldf`); installing it is a download that needs
  OS's approval (as `dehyph-exptl` did for German). The **Spanish hyphenation patterns are installed and registered**
  (`hyph-es.tex`; `spanish loadhyph-es.tex` in language.dat; `spanish` in language.dat.lua).
- **babel's ini locales are installed**: `babel-es.ini` (decimal ",", group ".", `minimumGroupingDigits = 2`,
  captions `figure = Figura`, `table = Cuadro`, `contents = Índice`, `index = Índice alfabético`, hyphen mins 2/2) and
  `babel-es-MX.ini` (decimal ".", group ",", `minimumGroupingDigits = 1`). With babel's `provide=*` or
  `\babelprovide[import,main]{spanish}` the ini file is used instead of an .ldf, which brings captions, date and
  hyphenation but no shorthands and no math changes (babel behavior from memory, not tested here).
- **siunitx 3.6.7 (2026-11-06)**: the `locale` key is deprecated and offers only BR, DE, FR, IT, PL, SI, UK, US, ZA
  (no ES). New in this version: for documents with a target date from 2026-09-12, siunitx reads the babel ini file of
  the current language at `\begin{document}` and switches its output decimal marker to a comma if the ini says
  `decimal = ,` (code at siunitx.sty lines 4626–4675). So `es` (Spain ini) silently gives a comma and `es-MX` a point.
  **Pitfall**: the edition's decimal marker would depend on the language tag; set `output-decimal-marker` explicitly in
  the Spanish overlay, as the German overlay does (`\sisetup{output-decimal-marker={,},group-separator={\,},
  group-minimum-digits=5}` or `{.}`).
- **LaTeXML 0.8.8** has babel bindings only for french, frenchb, german, ngerman (and the generic babel files); none for
  spanish. The English HTML build does not load babel at all (only `opchem-print.sty` loads `[american]{babel}`), and
  the German HTML edition replaces the words in an overlay (`opchem-html-de.tex`) and a post-processor. The Spanish
  edition should do the same; any babel-spanish shorthand or math redefinition would print differently, or not at all,
  in the HTML.

**babel-spanish 5.0q** (CTAN page and `spanish.pdf`, `spanish.dtx` opened; maintainer Javier Bezos, 2021-05-27).
What it does when Spanish is the main language, and what that means for this book:

| Feature | Effect | Risk for this book | Option to turn it off |
| --- | --- | --- | --- |
| `.` in math followed by a digit | prints a comma (decimal comma) | duplicates and may fight the `\val` mechanism; untested with luamml MathML tagging | `es-nodecimaldot` (implied by `mexico`) |
| `<<` `>>` active | « » quoting | "potential incompatibilities … enormes" (doc): ifthen comparisons, `\ifnum`; TikZ arrows `->`, `<-` are a known casualty (from memory) | `es-noquoting` |
| `"` and `~` active | hyphenation and accent shorthands | LaTeXML would not understand them; TikZ/pgf use `"` and `~` rarely | `es-noshorthands` |
| section numbers | "1.2." with a final dot, first paragraph indented | changes the look against the English edition | `es-nosectiondot`, `es-noindentfirst` |
| `\roman` | small caps (lowercase roman numerals are "una falta ortográfica"); MakeIndex cannot read the resulting page numbers | front matter page numbers and index | `es-lcroman` or `es-ucroman`, `es-preindex` |
| `\tablename` | "Cuadro" (Spain); "Tabla" with `es-tabla` or `mexico` | OpenStax and Latin America say Tabla | `es-tabla` |
| `\lim`, `\max`, `\min`, `\inf`, `\bmod` | accented lím, máx, mín, ínf, mód | the accent uses `\dotlessi`, which per the doc "no funciona con luatex ni xetex" | `\unaccentedoperators`, or `es-minimal` |
| `\sen`, `\tg`, `\arcsen`, `\arctg` | added; `\sin`, `\tan` unchanged | none, but a Spanish macro is needed in the source either way | |
| `\%` | adds a thin space before % | consistent with the Spanish norm (§4); check in tables | `\spanishplainpercent` |
| `mexico` option | = `es-nodecimaldot`, `es-tabla`, `es-noquoting`, quotes “ ” ‘ ’ | closest to what the book needs | |
| hyperref | `\pdfstringdefDisableCommands{\let\.\es@save@dot}` with a "TODO. Not quite correct" note | bookmarks; tagging is not mentioned anywhere in the code | |

**Options**

- A. `\babelprovide[import,main]{spanish}` (ini only; no download, no shorthands, no math changes), with the captions
  overridden in the overlay (Tabla, not Cuadro) and `\sen` defined in the book's own macros. Needs a one-page test
  build (PDF/UA-2 and LaTeXML), not done here.
- B. Install babel-spanish and load `[spanish,mexico,es-nosectiondot,es-noindentfirst,es-lcroman]` plus
  `\unaccentedoperators`; equivalent to A in effect, more moving parts.
- C. Full babel-spanish defaults: not recommended (decimal dot, active `<` `>`, accented operators broken in LuaTeX,
  section dots).

Write « » “ ” ¿ ¡ — as Unicode in the source, never as shorthands. PDF language: `lang=es` (or `es-419`, the BCP 47
tag for Latin American Spanish, or `es-ES`); HTML `lang="es"`. Evidence strength: **strong** (documentation and
installed code read directly); the two test builds are still to do.

## 7. The field's name and the title

| Where | Name of the course or department | Evidence |
| --- | --- | --- |
| Spain | Química Física (I, II…) at Granada, Oviedo, Valencia, Complutense Madrid, Valladolid, La Rioja, Zaragoza (7 of 7) | search summary listing their guías docentes |
| Mexico | Fisicoquímica: UNAM Facultad de Química "Departamento de Fisicoquímica" (opened, on its problem sets); FES Cuautitlán Fisicoquímica I–V, FES Zaragoza, Iztacala, ENES Morelia; Universidad Veracruzana; UACH | search summary + opened PDFs |
| Chile | Fisicoquímica I and II (Universidad de Chile); Fisicoquímica (PUC Chile, engineering) | search summary |
| Argentina | both: Fisicoquímica I, II (UNLP); Química Física II (UBA, 2009 program), Química Física (UNCuyo 2023, UNLPam, UNC area name) | search summary |
| Colombia, Guatemala, Costa Rica | Fisicoquímica II (UTP Pereira), Fisicoquímica I (USAC Guatemala) | search summary |
| es.wikipedia | article title "Fisicoquímica": "La fisicoquímica, también llamada química física, …" | opened |
| LibreTexts Español | "Química Física" (machine translation) | opened |
| Commercial titles | *Fisicoquímica*: Levine, Castellan, Chang, Ball (from memory); *Química física*: Atkins & de Paula (Panamericana, 2008, opened), Engel & Reid (Pearson Madrid, 2006; catalog, search summary) | |

**Options**: "Fisicoquímica" (Latin America, the larger readership; es.wikipedia's title) or "Química física" (Spain);
either with the other named once in the preface ("la fisicoquímica, también llamada química física"). One word,
no hyphen (the old "físico-química" is not used in any current source I saw). Evidence strength: **medium–strong**
(clear regional split; Spain and Mexico well covered, other countries thin).

## 8. The IUPAC Green Book in Spanish

- **Official Spanish material that exists and is free**: *Un resumen conciso de magnitudes, unidades y símbolos en
  química física* (Aug. 2022, PDF 481 KB), linked from IUPAC's Green Book page (iupac.org/what-we-do/books/greenbook,
  opened). The PDF itself returned HTTP 403 to automated fetches, so I could not read its terms. Search summary: based
  on the Green Book 3rd edition, prepared by Jürgen Stohner and Martin Quack. It is the 4-page concise summary, not the
  book.
- **Full Spanish translation**: *Magnitudes, unidades y símbolos en química física*, Spanish translation of the 2nd
  English edition (1992), by Andrés Pérez Masiá, José M. Guil, Josefa E. Herrero and Anselmo Ruiz Paniego, Editorial
  Centro de Estudios Ramón Areces, Madrid, 1999 (one search summary, probably from IUPAC's *Chemistry International*
  "new books" page, whose fetch was refused; a second search did not confirm it). Commercial, out of date (2nd
  edition), not freely available. **Weak–medium.**
- **Catalan translation** (IEC, Barcelona, 2008, J. M. Costa) exists (several search hits); a recent Portuguese one
  exists for Brazil. No Spanish translation of the 3rd edition (2007) was found (weak: absence in search summaries).
- **Spanish names for the main quantities** (es.wikipedia, opened; the term collectors check them in depth):
  *cantidad de sustancia* (the article warns against "número de moles"/"número de mol"); *fracción de cantidad*
  appears (IUPAC's "amount fraction") but the article does not use *fracción molar*, which is the term students hear
  (from memory; the term collectors should count it); *energía de Gibbs* is the article title, which also names
  *función de Gibbs*, *energía libre de Gibbs* and *entalpía libre*; *estado estándar* (not *estado normal*, which
  older Peninsular texts used; from memory).

**Options**: take the IUPAC names as the norm (energía de Gibbs, cantidad de sustancia, estado estándar), check them
against teaching usage as the German round did (where "freie Enthalpie" and "Molenbruch" won). A human with a
browser should download the IUPAC Spanish summary PDF (free, 481 KB) for the term base. Evidence strength: **medium**.

## 9. Commercial Spanish physical chemistry textbooks, and box names

**Books to avoid copying** (names may be cited as evidence of a term's use, never quoted)

- Atkins & de Paula, *Química física*, 8.ª ed., Editorial Médica Panamericana, Buenos Aires/Madrid, 2008, 1096 pp.,
  ISBN 9789500694988 (publisher page opened). Its only feature named there: sections "Impacto en…" (biology,
  medicine, materials, environment). The Spanish renderings of the Atkins rubrics (*Justificación*, *Ilustración*,
  *Autoevaluación*, *Caja de herramientas del químico*, *Lista de conceptos*) are from memory, not verified; they are
  excluded anyway because they translate names CLAUDE.md rule 4 already bans.
- Engel & Reid, *Química física*, Pearson Educación, Madrid, 2006 (trans. A. Requena; catalog via search summary).
- Levine, *Fisicoquímica* (McGraw-Hill, 5th Spanish ed.) and *Principios de fisicoquímica*; Castellan, *Fisicoquímica*
  (Addison-Wesley Iberoamericana); Chang, *Fisicoquímica*; Ball, *Fisicoquímica* (Thomson); Spanish originals:
  Bertrán Rusca et al., *Química física* (Ariel); Díaz Peña & Roig Muntaner, *Química física* (Alhambra). All from
  memory, not verified.
- Open but recognizable: OpenStax es feature names (opened): *Objetivos de aprendizaje*, *Compruebe lo aprendido*,
  *Enlace al aprendizaje*, *La química en la vida cotidiana*, *Cómo se interconectan las ciencias*, *Retrato de un
  químico*, *Nota*. CC BY, so not forbidden, but avoid them to keep our names our own.

**Proposed Spanish names for this book's features** (none of them matches a commercial or OpenStax name I could find;
I could not inspect the commercial books' feature lists, so "no match" is weak evidence)

| English | Proposal | Alternative | Reason |
| --- | --- | --- | --- |
| Key idea | **Idea clave** | Lo esencial | plain, common in teaching; one sentence under the heading |
| Why it matters | **Para qué sirve** | Por qué importa | mirrors German "Wozu das gut ist"; "Por qué importa" is a calque |
| Before you start | **Conocimientos previos** | Antes de empezar | the standard Spanish course-guide term (guías docentes use "conocimientos previos", from memory) |
| Sections (opener list) | Secciones | | |
| Derivation | **Deducción** | Demostración | *derivación* in Spanish math also means differentiation; *Justificación* is Atkins's |
| Worked example | **Ejemplo** | | generic word, as OpenStax and every book |
| – Method / Answer | **Método** / **Solución** | Planteamiento / Resolución | |
| – Your turn | **Ahora usted** (with usted register) | Inténtelo usted; Ahora tú (if tú) | short, like "Jetzt Sie" |
| – Answer: … (in Your turn) | **Resultado:** … | Respuesta: | German used "Ergebnis"; OpenStax uses "Respuesta:" |
| Quick example | **Ejemplo breve** | Ejemplo rápido | avoids *Ilustración breve* (Atkins) |
| Math note, label "MATH" | **Nota de matemáticas**, label **MATEMÁTICAS** | label "MAT." | never "Mate" (the drink in South America) or "Mates" (Spanish slang) |
| In practice | **En la práctica** | Aplicación | natural Spanish; title "En la práctica: …" |
| Common misconception | **Error frecuente** | Idea errónea frecuente | Spanish didactics says *concepción alternativa* or *preconcepción*, too technical for a label |
| A look back | **Retrospectiva** | Un poco de historia | one noun, like "Rückblick"; avoids OpenStax's "Retrato de un químico" |
| Practice and challenges | **Práctica y retos**, labels **P** and **R** | Ejercicios y retos (E/R) | *Ejercicios y problemas* would recreate the Atkins pair OS removed; P stays as in English; *reto* is pan-Hispanic (*desafío* also fine) |
| (Concept), (Math skill) | (Concepto), (Técnica matemática) | | |
| Chapter summary | **Resumen del capítulo** | | |
| Solutions / Answers | Soluciones / Respuestas | | |
| Try it (HTML) | **Pruébelo** | Experimente | usted register |
| Long description (and data) | **Descripción detallada (y datos)** | Descripción extensa | |
| Figure, Table, Equation | Figura, **Tabla** (not babel's "Cuadro"), Ecuación (ec.) | | §4, §6 |
| Section, Chapter, Part | Sección, Capítulo, Parte | Apartado | |

Evidence strength: **weak–medium** (names are proposals; the check against commercial books could only use publisher
pages and catalogs).

## 10. What a native editor expects that an English or German model gets wrong

- **Billion.** English *billion* (10⁹) is *mil millones*; Spanish *billón* is 10¹² (from memory; certain). Any
  "billion" in the English text must not become "billón".
- **Rate.** OpenStax chemistry writes "tasa media, tasa inicial y tasa instantánea" (opened), a calque; Spanish
  chemistry says *velocidad de reacción*, *velocidad inicial*, *constante de velocidad* (from memory; for the term
  collectors).
- **asumir ≠ suponer.** "Using *asumir* as a synonym of *suponer* is incorrect" (Castellano Actual, udep.edu.pe, via
  search summary); English "assume" → *suponer*, *considerar*.
- **remover is acceptable** for *quitar* according to the DPD (search summary of rae.es/dpd/remover), contrary to the
  common claim; still, *eliminar*, *quitar*, *retirar* read better.
- **en orden a** for "in order to" and **en base a**: criticized calques (from memory, not verified); use *para*,
  *a fin de*, *con base en*/*a partir de*.
- **Passive voice.** English "is calculated" → *se calcula* (reflexive passive), not *es calculado* (from memory).
- **Other calques** (from memory): *evidencia* for "proof" (→ *prueba*), *rango* for an interval of values (→
  *intervalo*), *jugar un papel* (→ *desempeñar un papel*), *el mismo* as a pronoun, *eventualmente* for "finally".
- **Plot, fit.** "plot" → *gráfica* (Am.) / *gráfico*, *representación*; "to plot" → *graficar* (Am.) /
  *representar* (Spain); "fit" → *ajuste* (from memory; for the phrases agent).
- **Gender and plurals**: *el mol* / *los moles*; *el pH*; *el bar*; *el kelvin*; *la caloría*; *el orbital*; *el
  radical*; *la entalpía*, *la entropía* (from memory). Unit symbols never take a plural or a period (NOM-008, opened);
  unit names are lowercase common nouns (Spain's decree, opened).
- **Unit names in words** differ (Spain *julio, vatio*; Mexico *joule, watt*; §1).
- **° not º**: the degree sign, not the ordinal indicator (§4).
- **Accents on capitals** and opening ¿ ¡ (from memory; certain); *solo* and demonstratives without accent
  (Ortografía 2010, from memory).
- **Thousands**: never "1.000" or "1,000" in the book (§3), even though OpenStax prints "1.000".
- **Names of scientists**: Spanish keeps the original names (Gibbs, Boltzmann, van der Waals), with *ecuación de van
  der Waals*, *ley de Raoult* (lowercase *ley*, *ecuación*), not "la Ecuación de…" (from memory; RAE lowercase rule).
- **Things the German round found that apply here too**: never two formulas or numbers side by side without a word
  between them; name operations, not their results (*tomando logaritmos*, not *el logaritmo de ambos lados da*);
  words as values carry grammar and gender (*cuatro veces*, but *una*/*un* agrees with the noun: a computed "one"
  needs both forms in the strings table).

Evidence strength: **mixed**: strong for the items marked opened; the rest is native-speaker knowledge from memory and
should be confirmed by the phrases agent or a native checker.

---

## Decisions for OS (with recommendations)

| No. | Decision | Recommendation |
| --- | --- | --- |
| E1 | Variety | Neutral, Latin American-leaning Spanish (OpenStax's choice): no *vosotros*, pan-Hispanic vocabulary; one edition |
| E2 | Register | Running text *nosotros*; exercises, "Your turn" and "Try it" in *usted* imperative ("Calcule"); never *tú*, *vos* or *vosotros* |
| E3 | Decimal marker | Recommend **the decimal point** (RAE/ASALE 2010 recommendation for all Spanish; Mexico, Central America and US Hispanic students; common in university materials even in comma countries; identical to the English numbers), with thin-space groups from five digits; keep the comma as a build switch for a later Spain/South America edition. If OS prefers to follow national standards and es.wikipedia, the comma is equally defensible: this is a principle choice, the evidence is split |
| E4 | Quotation marks | “ ” with ‘ ’ inside (Latin American practice, OpenStax, babel's `mexico`); « » only if E3 goes to a Spain edition |
| E5 | Cross-references | Lowercase in the sentence ("la figura 4.6", "la sección 2.1"); "ecuación 13.23" in full or "ec. 13.23"; recommend "ec." only in parentheses, as German "Abb." |
| E6 | sen / tan | *sen* (all sources) and *tan* (Latin America); a `\sen` macro in the Spanish build; ln, log, cos unchanged; lim, max, min unaccented |
| E7 | Unit names in words | SI names *joule*, *watt*, *hertz*, *ampere* (Latin America, NOM-008), Spanish forms (*julio*, *vatio*) mentioned once; symbols everywhere else |
| E8 | Percent | 20 % with thin space (Spanish norm, UCM guide, babel default), unlike English |
| E9 | Title and field name | "Fisicoquímica" (Latin America, es.wikipedia), with "química física" named once in the preface |
| E10 | babel setup | `\babelprovide[import,main]{spanish}` (ini only, no download, no shorthands), captions overridden (Tabla), siunitx decimal marker set explicitly; one-page PDF/UA-2 and LaTeXML test before translation starts |
| E11 | Box names | as proposed in §9: Idea clave, Para qué sirve, Conocimientos previos, Deducción, Ejemplo (Método / Solución / Ahora usted / Resultado), Ejemplo breve, Nota de matemáticas (MATEMÁTICAS), En la práctica, Error frecuente, Retrospectiva, Práctica y retos (P/R), Resumen del capítulo, Descripción detallada |
| E12 | Green Book | Use IUPAC Spanish names as the reference, but let counted teaching usage decide, as for German; get the free IUPAC Spanish concise summary PDF by hand (automated fetch refused) |
