"""Section 23.1 Electronic transitions in molecules: every number, both figures, the table.

Writes compute/out/ch23_01.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch23_01_{fc,carotene}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, e, N_A, m_u (hbar = h/2 pi computed);
  nuclides I-127, N-14 relative_atomic_mass;
  species I2 diatomic_constants_X_huber_herzberg and diatomic_constants_B_huber_herzberg;
  species N2+ diatomic_constants_states_huber_herzberg (X, A, B);
  species O2 electronic_states_huber_herzberg (a and b term energies, as 19.3 printed them);
  species C40H56 uv_vis_absorption_hexane_photochemcad (lambda_max, epsilon_max, as 15.1 and 20.2)
    and uv_vis_spectrum_hexane_photochemcad (the measured band, added by this writer);
  species C6H6 uv_absorption_cyclohexane_photochemcad; C12H10N2 uv_vis_absorption_benzene_photochemcad
    (pi -> pi*) and n_pi_star_band_benzene_photochemcad (the weak band, added by this writer);
  species Ru(bpy)3^2+, Ni(H2O)6^2+, MnO4^- (added by this writer); materials ruby (added by this writer).

Registry-check findings (work/ch23/flags_registry.json) handled here:
  N2  azobenzene's n -> pi* coefficient: the stored 567 at 447.5 nm is a single-point spike. The
      script stores the data-file rows 420-475 nm and takes the maximum of a running mean over
      +/- 5 nm (41 points); it prints that maximum to two figures and its wavelength to the nm.
  N3  Ni(H2O)6^2+: the peer-reviewed source is J. Appl. Phys. 103, 103108 (2008); the values are
      the preprint's, unchanged; nothing to compute differently (note in the writer note).
  N5  angstrom values (r_e) are converted to pm here.
  N8  permanganate stored from McBeath et al. 2020 (abstract), with its condition (neutral pH).
  N1, N4, N6, N7 concern Chapter 24 entries not used here.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

H = const("h")
C = const("c")
E_CH = const("e")
NA = const("N_A")
M_U = const("m_u")
HBAR = H / (2 * math.pi)
CM_J = H * C * 100                 # J per cm-1
CM_EV = CM_J / E_CH                # eV per cm-1
EV_KJ = E_CH * NA / 1000           # kJ/mol per eV
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch23_01")


def f(s):
    return float(s)


def sci(x, n=3):
    """(mantissa, exponent) strings of x with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=3):
    return f(val.add(key, sig(x, n)))


def comma(s):
    """Thousands commas for prose and tables (values of 10,000 and more); never inside \\SI."""
    if "." in s or abs(float(s)) < 10000:
        return s
    return f"{int(s):,}"


def nuclide(name):
    return DATA["nuclides"][name]["relative_atomic_mass"]["value"]


# ---------------------------------------------------------------------------------------
# Entry and Figure 2: beta-carotene's band
# ---------------------------------------------------------------------------------------
car_key = species("C40H56", "uv_vis_absorption_hexane_photochemcad")
car_lam = car_key["lambda_max"]
val.add("s231-car-lam", f"{car_lam:.1f}")                      # 451.0, as 15.1 and 20.2 print it
val.add("s231-car-eps", comma(f"{car_key['epsilon_max']:d}"))  # 139,500
spec = np.array(species("C40H56", "uv_vis_spectrum_hexane_photochemcad"), dtype=float)
lam, eps = spec[:, 0], spec[:, 1]
assert abs(eps[np.argmin(abs(lam - car_lam))] - car_key["epsilon_max"]) < 1
NSM = 8                                   # running mean over +/- 2 nm (17 points of 0.25 nm)
sm = np.convolve(eps, np.ones(2 * NSM + 1) / (2 * NSM + 1), mode="same")
sm[:NSM] = np.nan
sm[-NSM:] = np.nan
band = (lam > 400) & (lam < 500)
peaks = [i for i in range(NSM + 12, len(lam) - NSM - 12)
         if band[i] and sm[i] == np.nanmax(sm[i - 12:i + 13])]
