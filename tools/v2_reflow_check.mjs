// Helper for tools/v2_reflow_check.py: drives headless Chrome over the DevTools protocol (Node 22,
// built-in WebSocket) and measures each page at a 320 px layout viewport, <details> closed and open.
// Input on stdin: JSON {"pages": [absolute paths], "timeout": seconds, "css": optional extra rules}. Output on stdout: one JSON
// object per line, {"page": ..., "result": {...}} or {"page": ..., "error": "..."}; then {"done": true}.
// Run it through the Python script, which classifies and prints the hits.
import { spawn, execSync } from 'node:child_process';
import { mkdtempSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const job = JSON.parse(readFileSync(0, 'utf8'));
const timeoutMs = (job.timeout || 30) * 1000;
const port = 9300 + Math.floor(Math.random() * 600);  // several audits may run at once
const profile = mkdtempSync(join(tmpdir(), 'reflow-chrome-'));
const chrome = spawn(CHROME,
  ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
   '--allow-file-access-from-files', '--no-first-run', '--no-default-browser-check',
   '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
   '--disable-backgrounding-occluded-windows', 'about:blank'],
  { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
const out = obj => process.stdout.write(JSON.stringify(obj) + '\n');
function cleanup() {
  try { execSync(`taskkill /PID ${chrome.pid} /T /F`, { stdio: 'ignore' }); } catch { try { chrome.kill(); } catch {} }
  for (let i = 0; i < 5; i++) {
    try { rmSync(profile, { recursive: true, force: true }); break; } catch { execSync('ping -n 2 127.0.0.1', { stdio: 'ignore' }); }
  }
}
process.on('SIGINT', () => { cleanup(); process.exit(130); });
process.on('SIGTERM', () => { cleanup(); process.exit(143); });

// In-page measurement. Returns facts; the Python script classifies them.
const MEASURE = String.raw`(() => {
  const vw = window.innerWidth, tol = 1;
  const SEL = [
    ['equation', 'table.ltx_equation, table.ltx_equationgroup, math[display="block"], .ltx_eqn_cell, .ltx_eqn_cell > *'],
    ['table', 'table.ltx_tabular, table.figdata, .table-scroll, figure.ltx_table'],
    ['figure', 'figure.ltx_figure, figure.ltx_figure img, figure.ltx_figure svg, .fig-scroll'],
    ['pre', 'pre'],
  ];
  const kindOf = el => { for (const [k, s] of SEL) if (el.matches(s)) return k; return 'other'; };
  const all = SEL.map(x => x[1]).join(', ');
  const px = v => parseFloat(v) || 0;
  const desc = el => el.tagName.toLowerCase() + (el.classList.length ? '.' + [...el.classList].slice(0, 3).join('.') : '');
  const idOf = el => { for (let a = el; a; a = a.parentElement) if (a.id) return (a === el ? '' : '~') + a.id; return ''; };
  const alt = el => {
    const m = el.closest('math') || el.querySelector('math');
    return m ? (m.getAttribute('alttext') || '').replace(/%\s*\n\s*/g, '').replace(/\s+/g, ' ').slice(0, 80) : '';
  };
  const eqno = el => {
    const t = (el.closest('table.ltx_eqn_table') || el).querySelector('.ltx_tag_equation');
    return t ? t.textContent.trim() : '';
  };
  // containing block: the nearest ancestor that is not inline, contents, or a table part
  const container = el => {
    for (let a = el.parentElement; a; a = a.parentElement) {
      const d = getComputedStyle(a).display;
      if (d.startsWith('inline') || d === 'contents' || d.startsWith('table') || d.includes('math')) continue;
      return a;
    }
    return document.documentElement;
  };
  const contentRight = a => {
    const r = a.getBoundingClientRect(), s = getComputedStyle(a);
    return r.right - px(s.borderRightWidth) - px(s.paddingRight);
  };
  const focusable = a => a.hasAttribute('tabindex') && a.tabIndex >= 0;
  // nearest ancestor (or self) that scrolls or clips sideways and actually overflows
  const scroller = el => {
    for (let a = el; a && a !== document.documentElement && a !== document.body; a = a.parentElement) {
      const ox = getComputedStyle(a).overflowX;
      if (ox !== 'visible' && a.scrollWidth > a.clientWidth + tol)
        return { el: a, mode: ox, focusable: focusable(a), desc: desc(a), id: idOf(a), client: a.clientWidth, scroll: a.scrollWidth };
    }
    return null;
  };
  // a table cell whose content spills out of it and runs into a later, non-empty cell of its row
  // (for example a numerator that runs into the equation number): returns that cell's text
  const cellOverlap = td => {
    const r = td.getBoundingClientRect(), spill = r.left + td.scrollWidth;
    if (td.clientWidth === 0 || td.scrollWidth <= td.clientWidth + tol) return '';
    for (let s = td.nextElementSibling; s; s = s.nextElementSibling)
      if (s.textContent.trim() && s.getBoundingClientRect().left < spill - tol) return s.textContent.trim().slice(0, 20);
    return '';
  };
  const overlapIn = el => {
    for (const td of (el.matches('td, th') ? [el] : el.querySelectorAll('td, th'))) {
      const o = cellOverlap(td); if (o) return o;
    }
    return '';
  };
  const hits = [], hitEls = [];
  for (const el of document.querySelectorAll(all)) {
    if (!el.getClientRects().length) continue;               // not rendered (closed details)
    if (hitEls.some(h => h.contains(el))) continue;          // report the outermost element only
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;
    const c = container(el), cr = contentRight(c);
    const sw = el.scrollWidth, cw = el.clientWidth;
    const inner = cw > 0 && sw > cw + tol;
    const effRight = Math.max(r.right, cw > 0 ? r.left + sw : r.right);
    const pastC = r.right > cr + tol, pastV = effRight > vw + tol;
    if (!inner && !pastC && !pastV) continue;
    hitEls.push(el);
    const sc = scroller(el);
    hits.push({ kind: kindOf(el), desc: desc(el), id: idOf(el), alttext: alt(el), eqno: eqno(el),
      elWidth: Math.round(r.width), elScroll: sw, elClient: cw, right: Math.round(effRight),
      container: desc(c), containerWidth: Math.round(cr - c.getBoundingClientRect().left), containerRight: Math.round(cr),
      inner, pastContainer: pastC, pastViewport: pastV, overlap: sc ? '' : overlapIn(el), overflowX: getComputedStyle(el).overflowX,
      scroller: sc && { mode: sc.mode, focusable: sc.focusable, desc: sc.desc, id: sc.id, client: sc.client, scroll: sc.scroll } });
  }
  // \text{} in math (mtext) squeezed by the table layout: Chrome wraps it, and the lines after the
  // first are hidden, so words go missing ("number of states in" for "... in the upper level").
  // Found by laying the page out once more with mtext unwrapped and comparing widths.
  const texts = [...document.querySelectorAll('math mtext')].filter(t => t.getClientRects().length);
  const before = texts.map(t => t.getBoundingClientRect().width);
  const st = document.createElement('style');
  st.textContent = 'math mtext { white-space: nowrap !important; }';
  document.head.appendChild(st);
  const after = texts.map(t => t.getBoundingClientRect().width);
  st.remove(); document.body.offsetWidth;
  texts.forEach((t, i) => {
    if (after[i] > before[i] + tol) hits.push({ kind: 'mtext', desc: 'mtext', id: idOf(t), alttext: alt(t), eqno: eqno(t),
      text: t.textContent.trim().slice(0, 60), elWidth: Math.round(before[i]), needWidth: Math.round(after[i]), squeezed: true });
  });
  // what widens the page: the outermost elements past the right edge that no scroller contains
  const culprits = [];
  const docW = document.documentElement.scrollWidth;
  if (docW > vw + tol) {
    const past = new Set();
    for (const el of document.body.querySelectorAll('*')) {
      if (!el.getClientRects().length) continue;
      const r = el.getBoundingClientRect();
      if (r.right <= vw + tol || r.width === 0) continue;
      if (scroller(el.parentElement || el)) continue;
      past.add(el);
      if (el.parentElement && past.has(el.parentElement)) continue;
      if (culprits.length < 8) culprits.push({ kind: kindOf(el), desc: desc(el), id: idOf(el), alttext: alt(el),
        right: Math.round(r.right), elWidth: Math.round(r.width) });
    }
  }
  return { innerWidth: vw, clientWidth: document.documentElement.clientWidth, scrollWidth: docW,
           pageOverflow: docW > vw + tol, details: document.querySelectorAll('details').length, hits, culprits };
})()`;

let ws, nextId = 0;
const pending = new Map(), waiters = [];
function send(method, params = {}) {
  return new Promise((resolve, reject) => {
    const i = ++nextId;
    const t = setTimeout(() => { pending.delete(i); reject(new Error(`timeout in ${method}`)); }, timeoutMs);
    pending.set(i, m => { clearTimeout(t); m.error ? reject(new Error(m.error.message)) : resolve(m.result); });
    ws.send(JSON.stringify({ id: i, method, params }));
  });
}
function waitEvent(name) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => reject(new Error(`timeout waiting for ${name}`)), timeoutMs);
    waiters.push({ name, fn: p => { clearTimeout(t); resolve(p); } });
  });
}
async function evaluate(expr) {
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error('page script: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
}
async function setup() {
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 320, height: 640, deviceScaleFactor: 1, mobile: false });
  try { await send('Emulation.setScrollbarsHidden', { hidden: true }); } catch {}  // overlay scrollbars, as on a phone
}

