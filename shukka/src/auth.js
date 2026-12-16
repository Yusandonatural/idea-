// 合言葉でログイン。Cookie は APP_SECRET で署名する
const COOKIE = 'shukka';
const TTL = 30 * 24 * 3600; // 30日
const te = new TextEncoder();

const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

async function sign(secret, data) {
  if (!secret) throw new Error('APP_SECRET が設定されていません');
  const key = await crypto.subtle.importKey('raw', te.encode(`shukka-session:${secret}`), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64url(await crypto.subtle.sign('HMAC', key, te.encode(data)));
}

export function safeEqual(a, b) {
  const x = te.encode(String(a));
  const y = te.encode(String(b));
  let diff = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) diff |= (x[i] ?? 0) ^ (y[i] ?? 0);
  return diff === 0;
}

export async function login(env, password, now = Date.now()) {
  if (!env.ADMIN_PASSWORD) throw new Error('ADMIN_PASSWORD が設定されていません');
  if (!safeEqual(password ?? '', env.ADMIN_PASSWORD)) return null;
  const exp = Math.floor(now / 1000) + TTL;
  return `${COOKIE}=${exp}.${await sign(env.APP_SECRET, String(exp))}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${TTL}`;
}

export const logoutCookie = () => `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0`;

export async function loggedIn(req, env, now = Date.now()) {
  const m = (req.headers.get('cookie') || '').match(new RegExp(`(?:^|;\\s*)${COOKIE}=(\\d+)\\.([\\w-]+)`));
  if (!m || Number(m[1]) < now / 1000) return false;
  return safeEqual(await sign(env.APP_SECRET, m[1]), m[2]);
}

// 書き込み系は同じオリジンからのみ受け付ける
export function sameOrigin(req) {
  const origin = req.headers.get('origin');
  return !origin || origin === new URL(req.url).origin;
}
