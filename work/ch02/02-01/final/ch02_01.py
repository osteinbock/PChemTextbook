"""Section 2.1 Systems, work and heat: every number in the section, its figures and exercises.

Writes compute/out/ch02_01.tex (values for the text, boxes, exercises, solutions, alt text and
long descriptions) and figures/src/ch02_01_values.tex (values drawn into the TikZ schematics).

The only registry value needed is the gas constant (through k_B and N_A). Everything else is a
chosen condition (an amount, a current, a time, a heat or a work); each is set here, once, and
reaches the text through \\val like every computed result. Sums and differences of energies are
rounded to the decimal place of the least precise term; products and quotients to the
significant figures of the least precise factor.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import ROOT, Values, gas_constant  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)


def sig(x, n=3):
    """|x| rounded to n significant figures, as a plain decimal string (no exponent)."""
    x = abs(x)
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(x)))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def dp(x, d):
    """|x| rounded to d decimal places (sums and differences)."""
    return f"{abs(round(x, d)):.{d}f}"


val = Values("ch02_01")

# ---------------------------------------------------------------------------------------
# Lead and Figure 2.2: the same energy reaches water in an insulated flask as stirring work
# (q = 0) and in a beaker on a hot plate as heat (w = 0, expansion of the water neglected)
# ---------------------------------------------------------------------------------------
path_E = 5.00               # kJ
val.add("s21-path-E", "5.00")
path_a = {"q": 0.0, "w": path_E}
path_b = {"q": path_E, "w": 0.0}
assert path_a["q"] + path_a["w"] == path_b["q"] + path_b["w"]   # same Delta U on both paths

# ---------------------------------------------------------------------------------------
# Internal energy of a monatomic ideal gas: translational kinetic energy 3nRT/2
# ---------------------------------------------------------------------------------------
ar_n, ar_T = 1.00, 298.0
ar_U = 1.5 * ar_n * R * ar_T
val.add("s21-ar-n", "1.00")
val.add("s21-ar-T", "298")
val.add("s21-ar-U", sig(ar_U / 1e3))            # kJ
val.add("s21-ar-plow", "0.100")                  # bar: U is the same at both pressures
val.add("s21-ar-phigh", "10.0")

# ---------------------------------------------------------------------------------------
# Quick example: a gas absorbs heat and does work on a piston
# ---------------------------------------------------------------------------------------
qe_q, qe_w = 850.0, -320.0  # J, on the system
qe_dU = qe_q + qe_w
assert qe_dU > 0
val.add("s21-qe-q", "850")
val.add("s21-qe-wby", "320")                     # work done by the gas (magnitude)
val.add("s21-qe-dU", dp(qe_dU, 0))

# ---------------------------------------------------------------------------------------
# Worked example: electric heater in water in an insulated flask; two boundaries
# ---------------------------------------------------------------------------------------
ex_V, ex_I, ex_t = 12.0, 2.00, 300.0             # V, A, s
ex_w = ex_V * ex_I * ex_t                         # J (V A s = W s = J)
val.add("s21-ex-V", "12.0")
val.add("s21-ex-I", "2.00")
val.add("s21-ex-t", "300")
val.add("s21-ex-w", sig(ex_w / 1e3))              # kJ
# Your turn: kettle, element + water as the system
yt_P, yt_t, yt_qloss = 1.50, 90.0, 6.0            # kW, s, kJ lost as heat
yt_w = yt_P * yt_t                                # kJ
yt_dU = yt_w - yt_qloss
val.add("s21-yt-P", "1.50")
val.add("s21-yt-t", "90.0")
val.add("s21-yt-qloss", "6.0")
val.add("s21-yt-w", sig(yt_w))                    # kJ
val.add("s21-yt-dU", dp(yt_dU, 0))                # kJ; 135 - 6.0, limited by 135 (units place)

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E2.2 compressed while giving off heat
e2_w, e2_q = 450.0, -120.0                        # J
e2_dU = e2_q + e2_w
val.add("s21-e2-w", "450")
val.add("s21-e2-qout", "120")
val.add("s21-e2-dU", dp(e2_dU, 0))

# E2.3 find q from Delta U and the work done by the system
e3_dU, e3_w = 0.80, -1.25                         # kJ
e3_q = e3_dU - e3_w
val.add("s21-e3-dU", "0.80")
val.add("s21-e3-wby", "1.25")
val.add("s21-e3-q", dp(e3_q, 2))

# E2.4 (math skill) two paths A -> B, a third path back, and the cycle
e4_q1, e4_w1 = 3.00, -1.20                        # kJ, path 1
e4_q2 = 2.10                                      # kJ, path 2
e4_w3 = 0.90                                      # kJ, path 3 (B -> A), work done on the system
e4_dU = e4_q1 + e4_w1
e4_w2 = e4_dU - e4_q2
e4_q3 = -e4_dU - e4_w3
e4_qnet, e4_wnet = e4_q1 + e4_q3, e4_w1 + e4_w3
assert e4_w2 < 0 and e4_q3 < 0 and abs(e4_qnet + e4_wnet) < 1e-12
val.add("s21-e4-q1", "3.00")
val.add("s21-e4-w1by", "1.20")
val.add("s21-e4-q2", "2.10")
val.add("s21-e4-w3", "0.90")
val.add("s21-e4-dU", dp(e4_dU, 2))
val.add("s21-e4-w2by", dp(e4_w2, 2))              # negative: the system does this work
val.add("s21-e4-q3out", dp(e4_q3, 2))             # negative: the system gives off this heat
val.add("s21-e4-qnet", dp(e4_qnet, 2))
val.add("s21-e4-wnet", dp(e4_wnet, 2))            # negative

# E2.5 internal energy of argon treated as a monatomic ideal gas
e5_n, e5_T = 0.500, 300.0
e5_U = 1.5 * e5_n * R * e5_T
val.add("s21-e5-n", "0.500")
val.add("s21-e5-T", "300")
val.add("s21-R", sig(R, 4))                            # J K-1 mol-1, shown in the solution
val.add("s21-e5-nRT", sig(e5_n * R * e5_T / 1e3, 4))   # kJ, intermediate
val.add("s21-e5-U", sig(e5_U / 1e3))                   # kJ
val.add("s21-e5-pi", "1.00")
val.add("s21-e5-pf", "5.00")

# P2.1 gas heated by an electric coil while it pushes back a piston; two boundaries
p1_V, p1_I, p1_t = 12.0, 1.50, 60.0               # V, A, s
p1_wel = p1_V * p1_I * p1_t / 1e3                 # kJ
p1_wexp = 0.350                                   # kJ done by the gas on the piston
p1_dU = p1_wel - p1_wexp
val.add("s21-p1-V", "12.0")
val.add("s21-p1-I", "1.50")
val.add("s21-p1-t", "60.0")
val.add("s21-p1-wel", sig(p1_wel))                # kJ
val.add("s21-p1-wexp", "0.350")
val.add("s21-p1-dU", dp(p1_dU, 2))                # limited by 1.08 (two decimals)

# P2.2 an engine cycle: heat in, heat out, work delivered
p2_qin, p2_qout = 2.50, 1.65                      # kJ per cycle
p2_w = -(p2_qin - p2_qout)                        # kJ, on the system (Delta U = 0 per cycle)
p2_frac = -p2_w / p2_qin
p2_P = 45.0                                       # kW
p2_rate = p2_P / (-p2_w)                          # cycles per second
val.add("s21-p2-qin", "2.50")
val.add("s21-p2-qout", "1.65")
val.add("s21-p2-wby", dp(p2_w, 2))                # work delivered per cycle, kJ
val.add("s21-p2-frac", sig(p2_frac, 2))           # 2 s.f. from 0.85
val.add("s21-p2-pct", f"{100 * p2_frac:.0f}")     # 2 s.f. from 0.85
val.add("s21-p2-P", "45.0")
val.add("s21-p2-rate", sig(p2_rate, 2))

# ---------------------------------------------------------------------------------------
# Alt text and long descriptions (schematics: no CSV)
# ---------------------------------------------------------------------------------------
E = val.items[0][1]
val.add("s21-fig-signs-alt", (
    "Schematic of a system inside its boundary: heat and work that enter count as positive, "
    "heat and work that leave count as negative."))
val.add("s21-fig-signs-long", (
    "Schematic. A shaded rectangle in the middle is the system, labeled with its internal "
    "energy U and the first law, ΔU = q + w; its thick outline is the boundary, and the space "
    "around it is the surroundings. On the left, two wavy arrows stand for heat. The upper one "
    "points into the system and is labeled heat in, q > 0; the lower one points out and is "
    "labeled heat out, q < 0. On the right, two straight arrows stand for work. The upper one "
    "points into the system and is labeled work done on the system, w > 0; the lower one points "
    "out and is labeled work done by the system, w < 0."))
val.add("s21-fig-paths-alt", (
    f"Two ways to give water the same {E} kJ, by stirring in an insulated flask and by "
    f"heating on a hot plate; both end in the same state."))
val.add("s21-fig-paths-long", (
    f"Schematic, not to scale, in two panels. In panel (a) water fills a flask surrounded by "
    f"insulation. A motor above the flask turns a shaft with a paddle in the water, and a "
    f"straight arrow along the shaft marks the work done on the water. The label below reads "
    f"w = +{E} kJ, q = 0. In panel (b) the same amount of water is in a thin-walled beaker on a "
    f"hot plate, and wavy arrows rise from the plate into the water to mark heat. The label "
    f"below reads q = +{E} kJ, w = 0. A line under both panels states that both reach the same "
    f"final state, with ΔU = +{E} kJ."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

# Values drawn into the TikZ schematic of the two paths
with open(os.path.join(ROOT, "figures", "src", "ch02_01_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch02/ch02_01.py; do not edit.\n")
    fh.write("\\def\\pathE{%s}\n" % E)

print("argon U %.1f J; quick dU %.0f J; example w %.0f J; your turn w %.1f dU %.1f kJ"
      % (ar_U, qe_dU, ex_w, yt_w, yt_dU))
print("E2 %.0f J; E3 q %.2f kJ; E4 dU %.2f w2 %.2f q3 %.2f net q %.2f w %.2f kJ; E5 U %.1f J"
      % (e2_dU, e3_q, e4_dU, e4_w2, e4_q3, e4_qnet, e4_wnet, e5_U))
print("P1 wel %.3f dU %.3f kJ; P2 w %.2f kJ, %.3f, %.2f cycles/s"
      % (p1_wel, p1_dU, p2_w, p2_frac, p2_rate))
