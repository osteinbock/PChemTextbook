"""Rerun 2, step 6: build the blind translation-detection sets (ZH-B, run by the main session).

Usage (from translations\\zh):  python -I checks\\rerun2\\make_blind_sets.py
Reads: old 10.4 (git HEAD = pilot 1), new 10.4 (working copy), checks\\rerun2\\blind_native_reserve.md.
Writes (gitignored, since they quote third-party text): checks\\rerun2\\blind_set_A.txt, blind_set_B.txt,
blind_key.md, and one shuffled prompt body per judge run in checks\\rerun2\\blind_runs\\ (also gitignored).
"""
import os
import random
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ZH = os.path.dirname(os.path.dirname(HERE))
PY = sys.executable

# paragraph numbers in to_plain.py output: pilot 1 (old) and rerun 2 (new) of the same English paragraph
PAIRS = [(2, 2), (4, 4), (6, 6), (8, 9), (12, 13), (16, 17)]


def plain(rev):
    args = [PY, "-I", os.path.join(HERE, "to_plain.py"), os.path.join("src", "ch10_04.tex")]
    if rev:
        args += ["--rev", rev]
    out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", cwd=ZH).stdout
    return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\[(\d+)\] (.*)$", out, re.M)}


CJK = r"[一-鿿　-〿＀-￯“”‘’]"


def normalize(t):
    """Same surface for every passage: no spaces between Chinese characters and marks, full-width Chinese
    punctuation next to Chinese text, simple formulas in Unicode."""
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(rf"(?<={CJK}) (?={CJK})", "", t)
    t = re.sub(rf"(?<={CJK}) (?=[(;:,])|(?<=[(;:,]) (?={CJK})", "", t)
    t = re.sub(rf"(?<={CJK})\(|\((?={CJK})", "（", t)
    t = re.sub(rf"\)(?={CJK})|(?<={CJK})\)", "）", t)
    t = re.sub(rf"(?<={CJK});|;(?={CJK})", "；", t)
    t = re.sub(rf"(?<={CJK}),|,(?={CJK})", "，", t)
    t = re.sub(rf"(?<={CJK}):|:(?={CJK})", "：", t)
    t = t.replace("Ag++Cl-", "Ag⁺+Cl⁻").replace("Fe3++Sn2+", "Fe³⁺+Sn²⁺")
    t = re.sub(r"\bp([123])(?![0-9])", lambda m: "p" + "₁₂₃"[int(m.group(1)) - 1], t)
    return t


def natives():
    src = open(os.path.join(HERE, "blind_native_reserve.md"), encoding="utf-8").read()
    blocks = re.findall(r"^## (N\d)\..*?```text\n(.*?)```", src, re.S | re.M)
    return [(k, normalize(v)) for k, v in blocks]


def main():
    old, new = plain("HEAD"), plain(None)
    nat = natives()
    assert len(nat) == 6, len(nat)
    items_A = [("old", i + 1, normalize(old[o])) for i, (o, n) in enumerate(PAIRS[:3])] + \
              [("new", i + 4, normalize(new[n])) for i, (o, n) in enumerate(PAIRS[3:])]
    items_B = [("new", i + 1, normalize(new[n])) for i, (o, n) in enumerate(PAIRS[:3])] + \
              [("old", i + 4, normalize(old[o])) for i, (o, n) in enumerate(PAIRS[3:])]
    nat_items = [("native", k, t) for k, t in nat]
    os.makedirs(os.path.join(HERE, "blind_runs"), exist_ok=True)
    key = ["# Blind test key (internal, gitignored)", ""]
    for setname, items in (("A", items_A), ("B", items_B)):
        allitems = items + nat_items
        # one fixed order for the plain file given to OS (ChatGPT), shuffled with a fixed seed
        rnd = random.Random("rerun2-" + setname)
        order = allitems[:]
        rnd.shuffle(order)
        with open(os.path.join(HERE, f"blind_set_{setname}.txt"), "w", encoding="utf-8") as f:
            for j, (_, _, t) in enumerate(order, 1):
                f.write(f"[{j}] {t}\n\n")
        key.append(f"## Set {setname} (plain file order)")
        key += [f"- [{j}] {kind} {ref}" for j, (kind, ref, _) in enumerate(order, 1)]
        key.append("")
        for judge in ("opus", "sonnet", "haiku", "fable"):
            rnd = random.Random(f"rerun2-{setname}-{judge}")
            order = allitems[:]
            rnd.shuffle(order)
            with open(os.path.join(HERE, "blind_runs", f"{setname}_{judge}.txt"), "w", encoding="utf-8") as f:
                for j, (_, _, t) in enumerate(order, 1):
                    f.write(f"[{j}] {t}\n\n")
            key.append(f"### Set {setname}, judge {judge}")
            key += [f"- [{j}] {kind} {ref}" for j, (kind, ref, _) in enumerate(order, 1)]
            key.append("")
    open(os.path.join(HERE, "blind_key.md"), "w", encoding="utf-8").write("\n".join(key))
    print("written: blind_set_A.txt, blind_set_B.txt, blind_key.md, blind_runs/*.txt")


if __name__ == "__main__":
    main()
