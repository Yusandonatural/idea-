// 出荷アプリ：Shopify の未発送注文 → 送り状CSV → 追跡番号の登録と発送通知
import STATIC from './static.gen.js';
import { loggedIn, login, logoutCookie, sameOrigin } from './auth.js';
import { fulfillOne, listOrders, shopName } from './shopify.js';

const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers } });
const fail = (message, status = 400) => json({ error: message }, status);

const SECURITY = {
  'x-robots-tag': 'noindex, nofollow',
  'x-content-type-options': 'nosniff',
  'x-frame-options': 'DENY',
  'referrer-policy': 'no-referrer',
  'content-security-policy': "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'",
};

const senderOf = (env) => ({
  name: env.SENDER_NAME || '', zip: env.SENDER_ZIP || '', address1: env.SENDER_ADDRESS1 || '', address2: env.SENDER_ADDRESS2 || '',
  phone: env.SENDER_PHONE || '', sagawaPhone: env.SAGAWA_SENDER_PHONE || '', sagawaSeal1: env.SAGAWA_SEAL1 || '',
  b2BillingCode: env.B2_BILLING_CODE || '', b2BillingBranch: env.B2_BILLING_BRANCH || '', b2FareNo: env.B2_FARE_NO || '',
});

const MAX_FULFILL = 15; // 1回の呼び出しで登録する件数（Workers の外部通信の上限に収める）

async function api(req, env, url) {
  const path = url.pathname;
  const post = req.method === 'POST';
  if (post && !sameOrigin(req)) return fail('別のサイトからの操作は受け付けません', 403);

  if (path === '/api/login' && post) {
    const body = await req.json().catch(() => ({}));
    const cookie = await login(env, body.password);
    if (!cookie) {
      await new Promise((r) => setTimeout(r, 800)); // 総当たりを遅くする
      return fail('合言葉がちがいます', 401);
    }
    return json({ ok: true }, 200, { 'set-cookie': cookie });
  }
  if (path === '/api/logout' && post) return json({ ok: true }, 200, { 'set-cookie': logoutCookie() });

  if (!(await loggedIn(req, env))) return fail('ログインしてください', 401);

  if (path === '/api/config' && req.method === 'GET') {
    let shop = null;
    let shopError = null;
    try { shop = await shopName(env); } catch (e) { shopError = e.message; }
    return json({ sender: senderOf(env), shop, shopError });
  }
  if (path === '/api/orders' && req.method === 'GET') {
    const days = Math.min(Math.max(Number(url.searchParams.get('days')) || 7, 1), 60);
    return json(await listOrders(env, days));
  }
  if (path === '/api/fulfill' && post) {
    const body = await req.json().catch(() => ({}));
    const items = Array.isArray(body.items) ? body.items : [];
    if (!items.length) return fail('登録する注文がありません');
    if (items.length > MAX_FULFILL) return fail(`1回に登録できるのは${MAX_FULFILL}件までです`);
    if (new Set(items.map((i) => i.id)).size !== items.length) return fail('同じ注文が2回入っています');
    const results = [];
    for (const it of items) results.push(await fulfillOne(env, { id: it.id, carrier: it.carrier, number: String(it.number ?? '') }, body.notify !== false));
    return json({ results });
  }
  return fail('見つかりません', 404);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    try {
      if (url.pathname.startsWith('/api/')) return await api(req, env, url);
      const file = STATIC[url.pathname === '/' ? '/index.html' : url.pathname];
      if (!file || (req.method !== 'GET' && req.method !== 'HEAD')) return new Response('Not found', { status: 404, headers: SECURITY });
      const headers = { 'content-type': file.type, etag: file.etag, 'cache-control': 'no-cache', ...SECURITY };
      if (req.headers.get('if-none-match') === file.etag) return new Response(null, { status: 304, headers });
      return new Response(req.method === 'HEAD' ? null : file.body, { headers });
    } catch (e) {
      console.error(e);
      return fail(e.message || 'サーバーでエラーが起きました', 500);
    }
  },
};
