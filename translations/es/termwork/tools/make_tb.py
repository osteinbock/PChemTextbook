"""Build translations/es/spec/termbase_es_book.md (version 0.2) from the research tables, the decider's overrides
(overrides.py), the hand-made core and unit rows (core.py) and the column, split, merge and verification decisions of
the 2026-11-23 revision (columns.py).

Usage:  python make_tb.py <repo root>            write the term base
        python make_tb.py <repo root> --scan     print duplicate and conflict candidates, write nothing

Pipeline (each step can be audited in the source):
1. Parse the research tables (B-F) and the core (A) and unit (G) rows. The research agent's first candidate is the
   preferred form; the decider's overrides (overrides.py) replace any field.
2. SPLIT: rows that combine different concepts or substances become one row each.
3. Columns: the old "name once" cell is split into approved equivalents (each with name once: yes/no), context or
   scientific distinction, and avoid / editorial note: by explicit decision (columns.COLS) or, where the cell holds only
   plain alternative forms, by the rules in auto_columns().
4. MERGE: duplicate rows of one concept are folded into one authoritative row (sections and evidence appended).
5. Status: two fields. Approved = chosen for this edition by the decider or OS (not waiting on an OS item, the native
   reviewer or a source). Verified = a checked source uses the preferred form for the same concept (verify()).
"""
import re, sys, pathlib, collections

ROOT = pathlib.Path(sys.argv[1])
SCAN = "--scan" in sys.argv
TW = ROOT / "translations/es/termwork"
OUT = ROOT / "translations/es/spec/termbase_es_book.md"

FILES = [("B", "Chapters 0-9 (foundations, thermodynamics)", "research_es_p0-1.md"),
         ("C", "Chapters 10-12 (kinetics)", "research_es_p2.md"),
         ("D", "Chapters 13-20 (quantum mechanics)", "research_es_p3.md"),
         ("E", "Chapters 21-27 (spectroscopy, statistical mechanics)", "research_es_p4-5.md"),
         ("F", "Recurring phrases, chemical names, units, laboratory words", "research_es_phrases.md")]


