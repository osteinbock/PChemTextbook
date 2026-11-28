"""Spanish figures and figure texts for one or more sections, from the English scripts' own numbers.

Usage: python -I translations/zh/compute/run_zh.py chNN_SS [chNN_SS ...] [--look] [--check]
       [--strings DIR] [--trust-english-out]

For each section, with the Spanish strings of translations/zh/strings/<section>.py (and the shared
ones of strings/common.py):
 1. runs book/compute/chNN/<section>.py unchanged, in this process (compute/zh_harness.py), into a
    staging folder under translations/zh/build; every matplotlib text goes through the FIG table
    (labels replaced, numbers in Spanish form, numeric tick labels with a decimal comma);
 2. checks that the English values of the run equal book/compute/out/<section>.tex;
 3. writes build/compute/out/<section>_zh.tex: Chinese alt texts, long descriptions and word values
    (\\opchemsetval lines that override the English ones; numbers are never overridden), from the
    VALUES templates filled with the numbers of the English text;
 4. translates the CSV cells with English words (CSV table); numbers in the files stay as they are;
 5. writes the Spanish TikZ sources (TIKZ replacements) to build/figures/src/<name>.tex, and adds
    Spanish number forms \\ES<name> to the script's *_values.tex for TikZ labels;
 6. only if every check passes, moves the outputs into build/ (figures/, figures/src/,
    compute/out/); otherwise nothing in build/ changes and the exit status is 1.
Checks: every figure text, CSV cell, value and TikZ label with English words has Spanish (no TODO);
every number of an English text is used exactly once by its template and no number is typed by
hand; alt texts at most 160 characters (a warning above 150); no TeX special characters in values;
each TikZ replacement matches as often as stated; no English label word left in a Spanish TikZ
label; entries for strings the script no longer writes are reported.
--look also writes PNG previews to build/look/es_<figure>.png (matplotlib figures, and the Spanish
TikZ sources compiled with LuaLaTeX), to look at; the build does not use them.
--check runs every check but leaves build/ unchanged (previews of --look are still written).
--strings DIR reads the section modules from DIR instead (testing).
--trust-english-out: a script that checks the time stamps of book/compute/out files (ch01_04
checks that ch01_03.tex is newer than registry/data.json) sees them as fresh. Use it only while an
English rebuild is pending; the check that the run's values equal book/compute/out still applies.
Several sections run one after another, each in its own process. Exit status: 0 all passed,
1 a check failed or a string is missing, 2 the English script failed.
"""
import csv
import importlib.util
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ES = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ES, "strings"))
import zh_harness as H  # noqa: E402
import strings_zh as ZS  # noqa: E402
import common as C  # noqa: E402

TEX_SPECIAL = set("%#&_^\\{}~$")
LUALATEX = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "MiKTeX", "miktex", "bin",
                        "x64", "lualatex.exe")


