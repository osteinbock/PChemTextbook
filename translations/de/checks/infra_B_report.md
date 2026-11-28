# Infrastructure B (figures): report

2026-11-22. Agent B, Claude Opus 5.5 (`claude-opus-5-5`), high effort. English source: `book/` at
commit 976908b, read only (nothing in `book/` was written; every English run went through the
write guard below).

## 1. What exists

| File | What |
| --- | --- |
| `compute/de_harness.py` | runs an English script unchanged in this process, output redirected (shared by both tools) |
| `compute/run_de.py` | the generic runner: German figures, CSV, values, TikZ for any section |
| `tools/figure_skeleton.py` | writes `strings/<section>.py` with every English string marked TODO |
| `strings/common.py` | helpers (de_num, templ, fill, numeric_de, the English-word test, auto_value) and shared labels |
| `strings/ch10_04.py` | the pilot's 10.4 entries, migrated |
| `strings/README.md` | for translators: workflow, template syntax, rules |
| `checks/infra_B_to_A.md` | notes for agent A (build) |
| `checks/infra_B_skeletons/` | test skeletons of all sections of Chapters 1 and 10 (unfilled; not in `strings/`, so the build ignores them) |

### How the harness redirects (de_harness.py)

- `registry.ROOT` points at a staging folder `build/_stage_<section>/`; the English script writes
  its figures, CSV files, values and `*_values.tex` there.
- While the script runs, `open`, `os.path.exists`, `os.path.getmtime` and `os.makedirs` are
  guarded. A write under `book/` goes to the same relative path in the staging folder (only
  ch20_03 does this, `compute/ch20/ch20_03_he_basis.json`); a write anywhere else outside
  `translations/de/build`, the temp folder and matplotlib's cache raises an error. A read of a file
  the run did not write goes to `book/` (other sections' `compute/out` files, `src/*.tex`, the
  script folder), including the `ROOT/../../book/...` paths of the sandbox convention.
- Every matplotlib string passes through `Text.set_text`; `Figure.savefig` is wrapped to record
  the figure texts and write previews.
- Working folder `book/` (as in `build_figures.ps1`), `sys.argv = [script]`, stdout captured
  (a text wrapper, because ch26_01 calls `sys.stdout.reconfigure`), rcParams restored, registry
  reloaded for each section; several sections run in separate processes.
- Deterministic: `svg.hashsalt` per section and `SOURCE_DATE_EPOCH`; two runs give byte-identical
  files.

### The string mechanism (common.py)

- A string's key is its English with every number replaced by `#0`, `#1`, ... (`templ`). A
  number is a sign, digits, English groups and decimals, not in a formula or exponent (CH4, cm³,
  `$^{-1}$`, H$_2$), not glued to letters (3d, 2p), not a power-of-ten scale (10⁻¹⁴, `$10^{3}$`),
  not the 1 of 1/T. `#n` instead of the pilot's `{n}`, because mathtext labels contain digit
  groups in braces (`$^{3}$`).
- `fill` requires each placeholder exactly once and refuses any number in the German that is not
  a placeholder; numbers come out German (2,90; −33,2; 12 400 with U+202F; `2{,}90` inside
  `$...$` of a label, which mathtext sets without the space it puts after a bare comma); "20 %"
  gets the narrow space.
- Strings without English words (tick labels, formulas, "2.5 K", `$\mathdefault{0.5}$`) need no
  entry: their decimal points become commas automatically. English words: a run of two lowercase
  letters outside math and TeX commands, not a unit (mol, nm, bar ...), not a string of element
  symbols (He, NaCl), not xy/xz/yz.
- Word values: `auto_value` knows numerals, yes/no, months and dates (`#0. November #1`);
  everything else needs a section entry. The skeleton writes the suggestion for the translator to
  check in context.

## 2. Test results