assert len(peaks) == 2, [lam[i] for i in peaks]
i_main, i_red = peaks
assert abs(lam[i_main] - car_lam) < 1.5
pk2 = round(lam[i_red])                                        # 476 nm, the long-wavelength peak
val.add("s231-car-pk2", str(pk2))
val.add("s231-car-pk2-rel", sig(sm[i_red] / sm[i_main], 2))   # 0.81
half = np.nanmax(sm) / 2
above = np.where(sm > half)[0]
hw_lo, hw_hi = round(lam[above[0]]), round(lam[above[-1]])     # 408 and 491 nm
val.add("s231-car-hw-lo", str(hw_lo))
val.add("s231-car-hw-hi", str(hw_hi))
fw_nm = hw_hi - hw_lo
val.add("s231-car-fw-nm", str(fw_nm))
fw_cm = 1e7 / hw_lo - 1e7 / hw_hi                              # from the printed wavelengths
val.add("s231-car-fw-cm", sig(fw_cm, 2))                       # 4100
dpk = 1e7 / car_lam - 1e7 / pk2                                # from the printed peaks
val.add("s231-car-dpk", sig(dpk, 2))                           # 1200
assert 1000 < dpk < 1400 and 3500 < fw_cm < 4500
VIS_LO = 400                                                   # conventional violet end of the visible, nm
val.add("s231-vis-lo", str(VIS_LO))

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

XL2, YL2 = (350, 560), (-0.5, 16.5)                            # axis limits, nm and 1e4 L mol-1 cm-1
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ax.axvspan(VIS_LO, XL2[1], color=GOLD_TINT, lw=0)
ax.plot(lam, eps / 1e4, color=GARNET, lw=1.2)
ax.set_xlim(*XL2)
ax.set_ylim(*YL2)
ax.set_xlabel(r"Wavelength, $\lambda$/nm")
ax.set_ylabel("Molar absorption coefficient,\n" + r"$\varepsilon$/(10$^4$ L mol$^{-1}$ cm$^{-1}$)")
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.annotate(r"$\lambda_\mathrm{max}$" + f" = {car_lam:.1f} nm",
            xy=(car_lam + 0.5, car_key["epsilon_max"] / 1e4 + 0.2),
            xytext=(car_lam + 12, 15.5), color=SLATE, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6))
ax.annotate(f"{pk2} nm", xy=(pk2 + 1, sm[i_red] / 1e4 + 0.3), xytext=(pk2 + 20, 12.6), color=SLATE,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6))
ax.text(VIS_LO + 3, 15.5, "visible →", color=SLATE, ha="left", va="center")
ax.text(VIS_LO - 3, 15.5, "ultraviolet", color=SLATE, ha="right", va="center")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch23_01_carotene." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch23_01_carotene.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["λ/nm", "ε/(L mol⁻¹ cm⁻¹), measured"])
    for x_, y_ in spec:                                       # every plotted point, 0.25 nm apart
        wtr.writerow([f"{x_:.2f}", f"{int(y_)}"])
# readings for the long description, taken from the smoothed band
slope = np.gradient(sm, lam)
reg = (lam > hw_lo) & (lam < car_lam - 10)                     # rising flank below the maximum
sh_nm = int(round(lam[reg][np.nanargmin(slope[reg])], -1))     # the shoulder, to 10 nm
tail = np.where((lam > pk2) & (sm < 0.03 * np.nanmax(sm)))[0]  # where the band has fallen to 3% of its peak
zero_nm = int(round(lam[tail[0]], -1))
assert 420 <= sh_nm <= 440 and 510 <= zero_nm <= 530, (sh_nm, zero_nm)
val.add("s231-fig2-alt", (
    "Graph of beta-carotene's absorption against wavelength: one broad band from about "
    f"{hw_lo} to {hw_hi} nm with two humps, in the blue."))
assert len(dict(val.items)["s231-fig2-alt"]) <= 150
val.add("s231-fig2-long", (
    f"The horizontal axis is the wavelength from {XL2[0]} to {XL2[1]} nm; the region from "
    f"{VIS_LO} nm on is shaded and labeled visible. The vertical axis is the molar absorption "
    f"coefficient up to {YL2[1]} in units of 10⁴ L mol⁻¹ cm⁻¹. The measured curve rises from about "
    f"{sig(eps[0] / 1e4, 2)} at {lam[0]:.0f} nm through a shoulder near {sh_nm} nm to its maximum, "
    f"{sig(car_key['epsilon_max'] / 1e4, 4)}, at {car_lam:.1f} nm, dips slightly, rises to a "
    f"second peak of about {sig(sm[i_red] / 1e4, 2)} at {pk2} nm, and then falls steeply to near "
    f"zero by {zero_nm} nm. It stays above half its maximum from {hw_lo} to {hw_hi} nm. Beyond "
    f"{zero_nm} nm the curve is baseline noise around zero, so the green, yellow, orange, and red "
    "light passes."))

# ---------------------------------------------------------------------------------------
# Labels: O2's three states (recomputed as 19.3 printed them)
# ---------------------------------------------------------------------------------------
O2S = {s["state"][0]: s["T_e"] for s in species("O2", "electronic_states_huber_herzberg")}
val.add("s231-o2-a-ev", sig(O2S["a"] * CM_EV, 3))              # 0.982
val.add("s231-o2-b-ev", sig(O2S["b"] * CM_EV, 3))              # 1.64

