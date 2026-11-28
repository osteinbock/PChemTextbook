#!/usr/bin/env python
"""Extract the GPT and OS reviews of v1 into per-chapter item files.
Run: python -I extract.py   (mechanical; no judgment; reads inputs read-only)
"""
import re, csv, os, sys, collections
sys.stdout.reconfigure(encoding="utf-8")

GPT = r'<paper-folder>/GPT_Review_of_v1_for_Claude.md'
OS = r'<paper-folder>/HumanReview_112126.txt'
OUT = os.path.dirname(os.path.abspath(__file__))

CHAPS = ['ch%02d' % i for i in range(28)]
ALLKEYS = CHAPS + ['fm', 'bm', 'book']

# ---------------------------------------------------------------- locator parsing


def ck(n):
    n = int(n)
    return 'ch%02d' % n if 0 <= n <= 27 else None


# (regex, group for chapter, group for section-in-chapter or None)
PATS = [
    (r'\b(?:eq|sec|prc|chl|fig|tab|tbl|ex|der|app)-ch(\d\d)-', 1, None),
    (r'\bch(\d\d)_(\d\d)(?:_practice|_solutions|\.tex)?', 1, 2),
    (r'\bch(\d\d)_opener', 1, None),
    (r'\bch(\d\d)\.tex', 1, None),
    (r'\bCh(\d{1,2})\.S(\d)\b', 1, 2),
    (r'\b[PC](\d{1,2})\.(\d+)', 1, None),
    (r'\b(?:Figs?|Figures?|Tables?|Eqs?|Equations?|Examples?|Ex|Sections?|Secs?)\.?\s+(\d{1,2})\.(\d+)', 1, None),
    (r'\bSections?\s+(\d{1,2})\.(\d+)', 1, 2),
    (r'\u00a7\u00a7?\s*(\d{1,2})\.(\d+)', 1, 2),
    (r'\bChapters?\s+(\d{1,2})\b', 1, None),
    (r'\bChapter-(\d{1,2})\b', 1, None),
]
SPECIAL = [
    (r'\bdata\.tex\b', 'bm'), (r'\bcredits\.tex\b', 'bm'), (r'\bsolutions\.tex\b', 'bm'),
    (r'\bframematter|frontmatter_\w+|\bfront matter\b|\bPreface\b|\bTitle page\b|\bCopyright page\b', 'fm'),
    (r'\bPhysical constants page\b|\bconstants page\b', 'fm'),
]


def scan(s, specials=True):
    """Return list of (pos, key, sec) found in string s."""
    found = []
    for rx, g, gs in PATS:
        for m in re.finditer(rx, s):
            k = ck(m.group(g))
            if k is None:
                continue
            sec = None
            if gs:
                sec = '%d.%d' % (int(m.group(1)), int(m.group(gs)))
            elif rx.startswith(r'\b[PC]') or 'Figs?' in rx:
                sec = None
            found.append((m.start(), k, sec))
    if specials:
        for rx, k in SPECIAL:
            for m in re.finditer(rx, s, re.I if k == 'fm' else 0):
                found.append((m.start(), k, None))
    found.sort(key=lambda x: x[0])
    return found


def sectionfield(v):
    """Parse the **Section** field of a GPT item: ordered list of (key, sec)."""
    out = []
    v = v.replace('\u00a7', ' ')
    for m in re.finditer(r'(\d{1,2})\.(\d+)', v):
        k = ck(m.group(1))
        if k:
            out.append((m.start(), k, '%d.%d' % (int(m.group(1)), int(m.group(2)))))
    for m in re.finditer(r'\bChapter\s+(\d{1,2})\b|\b(\d{1,2}) opening', v):
        n = m.group(1) or m.group(2)
        k = ck(n)
        if k:
            out.append((m.start(), k, None))
    for rx, k in [(r'Front matter|Contents|Preface|Title|Copyright|constants', 'fm'),
                  (r'Data|Solutions|Image [Cc]redits|Answers|Index', 'bm')]:
        for m in re.finditer(rx, v):
            out.append((m.start(), k, None))
    out.sort(key=lambda x: x[0])
    return out


def dedupe(seq):
    seen = []
    for x in seq:
        if x not in seen:
            seen.append(x)
    return seen


# ---------------------------------------------------------------- parse GPT
raw = open(GPT, encoding='utf-8').read().replace('\r\n', '\n')
split = raw.index('## Complete findings')
general = raw[:split]
findings = raw[split:]

items = []  # dicts
sev = None
lines = findings.split('\n')
cur = None