def norm(s):
    s = s.lower().replace("–", "-").replace("—", "-").replace("’", "'").replace("**", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def conf_map(c):
    c = c.lower().replace("**", "")
    if c.startswith("h"):
        return "high" if "medium" not in c else "medium"
    if c.startswith("m"):
        return "medium"
    return "low"


NEG = re.compile(r'WP\s*"[^"]*"\s*(?:MISSING|missing)[^;.]*|WP\s*✗[^;.]*|no WP[^;.]*|WP (?:missing|MISSING)[^;.]*|MISSING|\bmissing\b')
POS_WP = re.compile(r'WP\s*(?:✓|→)|WP: [A-ZÁÉÍÓÚ]|WP\s*"[^"]*"\s*(?:EXISTS|ok|redirects?)|WP ok|WP redir|EXISTS|redirects? (?:to|there)|-> [A-ZÁÉÍÓÚ]')
POS_COUNT = re.compile(r'(?:\b[A-Z][\w-]*|Mexico|Spain|Argentina|Chile|Colombia|notes?|AR|MX|ES|CL|CO)\s*:?\s*[1-9]\d*\b(?!\s*(?:times|words))'
                       r'|\b[1-9]\d*\s*(?:occ|docs?|files?|pages|occurrences|hits)\b')
POS_SRC = re.compile(r'https?://|\bCEM\b|OpenStax|\bopened\b')


def beyond_memory(ev):
    """The 0.1 test (kept for the counts): does the evidence cell contain anything beyond memory?"""
    if not ev.strip():
        return False
    e2 = NEG.sub("", ev)
    return bool(POS_WP.search(e2) or POS_COUNT.search(e2) or POS_SRC.search(e2))


# Verification (0.2). A Wikipedia title or redirect alone is a lead, not proof of use (estilo_es R10); a count in
# lecture notes, an opened page (OpenStax, CEM, a standard, a URL) or the decider's own check of the form is.
# Evidence that names another notion, a generic or disambiguation page, or a page "not read" does not verify.
DISQ = re.compile(r"different notion|different sense|not read|disambiguation|\(generic\)|generic page|"
                  r"may be disambiguating|names a different", re.I)
# a count of the form in named lecture notes: "ES 6d/15", "AR 25", "UNLP 26", "N9 29", "Mexico 9", "notes 432"
SRC_COUNT = re.compile(r"\b(?!OS\b|WP\b|Ch\b|CC\b)(?:[A-Z][A-Za-z]{0,9}(?:-[A-Za-z0-9]+)?\d?|notes?)\s*:?\s*[1-9]\d*\b(?!\s*(?:times|words))"
                       r"|\b[1-9]\d*\s*(?:occ|docs?|files?|occurrences|hits|pages)\b|\b[1-9]\d*\s*(?:vs|:)\s*\d")
SRC_OPEN = re.compile(r"https?://|\bCEM\b|OpenStax|\bopened\b|\bV: |NOM-008|RD 2032|lab guide|lab uses|notes? '|"
                      r'notes "|material list|search summar|\bthesis\b|Educación Química|UNAM lab|SIMELA|supplier', re.I)

WP_TITLE = re.compile(r'WP(?:✓|:| titles| title)\s*"?(?P<t>[^";,.()→]+?)"?\s*(?=$|[;,.(]| ok| EXISTS| exists| ->|→)'
                      r'|WP\s*"(?P<u>[^"]+)"\s*(?:ok|EXISTS)', re.I)


def sing(s):
    return " ".join(re.sub(r"(?<=[aeiouáéíóú])s$|(?<=[^aeiou])es$", "", w) for w in s.split())


def heads(es):
    """The preferred form(s) without notes ('gas ideal'; each side of 'a / b' and 'a; b'), also with the
    parenthesized words kept ('sistema (termodinámico)' -> 'sistema', 'sistema termodinámico')."""
    out = []
    for src in (re.sub(r"\([^)]*\)", "", es), es.replace("(", "").replace(")", "")):
        for part in re.split(r"\s*[/;]\s*", src):
            p = norm(part).strip(" '\"")
            if p:
                out.append(sing(p))
    return out


def wp_title_match(ev, es):
    """True if the evidence names an es.wikipedia article titled with a preferred form (singular or plural; a
    disambiguating parenthesis ignored), not a redirect from it."""
    hs = heads(es)
    if re.search(r"(?:^|[;.] )WP (?:ok|✓)(?:$|[;.]| \()", ev):
        return True                       # p4-5 style: "WP ok" = an article under the candidate title itself
    for m in WP_TITLE.finditer(ev):
        t = norm(m.group("t") or m.group("u") or "").strip()
        tail = ev[m.end(): m.end() + 4]
        if "->" in tail or "→" in tail:
            continue                      # a redirect from this form: a lead only
        t = sing(t.split(" (")[0])
        if t and t in hs:
            return True
    return False


def verify(ev, es=""):
    """Return (verified, reason). Mechanical; columns.VERIFY overrides it row by row."""
    if "[memory only]" in ev or not ev.strip():
        return False, "memory only"
    if DISQ.search(ev):
        return False, "evidence names another notion or an unread page"
    e2 = NEG.sub("", ev)
    if SRC_COUNT.search(e2) or SRC_OPEN.search(e2) or wp_title_match(e2, es):
        return True, ""
    return False, "no checked source uses this form for the concept; a WP redirect or broader page is a lead"


def split_cands(s):
    s = s.replace("**", "")
    parts, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == ";" and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    parts = [p.strip() for p in parts if p.strip()]
    if not parts:
        return parts
    first, extra = parts[0], []
    for m in re.finditer(r"\s*\((?:also|alt\.|also:)\s*([^()]*)\)", first):
        extra.append(m.group(1).strip())
    first = re.sub(r"\s*\((?:also|alt\.|also:)\s*[^()]*\)", "", first)
    first = first.replace(" and estado de transición (both)", "")
    if " and estado de transición" in s:
        extra.append("estado de transición (the configuration; separate term)")
    first = re.sub(r"^alt\.\s*", "", first).strip()
    return [first] + extra + parts[1:]


def parse(path, letter):
    rows, chapter = [], None
    header = None
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.startswith("### "):
            chapter = ln[4:].strip()
        if not ln.startswith("|"):
            header = None if not ln.strip() else header
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        low = [c.lower() for c in cells]
        if low and (low[0].startswith("english") or low[0] in ("source", "doc", "anglicism", "no.", "source (country)",
                                                                 "box", "where", "english")):
            header = low
            continue
        if header is None or not header[0].startswith("english"):
            continue
        d = dict(zip(header, cells))
        sp = d.get("spanish candidate(s)") or d.get("spanish rendering(s)") or ""
        if not sp:
            continue
        rows.append({"en": cells[0].replace("**", ""), "sec": d.get("§") or d.get("sect.") or d.get("count") or "",
                     "sp": sp, "region": d.get("region", ""), "ev": d.get("evidence", ""),
                     "conf": d.get("conf.", "") or d.get("conf", ""), "chapter": chapter, "part": letter})
    return rows


def short(s, n=170):
    s = re.sub(r"\s+", " ", s.replace("|", "/")).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + " …"


sys.path.insert(0, str(pathlib.Path(__file__).parent))
from overrides import OV, ADD_CORE  # noqa: E402
from core import CORE, UNITS, HEADER  # noqa: E402
from columns import COLS, SPLIT, MERGE, VERIFY, STATUS, OS_DECIDED, OS_TRUST, ADOPTED, PREFERRED  # noqa: E402

OVN = {norm(k): v for k, v in OV.items()}
COLSN = {norm(k): v for k, v in COLS.items()}


def old_status(conf, bm):
    if conf in ("high", "medium") and bm:
        return "locked"
    return "OPEN (memory only)" if not bm else "OPEN (low evidence)"


# ---------------------------------------------------------------- 1. rows
rows = []
used_ov = set()
for en, es, once, ev, conf, st in CORE + ADD_CORE:
    rows.append(dict(part="A", chapter=None, en=en, sec="", es=es, once=once, ev=ev, conf=conf, st=st, decided=True))
for letter, title, fn in FILES:
    for r in parse(TW / fn, letter):
        c = split_cands(r["sp"])
        chosen = c[0] if c else r["sp"]
        others = "; ".join(c[1:])
        if r["region"] and r["region"].lower() not in ("all",):
            others = (others + (" " if others else "") + "[region: %s]" % r["region"]).strip()
        conf = conf_map(r["conf"])
        bm = beyond_memory(r["ev"])
        ev = short(r["ev"]) if r["ev"] else "(no evidence given; memory)"
        if not bm:
            ev += " [memory only]"
        st = old_status(conf, bm)
        key = norm(r["en"])
        o = OVN.get(key)
        if o:
            used_ov.add(key)
            chosen = o.get("es", chosen)
            others = o.get("once", others)
            if "ev" in o:
                ev = o["ev"]
                bm = o.get("bm", True)
                if not bm and "[memory only]" not in ev:
                    ev += " [memory only]"
            conf = o.get("conf", conf)
            st = o.get("status", "locked" if conf in ("high", "medium") and bm else "OPEN (low evidence)")
            if st == "locked" and not bm:
                st = "OPEN (memory only)"
        # OS 6 package (solución, solvente), applied to every row the decider did not set by hand
        for a, b in (("disolución", "solución"), ("Disolución", "Solución"), ("disolvente", "solvente")):
            if a in chosen and not (o and "es" in o):
                chosen = chosen.replace(a, b)
                others = (others + "; " if others else "") + "%s (Spain, Colombia)" % a
        rows.append(dict(part=letter, chapter=r["chapter"], en=r["en"], sec=r["sec"], es=chosen, once=others, ev=ev,
                         conf=conf, st=st, decided=bool(o)))
for en, es, ev, st in UNITS:
    rows.append(dict(part="G", chapter=None, en=en, sec="", es=es, once="", ev=ev, conf="", st=st, decided=True))

# stable row ids: part letter + normalized English (+ #n for a repeat inside one part)
seen = collections.Counter()
for r in rows:
    base = "%s:%s" % (r["part"], norm(r["en"]))
    seen[base] += 1
    r["id"] = base if seen[base] == 1 else "%s#%d" % (base, seen[base])

if SCAN:
    by_en = collections.defaultdict(list)
    for r in rows:
        k = re.sub(r"\s*\([^)]*\)", "", norm(r["en"]))
        k = re.sub(r"s\b", "", k)
        by_en[k].append(r)
    print("== same English concept in more than one row ==")
    for k, rs in by_en.items():
        if len(rs) > 1:
            print(k, "::", " | ".join("%s -> %s [%s]" % (r["id"], r["es"], r["st"]) for r in rs))
    by_es = collections.defaultdict(list)
    for r in rows:
        by_es[norm(re.sub(r"\s*\([^)]*\)", "", r["es"]))].append(r)
    print("\n== same preferred Spanish for different English ==")
    for k, rs in by_es.items():
        ens = {norm(r["en"]) for r in rs}
        if len(ens) > 1:
            print(k, "::", " | ".join(r["id"] for r in rs))
    sys.exit(0)

# ---------------------------------------------------------------- 2. splits
out_rows = []
for r in rows:
    if r["id"] in SPLIT:
        for new in SPLIT[r["id"]]:
            nr = dict(r)
            nr.update(new)
            nr["id"] = "%s:%s" % (nr["part"], norm(nr["en"]))
            nr["split_from"] = r["en"]
            out_rows.append(nr)
    else:
        out_rows.append(r)
rows = out_rows
ids = {r["id"] for r in rows}
bad = [k for k in list(MERGE) + list(VERIFY) + list(STATUS) + list(PREFERRED) if k not in ids]
if bad:
    sys.exit("unknown row ids in columns.py: %s" % bad)


# ---------------------------------------------------------------- 3. columns
def split_top(s, seps=";,"):
    parts, depth, quote, cur = [], 0, False, ""
    for ch in s:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        elif ch in "'\"“”":
            quote = not quote if ch in "'\"" else quote
        if ch in seps and depth == 0 and not quote:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


AVOID_RX = re.compile(r"\bnever\b|\bnot '|\bavoid\b|calque|wrong sense|anglicism|\bnot used\b", re.I)
REGION_RX = re.compile(r"Spain|Mexic|Argentin|Chile|Colombia|Latin America|\b(?:ES|MX|AR|CL|CO|LA)\b|WP title|IUPAC")
NOONCE_RX = re.compile(r"\brare\b|\bolder\b|spoken|colloquial|also accepted|0 hits|spelling", re.I)


def auto_columns(once):
    """Plain alternative forms only; every row whose cell holds anything else has an entry in columns.COLS."""
    eq, ctx, avoid = [], [], []
    s = once.strip()
    for m in re.finditer(r"\[region:\s*([^\]]*)\]", s):
        ctx.append("Regional use: " + m.group(1).strip())
    s = re.sub(r"\s*\[region:[^\]]*\]", "", s).strip()
    if s in ("", "–", "-"):
        return eq, ctx, avoid
    m = re.fullmatch(r"[–-]\s*\((.*)\)", s)
    if m:
        avoid += [x.strip() for x in split_top(m.group(1), ";")]
        return eq, ctx, avoid
    s = re.sub(r"^(?:alt\.|also:|also|:|Mex\. also)\s*", "", s)
    for it in split_top(s):
        it = re.sub(r"^(?:alt\.|also:|also)\s*", "", it).strip().strip('"')
        if AVOID_RX.search(it):
            avoid.append(it)
        else:
            # name once: the first plain alternative, and any later one tagged with a region or a norm
            once_flag = not NOONCE_RX.search(it) and (not eq or bool(REGION_RX.search(it)))
            eq.append((it, once_flag))
    return eq, ctx, avoid


for r in rows:
    spec = COLSN.get(norm(r["en"]))
    if spec is not None:
        r["eq"] = [(f, o) for f, o in spec.get("eq", [])]
        r["ctx"] = list(spec.get("ctx", []))
        r["avoid"] = list(spec.get("avoid", []))
        r["cols_decided"] = True
    else:
        r["eq"], r["ctx"], r["avoid"] = auto_columns(r["once"])
        r["cols_decided"] = False
    if r["id"] in PREFERRED:
        r["es"] = PREFERRED[r["id"]]

# ---------------------------------------------------------------- 4. merges
byid = {r["id"]: r for r in rows}
merged_log = []
for dup, keep in MERGE.items():
    d, k = byid[dup], byid[keep]
    if re.fullmatch(r"\d+\.\d+", d["sec"] or "") and d["sec"] not in k["sec"]:
        k["sec"] = (k["sec"] + ", " if k["sec"] else "") + d["sec"]
    if d["ev"] and d["ev"] not in k["ev"] and "[memory only]" not in d["ev"]:
        k["ev"] = k["ev"] + "; merged row: " + short(d["ev"], 140)
    if norm(d["en"]) != norm(k["en"]):
        k.setdefault("merged", []).append(d["en"])
    merged_log.append((dup, keep))
rows = [r for r in rows if r["id"] not in MERGE]


# ---------------------------------------------------------------- 5. status
def approved_of(r):
    st = STATUS.get(r["id"], r["st"])
    m = re.match(r"OPEN \(OS (\d+)\)", st)
    if m and int(m.group(1)) in OS_DECIDED:
        return "approved (OS)"
    if m and int(m.group(1)) in OS_TRUST:
        return ADOPTED
    if st.startswith("approved"):
        return st
    if st == "locked":
        return "approved (decider)"
    if m:
        return "open (OS %s)" % m.group(1)
    return {"OPEN (native)": "open (native)", "OPEN (memory only)": "open (no source)",
            "OPEN (low evidence)": "open (thin evidence)"}.get(st, st.replace("OPEN", "open"))


for r in rows:
    r["appr"] = approved_of(r)
    v, why = verify(r["ev"], r["es"])
    if r["id"] in VERIFY:
        v, why = VERIFY[r["id"]]
    r["ver"], r["ver_why"] = v, why


def fmt_eq(eq):
    if not eq:
        return "–"
    return "; ".join("%s [once: %s]" % (f, "yes" if o else "no") for f, o in eq)


def fmt_list(xs):
    return "; ".join(xs) if xs else "–"


def fmt_status(r):
    s = r["appr"] + "; " + ("verified" if r["ver"] else "not verified")
    if not r["ver"] and r["ver_why"] and r["ver_why"] != "memory only":
        s += " (%s)" % r["ver_why"]
    return s


# ---------------------------------------------------------------- render
COLHEAD = "| Preferred | Approved equivalent [name once] | Context or distinction | Avoid / note | Evidence | Status |"
lines = [HEADER.strip(), ""]
sections = [("A", "Core vocabulary that runs through many chapters (decider's rows, not in the research tables)", None)]
sections += [(l, t, f) for l, t, f in FILES]
sections += [("G", "Units and quantities in words (for alt texts and long descriptions)", None)]
for letter, title, fn in sections:
    lines += ["## %s. %s" % (letter, title), ""]
    if fn:
        lines += ["Source: `termwork/%s`. Rows the decider changed or verified in 0.1 are marked ◆ after the English." % fn, ""]
    if letter == "G":
        lines += ["Long descriptions are read aloud; units are written in words there, as in the English edition. Unit "
                  "names are", "lowercase common nouns (Spain's RD 2032/2009, opened by the norms agent) and take a plural; "
                  "symbols never do (NOM-008).", ""]
    chap = object()
    if letter not in "BCDE":
        secname = "Count in book" if letter == "F" else "§"
        lines += ["| English | %s " % secname + COLHEAD, "| --- " * 8 + "|"]
    for r in [r for r in rows if r["part"] == letter]:
        if letter in "BCDE" and r["chapter"] != chap:
            chap = r["chapter"]
            lines += ["", "### %s" % chap, "", "| English | § " + COLHEAD, "| --- " * 8 + "|"]
        en = r["en"] + (" ◆" if r["decided"] and letter not in "AG" else "")
        if r.get("merged"):
            en += " (also: %s)" % "; ".join(r["merged"])
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            en, r["sec"] or "–", r["es"], fmt_eq(r["eq"]), fmt_list(r["ctx"]), fmt_list(r["avoid"]),
            r["ev"], fmt_status(r)))
    lines.append("")

