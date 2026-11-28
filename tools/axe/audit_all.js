// axe-core audit of every HTML page in the folder of the current page (or the pages matching
// FILTER), at 320 px and 1000 px, details closed and open, plus a 320 px reflow check.
// Paste into the browser pane's javascript tool with a page of the html/ folder open, after
// copying tools/axe/axe.min.js into that folder (see HOW_TO_AUDIT.md). Set FILTER to a regular
// expression such as /^Ch1\./ to audit some pages only. The javascript tool stops waiting after
// 45 s, so the audit runs in the background: this call returns 'started'; read the result later
// with the expression window.__axeResult (null while running; progress in window.__axeRuns).
window.__axeResult = null; window.__axeRuns = 0;
(async () => {
const FILTER = /\.html$/;
const base = location.href.replace(/[?#].*$/, '').replace(/[^/]*$/, '');
// The folder listing is not available (the server answers a folder with its index.html), so
// the pages are found by following links from index.html within the folder.
const pages = [], queue = ['index.html'];
while (queue.length) {
  const p = queue.shift(); if (pages.includes(p)) continue; pages.push(p);
  const h = await fetch(base + p, {cache: 'no-store'}).then(r => r.ok ? r.text() : '');
  for (const m of h.matchAll(/href="([^"?#/:]+\.html)/g)) if (!pages.includes(m[1])) queue.push(m[1]);
}
pages.splice(0, pages.length, ...pages.filter(p => FILTER.test(p)));
const axeSrc = await fetch(base + 'axe.min.js', {cache: 'no-store'}).then(r => r.text());
let runs = 0; const viol = [], overflow = new Set();
for (const width of [320, 1000]) for (const open of [false, true]) for (const p of pages) {
  const ifr = document.createElement('iframe'); ifr.style.width = width + 'px'; ifr.style.height = '700px';
  document.body.appendChild(ifr);
  await new Promise(r => { ifr.onload = r; ifr.src = base + p + '?v=' + Date.now(); });
  await new Promise(r => setTimeout(r, 120));
  const w = ifr.contentWindow, d = ifr.contentDocument;
  if (open) d.querySelectorAll('details').forEach(x => x.open = true);
  const s = d.createElement('script'); s.textContent = axeSrc; d.head.appendChild(s);
  const r = await w.axe.run(d, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}});
  runs++; window.__axeRuns = runs; r.violations.forEach(v => viol.push(p + '@' + width + (open ? '/open' : '') + ': ' + v.id + ' (' + v.nodes.length + ')'));
  if (width === 320 && d.documentElement.scrollWidth > w.innerWidth + 1) overflow.add(p);
  ifr.remove();
}
window.__axeResult = JSON.stringify({pages: pages.length, runs, viol, overflow: [...overflow]});
})();
'started'