def flush():
    global cur
    if cur:
        cur['body'] = '\n'.join(cur['lines']).strip('\n').rstrip()
        del cur['lines']
        items.append(cur)
    cur = None


for ln in lines:
    m = re.match(r'^### (Errors|Should-fix|Suggestions)\s*$', ln)
    if m:
        flush()
        sev = {'Errors': 'error', 'Should-fix': 'should-fix', 'Suggestions': 'suggestion'}[m.group(1)]
        continue
    m = re.match(r'^#### (PC-\d+) \u2014 (.*)$', ln)
    if m:
        flush()
        cur = {'id': m.group(1), 'source': 'GPT', 'sev': sev, 'locator': m.group(2).strip(), 'lines': []}
        continue
    if re.match(r'^#{1,3} ', ln):
        print('WARNING: unexpected heading inside findings:', ln[:80])
    if re.match(r'^<a id="pc-\d+"></a>\s*$', ln):
        # anchor precedes next heading; belongs to no item
        continue
    if cur is not None:
        cur['lines'].append(ln)
flush()

# ---- counts
cnt = collections.Counter(i['sev'] for i in items)
ids = [i['id'] for i in items]
print('GPT items', len(items), 'unique', len(set(ids)), dict(cnt))
declared = re.findall(r'\*\*(\d+) findings\*\*', findings)
print('declared per severity:', declared)

# ---------------------------------------------------------------- classify GPT
page_map = []  # (printed page, chapter) from confidently assigned items


def classify_gpt(it):
    body = it['body']
    m = re.search(r'^\*\*Section\*\*\s*(.*?)\s*$', body, re.M)
    secval = m.group(1) if m else ''
    A = sectionfield(secval)
    B = scan(it['locator'])
    uncertain = False
    cands = []  # ordered (key, sec)
    if A:
        cands = [(k, s) for _, k, s in A] + [(k, s) for _, k, s in B]
    elif B:
        cands = [(k, s) for _, k, s in B]
    else:
        C = scan(body)
        if C:
            cands = [(C[0][1], C[0][2])]
            uncertain = True
        else:
            return 'book', '', [], True, secval
    keys = dedupe([k for k, _ in cands])
    # drop fm/bm tokens when numeric chapters present, unless primary token is bm/fm from Section field
    numeric = [k for k in keys if k in CHAPS]
    if A and A[0][1] in ('fm', 'bm') and not re.search(r'\d', secval.split(' and ')[0]):
        primary = A[0][1]
        others = [k for k in keys if k != primary]
    elif numeric:
        primary = numeric[0]
        others = [k for k in numeric if k != primary]
    else:
        primary = keys[0]
        others = keys[1:]
    if len(others) + 1 > 3:
        # several chapters: book
        return 'book', '', dedupe([primary] + others), uncertain, secval
    sec = ''
    for k, s in cands:
        if k == primary and s:
            sec = s
            break
    return primary, sec, others, uncertain, secval


for it in items:
    it['chapter'], it['section'], it['also'], it['uncertain'], it['secval'] = classify_gpt(it)
    it['text'] = it['body']

# ---------------------------------------------------------------- printed-page map (for OS pages)
# The OS comments cite printed page numbers (checked: p. 244 = Eq. 13.1, p. 17 = start of Ch. 1).
# Printed page = PDF page - 12 in the frozen v1 PDF (e.g. PDF p. 197 = printed 185).
# Chapter start pages are taken as the smallest printed page found among confidently assigned GPT items.
starts = {}
last_printed = 0
for it in items:
    if it['chapter'] in CHAPS and not it['uncertain'] and not it['also'] and \
            'solutions' not in it['locator'] and 'data.tex' not in it['locator'] and 'practice' not in it['locator']:
        for m in re.finditer(r'PDF p\.?\s*(\d+)', it['locator']):
            pg = int(m.group(1)) - 12
            if pg < 560 - 12 and pg > 0:
                starts[it['chapter']] = min(starts.get(it['chapter'], 10 ** 6), pg)
                if it['chapter'] == 'ch27':
                    last_printed = max(last_printed, pg)
starts['ch00'] = 1
START_LIST = sorted((v, k) for k, v in starts.items())


def page_chapter(pg):
    if pg > last_printed:
        return 'bm'
    c = None
    for v, k in START_LIST:
        if v <= pg:
            c = k
    return c


