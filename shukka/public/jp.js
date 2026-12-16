// 住所・電話・文字数まわりの共通処理（画面とテストで共用）
export const PREF = {
  'JP-01': '北海道', 'JP-02': '青森県', 'JP-03': '岩手県', 'JP-04': '宮城県', 'JP-05': '秋田県', 'JP-06': '山形県', 'JP-07': '福島県',
  'JP-08': '茨城県', 'JP-09': '栃木県', 'JP-10': '群馬県', 'JP-11': '埼玉県', 'JP-12': '千葉県', 'JP-13': '東京都', 'JP-14': '神奈川県',
  'JP-15': '新潟県', 'JP-16': '富山県', 'JP-17': '石川県', 'JP-18': '福井県', 'JP-19': '山梨県', 'JP-20': '長野県', 'JP-21': '岐阜県',
  'JP-22': '静岡県', 'JP-23': '愛知県', 'JP-24': '三重県', 'JP-25': '滋賀県', 'JP-26': '京都府', 'JP-27': '大阪府', 'JP-28': '兵庫県',
  'JP-29': '奈良県', 'JP-30': '和歌山県', 'JP-31': '鳥取県', 'JP-32': '島根県', 'JP-33': '岡山県', 'JP-34': '広島県', 'JP-35': '山口県',
  'JP-36': '徳島県', 'JP-37': '香川県', 'JP-38': '愛媛県', 'JP-39': '高知県', 'JP-40': '福岡県', 'JP-41': '佐賀県', 'JP-42': '長崎県',
  'JP-43': '熊本県', 'JP-44': '大分県', 'JP-45': '宮崎県', 'JP-46': '鹿児島県', 'JP-47': '沖縄県',
};
const PREF_NAMES = Object.values(PREF);

const clean = (s) => String(s ?? '').replace(/[\r\n\t]+/g, ' ').trim();

// +81 90-1234-5678 → 09012345678（半角数字・ハイフンなし）
export function normPhone(raw) {
  let s = clean(raw).normalize('NFKC').replace(/[^\d+]/g, '');
  if (s.startsWith('+81')) s = '0' + s.slice(3).replace(/^0/, '');
  return s.replace(/\D/g, '');
}

// 郵便番号を7桁の数字に。7桁でなければ空文字
export function normZip(raw) {
  const s = clean(raw).normalize('NFKC').replace(/\D/g, '');
  return s.length === 7 ? s : '';
}
export const zipHyphen = (zip7) => (zip7 ? `${zip7.slice(0, 3)}-${zip7.slice(3)}` : '');

// Shopify の住所 → { pref, town, building }。town は都道府県を除いた市区町村＋番地
// address1 が都道府県名から始まっている注文（フルアドレス入力）は、都道府県を二重に付けない
export function splitAddress(a) {
  const pref = PREF[a?.provinceCode] || clean(a?.province);
  const city = clean(a?.city);
  const a1 = clean(a?.address1);
  const building = clean(a?.address2);
  const lead = PREF_NAMES.find((p) => a1.startsWith(p)) || PREF_NAMES.find((p) => city.startsWith(p));
  if (lead) {
    const full = a1.startsWith(lead) ? a1 : city + a1;
    return { pref: lead, town: full.slice(lead.length).trim(), building };
  }
  // 番地欄に市区町村から書いてある注文は、市区町村を重ねない
  const town = city && a1.startsWith(city) ? a1 : city + a1;
  return { pref, town, building };
}

// 全角を1、半角を0.5として数える（送り状の「全角○文字以内」に合わせる）
export function width(s) {
  let n = 0;
  for (const ch of String(s ?? '')) n += /[\x20-\x7e｡-ﾟ]/.test(ch) ? 0.5 : 1;
  return n;
}

// 幅 max に収まるところで切る → [前, 残り]
export function cutWidth(s, max) {
  let n = 0;
  let i = 0;
  const chars = [...String(s ?? '')];
  for (; i < chars.length; i++) {
    const w = /[\x20-\x7e｡-ﾟ]/.test(chars[i]) ? 0.5 : 1;
    if (n + w > max) break;
    n += w;
  }
  return [chars.slice(0, i).join(''), chars.slice(i).join('')];
}

// 文字数（1文字=1）で n 文字ごとに分ける
export function chunk(s, n) {
  const chars = [...String(s ?? '')];
  const out = [];
  for (let i = 0; i < chars.length; i += n) out.push(chars.slice(i, i + n).join(''));
  return out;
}

export const orderNo = (name) => String(name ?? '').replace(/^#/, '');

// 今日の日付（日本時間）YYYY-MM-DD
export function todayJst(now = Date.now()) {
  return new Date(now + 9 * 3600 * 1000).toISOString().slice(0, 10);
}
