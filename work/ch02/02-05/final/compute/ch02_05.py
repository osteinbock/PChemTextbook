"""Section 2.5 How internal energy and enthalpy depend on conditions: every number.

Writes compute/out/ch02_05.tex (values for the text, tables, boxes, exercises and solutions).
The section's only figure is a TikZ schematic (figures/src/ch02_05_throttle.tex) and carries no
numbers.

Registry values used (registry/data.json, all NIST Chemistry WebBook fluid data):
  - liquid densities of water and benzene at 297.15, 298.15, 299.15 K (1 bar) and at 0.5, 1.0,
    1.5 bar (298.15 K): expansion coefficient and isothermal compressibility by central differences;
  - Joule-Thomson coefficients of N2, CO2, He, H2 at 298.15 K and 1 bar;
  - the 1 bar isobars of mu_JT for N2, H2, He: upper inversion temperature by linear interpolation
    between the two rows that bracket the change of sign;
  - real-gas C_p,m and C_V,m of N2, CO2 and He at 298.15 K and 1 bar;
  - the critical temperature of N2;
  - the gas constant (k_B N_A).
Input conditions (amounts, temperatures, pressure steps) are chosen here, once, and reach the text
through \\val like every computed result.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, Values, gas_constant, species  # noqa: E402

R = gas_constant()              # J K-1 mol-1
R_LBAR = R / 100.0              # L bar K-1 mol-1 (1 L bar = 100 J)
T0, P0 = 298.15, 1.0            # K, bar: the conditions of the registry data


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def sci(x, n=3):
    """x to n significant figures in e-notation for siunitx, e.g. 2.57e-4."""
    e = int(math.floor(math.log10(abs(x))))
    m = round(x / 10**e, n - 1)
    if abs(m) >= 10:            # rounding carried into the next decade
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}e{e}"


def sci_text(x, n=3):
    """x to n significant figures as literal Unicode text (for prose that is not math)."""
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    m, e = sci(x, n).split("e")
    return f"{m} × 10{e.translate(sup)}"


def rows(name, prop):
    return species(name, prop)


# ---------------------------------------------------------------------------------------
# Expansion coefficient and isothermal compressibility of two liquids (central differences)
# alpha = (1/V)(dV/dT)_p = -(1/rho)(d rho/dT)_p ;  kappa_T = -(1/V)(dV/dp)_T = (1/rho)(d rho/dp)_T
# ---------------------------------------------------------------------------------------
def liquid(name):
    iso_T = rows(name, "liquid_density_isobar_1bar")       # T, rho at 1 bar
    iso_p = rows(name, "liquid_density_isotherm_298K")     # p, rho at 298.15 K
    assert [r["T"] for r in iso_T] == [297.15, 298.15, 299.15]
    assert [r["p"] for r in iso_p] == [0.5, 1.0, 1.5]
    rho0 = iso_T[1]["rho"]
    assert abs(rho0 - iso_p[1]["rho"]) < 1e-6
    alpha = -(iso_T[2]["rho"] - iso_T[0]["rho"]) / (iso_T[2]["T"] - iso_T[0]["T"]) / rho0
    kappa = (iso_p[2]["rho"] - iso_p[0]["rho"]) / (iso_p[2]["p"] - iso_p[0]["p"]) / rho0  # bar-1
    return alpha, kappa


a_w, k_w = liquid("H2O")
a_b, k_b = liquid("C6H6")
# compare with the registry agent's values (work/ch02/registry_values_2.4-2.5.md)
assert abs(a_w - 2.57261e-4) < 1e-8 and abs(k_w - 4.52438e-5) < 1e-9
assert abs(a_b - 1.20553e-3) < 1e-7 and abs(k_b - 9.62026e-5) < 1e-9
a_id, k_id = 1 / T0, 1 / P0                                  # ideal gas, K-1 and bar-1

val = Values("ch02_05")
val.add("s25-R", sig(R, 4))
val.add("s25-T0", "298.15")
val.add("s25-T0r", "298")
val.add("s25-p0", "1")

# Table: alpha, kappa_T and alpha/kappa_T, three significant figures
for tag, a, k in (("id", a_id, k_id), ("w", a_w, k_w), ("b", a_b, k_b)):
    # benzene alpha to 4 s.f. (the density data support it) so that the printed row gives the
    # printed ratio: 1.206e-3 / 9.62e-5 = 12.5 (editor, flag N3)
    val.add(f"s25-{tag}-alpha", sci(a, 4) if tag == "b" else sci(a))
    val.add(f"s25-{tag}-kappa", sig(k) if k > 0.1 else sci(k))
    val.add(f"s25-{tag}-ratio", sig(a / k) if a / k > 0.1 else sci(a / k))
val.add("s25-id-kappa-plain", sig(k_id))                     # 1.00 bar-1
val.add("s25-w-kappa-pa", sci(k_w / 1e5))                     # Pa-1
val.add("s25-k-ratio", f"{round(k_id / k_w, -3):,.0f}")   # ideal gas / water, about 22,000

# Lead: pressure rise per kelvin in sealed, completely filled water (2 s.f.)
val.add("s25-lead-dpdT", sig(a_w / k_w, 2))

# ---------------------------------------------------------------------------------------
# Worked example: water fills a sealed rigid vessel at 298 K and 1 bar and is warmed by 4.00 K
# ---------------------------------------------------------------------------------------
ex_dT = 4.00
ex_frac = a_w * ex_dT                     # fractional expansion if the water were free to expand
ex_dp = ex_frac / k_w                     # bar
val.add("s25-ex-dT", "4.00")
val.add("s25-ex-frac", sci(ex_frac))
val.add("s25-ex-frac-pct", sig(100 * ex_frac))
val.add("s25-ex-dp", sig(ex_dp))
val.add("s25-ex-pf", sig(P0 + ex_dp))
val.add("s25-ex-ratio", sig(a_w / k_w, 4))               # 4 s.f. so the printed product holds
# benzene: kappa_T rests on small density differences and is good to 3 s.f. only, so the ratio
# is printed to 3 s.f. and the answers below are computed from that printed ratio
val.add("s25-yt-ratio", sig(a_b / k_b, 3))
assert abs(ex_dp - ex_dT * a_w / k_w) < 1e-9
# Your turn: benzene, 2.00 K
yt_dT = 2.00
val.add("s25-yt-dT", "2.00")
yt_dp = yt_dT * float(sig(a_b / k_b, 3))
val.add("s25-yt-dp", sig(yt_dp))
val.add("s25-yt-pf", sig(P0 + float(sig(yt_dp))))            # pressure inside (editor, flag N1)

# ---------------------------------------------------------------------------------------
# Real-gas heat capacities at 298.15 K and 1 bar: C_p,m - C_V,m against R
# ---------------------------------------------------------------------------------------
cpcv = {}
for g in ("N2", "CO2", "He"):
    cp_, cv_ = species(g, "cp_298K_1bar"), species(g, "cv_298K_1bar")
    cpcv[g] = (cp_, cv_, cp_ - cv_)
for g, tag in (("N2", "n2"), ("CO2", "co2")):
    cp_, cv_, d = cpcv[g]
    val.add(f"s25-{tag}-cp", sig(cp_, 5))                 # 5 s.f. so the printed difference holds
    val.add(f"s25-{tag}-cv", sig(cv_, 5))
    val.add(f"s25-{tag}-cpcv", sig(d, 4))
    val.add(f"s25-{tag}-excess-pct", sig(100 * (d / R - 1), 2))
assert cpcv["N2"][2] > R and cpcv["CO2"][2] > cpcv["N2"][2]

# ---------------------------------------------------------------------------------------
# Joule-Thomson coefficients at 298.15 K and 1 bar, and (dH/dp)_T = -C_p mu_JT
# ---------------------------------------------------------------------------------------
mu = {g: species(g, "jt_coefficient_298K_1bar") for g in ("N2", "CO2", "He", "H2")}
for g, tag in (("N2", "n2"), ("CO2", "co2"), ("He", "he"), ("H2", "h2")):
    val.add(f"s25-{tag}-mu", sig(mu[g]))
    val.add(f"s25-{tag}-mu-mag", sig(abs(mu[g])))
assert mu["He"] < 0 and mu["H2"] < 0 and mu["N2"] > 0 and mu["CO2"] > 0
dHdp_n2 = -cpcv["N2"][0] * mu["N2"]                          # J mol-1 bar-1
dHdp_co2 = -cpcv["CO2"][0] * mu["CO2"]
dHdp_he = -cpcv["He"][0] * mu["He"]
# CO2 cools about five times as much as N2; spelled out in prose (style_guide.md section 7)
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine"}
val.add("s25-co2-n2-times", WORDS[int(sig(mu["CO2"] / mu["N2"], 1))])
val.add("s25-n2-dHdp", sig(dHdp_n2))
val.add("s25-n2-dHdp-mag", sig(abs(dHdp_n2)))


# Upper inversion temperatures at 1 bar, linear interpolation between the bracketing rows
def inversion(g):
    data = rows(g, "jt_isobar_1bar")
    for r0, r1 in zip(data, data[1:]):
        if r0["mu_JT"] > 0 >= r1["mu_JT"]:
            return r0["T"] + r0["mu_JT"] * (r1["T"] - r0["T"]) / (r0["mu_JT"] - r1["mu_JT"])
    raise ValueError(g)


Tinv = {g: inversion(g) for g in ("N2", "H2", "He")}
assert abs(Tinv["N2"] - 607.33) < 0.01 and abs(Tinv["H2"] - 200.55) < 0.01
assert abs(Tinv["He"] - 45.35) < 0.01
for g, tag in (("N2", "n2"), ("H2", "h2"), ("He", "he")):
    val.add(f"s25-{tag}-Tinv", f"{Tinv[g]:.0f}")         # whole kelvins (1 bar, not p -> 0)

# mu_JT of nitrogen grows as the temperature falls: the 560 K row of the 1 bar isobar against
# the 298.15 K value (editor, flag P9)
n2_hot = rows("N2", "jt_isobar_1bar")[0]
assert n2_hot["T"] == 560.0 and 0 < n2_hot["mu_JT"] < mu["N2"]
val.add("s25-n2-Thot", f"{n2_hot['T']:.0f}")
val.add("s25-n2-mu-hot", sig(n2_hot["mu_JT"]))

# Quick example: nitrogen and helium throttled from 21.0 bar to 1.0 bar at 298 K, mu_JT constant
qe_pi, qe_pf = 21.0, 1.0
qe_dp = qe_pf - qe_pi
qe_dT_n2 = mu["N2"] * qe_dp
qe_dT_he = mu["He"] * qe_dp
val.add("s25-qe-pi", "21.0")
val.add("s25-qe-pf", "1.0")
val.add("s25-qe-dp", sig(qe_dp))                              # -20.0
val.add("s25-qe-dT-n2", sig(qe_dT_n2))                        # -4.30
val.add("s25-qe-dT-n2-mag", sig(abs(qe_dT_n2)))
val.add("s25-qe-Tf-n2", sig(T0 + qe_dT_n2))
val.add("s25-qe-dT-he", sig(qe_dT_he))                        # +1.26
assert qe_dT_n2 < 0 < qe_dT_he

# Liquefaction: critical temperature of nitrogen and the cooling still needed after one pass
Tc_n2 = species("N2", "Tc")
val.add("s25-n2-Tc", sig(Tc_n2))
val.add("s25-n2-cool-needed", sig(T0 - Tc_n2))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E (ideal gas alpha, kappa_T) at 350 K and 2.00 bar
e2_T, e2_p = 350.0, 2.00
val.add("s25-e2-T", "350")
val.add("s25-e2-p", "2.00")
val.add("s25-e2-alpha", sci(1 / e2_T))
val.add("s25-e2-kappa", sig(1 / e2_p))
val.add("s25-e2-w-times", sig((1 / e2_T) / a_w, 3))          # ideal-gas alpha / water alpha

# E (math skill) total differential of V(T, p) for an ideal gas, 1.00 mol at 300 K and 1.00 bar
e3_n, e3_T, e3_p, e3_dT, e3_dp = 1.00, 300.0, 1.00, 2.00, 0.0100
dVdT = e3_n * R_LBAR / e3_p                                   # L K-1
dVdp = -e3_n * R_LBAR * e3_T / e3_p**2                        # L bar-1
e3_dV = dVdT * e3_dT + dVdp * e3_dp
e3_exact = e3_n * R_LBAR * ((e3_T + e3_dT) / (e3_p + e3_dp) - e3_T / e3_p)
val.add("s25-e3-n", "1.00")
val.add("s25-e3-T", "300")
val.add("s25-e3-p", "1.00")
val.add("s25-e3-dT", "2.00")
val.add("s25-e3-dp", "0.0100")
val.add("s25-e3-Rlbar", sig(R_LBAR, 4))
# slopes and terms to 4 s.f., volumes to 6 s.f., so that each printed result follows from the
# printed steps (editor, flag N2)
val.add("s25-e3-dVdT", sig(dVdT, 4))
val.add("s25-e3-dVdp", sig(dVdp, 4))
val.add("s25-e3-dVdp-mag", sig(abs(dVdp), 4))
val.add("s25-e3-tT", sig(dVdT * e3_dT, 4))
val.add("s25-e3-tp", sig(dVdp * e3_dp, 4))
val.add("s25-e3-dV", sig(e3_dV))
e3_Vi = e3_n * R_LBAR * e3_T / e3_p
e3_Vf = e3_n * R_LBAR * (e3_T + e3_dT) / (e3_p + e3_dp)
val.add("s25-e3-Vi", sig(e3_Vi, 6))
val.add("s25-e3-Vf", sig(e3_Vf, 6))
val.add("s25-e3-exact", sig(e3_exact))
assert abs(float(sig(dVdT * e3_dT, 4)) + float(sig(dVdp * e3_dp, 4)) - float(sig(e3_dV))) < 5e-5
assert abs(float(sig(e3_Vf, 6)) - float(sig(e3_Vi, 6)) - float(sig(e3_exact))) < 5e-5
assert sig(float(sig(dVdT, 4)) * e3_dT, 4) == sig(dVdT * e3_dT, 4)
assert sig(float(sig(dVdp, 4)) * e3_dp, 4) == sig(dVdp * e3_dp, 4)
assert e3_dV < 0 and e3_exact < 0

# E water in the deep ocean: 1.000 L compressed by 100 bar at 298 K
e4_V, e4_dp = 1.000, 100.0
e4_dV_mL = -k_w * e4_V * e4_dp * 1000
val.add("s25-e4-V", "1.000")
val.add("s25-e4-dp", "100")
val.add("s25-e4-dV", sig(e4_dV_mL))
val.add("s25-e4-dV-mag", sig(abs(e4_dV_mL)))
val.add("s25-e4-kdp", sci(k_w * e4_dp))
val.add("s25-e4-pct", sig(100 * k_w * e4_dp))

# E carbon dioxide through a valve, 11.0 bar -> 1.0 bar at 298 K, mu_JT constant
e5_pi, e5_pf = 11.0, 1.0
e5_dT = mu["CO2"] * (e5_pf - e5_pi)
val.add("s25-e5-pi", "11.0")
val.add("s25-e5-pf", "1.0")
val.add("s25-e5-dp", sig(e5_pf - e5_pi))
val.add("s25-e5-dT", sig(e5_dT))
val.add("s25-e5-dHdp", sig(dHdp_co2))
val.add("s25-e5-mu4", sig(mu["CO2"], 4))
val.add("s25-e5-co2-cp", sig(cpcv["CO2"][0], 4))

# E conceptual: inversion; temperatures for the three cases
val.add("s25-e6-T-n2", "700")
val.add("s25-e6-T-h2", "150")
assert 700 > Tinv["N2"] and 150 < Tinv["H2"] and T0 > Tinv["He"]

# P benzene in a sealed vessel: largest warming for a 50.0 bar overpressure; air gap for 10.0 K
p1_dp, p1_V, p1_dT = 50.0, 1.00, 10.0
val.add("s25-p1-dp", "50.0")
val.add("s25-p1-ratio", sig(a_b / k_b, 3))
val.add("s25-p1-dTmax", sig(p1_dp / float(sig(a_b / k_b, 3))))
val.add("s25-p1-V", "1.00")
val.add("s25-p1-dT", "10.0")
val.add("s25-p1-dV", sig(a_b * p1_V * p1_dT * 1000))          # mL
val.add("s25-p1-alpha", sci(a_b, 4))                        # as printed in the table (flag N3)
assert sig(float(sci(a_b, 4)) * p1_V * p1_dT * 1000) == sig(a_b * p1_V * p1_dT * 1000)

# P isothermal throttling: heat per mole to keep N2 and He at 298 K over a 20.0 bar drop
p2_dp = -20.0
q_n2 = dHdp_n2 * p2_dp
q_he = dHdp_he * p2_dp
val.add("s25-p2-dp", sig(p2_dp))
val.add("s25-p2-dp-mag", sig(abs(p2_dp)))
val.add("s25-p2-n2-cp", sig(cpcv["N2"][0], 4))
val.add("s25-p2-he-cp", sig(cpcv["He"][0], 4))
val.add("s25-p2-n2-dHdp", sig(dHdp_n2))
val.add("s25-p2-he-dHdp", sig(dHdp_he))
val.add("s25-p2-n2-q", sig(q_n2))
val.add("s25-p2-he-q", sig(q_he))
val.add("s25-p2-he-q-mag", sig(abs(q_he)))
assert q_n2 > 0 > q_he

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("water alpha %.5e kappa %.5e ratio %.4f bar/K" % (a_w, k_w, a_w / k_w))
print("benzene alpha %.5e kappa %.5e ratio %.4f bar/K" % (a_b, k_b, a_b / k_b))
print("Cp-Cv N2 %.5f CO2 %.5f He %.5f R %.5f" % (cpcv["N2"][2], cpcv["CO2"][2], cpcv["He"][2], R))
print("dH/dp N2 %.4f CO2 %.4f He %.4f J/mol/bar" % (dHdp_n2, dHdp_co2, dHdp_he))
print("Tinv", {g: round(t, 2) for g, t in Tinv.items()})
print("E3 dV %.5f exact %.5f" % (e3_dV, e3_exact))
for k, t in val.items:
    print(k, t)
