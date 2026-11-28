r"""Index sorting for the print build of the Indonesian edition (translations/id; copied unchanged in its
logic from the Spanish tools/index_es.py by ID-P, 2026-11-26: Indonesian uses the plain Latin alphabet,
so the folding below matters only for accented names; the Spanish n-tilde rule is kept, harmless).

Usage: python -I translations/id/tools/index_id.py <job>.idx
Then:  makeindex -s tools/index_id.ist <job>.idx

makeindex sorts bytes: "Ángulo" (UTF-8 C3 81) would sort after "Z" and open a group of its own.
This pass gives every index entry an explicit sort key, so accented letters sort as their base
letters (á -> a, ü -> u) and ñ after n (key "n~", which sorts after "nz"), and letters ignore case:
  \indexentry{ángulo|hyperpage}{48} -> \indexentry{angulo@ángulo|hyperpage}{48}
- each level of a subentry (a!b) gets its own key; a level that already has a key (\term[key]{...},
  key@text) keeps it, with its accents folded;
- the encapsulator after | (hyperpage, see{...}) is not touched;
- math, commands and braces are dropped from the key when the entry has letters outside math; an
  entry of math only keeps its text and sorts under the symbols heading.
The file is rewritten in place; running the pass twice changes nothing. postprocess_id.py sorts the
HTML index the same way.
"""
import re
import sys
import unicodedata

FOLD = {"ñ": "n~", "Ñ": "n~", "ø": "o", "Ø": "o", "ß": "ss"}   # other accents: NFKD below


def fold(s):
    """The sort key of one index level's text."""
    t = s
    outside = re.sub(r"\$[^$]*\$", "", t)
    outside = re.sub(r"\\[A-Za-z]+\*?|\\.|[{}]", "", outside)
    if re.search(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", outside):        # letters outside math: keep the math's letters
        t = re.sub(r"\$([^$]*)\$", lambda m: re.sub(r"\\[A-Za-z]+|[^A-Za-z0-9]", "", m.group(1)), t)
    else:
        return None                                      # math only: makeindex files it under symbols
    t = re.sub(r"\\[A-Za-z]+\*?", "", t)                 # command names (\textit, \mathrm)
    t = re.sub(r"\\(.)", r"\1", t)                       # \- \' \& ...
    t = t.replace("{", "").replace("}", "").replace("~", " ").replace("--", "-")
    t = "".join(FOLD.get(c, c) for c in t)
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = " ".join(t.lower().split()).strip(" -")
    t = re.sub(r"^\d+", lambda m: m.group().zfill(6), t)   # a leading number sorts by value (90° before 180°)
    return t or None


def split_top(s, ch):
    """Split s at the unquoted, unbraced occurrences of ch (makeindex's quote character is ")."""
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        c = s[i]
        if c == '"' and i + 1 < len(s):
            cur += s[i:i + 2]
            i += 2
            continue
        if c == "\\" and i + 1 < len(s):
            cur += s[i:i + 2]
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        if c == ch and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += c
        i += 1
    out.append(cur)
    return out


def level(lv):
    parts = split_top(lv, "@")
    if len(parts) > 1:                          # key@text: fold the key's accents only
        key = unicodedata.normalize("NFKD", "".join(FOLD.get(c, c) for c in parts[0]))
        key = "".join(c for c in key if not unicodedata.combining(c))
        return key + "@" + "@".join(parts[1:])
    k = fold(lv)
    if k is None or k == lv:
        return lv
    return k + "@" + lv


def entry(content):
    main, *encap = split_top(content, "|")
    levels = split_top(main, "!")
    new = "!".join(level(x) for x in levels)
    return new + ("|" + "|".join(encap) if encap else "")


def group(s, i):
    """The brace group starting at s[i] == '{' -> (contents, index after it)."""
    depth = 0
    j = i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced index entry: " + s[i:i + 60])


def main(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    out, changed, accents = [], 0, 0
    for line in lines:
        if not line.startswith("\\indexentry{"):
            out.append(line)
            continue
        content, j = group(line, len("\\indexentry"))
        new = entry(content)
        if new != content:
            changed += 1
        if re.search("[ÁÉÍÓÚÜÑáéíóúüñ]", content):
            accents += 1
        out.append("\\indexentry{" + new + "}" + line[j:])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("index_id: %d entries, %d sort keys added or folded, %d with accents or ñ"
          % (sum(l.startswith("\\indexentry") for l in lines), changed, accents))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--test":
        for s in ("ángulo", "ecuación de Arrhenius", "factor $g$", "$\\Delta_\\mathrm{r}H$",
                  "equilibrio!químico", "g-value@factor $g$", "Ñandú|hyperpage", "nylon",
                  "emf|hyperxindexformat{\\see{fuerza electromotriz}}"):
            print("%-45s -> %s" % (s, entry(s)))
    else:
        main(sys.argv[1])
