"""Index base forms and "véase" entries of the Spanish edition (translations/es; build tool, run by
tools/make_wrappers.py for every build). On the model of the German tools/index_forms.py
(2026-11-22); infrastructure agent of the full Spanish run, 2026-11-24. estilo_es.md R62.

Usage: python -I tools/index_forms.py [--report] [--job JOB --used FILE]      (run from translations/es)

1. Base forms. A Spanish \\term{...} is written as the sentence needs it ("las isotermas", "Entalpía"
   at a sentence start, "coeficientes de actividad"), and \\term puts exactly that text into the index.
   Where the text is an inflection of a term-base preferred form (an article in front, a capital at
   a sentence start, a plural for the singular form), the index gets the term-base form instead:
   one \\opchemindexform{shown}{base} line in <build>/gen/indexforms.tex (both overlays read it).
   The term-base form is found by pairing the file's \\term entries with the English ones (same
   order; spec/termbase_es_book.md English -> Preferred) or, when the counts differ, by the
   inflection alone among all preferred forms. An explicit key (\\term[key]{...}) is never changed.
2. "Véase" entries (<build>/gen/index_see_<job>.tex with --job, input by the body before
   \\printindex; --used FILE lists the build's Spanish sources, whose headwords count): from every
   approved equivalent named once (term base "[once: yes]": regional forms, English terms,
   acronyms), from the acronym of a preferred form ("RMN" -> resonancia magnética nuclear) and from
   every English term named in \\en{...} right after a \\term in the sources ("(en inglés,
   \\en{rate-determining step})"), to the Spanish headword: \\index{disolución|see{solución}}. Only
   for headwords the build's index has, and never for a form that is a headword itself.
--report lists every Spanish \\term whose text is not a term-base form (with the form found, if any)
and the files whose \\term count differs from the English.
"""
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "tools"))
import strings_es as S  # noqa: E402
import termbase_es as TB  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
GEN = os.path.join(HERE, S.BUILD_DIR, "gen")
TERM = re.compile(r"\\term(?:\[([^\]]*)\])?\{((?:[^{}]|\{[^{}]*\})*)\}")
INDEX = re.compile(r"\\index\{((?:[^{}]|\{[^{}]*\})*)\}")
EN_AFTER = re.compile(r"\\term(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}\s*\((?:[^()\\]|\\textit\{)*?"
                      r"\\en\{([^{}]+)\}")
ARTICLES = ("el ", "la ", "los ", "las ", "un ", "una ", "unos ", "unas ", "lo ")


