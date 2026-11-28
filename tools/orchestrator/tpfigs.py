"""Figure numbers of the third-party images in version 1: python -X utf8 -I tpfigs.py"""
import glob
import re

B = r"book"
aux = open(B + r"\book_print.aux", encoding="utf-8", errors="replace").read()
keys = ["guericke", "kamerlingh", "carnot_reflexions", "fraunhofer", "joule_paddle", "li2020",
        "boltzmann_grave", "lh2_sphere"]
for f in sorted(glob.glob(B + r"\src\ch[0-9][0-9]_[0-9][0-9].tex")):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", s, re.S):
        body = m.group(1)
        k = [x for x in keys if x in body]
        if not k:
            continue
        lab = re.search(r"\\label\{(fig-[^}]*)\}", body)
        num = None
        if lab:
            n = re.search(r"\\newlabel\{%s\}\{\{([^}]*)\}" % re.escape(lab.group(1)), aux)
            num = n.group(1) if n else None
        print(f.split("\\")[-1], k[0], lab.group(1) if lab else None, num)
