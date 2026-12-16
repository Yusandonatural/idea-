// Shift_JIS（cp932）の書き出しと、CSVの読み込み。
// ブラウザには Shift_JIS の「書き出し」がないので、読み込み用の TextDecoder を全部の2バイト文字に
// 当てて逆引き表を作る。
let table;

function build() {
  const dec = new TextDecoder('shift_jis', { fatal: true });
  table = new Map();
  const put = (bytes) => {
    try {
      const ch = dec.decode(new Uint8Array(bytes));
      if ([...ch].length === 1 && !table.has(ch)) table.set(ch, bytes);
    } catch { /* 割り当てのない番号 */ }
  };
  for (let b = 0xa1; b <= 0xdf; b++) put([b]); // 半角カナ
  for (let hi = 0x81; hi <= 0xfc; hi++) {
    if (hi >= 0xa0 && hi <= 0xdf) continue;
    for (let lo = 0x40; lo <= 0xfc; lo++) if (lo !== 0x7f) put([hi, lo]);
  }
  // 見た目が同じで番号だけ違う文字（Mac や iPhone で入力されやすい）を寄せる
  for (const [from, to] of [['〜', '～'], ['−', '－'], ['—', '―'], ['‖', '∥'], ['¢', '￠'], ['£', '￡'], ['¬', '￢'], [' ', ' '], ['¥', '\\']]) {
    if (!table.has(from) && (table.has(to) || to.charCodeAt(0) < 0x80)) table.set(from, table.get(to) || [to.charCodeAt(0)]);
  }
}

// → { bytes: Uint8Array, bad: 書き出せなかった文字の一覧 }。書き出せない文字は「?」にする
export function encodeSjis(text) {
  if (!table) build();
  const out = [];
  const bad = new Set();
  for (const ch of String(text).normalize('NFC')) {
    const code = ch.codePointAt(0);
    if (code < 0x80) out.push(code);
    else if (table.has(ch)) out.push(...table.get(ch));
    else {
      bad.add(ch);
      out.push(0x3f);
    }
  }
  return { bytes: new Uint8Array(out), bad: [...bad] };
}

// Shift_JIS で書き出せない文字を返す
export function unencodable(text) {
  return encodeSjis(text).bad;
}

// CSVファイルの中身を文字にする：UTF-8 として正しければ UTF-8、だめなら Shift_JIS
export function decodeBytes(buf) {
  const bytes = buf instanceof Uint8Array ? buf : new Uint8Array(buf);
  try {
    return new TextDecoder('utf-8', { fatal: true }).decode(bytes).replace(/^﻿/, '');
  } catch {
    return new TextDecoder('shift_jis').decode(bytes);
  }
}

// 表 → CSV 文字列（CRLF。カンマ・改行・" を含む値は " で囲む）
export function toCsv(rows) {
  const cell = (v) => {
    const s = String(v ?? '');
    return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  return rows.map((r) => r.map(cell).join(',')).join('\r\n') + '\r\n';
}

// CSV 文字列 → 表
export function parseCsv(text) {
  const rows = [];
  let row = [];
  let cur = '';
  let quoted = false;
  const s = String(text);
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (quoted) {
      if (ch === '"' && s[i + 1] === '"') { cur += '"'; i++; }
      else if (ch === '"') quoted = false;
      else cur += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ',') { row.push(cur); cur = ''; }
    else if (ch === '\n' || ch === '\r') {
      if (ch === '\r' && s[i + 1] === '\n') i++;
      row.push(cur); cur = '';
      rows.push(row); row = [];
    } else cur += ch;
  }
  if (cur !== '' || row.length) { row.push(cur); rows.push(row); }
  return rows.filter((r) => r.some((c) => c.trim() !== ''));
}
