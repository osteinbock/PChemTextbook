"""Run an English compute script unchanged, in this process, with its output redirected.

Shared by translations/zh/compute/run_zh.py (Chinese figures and texts) and
translations/zh/tools/figure_skeleton.py (the list of English strings a section needs in Chinese).
Copied from translations/es/compute/es_harness.py and adapted by ZH-P, 2026-11-26: the Chinese font
(zh_font below) is the one change.

What the redirection does, so that book/ is never written and the script's numbers stay its own:
- registry.ROOT -> translations/zh/build: figures, CSV files, values and *_values.tex go there.
- open(), os.path.exists(), os.path.getmtime(), os.makedirs() are guarded while the script runs:
  * a write under translations/zh/build is allowed; a write under book/ (a script that writes next
    to itself, e.g. ch20_03_he_basis.json) goes to the same relative path under build/; a write
    anywhere else (except matplotlib's cache and the temp folder) stops the run;
  * a read under build/ of a file this run did not write (another section's compute/out file,
    src/*.tex, registry/, the script folder) reads the book's file; so does a path that a script
    builds as ROOT/../../book/... (the sandbox convention), which does not exist from build/.
- matplotlib's Text.set_text passes every string through a callback (translate or collect).
- Figure.savefig records which texts each saved figure holds.
- the working folder is book/ (as in book/build_figures.ps1), sys.argv is [script], stdout is
  captured, rcParams are restored afterwards, and SVG ids and PDF dates are fixed (deterministic).
"""
import builtins
import contextlib
import importlib
import io
import os
import re
import runpy
import sys
import tempfile
import time

ES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # translations/zh
REPO = os.path.dirname(os.path.dirname(ES))
BOOK = os.path.join(REPO, "book")
sys.path.insert(0, ES)
import strings_zh  # noqa: E402
BUILD = os.path.join(ES, strings_zh.BUILD_DIR)     # build/
STRINGS = os.path.join(ES, "strings")

os.environ.setdefault("SOURCE_DATE_EPOCH", "1763769600")   # 2025-11-22: fixed PDF/SVG dates

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.text import Text  # noqa: E402

# ---- Chinese labels (ZH-P, 2026-11-26) ---------------------------------------------------------
# The English scripts set Arial (and Arial mathtext). Matplotlib falls back per glyph through a list of
# families, but not inside mathtext: a label with $...$ draws its plain text with one font. So a text
# with Chinese characters gets ["Arial", "Noto Sans SC"] when it has no mathtext, and "Noto Sans SC"
# (its Latin letters and digits included; the formula parts stay Arial) when it has. Noto Sans SC is
# registered from the pilot's font folder (strings_zh.FONT_DIR; SIL OFL); PDFs embed a subset
# (fonttype 42), SVGs name the family with a fallback stack of system Chinese fonts (svg_font_stack).
# B1 (ZH-B, 2026-11-26; fixed by ZH-F): Matplotlib embeds fonttype 42 as CIDFontType2 with FontFile2,
# the TrueType slot. The CFF-flavored OTFs that LuaLaTeX uses put CFF outlines there; Poppler draws
# them with a warning, MuPDF does not draw them at all. So the figures use static TrueType-outline
# instances of Noto Sans SC (strings_zh.FONTS["sans_ttf"], ["sansbold_ttf"]; BUILD.md, Fonts).
from matplotlib import font_manager as _fm  # noqa: E402
for _f in (strings_zh.FONTS["sans_ttf"], strings_zh.FONTS["sansbold_ttf"]):
    _fm.fontManager.addfont(os.path.join(strings_zh.FONT_DIR, _f))
ZH_FONT = "Noto Sans SC"
_CJK = re.compile("[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef]")
_DOLLAR = re.compile(r"(?<!\\)\$")
# B6: the SVG labels name Noto Sans SC first, then the system Chinese sans fonts (as the HTML CSS,
# postprocess_zh.py SANS_CJK), so that a system without Noto Sans SC shows a sans face, not the
# browser's default serif
SVG_CJK_STACK = "'Noto Sans SC', 'Noto Sans CJK SC', 'Source Han Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"


def svg_font_stack(path):
    """Give every font-family of an SVG that names Noto Sans SC the fallback stack."""
    t = _real_open(path, encoding="utf-8").read()
    t2 = re.sub(r"font-family: ((?:'Arial', )?)'Noto Sans SC'(?=[;\"])", lambda m: "font-family: " + m.group(1) + SVG_CJK_STACK, t)
    if t2 != t:
        with _real_open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(t2)


