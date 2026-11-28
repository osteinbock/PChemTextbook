# Brief: version 2 book-wide pass (after all chapters are merged)

Read `work/v2/prompts/common.md` and follow it. All 28 chapters and the front and back matter are merged into `book/`.
You work in `book/` itself (no other agent edits it while you work, except the images agent, which only inserts
figures; coordinate through git: commit your work in small steps, `git pull` is not needed, but re-read a file before
editing it). Read `work/v2/infra_log.md` (the engineer's notes and the exact commands), `work/v2/triage/book.md`
("Book-wide passes"), `work/v2/needed/cross_chapter.md`, and the "Needed elsewhere" lines of every
`work/v2/changelog/ch*.md` and `fmbm.md`.

Do, in this order, committing after each step with the item IDs in the message:
1. Pass 10, isotopes (PC-335): `tools/v2_isotope_scan.py --apply` on `book/src`; review its diff.
2. Pass 11 and D26, slash denominators (PC-377, PC-707): `tools/v2_slash_denoms.py`; apply the automatic sites; decide
   the about 39 marked sites by `spec/formatting.md` §6 (the D26 rule); never move a factor across a fraction bar.
3. D30 in figures: `tools/v2_figure_nu.py --apply` (the 28 TikZ setups) and rerun the figure scripts the infra log
   names (ch13_02, ch17_03, ch22_04, ch22_05; rebuild ch22_01_processes), with `book/build_figures.ps1` or the
   scripts one by one; look at each changed figure.
4. The chapter edits the infra log lists under its items 10 and 11 (six equation edits at 320 px, ch08_03:162, the
   Fig. 26.5 CSV), and the book-level items chapters deferred: PC-705, PC-734, PC-735 (`postprocess_html.py`),
   PC-224 (table row headers), PC-363 (float tag), PC-863, PC-896, PC-814.
5. Every cross-chapter item in `work/v2/needed/cross_chapter.md` and the "Needed elsewhere" lines, each traced to its
   item ID (serial-comma titles in `outline/*.md` included).
6. Rerun every compute script (`book/build_figures.ps1` runs them all) and confirm that no value changed except
   those the changelogs list; run `work/v2/regression/compare.py` over the whole of `book/` with all changelogs
   concatenated, and resolve every UNTRACED line (fix it, or add the missing changelog row with its reason).

Record every change in `work/v2/changelog/bookwide.md` (same table format) and letter entries for the book-level items
you complete in `work/v2/letter/bookwide.md`. Do not run the full print or HTML build (the orchestrator does);
do run a LuaLaTeX build of a short book (`tools/make_sandbox.py --short <chapters> --name v2bw`) for any chapter
whose math you changed by hand, and check it. Report in under 150 words.