# ---------------------------------------------------------------- parse OS
ost = open(OS, encoding='utf-8').read().replace('\r\n', '\n')
parts = re.split(r'^(?=\[\d{3}\] )', ost, flags=re.M)
os_items = []
for p in parts:
    m = re.match(r'\[(\d{3})\] ', p)
    if not m:
        continue
    os_items.append({'id': 'OS [%s]' % m.group(1), 'num': int(m.group(1)), 'text': p.strip()})
print('OS items', len(os_items))

PART_RANGES = [('mixtures chapter', 'ch07'), ('statistical mechanics', 'ch25'), ('transition state', 'ch12'), ('belousov', 'ch11'),
               ('thermodynamics', 'ch06'), ('quantum mechanics', 'ch13'), ('spectroscopy', 'ch21'),
               ('electrochemistry', 'ch09'), ('kinetics', 'ch10')]
PAGE_RX = re.compile(r'^(?:pp?\.?|pages?)\s*[:.]?\s*(\d+)|\baround p\.\s*(\d+)', re.I)

prev_chapter = None
for it in os_items:
    t = it['text']
    first = t.split('\n', 1)[0]
    mloc = re.match(r'\[\d{3}\] (.*?): ', first)
    loc = mloc.group(1) if mloc else first[6:90]
    it['locator'] = loc
    it['source'] = 'OS'
    it['sev'] = 'OS'
    ll = loc.lower()
    B = scan(loc)
    keys = dedupe([k for _, k, _ in B])
    sec = ''
    for _, k, s in B:
        if s:
            sec = s
            break
    unc = False
    also = []
    ch = None
    if re.search(r'throughout|elsewhere|book level', ll):
        ch = 'book'
        also = [k for k in keys if k in CHAPS]
        if re.search(r'preface|front matter', ll):
            ch = 'fm'
    elif keys:
        num = [k for k in keys if k in CHAPS]
        if num:
            ch = num[0]
            also = num[1:]
        else:
            ch = keys[0]
    elif re.match(r'table [A-Z]\.\d', ll, re.I) or re.match(r'table [A-Z]\.\d', loc):
        ch = 'bm'
    else:
        unc = True
        # 1. chapter/section references in the first 250 characters of the text
        S = scan(t[7:260], specials=False)
        bare = [(m.start(), ck(m.group(1)), '%d.%d' % (int(m.group(1)), int(m.group(2))))
                for m in re.finditer(r'\b(\d{1,2})\.([1-9])\b', t[7:260]) if ck(m.group(1))]
        S = sorted(S + bare, key=lambda x: x[0])
        mp = PAGE_RX.search(loc)
        if re.search(r'per chapter|licensed/copyrighted textbooks', t[7:300]):
            ch = 'book'
        elif mp:
            pg = int(mp.group(1) or mp.group(2))
            ch = page_chapter(pg)
        elif S:
            ch = S[0][1]
            sec = S[0][2] or ''
        else:
            for name, c in PART_RANGES:
                if name in ll or name in t[7:200].lower():
                    ch = c
                    break
        if ch is None:
            ch = prev_chapter or 'book'   # comment without locator: inherits the previous comment's chapter
    it['chapter'] = ch
    it['section'] = sec
    it['also'] = [a for a in also if a != ch]
    it['uncertain'] = unc
    it['secval'] = ''
    it['body'] = t
    prev_chapter = ch if ch != 'book' else prev_chapter

# ---------------------------------------------------------------- output
byfile = {k: [] for k in ALLKEYS}
for it in os_items + sorted(items, key=lambda i: int(i['id'][3:])):
    byfile[it['chapter']].append(it)

SEVORD = {'OS': 0, 'error': 1, 'should-fix': 2, 'suggestion': 3}


def heading(it):
    sec = it['section'] or 'n/a'
    if it['source'] == 'OS':
        return '### %s \u2014 %s' % (it['id'], sec)
    return '### %s (%s) \u2014 %s' % (it['id'], it['sev'], sec)


def full(it):
    out = [heading(it), '']
    out.append('Locator: ' + it['locator'] + (' (assignment uncertain)' if it['uncertain'] else ''))
    if it['also']:
        out.append('Also: ' + ', '.join(it['also']))
    out.append('')
    out.append(it['body'])
    out.append('')
    return '\n'.join(out)


# cross references
xref = collections.defaultdict(list)
for it in os_items + items:
    for a in it['also']:
        if a != it['chapter']:
            xref[a].append(it)

TITLES = {'fm': 'Front matter', 'bm': 'Back matter (answers, solutions, data, credits, index)',
          'book': 'Whole book or several chapters'}
