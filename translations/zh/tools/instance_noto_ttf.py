"""Static Regular (wght 400) and Bold (wght 700) TrueType instances of Noto Sans SC[wght].ttf
(google/fonts, OFL) with fontTools.varLib.instancer. Usage: python -I instance_sc.py <vf.ttf> <outdir>"""
import hashlib
import os
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

src, outdir = sys.argv[1], sys.argv[2]
for wght, style in ((400, "Regular"), (700, "Bold")):
    f = TTFont(src)
    inst = instancer.instantiateVariableFont(f, {"wght": wght})
    name = inst["name"]
    for rec in list(name.names):
        if rec.nameID in (16, 17, 25):
            name.removeNames(nameID=rec.nameID)
    name.setName("Noto Sans SC", 1, 3, 1, 0x409)
    name.setName(style, 2, 3, 1, 0x409)
    name.setName("Noto Sans SC %s" % style, 4, 3, 1, 0x409)
    name.setName("NotoSansSC-%s" % style, 6, 3, 1, 0x409)
    for pid, eid, lid in ((1, 0, 0),):
        name.removeNames(platformID=pid)
    os2 = inst["OS/2"]
    os2.usWeightClass = wght
    sel = os2.fsSelection & ~0b1100001     # clear ITALIC(0), BOLD(5), REGULAR(6)
    os2.fsSelection = sel | (1 << 5 if style == "Bold" else 1 << 6)
    inst["head"].macStyle = 1 if style == "Bold" else 0
    for t in ("STAT",):
        if t in inst:
            del inst[t]
    out = os.path.join(outdir, "NotoSansSC-%s.ttf" % style)
    inst.save(out)
    h = hashlib.sha256(open(out, "rb").read()).hexdigest()
    g = TTFont(out)
    print(out, os.path.getsize(out), h, "glyf" in g, "fvar" in g, g["OS/2"].usWeightClass,
          g["name"].getDebugName(1), g["name"].getDebugName(2))
