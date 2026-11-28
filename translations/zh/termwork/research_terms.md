# Simplified-Chinese term research for the zh pilot (front matter, Chapter 10 opener, Section 10.4), 2026-11-26

Researcher: ZH-T (Claude Opus 5.5). Scope: `book/src/ch10_opener.tex`, `ch10_04.tex`, `ch10_04_practice.tex`,
`ch10_04_solutions.tex`, the figure strings of `book/compute/ch10/ch10_04.py` and `figures/src/ch10_04_profile.tex`,
all `frontmatter_*.tex`, and the Chapter 10 kinetics vocabulary that 10.4 points back to. Model: the Spanish
`translations/es/termwork/research_es_p2.md`. Rows: 281 (tally in section 9). No decision is taken here; the decider
decides. Chinese appears only for terms and quotations of at most 15 characters or words.

## 1. Method and what the evidence is worth

Five kinds of evidence, in falling order of weight:

1. **GB 3102 (1993), opened.** GB 3102.8-93 (physical chemistry and molecular physics) and GB 3102.9-93 (atomic and
   nuclear physics) as scanned PDFs (xxmu.edu.cn, gdipu.edu.cn), pages rendered and read as images; GB 3102.1, .4, .5,
   .6, .8 and GB 3100-1993 as zh.wikisource transcriptions (`action=raw`), searched for the Chinese = English name
   pairs of their tables. Wikisource marks the 1993 texts as the current ("最新版") edition; I found no later
   revision, but did not check the national standards portal. GB 3102 was adopted as a mandatory standard (its number is GB, not
   GB/T); its names are the national-standard names below. "GB 8-36" means GB 3102.8 item 8-36.
2. **CNTERM (termonline.cn), queried.** One request per English term to the site's public single-entry lookup
   (`tmWord/drawWordSearch`, the endpoint its own word lookup uses), 2 s apart, 270 queries. It returns **one** entry,
   with the source dictionary and year, not the full list. So a hit from "化学名词 2016" (the chemistry dictionary,
   2nd ed.) is strong; a hit from an unrelated field (neurology, geology, agriculture) shows only that the Chinese
   form exists somewhere, and a few hits are plainly another sense (collision -> 对冲 in neurology; slope -> 边坡 in
   geology; derivative -> 衍生物 in biochemistry). An empty result is not evidence of absence. The site's full search
   (`allSearch`) returned nothing without a login; I did not try to get around that. The norms researcher
   (`research_norms.md`) read some CNTERM pages in the built-in browser; where it reports a 化学名词 2016 entry I
   cite it as "per research_norms".
3. **Course texts, counted.** 31 free files (lecture slides, teaching plans, exercise keys, syllabi, two articles of
   the PKU journal *大学化学*), downloaded from university servers, converted with pdftotext (one .pptx and one .doc by
   script), whitespace removed (pdftotext splits CJK lines), and searched for exact strings. About 170,000 Chinese
   characters. Sources by institution and lineage are in section 8. **Caveat, as with Valencia in the Spanish
   round:** South China Normal University (SCNU, 10 files, 35 % of the characters) dominates the sums, and the SCNU,
   CTBU and ZUST lecture files share whole sentences with the widely circulated slide set "物理化学电子教案" (for
   example the "势能剖面图" passage of `scnu_12` and `ctbu12` is identical). Count SCNU+CTBU+ZUST as **one lineage**
   when you judge spread; "k inst." below counts institutions, and I flag where one lineage carries a form. A substring
   is counted inside longer strings (反应速率常数 also counts as 速率常数); where that matters it is said.
4. **zh.wikipedia, checked by the API.** 539 candidate titles queried in batches (`redirects`, `converttitles`,
   `varianttitles` zh-cn). "WP EXISTS X" = an article with that title; "WP -> Y" = redirect to Y; "WP MISSING".
   **Warning (a new lesson for Chinese):** several zh.wikipedia titles are Taiwan forms even in the zh-cn view, so a
   title is not evidence of mainland usage: 斯万特·阿瑞尼斯 (Arrhenius the person), 波兹曼常数 (Boltzmann constant), 萤幕阅读器
   (screen reader), 体积莫耳浓度 (amount concentration), 活性度 (activity), 态函数 (state function). The text extracts
   API returned HTTP 429 after two articles, so only the lead of 阿伦尼乌斯方程 and 活化能 were counted.
5. **Web search summaries and single pages.** Marked "search summary" when the page was not downloaded; one page
   fetched and read is marked "page read". A search that returns 0–1 Chinese hits is weak evidence of absence.

"From memory, not verified" marks everything else. No commercial textbook was opened or quoted; Chinese textbooks
are named only where a free page names them.

Strength: **high** = national standard or CNTERM chemistry/physics entry, and the form used in at least three
institutions of two lineages; **medium** = one of those, or wide course use only; **low** = memory or search
summaries only.

Source keys (full list in section 8): SCNU (South China Normal Univ., 10 files), CTBU (Chongqing Technology and
Business Univ.), ZUST (Zhejiang Univ. of Science and Technology, 4 files), Nankai (2), BUCT (Beijing Univ. of Chemical
Technology, .pptx), XJU (Xinjiang Univ., .doc), CQMU (Chongqing Medical Univ.), PKU (Peking Univ.: combustion course
of the College of Engineering, 2 files; physical chemistry course pages, 2; physical organic syllabus), DXHX (*大学化学*,
PKU journal: one article, 2020, HTML), SDU (*大学化学* article hosted by Shandong Univ.), ZJU (Zhejiang Univ. general
chemistry slides, ch. 2, mirrored at usm.edu), HSTC (Hanshan Normal Univ. lab handout), XuetangX (a "大学化学Ⅰ" slide
file on the XuetangX cloud), Kaoyan (an entrance-exam syllabus), WP (zh.wikipedia leads). WHXB-2017 = 物理化学学报
2017 article on hydrogen abstraction by HO2 (whxb.pku.edu.cn, HTML, counted).

## 2. Headline findings

1. **Arrhenius has four Chinese spellings, and courses say "公式", the norms say "方程".** CNTERM: 阿伦尼乌斯方程
   (冶金学名词 2019 in my lookup; 化学名词 2016 per research_norms). zh.wikipedia: article 阿伦尼乌斯方程 (阿伦尼乌斯公式
   redirects), but the person's article is 斯万特·阿瑞尼斯 (a Taiwan-style form; 阿伦尼乌斯 and 阿累尼乌斯 redirect to it).
   Courses: 阿伦尼乌斯 36 (6 inst., 13 of them WP), 阿仑尼乌斯 29 (7 inst.: ZJU, ZUST, SCNU, HSTC, CQMU, Kaoyan,
   XuetangX), 阿累尼乌斯 7 (XJU, SCNU, ZJU), and Latin "Arrhenius" 72 (11 inst.) — the single most common written form
   in slides. For the equation: "...公式" 54 times (all spellings, 9 inst.) against "...方程" 5 in courses (BUCT 1,
   HSTC 1, Kaoyan 1, PKU 2) plus 9 in WP. This repeats the German lesson (norm vs classroom). Decider's choice.
2. **Rate constant: 速率常数 everywhere; 速率系数 is one lineage.** 速率常数 245 (15 inst.); 速率系数 142, but SCNU 110,
   ZUST 31, XJU 1, and SCNU defines it as a synonym ("称为反应的速率常数，又称为速率系数"). CNTERM has both (速率常数;
   速率系数 in the cross-strait atmospheric-science dictionary 2020). The book says "rate constant": 速率常数.
3. **常数 or 常量 for physical constants: the standard itself is split.** GB 3102.8 writes 阿伏加德罗常数, 摩尔气体常数,
   玻耳兹曼常数, 法拉第常数; GB 3102.9 writes 普朗克常量, 里德伯常量, 原子质量常量 but 精细结构常数; GB 3102.6 writes 第二辐射常量.
   zh.wikipedia's zh-cn heading of 物理常数 is 物理常量 and its lead (page read) calls 常数 the Taiwan term and reserves
   常数 for dimensionless numbers such as the fine-structure constant. Courses: 0 hits of 常量 at all; 气体常数 12,
   阿伏加德罗常数 2, 玻尔兹曼常数 2. CNTERM splits the same way: the physics dictionary (物理学名词 2019) gives 物理常量,
   基本物理常量, 普朗克常量, 里德伯常量; the chemistry dictionary (化学名词 2016) gives 摩尔气体常数 but 原子质量常量; my
   lookups for Boltzmann, Avogadro and Faraday returned 常数 forms from other fields. Chemistry teaching says 常数;
   physics and metrology say 常量. A rule for the constants page is needed (section 6).
4. **Transliteration pairs inside the standards:** 玻耳兹曼 (GB 3102.8, 3102.6) vs 玻尔兹曼 (CNTERM: 玻尔兹曼因子 and
   -分布 in 物理学名词 2019, 玻尔兹曼常数 in 冶金学名词 2019; WP; courses); 阿伏加德罗 (GB 3102.8, CNTERM 呼吸病学名词 2018,
   courses 2) vs 阿伏伽德罗 (WP article title). For Boltzmann the newer 玻尔 has won; for Avogadro the evidence leans to
   GB's 加.
