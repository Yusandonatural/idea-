// 出荷アプリの画面
import { normZip, orderNo, splitAddress, todayJst } from './jp.js';
import { CARRIERS, fileOf, isCod, notesOf, shipItems, shipStatus, short, suggest, weightOf } from './rules.js';
import { buildClickpost, buildSagawa, buildYamato, CLICKPOST_MAX, YAMATO_COOL, YAMATO_TIMES } from './labels.js';
import { decodeBytes, encodeSjis, toCsv } from './sjis.js';
import { digits, match, readCsv, readText, validNumber } from './tracking.js';

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const yen = (v) => `¥${Math.round(Number(v) || 0).toLocaleString('ja-JP')}`;

const state = { orders: [], sender: {}, step: 1, results: {}, busy: false };
// 画面で選んだこと（配送手段・追跡番号）はこの端末に覚えておく。送り状を印刷して戻ってきても消えない
const saved = JSON.parse(localStorage.getItem('shukka:v1') || '{}');
saved.pick ??= {}; // 注文ID → { on, carrier, cool, deliveryDate, time }
saved.track ??= {}; // 注文ID → { number, carrier }
const save = () => localStorage.setItem('shukka:v1', JSON.stringify(saved));

async function api(path, body) {
  const res = await fetch(path, body ? { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) } : undefined);
  const data = await res.json().catch(() => ({}));
  if (res.status === 401 && path !== '/api/login') { showLogin(); throw new Error('ログインしてください'); }
  if (!res.ok) throw new Error(data.error || `エラー（${res.status}）`);
  return data;
}
const showError = (e) => { $('error').textContent = e ? (e.message || String(e)) : ''; };

// ── ログイン ──
function showLogin() {
  $('app').hidden = true; $('logout').hidden = true; $('login').hidden = false;
  $('password').focus();
}
$('login-form').addEventListener('submit', async (ev) => {
  ev.preventDefault();
  $('login-error').textContent = '';
  try {
    await api('/api/login', { password: $('password').value });
    $('password').value = '';
    await start();
  } catch (e) { $('login-error').textContent = e.message; }
});
$('logout').addEventListener('click', async () => { await api('/api/logout', {}); showLogin(); });

// ── 注文 ──
const pickOf = (o) => (saved.pick[o.id] ??= { on: true, carrier: suggest(o).carrier });
const shippable = () => state.orders.filter((o) => shipStatus(o).ok);
const chosen = () => shippable().filter((o) => pickOf(o).on && pickOf(o).carrier !== 'skip');

async function loadOrders() {
  showError();
  $('count').textContent = '読み込み中…';
  try {
    const d = await api(`/api/orders?days=${$('days').value}`);
    state.orders = d.orders;
    // もう一覧にない注文（発送済みなど）の覚え書きは捨てる
    const alive = new Set(d.orders.map((o) => o.id));
    for (const k of ['pick', 'track']) for (const id of Object.keys(saved[k])) if (!alive.has(id)) delete saved[k][id];
    save();
    $('count').textContent = `${d.since} 以降の未発送 ${d.orders.length}件${d.more ? '（多すぎるので新しい300件まで）' : ''}`;
  } catch (e) {
    $('count').textContent = '';
    showError(e);
  }
  render();
}

function itemsHtml(o) {
  const items = shipItems(o);
  const w = weightOf(o);
  const total = items.reduce((n, li) => n + li.quantity, 0);
  return items.map((li) => `${esc(short(li.title))}${li.variantTitle ? `（${esc(li.variantTitle)}）` : ''} ×${li.quantity}`).join('<br>')
    + `<span class="dim">${total}点・約${w.grams.toLocaleString()}g${w.unknown ? '（重さ不明の商品あり）' : ''}</span>`;
}
function toHtml(o) {
  const a = o.shippingAddress || {};
  const s = splitAddress(a);
  return `${esc(a.name || a.company || '（名前なし）')}${a.name && a.company ? `<span class="dim">${esc(a.company)}</span>` : ''}<span class="dim">${esc(s.pref)}${esc(s.town)}</span>`;
}
const noHtml = (o) => `${esc(o.name)}<span class="dim">${esc(new Date(o.createdAt).toLocaleDateString('ja-JP', { month: 'numeric', day: 'numeric', timeZone: 'Asia/Tokyo' }))}</span>`;
const options = (map, cur) => Object.entries(map).map(([v, l]) => `<option value="${esc(v)}"${String(cur ?? '') === v ? ' selected' : ''}>${esc(typeof l === 'string' ? l : l.label)}</option>`).join('');

