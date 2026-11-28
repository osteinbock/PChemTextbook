// Run tools/axe/audit_all.js in headless Chrome over the DevTools protocol (Node 22, built-in WebSocket).
// Usage: node tools/axe/headless_axe.mjs <page url> tools/axe/audit_all.js <result json>
// The page url is a page of an html/ folder served on port 8770 that holds axe.min.js. Unlike the
// browser pane (throttled when hidden), headless Chrome runs a whole book in minutes (2026-11-15).
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, scriptPath, outPath] = process.argv.slice(2);
const port = 9300 + Math.floor(Math.random() * 600);  // several audits may run at once
const profile = mkdtempSync(join(tmpdir(), 'axe-chrome-'));
const chrome = spawn('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
   '--disable-background-timer-throttling', '--disable-renderer-backgrounding', 'about:blank'],
  { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ok = false;
for (let i = 0; i < 60 && !ok; i++) {
  try { await fetch(`http://127.0.0.1:${port}/json/version`); ok = true; } catch { await sleep(500); }
}
if (!ok) { console.log('chrome did not start'); chrome.kill(); process.exit(1); }
const target = await fetch(`http://127.0.0.1:${port}/json/new?${url}`, { method: 'PUT' }).then(r => r.json());
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
});
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;
await sleep(4000);
console.log('page:', await evaluate('location.href'));
console.log('start:', await evaluate(readFileSync(scriptPath, 'utf8')));
let res = null, last = -1;
while (res === null) {
  await sleep(15000);
  res = await evaluate('window.__axeResult');
  const n = await evaluate('window.__axeRuns');
  if (n !== last) { console.log(new Date().toISOString(), 'runs', n); last = n; }
}
writeFileSync(outPath, res);
console.log('done');
ws.close(); chrome.kill();
process.exit(0);
