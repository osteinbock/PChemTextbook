"""Characterize the pixel differences of the English rebuild (2026-11-26): text under each differing box, largest
sample difference, and old/new crops at 300 dpi for one page."""
import sys

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
A = pymupdf.open("releases/OpenPChem_v2.1.1_2026-11-25.pdf")
B = pymupdf.open("book/book_print.pdf")
for pno, box in ((30, (258, 228, 263, 237)), (73, (105, 236, 106, 238)), (75, (111, 202, 373, 892)), (632, (158, 110, 666, 605))):
    i = pno - 1
    pa, pb = A[i].get_pixmap(dpi=100, alpha=False), B[i].get_pixmap(dpi=100, alpha=False)
    sa, sb = pa.samples, pb.samples
    mx = max(abs(x - y) for x, y in zip(sa, sb))
    # the text under the box (100 dpi px -> pt)
    r = pymupdf.Rect(box[0] * 0.72 - 3, box[1] * 0.72 - 3, box[2] * 0.72 + 3, box[3] * 0.72 + 3)
    ta = A[i].get_textbox(r).strip().replace("\n", " ")[:80]
    tb = B[i].get_textbox(r).strip().replace("\n", " ")[:80]
    print("p. %d: largest sample difference %d of 255; text old %r new %r" % (pno, mx, ta, tb))
    if pno == 30:
        clip = pymupdf.Rect(r.x0 - 40, r.y0 - 10, r.x1 + 40, r.y1 + 10)
        A[i].get_pixmap(dpi=400, clip=clip).save("work/v211/hf_diff_p30_old.png")
        B[i].get_pixmap(dpi=400, clip=clip).save("work/v211/hf_diff_p30_new.png")
