# Brief: 2.1.1 translation checker (one per language and half, 2026-11-25)

Every passage the 2.1.1 run changed in your language gets one independent read (run plan step 3). You flag; you do not
edit (CLAUDE.md rule 3). A fixer applies the flags afterward.

## Read first (in full)

Your language's checker role and what it asks you to read: `translations/es/agents/checker_es.md` (Spanish) or
`translations/de/agents/checker_lang_de.md` and `checker_fluency_de.md` (German, run as one combined check). The
caption rule of 2026-11-25 (`translations/de/spec/stil_de.md` §7; for Spanish `work/v211/translation_passes.md`,
item 5). `work/v211/plan.md` and `work/v2/v211_items.md` for what each English change means.

## Scope: only what 2.1.1 changed, in your chapters

`git diff e070eff5 HEAD -- translations/<lang>/src translations/<lang>/strings translations/<lang>/backmatter` (your
chapters; Spanish half A also the back matter), plus any uncommitted change in those files. For each changed passage,
read it in context (the paragraph, the caption, the item) against the current English in `book/` (for carried English
changes: `git diff e070eff5 HEAD -- book/src book/compute`). Check:

1. **Meaning**: the passage says what the current English says (carry-over), or what the review item asked
   (Spanish-only items T, L, N05/N12/N14, Perplexity phrases), without a new error; signs, quantifiers, referents
   (the review's five patterns); nothing dropped.
2. **Values**: every `\val`, `\SI`, `\ref`, label and symbol as in the English; no typed number; a list of bare decimal
   numbers is unambiguous with decimal commas (a unit on each number, or reworded).
3. **Language**: natural, correct German or Spanish in the book's voice (nosotros / wir; no calques, no impersonal
   recasting, no new hedges); the term base; the caption rule for every changed caption.
4. **Every caption the caption pass rewrote, read for meaning against its English original**, not only for style:
   axis names (W vs. W/W_even), what is plotted against what, which curve or symbol is which, every condition kept,
   no relative clause that now attaches to the wrong noun. A script already confirmed that values, math and references
   are unchanged; it cannot see meaning (the Spanish checker of Chapters 0–13 found a caption that renamed an axis).
   Also list captions the pass skipped that still have colon legends or semicolon parameter lists.
5. **Accessibility strings**: changed alt texts and long descriptions are literal Unicode, agree with the figure.

Severity: error (changes the science or misleads), should-fix, suggestion. Do not flag unchanged text, and do not
reopen decisions recorded in `v211_items.md` or by OS.

## Output

Flags to `work/v211/flags/<agent>.json` (`agents/flag_schema.json`; "now" and "proposed" exact strings in the
language, the reason in English), and answer in under 80 words: passages read, flags by severity, the errors in one
line each.
