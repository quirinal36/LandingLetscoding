// File Organizer(파일 정리함)를 headless Chromium에서 실제 마우스 드래그로 플레이하며 장면을 캡처한다.
// 마지막(6번째) 서랍을 끝내면 게임이 랭킹 등록을 시도하므로 랭킹 SDK 요청만 막는다.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const OUT = process.argv[2];
const URL = 'https://play.letscoding.kr/play/fa6b5ddd-a3cd-4708-bc26-8a2a69af88b9';
const [W, H] = (process.argv[3] || '1440x900').split('x').map(Number);
const BIN = fs.readdirSync(path.join(os.homedir(), 'Library/Caches/ms-playwright')).filter((d) => d.startsWith('chromium_headless_shell-')).sort().pop();
const SHELL = path.join(os.homedir(), 'Library/Caches/ms-playwright', BIN, 'chrome-headless-shell-mac-arm64/chrome-headless-shell');
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'fo-'));
const chrome = spawn(SHELL, ['--remote-debugging-port=9334', `--user-data-dir=${profile}`, '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ws;
for (let i = 0; i < 50 && !ws; i++) {
  try { const t = (await (await fetch('http://127.0.0.1:9334/json')).json()).find((x) => x.type === 'page'); if (t) ws = new WebSocket(t.webSocketDebuggerUrl); } catch {}
  await sleep(200);
}
if (ws.readyState !== WebSocket.OPEN) await new Promise((r) => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map();
ws.addEventListener('message', (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails)); return r.result?.result?.value; };
let n = 0;
const shot = async (name) => {
  const r = await send('Page.captureScreenshot', { format: 'png' });
  const file = path.join(OUT, `${String(++n).padStart(2, '0')}-${name}.png`);
  fs.writeFileSync(file, Buffer.from(r.result.data, 'base64'));
  console.log('shot', path.basename(file), JSON.stringify(await ev(`({level: levelIndex + 1, title: document.querySelector('#levelTitle').textContent, left: document.querySelector('#fileCount').textContent, used: document.querySelector('#usedLabel').textContent, done: !document.querySelector('#completion').hidden})`)));
};
const mouse = (type, x, y, buttons = 1) => send('Input.dispatchMouseEvent', { type, x, y, button: type === 'mouseMoved' && !buttons ? 'none' : 'left', buttons, clickCount: type === 'mouseMoved' ? 0 : 1 });

console.log('connected'); await send('Page.enable'); console.log('page enabled');
await send('Network.enable');
await send('Network.setBlockedURLs', { urls: ['*letscoding-ranking.js*'] });
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 2, mobile: false });
await send('Page.navigate', { url: URL });
await sleep(3500); console.log('navigated');
await ev('document.fonts.ready.then(() => true)');

// 서랍 안 칸(col,row)의 화면 중심 좌표
const cellCenter = (col, row) => ev(`(() => { const r = document.querySelector('#slots').getBoundingClientRect(); const [c, w] = levels[levelIndex].grid; return [r.left + (${col} + .5) * r.width / c, r.top + (${row} + .5) * r.height / w]; })()`);
// 선반에 남은 파일 카드 중 index번 파일 카드의 중심(카드는 남은 파일 순서대로 놓인다)
const cardCenter = (index) => ev(`(() => { const lv = levels[levelIndex]; const left = lv.files.map((_, i) => i).filter(i => !placed.some(p => p.index === i)); const k = left.indexOf(${index}); const card = document.querySelectorAll('#fileShelf .file-card')[k]; card.scrollIntoView({block: 'center'}); const r = card.querySelector('.piece').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })()`);

// 파일 index를 정답 위치로 끌어다 놓는다. midShot이 있으면 놓기 직전에 찍는다.
async function place(index, { midShot, wrongFirst } = {}) {
  const [sx, sy, ax, ay] = await ev(`(() => { const lv = levels[levelIndex]; return [...lv.solution[${index}], ...lv.files[${index}].shape[0]]; })()`);
  const [cx, cy] = await cardCenter(index);
  const [tx, ty] = await cellCenter(sx + ax, sy + ay);
  await mouse('mouseMoved', cx, cy, 0);
  await mouse('mousePressed', cx, cy);
  for (let s = 1; s <= 12; s++) { await mouse('mouseMoved', cx + (tx - cx) * s / 12, cy + (ty - cy) * s / 12); await sleep(16); }
  if (wrongFirst) { // 맞지 않는 자리에 잠깐 올려 빨간 미리보기를 본다
    const bad = await ev(`(() => { const lv = levels[levelIndex]; const [c, r] = lv.grid; for (let y = 0; y < r; y++) for (let x = 0; x < c; x++) { const cell = document.querySelector('.board-cell.available[data-x="'+x+'"][data-y="'+y+'"]'); if (!cell) continue; const [ax, ay] = lv.files[${index}].shape[0]; if (!valid(${index}, x - ax, y - ay)) return [x, y]; } return null; })()`);
    if (bad) { const [bx, by] = await cellCenter(...bad); await mouse('mouseMoved', bx, by); await sleep(150); await shot(`${await ev('levelIndex + 1')}-drag-invalid`); await mouse('mouseMoved', tx, ty); await sleep(80); }
  }
  if (midShot) { await sleep(120); await shot(midShot); }
  await mouse('mouseReleased', tx, ty);
  await sleep(250);
  if (!(await ev(`placed.some(p => p.index === ${index})`))) throw new Error(`파일 ${index} 놓기 실패`);
}

const stages = Number(process.argv[4] || 6);
await shot('1-start');
for (let st = 1; st <= stages; st++) {
  const count = await ev('levels[levelIndex].files.length');
  if (st === 1 || st === 4) { await ev(`document.querySelector('#hintButton').click(), true`); await sleep(400); await shot(`${st}-hint`); await sleep(3000); }
  // 큰 조각부터 놓는다(사람이 하듯)
  const order = await ev('levels[levelIndex].files.map((f, i) => [f.shape.length, i]).sort((a, b) => b[0] - a[0]).map(x => x[1])');
  for (let k = 0; k < order.length; k++) {
    const opts = {};
    if ((st === 1 || st === 4) && k === 1) opts.wrongFirst = true;
    if ((st === 1 || st === 4 || st === 6) && k === Math.floor(count / 2)) opts.midShot = `${st}-dragging`;
    await place(order[k], opts);
    if ((st === 4 || st === 6) && k === count - 2) await shot(`${st}-almost`);
  }
  await sleep(700);
  await shot(`${st}-complete`);
  await ev(`document.querySelector('#nextButton').click(), true`); await sleep(700);
  if (st < stages || st === 6) await shot(st === 6 ? 'record' : `${st + 1}-start`);
}
ws.close(); chrome.kill(); console.log('done'); fs.rmSync(profile, { recursive: true, force: true });
