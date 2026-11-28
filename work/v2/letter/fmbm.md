# Letter, front matter, back matter and whole-book items

Items of `work/v2/triage/fm.md`, `bm.md` and `book.md`, in that order, each in ID order (OS comments first). Items
done by the book-level infrastructure engineer are answered from `work/v2/infra_log.md`; items carried out in the
chapters are answered from the chapter changelogs. Placeholders that only the editor-in-chief can fill are named.

## Front matter

**OS [001]** — Change. "[month year]" is gone from the title page, the citation and the preface (twice); each now
prints "November 2026" from one macro in `src/frontmatter_version.tex`, which also sets the version, so the title
page, citation and preface cannot disagree. No other placeholder date is in the book.

**OS [002]** — Change, as decided in D1. The citation names Oliver Steinbock as the author and Claude in the
citation itself: "O. Steinbock, *Physical Chemistry: A living, adaptable textbook*, version 2.0 (November 2026),
written with Claude Opus 5.5 (Anthropic), https://doi.org/…". The title page, About the authors and the preface signature
are unchanged. A `CITATION.cff` with the same author and wording is prepared for the repository.

**OS [003]** — Change, as decided in D2–D5. Version: "Version 2.0, November 2026" from one macro (D2), and the
preface says that version 2 corrects and extends version 1.0 and that the reply letter lists every change. DOI
(D3): the citation prints the version DOI and the copyright page prints both the version DOI ("this version") and
the concept DOI ("all versions"); both are clearly marked placeholders ("[version DOI, to come]"), and no DOI was invented. HTML address (D4): https://osteinbock.github.io/PChemTextbook/
on the copyright page and in Changing this book; the repository and issue links stay as printed, for a repository
that is public at the release. Licenses (D5): the copyright page names the MIT License for scripts and build files
and points to the files `LICENSE` (MIT) and `LICENSE-content.md` (CC BY 4.0 for text, figures, and data
collections, as Changing this book now also says), which are prepared for the repository root; the TeX Gyre fonts now have their GUST Font License and
manifests beside them, with a short `fonts/README.md` that names the license of each font file.

**OS [023]** — Change. The preface sentence now reads exactly "Throughout the text, Math notes show each mathematical
step where it is needed, so that no one has to turn to an appendix in the middle of an explanation."

**OS [024]** — Change. The constants page now reads exactly "The relative uncertainty is the estimated uncertainty
divided by the value of the constant, using values recommended by CODATA." The sentence is written by the page's
generator (`compute/make_constants.py`), so it survives every rebuild.

**PC-001** — Change, with OS [001] and OS [003]. Date, version, web address and code license are filled
consistently from one place. The DOIs are printed as marked placeholders.

**PC-002** — Change. The contents and the PDF outline now list About the authors, Preface, Changing this book,
Physical constants, Data, Solutions, Image credits and Index; Contents has a bookmark; each semester is the parent of
its parts and chapters in the outline; and semester and part titles are tagged as headings one level above the
chapters (H1), as `formatting.md` §1 asks.

**PC-003** — Change. The PDF document title, and the HTML title, are now "Physical Chemistry: A living, adaptable
textbook".

**PC-209** — Change. The registry now records α's relative standard uncertainty as 1.6 × 10⁻¹⁰ (CODATA 2022), and
the regenerated constants page prints it. The generator's rounding check was adjusted so that only α's row changed.

**NEW-fm-1** (D6) — Change. The copyright page's statement now says that Oliver Steinbock reviewed samples of the
work as it was written (instead of "reviewed in part"), and adds: "Version 2 was revised in response to his reading
of the whole of version 1 and to an independent review by ChatGPT (OpenAI); a reply letter in the repository
answers every point." The preface says the same in one sentence. The reviewing model is named as "ChatGPT (OpenAI)";
a more exact model name can replace it.

**NEW-fm-2** (D7) — Change. "The checkers caught most of them" becomes "their checkers caught many of them", and a
new sentence states the measured result: "Oliver Steinbock then read all of version 1, and an independent review by
ChatGPT (OpenAI) found [N] errors and [M] smaller problems in its 630 pages; version 2 answers both reviews." N and M are placeholders until the finished reply letter gives the confirmed counts. The
nitrogen dioxide example stays. "As they do in every first edition" now reads "as they do in every textbook".

**D34** (requested by the Chapter 1 lead) — New sentence in the preface's statement on data: "Values that the book
calls measured include evaluated reference data, such as the fluid properties that the NIST Chemistry WebBook
computes from reference equations fitted to many experiments." The Data opening carries the same sentence. The
chapters fixed locally only the comparisons that were circular.

