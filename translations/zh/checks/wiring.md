# ZH-W wiring step (2026-11-26)

ZH-W (Opus 5.5) took `build.lock` at 11:49:57 EST after ZH-T2 released it, and wrote only in `strings_zh.py` and
`postprocess_zh.py`. Backups of both files before the change are in the session scratchpad, not in the repository.

## 1. `strings_zh.py`: the 25 TODO entries

All values copied exactly from `spec/strings_glossary_zh.md` 0.2. None needed the rule file's form and none is a
provisional form of mine (no `# provisional` entries).

| Entry | Value | Glossary |
| --- | --- | --- |
| `NAMES` Derivation, Example, Quick example, Common misconception, In practice, A look back, Math, Key idea, Why it matters, Before you start, Sections, Chapter summary, Practice and challenges, Your turn, Try it in the web edition, Try it, Solutions | 推导, 例题, 小算例, 常见误区, 实际应用, 历史回顾, 数学, 要点, 为何重要, 预备知识, 本章各节, 本章小结, 练习与挑战, 练一练, 在线版中可动手试试, 动手试试, 解答 | §1b |
| `NAMES["Back matter"]` | 书后部分 | §1b |
| `NUMBERED["Derivation"]`, `NUMBERED["Example"]` | ("推导 ", ""), ("例题 ", ""): 推导 10.1, 例题 10.2 with a no-break space, like the Chapter form already in the file | §1c |
| `PRACTICE_LETTER`, `CHALLENGE_LETTER` | "P", "C" | §1d |
| `INDEX_SYMBOLS`, `INDEX_NUMBERS` | 符号, 数字 | §1d |
| `HTML_UI` 'title="Solution of ' | 'title="解答：' (prints title="解答：P10.4") | §1e |

No other key was changed. Left as found: `NAMES["Run LaTeX again"]` stays English (it was filled, not TODO; the
glossary has 请重新运行 LaTeX, a build message that never prints in a finished PDF). Also left: the tooltip
"位于 …" of glossary 1e (`title="In …"` from LaTeXML) has no `HTML_UI` entry; the gate does not count it.

## 2. R55 in HTML (`postprocess_zh.py`)

The pipeline report said: in HTML, `em` and `.ltx_font_italic` only changed the font family (sans CJK after the
Latin italic), so Han in italic text was still `font-style: italic` and browsers synthesized an oblique.

New: `upright_han()` runs after `lang_en()` on every page. It walks the body's tags, tracks which elements are italic
(`em`, `i`, `.ltx_font_italic`, `.ltx_emph`, `.keyidea`; reset by `.ltx_font_upright` and `lang="en"`), skips
`math`, `svg`, `script`, `style`, `pre`, and wraps each Han run inside italic text in `<span class="zh-up">`
(the shared marks “ ” ‘ ’ — … · join a run only next to Han). CSS: `.zh-up { font-style: normal; font-family:
<sans CJK stack> }`, so marked Han is upright Hei, as in print; Latin in the same span keeps its italic. Second
layer: `font-synthesis: weight` on the italic contexts (no synthesized oblique; bold synthesis still allowed).
The pass prints the number of wrapped runs (19 in this build).

Also in `postprocess_zh.py`: the opener labels the English binding hard-codes ("Why it matters.", "Sections.",
"Before you start.") are replaced by 为何重要： / 本章各节： / 预备知识： (glossary 1e, from `NAMES`). ZH-P had no entry for
them; the first build's Chinese pass failed on two of them ("Sections." escaped the English-left regex).

Checked in Chrome (browser pane, `Ch10.S4.html` over the gate's server on port 8770): the misconception sentence
renders upright in Noto Sans SC inside an italic span (span `font-style: italic`, every `.zh-up` `normal`, 8 runs on
the page); key idea Han upright; no Han text node left unwrapped in an italic element.

## 3. Build and gate

`build_zh.ps1 -Sections 10.4` then `gate_zh.ps1 -Sections 10.4` (logs `build/zh_10_04_w_build2.txt`,
`build/zh_10_04_w_gate.txt`): **GATE PASSED (zh_10_04)**. veraPDF PDF/UA-2 PASS (book and cover), `/Lang` zh-Hans;
PILOT mark in artifacts on pages ii and 1; ZH line check 792 lines, 0 bad; axe 88 runs, 0 violations; reflow 22
pages, FAIL 0; numbers 0 problems, 0 comma groups; labels 21, 0 differ; English fallbacks 0 (the runner now writes
`ch10_04_zh.tex`); English left 0.

- HTML `Ch10.S4.html`: the three alt texts and the three long descriptions are the Chinese ones of
  `strings/ch10_04.py` (fig1 十四个测量点…, fig2 …（200～1234 K）…, fig3 能量剖面示意图…).
- PDF (`zh_10_04.pdf`, text scan for English number words on lines with Han): none from the section; the value words
  print 七个标称温度 (p. 11) and 四倍 (p. 16). The one hit is the font name "STIX Two Math" on the copyright page.

## 4. Open, for the orchestrator (not changed: not my files)

- Box titles print an ASCII colon, `例题 10.4: …`, `推导 10.1: …`, in PDF and HTML; R35 and glossary 1c want the
  full-width colon with no space (例题 10.2：由两个温度求活化能). The colon comes from the print overlay and the HTML
  binding, not from `strings_zh.py`.
- LaTeXML tooltips keep "In …" (`title="In 与温度倒数的线性关系 ‣ …"`); glossary 1e has 位于 …; the gate does not count it.
- `NAMES["Run LaTeX again"]` is still English (not a TODO; glossary: 请重新运行 LaTeX).
