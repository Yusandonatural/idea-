// 注文の仕分け：出荷してよいか、どの配送手段にするか（悠三堂のルール）
export const CARRIERS = {
  yamato: { label: 'ヤマト 宅急便', company: 'ヤマト運輸' },
  compact: { label: 'ヤマト 宅急便コンパクト', company: 'ヤマト運輸' },
  clickpost: { label: 'クリックポスト', company: '日本郵便' },
  sagawa: { label: '佐川（代引き）', company: '佐川急便' },
  skip: { label: '今回は出さない', company: '' },
};
// 送り状CSVの種類（yamato と compact は同じファイル）
export const fileOf = (carrier) => (carrier === 'compact' ? 'yamato' : carrier);

const norm = (s) => String(s ?? '').normalize('NFKC').toLowerCase().replace(/\s+/g, '');
const has = (order, word) => (order.paymentGatewayNames || []).some((g) => g.includes(word));
export const isCod = (order) => has(order, '代引');
export const isFurikae = (order) => has(order, '郵便振替');
export const shipItems = (order) => (order.lineItems || []).filter((li) => li.requiresShipping !== false);

// 出荷対象か：支払い済み／郵便振替（後払い）／代引き は出す。それ以外の未払いは「要確認」
export function shipStatus(order) {
  const a = order.shippingAddress;
  if (!a) return { ok: false, reason: 'お届け先がありません' };
  if (a.countryCodeV2 && a.countryCodeV2 !== 'JP') return { ok: false, reason: '海外あての注文です' };
  if (!shipItems(order).length) return { ok: false, reason: '発送する商品がありません' };
  if (order.displayFinancialStatus === 'PAID') return { ok: true, pay: isFurikae(order) ? '郵便振替' : '支払い済み' };
  if (isCod(order)) return { ok: true, pay: '代引き' };
  if (isFurikae(order)) return { ok: true, pay: '郵便振替（後払い）' };
  return { ok: false, reason: '未入金で、決済手段が郵便振替・代引きではありません' };
}

// 1点がクリックポストの何割を占めるか。入らない・分からないものは null
export function clickpostShare(item) {
  const t = norm(`${item.title} ${item.variantTitle || ''}`);
  if (/セット|ギフト|缶|コーヒー|お米|米粉|kg|酒|和以為尊|peace|瓶|卸/.test(t)) return null;
  if (/お試し|2g[×x]2p/.test(t)) return 1 / 20;
  if (/2g[×x]10p/.test(t)) return 1 / 5;
  if (/ティーバッグ|\d+g[×x]\d+p/.test(t)) return null; // 30P・50P などの大袋
  if (/抹茶/.test(t) && !/サンプル|sample/.test(t)) return 1 / 5; // 缶入りは上で除外済み
  if (/リーフ/.test(t)) return 1 / 5;
  return null;
}

export const isFragile = (order) => shipItems(order).some((li) => /酒|和以為尊|peace|瓶/.test(norm(li.title)));

// 配送手段の案と、その理由
export function suggest(order) {
  if (isCod(order)) return { carrier: 'sagawa', why: '代引きは佐川急便' };
  const items = shipItems(order);
  let total = 0;
  for (const li of items) {
    const share = clickpostShare(li);
    if (share === null) return { carrier: 'yamato', why: `「${short(li.title)}」はクリックポストに入らない` };
    total += share * li.quantity;
  }
  if (total <= 1 + 1e-9) return { carrier: 'clickpost', why: `クリックポストの ${Math.round(total * 100)}%` };
  return { carrier: 'yamato', why: `クリックポストの ${Math.round(total * 100)}%（入りきらない）` };
}

// 【自然栽培】などの飾りを取った短い商品名
export function short(title) {
  return String(title ?? '').replace(/【[^】]*】/g, '').replace(/[\s　]+/g, ' ').trim();
}

// 推定重量（g）。重さが入っていない商品があれば unknown
export function weightOf(order) {
  let grams = 0;
  let unknown = false;
  for (const li of shipItems(order)) {
    const w = li.variant?.inventoryItem?.measurement?.weight;
    const g = w ? w.value * ({ GRAMS: 1, KILOGRAMS: 1000, OUNCES: 28.35, POUNDS: 453.6 }[w.unit] ?? 1) : 0;
    if (!g) unknown = true;
    grams += g * li.quantity;
  }
  return { grams: Math.round(grams), unknown };
}

// 人が見ておくべきメモ（のし・配達希望など）
export function notesOf(order) {
  const out = [];
  if (order.note?.trim()) out.push(order.note.trim());
  for (const kv of order.customAttributes || []) if (kv.value) out.push(`${kv.key}：${kv.value}`);
  for (const li of shipItems(order)) if (/のしあり/.test(li.variantTitle || '')) out.push('のしあり');
  if (order.shippingLine?.title && !/基本送料|送料無料/.test(order.shippingLine.title)) out.push(`配送方法：${order.shippingLine.title}`);
  return out;
}