5. **Internal energy: 热力学能 (GB) vs 内能.** GB 3102.4 names U 热力学能; GB 8-7.1 "摩尔热力学能 … 此量也称为摩尔内能".
   Courses: 热力学能 33 (6 inst.) vs 内能 6 (SCNU 5, ZUST 1). WP article title 内能 (热力学能 redirects). CNTERM
   热力学能. So 热力学能 with 内能 named once, as German "innere Energie" was handled. 10.4 needs it for Δ_rU°.
6. **Three near-homophones that a translator can confuse:** 反应进度 (extent of reaction ξ, GB 8-29), 反应进程 (progress of
   the reaction, the axis of the energy profile; 9 hits, 4 inst.) and 反应历程 (reaction path/mechanism; 57 hits, 7
   inst., a synonym of 反应机理). The figure axis "Progress of the reaction" must be 反应进程, never 反应进度.
7. **The doubling rule has a Chinese name.** The "rate doubles per 10 K" rule of 10.4's misconception box is taught as
   范霍夫近似规律/规则 (SCNU, ZUST, XJU: "范霍夫近似规则") or 范特霍夫规则 (XuetangX). The same 范特霍夫 also names two
   *different* equations: 范特霍夫等压方程 (d ln K°/dT, the book's "van 't Hoff equation") and 范特霍夫等温方程 (the
   reaction isotherm ΔG = ΔG° + RT ln Q; scnu_ch4). The book's van 't Hoff equation is the 等压 one.
8. **"Arrhenius plot" has no settled noun.** 0 course hits for 阿伦尼乌斯图, Arrhenius图 or any noun; courses write the
   action "以lnk对1/T作图" (14 hits: SCNU 9, ZUST 4, XuetangX 1). 阿伦尼乌斯图 appears as a page title on JoVE's Chinese
   site and on a Bohrium glossary page (search summary only). CNTERM: no entry. "Energy profile" likewise: 势能剖面图
   (4, one lineage, used for a cut through a potential-energy surface) and nothing else.
9. **bar and atm are not Chinese legal units.** GB 3100-1993 lists the legal non-SI units (升, 电子伏, 分, 原子质量单位
   and others); bar appears only in a remarks column ("bar（巴）, 1 bar = 10⁵ Pa"), and atm not at all. GB 8-21 says
   the standard pressure "通常选择为 100 kPa". Chinese physical chemistry therefore writes p° = 100 kPa. The constants
   page row "p° = 1 bar" and "atm/bar" need a decision (norms question, flagged here because it touches names).