try {
  let ok = false;
  for (let i = 0; i < 60 && !ok; i++) {
    try { await fetch(`http://127.0.0.1:${port}/json/version`); ok = true; } catch { await sleep(250); }
  }
  if (!ok) throw new Error('chrome did not start');
  const target = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' }).then(r => r.json());
  ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.addEventListener('open', r); ws.addEventListener('error', j); });
  ws.addEventListener('message', ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    else if (m.method) for (let k = waiters.length - 1; k >= 0; k--)
      if (waiters[k].name === m.method) { waiters[k].fn(m.params); waiters.splice(k, 1); }
  });
  await setup();
  for (const page of job.pages) {
    try {
      const loaded = waitEvent('Page.loadEventFired');
      await send('Page.navigate', { url: pathToFileURL(page).href });
      await loaded;
      if (job.css) await evaluate(`{ const s = document.createElement('style'); s.textContent = ${JSON.stringify(job.css)};
        document.head.appendChild(s); }`);
      await evaluate('document.fonts.ready.then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))))');
      const closed = await evaluate(MEASURE);
      await evaluate(`document.querySelectorAll('details').forEach(d => d.open = true);
        document.fonts.ready.then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))))`);
      const open = await evaluate(MEASURE);
      out({ page, result: { closed, open } });
    } catch (e) {
      out({ page, error: String(e.message || e) });
      waiters.length = 0;
      try { await send('Page.navigate', { url: 'about:blank' }); await setup(); } catch {}
    }
  }
  out({ done: true });
} catch (e) {
  out({ fatal: String(e.message || e) });
} finally {
  try { ws && ws.close(); } catch {}
  cleanup();
  process.exit(0);
}
