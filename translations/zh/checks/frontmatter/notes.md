# Front matter and cover, simplified Chinese: notes for OS (ZH-T2, 2026-11-26)

ZH-T2 (Claude Opus 5.5, translator) translated the cover lines, the whole front matter and the constants page from
English 2.1.1 (tag v2.1.1, commit 8ae61457). The rules were `spec/style_zh.md` 0.2, `spec/termbase_zh_pilot.md` 0.2
and `spec/strings_glossary_zh.md` 0.2. Source: 2,564 English words of prose over the seven files. Result: 3,776 Han
characters in `src/`, about 1.6 per English word (R38 expects 1.5–1.8), plus about 400 on the constants page.
Nothing was committed.

## What I wrote

- `src/frontmatter_title.tex`, `_version.tex`, `_copyright.tex`, `_authors.tex`, `_preface.tex`, `_instructors.tex`.
  `_version.tex` inputs the English file and prints the date as 2026 年 11 月 from a month table, as Spanish does.
- The constants page: `backmatter/make_constants_zh.py` with its strings in `backmatter/strings_constants_zh.py`. It
  runs the English `book/compute/make_constants.py` unchanged, redirects its output to `build/gen/en/`, and writes
  `build/gen/frontmatter_constants.tex`. It stops on any missing string, on a digit that differs from the English, or
  on English words left. No number is typed in the strings: math and digits are carried by placeholders.
- `build_zh.ps1`: one line that calls the generator before `make_wrappers.py`. The orchestrator approved it, and I
  wrote it while holding `build.lock`.
- `strings_zh.py` (orchestrator approved, these entries only): `BOOK_TITLE`, `COVER_LINES`, `COVER_ALT`,
  `COVER_WORDS` and `PILOT_SENTENCE`. Each value is copied verbatim from glossary §1d. With these, the PILOT sentence
  prints on the small-print page and on the HTML start page through the existing wiring (`make_wrappers.py`,
  `postprocess_zh.py`).

## Choices and doubts, most important first

1. **One preface sentence is left out.** The sentence is "Chapter and section titles were checked against the
   contents pages of the standard commercial texts, and anything too close was renamed, because the book must not
   copy their wording, problems, or figure designs." I dropped it as the German and Spanish editions did (your
   decision 3, 2026-11-24: "no need to talk about that check in the book"). In Chinese it would also read as a claim
   about the Chinese titles, and those were not checked against Chinese textbooks (R53). The brief asked for every
   claim of that section to stay intact, so you should decide this. To restore it, paste this after the sentence
   ending 无障碍的规则。:
   章和节的标题都对照了标准商业教科书的目录，过于相近的已经改名，因为本书不得照搬它们的措辞、习题或图的设计。