10. **Atmospheric terms exist in CNTERM's atmospheric-science dictionary:** 气块 (air parcel, 大气科学名词 2009), 对流层上层
    (upper troposphere, cross-strait 2020), 气候模式 (climate model; Chinese meteorology says 模式, not 模型, for a
    numerical model; CNTERM's hit is from 草学名词 2022, and WP has 气候模型), 二氧化氮 (大气科学名词 2009).

## 3. Kinetics vocabulary (Chapter 10, as 10.4 uses it)

| English | Where | Candidate(s) | Evidence | GB 3102 | Strength | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| chemical kinetics | opener | **化学动力学**; 反应动力学 | CNTERM 化学动力学 (化学名词 2016); WP EXISTS 化学动力学 (反应动力学 -> it); courses 205 (12 inst.); 反应动力学 130 (9; PKU combustion 72) | – | high | 反应动力学 is also "reaction dynamics"; use 化学动力学 for the field |
| reaction rate, rate of reaction | 10.4 | **反应速率**; 反应的速率 | CNTERM 反应速率 (地质学 2026); WP 反应速率 -> 化学反应速率; courses 584 (15 inst.); 反应速度 26 (5; SCNU 18) | GB 8: 转化速率 (rate of conversion ξ̇), not "reaction rate" | high | 速度 for rate is old; 速率 1,448 vs 速度 59 |
| rate constant | 10.4 throughout | **速率常数**; 反应速率常数 | WP EXISTS 速率常数 (反应速率常数 -> it); courses 245 (15 inst.); CNTERM 速率常数 (核医学 2018) | – | high | 速率系数 142 but one lineage (SCNU 110, ZUST 31), defined there as a synonym; CNTERM 速率系数 (海峡两岸大气科学 2020); IUPAC prefers "rate coefficient" (from memory) |
| rate law / rate equation | Ch. 10, opener | **速率方程**; 动力学方程 | WP EXISTS 速率方程; courses 309 (13 inst.); 动力学方程 39 (7); 速率定律 0; CNTERM 速率方程 (光学 2021) | – | high | "rate law" -> 速率方程; 速率定律 seen only as a Bohrium glossary page title (search result), 0 in courses |
| integrated rate law | Ch. 10 | **速率方程的积分形式**; 积分速率方程 | BUCT 4, ZUST 1; 积分速率方程 SCNU 6; 积分式 99 (6) | – | medium | |
| order of reaction | Ch. 10, 10.4 | **反应级数**; 级数 | CNTERM 反应级数 (化工名词 2019); WP EXISTS; courses 144 (13) | – | high | |
| first-, second-, third-order reaction | 10.4 (third-order) | **一级反应, 二级反应, 三级反应** | WP EXISTS all three; courses 138 (10), 77 (11), 25 (6); CNTERM 一级/二级反应 (药学 2014) | – | high | |
| pseudo-first-order | Ch. 10 | **准一级反应**; 假一级 | courses 准一级 8 (3), 假一级 1 (PKU); WP MISSING both | – | medium | |
| elementary reaction / elementary step | 10.4 ("single step") | **基元反应**; 元反应 | CNTERM 基元反应 (冶金学 2019); WP EXISTS (元反应 -> it); courses 281 (13); standalone 元反应 23; 基元步骤 0 | – | high | Chinese uses 基元反应 also for "elementary step"; "a single step" -> 单一基元反应 / 一步完成的反应 (decider) |
| molecularity | Ch. 10 | **反应分子数** | CNTERM 反应分子数 (化学名词 2016); WP EXISTS; courses 52 (7) | – | high | |
| unimolecular, bimolecular, termolecular reaction | Ch. 10 | **单分子反应, 双分子反应, 三分子反应** | CNTERM all three (化学名词 2016); courses 47 (8), 22 (6), 11 (5) | – | high | |
| reaction mechanism | 10.4 | **反应机理**; 反应历程 | CNTERM 反应机理 (化工 2019); WP EXISTS (反应机制 -> it); courses 158 (10) vs 反应历程 57 (7) | – | high | 反应历程 also = path; keep it away from 反应进程 (finding 6) |
| intermediate | Ch. 10 | **中间体**; 中间产物 | CNTERM 中间体 (化工 2024); WP 反应中间体 (中间体, 中间产物, 中间物 -> it); courses 中间产物 77 (6; SCNU 57), 中间体 9 (5) | – | medium | |
| rate-determining step, slow step | 10.4 ("the slow step") | **速控步**; 决速步; 速率控制步骤 | WP 速率控制步骤 (决速步, 速控步 -> it); courses 速控步 51 (4), 控制步骤 11 (5), 决速步 7 (2), 速率控制步骤 7 (4), 速率决定步骤 6 (2); CNTERM empty | – | medium | 10.4 says "the slow step": 慢步骤 is the plain word (from memory, not verified) |
| steady-state approximation | Ch. 10 | **稳态近似** | courses 81 (6); 稳态法 10 (4); CNTERM 定态近似 (化学工程名词 1995) | – | medium | 定态 is "stationary state" in quantum mechanics; do not use it here |
| fast pre-equilibrium | 10.4 ("a fast equilibrium ahead of the slow step") | **快速平衡**; 平衡假设; 预平衡 | courses 快速平衡 19 (Nankai 11, SCNU 8), 平衡假设 43 (4; SCNU 34), 平衡态近似 2, 预平衡 0 | – | medium | "快速平衡近似" is the method's name (from memory, not verified) |
| half-life | opener | **半衰期** | CNTERM 半衰期; WP EXISTS; courses 128 (10) | – | high | No false friend (unlike Spanish "vida media"); also nuclear (carbon-14) and pharmacokinetics |
| collision | 10.4 | **碰撞** | WP EXISTS; courses 395 (10) | – | high | CNTERM's single hit 对冲 is neurology: ignore |
| collision theory | Ch. 10 | **碰撞理论** | CNTERM (生物物理 2018); WP EXISTS; courses 91 (9) | – | high | |
| collision frequency, cross section | Ch. 10 | **碰撞频率**; **碰撞截面** | courses 28 (5), 16 (4); CNTERM 碰撞截面 (化学名词 2016) | – | high | |
| steric factor | Ch. 10 | **方位因子**; 空间因子; 概率因子 | CNTERM 空间因子 (化学名词 2016); courses 概率因子 31 (one lineage), 方位因子 5 (4), 空间因子 4 (4) | – | medium | Three forms; decider |
| threshold energy | Ch. 10 | **阈能**; 临界能 | courses 45 (5), 临界能 9 (5); WP 阈能 -> 活化能; CNTERM 反应阈[值]能[量] (核科学 2024) | – | medium | |
| transition state | Ch. 10 | **过渡态** | CNTERM 过渡态 (化工 2024); WP EXISTS; courses 98 (10) vs 过渡状态 4 | – | high | |
| transition-state theory | Ch. 10 | **过渡态理论**; 活化络合物理论 | WP EXISTS; courses 70 (10); CNTERM 过渡状态理论 (冶金 2019) | – | high | |
| activated complex | Ch. 10 | **活化络合物**; 活化配合物 | CNTERM 活化络合物 (冶金 2019); courses 67 (5) vs 8 (3); WP MISSING | – | high | 配合物 is the current inorganic word; 络合物 survives in this fixed term |
| potential energy surface | Ch. 10 | **势能面** | CNTERM (化工 2024); WP EXISTS; courses 74 (6) | – | high | |
| reaction coordinate | Ch. 10 | **反应坐标** | CNTERM (化学名词 2016); WP EXISTS; courses 26 (5) | – | high | |
| progress of the reaction (axis label) | fig. 10.4 profile, alt text | **反应进程** | courses 9 (CTBU, SCNU, ZUST, PKU), e.g. "反应进程中每一点的势能"; WP MISSING | – | medium | Not 反应进度 (ξ) and not 反应历程; see finding 6 |
| barrier, energy barrier | 10.4 | **能垒**; 势垒; 能峰 | courses 17 (4), WHXB-2017 77; WP 能垒 -> 活化能; CNTERM 能障 (生物化学 2024) | – | medium | 势垒 is the physics word (tunneling); WP 势垒 -> 标量势 (another sense) |
| top of the barrier | fig. 10.4 profile label | **能垒顶部** / 能垒顶点 | no source; 势垒顶 1 (ZUST), 能峰 4 (3) | – | low | From memory, not verified; ask native reader |
| activation energy | 10.4 title, throughout | **活化能** | CNTERM 活化能 (农学 2025, definition "活化分子所必须越过的能垒"); WP EXISTS; courses 464 (15) | – | high | |
| forward / reverse activation energy | 10.4, fig. labels | **正反应活化能 / 逆反应活化能** | courses: 逆反应活化能 2 (scnu_ch4: "正反应活化能 … 逆反应活化能"); 正、逆反应的活化能 (DXHX, SCNU) | – | medium | |
| apparent (experimental) activation energy | Ch. 10 | **表观活化能**; 实验活化能 | CNTERM 表观活化能 (冶金 2019); courses 32 (6) and 48 (8) | – | high | |
| local activation energy (E_a at each T, IUPAC definition) | 10.4 | **（某温度下的）活化能**; 局部活化能 (coinage) | 0 hits for 局部活化能 / 瞬时活化能; courses do give the definition Ea = RT² dlnk/dT and call it "活化能的定义" (9 hits: SCNU, Nankai) | – | low | Coinage needed; a phrase like "该温度下的活化能" may serve (decider) |
| negative activation energy | 10.4, practice | **负活化能** | 0 course hits; from memory, not verified | – | low | |
| Arrhenius (name) | throughout | **阿伦尼乌斯**; 阿仑尼乌斯; 阿累尼乌斯; Arrhenius | see finding 1 | – | medium | Decider: CNTERM form with "(Arrhenius)" once? |
| Arrhenius equation | 10.4 | **阿伦尼乌斯方程**; 阿伦尼乌斯公式 | CNTERM 阿伦尼乌斯方程; WP EXISTS 阿伦尼乌斯方程 (…公式 -> it); courses …公式 54 vs …方程 5 | – | high (form) / open (方程 vs 公式) | finding 1 |
| Arrhenius plot | 10.4 title, fig. | **阿伦尼乌斯图**; "lnk 对 1/T 作图" | finding 8: no course noun; JoVE zh page title (search summary); CNTERM empty | – | low | A noun is needed for the section title; ask native reader |
| Arrhenius expression (evaluated k(T) of the Arrhenius form) | 10.4 | **阿伦尼乌斯表达式** / 阿伦尼乌斯式 | no source counted | – | low | From memory, not verified |
| pre-exponential factor | 10.4 | **指前因子** | CNTERM 指前因子 (农学 2025); courses 54 (11); WP MISSING; 指数前因子 0, 指前参量 0 | – | high | |
| frequency factor | 10.4 ("also called") | **频率因子** | CNTERM 频率因子 (海峡两岸化学工程 2017); courses 8 (5), e.g. "故又称为频率因子" (CTBU, SCNU) | – | high | The Chinese courses give the same "also called" |
| Boltzmann factor | 10.4 (the number between 0 and 1) | **玻尔兹曼因子** | CNTERM (物理学名词 2019); WP EXISTS | – | high | 10.4 never names it; for the decider only |
| Maxwell–Boltzmann distribution | 10.4 | **麦克斯韦–玻尔兹曼分布** | CNTERM "[麦克斯韦-]玻尔兹曼分布" (物理学名词 2019); WP EXISTS 麦克斯韦-玻尔兹曼分布 | – | high | "the tail of the distribution": 分布的高能尾部 (from memory) |
| energy profile | 10.4, fig. 3 | **能量剖面图**; 势能剖面图; 反应能量图 | finding 8: 势能剖面图 4 (one lineage); others 0; CNTERM empty | – | low | Ask native reader |
| forward / reverse reaction | 10.4 | **正反应 / 逆反应**; 正向反应 / 逆向反应 | CNTERM 正[向]反应 (化学名词 2016), 逆反应; courses 正反应 21, 逆反应 76, 正向 14, 逆向 10 | – | high | |
| reversible step; opposing reactions | 10.4 | **对峙反应**; 可逆反应; 对行反应 | CNTERM 对峙反应 (海峡两岸化学工程 2017), 可逆反应; courses 对峙反应 71 (8), 对行反应 5 (3), 可逆反应 21 (3) | – | high | 对峙反应 is the kinetics term; 可逆反应 the general one |
| parallel / consecutive reactions | 10.4 ("two paths side by side") | **平行反应**; **连串反应** / 连续反应 | CNTERM 平行反应, 连串反应 (冶金 2019); courses 77 (7); 连串 13 (6) vs 连续 56 (5; SCNU 36) | – | high | |
| chain reaction | Ch. 10 | **链反应** | WP EXISTS (连锁反应 -> it); courses 128 (9); CNTERM 链式反应 (电力/核电) | – | high | 链式反应 is the nuclear chain reaction |
| detailed balance | 10.4 derivation (forward = reverse rates at equilibrium) | **细致平衡**; 微观可逆性 | CNTERM 细致平衡, 微观可逆性 (物理学 2019); WP EXISTS 细致平衡; courses 微观可逆性 7 (6) | – | high | 10.4 does not name it |
| flash photolysis | Ch. 10 | **闪光光解** | CNTERM (物理学 2019); courses 3 (3) | – | high | |
| relaxation method | Ch. 10 | **弛豫法** | CNTERM (化学名词 2016); courses 7 (3) | – | high | |
| flow tube | 10.4 | **流动管**; 快速流动管 | search summary: 环境化学 2024 "大气压快速流动管"; CNTERM empty; courses 0 | – | low | |
| high-pressure limit | 10.4, practice | **高压极限** | CNTERM empty; courses 0; Chinese search returned only English pages | – | low | From memory, not verified; "高压极限速率常数" for k∞ |
| third body | Ch. 10 | **第三体** | PKU combustion 2 | – | medium | |
| Lindemann mechanism | Ch. 10 | **林德曼机理** | CNTERM (化学名词 2016); courses 林德曼 12 (4) | – | high | |
| recombination (of radicals) | 10.4 | **复合**; 自由基复合 | courses 复合 56 (8; generic), 自由基复合 4 (3); CNTERM's hit 重组 is agricultural genetics | – | medium | 重组 = genetic recombination: avoid |
| association (reverse of dissociation) | practice | **缔合**; 结合 | CNTERM 缔合反应 (化学名词 2016, inorganic); courses 0 | – | medium | |
| dissociation | 10.4, practice | **解离**; 离解 | GB 8-47 解离度 (degree of dissociation); CNTERM 解离 (生物化学 2024); WP EXISTS 离解 (解离 -> it); courses 解离 30 (6) vs 离解 21 (4) | 解离 (8-47) | high | Two forms for one notion; GB and CNTERM say 解离 |
| radical, free radical | 10.4 | **自由基** | CNTERM 自由基; WP EXISTS (游离基 -> it); courses 103 (8) | – | high | CNTERM "radical" alone returned 舌根 (linguistics): query the full term |
| catalyst | Ch. 10 | **催化剂** | CNTERM; WP; courses 204 (9) | – | high | |
| temperature coefficient (of k) | 10.4 solution ("forward temperature coefficient") | **温度系数** | CNTERM 温度系数 (化工 2021); courses 7 (4) | – | medium | |
| rule that rates double per 10 K | 10.4 misconception | **范霍夫近似规则** / 范特霍夫规则 | finding 7: SCNU, ZUST "范霍夫近似规律", XJU "范霍夫近似规则", XuetangX "经验范特霍夫规则" | – | medium | Chinese students know the rule by this name |
| amount concentration | 10.4 ("concentration units") | **浓度**; 物质的量浓度 | GB 8-13: "B 的浓度 = B 的物质的量浓度"; courses 浓度 579; WP 物质的量浓度 -> 体积莫耳浓度 (Taiwan form) | 物质的量浓度 (8-13) | high | |
| number concentration (molecule cm⁻³) | 10.4 units | **分子浓度**; 数密度 | GB 3102.8: "B 的分子浓度 = molecular concentration of B"; CNTERM 数密度 (化学名词 2016); WP EXISTS 数密度 | 分子浓度 | high | For the unit word "molecule": 分子 (cm³ 分子⁻¹ s⁻¹), a norms question |
| concentration units (rate constants in) | 10.4 derivation | **浓度单位** | plain phrase | – | medium | |
| endothermic / exothermic step | 10.4 | **吸热 / 放热** (吸热反应, 放热反应) | WP EXISTS both; courses 21 (4) and 26 (5) | – | high | CNTERM's 吸能/放能反应 are nuclear-physics terms |
| equilibrium constant in concentrations K_c | 10.4 derivation | **浓度平衡常数** K_c; 经验平衡常数 | courses 浓度平衡常数 2 (ZJU, ZUST), 经验平衡常数 2 (DXHX) | GB 8-30 notes list K_c among the "other equilibrium constants" | medium | |
| integrated form of the van 't Hoff equation | 10.4 | **范特霍夫等压方程的定积分式** | ZJU "范特霍夫(van'tHoff)等压方程式"; SCNU "定积分式" for Arrhenius | – | medium | |