- **10.4 migration.** `run_de.py ch10_04` against the pilot's outputs (copied before the first
  run): `compute/out/ch10_04.tex`, both CSV files and `figures/src/ch10_04_profile.tex` identical;
  `ch10_04_de.tex` identical except its two comment lines; SVG identical after normalizing ids and
  dates; PDF text identical. Differences in bytes are the fixed hash salt and dates, nothing
  visible. Two template changes were needed: "1/T" is no longer counted as a number, so
  `s104-fig1-alt` writes "1/T" and `s104-fig2-alt` has one placeholder fewer (the text is the same).
- **English values.** All sections reproduce `book/compute/out/<section>.tex` exactly (checked in
  every run).
- **Skeletons of all sections.** All 101 section scripts (the brief said 96; `book/compute` has 101,
  plus three Psi4 helpers that are not section scripts) give a skeleton; none fails, and every run
  reproduces `book/compute/out` exactly. Book total: 708 figure texts, 682 CSV cells, 525 values
  (alt texts, long descriptions, word values), 170 TikZ labels in 30 sources; 1,753 TODOs after
  the common labels and automatic word values. 7 min for all 101 (ch20_03 85 s, ch17_02 76 s,
  the rest under 14 s).
- **Completeness.** Every TODO of all 101 skeletons filled with dummy German (words upper-cased,
  values "DE " + the English template, value macros as `\DE...`), then `run_de.py --check` on all
  101: all pass, exit 0. So a skeleton lists everything the runner asks for. Without the `\DE`
  forms, ch02_01, ch03_01 and ch03_02 fail as they should (labels printing 5.00, 6.01, 74.9).
- **Chapters 1 and 10.** Skeletons in `checks/infra_B_skeletons/` (unfilled; `strings/` holds only
  ch10_04 so the build is not stopped by TODOs). `run_de.py` on them: 146 missing strings listed
  by kind and key, `FAILED ... build/ unchanged` for each section, exit 1, no traceback.
- **Speed.** One section 2-6 s (Python and matplotlib start, the script, the checks); `--look`
  adds the TikZ compile (about 15 s).

## 3. Which TikZ source belongs to which section

All 30 TikZ sources are named `<section>_<name>` and are included with `\figimage` (one with `\figimagewide`) in
`book/src/<section>.tex` only; the runner finds them by name (`de_harness.section_tikz`).

| Section | TikZ sources | Section | TikZ sources |
| --- | --- | --- | --- |
| ch01_02 | ch01_02_cylinder | ch13_04 | ch13_04_bragg, ch13_04_paths |
| ch01_03 | ch01_03_potential | ch16_02 | ch16_02_cross |
| ch02_01 | ch02_01_paths, ch02_01_signs | ch16_03 | ch16_03_coords |
| ch02_02 | ch02_02_piston | ch17_03 | ch17_03_sg |
| ch02_05 | ch02_05_throttle | ch19_03 | ch19_03_mo |
| ch03_01 | ch03_01_levels | ch20_01 | ch20_01_walsh |
| ch03_02 | ch03_02_route | ch21_01 | ch21_01_chart, ch21_01_elements |
| ch03_03 | ch03_03_bomb | ch21_02 | ch21_02_porbitals |
| ch04_01 | ch04_01_arrangements | ch21_03 | ch21_03_salc |
| ch04_03 | ch04_03_flows | ch22_01 | ch22_01_processes |
| ch06_04 | ch06_04_capillary | ch23_02 | ch23_02_jablonski |
| ch09_01 | ch09_01_daniell | ch23_03 | ch23_03_schemes |
| ch10_04 | ch10_04_profile | ch24_03 | ch24_03_frame |
| | | ch27_01 | ch27_01_pass |

