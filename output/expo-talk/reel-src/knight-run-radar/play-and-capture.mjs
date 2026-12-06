// 나이트 런을 headless Chromium에서 실제 키 입력으로 플레이하며 장면을 캡처한다.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const OUT = process.argv[2];
const URL = 'https://play.letscoding.kr/play/8d80d5e0-5333-46b8-9f1d-3c1f5e7708a9';
const BIN = fs.readdirSync(path.join(os.homedir(), 'Library/Caches/ms-playwright'))
  .filter((d) => d.startsWith('chromium_headless_shell-')).sort().pop();
const SHELL = path.join(os.homedir(), 'Library/Caches/ms-playwright', BIN, 'chrome-headless-shell-mac-arm64/chrome-headless-shell');
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'nr-'));
const chrome = spawn(SHELL, ['--remote-debugging-port=9333', `--user-data-dir=${profile}`, '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ws;
for (let i = 0; i < 50; i++) {
  try {
    const list = await (await fetch('http://127.0.0.1:9333/json')).json();
    const t = list.find((x) => x.type === 'page');
    if (t) { ws = new WebSocket(t.webSocketDebuggerUrl); break; }
  } catch {}
  await sleep(200);
}
await new Promise((r) => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map();
ws.addEventListener('message', (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;
let n = 0;
const shot = async (name) => {
  const r = await send('Page.captureScreenshot', { format: 'png' });
  const file = path.join(OUT, `${String(++n).padStart(2, '0')}-${name}.png`);
  fs.writeFileSync(file, Buffer.from(r.result.data, 'base64'));
  console.log('shot', path.basename(file), JSON.stringify(await ev('({score, lives, stagesCleared, inBossStage, bossHp, combo, coins, map: currentMapLevel, q: currentQ.text, choices})')));
};
const key = async (k) => {
  const map = { ArrowLeft: [37, 'ArrowLeft'], ArrowRight: [39, 'ArrowRight'], ' ': [32, 'Space'] };
  const [code, c] = map[k];
  await send('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: c, windowsVirtualKeyCode: code, text: k === ' ' ? ' ' : undefined });
  await send('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: c, windowsVirtualKeyCode: code });
};
const click = async (selectorJs) => {
  const b = await ev(`(() => { const el = ${selectorJs}; el.scrollIntoView({block: 'center'}); const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()`);
  for (const type of ['mousePressed', 'mouseReleased']) await send('Input.dispatchMouseEvent', { type, x: b[0], y: b[1], button: 'left', clickCount: 1 });
};
const btn = (text) => `[...document.querySelectorAll('button')].find(b => b.textContent.includes(${JSON.stringify(text)}))`;

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1200, height: 800, deviceScaleFactor: 2, mobile: false });
await send('Page.navigate', { url: URL });
await sleep(3000);
await shot('menu');

// 상점(시작 화면에서 열 수 있다)
await click(btn('기사단 상점')); await sleep(400); await shot('shop');
await click(btn('상점 닫기')); await sleep(300);

const level = process.argv[3] || 'H1';
const label = { 'E1-3': '초등학교 1~3학년', 'M2': '중학교 2학년', 'H1': '고등학교 1학년' }[level];
await click(btn(label)); await sleep(1200);
if (!(await ev('gameActive'))) throw new Error('게임이 시작되지 않음');
await shot(`${level}-first-question`);

// 정답 레인으로 이동해 공격한다. wrongAt 번째 문제는 일부러 틀린다.
const plan = JSON.parse(process.argv[4] || '{}');
const answer = async (i, { wrong = false, captureMid = false, captureBefore = false } = {}) => {
  const s = await ev('({c: choices, a: currentQ.correct, lane: currentLane})');
  let target = s.c.indexOf(s.a);
  if (wrong) target = [0, 1, 2].find((k) => k !== target);
  if (target < 0) throw new Error('정답 레인을 찾지 못함 ' + JSON.stringify(s));
  for (let g = 0; g < 4 && await ev('currentLane') < target; g++) { await key('ArrowRight'); await sleep(120); }
  for (let g = 0; g < 4 && await ev('currentLane') > target; g++) { await key('ArrowLeft'); await sleep(120); }
  await sleep(250);
  if (captureBefore) await shot(`q${i}-aim${wrong ? '-wrong' : ''}`);
  await key(' ');
  if (captureMid) { await sleep(230); await shot(`q${i}-${wrong ? 'hit' : 'attack'}`); }
  await sleep(900);
};
const total = plan.total ?? 18;
for (let i = 1; i <= total; i++) {
  const wrong = (plan.wrong || []).includes(i);
  const cap = (plan.capture || []).includes(i);
  await answer(i, { wrong, captureMid: cap, captureBefore: cap });
  if (await ev('inBossStage') && !(await ev('window.__bossShot'))) { await ev('window.__bossShot = 1'); await sleep(300); await shot('boss-appears'); }
  if (await ev('!gameActive')) { console.log('game stopped'); break; }
}
await sleep(500); await shot('end');
ws.close(); chrome.kill(); fs.rmSync(profile, { recursive: true, force: true });