## 4. Section 10.4 specific: data, fitting, graphs, chemistry, atmosphere

| English | Where | Candidate(s) | Evidence | GB 3102 | Strength | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| slope | 10.4 | **斜率** | WP EXISTS; courses 39 (8) | – | high | CNTERM hit 边坡 is geology (false hit) |
| intercept | 10.4 | **截距** | CNTERM 截距; WP EXISTS; courses 9 (6) | – | high | |
| straight line | 10.4 | **直线** | WP EXISTS; courses 74 (10) | – | high | |
| linearize / linearizing an equation | 10.4 Math note | **线性化**; 直线化 | WP EXISTS 线性化; CNTERM 线性化 (印刷: other sense); courses 线性化 1 (SDU), 直线化 1 (Nankai) | – | medium | |
| least-squares line, fit | 10.4, fig. 1 | **最小二乘法**; 最小二乘直线 / 最小二乘拟合 | CNTERM 最小二乘法 (测绘学 2020); WP EXISTS; courses 0 | – | high | "least-squares line" label: 最小二乘拟合直线 (decider) |
| fit (noun/verb) | 10.4 | **拟合** | CNTERM 曲线拟合 (冶金 2019); WP 拟合 -> 曲线拟合; PKU 2 | – | high | |
| unweighted / weighted fit | 10.4 | **不加权拟合 / 加权拟合**; 加权最小二乘法 | CNTERM 加权最小二乘法 (管理科学 2016); WP MISSING 加权最小二乘法 | – | medium | |
| variance, inverse variance (weight) | 10.4 | **方差**; **逆方差加权** | CNTERM 方差; WP EXISTS 方差 and 逆方差加权 | – | high | |
| uncertainty, stated uncertainty | 10.4 | **不确定度** | CNTERM 测量不确定度 (农学 2025); WP EXISTS 测量不确定度 (不确定度 -> it) | – | high | Metrology word; not 误差 (error) |
| relative uncertainty | 10.4, constants page | **相对不确定度**; 相对标准不确定度 | CNTERM 相对不确定度 (电力 2020), 相对标准不确定度 (机械 2021) | – | high | CODATA's column is "relative standard uncertainty" (from memory) |
| error bar | fig. 1, 2 | **误差棒**; 误差线 | CNTERM 误差棒 (天文学 2024); WP EXISTS 误差棒 (误差线 -> it) | – | high | |
| scatter (of the points about the line) | 10.4, fig. 1 long description | **离散**; 偏离直线约 …% | courses 分散 10 (4, other senses); WP 离散 is a disambiguation | – | low | Phrase-level; translator's choice |
| extrapolation | 10.4 | **外推** | CNTERM 外推 (物理学 2019); WP EXISTS; courses 0 | – | high | |
| measured value / measurement | 10.4, figs. | **测量值**; 实验值 | courses 实验值 29 (4); WP 测量值 -> 测量误差 | – | medium | |
| evaluated (data, expression, rate constant) | 10.4 | **评估的** / 推荐的 (表达式); 评估数据 | 0 hits; CNTERM empty for "evaluated data" | – | low | Kinetic data evaluations (IUPAC, JPL): ask native reader; from memory "评估值" |
| three-parameter expression, modified Arrhenius | 10.4, fig. 2 | **三参数表达式**; 修正的阿伦尼乌斯公式 | WHXB-2017 "改进Arrhenius" 5; WP lead 修正的阿伦尼乌斯 2; CNTERM empty | – | medium | 10.4 deliberately says "three-parameter expression"; 改进/修正 are attested names |
| inverse temperature 1/T, axis "Inverse temperature, 1000 K/T" | figs. 1, 2 | **温度的倒数**; 1000 K/T | 0 for 温度的倒数 / 倒数温度; courses write "1/T" (32, 9 inst.) | – | low | Axis label proposal: "温度倒数，1000 K/T" (decider) |
| thermodynamic (absolute) temperature | 10.4 | **热力学温度**; 绝对温度 | GB 3102.4 热力学温度; CNTERM 热力学温度; WP EXISTS (绝对温度 -> 开尔文); courses 2 vs 绝对温度 11 (SCNU 9) | 热力学温度 (4-1) | high | "absolute temperature" in 10.4 -> 热力学温度 |
| nominal temperature | 10.4 | **标称温度**; 名义温度 | 0 hits; from memory, not verified | – | low | |
| consistency check | 10.4 | **一致性检验** | CNTERM 一致性检验 (计算机 2018); WP MISSING | – | medium | |
| schematic, not to scale | fig. 3 caption | **示意图，未按比例绘制** | WP EXISTS 示意图; courses 20 (5) | – | medium | |
| rule of thumb | 10.4 | **经验规则**; 经验法则 | WP EXISTS 经验法则; courses 经验规则 5 (2), 经验规律 4 (2) | – | medium | |
| fractional rise per kelvin | 10.4, practice | **每开尔文的相对增加率** | no source; "变化率" 9 (4) | – | low | Phrase-level |
| room temperature | 10.4 | **室温** | CNTERM 室温 (cross-strait biochem 2010); WP 室温 -> 常温; courses 14 (5) | – | high | |
| ice bath | practice | **冰浴**; 冰水浴 | CNTERM 冰浴 (cross-strait chem. eng. 2017); WP EXISTS 冰浴; HSTC 1 | – | high | |
| flame | challenge | **火焰** | PKU combustion 4 | – | high | |
| gas canister (methane supply) | 10.4, fig. 1, practice | **气瓶**; 钢瓶 | WP EXISTS 气瓶; CNTERM empty; courses 0 | – | medium | Spanish lesson: name by function; 气瓶 is the lab gas cylinder (from memory, not verified that 钢瓶 is the lab word); "canister A/B": 气瓶 A / B |
| hydroxyl radical, OH | 10.4 | **羟基自由基**; 羟自由基; OH 自由基 | CNTERM 羟自由基 (生物化学 2024); WP EXISTS 羟自由基 (羟基自由基, 氢氧自由基 -> it); research titles "OH自由基与烷烃反应动力学研究" (CJAC, search summary) | – | medium | Three forms; atmospheric papers write "OH自由基" (search summary); decider |
| methane | 10.4 | **甲烷** | CNTERM; WP; courses 12 (4) | – | high | |
| methyl radical | 10.4 equation | **甲基自由基** | WP MISSING; from memory | – | medium | |
| hydrogen-atom abstraction ("pulls a hydrogen atom off methane") | 10.4 | **夺氢**; 氢提取 | WHXB-2017 "氢提取反应" (氢提取 31); 夺氢 from memory | – | medium | Phrase-level in 10.4 |
| nitric oxide NO | 10.4, practice | **一氧化氮** | CNTERM (生理学 2020); WP EXISTS; courses 2 | – | high | |
| nitrogen dioxide | 10.4 | **二氧化氮** | CNTERM (大气科学名词 2009); WP EXISTS | – | high | |
| dinitrogen tetroxide | 10.4 | **四氧化二氮** | WP EXISTS | – | high | |
| dinitrogen pentoxide | practice | **五氧化二氮** | CNTERM (cross-strait atmospheric 2020); WP EXISTS; courses 4 (3) | – | high | |
| nitrate radical NO₃ | 10.4, practice | **三氧化氮**; NO₃ 自由基; 硝酸根自由基 | WP EXISTS 三氧化氮; others: search summary only | – | medium | |
| ozone | 10.4 | **臭氧** | CNTERM; WP; courses 29 (3) | – | high | |
| dimerization | preface | **二聚**; 二聚化 | CNTERM 二聚化 (物理学 2019); WP 二聚 -> 二聚体; courses 二聚 7 (5) | – | high | |
| oxidation of nitric oxide | practice | **一氧化氮的氧化** | 氧化 60 (8) | – | high | |
| smog (practice item id only) | practice id | **（光化学）烟雾** | CNTERM 光化学烟雾 (地质学 2026); WP 光化学烟雾 | – | high | Only in a label, not printed |
| amoxicillin | opener | **阿莫西林** | CNTERM (感染病学 2019); WP EXISTS | – | high | |
| carbon-14 | opener | **碳-14**; ¹⁴C | WP EXISTS 碳-14 (碳14 -> it); courses 14C 9 (3) | – | high | |
| charcoal | opener | **木炭** | WP EXISTS 木炭; CNTERM gave 活性炭 (activated carbon: wrong) | – | high | |
| troposphere, upper troposphere | 10.4 practice box | **对流层**; **对流层上层** / 对流层上部 | CNTERM 对流层 (林学 2016), 对流层上层 (cross-strait atmospheric 2020); WP EXISTS 对流层; ZJU 3 | – | high | |
| parcel of air | 10.4 practice box | **气块** | CNTERM 气块 (大气科学名词 2009, 动力气象学) | – | high | WP has 气团 = air mass, a different notion |
| climate model | 10.4 | **气候模式**; 气候模型 | CNTERM 气候模式 (草学 2022); WP EXISTS 气候模型 | – | medium | Meteorology uses 模式 for numerical models (from memory, not verified); decider |
| air-quality model | 10.4 | **空气质量模式** / 空气质量模型 | CNTERM empty; WP MISSING | – | low | Follow the climate-model choice |
| the reaction that removes methane from the air | opener | 去除大气甲烷的反应 | phrase-level | – | – | |