# ---------------------------------------------------------------------------------------
# Faster than the nuclei: time scales
# ---------------------------------------------------------------------------------------
I2X = species("I2", "diatomic_constants_X_huber_herzberg")
I2B = species("I2", "diatomic_constants_B_huber_herzberg")
t_light = car_lam * 1e-9 / C                                    # one period of the light at 451 nm
val.add("s231-t-light", sig(t_light * 1e15, 3))                 # fs
t_vib = 1 / (C * 100 * I2X["omega_e"])                          # one vibration of I2 (harmonic)
val.add("s231-t-vib", sig(t_vib * 1e15, 3))                     # fs
val.add("s231-t-ratio", sig(f(sig(t_vib * 1e15, 3)) / f(sig(t_light * 1e15, 3)), 2))

# ---------------------------------------------------------------------------------------
# Worked example: 0-0 factors of two displaced harmonic wells, equal (lower-state) frequency
# ---------------------------------------------------------------------------------------
HBAR_P = f(sci(HBAR, 4)[0]) * 10 ** int(sci(HBAR, 4)[1])        # 1.055e-34 J s, as printed
C_P = f(sig(C * 100 / 1e10, 4)) * 1e10                          # 2.998e10 cm s-1, as printed
val.add("s231-ex-c", sig(C * 100 / 1e10, 4))
N2P = {s["state"][0]: s for s in species("N2+", "diatomic_constants_states_huber_herzberg")}
m_n, m_i = nuclide("N-14"), nuclide("I-127")
ex = {}
for key, m_at, low, up in (("n", m_n, N2P["X"], N2P["B"]), ("i", m_i, I2X, I2B),
                           ("na", m_n, N2P["X"], N2P["A"])):
    m_digits = 7                                                # 14.00307 as 16.3 prints it; 126.9045
    mu_u = f(sig(m_at, m_digits)) / 2                           # from the printed atomic mass
    # chapter editor (flag C11): reduced mass and m_u at four figures, the precision the chain keeps
    mu_kg_s = sig(f(sig(mu_u, 4)) * f(sig(M_U * 1e27, 4)) * 1e-27, 4)   # from the printed mu and m_u, kg
    wn = low["omega_e"]
    om = 2 * math.pi * C_P * wn                                  # printed c, cm s-1
    om_m, om_e = sci(om, 4)
    om_p = f(om_m) * 10 ** int(om_e)
    a = f(mu_kg_s) * om_p / HBAR_P                                # mu omega / hbar, m-2, from printed
    a_m, a_e = sci(a, 4)
    a_p = f(a_m) * 10 ** int(a_e)
    dre_pm = (up["r_e"] - low["r_e"]) * 100                    # angstrom -> pm
    # printed bond lengths: N2+ at 0.1 pm as 19.3 prints them; I2 at 0.01 pm (the stored digits);
    # the displacement is the difference of the printed values (printed results from printed inputs)
    if key == "i":
        re_low_s, re_up_s = f"{low['r_e'] * 100:.2f}", f"{up['r_e'] * 100:.2f}"
        dre_s = f"{f(re_up_s) - f(re_low_s):.2f}"
    else:
        re_low_s, re_up_s = sig(low["r_e"] * 100, 4), sig(up["r_e"] * 100, 4)
        dre_s = f"{f(re_up_s) - f(re_low_s):.1f}"
    expo = a_p * (f(dre_s) * 1e-12) ** 2 / 2
    expo_s = sig(expo, 3)
    fc = math.exp(-f(expo_s))
    ex[key] = dict(mu_u=mu_u, mu_kg=mu_kg_s, wn=wn, om=(om_m, om_e), a=(a_m, a_e), dre=dre_s,
                   expo=expo_s, fc=fc, a_exact=mu_u * M_U * om / HBAR, dre_m=dre_pm * 1e-12,
                   re_low_s=re_low_s, re_up_s=re_up_s)
    p = f"s231-ex-{key}"
    val.add(p + "-mu-u", sig(mu_u, 4))
    val.add(p + "-mu-kg-m", sci(f(mu_kg_s), 4)[0])
    val.add(p + "-mu-kg-e", sci(f(mu_kg_s), 4)[1])
    val.add(p + "-wn", f"{wn:.1f}" if key != "i" else f"{wn:.3f}")
    val.add(p + "-om-m", om_m)
    val.add(p + "-om-e", om_e)
    val.add(p + "-a-m", a_m)
    val.add(p + "-a-e", a_e)
    val.add(p + "-dre", dre_s.lstrip("-"))
    val.add(p + "-expo", expo_s)
    if fc > 0.01:
        val.add(p + "-fc", sig(fc, 2))
    else:
        add_sci(p + "-fc", fc, 2)
    val.add(p + "-re-low", re_low_s)                           # pm
    val.add(p + "-re-up", re_up_s)