Eight scripts also write `figures/src/<section>_values.tex` (ch02_01, ch03_01, ch03_02, ch04_01,
ch04_03, ch20_01, ch21_01, ch21_02), `\input` by their TikZ sources. The runner writes them to
`build/figures/src/` and appends a German form `\DE<name>` of each decimal value (5{,}00); the
runner refuses a German label that still prints the English macro. 17 TikZ figures have their alt
text and long description written in `book/src` (ch01_02_cylinder, ch01_03_potential,
ch02_02_piston, ch02_05_throttle, ch03_03_bomb, ch04_01_arrangements, ch06_04_capillary,
ch09_01_daniell, ch16_02_cross, ch17_03_sg, ch19_03_mo, ch21_01_elements, ch21_01_chart,
ch21_03_salc, ch23_03_schemes, ch24_03_frame, ch27_01_pass): those are translated in `src/`.

## 4. Sections that need special handling

| Section | What | Handled |
| --- | --- | --- |
| ch01_04 | its script asserts that `book/compute/out/ch01_03.tex` is newer than `book/registry/data.json`; data.json changed at 13:24 today, the out files are from 08:25, so the English script itself stops ("run compute/ch01/ch01_03.py first") | `--trust-english-out` (both tools) until the English final build rewrites `book/compute/out`; the values check still applies, and the values are unchanged (ch01_03 reproduces its out file exactly) |
| ch20_03 | writes `ch20_03_he_basis.json` next to the script; 85 s | the write goes to `build/compute/ch20/`; slow but fine |
| ch17_02 | 76 s | none needed |
| ch26_01 | calls `sys.stdout.reconfigure` | captured stdout is a text wrapper that has it |
| ch15_02 | writes PNGs only with `--png DIR` arguments | `sys.argv` is `[script]` |
| ch02_01, ch03_01, ch03_02 | TikZ labels print script values with a decimal point | use `\DE<name>` (the skeleton lists them) |
| ch21_01 (32), ch21_03 (40), ch22_04 (15), ch25_02 (12) | many word values (numerals in sentences) | prefilled numerals; check each for grammar ("ein", "einmal") |
| ch02_03, ch08_04 (above/below), ch14_02 (fifth), ch20_03 (low/high), ch21_03 (none), ch22_04 (twice), ch25_02 (one third), ch22_05 (a list with "(two modes)") | word values without a default | TODO in the skeleton; the German depends on the sentence |
| ch00_03, ch16_03, ch17_03, ch22_02, ch23_03, ch24_01 | dates and months as values | automatic ("7. November 1773", "7. bis 8. Februar 1922", "Januar 1946") |
| ch21_01_chart | `{yes}` and `{no}` occur 14 times each | count 14 in the TikZ pair |
| 17 sections | an English alt text is already longer than 150 characters (up to 167, s62-fig0-alt) | the runner's limit is 160 or the English length + 10 |

## 5. Open items

- **English words inside math** (`$\mathrm{liquid}$`) are not detected; only the book's English
  subscripts of stil_de.md §4a are (hot, cold, tot, sur, unf, low, cal, gas, acid, exp, nonexp,
  crit, mp, mean, obs, non, coll, E_a,f/E_a,r, k_f/k_r). In all 101 scripts no figure text needs
  more; a translator who sees one in a preview adds it to FIG.
- **Common labels** (`strings/common.py`): 18 axis labels and 11 substance names and adjectives
  (figures), 18 CSV cells,
  chosen because their German does not depend on the figure. Words such as "liquid" (flüssig or
  Flüssigkeit) stay with the sections. "Molares Volumen" and "Kernabstand" are my choices, not in
  the term base; the chapter translators may override them per section, OS may change them once.
- **CSV body cells** that are numbers with units ("1.5 ms") stay as written in the file; agent A's
  HTML pass converts them for display (`infra_A_to_B.md`).
- **Figure positions**: a German label may overlap; translators move it with `(German, {"dx": ...})`
  after looking at `--look`. Nothing checks overlaps automatically.
- **`--trust-english-out`** can go once the English final build has rewritten `book/compute/out`.
- `strings_de.py` and the pilot script are cleaned up by agent A (`infra_A_to_B.md`).
