"""Regression inventory of the book's LaTeX sources (version 2 sprint).

Usage:  python -I inventory.py <src-root> <out-dir> [--chapters 2,5]

<src-root> holds src/, compute/ (with compute/out/) and registry/: the exported tag v1.0
(work/v2/regression/v1src/book), book/, or a sandbox such as sandboxes/v2c02.

Writes <out-dir>/chNN.json (one per chapter; "other.json" for front and back matter),
<out-dir>/book.json (counts, dangling refs, undefined values, orphan items and solutions) and
<out-dir>/counts.csv, <out-dir>/items.csv. compare.py imports build() from here.
"""
import bisect
import csv
import datetime
import glob
import hashlib
import json
import os
import re
import sys

BOX_KINDS = ["example", "derivation", "quick", "misconception", "practice", "lookback",
             "mathnote", "tryit"]
TITLED = {"example", "derivation", "practice", "lookback"}
MATH_ENVS = {"equation", "equation*", "align", "align*", "gather", "gather*", "multline",
             "multline*", "flalign", "flalign*", "eqnarray", "eqnarray*",
             "eqchain", "eqchain*"}  # eqchain: one line in print, align in HTML (pass 15, 2026-11-22)
FIG_ENVS = {"figure", "figure*"}
TAB_ENVS = {"table", "table*"}
LABEL_KINDS = ["eq", "fig", "tab", "tbl", "ex", "der", "prc", "chl", "sec"]


# ------------------------------------------------------------------------------- helpers
def norm(s):
    """Collapse whitespace."""
    return re.sub(r"\s+", " ", s).strip()


