# Spanish edition: research brief (2026-11-22)

Shared brief for the research agents of a planned Spanish translation of the open physical chemistry textbook
(English version 2.0, `book/src/`, tag v2.0). Read this file first; your own prompt says which part is yours.

## Situation

- The book is an open (CC BY), accessible (WCAG 2.1 AA, PDF/UA-2) undergraduate physical chemistry textbook in LaTeX,
  written by supervised Claude agents. A German edition was just made the same way; its files are the model for yours:
  `translations/de/spec/stil_de.md` (rule file), `translations/de/spec/termbase_de_book.md` (term base),
  `translations/de/checks/os_review.md` (questions for the editor), `translations/de/termwork/` (research inputs and
  results), and the German story in `translations/process_diary_translations.md` (entries from 09:02 to 11:52).
- The editor-in-chief, Oliver Steinbock (OS), does **not** speak Spanish. He must be able to trust the result without
  reading Spanish. So: every claim carries its evidence (a URL you actually opened, a count, a quotation of at most 15
  words); write "from memory, not verified" where that is all you have; never present memory as a fetched source. The
  German round found Wikipedia titles "from memory" that were wrong.
- Write in English (OS reads it); Spanish only for the Spanish terms and short quotations.
- Read-only everywhere except your own output file under `translations/es/termwork/`. Do not touch `book/`,
  `translations/de/`, or anything else. Do not commit.

## Lessons from the German round (apply them)

1. Where the norm (IUPAC, national standards, Wikipedia titles) and what students actually hear in university courses
   differ, record both with counts. The German drafts followed IUPAC and were wrong about teaching practice
   ("freie Enthalpie" over "Gibbs-Energie", "Molenbruch" over "Stoffmengenanteil"). The decider applies a principle;
   you supply the evidence.
2. Prefer current university usage over old textbook vocabulary ("Edukt" was old-fashioned).
3. Name objects by function, not by literal translation ("Behälter", not "Flasche", for a gas canister).
4. Free sources only: Wikipedia (es), university lecture notes and course pages, open textbooks, public standards
   summaries, RAE/ASALE and Fundéu pages, IUPAC pages. Do not copy wording from commercial textbooks (Spanish editions of
   Atkins, Levine, Castellan, Engel & Reid, McQuarrie, Chang, Ball); a commercial book may be *named* as evidence of a
   term's use, not quoted.
5. The web search tool returns summaries of top hits: a count of 0–1 is weak evidence of absence. Say so.

## Spanish-specific: record regional variation

Spanish-language physical chemistry is taught in Spain and in about 19 countries of Latin America (largest student
numbers: Mexico, Colombia, Argentina, Spain, Peru, Chile), and to Hispanic students in the US. Wherever a term or norm
differs between Spain and Latin America (or between Latin American countries), record each form with its region and
evidence. Do not decide; the decider does.
