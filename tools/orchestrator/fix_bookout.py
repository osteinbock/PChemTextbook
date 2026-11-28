"""Part V scripts: the earlier-chapter output path also works when the tree is book/ itself.
python -I fix_bookout.py <script> ..."""
import re
import sys

for p in sys.argv[1:]:
    s = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    lines = s.split(nl)
    for i, ln in enumerate(lines):
        m = re.match(r"^(BOOK_?OUT) = ", ln)
        if m:
            depth = 0
            j = i
            while True:
                depth += lines[j].count("(") - lines[j].count(")")
                if depth <= 0:
                    break
                j += 1
            var = m.group(1)
            fix = ('if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)'
                   + nl + '    %s = os.path.join(ROOT, "compute", "out")' % var)
            if "run inside book/ itself" not in s:
                lines.insert(j + 1, fix)
            break
    else:
        print("no BOOK_OUT in", p)
        continue
    open(p, "w", encoding="utf-8", newline="").write(nl.join(lines))
    print("patched", p)