# ---------------------------------------------------------------- counts
cnt = collections.Counter()
for r in rows:
    cnt["rows"] += 1
    a = r["appr"]
    cnt["approved" if a.startswith("approved") else "open"] += 1
    if a == "approved (OS)":
        cnt["approved_os"] += 1
    if a == ADOPTED:
        cnt["approved_adopted"] += 1
    if r["ver"]:
        cnt["verified"] += 1
    if a.startswith("approved") and r["ver"]:
        cnt["both"] += 1
    if a.startswith("approved") and not r["ver"]:
        cnt["appr_unver"] += 1
    if a.startswith("open"):
        cnt[a] += 1
    if any(o for f, o in r["eq"]):
        cnt["once_rows"] += 1
    cnt["once_pairs"] += sum(1 for f, o in r["eq"] if o)
def _okey(kv):
    m = re.search(r"OS (\d+)", kv[0])
    return (0, int(m.group(1)), "") if m else (1, 0, kv[0])


open_kinds = sorted(((k, v) for k, v in cnt.items() if k.startswith("open (")), key=_okey)
summary = ["## Z. Counts (generated)", "",
           "- Rows: %d (%d combined rows split into %d; %d duplicate rows merged into the row they repeat)." % (
               cnt["rows"], len(SPLIT), sum(len(v) for v in SPLIT.values()), len(merged_log)),
           "- Approved: %d (%d decided by OS on 2026-11-23 and 2026-11-24, %d by an item's recommendation adopted "
           "(OS: 'I trust you', 2026-11-24), the rest by the decider). Open: %d (%s)." % (
               cnt["approved"], cnt["approved_os"], cnt["approved_adopted"], cnt["open"],
               ", ".join("%s %d" % (k, v) for k, v in open_kinds)),
           "- Verified: %d. Approved and verified: %d. Approved but not verified: %d (the native reviewer screens "
           "these first)." % (cnt["verified"], cnt["both"], cnt["appr_unver"]),
           "- Rows with at least one equivalent named once: %d (%d pairs; they make the back-matter table of regional "
           "variants)." % (cnt["once_rows"], cnt["once_pairs"]),
           "- Merged duplicates (removed row → kept row): " + "; ".join("%s → %s" % (a, b) for a, b in merged_log) + ".",
           ""]
