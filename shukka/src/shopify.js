// Shopify Admin API（GraphQL）。注文の読み取りと、発送の登録
import { TRACK_URL, validNumber } from '../public/tracking.js';
import { CARRIERS } from '../public/rules.js';

const shopHost = (env) => String(env.SHOPIFY_SHOP || '').trim().replace(/^https?:\/\//, '').replace(/\/.*$/, '');

// トークン：SHOPIFY_ACCESS_TOKEN があればそれを、なければ CLIENT_ID / CLIENT_SECRET で取りにいく（24時間で切れるので覚えておく）
let cached = { token: '', until: 0, id: '' };
async function accessToken(env) {
  if (env.SHOPIFY_ACCESS_TOKEN) return env.SHOPIFY_ACCESS_TOKEN;
  if (!env.SHOPIFY_CLIENT_ID || !env.SHOPIFY_CLIENT_SECRET) throw new Error('Shopify の鍵が設定されていません（SHOPIFY_ACCESS_TOKEN、または SHOPIFY_CLIENT_ID と SHOPIFY_CLIENT_SECRET）');
  if (cached.token && cached.id === env.SHOPIFY_CLIENT_ID && cached.until > Date.now() + 60_000) return cached.token;
  const res = await fetch(`https://${shopHost(env)}/admin/oauth/access_token`, {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'client_credentials', client_id: env.SHOPIFY_CLIENT_ID, client_secret: env.SHOPIFY_CLIENT_SECRET }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || !data.access_token) throw new Error(`Shopify のトークンを取れませんでした（${res.status} ${data.error_description || data.error || ''}）`);
  cached = { token: data.access_token, until: Date.now() + (Number(data.expires_in) || 3600) * 1000, id: env.SHOPIFY_CLIENT_ID };
  return cached.token;
}

export async function gql(env, query, variables) {
  if (!shopHost(env)) throw new Error('SHOPIFY_SHOP（xxxx.myshopify.com）が設定されていません');
  const res = await fetch(`https://${shopHost(env)}/admin/api/${env.SHOPIFY_API_VERSION || '2026-10'}/graphql.json`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-shopify-access-token': await accessToken(env) },
    body: JSON.stringify({ query, variables }),
  });
  const text = await res.text();
  let data;
  try { data = JSON.parse(text); } catch { data = {}; }
  if (res.status === 401 || res.status === 403) cached = { token: '', until: 0, id: '' };
  if (!res.ok) throw new Error(`Shopify ${res.status} ${typeof data.errors === 'string' ? data.errors : text.slice(0, 200)}`);
  if (data.errors?.length) throw new Error(data.errors.map((e) => e.message).join(' / '));
  return data.data;
}

const ORDERS = `query Orders($after: String, $q: String!) {
  orders(first: 50, after: $after, sortKey: CREATED_AT, reverse: true, query: $q) {
    pageInfo { hasNextPage endCursor }
    nodes {
      id name createdAt note customAttributes { key value }
      displayFinancialStatus displayFulfillmentStatus paymentGatewayNames
      shippingLine { title }
      shippingAddress { name company address1 address2 city province provinceCode zip countryCodeV2 phone }
      billingAddress { phone }
      phone
      lineItems(first: 50) { nodes { title variantTitle quantity requiresShipping
        variant { inventoryItem { measurement { weight { value unit } } } } } }
      totalPriceSet { shopMoney { amount } }
      totalTaxSet { shopMoney { amount } }
    }
  }
}`;

const MAX_PAGES = 6; // 300件まで

// 未発送の注文。days 日前から今日まで（古い未発送は触らない）
export async function listOrders(env, days, now = Date.now()) {
  const since = new Date(now + 9 * 3600 * 1000 - days * 86400 * 1000).toISOString().slice(0, 10);
  const q = `fulfillment_status:unfulfilled status:open created_at:>='${since}T00:00:00+09:00'`;
  const orders = [];
  let after = null;
  let more = false;
  for (let page = 0; page < MAX_PAGES; page++) {
    const d = await gql(env, ORDERS, { after, q });
    for (const n of d.orders.nodes) orders.push({ ...n, lineItems: n.lineItems.nodes });
    more = d.orders.pageInfo.hasNextPage;
    if (!more) break;
    after = d.orders.pageInfo.endCursor;
  }
  return { orders, since, more };
}

const ORDER_FO = `query OrderFO($id: ID!) {
  order(id: $id) { id name displayFulfillmentStatus cancelledAt
    fulfillmentOrders(first: 20) { nodes { id status supportedActions { action } } } }
}`;
const CREATE = `mutation Fulfill($fulfillment: FulfillmentInput!) {
  fulfillmentCreate(fulfillment: $fulfillment) {
    fulfillment { id status trackingInfo { number url company } }
    userErrors { field message }
  }
}`;

// 1件ずつ：いまの状態を取り直し、まだ発送できるものだけ追跡番号つきで発送済みにする（お客様へ発送通知メール）
export async function fulfillOne(env, { id, carrier, number }, notify) {
  if (!/^gid:\/\/shopify\/Order\/\d+$/.test(String(id))) return { id, ok: false, error: '注文の指定が不正です' };
  if (!TRACK_URL[carrier]) return { id, ok: false, error: '配送会社の指定が不正です' };
  if (!validNumber(String(number))) return { id, ok: false, error: '追跡番号が12桁ではありません' };
  try {
    const { order } = await gql(env, ORDER_FO, { id });
    if (!order) return { id, ok: false, error: '注文が見つかりません' };
    const base = { id, name: order.name };
    if (order.cancelledAt) return { ...base, ok: false, error: 'キャンセルされた注文です' };
    const open = order.fulfillmentOrders.nodes.filter((fo) => fo.supportedActions.some((a) => a.action === 'CREATE_FULFILLMENT'));
    if (!open.length) {
      return { ...base, ok: false, skipped: true, error: order.displayFulfillmentStatus === 'FULFILLED' ? 'すでに発送済みです（何もしていません）' : `いまは発送にできません（状態：${order.displayFulfillmentStatus}）` };
    }
    const d = await gql(env, CREATE, {
      fulfillment: {
        lineItemsByFulfillmentOrder: open.map((fo) => ({ fulfillmentOrderId: fo.id })),
        notifyCustomer: notify,
        trackingInfo: { company: CARRIERS[carrier].company, number, url: TRACK_URL[carrier](number) },
      },
    });
    const errs = d.fulfillmentCreate.userErrors;
    if (errs.length) return { ...base, ok: false, error: errs.map((e) => e.message).join(' / ') };
    return { ...base, ok: true, number, company: CARRIERS[carrier].company, status: d.fulfillmentCreate.fulfillment?.status };
  } catch (e) {
    // 通信が途中で切れたときは、登録できたかどうか分からない。もう一度押す前に Shopify で確かめてもらう
    return { id, ok: false, error: `${e.message}（登録できたか分からないときは、もう一度読み込んで確かめてください）` };
  }
}

export async function shopName(env) {
  const d = await gql(env, '{ shop { name myshopifyDomain } }');
  return d.shop;
}
