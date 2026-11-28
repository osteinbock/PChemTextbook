// R33 in HTML (B5 of the pilot's build check; ZH-F, 2026-11-26): no line may start with 。，、；：？！）》”
// right after an inline formula, and none may end with （《“ right before one. Headless Chrome over the
// DevTools protocol (as tools/axe/headless_axe.mjs, read only), each page at 320 and 1000 px.
// Usage: node translations/zh/tools/html_linestart_zh.mjs <url of a page folder on port 8770> <page> [<page> ...]
// Prints one line per bad place and "HTML line check: N places, M bad"; exit 1 if any is bad.
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [base, ...pages] = process.argv.slice(2);
const port = 9300 + Math.floor(Math.random() * 600);
const profile = mkdtempSync(join(tmpdir(), 'zhls-chrome-'));
const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, 'about:blank'],
  { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ok = false;
for (let i = 0; i < 60 && !ok; i++) {
  try { await fetch(`http://127.0.0.1:${port}/json/version`); ok = true; } catch { await sleep(500); }
}
if (!ok) { console.log('chrome did not start'); chrome.kill(); process.exit(2); }
const target = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' }).then(r => r.json());
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;

const CHECK = `(() => {
  const CLOSE = '。，、；：？！）》”', OPEN = '（《“';
  const out = { n: 0, bad: [], forced: 0 };
  // a formula that with its mark is wider than its line cannot keep the mark beside it: counted apart
  const tooWide = (m, c) => { let b = m.parentElement; while (b && getComputedStyle(b).display.startsWith('inline')) b = b.parentElement;
    if (!b) return false; const cs = getComputedStyle(b);
    const w = b.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    return m.getBoundingClientRect().width + c.width > w + 1; };
  const rectOf = (node, i) => { const r = document.createRange(); r.setStart(node, i); r.setEnd(node, i + 1);
    const rs = r.getClientRects(); return rs.length ? rs[0] : null; };
  const textAfter = el => { let n = el; while (n && !n.nextSibling) n = n.parentNode; n = n && n.nextSibling;
    while (n && n.nodeType === 1 && n.firstChild && n.tagName !== 'MATH') n = n.firstChild; return n; };
  const textBefore = el => { let n = el; while (n && !n.previousSibling) n = n.parentNode; n = n && n.previousSibling;
    while (n && n.nodeType === 1 && n.lastChild && n.tagName !== 'MATH') n = n.lastChild; return n; };
  for (const m of document.querySelectorAll('math:not([display="block"])')) {
    const mr = m.getClientRects(); if (!mr.length) continue;
    const last = mr[mr.length - 1], first = mr[0];
    let t = textAfter(m);
    if (t && t.nodeType === 3) {
      let i = 0; while (i < t.data.length && t.data[i] === '\\u2060') i++;
      if (i < t.data.length && CLOSE.includes(t.data[i])) {
        out.n++; const c = rectOf(t, i);
        if (c && c.top >= last.bottom - 2) {
          if (tooWide(m, c)) out.forced++; else out.bad.push('starts line: ' + t.data.slice(i, i + 12)); }
      }
    }
    t = textBefore(m);
    if (t && t.nodeType === 3) {
      let i = t.data.length - 1; while (i >= 0 && t.data[i] === '\\u2060') i--;
      if (i >= 0 && OPEN.includes(t.data[i])) {
        out.n++; const c = rectOf(t, i);
        if (c && c.bottom <= first.top + 2) {
          if (tooWide(m, c)) out.forced++; else out.bad.push('ends line: ' + t.data.slice(Math.max(0, i - 10), i + 1)); }
      }
    }
  }
  return out;
})()`;

let total = 0, bad = 0, forced = 0;
for (const w of [320, 1000]) {
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: 900, deviceScaleFactor: 1, mobile: w < 768 });
  for (const p of pages) {
    await send('Page.navigate', { url: `${base}/${p}` });
    await sleep(2500);
    const r = await evaluate(CHECK);
    if (!r) { console.log(`${p} @${w}: no result`); continue; }
    total += r.n; bad += r.bad.length; forced += r.forced;
    for (const b of r.bad) console.log(`BAD ${p} @${w}px: ${b}`);
  }
}
console.log(`HTML line check: ${total} places, ${bad} bad, ${forced} where formula and mark are wider than the line`);
ws.close(); chrome.kill();
process.exit(bad ? 1 : 0);
