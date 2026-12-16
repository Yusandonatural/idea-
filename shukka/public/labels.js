// 送り状CSVを作る：ヤマト B2クラウド／クリックポスト／佐川 e飛伝
import { chunk, cutWidth, normPhone, normZip, orderNo, splitAddress, width, zipHyphen } from './jp.js';
import { isFragile, shipItems, short } from './rules.js';
import { unencodable } from './sjis.js';

const slash = (ymd) => String(ymd || '').replace(/-/g, '/');
const phoneOf = (o) => normPhone(o.shippingAddress?.phone) || normPhone(o.phone) || normPhone(o.billingAddress?.phone);

// 宛名：氏名がなく会社名だけなら「御中」
function addressee(o) {
  const a = o.shippingAddress || {};
  const name = String(a.name ?? '').trim();
  const company = String(a.company ?? '').trim();
  if (name) return { name, company, title: '様' };
  return { name: company, company: '', title: '御中' };
}

// ── ヤマト B2クラウド（外部データから発行・基本レイアウトの並び） ──
export const YAMATO_HEADER = [
  'お客様管理番号', '送り状種類', 'クール区分', '伝票番号', '出荷予定日', 'お届け予定日', '配達時間帯',
  'お届け先コード', 'お届け先電話番号', 'お届け先電話番号枝番', 'お届け先郵便番号', 'お届け先住所', 'お届け先アパートマンション名',
  'お届け先会社・部門１', 'お届け先会社・部門２', 'お届け先名', 'お届け先名(ｶﾅ)', '敬称',
  'ご依頼主コード', 'ご依頼主電話番号', 'ご依頼主電話番号枝番', 'ご依頼主郵便番号', 'ご依頼主住所', 'ご依頼主アパートマンション', 'ご依頼主名', 'ご依頼主名(ｶﾅ)',
  '品名コード１', '品名１', '品名コード２', '品名２', '荷扱い１', '荷扱い２', '記事',
  'ｺﾚｸﾄ代金引換額（税込)', '内消費税額等', '止置き', '営業所コード', '発行枚数', '個数口表示フラグ',
  '請求先顧客コード', '請求先分類コード', '運賃管理番号',
];
export const YAMATO_TIMES = { '': '指定なし', '0812': '午前中', '1416': '14〜16時', '1618': '16〜18時', '1820': '18〜20時', '1921': '19〜21時' };
export const YAMATO_COOL = { 0: '通常', 2: '冷蔵', 1: '冷凍' };

function itemNames(o, max) {
  const items = shipItems(o);
  const [first] = cutWidth(`自然栽培茶 ${short(items[0]?.title ?? '')}`.trim(), max);
  const rest = items.reduce((n, li) => n + li.quantity, 0) - 1;
  return [first, rest > 0 ? `他${rest}点` : ''];
}

// entries: [{ order, carrier: 'yamato'|'compact', cool, deliveryDate, time }]
export function buildYamato(entries, { shipDate, sender }) {
  const rows = [YAMATO_HEADER];
  const warnings = [];
  for (const e of entries) {
    const o = e.order;
    const warn = (msg) => warnings.push({ order: o.name, msg });
    const a = splitAddress(o.shippingAddress);
    const zip = normZip(o.shippingAddress?.zip);
    const phone = phoneOf(o);
    const to = addressee(o);
    // 住所は全角32字まで。あふれた分は建物名の欄へ送る
    let [addr, over] = cutWidth(a.pref + a.town, 32);
    let building = (over + (over && a.building ? ' ' : '') + a.building).trim();
    if (width(building) > 16) warn(`建物名が全角16字を超えています（${building}）。B2クラウドで直してください`);
    if (!a.town) warn('住所の番地がありません');
    if (!zip) warn('郵便番号が7桁ではありません');
    if (!phone) warn('電話番号がありません');
    if (width(to.name) > 16) warn(`お届け先名が全角16字を超えています（${to.name}）`);
    if (width(to.company) > 25) warn('会社名が全角25字を超えています');
    if (!to.name) warn('お届け先の名前がありません');
    const [item1, item2] = itemNames(o, 25);
    const row = {
      'お客様管理番号': orderNo(o.name),
      '送り状種類': e.carrier === 'compact' ? '8' : '0',
      'クール区分': String(e.cool || 0),
      '出荷予定日': slash(shipDate),
      'お届け予定日': slash(e.deliveryDate),
      '配達時間帯': e.time || '',
      'お届け先電話番号': phone,
      'お届け先郵便番号': zip,
      'お届け先住所': addr,
      'お届け先アパートマンション名': building,
      'お届け先会社・部門１': to.company,
      'お届け先名': to.name,
      '敬称': to.title,
      'ご依頼主電話番号': sender.phone,
      'ご依頼主郵便番号': normZip(sender.zip),
      'ご依頼主住所': sender.address1 + sender.address2,
      'ご依頼主名': sender.name,
      '品名１': item1,
      '品名２': item2,
      '荷扱い１': isFragile(o) ? 'ワレ物注意' : '',
      '発行枚数': '1',
      '請求先顧客コード': sender.b2BillingCode || '',
      '請求先分類コード': sender.b2BillingBranch || '',
      '運賃管理番号': sender.b2FareNo || '',
    };
    const bad = unencodable(Object.values(row).join(''));
    if (bad.length) warn(`Shift_JIS にない文字があります：${bad.join(' ')}（「?」になります。CSVを直すかB2クラウドで直してください）`);
    rows.push(YAMATO_HEADER.map((h) => row[h] ?? ''));
  }
  return { rows, warnings, encoding: 'sjis' };
}