## 5. Thermodynamics and mathematics that 10.4 and the opener refer back to

| English | Where | Candidate(s) | Evidence | GB 3102 | Strength | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| ideal gas | opener, 10.4 | **理想气体** | CNTERM; WP; courses 57 (8) | – | high | |
| ideal gas law | opener | **理想气体状态方程**; 理想气体定律 | WP EXISTS 理想气体状态方程 (…定律 -> it); courses 7 (3) vs 0; CNTERM 理想气体定律 (物理学 2019) | GB 8-36 "理想气体定律" in the definition of R | high | Chemistry teaching: 状态方程 |
| distribution of molecular speeds | opener | **分子速率分布** / 麦克斯韦速率分布 | 速率分布 3 (SDU); from memory | – | medium | |
| extent of reaction | opener | **反应进度** | GB 8-29 反应进度; WP EXISTS; courses 20 (6); CNTERM 化学反应进度 (冶金 2019) | 反应进度 (8-29) | high | Not 反应进程 (finding 6) |
| reaction enthalpy, standard reaction enthalpy Δ_rH° | opener, 10.4 | **标准摩尔反应焓**; 反应焓 | ZUST 5 + ZJU 1 (标准摩尔反应焓); 反应焓 13 (3); 反应热 49 (8); WP EXISTS 反应焓 | GB 8-7.2 摩尔焓 | high | Chinese physical chemistry names Δ_rH_m° 标准摩尔反应焓 (ZUST syllabus); 反应热 is general chemistry |
| internal energy | opener | **热力学能**; 内能 | finding 5 | 热力学能 (GB 3102.4; 8-7.1) | high | Name 内能 once |
| standard reaction internal energy Δ_rU° | 10.4 | **标准摩尔反应热力学能** | built on GB pattern; DXHX "反应的摩尔热力学能变 ΔrUm"; 0 exact hits | – | medium | |
| enthalpy of formation | 10.4 ("from the enthalpies of formation") | **标准摩尔生成焓**; 生成焓 | WP EXISTS 标准摩尔生成焓; courses 16 (4), 生成焓 26 (4); CNTERM 标准生成焓 (物理学 2019) | – | high | |
| enthalpy of vaporization Δ_vap H | 10.4 | **摩尔蒸发焓**; 汽化焓; 气化焓 | CNTERM 气化焓 (冶金 2019); WP 汽化热 (汽化焓 -> it); courses 0; 摩尔蒸发焓 from memory | – | low | Three spellings (蒸发 / 汽化 / 气化); ask native reader |
| vapor pressure | 10.4 | **蒸气压**; 饱和蒸气压 | CNTERM 蒸气压 (麻醉学 2024); WP EXISTS; courses 3 (2) | – | high | 蒸汽 (steam) is a false friend of 蒸气 (vapor); 蒸汽压 1 (ZUST) |
| equilibrium constant | opener, 10.4 | **平衡常数** | CNTERM; WP; courses 113 (9) | – | high | |
| thermodynamic equilibrium constant K (activities) | 10.4 derivation | **标准平衡常数** K°; 热力学平衡常数 | GB 8-30 标准平衡常数; CNTERM 标准平衡常数 (化工 2019); courses 29 (4) vs 1 | 标准平衡常数 (8-30) | high | 10.4 says "the thermodynamic K": 标准平衡常数 |
| van 't Hoff equation | opener, 10.4 | **范特霍夫方程**; 范特霍夫等压方程 | WP EXISTS 范特霍夫方程 (范托夫方程 -> it); ZJU 范特霍夫等压方程 2; Nankai 范特霍夫方程 1; CNTERM 范托夫方程式 (cross-strait chem. eng. 2017); 范霍夫 8 (SCNU, ZUST, XJU) | – | high | finding 7: not 范特霍夫等温方程 |
| ion product of water K_w | opener | **水的离子积** | WP MISSING; courses 0; from memory, not verified | – | low | |
| activity | 10.4 | **活度** | GB 8-23 活度 / 相对活度; CNTERM 活度; courses 27 (4); WP 活度 -> 活性度 (Taiwan form) | 活度 (8-23) | high | |
| standard concentration c° | 10.4 | **标准浓度** | CNTERM (化学名词 2016, 化学热力学); GB 8-23 note "c° 为标准浓度" | named in 8-23 | high | |
| standard pressure p° | 10.4, constants | **标准压力** | CNTERM (化学名词 2016); GB 8-21 note, "通常选择为 100 kPa" | named in 8-21 | high | 标准压力, not 标准压强 |
| standard state | 10.4 | **标准态** | CNTERM 标准态 (化工 2019); courses 46 (6); WP 标准状态 | – | high | |
| dilute solution | 10.4 | **稀溶液** | courses 19 (5); GB 8-23 "稀薄液体溶液" | – | high | |
| stoichiometric number; Δν_g | 10.4 | **化学计量数**; 气体物质的化学计量数之和 | GB 8-27 "B 的化学计量数" | 化学计量数 (8-27) | high | |
| natural logarithm | 10.4 | **自然对数** | CNTERM (数学 1993); WP; XuetangX 1 | – | high | |
| logarithm of a product / ratio | 10.4 Math notes | **积的对数 / 比的对数** | phrase-level | – | – | |
| exponential (function) | 10.4 | **指数函数**; 指数项 | CNTERM 指数函数 (数学 1993); courses 指数项 8 | – | high | "the exponential factor" -> 指数因子 / 指数项 |
| exponent | 10.4 | **指数** | courses 51 | – | high | |
| derivative | 10.4 | **导数** | WP EXISTS; courses 4 (2) | – | high | False friend: CNTERM's "derivative" hit 衍生物 is a chemical derivative |
| differentiate with respect to T | 10.4 | **对 T 求导** | PKU 2; 微分 114 | – | high | |
| chain rule | 10.4 Math note | **链式法则** | CNTERM (数学 1993); WP EXISTS | – | high | |
| common denominator | practice | **通分**; 公分母 | CNTERM 公分母 (数学 1993); courses 通分 3 (2) | – | high | "write over a common denominator" -> 通分 |
| separating variables | opener | **分离变量** | WP 分离变量 -> 分离变数法 (Taiwan-style title); CNTERM empty | – | medium | |
| pure number, dimensionless | 10.4 | **纯数**; 量纲一的量 | GB 3102.8 intro "量纲一的量"; WP 无量纲量; SCNU 纯数 1 | 量纲一的量 (GB) | high | GB avoids 无量纲 |
| calculus | preface | **微积分** | CNTERM 微积分[学] (数学 1993); WP 微积分 -> 微积分学 | – | high | |
| estimate (the art of the estimate) | preface | **估算** | courses 34 (7) | – | high | |

## 6. Constants page: names as GB 3102 writes them, and what else is in use

Column 3 is the national-standard form (opened). Column 4 lists other evidence. The constants page has 34 rows in
three tables plus headers; the quantity/unit column is symbolic and needs no words.