## Back matter

**OS [148]** — Change in part. The Data opening paragraph is no longer indented, and the "Substances" heading has a
small space above it. The wider gap between cards (6 pt to about 10 pt) is set in the print wrapper's `datacard`
environment, which is left for the book-level step together with a fix of the lost space after every starred
opener (Preface, Changing this book, Data, Solutions, Image credits) in one macro.

**OS [149]** — Change. Table D.5 now has a column "Term symbol of the ground level", taken from the registry's NIST
ASD records and written as Section 18.4 writes term symbols (²P₁/₂). ASD's odd-parity mark is left out, because the
book never writes parity in an atomic term symbol and reserves the degree sign for standard states. It fits the registry
idea: the values were already in the registry with their source.

**OS [150]** — Change in part. The first source now has a small space above it. URLs that are not DOIs may break;
where a DOI or a dataset page exists, the Sources now link it (PC-660, PC-866–PC-868). A scripted check of all links
at the release, with one sentence "All links were checked on …" in the Sources lead, is left for the release step,
because the date must be the date of the check.

**OS [151]** — Change, as decided in D47. The chapters carry two conceptual practice items each, with written
answers (chapter edits). The preface now says "Each chapter closes with conceptual and numerical Practice items and
harder Challenges."

**PC-076** — Change. A page that holds only comparison tables now starts them at the top instead of centering them
vertically, so D.4 no longer floats between two blank areas.

**PC-077** — Change. Table D.5's caption now opens with the finding: "Ionization energy generally rises across a
period and drops at the first atom of the next, but boron falls below beryllium and oxygen below nitrogen, and
aluminum, sulfur, and gallium repeat the pattern in the next periods (Section 18.3). The table lists the first
ionization energies of the atoms from hydrogen to rubidium and of five heavier atoms, in order of atomic number."
The range and the count come from the registry rows, not typed, and the generator stops if one of the named dips
does not hold for the registry values.

**PC-204** — Change. The card title is "C carbon", the graphite rows read S°m(s, graphite) and Vm(s, graphite), and
Table D.1 lists C(s, graphite) beside C(s, diamond). The two diamond entropies (USGS and WebBook) stay, told apart by
their source column.

**PC-205** — Change. The cards print the temperature that each entry's conditions state (298.15 K in 30 of 31 cases)
instead of the 298 K of the registry key, and Table D.2's caption now says that its values are rounded and that the
cards give the registry values.

**PC-206** — Change. The three rows now read "Henry's law solubility, H^cp = c/p (water, 298.15 K)", with "dissolved
CO₂ molecules" on the carbon dioxide row. The conversion to the K_H of Table 7.1 stays in Section 7.2.

**PC-207** — Change. Table D.3's note names the compilation, Bratsch (1989), Table 1, at 298.15 K with a 1 atm
standard state for gases, and Bratsch 1989 is now in the Sources list. The note on the fourth decimal place stays.

**PC-208** — Change. Table D.4 heads the column B̃e, marks the rows that give B̃0, and prints each molecule as the
isotopologue the source measured (H³⁵Cl, H⁸¹Br, ¹²C¹⁶O …). The cards name B̃e and B̃0 apart, and a bond length is
called r_e only where the registry records an equilibrium structure.

**PC-210** — Change. The two 300 K series now have distinct labels: "Isotherm at 300 K: pressure, amount density and
phase" and "Isotherm at 300 K: amount density, molar enthalpy and molar entropy".

**PC-211** — Change. Every credit now names its section and figure through cross-references found in the section
files, so Figures 25.3 and 25.8 carry their numbers, and a figure added or renumbered in version 2 can never leave a
stale number. The credits follow the order of the book.

**PC-225** — Change. In print, each practice and challenge label links to its solution; in the HTML, each item number
links forward to its solution. The backlinks from the solutions stay. The answers-only edition is deferred (D29).

**PC-356** — Change. The glucose and sucrose rows read "Osmotic virial coefficient B (molality basis, fit up to
b = … mol/kg)" and print B with its unit.

**PC-357** — Change. The rows read "Debye–Hückel slope for log₁₀ γ± (molality scale, water, 25 °C)" with its unit
(kg mol⁻¹)^1/2, and "Osmotic Debye–Hückel slope A_φ by temperature (liquid water, …)".