function renderOrders() {
  const rows = shippable().map((o) => {
    const p = pickOf(o);
    const st = shipStatus(o);
    const sg = suggest(o);
    const yamato = p.carrier === 'yamato' || p.carrier === 'compact';
    // 代引きは佐川だけ（クリックポストは代引き不可、ヤマトの代引きは使わない）
    const list = isCod(o) ? { sagawa: CARRIERS.sagawa, skip: CARRIERS.skip } : Object.fromEntries(Object.entries(CARRIERS).filter(([k]) => k !== 'sagawa'));
    return `<tr data-id="${esc(o.id)}" class="${p.on && p.carrier !== 'skip' ? '' : 'off'}">
      <td class="chk"><input type="checkbox" data-f="on" ${p.on ? 'checked' : ''} aria-label="${esc(o.name)} を出荷する"></td>
      <td class="no">${noHtml(o)}</td>
      <td class="to">${toHtml(o)}</td>
      <td class="items">${itemsHtml(o)}</td>
      <td class="num">${yen(o.totalPriceSet?.shopMoney?.amount)}<span class="dim">${isCod(o) ? '<span class="tag cod">代引き</span>' : esc(st.pay)}</span></td>
      <td class="memo">${notesOf(o).map(esc).join('<br>')}</td>
      <td class="pick">
        <select data-f="carrier" aria-label="${esc(o.name)} の配送手段">${options(list, p.carrier)}</select>
        <span class="dim">案：${esc(CARRIERS[sg.carrier].label)}（${esc(sg.why)}）</span>
        ${yamato ? `<details ${p.cool || p.deliveryDate || p.time ? 'open' : ''}><summary>クール・お届け日時</summary>
          <label>クール<select data-f="cool">${options(YAMATO_COOL, p.cool ?? 0)}</select></label>
          <label>お届け予定日<input type="date" data-f="deliveryDate" value="${esc(p.deliveryDate || '')}"></label>
          <label>時間帯<select data-f="time">${options(YAMATO_TIMES, p.time || '')}</select></label>
        </details>` : ''}
      </td></tr>`;
  });
  $('orders').innerHTML = rows.length
    ? `<thead><tr><th><input type="checkbox" id="all" aria-label="すべて選ぶ" ${shippable().every((o) => pickOf(o).on) ? 'checked' : ''}></th><th>注文</th><th>お届け先</th><th>商品</th><th class="num">金額</th><th>メモ</th><th>配送手段</th></tr></thead><tbody>${rows.join('')}</tbody>`
    : '<tbody><tr><td class="muted">この期間に、出荷できる未発送の注文はありません。</td></tr></tbody>';
  const hold = state.orders.filter((o) => !shipStatus(o).ok);
  $('hold-box').hidden = !hold.length;
  $('hold-count').textContent = ` ${hold.length}件`;
  $('hold').innerHTML = `<thead><tr><th>注文</th><th>お届け先</th><th>商品</th><th class="num">金額</th><th>理由</th></tr></thead><tbody>${hold.map((o) =>
    `<tr><td class="no">${noHtml(o)}</td><td class="to">${toHtml(o)}</td><td class="items">${itemsHtml(o)}</td><td class="num">${yen(o.totalPriceSet?.shopMoney?.amount)}</td><td class="memo">${esc(shipStatus(o).reason)}</td></tr>`).join('')}</tbody>`;
  const n = chosen().length;
  $('to2').disabled = !n;
  $('to2').textContent = n ? `選んだ ${n}件の送り状を作る` : '注文を選んでください';
}