lines += summary
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- counts block of checks/os_review_es.md
SPEC = ROOT / "translations/es/spec"
REVIEW = ROOT / "translations/es/checks/os_review_es.md"
estilo = (SPEC / "estilo_es.md").read_text(encoding="utf-8")
rule_ids = sorted(set(re.findall(r"\*\*(R\d+[a-z]?)\.", estilo)), key=lambda x: (int(re.sub(r"\D", "", x)), x))
rules_body = estilo.split("## Decided by OS")[0]
rules_open = [m.group(1) for m in re.finditer(r"\*\*(R\d+[a-z]?)\.(.*?)(?=\n- \*\*R|\n## |\Z)", rules_body, re.S)
              if "[OPEN" in m.group(2) or "OPEN, OS" in m.group(2)]
g_rows = collections.Counter()
for ln in (SPEC / "strings_glossary_es.md").read_text(encoding="utf-8").splitlines():
    if not ln.startswith("| ") or ln.startswith("| English") or ln.startswith("| ---"):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    last = cells[-1] if len(cells) >= 3 else ""
    g_rows["all"] += 1
    if last.startswith("approved"):
        g_rows["approved"] += 1
    elif "native" in last:
        g_rows["native"] += 1
    elif re.search(r"\bOS\b", last):
        g_rows["os"] += 1
    else:
        g_rows["provisional"] += 1