def load_module(section, strings_dir):
    p = os.path.join(strings_dir, section + ".py")
    if not os.path.exists(p):
        raise SystemExit("%s: no Spanish string module %s (write it with "
                         "translations/zh/tools/figure_skeleton.py %s)" % (section, p, section))
    spec = importlib.util.spec_from_file_location("es_strings_" + section, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def zh_tikz_fonts(t, name, errors):
    r"""The Noto Sans SC fallback in a Chinese TikZ source (ZH-P, 2026-11-26): the source's own
    \setmainfont{...}[...] gets luaotfload fallbacks for its four shapes, so every Chinese character of
    a label comes from Noto Sans SC and every Latin letter, digit and formula stays as in English.
    LuaLaTeX only (build_zh.ps1 makes the SVG from the PDF, tools/pdf2svg_zh.py)."""
    m = re.search(r"\\setmainfont\{[^}]*\}\[([^\]]*)\]", t)
    if not m:
        errors.append("TIKZ %r: no \\setmainfont{...}[...] to add the Chinese font to" % name)
        return t
    d, f = ZS.FONT_DIR, ":mode=node;script=hani;language=ZHS;"
    lua = ("\\directlua{luaotfload.add_fallback(\"opchemzhfig\", {\"[%s%s]%s\"})"
           "luaotfload.add_fallback(\"opchemzhfigbf\", {\"[%s%s]%s\"})}\n"
           % (d, ZS.FONTS["sans"], f, d, ZS.FONTS["sansbold"], f))
    feats = (",UprightFeatures={RawFeature={fallback=opchemzhfig}},ItalicFeatures={RawFeature={fallback=opchemzhfig}},"
             "BoldFeatures={RawFeature={fallback=opchemzhfigbf}},BoldItalicFeatures={RawFeature={fallback=opchemzhfigbf}}")
    return t[:m.start()] + lua + t[m.start():m.end(1)] + feats + t[m.end(1):]


class Section:
    def __init__(self, section, mod, look):
        self.s, self.mod, self.look = section, mod, look
        self.fig = dict(C.FIG)
        self.fig.update(getattr(mod, "FIG", {}))
        self.csvt = dict(C.CSV)
        self.csvt.update(getattr(mod, "CSV", {}))
        self.values = dict(getattr(mod, "VALUES", {}))
        self.tikz = dict(getattr(mod, "TIKZ", {}))
        self.keep = set(getattr(mod, "TIKZ_KEEP", []))
        self.missing, self.errors, self.warnings = [], [], []
        self.spanish = set()
        self.used_fig, self.used_csv = set(), set()
        self.stage = os.path.join(H.BUILD, "_stage_" + section)

    def miss(self, what):
        if what not in self.missing:
            self.missing.append(what)

    # ---- figure texts ---------------------------------------------------------------------
    def on_text(self, raw, text):
        if not raw or raw in self.spanish:
            return None
        key, nums = C.templ(raw)
        entry = self.fig.get(key)
        if entry is None:
            if C.needs_spanish(raw):
                self.miss("FIG %r" % key)
                return None
            out = ZS.text_unit_products(C.numeric_es(raw))
            self.spanish.add(out)
            return out
        de, props = (entry if isinstance(entry, tuple) else (entry, None))
        if C.is_todo(de):
            self.miss("FIG %r" % key)
            return None
        try:
            out = ZS.text_unit_products(C.fill(de, nums, what="FIG %r" % key, math_aware=True))
        except ValueError as e:
            if str(e) not in self.errors:
                self.errors.append(str(e))
            return None
        self.used_fig.add(key)
        self.spanish.add(out)
        if props:
            text._de_props, text._de_done = props, False
        return out

    def on_save(self, figure, fname):
        if not self.look or not isinstance(fname, (str, os.PathLike)) or getattr(self, "_saving", False):
            return                       # (the preview's own savefig comes through here too)
        base = os.path.splitext(os.path.basename(os.fspath(fname)))[0]
        if base in getattr(self, "_looked", set()):
            return
        self._looked = getattr(self, "_looked", set()) | {base}
        d = os.path.join(H.BUILD, "look")
        os.makedirs(d, exist_ok=True)
        self._saving = True
        try:
            figure.savefig(os.path.join(d, "zh_" + base + ".png"), dpi=200)
        finally:
            self._saving = False

    # ---- values ---------------------------------------------------------------------------
    def spanish_values(self, items):
        lines = ["%% Generated by translations/zh/compute/run_zh.py from strings/%s.py; do not edit."
                 % self.s,
                 "% Spanish alt texts, long descriptions and word values; numbers are never overridden."]
        keys = set()
        for key, text in items:
            keys.add(key)
            if not C.needs_spanish(text):
                if key in self.values:
                    self.errors.append("VALUES %r: the English value %r has no English words; "
                                       "numbers are not overridden (remove the entry)" % (key, text))
                continue
            t = self.values.get(key)
            if t is None:
                t = C.auto_value(text)
            if C.is_todo(t):
                self.miss("VALUES %r" % key)
                continue
            try:
                de = C.fill(t, C.numbers(text), what="VALUES %r" % key, words=C.number_words(text))
            except ValueError as e:
                self.errors.append(str(e))
                continue
            bad = sorted((set(de) & TEX_SPECIAL) - set(text))      # the English's own TeX is fine
            if bad:
                self.errors.append("VALUES %r: TeX special characters %s in the Spanish" % (key, bad))
                continue
            if key.endswith("-alt"):
                limit = max(160, len(text) + 10)     # a few English alt texts are 151-157 long
                if len(de) > limit:
                    self.errors.append("VALUES %r: alt text of %d characters (at most about 150; "
                                       "the English has %d)" % (key, len(de), len(text)))
                elif len(de) > 150:
                    self.warnings.append("VALUES %r: alt text of %d characters" % (key, len(de)))
            if C.needs_spanish(de) and C.english_words(de) == C.english_words(text):
                self.warnings.append("VALUES %r: the Spanish equals the English words" % key)
            lines.append("\\opchemsetval{%s}{%s}" % (key, de))
        for key in self.values:
            if key not in keys:
                self.errors.append("VALUES %r: the English script writes no such value" % key)
        return lines

    # ---- CSV --------------------------------------------------------------------------------
    def spanish_csv(self, path):
        rows = list(csv.reader(open(path, newline="", encoding="utf-8")))
        for r, row in enumerate(rows):
            for i, cell in enumerate(row):
                if not cell or C.PURE_NUMBER.match(cell):
                    continue
                key, nums = C.templ(cell)
                t = self.csvt.get(key)
                if t is None:
                    if C.needs_spanish(cell):
                        self.miss("CSV %r (%s)" % (key, os.path.basename(path)))
                    elif r == 0:
                        row[i] = ZS.text_unit_products(C.numeric_es(cell, math_aware=False))
                    continue
                if C.is_todo(t):
                    self.miss("CSV %r (%s)" % (key, os.path.basename(path)))
                    continue
                try:
                    row[i] = ZS.text_unit_products(C.fill(t, nums, what="CSV %r" % key))
                    self.used_csv.add(key)
                except ValueError as e:
                    if str(e) not in self.errors:
                        self.errors.append(str(e))
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)

    # ---- TikZ -------------------------------------------------------------------------------
    def spanish_tikz(self, decimal_macros):
        names = H.section_tikz(self.s)
        for name in self.tikz:
            if name not in names:
                self.errors.append("TIKZ %r: not a TikZ source of this section (%s)" % (name, names))
        out = {}
        for name in names:
            src = open(os.path.join(H.BOOK, "figures", "src", name + ".tex"), encoding="utf-8").read()
            en_words, en_decimal = set(), False
            for a, b in H.tikz_labels(src):
                en_words.update(C.english_tokens(src[a:b]))
            for a, b in H.tikz_labels(src, lists=False):
                if self._decimal(src[a:b], decimal_macros):
                    en_decimal = True
            if name not in self.tikz:
                if en_words or en_decimal:
                    self.miss("TIKZ %r (labels with English words %s%s)" % (
                        name, sorted(en_words)[:6], " or decimal points" if en_decimal else ""))
                continue
            t, todo = src, False
            for item in self.tikz[name]:
                en, de = item[0], item[1]
                n = item[2] if len(item) > 2 else 1
                if C.is_todo(de):
                    self.miss("TIKZ %r %r" % (name, en))
                    todo = True
                    continue
                if t.count(en) != n:
                    self.errors.append("TIKZ %r: %r found %d times, expected %d"
                                       % (name, en, t.count(en), n))
                    continue
                t = t.replace(en, de)
            if todo:
                continue
            for a, b in H.tikz_labels(t):
                lab = t[a:b]
                left = (set(C.english_tokens(lab)) & en_words) - self.keep
                if left:
                    self.miss("TIKZ %r: English words %s left in label %r" % (name, sorted(left), lab))
            for a, b in H.tikz_labels(t, lists=False):
                lab = t[a:b]
                m = self._decimal_macro(lab, decimal_macros)
                if m:
                    self.errors.append("TIKZ %r: label %r prints \\%s (%s) with a decimal point; "
                                       "use \\ES%s" % (name, lab, m, decimal_macros[m], m))
                elif self._decimal(lab, decimal_macros):
                    self.errors.append("TIKZ %r: decimal point in label %r" % (name, lab))
            out[name] = zh_tikz_fonts(t, name, self.errors)
        return out

    @classmethod
    def _decimal(cls, lab, decimal_macros):
        if not C.COMMA:          # the point build keeps the English decimal point (R13)
            return False
        return bool(cls._decimal_macro(lab, decimal_macros) or re.search(r"\d\.\d", lab))

    @staticmethod
    def _decimal_macro(lab, decimal_macros):
        if not C.COMMA:
            return None
        for m in re.findall(r"\\([A-Za-z]+)", lab):
            if m in decimal_macros:
                return m
        return None