$('orders').addEventListener('change', (ev) => {
  const el = ev.target;
  if (el.id === 'all') {
    for (const o of shippable()) pickOf(o).on = el.checked;
  } else {
    const o = state.orders.find((x) => x.id === el.closest('tr')?.dataset.id);
    if (!o || !el.dataset.f) return;
    pickOf(o)[el.dataset.f] = el.type === 'checkbox' ? el.checked : el.value;
  }
  save();
  renderOrders();
});
$('days').addEventListener('change', loadOrders);
$('reload').addEventListener('click', loadOrders);

// ── 送り状CSV ──
const FILES = {
  yamato: { title: 'ヤマト B2クラウド', name: 'yamato_b2', how: 'B2クラウド →「外部データから発行」で取り込む（Shift_JIS・1行目は見出し）' },
  clickpost: { title: 'クリックポスト', name: 'clickpost', how: 'クリックポスト →「まとめ申込」で取り込む（Shift_JIS・1ファイル40件まで）' },
  sagawa: { title: '佐川 e飛伝（代引き）', name: 'sagawa_ehiden', how: 'e飛伝 → 送り状データの取り込み（UTF-8）。代引金額は Shopify の税込合計そのまま' },
};
let built = {};

function buildAll() {
  const groups = { yamato: [], clickpost: [], sagawa: [] };
  for (const o of chosen()) groups[fileOf(pickOf(o).carrier)].push({ order: o, ...pickOf(o) });
  const opt = { shipDate: $('ship-date').value, sender: state.sender };
  built = {};
  if (groups.yamato.length) built.yamato = [buildYamato(groups.yamato, opt)];
  if (groups.sagawa.length) built.sagawa = [buildSagawa(groups.sagawa, opt)];
  // クリックポストは40件ごとにファイルを分ける
  for (let i = 0; i < groups.clickpost.length; i += CLICKPOST_MAX) (built.clickpost ??= []).push(buildClickpost(groups.clickpost.slice(i, i + CLICKPOST_MAX)));
}

function download(kind, index) {
  const b = built[kind][index];
  const text = toCsv(b.rows);
  const bytes = b.encoding === 'sjis' ? encodeSjis(text).bytes : new TextEncoder().encode(text);
  const ymd = todayJst().replace(/-/g, '');
  const name = `${FILES[kind].name}_${ymd}${built[kind].length > 1 ? `_${index + 1}` : ''}.csv`;
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([bytes], { type: 'text/csv' }));
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}

function renderFiles() {
  buildAll();
  $('files').innerHTML = Object.entries(FILES).map(([kind, f]) => {
    const parts = built[kind] || [];
    const n = parts.reduce((s, b) => s + b.rows.length - 1, 0);
    const warnings = parts.flatMap((b) => b.warnings);
    return `<div class="file ${n ? '' : 'none'}">
      <h3>${esc(f.title)}</h3>
      <div class="n">${n}<small>件</small></div>
      ${parts.map((b, i) => `<button class="primary" data-kind="${kind}" data-i="${i}">CSVをダウンロード${parts.length > 1 ? `（${i + 1}/${parts.length}）` : ''}</button> `).join('')}
      <p class="how">${esc(f.how)}</p>
      <ul class="problems">${warnings.map((w) => `<li><b>${esc(w.order)}</b> ${esc(w.msg)}</li>`).join('')}</ul>
    </div>`;
  }).join('');
  $('map').innerHTML = `<thead><tr><th>注文</th><th>お届け先</th><th>配送手段</th><th>商品</th><th>メモ</th></tr></thead><tbody>${chosen().map((o) => {
    const c = pickOf(o).carrier;
    return `<tr><td class="no">${esc(o.name)}</td><td class="to">${toHtml(o)}</td><td><span class="tag ${c}">${esc(CARRIERS[c].label)}</span></td><td class="items">${itemsHtml(o)}</td><td class="memo">${notesOf(o).map(esc).join('<br>')}</td></tr>`;
  }).join('')}</tbody>`;
}
$('files').addEventListener('click', (ev) => {
  const b = ev.target.closest('button[data-kind]');
  if (b) download(b.dataset.kind, Number(b.dataset.i));
});
$('ship-date').addEventListener('change', renderFiles);