os_items = ", ".join("%s: %d" % (k.replace("open (", "").rstrip(")"), v) for k, v in open_kinds if "OS" in k)
block = [
    "<!-- counts:start (generated by termwork/tools/make_tb.py; do not edit) -->",
    "- **Term base 0.3**: %d rows after splitting combined rows and merging duplicates. **Approved %d** (%d decided by "
    "OS on 2026-11-23 and 2026-11-24, %d by an item's recommendation adopted (OS: 'I trust you', 2026-11-24), %d by the "
    "decider); **open %d**: %d wait on an item below%s, %d on the native reviewer, %d have no "
    "source (plausible standard words; a native confirms them in bulk), %d thin evidence." % (
        cnt["rows"], cnt["approved"], cnt["approved_os"], cnt["approved_adopted"],
        cnt["approved"] - cnt["approved_os"] - cnt["approved_adopted"], cnt["open"],
        sum(v for k, v in open_kinds if "OS" in k), (" (%s)" % os_items) if os_items else "", cnt["open (native)"], cnt["open (no source)"],
        cnt["open (thin evidence)"]),
    "- **Verified %d** (a checked source uses the preferred form for the same concept); approved but not verified %d "
    "(the native reviewer screens these first). %d rows name an equivalent once (%d pairs for the back-matter table of "
    "regional variants)." % (cnt["verified"], cnt["appr_unver"], cnt["once_rows"], cnt["once_pairs"]),
    "- **Rule file** (`estilo_es.md` 0.4): %d numbered rules (R0–R63, some in parts), %d still marked open." % (
        len(rule_ids), len(rules_open)),
    "- **Figure-string glossary**: %d table rows: %d approved through the term base, %d tied to an OS item, %d for the "
    "native reviewer, %d provisional." % (g_rows["all"], g_rows["approved"], g_rows["os"], g_rows["native"],
                                          g_rows["provisional"]),
    "<!-- counts:end -->"]
rv = REVIEW.read_text(encoding="utf-8")
rv = re.sub(r"<!-- counts:start.*?<!-- counts:end -->", lambda m: "\n".join(block), rv, flags=re.S)
REVIEW.write_text(rv, encoding="utf-8")

missing = [k for k in OVN if k not in used_ov]
print("override keys not matched:", missing, file=sys.stderr)
print(dict(cnt), file=sys.stderr)
print("written", OUT, file=sys.stderr)