| English (constants page) | Candidate(s) | GB 3102 name (opened) | Other evidence | Strength | Notes |
| --- | --- | --- | --- | --- | --- |
| Physical constants (page title) | **物理常量**; 物理常数; 基本物理常数 | – (GB uses both 常数 and 常量) | WP EXISTS 物理常数, zh-cn heading 物理常量 (page read); CNTERM: CNTERM 物理常量, 基本物理常量 (物理学名词 2019) | high | finding 3 |
| Constant / Quantity/unit / CODATA 2022 value / Relative uncertainty / In this book (column heads) | **常量 / 量/单位 / CODATA 2022 值 / 相对标准不确定度 / 本书取值** | – | CNTERM 相对标准不确定度 (机械 2021) | medium | |
| Caesium-133 hyperfine frequency Δν_Cs | **铯-133 超精细跃迁频率** | GB 3102.9 9-23 has "超精细结构量子数" only | WP 铯-133 -> 铯的同位素; search summaries (Sohu, 2018) "铯-133超精细跃迁频率" | low | Chinese SI brochure text not found |
| Speed of light in vacuum c | **真空中的光速** | GB 3102.6 and 3102.5: "电磁波在真空中的[传播]速度"; GB 3102.5 prose "式中 c 是真空中的光速" | WP 光速 (真空中光速 -> it); WP 物理常数 table "真空光速" (page read); CNTERM: CNTERM empty | high | |
| Planck constant h | **普朗克常量**; 普朗克常数 | **普朗克常量** (GB 9-7) | WP EXISTS 普朗克常数 (…常量 -> it); CNTERM: CNTERM 普朗克常量 (物理学名词 2019) | high | |
| Elementary charge e | **元电荷** | **元电荷** (GB 8-43, 9-6) | WP 元电荷 -> 基本电荷; CNTERM: CNTERM 元电荷 (物理学名词 2019) | high | |
| Boltzmann constant k_B | **玻尔兹曼常量**; 玻尔兹曼常数; 玻耳兹曼常数 | **玻耳兹曼常数** (GB 8-37) | WP 玻尔兹曼常数 -> 波兹曼常数 (Taiwan form); courses 玻尔兹曼常数 2; CNTERM: CNTERM 玻尔兹曼常数 (冶金学名词 2019) | high | 耳/尔 and 常数/常量 both differ from GB |
| Avogadro constant N_A | **阿伏伽德罗常量**; 阿伏加德罗常数 | **阿伏加德罗常数** (GB 8-4) | WP EXISTS 阿伏伽德罗常数 (…常量, 阿伏加德罗常数 -> it); courses 阿伏加德罗常数 2 (PKU, SCNU); CNTERM: CNTERM 阿伏加德罗常数 (呼吸病学名词 2018) | high | 伽/加 differ |
| Luminous efficacy K_cd | **发光效能**; 光视效能 | **光视效能** (GB 3102.6, with 683 lm/W in a note) | WP EXISTS 光视效能 (发光效率, 发光效能 -> it); search summary of 2019 SI news: 发光效能; CNTERM: CNTERM 光视效能 (物理学名词 2019) | high | |
| Reduced Planck constant ħ | **约化普朗克常量** | GB 9-7 note: ħ = h/2π, unnamed | WP 约化普朗克常数 -> 普朗克常数; WP table "约化普朗克常数" (page read); CNTERM: CNTERM empty | medium | |
| Gas constant R | **摩尔气体常数**; 气体常数 | **摩尔气体常数** (GB 8-36) | WP EXISTS 气体常数 (摩尔气体常数, 理想气体常数 -> it); courses 气体常数 12 (incl. 摩尔气体常数 3: XuetangX, ZJU, ZUST); CNTERM: CNTERM 摩尔气体常数 (化学名词 2016), 气体常数 (电力 2020) | high | |
| Faraday constant F | **法拉第常数**; 法拉第常量 | **法拉第常数** (GB 8-45) | WP EXISTS 法拉第常数; CNTERM: CNTERM 法拉第常数 (化工名词 2023) | high | |
| Electron mass m_e | **电子质量** | **电子[静]质量** (GB 9-5.1) | WP EXISTS 电子质量; CNTERM: CNTERM empty | high | |
| Proton mass m_p | **质子质量** | **质子[静]质量** (GB 9-5.2) | WP 质子质量 -> 质子 | high | |
| Atomic mass constant m_u | **原子质量常量** | **原子质量常量** (GB 9-4.2; also GB 8-31 note) | WP 原子质量常量 -> 道尔顿 (单位); CNTERM: CNTERM 原子质量常量 (化学名词 2016) | high | |
| Vacuum permittivity ε₀ | **真空电容率**; 真空介电常量 / 常数; 电常数 | **真空介电常数（真空电容率）** (GB 3102.5), note: ISO/IEC also "电常数" | WP EXISTS 真空电容率 (真空介电常数 -> it); CNTERM: CNTERM 真空电容率 (物理学名词 2019; 'vacuum permittivity' and 'electric constant' empty) | high | |
| Bohr radius a₀ | **玻尔半径** | **玻尔半径** (GB 9-8) | WP EXISTS; CNTERM: CNTERM 玻尔半径 (物理学名词 2019) | high | |
| Hartree energy E_h | **哈特里能量** | **哈特里能[量]** (GB 9-10) | WP EXISTS 哈特里能量; CNTERM: CNTERM 哈特里能量 (物理学名词 2019) | high | |
| Rydberg constant R_∞ | **里德伯常量** | **里德伯常量** (GB 9-9) | WP EXISTS 里德伯常量 (…常数 -> it); WP table "里德伯常量"; CNTERM: CNTERM 里德伯常量 (物理学名词 2019) | high | |
| Fine-structure constant α | **精细结构常数** | **精细结构常数** (GB 9-26) | WP EXISTS; CNTERM: CNTERM 精细结构常数 (天文学名词 2024) | high | Dimensionless: 常数 by the WP rule too |
| Bohr magneton μ_B | **玻尔磁子** | **玻尔磁子** (GB 9-11.2) | WP EXISTS; CNTERM: CNTERM 玻尔磁子 (物理学名词 2019) | high | |
| Electron g-factor g_e | **电子 g 因子** | **原子或电子的 g 因数** (GB 9-13.1; "也称为 g 值或朗德因数") | WP EXISTS g因子, 朗德g因子; CNTERM: CNTERM g 因子 (物理学名词 2019; 'electron g-factor' empty) | medium | GB says 因数, WP and physics say 因子 |
| Combinations at T = 298.15 K (header) | **T = 298.15 K 时的组合量** | – | – | low | |
| Molar thermal energy RT | **摩尔热能** RT | – | 0 sources; WP 热能 is "thermal energy" generally | low | Coinage, as in English |
| Thermal energy per molecule k_BT | **每个分子的热能** | – | – | low | |
| The same in electron volts | **以电子伏表示** | GB 3100 table 6: 电子伏 (eV) | – | medium | |
| Thermal voltage RT/F | **热电压** | – | WP 热电压 -> 波兹曼常数 (redirect); CNTERM: CNTERM empty | medium | |
| Energy per tenfold change in K, RT ln 10 | **K 每变化十倍对应的能量** | – | – | low | Phrase-level |
| Thermal energy as a wavenumber | **以波数表示的热能** | GB 3102.6: 波数 (= 波率, repetency) | WP 波数 | high (波数) | |
| Ideal-gas molar volume, p° = 1 bar | **理想气体摩尔体积（p° = 100 kPa）** | GB 8-6 摩尔体积 (note: V_m,0 at 273.15 K and 101.325 kPa) | WP EXISTS 摩尔体积 | high | finding 9: bar is not a legal unit |
| Conversions (header) | **换算** | GB tables: "换算因数" | – | high | GB says 换算因数, not 换算因子 |
| Electron volt as a molar energy | **电子伏对应的摩尔能量** | – | – | low | |
| Molar energy per wavenumber | **单位波数对应的摩尔能量** | – | – | low | |
| Photon energy times wavelength | **光子能量与波长之积** | – | WP 光子, 波长 | medium | |
| Second radiation constant c₂ | **第二辐射常量** | **第二辐射常量** (GB 3102.6) | CNTERM: CNTERM empty | high | |
| Hartree energy in electron volts / as a molar energy | **以电子伏 / 摩尔能量表示的哈特里能量** | – | – | medium | |
| Standard atmosphere atm | **标准大气压** | not in GB 3100 (no legal unit) | WP EXISTS 标准大气压; CNTERM's hit 标准大气 (machinery 2013) is the model atmosphere, another notion | medium | finding 9 |
| exact | **精确值**; 准确值 | GB 3102 intro: "数值后用括号加注'准确值'字样" (page read, GB 3102.8 p. 2) | WP 精确 -> 测量精度 | high (准确值) | The standard's own word is 准确值 |
| "An ellipsis means that its digits continue" | 省略号表示数字未完 | – | – | – | Phrase-level |
| using values recommended by CODATA | **CODATA 推荐值** | – | WP 科学技术数据委员会 | medium | |

## 7. Units as GB 3100/3102 write them

GB tables give the full name with the optional part in brackets: the short form drops the bracketed part
(焦[耳] -> 焦). Source: zh.wikisource transcriptions of GB 3100, 3102.1, .4, .5, .6, .8 (opened, name pairs extracted)
and GB 3102.9 (scan read).