// ── 追跡番号 → 発送通知 ──
const TRACK_CARRIERS = { yamato: 'ヤマト運輸', clickpost: '日本郵便（クリックポスト）', sagawa: '佐川急便' };
const defaultTrackCarrier = (o) => { const c = fileOf(pickOf(o).carrier); return TRACK_CARRIERS[c] ? c : fileOf(suggest(o).carrier); };
const trackOf = (o) => (saved.track[o.id] ??= { number: '', carrier: defaultTrackCarrier(o) });
const ready = () => shippable().filter((o) => validNumber(trackOf(o).number) && !state.results[o.id]?.ok);

function renderTrack() {
  const rows = shippable().map((o) => {
    const t = trackOf(o);
    const r = state.results[o.id];
    const bad = t.number && !validNumber(t.number);
    return `<tr data-id="${esc(o.id)}">
      <td class="no">${noHtml(o)}</td>
      <td class="to">${toHtml(o)}</td>
      <td class="pick"><select data-f="carrier" aria-label="${esc(o.name)} の配送会社" ${r?.ok ? 'disabled' : ''}>${options(TRACK_CARRIERS, t.carrier)}</select></td>
      <td class="track"><input data-f="number" inputmode="numeric" placeholder="12桁" value="${esc(t.number)}" class="${bad ? 'bad' : ''}" aria-label="${esc(o.name)} の追跡番号" ${r?.ok ? 'disabled' : ''}>${bad ? '<span class="dim ng">12桁の数字で入れてください</span>' : ''}</td>
      <td class="result">${r ? `<span class="${r.ok ? 'ok' : 'ng'}">${r.ok ? `発送済みにしました（${esc(r.company)}）` : esc(r.error)}</span>` : ''}</td></tr>`;
  });
  $('track').innerHTML = rows.length
    ? `<thead><tr><th>注文</th><th>お届け先</th><th>配送会社</th><th>追跡番号</th><th>結果</th></tr></thead><tbody>${rows.join('')}</tbody>`
    : '<tbody><tr><td class="muted">未発送の注文はありません。</td></tr></tbody>';
  renderFulfillButton();
}
function renderFulfillButton() {
  const n = ready().length;
  const bad = shippable().some((o) => trackOf(o).number && !validNumber(trackOf(o).number));
  $('fulfill').disabled = !n || bad || state.busy;
  $('fulfill').textContent = state.busy ? '登録中…' : n ? `${n}件を発送済みにする` : '追跡番号を入れてください';
}
$('track').addEventListener('change', (ev) => {
  const o = state.orders.find((x) => x.id === ev.target.closest('tr')?.dataset.id);
  if (!o) return;
  const t = trackOf(o);
  if (ev.target.dataset.f === 'number') t.number = digits(ev.target.value);
  if (ev.target.dataset.f === 'carrier') t.carrier = ev.target.value;
  delete state.results[o.id];
  save();
  renderTrack();
});