// ── クリックポスト（まとめ申込。1ファイル40件まで） ──
export const CLICKPOST_HEADER = ['お届け先郵便番号', 'お届け先氏名', 'お届け先敬称', 'お届け先住所1行目', 'お届け先住所2行目', 'お届け先住所3行目', 'お届け先住所4行目', '内容品'];
export const CLICKPOST_MAX = 40;

export function buildClickpost(entries, { content = '日本茶' } = {}) {
  const rows = [CLICKPOST_HEADER];
  const warnings = [];
  for (const e of entries) {
    const o = e.order;
    const warn = (msg) => warnings.push({ order: o.name, msg });
    const a = splitAddress(o.shippingAddress);
    const zip = normZip(o.shippingAddress?.zip);
    const to = addressee(o);
    const name = to.company ? `${to.company} ${to.name}` : to.name;
    // 1行20字まで。都道府県＋市区町村＋番地を20字ごとに、建物名は行を改める
    const lines = [...chunk(a.pref + a.town, 20), ...chunk(a.building, 20)];
    if (lines.length > 4) warn('住所が4行（1行20字）に収まりません。手で申し込んでください');
    if (!a.town) warn('住所の番地がありません');
    if (!zip) warn('郵便番号が7桁ではありません');
    if ([...name].length > 20) warn(`氏名が20字を超えています（${name}）`);
    if (!name) warn('お届け先の名前がありません');
    const row = [zip, name, to.title, lines[0] ?? '', lines[1] ?? '', lines[2] ?? '', lines[3] ?? '', content];
    const bad = unencodable(row.join(''));
    if (bad.length) warn(`Shift_JIS にない文字があります：${bad.join(' ')}`);
    rows.push(row);
  }
  return { rows, warnings, encoding: 'sjis' };
}

// ── 佐川 e飛伝（代引き専用。UTF-8・74列） ──
export const SAGAWA_HEADER = 'お届け先コード取得区分,お届け先コード,お届け先電話番号,お届け先郵便番号,お届け先住所１,お届け先住所２,お届け先住所３,お届け先名称１,お届け先名称２,お客様管理番号,お客様コード,部署ご担当者コード取得区分,部署ご担当者コード,部署ご担当者名称,荷送人電話番号,ご依頼主コード取得区分,ご依頼主コード,ご依頼主電話番号,ご依頼主郵便番号,ご依頼主住所１,ご依頼主住所２,ご依頼主名称１,ご依頼主名称２,荷姿,品名１,品名２,品名３,品名４,品名５,荷札荷姿,荷札品名１,荷札品名２,荷札品名３,荷札品名４,荷札品名５,荷札品名６,荷札品名７,荷札品名８,荷札品名９,荷札品名１０,荷札品名１１,出荷個数,スピード指定,クール便指定,配達日,配達指定時間帯,配達指定時間（時分）,代引金額,消費税,決済種別,保険金額,指定シール１,指定シール２,指定シール３,営業所受取,SRC区分,営業所受取営業所コード,元着区分,メールアドレス,ご不在時連絡先,出荷日,お問い合せ送り状No.,出荷場印字区分,集約解除指定,編集０１,編集０２,編集０３,編集０４,編集０５,編集０６,編集０７,編集０８,編集０９,編集１０'.split(',');

// 金額は必ずその注文の Shopify の値（税込合計・うち消費税）から作る
const yenInt = (v) => {
  const n = Number(v);
  return Number.isFinite(n) && n > 0 ? String(Math.round(n)) : '';
};

export function buildSagawa(entries, { sender }) {
  const rows = [SAGAWA_HEADER];
  const warnings = [];
  for (const e of entries) {
    const o = e.order;
    const warn = (msg) => warnings.push({ order: o.name, msg });
    const a = splitAddress(o.shippingAddress);
    const zip = normZip(o.shippingAddress?.zip);
    const phone = phoneOf(o);
    const to = addressee(o);
    const total = yenInt(o.totalPriceSet?.shopMoney?.amount);
    const tax = yenInt(o.totalTaxSet?.shopMoney?.amount);
    // 住所１は都道府県＋市区町村＋番地（全角16字まで）、あふれた分と建物名は住所２・３へ
    const [addr1, over1] = cutWidth(a.pref + a.town, 16);
    const [addr2, over2] = cutWidth((over1 + (over1 && a.building ? ' ' : '') + a.building).trim(), 16);
    if (width(over2) > 16) warn('住所が長すぎます（16字×3行に収まりません）。e飛伝で直してください');
    if (!total) warn('代引金額が取れません。この行は使わないでください');
    if (!a.town) warn('住所の番地がありません');
    if (!zip) warn('郵便番号が7桁ではありません');
    if (!phone) warn('電話番号がありません');
    if (width(to.name) > 16) warn(`お届け先名が全角16字を超えています（${to.name}）`);
    const row = {
      'お届け先電話番号': phone,
      'お届け先郵便番号': zipHyphen(zip),
      'お届け先住所１': addr1,
      'お届け先住所２': addr2,
      'お届け先住所３': over2,
      'お届け先名称１': to.name,
      'お届け先名称２': to.company,
      'お客様管理番号': orderNo(o.name),
      'ご依頼主電話番号': sender.sagawaPhone,
      'ご依頼主郵便番号': zipHyphen(normZip(sender.zip)),
      'ご依頼主住所１': sender.address1,
      'ご依頼主住所２': sender.address2,
      'ご依頼主名称１': sender.name,
      '品名１': cutWidth(short(shipItems(o)[0]?.title ?? ''), 16)[0],
      '出荷個数': '1',
      '代引金額': total,
      '消費税': tax,
      '指定シール１': sender.sagawaSeal1 || '',
    };
    rows.push(SAGAWA_HEADER.map((h) => row[h] ?? ''));
  }
  return { rows, warnings, encoding: 'utf8' };
}
