"""German index sorting for the print build (translations/de).

Usage: python -I translations/de/tools/index_de.py <job>.idx
Then:  makeindex -s tools/index_de.ist <job>.idx

makeindex sorts bytes: "Übergangszustand" (UTF-8 C3 9C) would sort after "Z" and open a group of
its own. This pass gives every index entry an explicit sort key, so umlauts sort as their base
letters (DIN 5007-1: ä -> a, ö -> o, ü -> u, ß -> ss) and letters ignore case:
  \\indexentry{Übergangszustand|hyperpage}{48} -> \\indexentry{ubergangszustand@Übergangszustand|hyperpage}{48}
- each level of a subentry (a!b) gets its own key; a level that already has a key (\\term[key]{...},
  key@text) keeps it, with its umlauts folded;
- the encapsulator after | (hyperpage, see{...}) is not touched;
- math, commands and braces are dropped from the key when the entry has letters outside math
  ("$g$-Faktor" files under G, as the English book's \\term[g-value]{$g$-value} does); an entry of
  math only keeps its text and sorts under "Symbole".
The file is rewritten in place; running the pass twice changes nothing. The same folding is done for
the HTML edition by opchemhtml-de.sty.ltxml (\\index), so both editions sort alike.
"""
import re
import sys
import unicodedata

FOLD = {"ä": "a", "ö": "o", "ü": "u", "Ä": "a", "Ö": "o", "Ü": "u", "ß": "ss", "ẞ": "ss",
        "ø": "o", "Ø": "o"}            # ø has no decomposition (Møller-Plesset under M, before Multiplett)


def fold(s):
    """The sort key of one index level's text."""
    t = s
    outside = re.sub(r"\$[^$]*\$", "", t)
    outside = re.sub(r"\\[A-Za-z]+\*?|\\.|[{}]", "", outside)
    if re.search(r"[A-Za-zÄÖÜäöüß]", outside):        # letters outside math: keep the math's letters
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
    if len(parts) > 1:                          # key@text: fold the key's umlauts only
        key = "".join(FOLD.get(c, c) for c in parts[0])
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
    out, changed, umlauts = [], 0, 0
    for line in lines:
        if not line.startswith("\\indexentry{"):
            out.append(line)
            continue
        content, j = group(line, len("\\indexentry"))
        new = entry(content)
        if new != content:
            changed += 1
        if re.search("[ÄÖÜäöüß]", content):
            umlauts += 1
        out.append("\\indexentry{" + new + "}" + line[j:])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("index_de: %d entries, %d sort keys added or folded, %d with umlauts or ß"
          % (sum(l.startswith("\\indexentry") for l in lines), changed, umlauts))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--test":
        for s in ("Übergangszustand", "Arrhenius-Gleichung", "$g$-Faktor", "$\\Delta_\\mathrm{r}H$",
                  "Gleichgewicht!chemisches", "g-value@$g$-Faktor", "Größe|hyperpage",
                  "emf|hyperxindexformat{\\see{Zellspannung}}", "Maß"):
            print("%-45s -> %s" % (s, entry(s)))
    else:
        main(sys.argv[1])