def zh_font(t):
    s = t.get_text()
    if s and _CJK.search(s):
        if _DOLLAR.search(s):
            t.set_fontfamily(ZH_FONT)
        else:
            fam = [f for f in matplotlib.rcParams["font.sans-serif"] if f != ZH_FONT]
            t.set_fontfamily(fam[:1] + [ZH_FONT])


SECTION_RE = re.compile(r"^ch\d\d_\d\d$")


def script_path(section):
    if not SECTION_RE.match(section):
        raise SystemExit("not a section name (chNN_SS): %r" % section)
    p = os.path.join(BOOK, "compute", section[:4], section + ".py")
    if not os.path.exists(p):
        raise SystemExit("no English compute script %s" % p)
    return p


def _nc(p):
    return os.path.normcase(os.path.normpath(os.path.abspath(p)))


def _under(p, root):
    p, root = _nc(p), _nc(root)
    return p == root or p.startswith(root + os.sep)


class Guard:
    """The file-system redirection while an English script runs."""

    def __init__(self, root):
        self.root = root
        self.written = {}        # normcase path -> real path written in this run
        self.redirected = {}     # normcase book path -> build path
        self.trust_out = False
        # writes: the root (staging folder); previews in build/look; temp and matplotlib's cache
        self.allowed = [root, BUILD, os.path.join(BUILD, "look"), tempfile.gettempdir(),
                        matplotlib.get_cachedir()]

    def write_path(self, path):
        p = os.path.normpath(os.path.abspath(path))
        if _under(p, self.root):
            q = p
        elif _under(p, BOOK):
            q = os.path.join(self.root, os.path.relpath(p, BOOK))
            self.redirected[_nc(p)] = q
            _real_makedirs(os.path.dirname(q), exist_ok=True)
        elif any(_under(p, a) for a in self.allowed[2:]):
            return p
        else:
            raise PermissionError("zh_harness: the English script tried to write outside "
                                  "translations/zh/build: %s" % p)
        self.written[_nc(q)] = q
        return q

    def read_path(self, path):
        p = os.path.normpath(os.path.abspath(path))
        n = _nc(p)
        if n in self.redirected:
            return self.redirected[n]
        if n in self.written:
            return p
        if _under(p, self.root):
            q = os.path.join(BOOK, os.path.relpath(p, self.root))
            if _real_exists(q) or not _real_exists(p):
                return q
            return p
        if not _real_exists(p):
            parts = re.split(r"[\\/]", p)
            if "book" in parts:
                i = len(parts) - 1 - parts[::-1].index("book")
                q = os.path.join(BOOK, *parts[i + 1:])
                if _real_exists(q):
                    return q
        return p


_real_open = builtins.open
_real_exists = os.path.exists
_real_getmtime = os.path.getmtime
_real_makedirs = os.makedirs


@contextlib.contextmanager
def guarded(guard):
    def g_open(file, mode="r", *a, **k):
        if isinstance(file, int):
            return _real_open(file, mode, *a, **k)
        if any(c in mode for c in "wax+"):
            file = guard.write_path(file)
        else:
            file = guard.read_path(file)
        return _real_open(file, mode, *a, **k)

    def g_exists(p):
        try:
            return _real_exists(guard.read_path(p))
        except TypeError:
            return _real_exists(p)

    def g_getmtime(p):
        q = guard.read_path(p)
        t = _real_getmtime(q)
        if guard.trust_out and _under(q, os.path.join(BOOK, "compute", "out")):
            t = max(t, time.time())     # --trust-english-out: the book's values count as fresh
        return t

    def g_makedirs(p, *a, **k):
        p = os.path.normpath(os.path.abspath(p))
        if _under(p, BOOK):
            p = os.path.join(guard.root, os.path.relpath(p, BOOK))
        elif not any(_under(p, x) for x in guard.allowed):
            raise PermissionError("zh_harness: makedirs outside translations/zh/build: %s" % p)
        return _real_makedirs(p, *a, **k)

    saved = builtins.open, io.open, os.path.exists, os.path.getmtime, os.makedirs
    builtins.open = io.open = g_open
    os.path.exists, os.path.getmtime, os.makedirs = g_exists, g_getmtime, g_makedirs
    try:
        yield
    finally:
        builtins.open, io.open, os.path.exists, os.path.getmtime, os.makedirs = saved