val.add("s231-ex-mn", sig(m_n, 7))
val.add("s231-ex-dre-ratio", sig(abs(f(ex["i"]["dre"]) / f(ex["n"]["dre"])), 2))   # 8.5, from the printed values
val.add("s231-ex-mi", sig(m_i, 7))
val.add("s231-ex-hbar-m", sci(HBAR, 4)[0])
val.add("s231-ex-hbar-e", sci(HBAR, 4)[1])
val.add("s231-ex-mu-unit", sig(M_U * 1e27, 4))                 # 1.661 (x 1e-27 kg; flag C11)
assert ex["n"]["fc"] > 0.5 and ex["i"]["fc"] < 1e-10
# the closed form checked against a numerical overlap of the two Gaussians (equal widths)
for key in ("n", "i"):
    a_, d_ = ex[key]["a_exact"], ex[key]["dre_m"]
    x = np.linspace(-12, 12, 200001) / math.sqrt(a_) + d_ / 2
    g0 = (a_ / math.pi) ** 0.25 * np.exp(-a_ * x ** 2 / 2)
    g1 = (a_ / math.pi) ** 0.25 * np.exp(-a_ * (x - d_) ** 2 / 2)
    ov = np.sum(g0 * g1) * (x[1] - x[0])
    assert abs(ov ** 2 / math.exp(-a_ * d_ ** 2 / 2) - 1) < 1e-6, key


# Full numerical overlaps: Morse curves from the stored omega_e and omega_e x_e of both states,
# each with its own frequency; grid solution of the radial Schroedinger equation (finite differences)
def morse_params(st, mu_kg):
    we, wx = st["omega_e"], st["omega_e_x_e"]
    de = we ** 2 / (4 * wx)                                      # cm-1, the Morse depth
    beta = 2 * math.pi * C * 100 * we * math.sqrt(mu_kg / (2 * de * CM_J))
    return de, beta, st["r_e"] * 1e-10, st.get("T_e", 0.0)


def morse_v(st, mu_kg, r):
    de, beta, re, te = morse_params(st, mu_kg)
    return te + de * (1 - np.exp(-beta * (r - re))) ** 2         # cm-1


def levels(st, mu_kg, r, n):
    dr = r[1] - r[0]
    t = HBAR ** 2 / (2 * mu_kg * dr ** 2)
    w, v = eigh_tridiagonal(morse_v(st, mu_kg, r) * CM_J + 2 * t, -t * np.ones(len(r) - 1),
                            select="i", select_range=(0, n - 1))
    return w / CM_J, v / math.sqrt(dr)


mu_i = m_i / 2 * M_U
R_I = np.linspace(2.2e-10, 7.0e-10, 7000)
dR_I = R_I[1] - R_I[0]
wX, vX = levels(I2X, mu_i, R_I, 1)
de_b = morse_params(I2B, mu_i)[0]
nb_bound = int(I2B["omega_e"] / (2 * I2B["omega_e_x_e"]) - 0.5) + 1   # Morse bound levels v' = 0 .. vmax
wB, vB = levels(I2B, mu_i, R_I, nb_bound)
ovl = vB.T @ vX[:, 0] * dR_I
fcB = ovl ** 2
# completeness: over every state of the grid (bound and the discretized continuum) the factors add to 1
dr_ = dR_I
t_ = HBAR ** 2 / (2 * mu_i * dr_ ** 2)
w_all, v_all = eigh_tridiagonal(morse_v(I2B, mu_i, R_I) * CM_J + 2 * t_, -t_ * np.ones(len(R_I) - 1))
fc_all = ((v_all / math.sqrt(dr_)).T @ vX[:, 0] * dR_I) ** 2
assert abs(fc_all.sum() - 1) < 1e-6
# version 2 (PC-723): on the 7 angstrom grid the top three of the nb_bound lowest states are box
# states above the dissociation limit; the bound-level share is taken on a grid extended to
# 12 angstrom with the same spacing, where all nb_bound states lie below the limit (0.932, not 0.935)
R_IE = np.arange(R_I[0], 12.0e-10, dR_I)
wXe, vXe = levels(I2X, mu_i, R_IE, 1)
wBe, vBe = levels(I2B, mu_i, R_IE, nb_bound)
assert np.all(wBe < de_b + I2B["T_e"])
fcB_bound = (vBe.T @ vXe[:, 0] * dR_I) ** 2
assert int(np.argmax(fcB_bound)) == int(np.argmax(fcB))
val.add("s231-fc-sum-bound", sig(fcB_bound.sum(), 2))          # share in the bound levels
v_peak = int(np.argmax(fcB))
val.add("s231-fc-vpeak", str(v_peak))                          # 32
val.add("s231-fc-peak", sig(fcB[v_peak], 2))
nu_lines = wB - wX[0]                                          # cm-1, lines from v'' = 0
assert abs(nu_lines[0] - I2B["nu_00"]) < 1.0                   # Morse 0-0 reproduces the stored nu_00
lam_peak = 1e7 / nu_lines[v_peak]
val.add("s231-fc-lampeak", sig(lam_peak, 3))                   # nm
val.add("s231-i2-lam00", sig(1e7 / I2B["nu_00"], 3))           # 636 nm, the 0-0 line
v_land_e = float(morse_v(I2B, mu_i, np.array([I2X["r_e"] * 1e-10]))[0])
v_land = int(np.argmin(abs(wB - v_land_e)))
val.add("s231-fc-vland", str(v_land))                          # 37
assert v_land > v_peak
add_sci("s231-fc-i-num", fcB[0], 2)                            # Morse 0-0, two frequencies
mu_n = m_n / 2 * M_U
R_N = np.linspace(0.85e-10, 1.6e-10, 6000)
dR_N = R_N[1] - R_N[0]
wNX, vNX = levels(N2P["X"], mu_n, R_N, 1)
wNB, vNB = levels(N2P["B"], mu_n, R_N, 3)
fcN = ((vNB.T @ vNX[:, 0]) * dR_N) ** 2
val.add("s231-fc-n-num", sig(fcN[0], 2))
assert abs(fcN[0] - ex["n"]["fc"]) < 0.05

