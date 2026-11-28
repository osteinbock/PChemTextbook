"""Chinese strings for Section 10.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/zh/tools/figure_skeleton.py on 2026-11-26 from
book/compute/ch10/ch10_04.py; filled by ZH-T1 on 2026-11-26 from strings_glossary_zh.md 0.2 §3
(English 2.1.1, commit 8ae61457). See strings/README.md.
Check: python -I translations/zh/compute/run_zh.py ch10_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Chinese, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_04_plot.pdf, ch10_04_plot.svg
    "least-squares line": "最小二乘拟合直线",
    "circles: canister A\nsquares: canister B": "圆圈：气瓶 A\n方块：气瓶 B",
    # ch10_04_plot.pdf, ch10_04_plot.svg, ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "Inverse temperature, 1000 K/$T$"
    "Inverse temperature, #0 K/$T$": "温度倒数 #0 K/$T$",
    "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]":
        "速率常数\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]",
    "Temperature, $T$/K": "温度 $T$/K",
    # ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "measured, 1234 K"
    "measured, #0 K": "测量值，#0 K",
    "three-parameter\nexpression": "三参数\n表达式",
    "Arrhenius line,\nextended": "阿伦尼乌斯直线\n（延长）",
    "range of\nthe line": "直线的\n温度范围",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, as in Spanish, R15). Unicode, no mathtext. ----
CSV = {
    # ch10_04_curved.csv, ch10_04_plot.csv
    "Temperature/K": "温度/K",
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended":
        "ln[k/(cm³ molecule⁻¹ s⁻¹)]，三参数表达式（#0～#1 K），延长",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended":
        "ln[k/(cm³ molecule⁻¹ s⁻¹)]，阿伦尼乌斯直线（#0～#1 K），延长",
    # ch10_04_curved.csv, ch10_04_plot.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured": "ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值",
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar":
        "ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值，误差棒下端",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar":
        "ln[k/(cm³ molecule⁻¹ s⁻¹)]，测量值，误差棒上端",
    "Local activation energy/(kJ mol⁻¹), three-parameter": "局部活化能/(kJ mol⁻¹)，三参数表达式",
    # ch10_04_plot.csv
    "Canister": "气瓶",
    "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured": "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)，测量值",
    "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)": "k 的不确定度/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line": "ln[k/(cm³ molecule⁻¹ s⁻¹)]，最小二乘拟合直线",
}

# ---- alt texts (at most 150 characters), long descriptions (full Chinese sentences)
# and word values: key -> Chinese template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s104-b-nT: "seven"; the source writes the measure word after it (七个标称温度)
    "s104-b-nT": "七",
    # s104-e4-ratio: "four"; the source writes 倍 after it (约为……的四倍)
    "s104-e4-ratio": "四",
    # Graph of ln k against 1/T for OH + CH4: fourteen measured points fall close to a straight
    # line whose slope gives the activation energy.
    "s104-fig1-alt": "羟自由基与甲烷反应的 ln k 对 1/T 作图：十四个测量点落在一条直线附近，直线的斜率给出活化能。",
    # numbers: #0=1000, #1=2.90, #2=3.55, #3=290, #4=340, #5=−33.2, #6=−31.7, #7=284.4,
    # #8=340.7, #9=−32.95, #10=−31.95, #11=−1.721, #12=−1721, #13=2
    "s104-fig1-long": (
        "横轴为温度倒数，即 #0 开尔文除以 T，范围从 #1 到 #2；顶部的刻度给出温度本身，从 #3 到 #4 开尔文。"
        "纵轴为羟自由基与甲烷反应的速率常数 k（单位为立方厘米每分子每秒）的自然对数，范围从 #5 到 #6。"
        "十四个测量点中，七个使用气瓶 A 的甲烷（空心大圆圈），七个使用气瓶 B 的甲烷（空心小方块），"
        "分布在 #7 到 #8 开尔文之间的七个标称温度上，每个点都有一条短的竖直误差棒。"
        "各点沿一条最小二乘拟合直线分布，该直线从最冷的点（右侧）处的 #9 升到最热的点（左侧）处的 #10；"
        "其斜率为每单位横轴刻度 #11，即 #12 开尔文。换算为 k 值时，各测量值相对拟合值的偏差约为百分之 #13。"),
    # numbers: #0=200, #1=1234
    # Graph of ln k against 1/T for OH + CH4 from #0 to #1 K: the evaluated curve bends upward,
    # far above the extended straight line.
    "s104-fig2-alt": "羟自由基与甲烷反应的 ln k 对 1/T 作图（#0 到 #1 开尔文）：经评估的曲线向上弯曲，远高于延长的直线。",
    # numbers: #0=1000, #1=0.7, #2=5.15, #3=200, #4=300, #5=500, #6=1000, #7=−36.2, #8=−25.2,
    # #9=200, #10=300, #11=−35.5, #12=200, #13=−28.4, #14=1234, #15=195, #16=420, #17=−26.2,
    # #18=1234, #19=1234, #20=−26.2, #21=9.1
    "s104-fig2-long": (
        "横轴为温度倒数，即 #0 开尔文除以 T，范围从 #1 到 #2；顶部的刻度标出 #3、#4、#5 和 #6 开尔文。"
        "纵轴为羟自由基与甲烷反应的速率常数 k（单位为立方厘米每分子每秒）的自然对数，范围从 #7 到 #8。"
        "一条阴影带标出 #9 到 #10 开尔文，即经评估的阿伦尼乌斯表达式的温度范围。"
        "该表达式的直线（虚线）由 #12 开尔文时的 #11 延伸到 #14 开尔文时的 #13。"
        "三参数表达式（实线）由 #15 到 #16 开尔文之间的测量值拟合得到，并画到这一范围之外；"
        "它在阴影带内沿着直线，在较高温度下弯向直线上方，在 #18 开尔文时达到 #17。"
        "#19 开尔文时的单个测量点（空心方块，带误差棒）位于 #20，落在曲线上，其 k 约为直线给出值的 #21 倍。"),
    # Schematic energy profile: the energy rises from the reactants over a barrier and falls to
    # products that lie higher than the reactants.
    "s104-fig3-alt": "能量剖面示意图：能量从反应物升高，越过能垒，再降到比反应物高的产物。",
    "s104-fig3-long": (
        "能量沿纵轴向上增加，横轴为反应进程，两者均无刻度。左侧的一条水平线表示反应物。"
        "曲线陡然升到一个平滑的最高点，标注为“能垒顶部”，然后降到右侧的一条水平线，即产物，其位置略高于一半高度。"
        "左侧的一个双向箭头从反应物水平线跨到顶部，表示正反应活化能。"
        "右侧的第二个箭头从产物水平线跨到顶部，表示逆反应活化能。"
        "最右侧的第三个箭头从反应物水平线（以点线延长）跨到产物水平线，标注为两个活化能之差。"),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Chinese) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# The E_a labels stay as in English (style_zh R50: f and r stay Latin). ----
TIKZ = {
    "ch10_04_profile": [
        ("{Energy}", "{能量}"),
        ("{Progress of the reaction}", "{反应进程}"),
        ("{reactants}", "{反应物}"),
        ("{products}", "{产物}"),
        ("{top of the barrier}", "{能垒顶部}"),
        ("{$E_\\mathrm{a,f}$}", "{$E_\\mathrm{a,f}$}"),
        ("{$E_\\mathrm{a,r}$}", "{$E_\\mathrm{a,r}$}"),
        ("{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}", "{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}"),
    ],
}
TIKZ_KEEP = ["_a,f", "_a,r"]   # English words that are also correct Chinese in a TikZ label