**PC-358** — Change. The rows read "pK_w of liquid water (IAPWS correlation)" and "pK_w correlation parameters"; the
capital "PKw" is gone. In Section 8.3 the Chapter 8 lead changed "The measured pK_w is" to "The IAPWS correlation
gives pK_w = …".

**PC-359** — Change. The row reads "Liquid-water amount density (310.15 K, 1 bar)" and prints the amount density; no
mass density is added, since the registry holds none.

**PC-360** — Change. Water's two rows read "Computed harmonic wavenumbers (unscaled, by method)" and "Measured
fundamental and harmonic wavenumbers (gas)"; the other cards' measured series say "wavenumbers" too.

**PC-361** — Change. The ozone rows read "Absorption cross section at the 253.7 nm mercury line (298 and 220 K)"
and "Primary quantum yield of O(¹D) by wavelength range". Example 23.3's wording stays: the IUPAC value is an
evaluation of measurements.

**PC-362** — Change. The HD row reads "Measured K for H₂ + D₂ ⇌ 2 HD (magnetic-sector and quadrupole series,
25.4 °C)". The measured point and its spread in the Fig. 26.5 CSV belong to the Chapter 26 script.

**PC-521** — Change. The Hill-order sentence is now five short sentences, one rule each, and keeps the words "Hill
order".

**PC-522** — No change. The caption's comparisons are correct, and it already opens with its finding, as
`formatting.md` §8 asks; the proposed version would put a plain description first.

**PC-660** — Change. The McBeath source now gives the citation with its DOI (10.1016/j.chemosphere.2020.126626,
checked), so the link no longer carries a trailing colon. The institutional URL and the quoted abstract sentence
(CC BY-NC-ND) are no longer printed.

**PC-736** — Deferred to the book-level step. Naming each HTML table by its caption (`aria-labelledby`), with distinct
names for the two halves of D.1, is a change in `postprocess_html.py`, which the front- and back-matter edit does not
touch.

**PC-809** — Change. The name-cleaning step now cuts only at a semicolon outside parentheses and drops CAS numbers
and repeated formulas, so the CD₄, DEET and HD titles close their parentheses.

**PC-810** — Deferred to the book-level step. Building the Used-in lists from the values each script actually reads
needs a change to `compute/registry.py`, which every chapter script uses, and a run of all scripts after the last
chapter merge. Until then the lists come from the scripts' text, as v1.

**PC-823** — Change. Every nuclear row names its nuclide: "Nuclear spin, natural abundance and magnetic moment,
¹³C", "Nuclear spin and parity, ³⁵Cl".

**PC-824** — Change, with PC-360. The Balmer and sodium D rows now say what each list holds ("wavelengths in air and
relative intensities" for the Handbook, "observed and Ritz wavelengths in air, transition rates and level energies"
for ASD).

**PC-825** — Change. The lysozyme rows name buffer and pH for each source and mark the Hinz values as interlaboratory
means; the units are unchanged.

**PC-826** — Change. No row prints a raw key any more; for example "Ortho–para conversion rate constant, liquid
(uncatalyzed)". The generator now stops on any row without a curated label.

**PC-827** — Deferred to the book-level step. The HTML names of the card tables and the heading role of the card
titles in print are set in `postprocess_html.py` and `book_print.tex`, and the print change needs its own PDF/UA-2
test.

**PC-828** — Deferred to the book-level step, with PC-827 (`postprocess_html.py`).

**PC-866** — Change. NIST masses, NIST SRD 108, LNHB and IAEA Nuclear Data now link their dataset pages (the NIST
database pages, the LNHB nuclear-data table and the IAEA LiveChart of Nuclides), each opened and checked; the
registry keeps every per-value link.

**PC-867** — Change. The CDMS source links the entry's documentation page, which names the version and references and
links the catalog file.

**PC-868** — Change. "Huber 1979" now expands to the book itself, "Huber and Herzberg, Constants of Diatomic
Molecules (Van Nostrand Reinhold, 1979)" with its DOI, followed by the WebBook route; the citation is printed as
the registry records it.

**NEW-bm-1 to NEW-bm-4** — Change. Card labels come from a curated table that covers every non-scalar entry (159
labels; the build stops on a missing one); three card titles close their parentheses; "NUBASE2020" replaces the cut
tag "NUBASE2020: F. G."; and Table D.3's source reaches the Sources list.

**NEW-bm-5** — Change, with PC-211.

**NEW-bm-6** (D28) — The back matter carries no character tables; `formatting.md` §1 now says they stay in Section
21.2, and the generator's placeholder comment is gone.