def zh_values_file(path):
    """Add \\def\\ES<name>{Spanish form} for each decimal value macro of a *_values.tex file."""
    txt = open(path, encoding="utf-8").read()
    macros = H.values_macros(path)
    add = ["% Spanish number forms for labels (translations/zh/compute/run_zh.py)"]
    for k, v in macros.items():
        if H.DECIMAL.match(v):
            add.append("\\def\\ES%s{%s}" % (k, C.es_num(v, math=True).replace(C.MINUS, "-")))
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt.rstrip("\n") + "\n" + "\n".join(add) + "\n")
    return {k: v for k, v in macros.items() if H.DECIMAL.match(v)}


def look_tikz(name, tex_path):
    d = os.path.join(H.BUILD, "look", "tikz")
    os.makedirs(d, exist_ok=True)
    shutil.copy(tex_path, os.path.join(d, name + ".tex"))
    vals = os.path.join(os.path.dirname(tex_path), name[:7] + "_values.tex")
    if os.path.exists(vals):
        shutil.copy(vals, d)
    r = subprocess.run([LUALATEX, "-interaction=nonstopmode", "-halt-on-error", name + ".tex"],
                       cwd=d, capture_output=True, text=True, errors="replace")
    if r.returncode != 0:
        return "lualatex failed on %s (see build/look/tikz/%s.log)" % (name, name)
    try:
        import pymupdf
        doc = pymupdf.open(os.path.join(d, name + ".pdf"))
        doc[0].get_pixmap(dpi=200).save(os.path.join(H.BUILD, "look", "zh_" + name + ".png"))
    except Exception as e:   # noqa: BLE001
        return "no PNG preview for %s (%s); the PDF is build/look/tikz/%s.pdf" % (name, e, name)
    return None


