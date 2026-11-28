
# ---- six-panel proposal (test only): the book's four surfaces plus 3p_z (cut away) and 4f_xyz ----
import orbext as X  # noqa: E402

SURF["3pz"] = X.S3
SURF["4fxyz"] = X.S4
REACH3["3pz"] = X.reach["3p"]
REACH3["4fxyz"] = X.reach["4f"]
AX3["3pz"] = 32.0
AX3["4fxyz"] = 45.0
for _k in AX3:
    assert AX3[_k] > 1.5 * REACH3[_k], (_k, REACH3[_k])
ELEV3["3pz"] = 6.0
ELEV3["1s"] = 6.0
ELEV3["4fxyz"] = 22.0
AZ6 = {}
CUT6 = {"3pz": lambda cen: (cen[:, 0] > 0) & (cen[:, 1] < 0)}   # front quarter (azimuth -45)


def mark3p(u, which, frac=0.5):
    """Point of the inner (0) or outer (1) 3p_z lobe along u, frac between its radii."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    h = X.H3P[which]
    q = X.C3P / abs(float(X.A_3pz(u[None])[0]))
    a, b = X.radii(h, np.array([q]))
    return (a[0] + frac * (b[0] - a[0])) * u


def mark4f(u):
    u = np.asarray(u, float) / np.linalg.norm(u)
    q = X.C4F / abs(float(X.A_fxyz(u[None])[0]))
    a, b = X.radii(X.H4F[0], np.array([q]))
    return 0.5 * (a[0] + b[0]) * u


PAN6 = [("1s", "1s"), ("2pz", r"2p$_z$"), ("3pz", r"3p$_z$, cut open"), ("3dz2", r"3d$_{z^2}$"),
        ("3dxy", r"3d$_{xy}$"), ("4fxyz", r"4f$_{xyz}$")]
fig = plt.figure(figsize=(3.25, 4.875))
for i, (name, title) in enumerate(PAN6):
    col, row = i % 2, i // 2
    ax = fig.add_axes([0.5 * col - 0.03, (2 - row) / 3 - 0.013, 0.56, 0.36], projection="3d")
    ax.computed_zorder = False
    L = AX3[name]
    az = AZ6.get(name, AZIM3)
    e, a = math.radians(ELEV3[name]), math.radians(az)
    vview = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    up = np.array([0.0, 0.0, 1.0]) - vview[2] * vview
    up /= np.linalg.norm(up)
    light = vview + 0.7 * up + 0.6 * np.cross(up, vview)
    light /= np.linalg.norm(light)
    polys, cols = [], []
    for grid, sgn in SURF[name]:
        p_, c_ = quads3(grid, sgn, light)
        if name in CUT6:
            keep = ~CUT6[name](p_.mean(axis=1))
            p_, c_ = p_[keep], c_[keep]
        polys.append(p_)
        cols.append(c_)
    pc = Poly3DCollection(np.concatenate(polys), facecolors=np.concatenate(cols),
                          edgecolors=np.concatenate(cols), linewidths=0.15, zorder=2)
    pc.set_rasterized(True)
    for vec, lab in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
        vv = np.array(vec, float) * L
        ax.plot([-vv[0], vv[0]], [-vv[1], vv[1]], [-vv[2], vv[2]], color=SLATEB, lw=0.6, zorder=1)
        ax.text(*(1.1 * vv), f"${lab}$", color=SLATE, ha="center", va="center", fontsize=8,
                zorder=4)
    ax.add_collection3d(pc)
    if name == "1s":
        marks = [(np.zeros(3), +1)]
    elif name == "2pz":
        marks = [(mid3(name, (0, 0, 1), +1), +1), (mid3(name, (0, 0, -1), -1), -1)]
    elif name == "3pz":
        marks = [(mark3p((0, 0, 1), 0), +1), (mark3p((0, 0, -1), 0), -1),
                 (mark3p((0, 0, 1), 1, 0.35), -1), (mark3p((0, 0, -1), 1, 0.35), +1)]
    elif name == "3dz2":
        hor = np.array([vview[0], vview[1], 0.0])
        marks = [(mid3(name, (0, 0, 1), +1), +1), (mid3(name, (0, 0, -1), +1, 0.72), +1),
                 (mid3(name, hor, -1), -1)]
    elif name == "3dxy":
        marks = [(mid3(name, (S3 * a_, S3 * b_, 0), a_ * b_), a_ * b_)
                 for a_ in (1, -1) for b_ in (1, -1)]
    else:   # 4f_xyz: label the lobes that face the viewer
        marks = []
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    d = np.array([sx, sy, sz], float)
                    if d @ vview > 0:
                        marks.append((mark4f(d), int(sx * sy * sz)))
    for pt, sgn in marks:
        ax.text(*pt, "+" if sgn > 0 else "−", color=SLATE if sgn > 0 else "white",
                ha="center", va="center", fontsize=9, fontweight="bold", zorder=5)
    lim = 0.74 * L
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=ELEV3[name], azim=az)
    ax.set_axis_off()
    ax.text2D(0.08, 0.92, title, transform=ax.transAxes, ha="left", va="top", fontsize=8.5)
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(FIG, f"orb3d_six_v3.{ext}"), dpi=300)
plt.close(fig)
print("six-panel test written")