| Unit | GB name (opened) | Where in GB | WP | Notes |
| --- | --- | --- | --- | --- |
| kelvin | **开[尔文]** | 3102.4 | EXISTS 开尔文 | CNTERM 开[尔文] (计量学名词 2015) |
| joule | **焦[耳]** | 3102.4, 3102.8 (焦[耳]每摩[尔]) | EXISTS 焦耳 | |
| kilojoule per mole | **千焦每摩** (千焦[耳]每摩[尔]) | pattern of 8-17.a | – | |
| mole | **摩[尔]** | 3102.8 | EXISTS 摩尔 (单位) | |
| joule per kelvin per mole | **焦[耳]每摩[尔]开[尔文]** | 3102.8 (8-36 units) | – | |
| second, minute | **秒, 分** | 3102.1; 3100 table 6 | 分钟 EXISTS | 分 is the legal name; 分钟 colloquial |
| liter | **升** (L) | 3102.1, 3100 table 6 | EXISTS | Legal non-SI unit |
| bar | **巴** (bar) | 3100 remark only | MISSING 巴 (单位) | Not a legal unit (finding 9); CNTERM's 棒料 is a machining sense |
| standard atmosphere | 标准大气压 (atm) | not listed | EXISTS | Not a legal unit |
| electronvolt | **电子伏** (eV) | 3100 table 6 | 电子伏 -> 电子伏特 | GB short name 电子伏; CNTERM 电子伏[特] (电力 2020) |
| hertz | **赫[兹]** | 3102.5, 3102.6 | EXISTS | |
| coulomb | **库[仑]** | 3102.5, 3102.9 | EXISTS | |
| lumen per watt | **流[明]每瓦[特]** | 3102.6 | – | |
| farad per meter | **法[拉]每米** | 3102.5 | – | |
| meter, centimeter, nanometer, micrometer | **米, 厘米, 纳米, 微米** | 3102.1 (米) | EXISTS 米 (单位), 微米 | |
| kilogram | **千克** | 3102.8, 3102.9 | EXISTS (公斤 -> it) | 公斤 is colloquial |
| tesla | **特[斯拉]** | 3102.5 | DISAMBIG 特斯拉 | |
| volt | **伏[特]** | 3102.5 | EXISTS | |
| joule second | **焦[耳]秒** | 3102.9 (9-7.a) | – | |
| per meter (m⁻¹) | **每米** | 3102.9 (9-9.a) | – | |
| percent | **百分之 …** / % | – | 百分之 -> 百分比 | Norms question |
| molecule (as a unit word in cm³ molecule⁻¹ s⁻¹) | **分子** | GB 3102.8 8-2 "分子或其他基本单元数" | – | Norms question: Chinese papers write cm³·molecule⁻¹·s⁻¹ in Latin (search summaries show "cm³/(molecule·s)") |

## 8. Front matter and book apparatus