# Figure 1 ----------------------------------------------------------------------------------
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.7), gridspec_kw=dict(height_ratios=[1.45, 1]))
fig.subplots_adjust(hspace=0.36)
rr = np.linspace(2.35e-10, 4.8e-10, 900)
ev = CM_EV
VXc = morse_v(I2X, mu_i, rr) * ev
VBc = morse_v(I2B, mu_i, rr) * ev
axa.plot(rr * 1e12, VXc, color=GARNET, lw=1.4)
axa.plot(rr * 1e12, VBc, color=BLUE, lw=1.4, ls=(0, (5, 2)))
g0_e = wX[0] * ev
psi_plot = vX[:, 0] / np.max(np.abs(vX[:, 0])) * 0.32
sel = (R_I > 2.45e-10) & (R_I < 2.9e-10)
axa.plot(R_I[sel] * 1e12, g0_e + np.abs(psi_plot[sel]), color=GARNET, lw=1.0)
_vx = morse_v(I2X, mu_i, R_I) * ev
_in = R_I[_vx <= g0_e]
axa.plot([_in[0] * 1e12, _in[-1] * 1e12], [g0_e, g0_e], color=SLATEB, lw=0.7)
for v_, lab in ((0, "$v$′ = 0"), (v_peak, f"$v$′ = {v_peak}")):
    e_ = wB[v_] * ev
    vb = morse_v(I2B, mu_i, R_I) * ev
    inside = R_I[vb <= e_]
    axa.plot([inside[0] * 1e12, inside[-1] * 1e12], [e_, e_], color=SLATEB, lw=0.7)
    if v_ == 0:
        axa.text((inside[0] + inside[-1]) * 0.5e12, e_ - 0.05, lab, color=SLATE, ha="center", va="top")
    else:
        axa.text(390, e_ + 0.06, lab, color=SLATE, ha="center", va="bottom")
re_x = I2X["r_e"] * 100
axa.annotate("", xy=(re_x, v_land_e * ev), xytext=(re_x, g0_e + 0.33),
             arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.0, mutation_scale=8))