class Run:
    """The result of one English run."""

    def __init__(self, section):
        self.section = section
        self.script = script_path(section)
        self.values = None       # list of (key, English text)
        self.texts = []          # every string matplotlib received, in order (raw, before callback)
        self.figures = []        # (file name, [raw strings of the texts in that figure])
        self.written = []        # files written (real paths under build/)
        self.stdout = ""
        self.seconds = 0.0


def run_english(section, on_text=None, root=BUILD, on_save=None, trust_out=False):
    """Run the section's English script with registry.ROOT = root (default build/).
    on_text(raw, text) -> the string to show instead (None: keep); on_save(figure, file name)
    is called after each savefig."""
    run = Run(section)
    guard = Guard(root)
    guard.trust_out = trust_out
    sys.path.insert(0, os.path.join(BOOK, "compute"))
    import registry
    registry = importlib.reload(registry)        # fresh DATA, in case a script mutates it
    registry.ROOT = root
    for d in (("figures", "src"), ("compute", "out")):     # the folders book/ has
        _real_makedirs(os.path.join(root, *d), exist_ok=True)
    captured = []
    orig_init, orig_write = registry.Values.__init__, registry.Values.write

    def v_init(self, name):
        orig_init(self, name)
        captured.append(self)
    registry.Values.__init__ = v_init

    raw_of = {}                                  # id(Text) -> raw English string

    orig_set_text = Text.set_text

    def set_text(self, s):
        orig_set_text(self, s)
        raw = self._text
        run.texts.append(raw)
        raw_of[id(self)] = raw
        if on_text is not None:
            out = on_text(raw, self)
            if out is not None:
                self._text = out

    orig_draw = Text.draw
    saving = []          # base names of the figure files being saved (innermost last)

    def apply_props(self):
        props = getattr(self, "_de_props", None)
        if props and not getattr(self, "_de_done", False):
            props = dict(props)
            only = props.pop("only", None)       # move only in these figures (file base names)
            if only is not None:
                if not saving or saving[-1] is None:
                    return                               # a draw outside a save: wait for it
                if saving[-1] not in ([only] if isinstance(only, str) else list(only)):
                    self._de_done = True                  # another figure: keep the English place
                    return
            dx, dy = props.pop("dx", 0.0), props.pop("dy", 0.0)
            if "x" in props:
                self.set_x(props.pop("x"))
            if "y" in props:
                self.set_y(props.pop("y"))
            if dx or dy:
                x, y = self.get_position()
                self.set_position((x + dx, y + dy))
            if props:
                self.set(**props)
            self._de_done = True

    def draw(self, renderer):
        apply_props(self)
        return orig_draw(self, renderer)

    orig_savefig = Figure.savefig

    def savefig(self, fname, *a, **k):
        named = isinstance(fname, (str, os.PathLike))
        saving.append(os.path.splitext(os.path.basename(os.fspath(fname)))[0] if named else None)
        try:
            for t in self.findobj(Text):     # before any layout of the save (legends measure first)
                apply_props(t)
                zh_font(t)
            r = orig_savefig(self, fname, *a, **k)
        finally:
            saving.pop()
        if named:
            q = guard.read_path(os.fspath(fname))
            if q.lower().endswith(".svg") and _real_exists(q):
                svg_font_stack(q)
        if on_save is not None:
            on_save(self, fname)
        if isinstance(fname, (str, os.PathLike)):
            texts = [raw_of.get(id(t), t.get_text()) for t in self.findobj(Text)]
            run.figures.append((os.path.basename(os.fspath(fname)), [t for t in texts if t]))
        return r

    Text.set_text, Text.draw, Figure.savefig = set_text, draw, savefig
    argv, cwd = sys.argv, os.getcwd()
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", errors="replace")  # has reconfigure()
    t0 = time.time()
    mods = set(sys.modules)
    try:
        sys.argv = [run.script]
        os.chdir(BOOK)
        with matplotlib.rc_context(), guarded(guard), contextlib.redirect_stdout(out):
            matplotlib.rcParams["svg.hashsalt"] = "opchem-zh-" + section
            plt.close("all")
            runpy.run_path(run.script, run_name="__main__")
            plt.close("all")
    finally:
        os.chdir(cwd)
        sys.argv = argv
        Text.set_text, Text.draw, Figure.savefig = orig_set_text, orig_draw, orig_savefig
        registry.Values.__init__, registry.Values.write = orig_init, orig_write
        for m in set(sys.modules) - mods:          # helper modules a script imported from book/
            f = getattr(sys.modules[m], "__file__", "") or ""
            if f and _under(f, BOOK):
                del sys.modules[m]
        out.flush()
        run.stdout = out.buffer.getvalue().decode("utf-8", "replace")
        run.seconds = time.time() - t0
        run.written = sorted(guard.written.values())
    mine = [v for v in captured if v.name == section]
    if len(mine) != 1:
        raise SystemExit("%s: expected one Values(%r), found %d" % (section, section, len(mine)))
    run.values = list(mine[0].items)
    return run