stats = {}
for k in ALLKEYS:
    L = byfile[k]
    title = TITLES.get(k, 'Chapter %d' % int(k[2:]) if k.startswith('ch') else k)
    parts_out = ['# Reviews of v1: %s\n' % title,
                 'Items assigned here: %d (OS comments first, then GPT in ID order). '
                 'Reviewer wording is verbatim.\n' % len(L)]
    L_sorted = [i for i in L if i['source'] == 'OS'] + sorted([i for i in L if i['source'] == 'GPT'],
                                                              key=lambda i: int(i['id'][3:]))
    chars = 0
    for it in L_sorted:
        parts_out.append(full(it))
        chars += len(it['body'])
    xr = xref.get(k, [])
    if xr:
        parts_out.append('\n## Cross-references (full text in the primary chapter file)\n')
        for it in sorted(xr, key=lambda i: (i['source'] != 'OS', i['id'])):
            sv = '' if it['source'] == 'OS' else ' (%s)' % it['sev']
            parts_out.append('- %s%s: see %s' % (it['id'], sv, it['chapter']))
    with open(os.path.join(OUT, k + '.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(parts_out) + '\n')
    stats[k] = dict(os=sum(1 for i in L if i['source'] == 'OS'),
                    error=sum(1 for i in L if i['sev'] == 'error'),
                    fix=sum(1 for i in L if i['sev'] == 'should-fix'),
                    sug=sum(1 for i in L if i['sev'] == 'suggestion'),
                    total=len(L), chars=chars, xref=len(xr))

with open(os.path.join(OUT, 'gpt_general.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(general.rstrip() + '\n')

with open(os.path.join(OUT, 'index.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'source', 'severity', 'chapter', 'section', 'locator', 'title', 'uncertain', 'also_chapters', 'chars'])
    for it in os_items + sorted(items, key=lambda i: int(i['id'][3:])):
        if it['source'] == 'OS':
            title = re.sub(r'\s+', ' ', it['text'])[:100]
        else:
            title = it['locator'][:100]
        w.writerow([it['id'], it['source'], it['sev'], it['chapter'], it['section'], it['locator'][:80],
                    title, 'y' if it['uncertain'] else 'n', ';'.join(it['also']), len(it['body'])])

unc = sum(1 for i in os_items + items if i['uncertain'])
with open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Reviews of version 1, split by chapter\n\n')
    f.write('Made mechanically by `extract.py` (run with `python -I extract.py`) from two inputs: '
            'the GPT review of v1 (`GPT_Review_of_v1_for_Claude.md`) and the editor-in-chief\'s comments '
            '(`HumanReview_112126.txt`). Nothing was judged, shortened or edited; item text is verbatim.\n\n')
    f.write('Files: `chNN.md`, `fm.md`, `bm.md`, `book.md` (items for one chapter or area; OS comments first, then GPT '
            'items in ID order; items that also touch other chapters appear in full only in the first chapter\'s file '
            'and as a one-line cross-reference in the others); `gpt_general.md` (everything in the GPT file before '
            '"Complete findings"); `index.csv` (one row per item).\n\n')
    f.write('Counts: GPT %d unique findings (%d error, %d should-fix, %d suggestion); OS %d comments; assignments '
            'marked uncertain: %d.\n\n' % (len(items), cnt['error'], cnt['should-fix'], cnt['suggestion'], len(os_items), unc))
    f.write('Chapter assignment: the GPT **Section** field first, then label anchors, file paths and textual locators in '
            'the item heading, then the item body (uncertain). More than three chapters named: `book`. OS comments that '
            'give only a page or a part name were assigned from printed page numbers seen in the GPT items or from the '
            'part name, and are marked uncertain.\n\n')
    f.write('| File | OS | GPT error | GPT should-fix | GPT suggestion | Total items | Characters (full text) | Cross-refs |\n')
    f.write('| --- | --- | --- | --- | --- | --- | --- | --- |\n')
    tot = collections.Counter()
    for k in ALLKEYS:
        s = stats[k]
        f.write('| %s | %d | %d | %d | %d | %d | %d | %d |\n' % (k, s['os'], s['error'], s['fix'], s['sug'], s['total'], s['chars'], s['xref']))
        for kk in ('os', 'error', 'fix', 'sug', 'total', 'chars'):
            tot[kk] += s[kk]
    f.write('| all | %d | %d | %d | %d | %d | %d | |\n' % (tot['os'], tot['error'], tot['fix'], tot['sug'], tot['total'], tot['chars']))

print('uncertain', unc)
print(', '.join('%s %d' % (k, stats[k]['total']) for k in ALLKEYS))
