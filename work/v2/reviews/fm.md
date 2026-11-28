# Reviews of v1: Front matter

Items assigned here: 9 (OS comments first, then GPT in ID order). Reviewer wording is verbatim.

### OS [001] — n/a

Locator: Front matter / Preface (and elsewhere?)

[001] Front matter / Preface (and elsewhere?): Replace "[month year]" with "November 2026". Check for other occurrences throughout the book.

### OS [002] — n/a

Locator: Front matter / Suggested citation

[002] [removed]

### OS [003] — n/a

Locator: Front matter / Publication details (discussion required)

[003] [removed]

### OS [023] — n/a

Locator: Preface / Math notes

[023] Preface / Math notes: Replace "Throughout the text, Math notes explain each mathematical step where it is needed, so that no one has to turn to an appendix in the middle of an argument." with exactly "Throughout the text, Math notes show each mathematical step where it is needed, so that no one has to turn to an appendix in the middle of an explanation."

### OS [024] — n/a

Locator: Physical constants page / second sentence under title

[024] Physical constants page / second sentence under title: Replace the sentence "The relative uncertainty is the CODATA relative standard uncertainty." with exactly "The relative uncertainty is the estimated uncertainty divided by the value of the constant, using values recommended by CODATA."

### PC-001 (should-fix) — n/a

Locator: Title page and suggested citation (source anchor book/src/frontmatter_title.tex and book/src/frontmatter_copyright.tex)

**Section** Front matter  
**Category** publication readiness

> Version 1.0, [month year]

**Evidence**

The title page still shows a date placeholder on PDF p. 3 (printed i). The copyright page on PDF p. 4 (ii) repeats [month year] and contains [Zenodo DOI] and [book’s own web address]. The preface and instructor notes repeat some of these fields. Readers cannot cite or locate the version using the supplied text. Sources: book/src/frontmatter_title.tex, frontmatter_copyright.tex, frontmatter_preface.tex, and frontmatter_instructors.tex. The same colophon on PDF p. 4 still prints “[the MIT License]” for the scripts and build files. The matching tree contains a vendored axe-core license, with the book’s own code-license notice still needing confirmation. See F01.

**Proposed correction**

Set the version date consistently to November 2026. Insert the publication DOI and HTML URL when available and verify the final links. For any destination still pending at publication, give a plain publication-status sentence and remove the placeholder link. Use the same release values in the title, citation, preface, and instructor notes. Confirm the intended code license and link the final notice and license file from the colophon.

### PC-002 (should-fix) — n/a

Locator: Contents and PDF outline (source anchor book/book_print.tex and the printed Contents)

**Section** Contents  
**Category** navigation

> 27 Transition-state theory

**Evidence**

The contents ends at §27.2 on PDF p. 11 (printed ix). Neither its links nor the embedded outline lead to any destinations after the chapters. The Data (PDF p. 517, printed 505), Solutions (p. 543, 531), Image credits (p. 622, 610), and Index (p. 623, 611) all exist. Students who consult answers or data must find these long sections by scrolling or search. The back matter is assembled in book/src/book_body.tex.

A21 (Embedded PDF outline and `book/opchem-print.sty:228–245`) records the additional location or check. A21 inspected all 136 bookmarks and the matching PDF structure dump. The outline contains Semester 1 (PDF p. 13), Semester 2 (p. 253), and all five Part dividers as seven level-one siblings. Semester 2 therefore has no child outline entries even though its divider page lists Parts III, IV, and V. Semester 1 has only Foundations directly below it. The two divider titles appear as tagged paragraphs, and the five Part title lines lack heading roles. All 28 Chapter summary and 28 Practice and challenges headings correctly appear as H2. The book source writes semester dividers as part entries and uses the same outline level for each real Part.

**Proposed correction**

Add linked top-level contents and PDF bookmark entries for Data, Solutions, Image credits, and Index at their own headings. Verify each named entry goes to the first page of the corresponding section in the rebuilt release.

A21 follow-up. Make each semester the parent of its corresponding Parts in the PDF outline and add semantic heading treatment to the seven divisional titles. Place Foundations directly below Semester 1. Keep it out of Part I. Check that outline destinations and the logical heading tree reflect the same grouping after the rebuild. Coordinate this with the existing back-matter bookmark fix.

### PC-003 (suggestion) — n/a

Locator: PDF document title metadata (source anchor book/book_print.tex document metadata)

**Section** Front matter  
**Category** accessibility

> A living, adaptable textbook

**Evidence**

The rendered title page at PDF p. 3 (printed i) identifies the complete book. Poppler reports the external PDF title as Physical Chemistry (Part I) for this 630-page edition covering both semesters and Parts 0–V. The stale value is set in book/book_print.tex at its hypersetup call. PDF viewers that display the document title can misidentify the release as a partial book.

**Proposed correction**

Set pdftitle to Physical Chemistry: A living, adaptable textbook in the full-book build. Confirm the rebuilt file's document title matches the title page.

### PC-209 (suggestion) — n/a

Locator: Fine-structure constant, relative standard uncertainty (source anchor book/src/frontmatter_constants.tex)

**Section** Physical constants  
**Category** numeric provenance

> 1.5 × 10⁻¹⁰

**Evidence**

PDF p. 12 (printed x) says “The relative uncertainty is the CODATA relative standard uncertainty.” The extensive 2022 CODATA listing and its recommended-values paper §XII discussion and Table XXXII give 1.6×10⁻¹⁰ for α. The paper gives the underlying 1.558×10⁻¹⁰. The registry constants.alpha uncertainty string gives 1.5×10⁻¹⁰, consistent with recomputing from CODATA’s already-rounded absolute uncertainty of 0.000 000 001 1 × 10⁻³. The released α value itself agrees with CODATA.

**Proposed correction**

Enter 1.6×10⁻¹⁰ as the published relative uncertainty for constants.alpha and regenerate the constants table. Retain the absolute uncertainty and α value as published.