def english_out_differs(section, root=BUILD):
    """None if this run's English values equal book/compute/out/<section>.tex, else a message."""
    mine = os.path.join(root, "compute", "out", section + ".tex")
    book = os.path.join(BOOK, "compute", "out", section + ".tex")
    if not _real_exists(book):
        return "book/compute/out/%s.tex does not exist" % section
    a = _real_open(mine, encoding="utf-8").read().splitlines()
    b = _real_open(book, encoding="utf-8").read().splitlines()
    if a == b:
        return None
    diff = [(x, y) for x, y in zip(a, b) if x != y][:3]
    return ("the English script's values differ from book/compute/out/%s.tex (%d vs %d lines); "
            "first differences (this run | book): %r" % (section, len(a), len(b), diff))


# ---- which TikZ sources and figures a section uses --------------------------------------------
FIGIMAGE = re.compile(r"\\(?:figimage|figimagewide|includegraphics)(?:\[[^\]]*\])?\{([^}]+)\}")


def section_figures(section):
    """Figure names \\figimage'd in book/src/<section>*.tex, in order."""
    names = []
    src = os.path.join(BOOK, "src")
    for f in sorted(os.listdir(src)):
        if f.startswith(section) and f.endswith(".tex"):
            for n in FIGIMAGE.findall(_real_open(os.path.join(src, f), encoding="utf-8").read()):
                if n not in names:
                    names.append(n)
    return names


def section_tikz(section):
    """TikZ sources of the section: book/figures/src/<section>_*.tex (not _svg, not _values)."""
    d = os.path.join(BOOK, "figures", "src")
    return sorted(f[:-4] for f in os.listdir(d)
                  if f.startswith(section + "_") and f.endswith(".tex")
                  and not f.endswith("_svg.tex") and not f.endswith("_values.tex"))


# ---- TikZ labels --------------------------------------------------------------------------------
def _group(t, i, open_, close):
    """End index (exclusive) of the balanced group starting at t[i] == open_, or -1."""
    depth = 0
    j = i
    while j < len(t):
        c = t[j]
        if c == "\\":
            j += 2
            continue
        if c == open_:
            depth += 1
        elif c == close:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return -1


def tikz_labels(src, lists=True):
    """The label texts of a TikZ source: sorted (start, end) spans of brace groups (braces
    included) that are node texts, label={...} / pin={...} values, and (lists=True) \\foreach
    lists, which hold labels only if they hold words. Comments are skipped."""
    return _labels(src, lists)


def _labels(src, lists):
    t = re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m.group(0)), src)   # same offsets
    spans = set()
    for m in re.finditer(r"\bnode\b", t):
        j = m.end()
        while 0 <= j < len(t):
            if t[j].isspace():
                j += 1
            elif t[j] == "[":
                j = _group(t, j, "[", "]")
            elif t[j] == "(":
                j = _group(t, j, "(", ")")
            elif t.startswith("at", j) and not t[j + 2:j + 3].isalpha():
                j += 2
            else:
                break
        if 0 <= j < len(t) and t[j] == "{":
            e = _group(t, j, "{", "}")
            if e > 0:
                spans.add((j, e))
    pats = [r"\b(?:label|pin)\s*=\s*\{"] + ([r"\\foreach[^{;]*?\bin\s*\{"] if lists else [])
    for pat in pats:
        for m in re.finditer(pat, t):
            e = _group(t, m.end() - 1, "{", "}")
            if e > 0:
                spans.add((m.end() - 1, e))
    return sorted(s for s in spans
                  if not any(o != s and o[0] <= s[0] and s[1] <= o[1] for o in spans))


VALUE_DEF = re.compile(r"\\def\\([A-Za-z]+)\{([^{}]*)\}")
DECIMAL = re.compile(r"^[\-+]?\d+\.\d+$")


def values_macros(path):
    """{name: value} of a *_values.tex file written by a compute script."""
    if not _real_exists(path):
        return {}
    return dict(VALUE_DEF.findall(_real_open(path, encoding="utf-8").read()))