axa.text(re_x + 4, 1.3, "vertical\ntransition", color=SLATE, ha="left", va="center")
axa.text(430, 0.75, "X state", color=GARNET, ha="center", va="center")
axa.text(440, 2.15, "B state", color=BLUE, ha="center", va="center")
XL1, YL1 = (235, 480), (0, 2.85)                               # panel (a) limits, pm and eV
axa.set_xlim(*XL1)
axa.set_ylim(*YL1)
axa.set_xlabel("Internuclear distance, $R$/pm")
axa.set_ylabel("Energy, $E$/eV")
axa.text(470, 2.72, "(a)", ha="right", va="center", fontweight="bold")
vv = np.arange(len(fcB))
VSHOW = 70
axb.vlines(vv[:VSHOW + 1], 0, fcB[:VSHOW + 1], color=BLUE, lw=1.3)
axb.set_xlim(-1.5, VSHOW + 1.5)
axb.set_ylim(0, 0.036)
axb.set_yticks([0, 0.01, 0.02, 0.03])
axb.set_xlabel("Upper vibrational level, $v$′")
axb.set_ylabel("Franck–Condon factor")
axb.text(v_peak + 2, fcB[v_peak] + 0.0012, f"$v$′ = {v_peak}", color=SLATE, ha="left", va="center")
axb.text(0.5, 0.0325, "(b)", ha="left", va="center", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch23_01_fc." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch23_01_fc.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    # one header per column (an empty header cell fails axe's empty-table-header rule); the first
    # column names the panel, so that no row pairs a v′ of panel (b) with an R of panel (a)
    # version 2 (PC-838): the drawn ground-state wavefunction gets its own column, as plotted: the
    # level energy plus the scaled |psi| (an offset trace, not an energy), only where it is drawn
    wtr.writerow(["Panel", "v′", "Franck–Condon factor from v″ = 0", "line wavenumber/cm⁻¹",
                  "R/pm", "X state E/eV", "B state E/eV",
                  "X state v″ = 0 wavefunction, scaled and drawn on its level/eV"])
    for k_ in range(VSHOW + 1):
        wtr.writerow(["(b)", str(k_), f"{fcB[k_]:.5f}", f"{nu_lines[k_]:.1f}", "", "", "", ""])
    for r_ in np.arange(240e-12, 481e-12, 5e-12):
        drawn = R_I[sel][0] <= r_ <= R_I[sel][-1]
        psi_col = (f"{g0_e + float(np.interp(r_, R_I, np.abs(psi_plot))):.4f}" if drawn else "")
        wtr.writerow(["(a)", "", "", "", f"{r_ * 1e12:.0f}",
                      f"{float(morse_v(I2X, mu_i, np.array([r_]))[0]) * ev:.4f}",
                      f"{float(morse_v(I2B, mu_i, np.array([r_]))[0]) * ev:.4f}", psi_col])
FC_SMALL = 1e-3
v_first = int(np.argmax(fcB > FC_SMALL))                       # first v′ whose factor exceeds 0.001
val.add("s231-fig1-alt", (
    "Two iodine potential curves with a vertical arrow from the lower well, and a stick plot of "
    f"Franck–Condon factors peaking at v′ = {v_peak}."))
assert len(dict(val.items)["s231-fig1-alt"]) <= 150
val.add("s231-fig1-long", (
    f"Panel (a) plots energy in eV, from {YL1[0]} to {YL1[1]}, against the internuclear distance from "
    f"{XL1[0]} to {XL1[1]} pm. The solid X-state curve has its minimum at {ex['i']['re_low_s']} pm; its "
    f"lowest vibrational level is drawn {sig(g0_e * 1000, 2)} meV above the minimum with the "
    "bell-shaped ground-state wavefunction on it. The dashed B-state curve has its minimum "
    f"{sig(I2B['T_e'] * ev, 3)} eV up, at {ex['i']['re_up_s']} pm, to the right of the X minimum. "
    f"A vertical arrow rises from the X-state level to the B curve at {sig(v_land_e * ev, 3)} eV, on "
    f"its steep inner wall. Short lines mark the B levels v′ = 0 and v′ = {v_peak}. Panel (b) plots "
    f"the computed Franck–Condon factors against v′ from 0 to {VSHOW}: they stay below "
    f"{FC_SMALL:g} up to v′ = {v_first - 1}, rise to a maximum of {sig(fcB[v_peak], 2)} at "
    f"v′ = {v_peak}, and fall off slowly beyond it. The data table lists the two panels in "
    "separate rows."))

# ---------------------------------------------------------------------------------------
# Where color comes from: Table 1 and the text
# ---------------------------------------------------------------------------------------
bz = species("C6H6", "uv_absorption_cyclohexane_photochemcad")
azo = species("C12H10N2", "uv_vis_absorption_benzene_photochemcad")
azo_n = np.array(species("C12H10N2", "n_pi_star_band_benzene_photochemcad"), dtype=float)
NAZ = 20                                                       # running mean over +/- 5 nm (41 points)
azs = np.convolve(azo_n[:, 1], np.ones(2 * NAZ + 1) / (2 * NAZ + 1), mode="valid")
azl = azo_n[NAZ:-NAZ, 0]
j = int(np.argmax(azs))
azo_n_lam = round(azl[j])                                      # 446 nm
azo_n_eps = sig(azs[j], 2)                                     # 520
val.add("s231-azo-avg", sig(NAZ * 0.25, 1))                     # +/- 5 nm
assert azo_n_lam == 446 and azo_n_eps == "520", (azl[j], azs[j])
ru = species("Ru(bpy)3^2+", "absorption_emission_water_photochemcad")
ni = species("Ni(H2O)6^2+", "dd_absorption_euser")[0]          # the 720 nm maximum
mn = species("MnO4^-", "absorption_mcbeath")
TAB = [  # key, lambda string (whole nm, except the two rows below), epsilon string
    # chapter editor (flags C2, C3): beta-carotene and benzene to 0.1 nm, as 15.1, 16.1, 20.2, 22.1
    # and 23.1's own text print them; the column is decimal-aligned in print
    ("car", sig(car_lam, 4), comma(f"{car_key['epsilon_max']:d}")),
    ("bz", sig(bz['wavelength'], 4), f"{bz['epsilon']:d}"),
    ("azopp", f"{azo['pi_pi_star']['lambda_max']:.0f}", comma(f"{azo['pi_pi_star']['epsilon_max']:d}")),
    ("azonp", str(azo_n_lam), azo_n_eps),
    ("ru", f"{ru['lambda_abs_max']:.0f}", comma(f"{ru['epsilon_max']:d}")),
    ("mn", f"{mn['lambda_max']:.0f}", str(mn["epsilon"])),
    ("ni", f"{ni['lambda_max']:.0f}", f"{ni['epsilon']:.1f}"),
]
for k_, l_, e_ in TAB:
    val.add(f"s231-tab-{k_}-lam", l_)
    val.add(f"s231-tab-{k_}-eps", e_)
E = {k_: f(e_.replace(",", "")) for k_, _, e_ in TAB}
val.add("s231-azo-ratio", sig(E["azopp"] / E["azonp"], 2))     # 43, from the printed values
val.add("s231-carni-ratio", comma(sig(E["car"] / E["ni"], 2)))  # 66,000
val.add("s231-mnni-ratio", sig(E["mn"] / E["ni"], 2))          # 1600
# ruby (approximate band positions, as printed in the source)
rb = DATA["materials"]["ruby"]["dd_absorption_bands_cook"]["value"]
val.add("s231-ruby-y-cm", comma(str(rb["Y_4T1g_wavenumber"])))
val.add("s231-ruby-u-cm", comma(str(rb["U_4T2g_wavenumber"])))
val.add("s231-ruby-y-nm", sig(1e7 / rb["Y_4T1g_wavenumber"], 2))     # 400
val.add("s231-ruby-u-nm", sig(1e7 / rb["U_4T2g_wavenumber"], 2))     # 560
val.add("s231-ruby-w-nm", sig(1e7 / rb["red_window_below"], 2))      # 630

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P azobenzene (chapter editor, flag C15, replacing an item on photon arithmetic alone): the photon
# energies of the two bands of Table 1 and their difference, which in the orbital picture is the
# height of the lone-pair orbital n above the bonding pi orbital (both bands end on pi*).
# Constants at four figures; the wavelengths are whole nm, so the energies carry three figures.
h4, c4, na4 = sig(H * 1e34, 4), sig(C * 1e-8, 4), sig(NA * 1e-23, 4)
e4 = sig(E_CH * 1e19, 4)
val.add("s231-p-h", h4)
val.add("s231-p-c", c4)
val.add("s231-p-na", na4)
val.add("s231-p-e", e4)
hc_p = add_sci("s231-p-hc", f(h4) * 1e-34 * f(c4) * 1e8, 4)    # 1.986e-25 J m
az_ev = {}
for k_ in ("azopp", "azonp"):
    lam_ = f(dict(val.items)[f"s231-tab-{k_}-lam"])
    ej_ = add_sci(f"s231-p-{k_}-j", hc_p / (lam_ * 1e-9), 3)
    az_ev[k_] = f(val.add(f"s231-p-{k_}-ev", sig(ej_ / (f(e4) * 1e-19), 3)))
dev = az_ev["azopp"] - az_ev["azonp"]                          # from the printed energies
val.add("s231-p-azo-dev", f"{dev:.2f}")
val.add("s231-p-azo-dkj", sig(dev * f(e4) * 1e-19 * f(na4) * 1e23 / 1000, 3))
assert 1.0 < dev < 1.2, dev
# P fc with the B-state frequency of iodine
om_b = 2 * math.pi * C_P * I2B["omega_e"]
ob_m, ob_e = sci(om_b, 4)
a_b = f(ex["i"]["mu_kg"]) * f(ob_m) * 10 ** int(ob_e) / HBAR_P
ab_m, ab_e = sci(a_b, 4)
expo_b = f(ab_m) * 10 ** int(ab_e) * (f(ex["i"]["dre"]) * 1e-12) ** 2 / 2
val.add("s231-p-ib-wn", f"{I2B['omega_e']:.3f}")
val.add("s231-p-ib-om-m", ob_m)
val.add("s231-p-ib-om-e", ob_e)
val.add("s231-p-ib-a-m", ab_m)
val.add("s231-p-ib-a-e", ab_e)
expo_b_s = val.add("s231-p-ib-expo", sig(expo_b, 3))
fcb = math.exp(-f(expo_b_s))
fcb_p = add_sci("s231-p-ib-fc", fcb, 2)
fci_p = f(sci(ex["i"]["fc"], 2)[0]) * 10 ** int(sci(ex["i"]["fc"], 2)[1])
add_sci("s231-p-ib-ratio", fcb_p / fci_p, 2)
# P bond change from a 0-0 share (the Key idea read backward): O2+ b 4Sigma_g- <- a 4Pi_u.
# The share comes from the same Morse calculation as Figure 1, each state with its own constants;
# the student inverts Eq. fc00 with the lower (a) state's frequency.
O2P = {s["state"][0]: s for s in species("O2+", "diatomic_constants_states_huber_herzberg")}
m_o = nuclide("O-16")
mu_o = m_o / 2 * M_U
R_O = np.linspace(1.0e-10, 1.9e-10, 6000)
dR_O = R_O[1] - R_O[0]
_, vOa = levels(O2P["a"], mu_o, R_O, 1)
_, vOb = levels(O2P["b"], mu_o, R_O, 1)
fc_o = float(((vOb.T @ vOa[:, 0]) * dR_O)[0] ** 2)
share_s = val.add("s231-p-o-share", sig(fc_o, 2))
val.add("s231-p-o-wn", f"{O2P['a']['omega_e']:.2f}")
mo_s = val.add("s231-p-o-m", sig(m_o, 7))                       # 15.99491
muo_u = val.add("s231-p-o-mu-u", sig(f(mo_s) / 2, 4))          # 7.997 (flag C11)
muo_kg = f(sig(f(muo_u) * f(sig(M_U * 1e27, 4)) * 1e-27, 4))
add_sci("s231-p-o-mu-kg", muo_kg, 4)
om_o = add_sci("s231-p-o-om", 2 * math.pi * C_P * O2P["a"]["omega_e"], 4)
a_o = add_sci("s231-p-o-a", muo_kg * om_o / HBAR_P, 4)
s_o = f(val.add("s231-p-o-expo", sig(-math.log(f(share_s)), 3)))
dre_o = math.sqrt(2 * s_o / a_o) * 1e12                          # pm, from the printed values
val.add("s231-p-o-dre", sig(dre_o, 3))
oa_s, ob_s = f"{O2P['a']['r_e'] * 100:.2f}", f"{O2P['b']['r_e'] * 100:.2f}"
val.add("s231-p-o-re-a", oa_s)
val.add("s231-p-o-re-b", ob_s)
val.add("s231-p-o-dre-meas", f"{f(oa_s) - f(ob_s):.2f}")
assert 0.1 < fc_o < 0.5 and abs(dre_o - (f(oa_s) - f(ob_s))) < 1.5, (fc_o, dre_o)
# C progression (equal frequencies): Poisson factors with S = the exponent; the strongest v'
S_i = f(ex["i"]["expo"])
v_poisson = int(math.floor(S_i)) if S_i != int(S_i) else int(S_i) - 1
val.add("s231-c-vmax", str(v_poisson))                         # 25
val.add("s231-c-vmax1", str(v_poisson + 1))
pois = [math.exp(-S_i + k * math.log(S_i) - math.lgamma(k + 1)) for k in range(200)]
assert abs(sum(pois) - 1) < 1e-12 and int(np.argmax(pois)) == v_poisson
val.add("s231-c-pmax", sig(max(pois), 2))
# C Gaussian overlap: microstates of (1 pi_g)^2 by Eq. 18.x: 4 spin-orbitals, 2 electrons
val.add("s231-c-w", str(math.comb(4, 2)))                       # 6

for key, text in val.items:
    if key.endswith(("-alt", "-long")):
        assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("carotene: peaks", lam[i_main], lam[i_red], "half", hw_lo, hw_hi, "fw cm", fw_cm, "dpk", dpk)
print("ex:", {k: (v["expo"], v["fc"]) for k, v in ex.items()})
print("Morse I2: v_peak", v_peak, "fc", fcB[v_peak], "lam", lam_peak, "v_land", v_land, "sum bound", fcB_bound.sum(),
      "fc00", fcB[0], "N2+ fc00", fcN[0], "De_B", de_b)
print("azo n-pi*", azl[j], azs[j], "ratios", E["azopp"] / E["azonp"], E["car"] / E["ni"], E["mn"] / E["ni"])
print("P azo eV", az_ev, dev, "P I2 B", expo_b, fcb, "C vmax", v_poisson)
