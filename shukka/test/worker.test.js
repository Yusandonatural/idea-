// Worker を通しで動かす（Shopify は作りものに差し替える）
import test from 'node:test';
import assert from 'node:assert/strict';
import { writeFileSync, existsSync } from 'node:fs';
import { order } from './fixtures.js';

const gen = new URL('../src/static.gen.js', import.meta.url);
if (!existsSync(gen)) writeFileSync(gen, 'export default { "/index.html": { type: "text/html", etag: "\\"x\\"", body: "<html></html>" } };\n');
const { default: worker } = await import('../src/index.js');

const env = { ADMIN_PASSWORD: 'ochaocha', APP_SECRET: 'secret-secret', SHOPIFY_SHOP: 'test.myshopify.com', SHOPIFY_ACCESS_TOKEN: 'shpat_test', SENDER_NAME: '悠三堂' };
const call = (path, { body, cookie, origin } = {}) => worker.fetch(new Request(`https://shukka.test${path}`, {
  method: body ? 'POST' : 'GET',
  headers: { ...(cookie ? { cookie } : {}), ...(origin ? { origin } : {}), ...(body ? { 'content-type': 'application/json' } : {}) },
  body: body ? JSON.stringify(body) : undefined,
}), env);

// Shopify の代わり：注文の状態を持っていて、発送の登録を記録する
function fakeShopify(state) {
  const calls = [];
  globalThis.fetch = async (url, init) => {
    const { query, variables } = JSON.parse(init.body);
    calls.push({ url: String(url), token: init.headers['x-shopify-access-token'], query, variables });
    const reply = (data) => new Response(JSON.stringify({ data }), { status: 200 });
    if (query.includes('orders(')) return reply({ orders: { pageInfo: { hasNextPage: false, endCursor: null }, nodes: state.orders.map((o) => ({ ...o, lineItems: { nodes: o.lineItems } })) } });
    if (query.includes('order(id')) return reply({ order: state.fo[variables.id] ?? null });
    if (query.includes('fulfillmentCreate')) {
      if (state.userError) return reply({ fulfillmentCreate: { fulfillment: null, userErrors: [{ field: null, message: state.userError }] } });
      return reply({ fulfillmentCreate: { fulfillment: { id: 'gid://shopify/Fulfillment/1', status: 'SUCCESS', trackingInfo: [] }, userErrors: [] } });
    }
    return reply({ shop: { name: 'テスト店', myshopifyDomain: 'test.myshopify.com' } });
  };
  return calls;
}
const fo = (name, status, actions) => ({ id: 'x', name, displayFulfillmentStatus: status, cancelledAt: null, fulfillmentOrders: { nodes: [{ id: `gid://shopify/FulfillmentOrder/${name.slice(1)}`, status: 'OPEN', supportedActions: actions.map((action) => ({ action })) }] } });

async function loginCookie() {
  const res = await call('/api/login', { body: { password: 'ochaocha' } });
  assert.equal(res.status, 200);
  return res.headers.get('set-cookie').split(';')[0];
}

test('ログインしないと注文は見えない。合言葉ちがいは通さない', async () => {
  assert.equal((await call('/api/orders')).status, 401);
  assert.equal((await call('/api/login', { body: { password: 'chigau' } })).status, 401);
  assert.equal((await call('/api/orders', { cookie: 'shukka=9999999999.nisemono' })).status, 401);
  assert.equal((await call('/api/login', { body: { password: 'ochaocha' }, origin: 'https://evil.example' })).status, 403);
  const page = await call('/');
  assert.equal(page.status, 200);
  assert.equal(page.headers.get('x-robots-tag'), 'noindex, nofollow');
});

test('未発送の注文を取ってくる', async () => {
  const cookie = await loginCookie();
  const calls = fakeShopify({ orders: [order(), order()] });
  const res = await call('/api/orders?days=3', { cookie });
  const d = await res.json();
  assert.equal(d.orders.length, 2);
  assert.ok(Array.isArray(d.orders[0].lineItems));
  assert.equal(calls[0].token, 'shpat_test');
  assert.match(calls[0].url, /^https:\/\/test\.myshopify\.com\/admin\/api\/2026-10\/graphql\.json$/);
  assert.match(calls[0].variables.q, /^fulfillment_status:unfulfilled status:open created_at:>='\d{4}-\d\d-\d\dT00:00:00\+09:00'$/);
});

test('発送の登録：発送できる注文だけ、追跡番号つきで登録する', async () => {
  const cookie = await loginCookie();
  const a = 'gid://shopify/Order/1';
  const b = 'gid://shopify/Order/2';
  const calls = fakeShopify({ fo: { [a]: fo('#7001', 'UNFULFILLED', ['CREATE_FULFILLMENT', 'HOLD']), [b]: fo('#7002', 'FULFILLED', []) } });
  const res = await call('/api/fulfill', { cookie, body: { notify: true, items: [
    { id: a, carrier: 'yamato', number: '123456789012' },
    { id: b, carrier: 'sagawa', number: '400011112222' },
    { id: 'gid://shopify/Order/3', carrier: 'yamato', number: '123' },
    { id: 'gid://shopify/Order/4', carrier: 'clickpost', number: '600011112222' },
  ] } });
  const { results } = await res.json();
  assert.deepEqual(results.map((r) => r.ok), [true, false, false, false]);
  assert.match(results[1].error, /すでに発送済み/);
  assert.match(results[2].error, /12桁/);
  assert.match(results[3].error, /見つかりません/);
  const creates = calls.filter((c) => c.query.includes('fulfillmentCreate'));
  assert.equal(creates.length, 1);
  assert.deepEqual(creates[0].variables.fulfillment, {
    lineItemsByFulfillmentOrder: [{ fulfillmentOrderId: 'gid://shopify/FulfillmentOrder/7001' }],
    notifyCustomer: true,
    trackingInfo: { company: 'ヤマト運輸', number: '123456789012', url: 'https://toi.kuronekoyamato.co.jp/cgi-bin/tneko?number=123456789012' },
  });
});

test('発送の登録：Shopify が断ったらその理由を返す。メールなしも選べる', async () => {
  const cookie = await loginCookie();
  const a = 'gid://shopify/Order/1';
  const calls = fakeShopify({ fo: { [a]: fo('#7001', 'UNFULFILLED', ['CREATE_FULFILLMENT']) }, userError: 'だめです' });
  const res = await call('/api/fulfill', { cookie, body: { notify: false, items: [{ id: a, carrier: 'clickpost', number: '600011112222' }] } });
  const { results } = await res.json();
  assert.equal(results[0].ok, false);
  assert.equal(results[0].error, 'だめです');
  assert.equal(calls.at(-1).variables.fulfillment.notifyCustomer, false);
  assert.equal(calls.at(-1).variables.fulfillment.trackingInfo.company, '日本郵便');
  assert.equal((await call('/api/fulfill', { cookie, body: { items: [{ id: a, carrier: 'yamato', number: '1' }, { id: a, carrier: 'yamato', number: '2' }] } })).status, 400);
});