2. **Two adaptations on the small-print page.**
   - The typesetting line now also names the Chinese fonts: 中文字体为 Noto Serif SC 和 Noto Sans SC, and the cover
     is Inter with Noto Sans SC. The English line would otherwise be untrue for this edition.
   - Not changed, but untrue for this edition: "the fonts have their own licenses, stored beside the font files".
     The Noto fonts and their OFL text are outside the repository (`<tools>/fonts\noto-cjk\`).
     Before release, either put the OFL text into the repository or change that sentence.
3. **"本版本（Zenodo）" and the suggested citation give the English 2.1.1 DOI**, as Spanish does. That is right only if
   the Chinese PDF goes into the same Zenodo record.
4. **Added, by precedent.**
   - The translation line after the citation (R54.1).
   - The preface section 关于中文译本 (R54.3). It claims only that the translation was made by Claude Opus 5.5 agents
     under the Chinese rules from English 2.1.1; that the terms rest on GB 3100, GB/T 3101 and GB/T 3102, on CNTERM
     names and on counted course materials; and that no native speaker has read it. The standards are named without
     their years, as R54.3 words it (§0a wants the year in citations).
   - In "Changing this book", one sentence with the Chinese paths (`translations/zh/`), like the German and Spanish
     editions (your decision 4).
5. **Reader address (R11).**
   - "Changing this book" uses 你, as its heading 制作并分享你的版本 already does.
   - The preface ends with 我们希望你们当中有人会这样做 ("we hope some of you will").
   - "a similar problem for you to try" became 留一道类似的题目作为练习, with no pronoun.
   - A native reader should say whether 你 is the right register for an instructors' page, or whether 读者 or no
     pronoun reads better.
6. **"a human author and a team of AI agents"** became 一位人类作者和一组 AI 智能体. The term base gives 智能体 alone; I
   kept "AI" so that the contrast between the human author and the agents survives.
7. **Fidelity points I watched.**
   - Five checkers "for science, numbers, style, teaching, and the build": no 分别, so the Chinese does not claim one
     checker per aspect.
   - "measured … evaluated … fitted" are kept apart (trap 20).
   - The D7 counts, the version and the dates come from the macros. Only the English's own typed numbers were copied:
     1993, 1999, 2026 年 9 月, 2026 年 11 月 10 日, 630, 80 s and 610 µm, plus four days as 四天.
8. **The CC license name.** The term base's form is 知识共享 署名 4.0 协议国际版. `zh_spaces.lua` removes the space
   between 知识共享 and 署名, so it prints as 知识共享署名 4.0 协议国际版. I think that is acceptable, but a native
   reader should confirm it against the CC zh-Hans deed.
9. **Feature names in the preface** are typed in `\emph{}` (Noto Sans SC, R55), the same forms as `strings_zh.NAMES`
   will hold (§9): 为何重要, 预备知识, 要点, 例题, 推导, 常见误区, 实际应用, 历史回顾, 数学注释, 练习题, 挑战题. If the decider
   renames a box, these places must change too.
10. **Constants page.**
    - The names are those of term base D, so 常数 and 常量 stand side by side, as in GB/T 3102 (trap 2).
    - "exact" prints as 准确值, the standard's word, in the uncertainty column.
    - "The same in electron volts" became 以电子伏特表示.

## What a native reader should look at first

1. The preface section 本书是如何写成的 and its last paragraph: voice, and whether it sounds like a Chinese author rather
   than a translation.
2. The subtitle 持续更新、可改编的教科书, on the cover and the title page.
3. The authors page. The institution, title and award names are provisional rows of term base F: 多特蒙德马克斯·普朗克营养
   生理学研究所, Cottrell 家族化学讲席教授, 美国科学促进会会士, 贝塞尔研究奖, 自然科学博士学位（Dr. rer. nat.）.
4. The constants page names, in particular 光视效能, 真空电容率, 摩尔热能, 热电压 and K 每变化十倍所对应的能量.
5. The small print: 建议引用格式, 本版本（Zenodo）, and the accessibility paragraph.

## Build and look

All builds ran in the background under `build.lock`: `.\build_zh.ps1 -Sections 10.4 -Job zh_fm`, then `gate_zh.ps1`.
The first run failed only on ZH-T1's and the decider's TODO strings and on the English long descriptions of 10.4.

**Final run (12:06–12:13): GATE PASSED (zh_fm).**

- veraPDF PDF/UA-2 passes, with `/Lang zh-Hans`; the cover PDF passes PDF/UA-2 too.
- PILOT mark: an artifact on page ii and on the cover; contrast passes.
- Line check: 792 lines, 0 bad.
- axe: 88 runs, 0 violations. Reflow: 0 FAIL.
- Numbers, digit groups and labels: no problems.
- English fallbacks: 0. English left: 0.
- Print 2.4 min; whole build 5.9 min.

**Looked at by eye** (PNG at 110 and 200 dpi):

- **Cover.** The title, subtitle and "由 Oliver Steinbock 发起" are in Noto Sans SC Bold, and PILOT sits over the art,
  behind no text. Because the Chinese title is one line, the empty second title line leaves a gap between title and
  subtitle about one line high. It looks deliberate rather than broken; a heavier or larger Chinese title would need
  Noto Sans SC Black (pipeline report §6 item 7).
- **Small-print page.** It reads well at 100 %, and the PILOT mark is light and behind the lower right. The pilot
  sentence follows the text.
- **Constants page.** It fits on one page.
  - The S columns group decimals with thin spaces (9.192 631 770). The English page does the same on purpose
    (`\opchemconstantstable` sets `group-digits=decimal`), so this is the English design, not a Chinese setting.
    R16 ungroups decimals in running text only. The native reader should say whether this table looks right.
- **Fixed after the first builds:**
  - Latin names were hyphenated inside Chinese text: Ope-nAI and ver-aPDF, then Chat-GPT once those were fixed. They
    are now held together with `\mbox`, and the final PDF has 0 hyphenated Latin words on the cover and front-matter
    pages.
  - The price: the preface paragraph that starts 智能体犯过错误 is now justified with visible letter spacing, because
    the unbreakable ChatGPT（OpenAI） cannot break. I left it that way. The pipeline fix in item 1 below would let the
    `\mbox` go.
  - An unbreakable （Dr. rer. nat.） stretched the first line of the authors page. Breakable spaces now; slightly
    loose, acceptable.

## Found in the pipeline (not mine to fix; for ZH-P or the orchestrator)

1. **Latin words in Chinese text are hyphenated** with English patterns: Ope-nAI, Chat-GPT and ver-aPDF in the
   first builds. This breaks R33 and BUILD.md rule 7. The likely cause is the shared
   `\language` 0 (pipeline report §2). I protected the three cases with `\mbox`. A pipeline fix (no hyphenation outside
   `\en{}`) would cover every section.
2. **The HTML start page shows the PILOT sentence twice.** `postprocess_zh.py` puts it under the title, and the
   sentence that `make_wrappers.py` adds after the small-print text also reaches the HTML. Making
   `\opchemzhPilotSentence` empty in `opchem-html-zh.tex` would leave one.
3. **Justified Chinese lines next to long `\path{}` names stretch** with visible letter spacing. This happens in the
   narrow two-column "Changing this book" (规则文件, first lines). It is the R57a build-checker item. Allowing breaks
   inside paths, or setting that part ragged-right, would help.
4. **R57's two-em indent is not applied** to the first paragraph after a heading (a pipeline setting).
