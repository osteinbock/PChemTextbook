# String limit in the print build (2026-11-13)

Sandbox: `sandboxes/strx`. The only file changed there is `build_print.ps1`.

## Symptom

The tagged print build (LuaLaTeX from MiKTeX 26.5, LuaHBTeX 1.25.7) stopped in the index on its third
pass with `! TeX capacity exceeded, sorry [number of strings=475522]`. The log stats at that point were:

    475522 strings out of 475522
    493352 multiletter control sequences out of 65536+600000

## Cause

1. **Almost every string is a control-sequence name.** At the crash there were 493,352 multiletter
   control sequences against about 475,000 strings, and LuaTeX keeps every control-sequence name it has
   ever created in the string pool for good.
2. **Most of those names come from tagpdf, two per structure element:** `g__tag_struct_<n>_prop` and
   `g__tag_struct_kids_<n>_seq`. A dump of `tex.hashtokens()` for Chapter 10 alone (diagnostic in
   `sandboxes/strx/diag/hashdump.lua`) found:
   - 21,710 structure elements, so 43,420 names;
   - every other source well below that: the `\val` keys, labels, hyperref anchors and `__prop` label
     records each come to tens or hundreds;
   - the format and preamble already use about 73,000 strings before the first page.

   The structure elements come mostly from the MathML structure elements that
   `math/setup=mathml-SE` writes (one per `mi`, `mo`, `mn` and so on). A cut in the book's own
   machinery would therefore mean patching tagpdf internals or dropping MathML structure elements.
   The first is fragile and the second changes the tags, so route (b) was rejected.
3. **Why the earlier attempts failed.** LuaTeX reads `max_strings` and `hash_extra` at every run, format
   load included; the bounds are capped at 2,097,151 (`sup_max_strings`). Under MiKTeX, the value comes
   from `miktex_setupboundvariable`, which calls `Session::GetConfigValue("", name)`. This has two
   consequences:
   - `texconfig.*` in a `--lua` script is ignored, because `luainit` is reset to 0 after the startup
     script runs.
   - `--cnf-line` and the bare environment variable `max_strings` never reach this lookup.
   - The session first checks the environment variable `MIKTEX_<APP>_<SECTION>_<VALUE>` for each of
     its application names. That variable takes precedence over the installed
     `texmfapp.ini`/`texapp.ini` values (500,000 and 600,000).

   Tested with a synthetic document that creates 700,000 control sequences:
   - `MIKTEX_LUALATEX_LUALATEX_MAXSTRINGS` and `MIKTEX_LUATEX_LUATEX_MAXSTRINGS` work;
   - `MIKTEX_LUAHBTEX_LUAHBTEX_*`, `MIKTEX_MIKTEX_MIKTEX_*`, a user `luahbtex.ini` and a `--lua`
     texconfig script do not.
4. **The hash was close to its limit too.** `hash_extra` (600,000) was nearly exhausted as well:
   493,352 of 665,536. Raising `max_strings` alone would have failed at about 1.3x today's size.

## The change (route a: per-process MiKTeX setting)

In `build_print.ps1`, right after the `$bin = ...` line:

```powershell
# Raise LuaTeX's string pool and control-sequence hash for this process only (2026-11-13).
# MiKTeX reads MIKTEX_<APP>_<SECTION>_<VALUE> before its .ini files; the defaults (500,000
# strings, hash_extra 600,000) overflowed at about 475,000 strings, mostly the two
# control sequences tagpdf creates per structure element. LuaTeX caps both at 2,097,151.
# No format rebuild is needed. See work/string_limit_2026-11-13.md.
$env:MIKTEX_LUALATEX_LUALATEX_MAXSTRINGS = '2000000'
$env:MIKTEX_LUALATEX_LUALATEX_HASHEXTRA  = '2000000'
```

To apply it to the book, copy these lines into `book/build_print.ps1` (same place), and into every
sandbox's `build_print.ps1` that builds the whole book. Nothing else changes:
- no MiKTeX configuration files and no format re-dump;
- no change to `opchem-print.sty` or `book_print.tex`;
- no change to the printed output or the tags.

The variables live only in the build script's process, so a parallel build that does not set them
keeps the old limits. The user config folder `%APPDATA%\MiKTeX\miktex\config` holds only
`issues.json`, as before.

## Result (full build in strx)

`powershell -File .\build_print.ps1` in `sandboxes/strx`, with the same source that failed. All three
LuaLaTeX passes and makeindex completed; the run took 51 minutes on the loaded machine.

    476629 strings out of 1975522
    494448 multiletter control sequences out of 65536+2000000
    Output written on book_print.pdf (240 pages, 53246178 bytes).
    PASS sandboxes\strx\book_print.pdf ua2

Use is 24% of the string limit and 24% of the hash. The build output is in `sandboxes/strx/diag/build_run.txt`.

## Headroom

- **Strings:** the new limit is 2,000,000 minus about 24,500 used by the format, about 1,975,000
  strings. That is about 4 times today's use, so a book of twice the length (about 1 million) fits
  with about 2x to spare.
- **Hash:** the hash holds 65,536 + 2,000,000 names.
- **Ceiling:** 2,097,151 is LuaTeX's hard ceiling for both values. If the book ever outgrows it, the only
  remaining lever is the number of structure elements (tagpdf/luamml), which is route (b).