def nocomment(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def plain(s):
    return " ".join(re.sub(r"\\-|[{}]", "", s).split())


def fold(s):
    t = unicodedata.normalize("NFKD", s.replace("ñ", "n~"))
    return "".join(c for c in t if not unicodedata.combining(c)).lower()


def clean_en(s):
    s = s.replace("◆", "")
    s = re.sub(r"\(also:[^()]*\)", "", s)
    return TB.strip_parens(s)


def alternatives(s):
    return [x.strip() for x in re.split(r"\s*(?:;|\s/\s)\s*", s) if x.strip()]


def termbase():
    """({english lowercase: preferred base form}, {preferred forms lowercase})."""
    out, forms = {}, set()
    for r in TB.rows():
        pref = r["pref"].split(";")[0]
        es = [TB.preferred_acronym(p)[0] for p in alternatives(pref)]
        es = [e for e in es if e and e != "–"]
        en = alternatives(clean_en(r["en"]))
        for e in es:
            forms.add(e.lower())
        if len(en) == len(es):
            for a, b in zip(en, es):
                out.setdefault(a.lower(), b)
        elif len(es) == 1:
            for a in en:
                out.setdefault(a.lower(), es[0])
    return out, forms


def word_inflects(x, y):
    """x and y are the same word up to the plural ending (-s, -es, -z/-ces) and accents."""
    a, b = fold(x), fold(y)
    if a == b:
        return True
    for p, q in ((a, b), (b, a)):
        if p in (q + "s", q + "es") or (q.endswith("z") and p == q[:-1] + "ces"):
            return True
    return False


def inflection(shown, base):
    """True if shown is base with an article in front, another case of the first letter, or other
    plural endings (word by word), never another term."""
    s = shown
    for a in ARTICLES:
        if s.lower().startswith(a):
            s = s[len(a):]
            break
    a, b = s.split(), base.split()
    if len(a) != len(b) or not a:
        return False
    return all(word_inflects(x, y) for x, y in zip(a, b))


def files():
    for f in sorted(os.listdir(os.path.join(HERE, "src"))):
        if f.endswith(".tex"):
            yield f, nocomment(open(os.path.join(HERE, "src", f), encoding="utf-8").read())


def main():
    tb, forms = termbase()
    by_key = {}
    for f in forms:
        by_key.setdefault(" ".join(fold(w).rstrip("s") for w in f.split()), set()).add(f)
    original = {}
    for r in TB.rows():
        for p in alternatives(r["pref"].split(";")[0]):
            b = TB.preferred_acronym(p)[0]
            original.setdefault(b.lower(), b)
    mapped, report, mismatch = {}, [], []
    headwords = set()
    english_after = []
    job = sys.argv[sys.argv.index("--job") + 1] if "--job" in sys.argv else ""
    used = None
    if "--used" in sys.argv:
        used = {os.path.normcase(os.path.abspath(x.strip())) for x in
                open(sys.argv[sys.argv.index("--used") + 1], encoding="utf-8") if x.strip()}
    for f, t in files():
        fh, efa = set(), []
        inbuild = used is None or os.path.normcase(os.path.join(HERE, "src", f)) in used
        es = TERM.findall(t)
        en_path = os.path.join(BOOK, "src", f)
        en = TERM.findall(nocomment(open(en_path, encoding="utf-8").read())) if os.path.exists(en_path) else []
        if en and len(es) != len(en):
            mismatch.append("%s (%d Spanish, %d English)" % (f, len(es), len(en)))
        for i, (key, text) in enumerate(es):
            shown = plain(text)
            if key:
                fh.add(shown.lower())
                continue
            if shown.lower() in forms and shown == original.get(shown.lower(), shown):
                fh.add(shown.lower())
                continue
            base = None
            if en and len(es) == len(en):
                cand = tb.get(plain(en[i][1]).lower())
                if cand and "$" not in shown and inflection(shown, cand):
                    base = cand
            if base is None and "$" not in shown:
                s = shown
                for a in ARTICLES:
                    if s.lower().startswith(a):
                        s = s[len(a):]
                        break
                cands = by_key.get(" ".join(fold(w).rstrip("s") for w in s.split()), set())
                cands = [original.get(c, c) for c in cands if inflection(shown, original.get(c, c))]
                if len(cands) == 1:
                    base = cands[0]
            if base and base != shown:
                mapped[shown] = base
                fh.add(base.lower())
            else:
                fh.add(shown.lower())
            report.append((f, shown, plain(en[i][1]) if en and len(es) == len(en) else "?", base or ""))
        for m in INDEX.finditer(t):
            top = re.split(r"[!|]", m.group(1))[0]
            fh.add(plain(top.split("@")[-1]).lower())
        for m in EN_AFTER.finditer(t):
            efa.append((plain(m.group(2)), plain(m.group(1))))
        if inbuild:
            headwords |= fh
            english_after += efa
    # ---- "véase" entries ------------------------------------------------------------------------
    see = {}

    def add(frm, to):
        frm, to = plain(frm).strip(), plain(to).strip()
        if not frm or not to or frm.lower() == to.lower() or frm.lower() in headwords:
            return
        if to.lower() not in headwords or "$" in frm:
            return
        see.setdefault(frm, to)
    sys.path.insert(0, os.path.join(HERE, "backmatter"))
    from strings_back import VARIANT_ROWS     # rows whose pairs do not split mechanically
    for r in TB.rows():
        pref, acro = TB.preferred_acronym(alternatives(r["pref"].split(";")[0])[0] if r["pref"] else "")
        if acro and re.fullmatch(r"[A-ZÁÉÍÓÚ]{2,6}", acro):
            add(acro, pref)
        if r["en"] in VARIANT_ROWS:
            for p, form, _ in VARIANT_ROWS[r["en"]]:
                add(form, p)
            continue
        for form, note, rest in TB.once_items(r["equiv"]):
            for alt in [TB.strip_parens(x) for x in form.split(",")] if "," in form and not note.startswith("English") else [TB.strip_parens(form)]:
                add(alt, pref)
            if (re.fullmatch(r"[A-Z]{2,6}(?:,\s*[A-Z]{2,6})*", note)    # "resonancia de espín electrónico (REE, ESR)"
                    and note not in ("IUPAC", "ES", "WP", "RAE", "MX")):
                for a in re.split(r",\s*", note):
                    add(a, pref)
    for en_word, shown in english_after:
        add(en_word, mapped.get(shown, shown))
    os.makedirs(GEN, exist_ok=True)
    lines = ["% Generated by translations/es/tools/index_forms.py from src/ and spec/termbase_es_book.md; "
             "do not edit.", "% \\opchemindexform{text as shown}{index form (term base)}"]
    lines += ["\\opchemindexform{%s}{%s}" % kv for kv in sorted(mapped.items())]
    with open(os.path.join(GEN, "indexforms.tex"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    sl = ["% Generated by translations/es/tools/index_forms.py: \"véase\" entries (estilo_es.md R62); do not edit."]
    sl += ["\\index{%s|see{%s}}" % kv for kv in sorted(see.items(), key=lambda kv: fold(kv[0]))]
    with open(os.path.join(GEN, "index_see_%s.tex" % job if job else "index_see.tex"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(sl) + "\n")
    if "--report" in sys.argv:
        for r in report:
            print("%-24s %-40s <- %-36s %s" % r)
        for m in mismatch:
            print("term count differs:", m)
        for kv in sorted(see.items()):
            print("véase: %s -> %s" % kv)
    print("index_forms: %d Spanish \\term not in term-base form, %d mapped to a term-base form; %d \"véase\" "
          "entries; %d files with a different \\term count (%s/gen/indexforms.tex, index_see.tex)"
          % (len(report), len(mapped), len(see), len(mismatch), S.BUILD_DIR))


main()
