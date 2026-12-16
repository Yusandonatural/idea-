// 追跡番号（伝票番号）を読み取って、注文と突き合わせる。推測では割り当てない
import { normZip, orderNo } from './jp.js';
import { parseCsv } from './sjis.js';

export const TRACK_URL = {
  yamato: (n) => `https://toi.kuronekoyamato.co.jp/cgi-bin/tneko?number=${n}`,
  clickpost: (n) => `https://trackings.post.japanpost.jp/services/srv/search/?requestNo1=${n}&search=${encodeURIComponent('追跡スタート')}`,
  sagawa: (n) => `https://k2k.sagawa-exp.co.jp/p/sagawa/web/okurijoinput.jsp?okurijoNo=${n}`,
};
export const digits = (s) => String(s ?? '').normalize('NFKC').replace(/\D/g, '');
// ヤマト・佐川・クリックポスト（日本郵便）はどれも12桁
export const validNumber = (n) => /^\d{12}$/.test(n);

const key = (s) => String(s ?? '').normalize('NFKC').replace(/[\s　.．]/g, '');
const nameKey = (s) => key(s).replace(/様$|御中$/, '');

// CSV（B2クラウドの発行済みデータ／e飛伝の出荷データ／クリックポストの履歴）→ 番号の一覧
export function readCsv(text) {
  const rows = parseCsv(text);
  if (rows.length < 2) return { entries: [], error: 'CSVにデータの行がありません' };
  const head = rows[0].map(key);
  const col = (...names) => head.findIndex((h) => names.some((n) => h === key(n)));
  const noCol = col('お客様管理番号');
  const yamato = col('伝票番号', '送り状番号');
  const sagawa = col('お問い合せ送り状No.', 'お問い合せ送り状No', 'お問合せ送り状No.', 'お問い合わせ送り状No.');
  const post = col('お問い合わせ番号', 'お問合せ番号', 'お問い合せ番号');
  let carrier;
  let numCol;
  if (yamato >= 0) [carrier, numCol] = ['yamato', yamato];
  else if (sagawa >= 0) [carrier, numCol] = ['sagawa', sagawa];
  else if (post >= 0) [carrier, numCol] = ['clickpost', post];
  else return { entries: [], error: '番号の列（伝票番号／お問い合せ送り状No.／お問い合わせ番号）が見つかりません' };
  const nameCol = col('お届け先氏名', 'お届け先名', 'お届け先名称１');
  const zipCol = col('お届け先郵便番号');
  if (noCol < 0 && (nameCol < 0 || zipCol < 0)) return { entries: [], error: '「お客様管理番号」の列も、氏名と郵便番号の列もないので突き合わせできません' };
  const entries = [];
  for (const r of rows.slice(1)) {
    const number = digits(r[numCol]);
    if (!number) continue; // まだ発行していない行
    entries.push({
      carrier, number,
      orderNo: noCol >= 0 ? orderNo(key(r[noCol])) : '',
      name: nameCol >= 0 ? nameKey(r[nameCol]) : '',
      zip: zipCol >= 0 ? normZip(r[zipCol]) : '',
    });
  }
  return { entries, carrier };
}

// 貼り付けた文字（1行に「注文番号 追跡番号」）→ 番号の一覧。配送会社は画面で選んだものを使う
export function readText(text) {
  const entries = [];
  const bad = [];
  for (const raw of String(text).split(/\r?\n/)) {
    const line = raw.normalize('NFKC').trim();
    if (!line) continue;
    const m = line.match(/^#?(\d{1,7})\D+?(\d[\d\- ]*\d)\s*$/);
    if (m) entries.push({ carrier: null, number: digits(m[2]), orderNo: m[1], name: '', zip: '' });
    else bad.push(raw);
  }
  return { entries, bad };
}

// 一覧を注文に当てる → matched: [{order, carrier, number}]、problems: 当てられなかった理由
export function match(entries, orders, carrierOf = () => 'yamato') {
  const byNo = new Map(orders.map((o) => [orderNo(o.name), o]));
  const matched = new Map();
  const problems = [];
  for (const e of entries) {
    const label = e.orderNo ? `#${e.orderNo}` : `${e.name}（〒${e.zip}）`;
    let order;
    if (e.orderNo) order = byNo.get(e.orderNo);
    else {
      const hits = orders.filter((o) => normZip(o.shippingAddress?.zip) === e.zip && nameKey(o.shippingAddress?.name || o.shippingAddress?.company) === e.name);
      if (hits.length > 1) { problems.push(`${label}：同じ名前と郵便番号の注文が${hits.length}件あります。注文番号で入れてください`); continue; }
      order = hits[0];
    }
    if (!order) { problems.push(`${label}：未発送の注文の中に見つかりません（発送済みか、番号ちがい）`); continue; }
    if (!validNumber(e.number)) { problems.push(`${order.name}：番号「${e.number}」が12桁ではありません`); continue; }
    const prev = matched.get(order.id);
    if (prev && prev.number !== e.number) { problems.push(`${order.name}：番号が2つあります（${prev.number} と ${e.number}）。1つめを使います`); continue; }
    const carrier = e.carrier || carrierOf(order);
    matched.set(order.id, { order, carrier: carrier === 'compact' ? 'yamato' : carrier, number: e.number });
  }
  // 同じ番号が別の注文に付いていたら、どちらも登録しない
  const owners = new Map();
  for (const m of matched.values()) owners.set(m.number, [...(owners.get(m.number) || []), m]);
  for (const [number, list] of owners) {
    if (list.length < 2) continue;
    problems.push(`${list.map((m) => m.order.name).join(' と ')}：同じ番号 ${number} です。どちらも登録しません`);
    for (const m of list) matched.delete(m.order.id);
  }
  return { matched: [...matched.values()], problems };
}
