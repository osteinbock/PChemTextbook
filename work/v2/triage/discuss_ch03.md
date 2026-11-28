# Chapter 3: items for the editor-in-chief

### PC-043 — 3.2 Example 3.2 and Chapter 3 opener ("1,000 metric tons")

How should four-digit numbers print in prose: ungrouped (1000) or with a comma (1,000)? `formatting.md` §7 says only
"commas for thousands (12,400)", `os_queue.md` item 4 has waited for this since 2026-11-12, and the book now has both
(about 29 places with a four-digit comma, many more without, and equations always ungrouped).

1. **Ungroup 1000–9999 everywhere, comma from 10,000 (recommended).** It matches the equations and tables (siunitx), the
   interim rule most of the book followed, and the GPT review; one line in `formatting.md` §7 and about 29 small edits.
2. Comma in every number from 1,000. Common in US prose, but it then disagrees with every four-digit number in an
   equation or table unless siunitx grouping changes too.

### PC-864 — worked-example step labels (Example 3.3, Example 21.1, all 102 examples)

Should "Method", "Answer" and "Your turn" become real subheadings, so that screen-reader users can jump from the problem
to Your turn?

1. **Yes, in the HTML edition only, through the `\step` binding (h4 under the example's h3) (recommended).** One macro,
   no change to any chapter file; check with axe at 320 px. In print the labels stay run-in, because adding tagged
   headings inside breakable boxes risks the PDF/UA-2 pass for little gain.
2. Yes, in both editions (h4 in HTML, a tagged heading level in print), with a veraPDF rerun of the whole book.
3. No change: the labels are bold run-in text that already reads in order; WCAG does not require headings here.
