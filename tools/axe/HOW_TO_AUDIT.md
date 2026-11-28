# Accessibility audit of the HTML edition (axe-core 4.14)

1. Copy `tools/axe/axe.min.js` into the built `html/` folder (remove it again afterward).
2. Serve the project over HTTP: the `static` server in `.claude/launch.json` of the project
   folder (`Documents\OpenPChemTextbook2026`, port 8770) serves the project folder, so the book
   is at `http://localhost:8770/book/html/index.html`, a writer's sandbox at
   `http://localhost:8770/sandboxes/sNS/html/index.html` (for example `s11` for Section 1.1), and
   the build test at `http://localhost:8770/design_samples/book_test/html/index.html` (moved from
   `<earlier-project-folder>`, port 8765, on 2026-11-11; `book/` added for the sprint the same day).
3. In the browser pane, open any page of that folder and run this in the page:

```js
const base = location.href.replace(/[^/]*$/, '').replace(/\?.*$/, '');
const pages = [/* every .html file name in html/ */];
const axeSrc = await fetch(base + 'axe.min.js', {cache: 'no-store'}).then(r => r.text());
let runs = 0; const viol = [], overflow = [];
for (const width of [320, 1000]) for (const open of [false, true]) for (const p of pages) {
  const ifr = document.createElement('iframe'); ifr.style.width = width + 'px'; ifr.style.height = '700px';
  document.body.appendChild(ifr);
  await new Promise(r => { ifr.onload = r; ifr.src = base + p + '?v=' + Date.now(); });
  await new Promise(r => setTimeout(r, 120));
  const w = ifr.contentWindow, d = ifr.contentDocument;
  if (open) d.querySelectorAll('details').forEach(x => x.open = true);
  const s = d.createElement('script'); s.textContent = axeSrc; d.head.appendChild(s);
  const r = await w.axe.run(d, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}});
  runs++; r.violations.forEach(v => viol.push(p + '@' + width + ': ' + v.id));
  if (width === 320 && d.documentElement.scrollWidth > w.innerWidth + 1) overflow.push(p);
  ifr.remove();
}
JSON.stringify({runs, viol, overflow})
```

Pass: no violations and no page wider than 320 px at phone width.

**Many pages (the book, 2026-11-11 on).** The browser pane's javascript tool stops waiting after
45 s, which is too short for a whole chapter. Use `tools/axe/audit_all.js` instead of the script
above: it finds the pages itself by following links from `index.html` (set `FILTER`, for example `/^Ch1\./`,
to audit some pages only), runs in the background and returns `'started'`; read
`window.__axeRuns` for progress and `window.__axeResult` for the result (null while running).
When several agents audit at once, each opens its own tab (tabs_create) and uses its tabId.
