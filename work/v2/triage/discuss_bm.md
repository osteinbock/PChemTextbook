# Discuss items: back matter

Recommendation first in each list. Every item can be answered in one line.

### OS [151] — Practice and challenges, all chapters: conceptual questions

Should version 2 add a few conceptual questions per chapter, questions answered in words rather than numbers? Today
every item is computed by a script (`style_guide.md` §12), and the preface describes only Practice items and
Challenges (`frontmatter_preface.tex:43–45`). The Common misconception boxes (101) and the Your turn prompts (102)
already test understanding inside the sections, but nothing at the chapter end asks for an explanation alone.

1. **Two conceptual practice items per chapter (56 in all)** (recommended). Place them first in each chapter's
   practice list under the section they belong to, with the existing label style and "(Concept)" only where it
   helps, as "(Math skill)" is used now. Each answer is a short paragraph of at most about 60 words, written and
   checked like a misconception box. Amend `style_guide.md` §12 to say that conceptual items carry a written answer
   instead of a computed one, and add three words to the preface sentence. Avoid the commercial feature name
   "Discussion questions" (CLAUDE.md rule 4). Estimated cost: prompts about 1.5 pages and answers about 2.5 pages in
   the print back matter while full solutions stay in print. That is about +4 pages, or about +2 with an
   answers-only print edition (NEW-bm-7).
2. **Three or four per chapter.** Better coverage, about +7 pages, which would take most of the ten-page allowance.
3. **None.** The misconception boxes and Your turn prompts carry the conceptual checks. Simplest, but the chapter
   end stays purely numerical.

### NEW-bm-6 — `formatting.md` §1: character tables among the back-matter comparison tables

The spec lists "character tables" among the comparison tables of the data collections. v1 has none (placeholder
comment, `make_data.py:960`). The C2v and C3v tables appear in Section 21.2 (Tables 21.2 and 21.3). Should the
back matter get them?

1. **Remove the promise from `formatting.md` §1 and keep the character tables in Chapter 21** (recommended). It is
   no new scope and no new pages. The groups the book uses are taught where they are used.
2. Add one page of character tables for the groups the chapters use (C2v, C3v and any others in Part IV),
   generated from registry entries, which are needed first. About +1 page, plus the registry work.

### NEW-bm-7 — `formatting.md` §10: answers-only print edition and companion PDF of full solutions

OS decided on 2026-11-15 that the print back matter carries answers only and the full worked solutions go to a
free companion PDF and to collapsible "Show answer/Show solution" lines in the HTML. v1 kept the interim rule
("until every solution has its `\answer`, the print build keeps the full solutions"). It prints 79 pages of
solutions, and only 8 of 101 solution files mark an `\answer`. The HTML disclosures were never built (PC-225 found
no forward link either). What should version 2 do?

1. **Keep the full solutions in print for v2, and in the HTML add the forward links of PC-225** (recommended). No
   new build path, no risk to the 922 problem–solution pairs, and the preface stays true. Then record in
   `formatting.md` §10 that the answers-only edition is deferred. The book stays near its present length, so the
   ten-page warning is easier to judge.
2. **Implement the answers-only print edition now.** Mark `\answer{…}` at the end of all 922 solutions (the last
   line of most solutions is already the answer, so a script plus one checking agent), add the build setting for the
   companion PDF, and build the HTML disclosures. The print book drops about 55–65 pages. The preface sentence and
   the copyright page's list of editions change. It is the spec's design, but a large structural change that no
   review asked for.
3. Build the HTML disclosures only (option 1 plus "Show answer/Show solution" in the HTML). This is the spec's web
   design without touching print; it needs the `\answer` marks of option 2.
