# Brief: version 2 checkers (four roles)

Read `work/v2/prompts/common.md` and follow it, then the v1 role file named below in `agents/` (it still applies,
except where this brief narrows it). You check one chapter's version 2 edit (or the part named in the task) in its
sandbox. **You never edit section files.** You may build and run scripts.

What to check: the diff between v1 and the sandbox (`git diff v1.0 --no-index` does not work across folders; use
`git show v1.0:book/src/<file>` against `<sandbox>/src/<file>`, or `diff`), plus the ripples each change can cause.
`work/v2/changelog/chNN.md` says what the editor meant to change; `work/v2/triage/chNN.md` says what was asked.
Flag (a) errors in the changes, (b) changes made that no item, decision or NEW entry asks for, (c) change verdicts
that were not applied or were applied wrongly, (d) regressions, (e) a clear error in untouched text that a change now
contradicts. Do not re-review the untouched chapter for taste.

| Role | v1 role file | Your scope in version 2 |
| --- | --- | --- |
| science | `agents/checker_science.md` | Re-derive every changed equation, statement and solution; limiting cases; conditions stated |
| numbers | `agents/checker_numbers.md` | Rerun the chapter's scripts in the sandbox; every value the diff touches; compare with v1 (`work/v2/regression/` when it exists); significant figures; problem–solution pairs and answers |
| style | `agents/checker_style.md` and `agents/checker_pedagogy.md` | Voice (`spec/voice_textbook.md` §1, §6), style guide, US English, the decisions in `work/v2/decisions.md`; the reply-letter entries in `work/v2/letter/chNN.md` (accurate to the diff, plain, complete for every item); for large changes also section anatomy and length |
| build | `agents/checker_build.md` | Build print and HTML of the sandbox; veraPDF PDF/UA-2; axe on the changed HTML pages at 320 px and desktop; every display and table on those pages measured at 320 px in headless Chrome (an element wider than its container fails, even if the page does not scroll); alt text, long description and CSV of changed figures; contrast |

Output: `work/v2/flags/chNN_<role>.json` in the format of `agents/flag_schema.json` (checker = your role; section =
the chapter or section). Report in under 150 words: counts by severity and the most important flags.
