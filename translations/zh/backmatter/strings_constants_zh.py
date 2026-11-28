"""Simplified-Chinese strings of the generated constants page (backmatter/make_constants_zh.py).

ZH-T2 (translator of the front matter, Claude Opus 5.5), 2026-11-26, on the model of the Spanish
translations/es/backmatter/strings_back.py. Names: termbase_zh_pilot.md 0.2 section D, one row each
(trap 2: each named constant in its GB/T 3102-1993 form, CNTERM where GB has none; 玻尔兹曼 for
Boltzmann; 常数 and 常量 side by side as the standard has them); prose and heads:
strings_glossary_zh.md 0.2 section 4. Numbers are never here: the English generator prints them, and
make_constants_zh.py checks that every Chinese string carries exactly the digits of its English one.
Where an English phrase holds math or a number (the example sentence, the subheading at 298.15 K, the
CODATA year), the phrase is a regular expression and the math or number is carried over by a group
(\\1, \\2), so no number is typed here.
"""

# Page title (chapter heading, running head, contents line): replaced on every line where it occurs.
TITLE = ("Physical constants", "物理常量")

# (English regular expression, Chinese replacement), applied in order to the whole page. Whitespace in
# the English is matched by \s+ (make_constants_zh.py), so a changed line break in the English output
# does not matter; anything else that changes stops the run.
PHRASES = [
    (r"Each row reads as an equation: (\$.*?\$) means (\$.*?\$)\.",
     r"每一行都可以读作一个等式：\1 表示 \2。"),
    (r"The relative uncertainty is the estimated uncertainty divided by the value of the constant, "
     r"using values recommended by CODATA\.",
     r"相对不确定度是估计的不确定度除以该常量的值；数值采用 CODATA 推荐值。"),
    (r"\\subsection\*\{Constants\}", r"\\subsection*{常量}"),
    (r"\\subsection\*\{Combinations at (\$[^$]*\$)\}", r"\\subsection*{\1 时的组合量}"),
    (r"\\subsection\*\{Conversions\}", r"\\subsection*{换算}"),
    (r"Constant & Quantity/unit & \{CODATA (\d+) value\} & Relative uncertainty & \{In this book\}\\\\",
     r"常量 & 量/单位 & {CODATA \1 值} & 相对不确定度 & {本书取值}\\\\"),
    (r"Combination & Quantity/unit & \{Full value\} & Relative uncertainty & \{In this book\}\\\\",
     r"组合量 & 量/单位 & {完整值} & 相对不确定度 & {本书取值}\\\\"),
    (r"Conversion & Quantity/unit & \{Full value\} & Relative uncertainty & \{In this book\}\\\\",
     r"换算 & 量/单位 & {完整值} & 相对不确定度 & {本书取值}\\\\"),
    (r"The text uses the values in the last column and carries more digits only inside a calculation that "
     r"needs them\. An exact value has no uncertainty; an ellipsis means that its digits continue\.",
     r"正文使用最后一列的数值，只在需要更多位数的计算中才保留更多位。准确值没有不确定度；省略号表示其后还有数字。"),
]
HEADS = ("常量", "组合量", "换算")
EXACT = "准确值"

# Row names (the first cell of each table row). Keys and values are masked: each $...$ group and each
# run of digits of the English name is {0}, {1}, ... in order (make_constants_zh.py), so no number or
# formula is typed here. A space between a Han character and math or a digit (R32): "电子 {0} 因子".
NAMES = {
    "Cesium-{0} hyperfine frequency": "铯-{0} 超精细跃迁频率",
    "Speed of light in vacuum": "真空中的光速",
    "Planck constant": "普朗克常量",
    "Elementary charge": "元电荷",
    "Boltzmann constant": "玻尔兹曼常数",
    "Avogadro constant": "阿伏加德罗常数",
    "Luminous efficacy": "光视效能",
    "Reduced Planck constant": "约化普朗克常量",
    "Gas constant": "摩尔气体常数",
    "Faraday constant": "法拉第常数",
    "Electron mass": "电子质量",
    "Proton mass": "质子质量",
    "Atomic mass constant": "原子质量常量",
    "Vacuum permittivity": "真空电容率",
    "Bohr radius": "玻尔半径",
    "Hartree energy": "哈特里能量",
    "Rydberg constant": "里德伯常量",
    "Fine-structure constant": "精细结构常数",
    "Bohr magneton": "玻尔磁子",
    "Electron {0}-factor": "电子 {0} 因子",
    "Molar thermal energy": "摩尔热能",
    "Thermal energy per molecule": "每个分子的热能",
    "The same in electron volts": "以电子伏特表示",
    "Thermal voltage": "热电压",
    "Energy per tenfold change in {0}": "{0} 每变化十倍所对应的能量",
    "Thermal energy as a wavenumber": "以波数表示的热能",
    "Ideal-gas molar volume, {0}": "理想气体摩尔体积，{0}",
    "Electron volt as a molar energy": "电子伏特对应的摩尔能量",
    "Molar energy per wavenumber": "单位波数对应的摩尔能量",
    "Photon energy times wavelength": "光子能量与波长之积",
    "Second radiation constant": "第二辐射常量",
    "Hartree energy in electron volts": "以电子伏特表示的哈特里能量",
    "Hartree energy as a molar energy": "以摩尔能量表示的哈特里能量",
    "Standard atmosphere": "标准大气压",
}
