# Version 2: the plan (for the editor-in-chief's approval)

Draft 2026-11-21, by the version 2 orchestrator. Nothing in `book/` has been edited yet.

## 1. What the triage found

Every one of the 1,057 review items (896 GPT findings, 161 OS comments) has a verdict, checked against the v1 source
by eleven triage agents (Opus 5.5, high effort; `work/v2/triage/chNN.md`, totals in `work/v2/triage/summary.md`).

| Source | Change | No change | Discuss | Same as another item | Total |
| --- | --- | --- | --- | --- | --- |
| OS comments | 123 | 3 | 32 | 3 | 161 |
| GPT errors | 18 | 1 | 1 | 1 | 21 |
| GPT should-fix | 357 | 63 | 8 | 5 | 433 |
| GPT suggestions | 265 | 160 | 5 | 12 | 442 |
| **All** | **763** | **227** | **46** | **21** | **1,057** |

Sizes of the 763 changes: 701 small (a word to a sentence), 90 medium (a paragraph, an equation, a solution), 16
large (a new figure, subsection or derivation, or a rewritten example). Of GPT's 21 errors, 18 are confirmed and
become changes (for example the doubled ortho weight in 25.4, the molar Δ‡E₀ over k_BT in 27.2, wrong solutions in
C8.9, P8.6 and C10.14). The triage also found about 27 problems no reviewer raised (marked NEW in the chapter notes),
most of them the same kind of slip as a reviewed one. The largest is book-wide: 39 of the 101 Common misconception
boxes, all in Chapters 1–10, still open with "Many students", which the style guide has forbidden since November 13.

The 46 discuss items (plus six NEW items and one scope question) are merged into **52 decisions, D1–D52**, in
`work/v2/discuss.md`, each with a recommendation first: publication details and citation 7, Lagrange multipliers 1,
figures, images and licenses 12, house style and rule files 9, notation 2, science and content 16, process 1, other 4.
A one-line answer per decision is enough ("D8 ok", "D47 no"); "all recommendations" is a valid answer.

## 2. Page change

The 763 changes add about **+2 pages** (mostly zero-page wording fixes; no chapter's changes add more than about half a
page). The 52 decisions in `discuss.md` add **+7.2 pages if
every recommendation is taken**, of which +4.0 is one item: two conceptual questions per chapter (D47, OS [151]);
the Lagrange-multiplier box (D8) is +0.7 and six new photos about +0.3 each. **Projection: about +9 pages with all
recommendations (639), about +5 without D47.** That is close to the +10 warning line, so D47 is the decision that
decides it. The estimate is soft: column and page breaks move with every rebuild, and v1 showed whole-book shifts of a
few pages from layout alone.

## 3. The sprint, step by step

0. **Regression inventory of v1** (one agent, scripted): every equation label and its LaTeX, every `\val` key and
   value, worked examples, practice–solution pairs with their answers, figure files with alt text and long
   descriptions, cross-references, registry citations. Stored in `work/v2/regression/v1/`.
1. **Book-level infrastructure** (one book-level engineer, in a sandbox, before the chapter editors): the macro and
   style-file changes that chapters then use: the `\isotope` macro (decided 2026-11-15, never built), practice-label
   width, box-title separator, scientific notation kept whole, contents and PDF outline entries for front and back
   matter, cover page labels, data-card label table and sources, the per-element 320 px check script. It reports the
   source edits chapters must make.
2. **Sample edit: Section 2.1** (OS [034]–[040], PC-137, PC-138, one NEW item), through the whole loop below, with
   the reply-letter entries. OS reads it before the chapter waves start.
3. **Chapter waves.** Wave 1: Chapters 0–13 (14 chapters in parallel); wave 2: Chapters 14–27 plus front and back
   matter, started while wave 1 is in its checks. Per chapter:
   - **Chapter editor** (Opus, high): applies the change verdicts and the book-wide passes that fall in the chapter,
     minimally and nothing else; reruns the compute scripts; builds a short book; writes every change with its item
     ID to `work/v2/changelog/chNN.md`; for each item a draft reply-letter line.
   - **Four checkers on the diff against v1** (Opus, high; flag format as in v1): *science* (re-derives every changed
     result), *numbers* (reruns the scripts, compares every value with the v1 inventory, checks the solutions),
     *style and pedagogy* (voice, US English, the rule files; for the large changes also section anatomy and length),
     *build and accessibility* (PDF/UA-2 with veraPDF on the short book; axe on the changed HTML pages; each display
     measured at 320 px in headless Chrome, the check axe misses; alt text, long descriptions and CSV for every
     changed figure; contrast).
   - **Fix editor** resolves the flags minimally (accept / reject / defer to OS), reruns the checks.
   - **Regression comparison** (scripted): every v1 inventory entry is present in v2 or listed as an intended change
     with its item ID.
4. **Cross-chapter readers** (three, by semester half: Ch. 0–9, 10–20, 21–27): the ripples that cross chapters (25.4
   quotes a 2.3 sentence; the lysozyme molar mass from 7 reaches 25.3; x_B for y_B in 7, 8, 10, 26; Key ideas that
   feed chapter summaries), the misconception openers, consistency of the book-wide passes. One editor applies their
   flags.
5. **Reply letter** (`work/v2/reply_letter.md`): one entry per item, built by script from the triage verdicts and the
   changelogs, then read through by one agent for accuracy against the diff. Plus "changes not requested", each with
   its reason.
6. **Full builds** (print and HTML; not in the estimates), the final layout check (box tails, split calculations,
   320 px), and the final axe and veraPDF audits.

Rules for every agent: CLAUDE.md and the five rule files read in full; no unexplained change; no hedges added in
reply to vague worries; numbers only through `\val`; commits after each step; `v1.0` never touched.

## 4. Rule files that may change (OS decides; listed in `discuss.md`)

Candidates from the triage: `formatting.md` (box-title separator; practice-label spacing; slash denominators in
inline math; commas in four-digit numbers), `style_guide.md` (serial comma in titles; comma after introductory
phrases; precision of numbers in prose), `notation.md` (bracket notation for number density; ν against v). Each
approved change goes to `spec/CHANGELOG.md` with date and reason.

## 5. Time and weekly usage (excluding the PDF and HTML rebuilds)

Calibration from tonight: the extraction and all eleven triage agents together used **4%** of the weekly quota
(about 110 USD API-equivalent, so 1% ≈ 25 USD), in 24 minutes of clock time.

| Step | Agents | Clock | Weekly usage |
| --- | --- | --- | --- |
| 0 Regression inventory | 1 | 0.5 h | 0.5% |
| 1 Book-level infrastructure | 1 | 1.5 h | 1.5% |
| 2 Sample edit 2.1 | 1 editor, 4 checkers, 1 fix | 1 h | 1% |
| 3 Chapter waves (28 chapters + front/back matter) | about 180 | 7–9 h | 45–60% |
| 4 Cross-chapter readers and editor | 4 | 1.5 h | 3% |
| 5 Reply letter | 1–2 | 1.5 h | 2% |
| Orchestrator | — | — | 3–5% |
| **Total** | | **13–15 h of clock**, about two days with OS's reading | **55–75%** |

The chapter waves dominate. In v1 a chapter editor took a median 84 minutes (up to 190) and the per-section checkers
6–12 minutes each; v2 editors apply about 27 changes per chapter, and the checkers read the diff rather than whole
sections. V1's projections ran 4 points low, so the upper end is the safer number. I will read usage after every wave
and warn at 90% of whatever cap OS sets.

A leaner variant (science and numbers checkers only for chapters with small changes only; style and build checks once
per wave) would cost about 40–50%.
