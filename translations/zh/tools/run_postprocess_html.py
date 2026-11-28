"""Run the English HTML post-processor (book/postprocess_html.py) on a Chinese build, with the Chinese
words in its language tables (translations/zh; ZH-P, 2026-11-26).

Usage: python -I tools/run_postprocess_html.py <html dir>

book/postprocess_html.py picks two words by the page language (<html lang="...">): TOCWORD, the name of a
page's own contents list ("Contents: Part I ..."), and SUBWORD, the word a screen reader hears before a
letter subscript ("q sub R"). It has no Chinese entries, and book/ is not ours to edit. This runner reads
the script's text, adds "zh" entries to the two tables in memory (each change must apply once) and runs
it; the file on disk is unchanged. The proposed diff for book/postprocess_html.py is in
checks/pipeline_report.md; once it is in, this runner adds nothing and can be replaced by a plain call.
postprocess_zh.py --lang-only must have set lang="zh-Hans" first: the post-processor reads the language
as [a-z]+, so "zh-Hans" gives "zh".
The Chinese words are ZH-P proposals (from memory, not verified): 目录 (contents), 下标 (subscript).
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book", "postprocess_html.py")
ADD = {'TOCWORD = {"en": "Contents", "de": "Inhalt", "es": "Contenido"': ', "zh": "目录"',
       'SUBWORD = {"en": "sub", "de": "Index", "es": "subíndice"': ', "zh": "下标"'}
src = open(SCRIPT, encoding="utf-8").read()
for head, extra in ADD.items():
    if extra in src:
        continue                      # the English script has the Chinese word already
    if src.count(head + "}") != 1:
        raise SystemExit("run_postprocess_html: the table %r changed in book/postprocess_html.py; "
                         "update tools/run_postprocess_html.py" % head[:12])
    src = src.replace(head + "}", head + extra + "}")
sys.argv = [SCRIPT] + sys.argv[1:]
code = compile(src, SCRIPT, "exec")
exec(code, {"__name__": "__main__", "__file__": SCRIPT})
