# Discuss items: Chapter 24

### PC-377 (with PC-707) — 24.3 line width 1/πT₂, and inline slash fractions book-wide

Inline fractions such as 1/πT₂, γB₀/2π and E_a/RT are ambiguous in print, and LaTeXML's MathML reads every one of
them as (a/b)·c, so the HTML edition (the accessible one) encodes wrong expressions, and screen readers announce
them that way. Shall formatting.md §6 gain the rule "in inline math, a denominator of more than one symbol is
grouped, 1/(πT₂), γB₀/(2π), E_a/(RT)", applied book-wide in v2 by a scripted pass that a checker reviews? This also
answers the open OS queue item 13.

- **Yes, group in the source everywhere (recommended).** One rule fixes print ambiguity and the MathML together, and
  follows ISO 80000-2. About 56 instances of "/2π" book-wide, and "/RT" in 46 files; a script finds them and a checker keeps intentional
  products such as (27/8)T_c outside.
- **Group only the located instances (A31, A35, A55, PC-377 lists).** Less work, but every unlisted instance stays
  wrong in the HTML.
- **Leave the source; rewrite the grouping in post-processing of the HTML.** Print unchanged, but a MathML rewrite
  rule cannot tell intended products from quotients and would need a hand-checked exception list.

### OS [131] (scope question; the item itself is "change") — back-references in the late chapters

OS asked to defuse the references to earlier sections and equations in the NMR chapter, and the triage plans to cut
about 28 of them in Chapter 24 and four in 23.3 (OS [128]). Counting shows the same density elsewhere in Part IV:
all `\ref` to sections and equations per section are 45 in 24.1 (3,200 words), 41 in 22.2 (3,300), 43 in 22.3
(3,500), 39 in 23.1 (3,700). Shall the same thinning apply to the rest of Part IV?

- **Chapters 21–24 (recommended).** Same rule everywhere in Part IV: keep a pointer only where a step needs the
  earlier equation or result; the opener's "Before you start" carries the prerequisites. Small page savings, no
  content change.
- **Chapter 24 and 23.3 only.** Exactly what OS asked for; the rest of Part IV keeps its density.
- **The whole book.** Most consistent, but the largest pass, and earlier chapters have fewer earlier sections to
  point back to.