def run_one(section, strings_dir, look, trust=False, check=False):
    mod = load_module(section, strings_dir)
    S = Section(section, mod, look)
    if os.path.exists(S.stage):
        shutil.rmtree(S.stage)
    try:
        run = H.run_english(section, on_text=S.on_text, root=S.stage, on_save=S.on_save,
                            trust_out=trust)
    except Exception as e:   # noqa: BLE001
        shutil.rmtree(S.stage, ignore_errors=True)
        print("%s: the English script failed: %s: %s" % (section, type(e).__name__, e))
        return 2
    diff = H.english_out_differs(section, root=S.stage)
    if diff:
        S.errors.append(diff)
    lines = S.spanish_values(run.values)
    for p in run.written:
        if p.lower().endswith(".csv"):
            S.spanish_csv(p)
    decimal = {}
    for p in run.written:
        if p.endswith("_values.tex"):
            decimal.update(zh_values_file(p))
    tikz = S.spanish_tikz(decimal)
    os.makedirs(os.path.join(S.stage, "figures", "src"), exist_ok=True)
    for name, t in tikz.items():
        with open(os.path.join(S.stage, "figures", "src", name + ".tex"), "w", encoding="utf-8") as f:
            f.write(t)
    for key in S.fig:
        if key not in S.used_fig and key not in C.FIG and not C.is_todo(
                S.fig[key] if not isinstance(S.fig[key], tuple) else S.fig[key][0]):
            S.warnings.append("FIG %r: the script shows no such text (stale entry?)" % key)
    for key in getattr(mod, "CSV", {}):
        if key not in S.used_csv and not C.is_todo(S.csvt[key]):
            S.warnings.append("CSV %r: no CSV file has this cell (stale entry?)" % key)
    if look:
        for name in tikz:
            w = look_tikz(name, os.path.join(S.stage, "figures", "src", name + ".tex"))
            if w:
                S.warnings.append(w)
    for w in S.warnings:
        print("%s: warning: %s" % (section, w))
    if S.missing or S.errors:
        for m in S.missing:
            print("%s: missing Spanish: %s" % (section, m))
        for e in S.errors:
            print("%s: error: %s" % (section, e))
        shutil.rmtree(S.stage, ignore_errors=True)
        print("%s: FAILED (%d missing, %d errors); build/ unchanged" % (section, len(S.missing),
                                                                       len(S.errors)))
        return 1
    if check:
        shutil.rmtree(S.stage, ignore_errors=True)
        print("%s: all checks passed (--check: build/ unchanged)" % section)
        return 0
    out = os.path.join(S.stage, "compute", "out")
    with open(os.path.join(out, section + "_zh.tex"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    n = 0
    for dirpath, _, files in os.walk(S.stage):
        for fn in files:
            src = os.path.join(dirpath, fn)
            dst = os.path.join(H.BUILD, os.path.relpath(src, S.stage))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.replace(src, dst)
            n += 1
    shutil.rmtree(S.stage, ignore_errors=True)
    print("%s: Spanish figures and texts written to build/ (%d files, %d values, %d TikZ, %.1f s)"
          % (section, n, len(lines) - 2, len(tikz), run.seconds))
    return 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):        # the Windows console is cp1252
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    look = "--look" in argv
    trust = "--trust-english-out" in argv
    check = "--check" in argv
    strings_dir = os.path.join(ES, "strings")
    if "--strings" in argv:
        i = argv.index("--strings") + 1
        if i >= len(argv) or argv[i].startswith("--"):
            raise SystemExit("--strings needs a folder")
        strings_dir = os.path.abspath(argv[i])
    sections = [a for a in argv if H.SECTION_RE.match(a)]
    if not sections:
        print(__doc__)
        return 2
    if len(sections) == 1:
        return run_one(sections[0], strings_dir, look, trust, check)
    opts = (["--look"] if look else []) + (["--trust-english-out"] if trust else [])
    opts += (["--check"] if check else []) + ["--strings", strings_dir]
    worst = 0
    for s in sections:
        r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), s] + opts).returncode
        worst = max(worst, r)
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