function applyEntries(entries, problems) {
  const m = match(entries, shippable(), defaultTrackCarrier);
  for (const x of m.matched) {
    saved.track[x.order.id] = { number: x.number, carrier: x.carrier };
    delete state.results[x.order.id];
  }
  save();
  const all = [...problems, ...m.problems];
  $('track-problems').innerHTML = [`<li>${m.matched.length}件の番号を入れました。下の表で確かめてください。</li>`, ...all.map((p) => `<li>${esc(p)}</li>`)].join('');
  renderTrack();
}
$('track-file').addEventListener('change', async (ev) => {
  const entries = [];
  const problems = [];
  for (const file of ev.target.files) {
    const r = readCsv(decodeBytes(await file.arrayBuffer()));
    if (r.error) problems.push(`${file.name}：${r.error}`);
    entries.push(...r.entries);
  }
  ev.target.value = '';
  applyEntries(entries, problems);
});
$('track-read').addEventListener('click', () => {
  const r = readText($('track-text').value);
  applyEntries(r.entries, r.bad.map((l) => `読み取れない行：${l}`));
});

function askConfirm(list, notify) {
  $('confirm-title').textContent = `${list.length}件を発送済みにします`;
  $('confirm-list').innerHTML = `<tbody>${list.map((o) => `<tr><td class="no">${esc(o.name)}</td><td>${esc(o.shippingAddress?.name || o.shippingAddress?.company || '')}</td><td>${esc(TRACK_CARRIERS[trackOf(o).carrier])}</td><td class="num">${esc(trackOf(o).number)}</td></tr>`).join('')}</tbody>`;
  $('confirm-note').textContent = notify
    ? 'Shopify に追跡番号を登録し、お客様に発送通知メールが届きます。取り消せません。'
    : 'Shopify に追跡番号を登録します。発送通知メールは送りません。';
  $('confirm-yes').textContent = notify ? '登録してメールを送る' : '登録する（メールなし）';
  const dlg = $('confirm');
  dlg.returnValue = 'no';
  dlg.showModal();
  return new Promise((resolve) => dlg.addEventListener('close', () => resolve(dlg.returnValue === 'yes'), { once: true }));
}

$('fulfill').addEventListener('click', async () => {
  const list = ready();
  const notify = $('notify').checked;
  if (!list.length || !(await askConfirm(list, notify))) return;
  state.busy = true;
  renderFulfillButton();
  showError();
  try {
    // 10件ずつ送る。結果は1件ごとに返ってくる
    for (let i = 0; i < list.length; i += 10) {
      const items = list.slice(i, i + 10).map((o) => ({ id: o.id, carrier: trackOf(o).carrier, number: trackOf(o).number }));
      const d = await api('/api/fulfill', { items, notify });
      for (const r of d.results) state.results[r.id] = r;
      renderTrack();
    }
  } catch (e) {
    showError(new Error(`${e.message}\n途中で止まりました。「読み込み直す」で、どこまで登録できたか確かめてください。`));
  }
  state.busy = false;
  renderTrack();
});

// ── 画面の切り替え ──
function go(step) {
  state.step = step;
  render();
  window.scrollTo(0, 0);
}
function render() {
  for (const n of [1, 2, 3]) $(`step${n}`).hidden = state.step !== n;
  for (const b of document.querySelectorAll('.steps button')) b.toggleAttribute('aria-current', false), Number(b.dataset.step) === state.step && b.setAttribute('aria-current', 'step');
  if (state.step === 1) renderOrders();
  if (state.step === 2) renderFiles();
  if (state.step === 3) renderTrack();
}
document.querySelector('.steps').addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (b) go(Number(b.dataset.step)); });
$('to2').addEventListener('click', () => go(2));
for (const b of document.querySelectorAll('[data-go]')) b.addEventListener('click', () => go(Number(b.dataset.go)));

async function start() {
  let cfg;
  try { cfg = await api('/api/config'); } catch { return; }
  $('login').hidden = true; $('app').hidden = false; $('logout').hidden = false;
  state.sender = cfg.sender;
  $('shop').textContent = cfg.shop?.name || '';
  $('ship-date').value = todayJst();
  if (cfg.shopError) { showError(new Error(`Shopify につながりません：${cfg.shopError}`)); render(); return; }
  await loadOrders();
}
start();