def sha(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def strip_comments(t):
    """Blank out LaTeX comments (unescaped % to end of line), keeping offsets and newlines."""
    out = []
    for line in t.split("\n"):
        cut, nb = None, 0
        for i, c in enumerate(line):
            if c == "\\":
                nb += 1
                continue
            if c == "%" and nb % 2 == 0:   # "\%" is a percent sign; "\\%" starts a comment
                cut = i
                break
            nb = 0
        out.append(line if cut is None else line[:cut] + " " * (len(line) - cut))
    return "\n".join(out)


def read_group(t, i):
    """t[i] is '{' (after optional whitespace): return (content, index after closing brace)."""
    n = len(t)
    while i < n and t[i] in " \t\n":
        i += 1
    if i >= n or t[i] != "{":
        return None, i
    depth, j = 0, i
    while j < n:
        c = t[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return t[i + 1:j], j + 1
        j += 1
    return t[i + 1:], n


def read_opt(t, i):
    """Optional [..] argument: return (content or None, index after it)."""
    j = i
    while j < len(t) and t[j] in " \t":
        j += 1
    if j < len(t) and t[j] == "[":
        depth = 0
        k = j
        while k < len(t):
            if t[k] == "[":
                depth += 1
            elif t[k] == "]":
                depth -= 1
                if depth == 0:
                    return t[j + 1:k], k + 1
            elif t[k] == "{":
                _, k = read_group(t, k)
                continue
            k += 1
    return None, i


def read_args(t, i, n, opt=False):
    args = []
    o = None
    if opt:
        o, i = read_opt(t, i)
    for _ in range(n):
        a, i = read_group(t, i)
        if a is None:
            break
        args.append(a)
    return o, args, i


class Src:
    def __init__(self, path, rel):
        self.path, self.rel = path, rel
        with open(path, encoding="utf-8") as f:
            self.raw = f.read()
        self.t = strip_comments(self.raw)
        self.nl = [m.start() for m in re.finditer("\n", self.t)]

    def line(self, off):
        return bisect.bisect_right(self.nl, off - 1) + 1 if off > 0 else 1


def envs(t):
    """All environments as dicts {name, b (offset of \\begin), cs, ce, e (after \\end)}."""
    toks = [(m.start(), m.end(), m.group(1), m.group(2))
            for m in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", t)]
    stack, out = [], []
    for s, e, which, name in toks:
        if which == "begin":
            stack.append((name, s, e))
        else:
            for k in range(len(stack) - 1, -1, -1):
                if stack[k][0] == name:
                    nm, bs, be = stack[k]
                    del stack[k:]
                    out.append({"name": nm, "b": bs, "cs": be, "ce": s, "e": e})
                    break
    # \[ ... \] displays
    for m in re.finditer(r"(?<!\\)\\\[(.*?)(?<!\\)\\\]", t, re.S):
        out.append({"name": "\\[", "b": m.start(), "cs": m.start(1), "ce": m.end(1),
                    "e": m.end()})
    out.sort(key=lambda d: d["b"])
    return out


def chapter_of(rel):
    m = re.match(r"(?:.*/)?ch(\d\d)", rel)
    return "ch" + m.group(1) if m else "other"


def first_sentence(s):
    s = norm(s)
    m = re.match(r"(.+?[.!?])(?=\s+[A-Z\\$(]|\s*$)", s)
    return m.group(1) if m else s


LABEL_RE = re.compile(r"\\label\{([^}]*)\}")


def drop_labels(s):
    return LABEL_RE.sub("", s)


# ------------------------------------------------------------------------------- values
def read_values(root):
    vals, where, dups = {}, {}, []
    for f in sorted(glob.glob(os.path.join(root, "compute", "out", "*.tex"))):
        name = os.path.basename(f)[:-4]
        t = open(f, encoding="utf-8").read()
        for m in re.finditer(r"\\opchemsetval\{([^}]*)\}", t):
            v, _ = read_group(t, m.end())
            k = m.group(1)
            if k in vals:
                dups.append({"key": k, "files": [where[k], name]})
            vals[k] = v
            where[k] = name
    return vals, where, dups


def resolve(s, vals):
    return re.sub(r"\\val\{([^}]*)\}", lambda m: vals.get(m.group(1), "<?" + m.group(1) + "?>"), s)


# ------------------------------------------------------------------------------- registry
HELPER_GROUP = {"const(": "constants", "constant(": "constants", "gas_constant(": "constants",
                "species(": "species", "species_entry(": "species", "nuclide(": "nuclides"}


def registry_paths(root):
    p = os.path.join(root, "registry", "data.json")
    if not os.path.exists(p):
        return {}
    d = json.load(open(p, encoding="utf-8"))
    groups = {}
    for g, v in d.items():
        if g.startswith("_") or not isinstance(v, dict):
            continue
        groups[g] = {}
        for e, ev in v.items():
            if e.startswith("_"):
                continue
            props = [k for k in ev if not k.startswith("_")] if isinstance(ev, dict) else []
            groups[g][e] = props
    return groups


def lit(name):
    return re.compile(r"""["']""" + re.escape(name) + r"""["']""")


def script_citations(text, groups):
    """Registry paths a compute script reads, found by its string literals (static grep)."""
    used_groups = set()
    for g in groups:
        if lit(g).search(text):
            used_groups.add(g)
    for h, g in HELPER_GROUP.items():
        if re.search(r"(?<![A-Za-z_.])" + re.escape(h), text):
            used_groups.add(g)
    cites = set()
    if re.search(r"(?<![A-Za-z_.])gas_constant\(", text):
        cites.update({"constants/k_B", "constants/N_A"})
    strs = set(re.findall(r"""["']([^"'\n]{1,80})["']""", text))
    for g in sorted(used_groups):
        for e, props in groups[g].items():
            if e not in strs:
                continue
            hit = [p for p in props if p not in ("value", "unit", "source", "uncertainty",
                                                 "note", "notes", "checked") and p in strs]
            if hit:
                cites.update(f"{g}/{e}/{p}" for p in hit)
            elif len(e) >= 5 or g not in ("species", "constants", "standards", "nuclides"):
                # a short name alone ("B", "H", "Ar") is too often a different string
                cites.add(f"{g}/{e}")
    return sorted(cites)


# ------------------------------------------------------------------------------- main parse
def parse_file(s, vals, chap):
    t = s.t
    R = {"labels": [], "equations": [], "displays": [], "refs": [], "vals_used": [],
         "boxes": [], "items": [], "solutions": [], "figures": [], "tables": [],
         "keyideas": [], "opener": None, "sections": [], "typed_refs": []}
    E = envs(t)

    # sections (for grouping)
    secs = []
    for m in re.finditer(r"\\section\*?\{", t):
        title, end = read_group(t, m.end() - 1)
        lm = LABEL_RE.match(t[end:end + 200].lstrip())
        lab = lm.group(1) if lm else None
        secs.append((m.start(), norm(title), lab))
        R["sections"].append({"title": norm(title), "label": lab, "file": s.rel,
                              "line": s.line(m.start())})
    sec_starts = [x[0] for x in secs]

    def section_at(off):
        k = bisect.bisect_right(sec_starts, off) - 1
        return secs[k][2] or secs[k][1] if k >= 0 else None

    def enclosing(off, names):
        best = None
        for e in E:
            if e["name"] in names and e["b"] <= off < e["e"]:
                if best is None or e["b"] > best["b"]:
                    best = e
        return best

    # labels
    for m in LABEL_RE.finditer(t):
        lab = m.group(1)
        kind = lab.split("-")[0]
        rec = {"label": lab, "kind": kind, "file": s.rel, "line": s.line(m.start())}
        R["labels"].append(rec)
    # practice items and challenges (their first argument is the label)
    group = None
    pg = [(m.start(), m) for m in re.finditer(r"\\practicegroup\{([^}]*)\}", t)]
    for m in re.finditer(r"\\(practiceitem|challengeitem)(?![A-Za-z])", t):
        _, args, end = read_args(t, m.end(), 2)
        if len(args) < 2:
            continue
        prior = [x for x in pg if x[0] < m.start()]
        group = prior[-1][1].group(1) if prior else None
        lab = norm(args[0])
        kind = "prc" if m.group(1) == "practiceitem" else "chl"
        R["labels"].append({"label": lab, "kind": kind, "file": s.rel, "line": s.line(m.start())})
        txt = norm(args[1])
        R["items"].append({"label": lab, "kind": kind, "group": group, "file": s.rel,
                           "line": s.line(m.start()), "end_line": s.line(end),
                           "hash": sha(txt), "text200": txt[:200],
                           "text_resolved_hash": sha(resolve(txt, vals))})
    for m in re.finditer(r"\\solution(?![A-Za-z])", t):
        _, args, end = read_args(t, m.end(), 2)
        if len(args) < 2:
            continue
        body = norm(args[1])
        ans = None
        am = re.search(r"\\answer(?![A-Za-z])", args[1])
        if am:
            a, _ = read_group(args[1], am.end())
            ans = norm(a) if a is not None else None
        R["solutions"].append({"label": norm(args[0]), "file": s.rel, "line": s.line(m.start()),
                               "end_line": s.line(end), "hash": sha(body),
                               "text200": body[:200], "answer": ans})

    # refs
    for m in re.finditer(r"\\(ref|eqref|pageref|autoref|cref|Cref|nameref|hyperref)\{([^}\\#]+)\}", t):
        pre = t[max(0, m.start() - 14):m.start()]
        pm = re.search(r"([A-Za-z.]+)~?\s*$", pre)
        R["refs"].append({"label": m.group(2), "macro": m.group(1), "file": s.rel,
                          "line": s.line(m.start()), "prefix": pm.group(1) if pm else ""})
    # cross-references typed as numbers instead of \ref (they do not follow a renumbering)
    for m in re.finditer(r"(?<![\\A-Za-z])(Sections?|Eqs?\.|Figures?|Tables?|Examples?|Derivations?)"
                         r"(?:~|\s+)(\d+\.\d+)", t):
        R["typed_refs"].append({"text": norm(m.group(0)), "file": s.rel, "line": s.line(m.start())})
    for off, m in pg:
        R["refs"].append({"label": m.group(1), "macro": "practicegroup", "file": s.rel,
                          "line": s.line(off), "prefix": ""})

    # \val uses
    for m in re.finditer(r"\\val\{([^}]*)\}", t):
        R["vals_used"].append({"key": m.group(1), "file": s.rel, "line": s.line(m.start())})

    # equations and displays
    for e in E:
        if e["name"] not in MATH_ENVS and e["name"] != "\\[":
            continue
        body = t[e["cs"]:e["ce"]]
        labs = LABEL_RE.findall(body)
        R["displays"].append({"env": e["name"], "file": s.rel, "line": s.line(e["b"]),
                              "end_line": s.line(e["e"]), "labels": labs,
                              "body": norm(drop_labels(body)), "hash": sha(norm(drop_labels(body)))})
        for lm in LABEL_RE.finditer(body):
            if e["name"].rstrip("*") in ("align", "gather", "multline", "flalign", "eqnarray"):
                # the row holding the label
                # the numbered line holding the label, with the \notag lines that continue it
                # (from after the previous numbered line to the next numbered line)
                spans, pos = [], 0
                for mm in re.finditer(r"\\\\(?:\s*\[[^\]]*\])?", body):
                    nb, j = 0, mm.start() - 1
                    while j >= 0 and body[j] == "\\":
                        nb += 1
                        j -= 1
                    if nb % 2:
                        continue
                    spans.append((pos, mm.start()))
                    pos = mm.end()
                spans.append((pos, len(body)))
                rows = [body[a:b] for a, b in spans]
                numbered = [not re.search(r"\\(notag|nonumber)(?![A-Za-z])", r_) for r_ in rows]
                k = next(i for i, (a, b) in enumerate(spans) if lm.start() < b or i == len(spans) - 1)
                end = next((i for i in range(k, len(rows)) if numbered[i]), len(rows) - 1)
                start = max([i for i in range(k) if numbered[i]], default=-1) + 1
                row = r" \\ ".join(rows[start:end + 1])
                eqbody = norm(re.sub(r"\\(notag|nonumber)(?![A-Za-z])", "", drop_labels(row)))
            else:
                eqbody = norm(drop_labels(body))
            R["equations"].append({"label": lm.group(1), "env": e["name"], "file": s.rel,
                                   "line": s.line(e["cs"] + lm.start()), "body": eqbody,
                                   "hash": sha(eqbody)})

    # boxes
    for e in E:
        if e["name"] not in BOX_KINDS:
            continue
        title = None
        cs = e["cs"]
        if e["name"] in TITLED:
            a, i = read_group(t, cs)
            if a is not None:
                title, cs = norm(a), i
        body = norm(t[cs:e["ce"]])
        labs = [l for l in LABEL_RE.findall(t[cs:e["ce"]]) if l.split("-")[0] in ("ex", "der")]
        R["boxes"].append({"kind": e["name"], "title": title, "label": labs[0] if labs else None,
                           "file": s.rel, "line": s.line(e["b"]), "end_line": s.line(e["e"]),
                           "section": section_at(e["b"]), "hash": sha(body),
                           "text120": body[:120]})

    # figures and tables
    def imgs(body, base_off):
        out = []
        for m in re.finditer(r"\\(figimage|figimagewide|figphoto|lookbackimage|includegraphics)(?![A-Za-z])", body):
            cmd = m.group(1)
            nargs = {"figimage": 3, "figimagewide": 3, "figphoto": 3, "lookbackimage": 2,
                     "includegraphics": 1}[cmd]
            o, args, _ = read_args(body, m.end(), nargs, opt=cmd in ("figphoto", "includegraphics"))
            if not args:
                continue
            rec = {"cmd": cmd, "image": norm(args[0])}
            if cmd == "includegraphics":
                am = re.search(r"alt=\{(.*)\}", o or "", re.S)
                alt = am.group(1) if am else ""
                lng = ""
            else:
                alt = args[1] if len(args) > 1 else ""
                lng = args[2] if len(args) > 2 else ""
            alt, lng = norm(alt), norm(lng)
            ra, rl = resolve(alt, vals), resolve(lng, vals)
            rec.update({"alt200": ra[:200], "alt_hash": sha(alt), "alt_resolved_hash": sha(ra),
                        "long200": rl[:200], "long_hash": sha(lng), "long_resolved_hash": sha(rl),
                        "line": s.line(base_off + m.start())})
            out.append(rec)
        return out

    for e in E:
        if e["name"] in FIG_ENVS | TAB_ENVS:
            body = t[e["cs"]:e["ce"]]
            cm = re.search(r"\\caption(?![A-Za-z])", body)
            cap = ""
            if cm:
                _, a, _ = read_args(body, cm.end(), 1, opt=True)
                cap = norm(a[0]) if a else ""
            labs = LABEL_RE.findall(body)
            rec = {"env": e["name"], "label": labs[0] if labs else None, "labels": labs,
                   "file": s.rel, "line": s.line(e["b"]), "end_line": s.line(e["e"]),
                   "caption_first": first_sentence(cap), "caption_hash": sha(cap)}
            if e["name"] in FIG_ENVS:
                rec["images"] = imgs(body, e["cs"])
                R["figures"].append(rec)
            else:
                R["tables"].append(rec)
    # images outside figure environments (A look back portraits)
    for m in re.finditer(r"\\lookbackimage(?![A-Za-z])", t):
        if enclosing(m.start(), FIG_ENVS) is None:
            im = imgs(t[m.start():], m.start())[:1]
            R["figures"].append({"env": "lookbackimage", "label": None, "labels": [],
                                 "file": s.rel, "line": s.line(m.start()),
                                 "end_line": s.line(m.start()), "caption_first": "",
                                 "caption_hash": sha(""), "images": im})

    # key ideas and opener
    for m in re.finditer(r"\\keyidea(?![A-Za-z])", t):
        a, end = read_group(t, m.end())
        if a is None:
            continue
        R["keyideas"].append({"section": section_at(m.start()), "file": s.rel,
                              "line": s.line(m.start()), "end_line": s.line(end),
                              "text": norm(a)})
    m = re.search(r"\\chapteropener(?![A-Za-z])", t)
    if m:
        _, args, end = read_args(t, m.end(), 4)
        names = ["number", "title", "why_it_matters", "before_you_start"]
        R["opener"] = {"file": s.rel, "line": s.line(m.start()), "end_line": s.line(end),
                       **{n: norm(a) for n, a in zip(names, args)}}
    return R


def build(root, chapters=None):
    """Inventory of <root> as a dict {chapter: data} plus 'book' (global checks)."""
    root = os.path.abspath(root)
    vals, val_where, val_dups = read_values(root)
    groups = registry_paths(root)
    chap_data = {}

    def C(ch):
        if ch not in chap_data:
            chap_data[ch] = {"labels": [], "equations": [], "displays": [], "refs": [],
                             "vals_used": [], "values": {}, "boxes": [], "items": [],
                             "solutions": [], "figures": [], "tables": [], "keyideas": [],
                             "opener": None, "sections": [], "typed_refs": [], "registry": {}, "history": [],
                             "images": []}
        return chap_data[ch]

    files = sorted(glob.glob(os.path.join(root, "src", "*.tex")))
    for f in files:
        rel = "src/" + os.path.basename(f)
        ch = chapter_of(os.path.basename(f))
        s = Src(f, rel)
        R = parse_file(s, vals, ch)
        d = C(ch)
        for k, v in R.items():
            if k == "opener":
                if v:
                    d["opener"] = v
            else:
                d[k].extend(v)
    for k, v in vals.items():
        C(chapter_of(val_where[k]))["values"][k] = v

    # registry citations
    for f in sorted(glob.glob(os.path.join(root, "compute", "**", "*.py"), recursive=True)):
        rel = os.path.relpath(f, root).replace("\\", "/")
        if "/out/" in rel:
            continue
        ch = chapter_of(rel.split("/")[1]) if rel.count("/") >= 2 else "other"
        text = open(f, encoding="utf-8").read()
        cites = script_citations(text, groups)
        if cites:
            C(ch)["registry"][rel] = cites
            C(ch)["history"].extend({"key": c.split("/")[1], "script": rel}
                                    for c in cites if c.startswith("history/"))

    # images.json entries used
    ip = os.path.join(root, "registry", "images.json")
    img_entries = json.load(open(ip, encoding="utf-8")).get("images", []) if os.path.exists(ip) else []
    used_imgs = {}
    for ch, d in chap_data.items():
        for fg in d["figures"]:
            for im in fg.get("images", []):
                used_imgs.setdefault(os.path.basename(im["image"]), []).append(
                    (ch, fg["file"], im["line"], fg.get("label")))
    img_known = set()
    unused_entries = []
    for e in img_entries:
        b = os.path.basename(e.get("file", ""))
        img_known.add(b)
        uses = used_imgs.get(b, [])
        if not uses:
            unused_entries.append(b)
        for ch, f, line, lab in uses:
            C(ch)["images"].append({"file": b, "title": e.get("title"), "license": e.get("license"),
                                    "used_in": e.get("used_in"), "src": f, "line": line,
                                    "figure": lab})

    # global checks
    all_labels = {}
    for ch, d in chap_data.items():
        for l in d["labels"]:
            all_labels.setdefault(l["label"], []).append(l)
    dup_labels = {k: [f"{x['file']}:{x['line']}" for x in v] for k, v in all_labels.items() if len(v) > 1}
    dangling = []
    for ch, d in chap_data.items():
        for r in d["refs"]:
            if r["label"] not in all_labels:
                dangling.append({**r, "chapter": ch})
    undefined = []
    for ch, d in chap_data.items():
        for u in d["vals_used"]:
            if u["key"] not in vals:
                undefined.append({**u, "chapter": ch})
    sol_by = {}
    for ch, d in chap_data.items():
        for so in d["solutions"]:
            sol_by.setdefault(so["label"], []).append(so)
    item_by = {}
    for ch, d in chap_data.items():
        for it in d["items"]:
            item_by.setdefault(it["label"], []).append(it)
    for ch, d in chap_data.items():
        for it in d["items"]:
            ss = sol_by.get(it["label"], [])
            it["solution"] = ({"file": ss[0]["file"], "line": ss[0]["line"],
                               "end_line": ss[0]["end_line"], "hash": ss[0]["hash"],
                               "text200": ss[0]["text200"]} if ss else None)
            it["answer"] = ss[0]["answer"] if ss else None
    no_solution = [f"{it['label']} ({it['file']}:{it['line']})"
                   for d in chap_data.values() for it in d["items"] if it["label"] not in sol_by]
    orphan_solutions = [f"{so['label']} ({so['file']}:{so['line']})"
                        for d in chap_data.values() for so in d["solutions"] if so["label"] not in item_by]
    dup_solutions = {k: [f"{x['file']}:{x['line']}" for x in v] for k, v in sol_by.items() if len(v) > 1}
    unused_vals = sorted(set(vals) - {u["key"] for d in chap_data.values() for u in d["vals_used"]})
    tp_used_unregistered = sorted(b for b in used_imgs if b not in img_known
                                  and os.path.splitext(b)[1].lower() in (".jpg", ".jpeg", ".png"))

    book = {"dangling_refs": dangling, "duplicate_labels": dup_labels,
            "undefined_vals": undefined, "duplicate_value_keys": val_dups,
            "unused_value_keys_count": len(unused_vals), "unused_value_keys": unused_vals,
            "items_without_solution": no_solution, "solutions_without_item": orphan_solutions,
            "duplicate_solutions": dup_solutions, "images_json_unused": unused_entries,
            "raster_images_not_in_images_json": tp_used_unregistered}
    if chapters:
        keep = set(chapters)
        chap_data = {k: v for k, v in chap_data.items() if k in keep}
    return chap_data, book


def counts(chap_data):
    rows = []
    for ch in sorted(chap_data):
        d = chap_data[ch]
        lk = {k: 0 for k in LABEL_KINDS}
        for l in d["labels"]:
            lk[l["kind"]] = lk.get(l["kind"], 0) + 1
        bk = {k: 0 for k in BOX_KINDS}
        for b in d["boxes"]:
            bk[b["kind"]] += 1
        row = {"chapter": ch}
        row.update({f"label_{k}": v for k, v in lk.items()})
        row.update({"displays": len(d["displays"]), "refs": len(d["refs"]),
                    "val_uses": len(d["vals_used"]), "values": len(d["values"])})
        row.update({f"box_{k}": v for k, v in bk.items()})
        row.update({"practice": sum(i["kind"] == "prc" for i in d["items"]),
                    "challenges": sum(i["kind"] == "chl" for i in d["items"]),
                    "solutions": len(d["solutions"]),
                    "answers": sum(1 for s in d["solutions"] if s["answer"]),
                    "figures": len(d["figures"]), "tables": len(d["tables"]),
                    "keyideas": len(d["keyideas"]), "opener": 1 if d["opener"] else 0,
                    "registry_paths": len({c for v in d["registry"].values() for c in v}),
                    "history": len({h["key"] for h in d["history"]}),
                    "images_json": len({i["file"] for i in d["images"]}),
                    "typed_refs": len(d["typed_refs"])})
        rows.append(row)
    tot = {"chapter": "TOTAL"}
    for k in rows[0]:
        if k != "chapter":
            tot[k] = sum(r[k] for r in rows)
    rows.append(tot)
    return rows


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("src_root")
    ap.add_argument("out_dir")
    ap.add_argument("--chapters", default=None, help="comma list, e.g. 2,5")
    ap.add_argument("--note", default="", help="provenance note stored in book.json")
    a = ap.parse_args(argv)
    chs = ["ch%02d" % int(x) for x in a.chapters.split(",")] if a.chapters else None
    chap_data, book = build(a.src_root, chs)
    os.makedirs(a.out_dir, exist_ok=True)
    for ch, d in chap_data.items():
        with open(os.path.join(a.out_dir, ch + ".json"), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    rows = counts(chap_data)
    book["meta"] = {"src_root": os.path.abspath(a.src_root),
                    "generated": datetime.datetime.now().isoformat(timespec="seconds"),
                    "note": a.note}
    book["counts"] = rows
    with open(os.path.join(a.out_dir, "book.json"), "w", encoding="utf-8") as f:
        json.dump(book, f, ensure_ascii=False, indent=1)
    with open(os.path.join(a.out_dir, "counts.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(a.out_dir, "items.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["chapter", "kind", "label", "group", "file", "line", "solution_file",
                    "solution_line", "answer"])
        for ch in sorted(chap_data):
            for it in chap_data[ch]["items"]:
                so = it["solution"] or {}
                w.writerow([ch, it["kind"], it["label"], it["group"], it["file"], it["line"],
                            so.get("file", ""), so.get("line", ""), it["answer"] or ""])
    t = rows[-1]
    print(json.dumps(t))
    print("dangling refs:", len(book["dangling_refs"]), "| duplicate labels:", len(book["duplicate_labels"]),
          "| undefined vals:", len(book["undefined_vals"]), "| items without solution:",
          len(book["items_without_solution"]), "| solutions without item:",
          len(book["solutions_without_item"]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