| English | Where | Candidate(s) | Evidence | Strength | Notes |
| --- | --- | --- | --- | --- | --- |
| Physical Chemistry (title) | title | **物理化学** | CNTERM 物理化学 (材料科学 2011); WP EXISTS | high | |
| A living, adaptable textbook | title | 一本持续更新、可自由改编的教科书 | phrase-level | – | Decider/translator |
| thermodynamics | preface | **热力学** | CNTERM; WP | high | |
| kinetics (as part of the course) | preface | **动力学** / 化学动力学 | see section 3 | high | |
| quantum mechanics | preface | **量子力学** | CNTERM (物理学 2019); WP | high | Chinese pchem courses say 量子化学 / 结构化学 for the second semester (from memory, not verified) |
| spectroscopy | preface | **光谱学**; 波谱学 | CNTERM 光谱学 (天文学 2024); WP EXISTS 光谱学 (波谱学 -> NMR article) | high | |
| statistical mechanics | preface | **统计力学**; 统计热力学 | CNTERM both (物理学 2019; 化工 2024); WP 统计力学 (统计热力学 -> it) | high | Chinese physical chemistry courses call the chapter 统计热力学 (from memory, not verified) |
| undergraduate course, two-semester | preface | 本科, 两学期课程 | WP 学期 | high | |
| general chemistry | preface, 10.4 | **普通化学**; 大学化学; 无机化学 | ZJU's course is "普通化学"; XuetangX "大学化学Ⅰ"; WP 普通化学 MISSING, 无机化学 EXISTS | medium | In China the first-year course is often 无机化学 or 大学化学 (from memory); decider |
| calculus, introductory physics | preface | **微积分**, **大学物理** | CNTERM 微积分 | medium | 大学物理 from memory |
| chemistry, biochemistry, chemical engineering | preface | **化学, 生物化学, 化学工程** | CNTERM all; WP | high | |
| Math note | box | 数学注释 / 数学小贴士 | no source | low | Box names: the decider's strings glossary; avoid any Chinese Atkins box names (not checked, commercial) |
| Why it matters / Before you start / Key idea | opener, sections | 为什么重要 / 学习准备 / 要点 | no source | low | As above |
| Worked example / Method / Answer / Your turn | 10.4 | 例题 / 思路 / 解答 / 试一试 | no source; 例题 common (from memory) | low | As above |
| Derivation / Common misconception / In practice / A look back | 10.4, preface | 推导 / 常见误区 / 实际应用 / 回顾 | no source | low | As above |
| Practice / Challenges / Solutions | 10.4 | 练习 / 挑战题 / 解答 | no source | low | As above |
| copyright | copyright page | **版权** | – | high | |
| Creative Commons Attribution 4.0 International License | copyright | **知识共享 署名 4.0 协议国际版 (CC BY 4.0)** | CC deed zh-hans (page read): heading "署名 4.0 协议国际版", "署名", "共享", "演绎", "许可协议"; WP EXISTS 知识共享 | high | Use the deed's words for share/adapt/credit |
| MIT License | copyright | **MIT 许可证** | WP MIT许可证 (redirect to the traditional-form title) | high | |
| repository | copyright, instructors | **存储库**; 仓库 | GitHub Docs zh (page read): mostly 存储库, sometimes 仓库 | high | |
| fork | instructors | **复刻**; 派生 | GitHub Docs zh (page read): 复刻 and 派生 both | medium | |
| pull request | instructors | **拉取请求** | GitHub Docs zh (page read) | high | |
| issues, issue list | copyright, instructors | **议题**; 问题 | GitHub Docs zh (page read): title "关于问题", also 议题 | medium | 问题 is ambiguous in running text |
| Corrections and suggestions | copyright | 勘误与建议 | phrase-level | – | |
| online edition (HTML) | copyright | **在线版（HTML）** | – | medium | |
| suggested citation | copyright | **建议引用格式** | WP MISSING; from memory | low | |
| DOI | copyright | **DOI** (数字对象标识符) | WP 数字对象标识符 -> DOI | high | Keep DOI |
| Zenodo | copyright | **Zenodo** | WP MISSING | high | Keep in Latin script |
| accessibility | copyright, preface | **无障碍** | WCAG 2.1 authorized Chinese translation (page read): "Web内容无障碍指南"; WP 无障碍 -> 无障碍环境; CNTERM's hit 通达性 is economics | high | |
| WCAG 2.1 level AA | copyright | **Web内容无障碍指南 (WCAG) 2.1 AA 级** | W3C authorized translation (page read): title, "AA 级" | high | |
| screen reader | preface | **屏幕阅读器** | WCAG zh (page read); WP 屏幕阅读器 -> 萤幕阅读器 (Taiwan) | high | |
| alt text, text description | preface | **替代文本** | WCAG zh (page read) "替代文本" in SC 1.1.1, glossary "文本替代"; WP 替代文本 -> Alt属性 | high | |
| reflow (to a 320-pixel screen) | copyright, instructors | **重排**; 重新排列 | WCAG zh renders SC 1.4.10 as "反复滚动" (as reported by the page reader; looks odd, recheck); CNTERM 回流 (electronics: other sense) | low | Ask native reader |
| tagged PDF, PDF/UA-2, MathML | copyright, preface | **带标签的 PDF**; PDF/UA-2; MathML | WP EXISTS 数学标记语言 | medium | Keep standards in Latin script |
| color-vision deficiency | preface | **色觉缺陷**; 色觉异常 | WP 色盲 (色觉缺陷, 色觉异常 -> it) | medium | |
| language model, large language model | copyright, authors | **语言模型**, **大语言模型** | WP EXISTS 大型语言模型 (大语言模型 -> it) | high | 大模型 is the colloquial word (from memory) |
| AI agent(s) | preface, instructors | **智能体** | WP 智能体 -> 智能代理; CNTERM: CNTERM 智能体 (管理科学 2016) | medium | |
| token (LLM) | authors | **词元**; token | CNTERM 词元 (计算机科学技术名词 2026, 人工智能); WP EXISTS 词元; news reports of a 2026-03-25 CNTERM notice recommending 词元 (search summaries) | high | Industry still writes "token" (search summaries) |
| parameter count | authors | **参数量** | WP MISSING; from memory | low | |
| generative image model | copyright | **生成式图像模型** | WP 生成式人工智能 | medium | |
| script, source files, build | copyright, instructors | **脚本**, **源文件**, **构建** | WP 脚本 (disambig) | medium | |
| typeset | copyright | **排版** | WP EXISTS | high | |
| specification, rule files | preface, instructors | **规范**, **规则文件** | – | low | |
| checker, editor, writer (agent roles) | preface, instructors | **检查者**, **编辑**, **撰写者** | – | low | Decider |
| editor-in-chief | (not printed) | 主编 | – | – | |
| registry (data registry) | preface, instructors | **数据登记库** / 数据注册表 | – | low | Coinage |
| page budget | preface | 页数预算 | – | low | |
| reply letter | copyright, preface | **答复信** / 回复函 | – | low | |
| independent review (by ChatGPT) | copyright | **独立评审** | – | medium | |
| chemical waves, spiral wave | copyright (cover) | **化学波**, **螺旋波** | CNTERM 化学波 (自然辩证法 2024), 螺旋波 (cross-strait atmospheric 2020) | high | |
| Krischer–Eiswirth–Ertl model | copyright | Krischer–Eiswirth–Ertl 模型 | – | medium | Names in Latin script (WP has 格哈德·埃特尔 for Ertl) |
| oxidation of carbon monoxide on platinum (110) | copyright | **一氧化碳在铂 (110) 表面上的氧化** | – | high | |
| oxygen coverage | copyright | **氧覆盖度** | WP EXISTS 覆盖度; CNTERM's 报道 is journalism | high | |
| numerical simulation | copyright | **数值模拟** | CNTERM (物理学 2019); WP -> 计算机模拟 | high | |
| self-organization, complexity | authors | **自组织**, **复杂性** | CNTERM 自组织 (自然辩证法 2024); WP 自组织 -> 自我组织 | high | |
| reaction–diffusion, fluid flow, pattern | authors | **反应–扩散**, **流体流动**, **斑图** | WP MISSING 反应扩散系统; from memory: 斑图 is the Chinese nonlinear-science word for pattern | low | Ask native reader (Steinbock's field) |
| mathematical modeling, computation | authors | **数学建模**, **计算** | – | medium | |
| biophysics, materials science | authors | **生物物理学**, **材料科学** | – | high | |
| University of Göttingen | authors | **哥廷根大学** | WP EXISTS | high | |
| Dr. rer. nat. | authors | 自然科学博士 (Dr. rer. nat.) | from memory | low | |
| Max-Planck-Institut für Ernährungsphysiologie, Dortmund | authors | **马克斯·普朗克营养生理学研究所** | WP EXISTS 马克斯·普朗克学会; institute (now Molecular Physiology) has no zh article found | low | Coinage from the parts |
| Florida State University | authors | **佛罗里达州立大学** | WP EXISTS | high | |
| Cottrell Family Professor of Chemistry | authors | Cottrell 家族化学讲席教授 | from memory (讲席教授 = endowed chair) | low | |
| Fellow of the AAAS | authors | **美国科学促进会会士** | WP EXISTS 美国科学促进会 | medium | 会士 from memory |
| Bessel Research Award | authors | **贝塞尔研究奖** (洪堡基金会) | English pages only (search summary) | low | |
| Anthropic, Claude Opus 5.5, ChatGPT, OpenAI | copyright, authors | keep Latin names | WP EXISTS Anthropic, ChatGPT, OpenAI, Claude (语言模型) | high | |
| NIST Chemistry WebBook | preface | **NIST Chemistry WebBook**（美国国家标准与技术研究院） | WP 美国国家标准与技术研究院 -> 国家标准技术研究所 | medium | |
| IUPAC | 10.4 | **国际纯粹与应用化学联合会（IUPAC）** | WP: 国际纯粹与应用化学联合会 -> 国际纯化学和应用化学联合会 (the article title) | medium | Two Chinese names; IUPAC alone is common (from memory) |
| CODATA | constants | **CODATA**（科学技术数据委员会） | WP EXISTS 科学技术数据委员会 | high | |
| semester, chapter, section | preface | 学期, 章, 节 | – | high | |
| Tallahassee, Florida | preface | 佛罗里达州塔拉哈西 | from memory | medium | |

## 9. Sources opened

Course texts (counted; CJK characters in parentheses):

| Key | Institution | Files | What it is |
| --- | --- | --- | --- |
| SCNU | South China Normal University (moodle.scnu.edu.cn) | scnu_k1–k5 (25,700), scnu_11, scnu_11b, scnu_12 (18,800), scnu_ch4 (14,100), scnu_hw3 (1,500) | 物理化学(下) 电子教案, chapters 11–12; general chemistry ch. 4; exercise key |
| ZUST | Zhejiang Univ. of Science and Technology (zlq.zust.edu.cn) | zust10, zust11, zust_gen3, zust_sylA (23,300) | teaching plans ch. 10–11, general chemistry ch. 3, syllabus |
| CTBU | Chongqing Technology and Business Univ. (eol.ctbu.edu.cn) | ctbu12 (7,300) | 物理化学电子教案 ch. 12 (same text as scnu_12) |
| Nankai | Nankai University (struchem.nankai.edu.cn) | nankai9 (7,200), nankai10_6 (1,200) | physical chemistry ch. 9 kinetics; 10-6 |
| BUCT | Beijing Univ. of Chemical Technology (course.buct.edu.cn) | buct9 (.pptx, 4,000) | ch. 9 kinetics |
| XJU | Xinjiang University (edu.xju.edu.cn) | xju11 (.doc, 7,300) | 物理化学教案 ch. 11 |
| CQMU | Chongqing Medical Univ. | cqmu7 (700) | ch. 7 summary |
| PKU | Peking University | pku_coe6 (2,400), pku_comb3 (3,900) combustion course; pku_pc (4,700), pku_pcB (3,800) physical chemistry; pku_poc (600) | slides and exercise class |
| DXHX | *大学化学* (PKU journal), 2020 article on k and E_a (HTML) | dxhx2020p (3,700) | |
| SDU | *大学化学* 2017 article hosted at chem.sdu.edu.cn | sdu_dxhx (7,800) | |
| ZJU | Zhejiang Univ. general chemistry, 6th ed., ch. 2 slides (mirror at sites.usm.edu) | zju_gen2 (9,700) | |
| HSTC | Hanshan Normal Univ. lab handout (hxx.hstc.edu.cn) | hstc_lab (1,000) | rate and activation energy experiment |
| XuetangX | "大学化学Ⅰ" slides, xuetangcloud OSS | xtcloud (700) | |
| Kaoyan | static.kaoyan.cn syllabus | kaoyan_syl (700) | |
| WP | zh.wikipedia leads of 阿伦尼乌斯方程, 活化能 | (850) | |
| WHXB-2017 | 物理化学学报 2017, WHXB20170415 (HTML) | counted separately | hydrogen abstraction, modified Arrhenius |

Standards: GB 3102.8-93 (https://www.xxmu.edu.cn/qks/GB3102.8-1993.pdf, scan; pages 2, 3, 5, 8, 10, 11, 13, 15–17, 19–21, 23,
25 read), GB 3102.9-93 (https://kyc.gdipu.edu.cn/…/8D370.pdf, scan; pages 3–7, 9, 11 read), zh.wikisource GB 3100-1993,
GB 3102.1, .4, .5, .6, .8-1993 (raw wikitext). Web pages read: creativecommons.org/licenses/by/4.0/deed.zh-hans;
docs.github.com/zh fork-a-repo and about-issues; w3.org/Translations/WCAG21-zh/; zh.wikipedia.org/zh-cn/物理常数.
CNTERM: 270 single-entry lookups (raw results kept in the scratchpad, `cnterm.tsv`). zh.wikipedia: 539 titles.

Not found or not usable: a mainland Chinese text of the SI Brochure 9th edition (only a Taiwanese course PDF); the
CNTERM full search without login; zh.wikipedia extracts beyond two articles (HTTP 429); Tianjin, Nanjing, Tsinghua,
Fudan, USTC kinetics notes (searches returned none; the USTC PDF downloaded damaged).

Row count: section 3: 68; section 4: 48; section 5: 32; section 6: 40; section 7: 22; section 8: 71 — 281 rows,
of which a few are phrase-level (marked "–") rather than terms. Strength: high 150 in sections 3–6 and 8, plus the 22
unit rows of section 7 (all read in GB) = 172 strong; medium 62; low 41; phrase-level 6.

## 10. Questions for the native reader (at most 10)

1. **Arrhenius.** 阿伦尼乌斯 (CNTERM), 阿仑尼乌斯 or 阿累尼乌斯, or Latin "Arrhenius" as in most slides? And 阿伦尼乌斯**方程**
   (CNTERM, WP) or **公式** (what courses say)?
2. **Arrhenius plot and energy profile.** Is "阿伦尼乌斯图" a noun you would put in a section title? What do you call the
   energy-versus-progress diagram: 能量剖面图, 势能剖面图, 反应能量图, or something else? Axis label 反应进程: right?
3. **Constants: 常数 or 常量?** GB mixes them; chemistry teaching says 常数, physics 常量. Which reads naturally on a
   chemistry textbook's constants page (阿伏伽德罗常量 or 阿伏加德罗常数; 玻尔兹曼常量 or 玻耳兹曼常数)?
4. **热力学能 or 内能** in an undergraduate physical chemistry text today?
5. **Local activation energy** (E_a = RT² d ln k/dT at one temperature): is there a usual Chinese name?
6. **Hydroxyl radical:** 羟基自由基, 羟自由基 or OH 自由基 in running text?
7. **Climate model / air-quality model:** 气候模式 or 气候模型?
8. **Rate-determining / slow step:** 速控步, 决速步 or 速率控制步骤; and is "慢步骤" fine for "the slow step"?
9. **p° = 1 bar and atm** on the constants page: keep bar (not a legal unit) or write 100 kPa?
10. **Terms with no source at all:** 高压极限, 流动管 (fast flow tube), 能垒顶部 (top of the barrier), 标称温度, 斑图
    (pattern, cover and author text), and the reflow term for WCAG 1.4.10.