**NEW-bm-7** (D29) — Deferred, as decided: print keeps the full solutions, the HTML gains the forward links of
PC-225, and `formatting.md` §10 records the deferral. The preface sentence on full solutions stays true.

**NEW-bm-8** — Change. The two solutions pages that were wider than 320 px are fixed at their source by the Chapter 2
and Chapter 10 leads (an inline chain split at its equals sign in each).

## Whole book

**OS [013]** — Change. The chapter editors applied the serial comma in prose, titles, and box titles of their
chapters (pass 1), with the contents, running heads, and PDF bookmarks following the titles; the generated prose of
the back matter (the Data opening, the D.4 caption and the card labels) has it too. The planning files in
`outline/` still carry some v1 titles, and the second pass by a separate agent that you asked for is part of the
book-wide pass after the chapter merges.

**OS [015]** — Change. The practice and challenge label column is now as wide as the chapter's widest possible label
plus 0.45 em, so labels never touch their text and every item of a chapter lines up.

**OS [016]** — Change, as decided in D22. Every titled box prints label, colon and title ("In practice: …",
"Example 22.1: …") in both editions, with no-break spaces so that neither the label nor the colon ends a line alone.

**OS [017]** — Change, with OS [016].

**OS [028]** — Change. Chapter 1's "fails by a factor of two" now gives the chapter's own number (carbon dioxide at
320 K and 125 bar occupies only 32% of the ideal-gas volume), and the chapter leads checked their "Why it matters"
fields against their chapters (pass 5); the Chapter 7 and 24 changelogs record no change from this pass.

**OS [069]** — Change, as decided in D30. The Greek ν now comes from STIX Two Math in print, in the HTML and in the
TikZ figures; the six matplotlib figures with a ν get the tested fallback in the book-wide pass.

**OS [077]** — Change. Section 13.2 now says that ħ is read "h-bar"; the inline h/2π sites are grouped as h/(2π) in
the book-wide slash-denominator pass.

**OS [103]** — Change, as decided in D23. `style_guide.md` §7 now asks for a comma after an introductory phrase of
four or more words or one that ends in a symbol, number or equation, and the chapter editors applied it (pass 2).

**OS [147]** — Change, as decided in D24. `formatting.md` §7 now limits prose to the significant figures the argument
needs (at most three unless it needs more) and writes room temperature (298 K) where 298.15 K is not meant; the
chapter editors applied it with their scripts (pass 8).

**OS [153]** — As decided in D48: a sampled originality check of 60 prompts, web-searched for their setup. It runs as
a separate step after the chapter edits; its result will be reported as measured.

**PC-031** — Change, with OS [147] (D24). The scripts carry full precision and round once, at printing; the chapter
editors fixed the sites the review lists.

**PC-069** — Change. Gas-only mixtures write x_B in Chapters 7, 8, 10 and 26 (pass 9); the T–x–y passages of
Section 7.4 keep y for the vapor.

**PC-078** — Change. The cover and its back have the page labels "Cover" and "Cover verso", so no page shares a label
or a link destination with the Semester 1 divider.

**PC-205** — Change (see the back matter).

**PC-335** — Change. One macro, `\isotope{A}{X}`, typesets isotopes in text and math with correct MathML in both
editions; the data generator uses it. The 257 chapter sites are converted by script in the book-wide pass after the
chapter merges.

**PC-428** — Change, in the final layout check after the rebuild: a box tail of one line at the top of a column or
page is reworded only where it persists, since every rebuild moves the breaks.

**PC-432** — Change. The link target of a numbered box now sits at its title, so links land on the title line.

**PC-738** — Change. A number in scientific notation can no longer break after ×; short calculations split across
pages are part of the final layout check.

**PC-813** — Change. In the tagged PDF, a script on a closing delimiter now attaches to the whole group through a
filter in the build (D49), with no change to the printed page. Table D.3's half-reactions are now written as the
chapters write them: each species is one upright formula, and the reaction is split only before its arrow, so that
the longest row can wrap on a phone.
The squared magnitudes and arrow-led reactions in the chapter sources are part of the book-wide pass.

**PC-845** — No change. Print and the visible HTML are right; the difference is one invisible operator character.
Rewriting every operator use is out of proportion before a screen-reader test shows a spoken problem.

**PC-878** — No change. Breaking a name at its en dash is ordinary typesetting, and every rebuild moves the breaks;
the HTML edition and the index give exact lookup.
