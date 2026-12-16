import test from 'node:test';
import assert from 'node:assert/strict';
import { cutWidth, normPhone, normZip, splitAddress, todayJst, width } from '../public/jp.js';
import { clickpostShare, shipStatus, suggest } from '../public/rules.js';
import { buildClickpost, buildSagawa, buildYamato, CLICKPOST_HEADER, SAGAWA_HEADER, YAMATO_HEADER } from '../public/labels.js';
import { decodeBytes, encodeSjis, parseCsv, toCsv } from '../public/sjis.js';
import { match, readCsv, readText } from '../public/tracking.js';
import { item, order, sender } from './fixtures.js';

test('電話と郵便番号をそろえる', () => {
  assert.equal(normPhone('+819012345678'), '09012345678');
  assert.equal(normPhone('+81 748-82-3191'), '0748823191');
  assert.equal(normPhone('０９０－１２３４－５６７８'), '09012345678');
  assert.equal(normZip('632-0102'), '6320102');
  assert.equal(normZip('〒６３２－０１０２'), '6320102');
  assert.equal(normZip('632-01'), '');
});

test('住所：都道府県を二重に付けない', () => {
  assert.deepEqual(splitAddress({ provinceCode: 'JP-29', city: '奈良市', address1: '上深川町1', address2: '101' }), { pref: '奈良県', town: '奈良市上深川町1', building: '101' });
  // address1 が都道府県から書いてある
  assert.deepEqual(splitAddress({ provinceCode: 'JP-40', city: '桂川町', address1: '福岡県嘉穂郡桂川町吉隈1', address2: null }), { pref: '福岡県', town: '嘉穂郡桂川町吉隈1', building: '' });
  // 手動の注文：city に全部入っていて address1 が空
  assert.deepEqual(splitAddress({ provinceCode: 'JP-25', city: '甲賀市信楽町田代1-1', address1: '', address2: null }), { pref: '滋賀県', town: '甲賀市信楽町田代1-1', building: '' });
  // 番地欄に市から書いてある
  assert.equal(splitAddress({ provinceCode: 'JP-34', city: '広島市', address1: '広島市安佐北区可部1' }).town, '広島市安佐北区可部1');
});

test('全角1・半角0.5で数えて切る', () => {
  assert.equal(width('奈良市1-2'), 4.5);
  assert.deepEqual(cutWidth('あいうえお', 3), ['あいう', 'えお']);
  assert.equal(todayJst(Date.parse('2026-12-15T16:00:00Z')), '2026-12-16');
});

test('出荷対象の判定', () => {
  assert.equal(shipStatus(order()).ok, true);
  assert.equal(shipStatus(order({ displayFinancialStatus: 'PENDING', paymentGatewayNames: ['郵便振替'] })).ok, true);
  assert.equal(shipStatus(order({ displayFinancialStatus: 'PENDING', paymentGatewayNames: ['代引き'] })).pay, '代引き');
  assert.equal(shipStatus(order({ displayFinancialStatus: 'PENDING', paymentGatewayNames: [] })).ok, false);
  assert.equal(shipStatus(order({ shippingAddress: { countryCodeV2: 'US' } })).ok, false);
});

test('クリックポストに入る量', () => {
  assert.equal(clickpostShare(item('【自然栽培】喜八郎玄米茶リーフ 50g')), 1 / 5);
  assert.equal(clickpostShare(item('【自然栽培】清一郎煎茶ティーバッグお試し用　2g×2p')), 1 / 20);
  assert.equal(clickpostShare(item('【自然栽培】花鳥優茶 ティーバッグ 2g×10P　農薬肥料不使用')), 1 / 5);
  assert.equal(clickpostShare(item('【自然栽培】清一郎煎茶ティーバッグ', 1, 50, '2g×10p')), 1 / 5);
  assert.equal(clickpostShare(item('【自然栽培】清一郎煎茶ティーバッグ', 1, 90, '2g×30p')), null);
  assert.equal(clickpostShare(item('【自然栽培】宇治抹茶「悠々自適」 30g', 1, 60, '袋入り　30g')), 1 / 5);
  assert.equal(clickpostShare(item('【自然栽培】宇治抹茶「悠々自適」 30g', 1, 60, '缶入り　30g')), null);
  assert.equal(clickpostShare(item('【自然栽培】鳳次郎ほうじ茶ティーバッグ 4g×50P')), null);
  assert.equal(clickpostShare(item('自然栽培米 初霜（はつしも）玄米 5kg【送料無料】')), null);
  assert.equal(clickpostShare(item('悠三堂 リーフ３点セット　送料無料')), null);
});

test('配送手段の案', () => {
  const leaf = (q) => item('【自然栽培】清一郎煎茶　リーフ 40g', q);
  const trial = (q) => item('【自然栽培】清一郎煎茶ティーバッグお試し用　2g×2p', q);
  assert.equal(suggest(order({ lineItems: [leaf(5)] })).carrier, 'clickpost');
  assert.equal(suggest(order({ lineItems: [leaf(6)] })).carrier, 'yamato');
  assert.equal(suggest(order({ lineItems: [leaf(2), trial(10)] })).carrier, 'clickpost'); // 0.4 + 0.5
  assert.equal(suggest(order({ lineItems: [leaf(3), trial(10)] })).carrier, 'yamato'); // 0.6 + 0.5
  assert.equal(suggest(order({ lineItems: [leaf(1)], paymentGatewayNames: ['代引き'] })).carrier, 'sagawa');
});

test('Shift_JIS：書き出して読み戻すと元に戻る', () => {
  const text = '山田花子,奈良県奈良市上深川町１−２,ﾔﾏﾀﾞ,髙橋～①㈱\r\n';
  const { bytes, bad } = encodeSjis(text);
  assert.deepEqual(bad, []);
  assert.equal(new TextDecoder('shift_jis').decode(bytes), text.replace('−', '－'));
  assert.deepEqual(encodeSjis('𠮷野家 🍵').bad, ['𠮷', '🍵']);
  assert.deepEqual(parseCsv(toCsv([['a', 'b,c', 'd"e'], ['1', '', '3']])), [['a', 'b,c', 'd"e'], ['1', '', '3']]);
  assert.equal(decodeBytes(encodeSjis('伝票番号').bytes), '伝票番号');
  assert.equal(decodeBytes(new TextEncoder().encode('﻿伝票番号')), '伝票番号');
});

test('ヤマト B2クラウドのCSV', () => {
  const o = order({ lineItems: [item('【自然栽培】鳳次郎ほうじ茶ティーバッグ 4g×50P', 2), item('【自然栽培】清一郎煎茶　リーフ 40g', 1)] });
  const { rows, warnings } = buildYamato([{ order: o, carrier: 'yamato' }, { order: order({ shippingAddress: { name: '', company: '株式会社みどり' } }), carrier: 'compact', cool: '2', deliveryDate: '2026-12-20', time: '1416' }], { shipDate: '2026-12-16', sender });
  assert.deepEqual(warnings, []);
  assert.equal(rows.length, 3);
  assert.ok(rows.every((r) => r.length === YAMATO_HEADER.length));
  const get = (r, h) => r[YAMATO_HEADER.indexOf(h)];
  assert.equal(get(rows[1], 'お客様管理番号'), o.name.slice(1));
  assert.equal(get(rows[1], '送り状種類'), '0');
  assert.equal(get(rows[1], '出荷予定日'), '2026/12/16');
  assert.equal(get(rows[1], 'お届け先電話番号'), '09000000001');
  assert.equal(get(rows[1], 'お届け先郵便番号'), '6320102');
  assert.equal(get(rows[1], 'お届け先住所'), '奈良県奈良市上深川町1-2-3');
  assert.equal(get(rows[1], 'お届け先アパートマンション名'), 'みどりハイツ101');
  assert.equal(get(rows[1], 'お届け先名'), '山田花子');
  assert.equal(get(rows[1], '敬称'), '様');
  assert.equal(get(rows[1], '品名２'), '他2点');
  assert.equal(get(rows[1], 'ご依頼主住所'), '大阪府交野市天野が原町２丁目４７番１５号');
  assert.equal(get(rows[2], '送り状種類'), '8');
  assert.equal(get(rows[2], 'クール区分'), '2');
  assert.equal(get(rows[2], 'お届け予定日'), '2026/12/20');
  assert.equal(get(rows[2], '配達時間帯'), '1416');
  assert.equal(get(rows[2], 'お届け先名'), '株式会社みどり');
  assert.equal(get(rows[2], '敬称'), '御中');
});

test('ヤマト：足りない・長すぎるものは警告する', () => {
  const o = order({ shippingAddress: { zip: '123', phone: null, address2: 'とてもとてもとてもとてもとても長い建物の名前３０５号室' } });
  const { warnings } = buildYamato([{ order: o, carrier: 'yamato' }], { shipDate: '2026-12-16', sender });
  const msgs = warnings.map((w) => w.msg).join('\n');
  assert.match(msgs, /郵便番号/);
  assert.match(msgs, /電話番号/);
  assert.match(msgs, /建物名/);
});

test('クリックポストのCSV：1行20字で分ける', () => {
  const o = order({ shippingAddress: { address1: '上深川町一丁目二番地三号四五六七八九', address2: 'みどりハイツ101' } });
  const { rows, warnings } = buildClickpost([{ order: o }]);
  assert.deepEqual(warnings, []);
  assert.deepEqual(rows[0], CLICKPOST_HEADER);
  assert.deepEqual(rows[1], ['6320102', '山田花子', '様', '奈良県奈良市上深川町一丁目二番地三号四五', '六七八九', 'みどりハイツ101', '', '日本茶']);
});

test('佐川 e飛伝のCSV：代引金額は注文の税込合計そのまま', () => {
  const o = order({ paymentGatewayNames: ['代引き'], displayFinancialStatus: 'PENDING', totalPriceSet: { shopMoney: { amount: '4460.0' } }, totalTaxSet: { shopMoney: { amount: '330.0' } } });
  const { rows, warnings } = buildSagawa([{ order: o }], { sender });
  assert.deepEqual(warnings, []);
  assert.equal(rows[0].length, 74);
  assert.equal(rows[1].length, 74);
  const get = (h) => rows[1][SAGAWA_HEADER.indexOf(h)];
  assert.equal(get('代引金額'), '4460');
  assert.equal(get('消費税'), '330');
  assert.equal(get('お届け先郵便番号'), '632-0102');
  assert.equal(get('お届け先住所１'), '奈良県奈良市上深川町1-2-3');
  assert.equal(get('お届け先住所２'), 'みどりハイツ101');
  assert.equal(get('ご依頼主郵便番号'), '576-0034');
  assert.equal(get('指定シール１'), '010');
});

test('追跡番号：B2クラウドの発行済みCSVを注文に当てる', () => {
  const a = order();
  const b = order();
  const c = order();
  const csv = toCsv([
    ['お客様管理番号', '送り状種類', '伝票番号', 'お届け先名'],
    [a.name.slice(1), '0', '1234-5678-9012', '山田花子'],
    [b.name.slice(1), '0', '', '未発行'],
    ['9999', '0', '111122223333', '別の人'],
    [c.name.slice(1), '0', '12345', '短い'],
  ]);
  const r = readCsv(decodeBytes(encodeSjis(csv).bytes));
  assert.equal(r.carrier, 'yamato');
  const m = match(r.entries, [a, b, c]);
  assert.deepEqual(m.matched.map((x) => [x.order.name, x.carrier, x.number]), [[a.name, 'yamato', '123456789012']]);
  assert.equal(m.problems.length, 2);
});

test('追跡番号：佐川・クリックポスト・貼り付け', () => {
  const a = order();
  const b = order({ shippingAddress: { name: '佐藤 一郎', zip: '100-0001' } });
  const sagawa = readCsv(toCsv([['お客様管理番号', 'お問い合せ送り状No.'], [a.name.slice(1), '400011112222']]));
  assert.deepEqual(match(sagawa.entries, [a, b]).matched.map((x) => [x.carrier, x.number]), [['sagawa', '400011112222']]);
  const post = readCsv(toCsv([['お問い合わせ番号', 'お届け先氏名', 'お届け先郵便番号'], ['6000-1111-2222', '佐藤一郎 様', '1000001']]));
  assert.deepEqual(match(post.entries, [a, b]).matched.map((x) => [x.order.name, x.carrier]), [[b.name, 'clickpost']]);
  const text = readText(`${a.name} 1234-5678-9012\n${b.name.slice(1)}\t555566667777\nよくわからない行`);
  assert.equal(text.bad.length, 1);
  const m = match(text.entries, [a, b], (o) => (o === b ? 'clickpost' : 'compact'));
  assert.deepEqual(m.matched.map((x) => x.carrier), ['yamato', 'clickpost']);
  assert.equal(readCsv(toCsv([['名前', '住所'], ['a', 'b']])).error.includes('番号の列'), true);
});

test('追跡番号：同じ番号が2つの注文に付いたら、どちらも登録しない', () => {
  const a = order();
  const b = order();
  const m = match(readText(`${a.name} 123456789012\n${b.name} 123456789012`).entries, [a, b]);
  assert.equal(m.matched.length, 0);
  assert.equal(m.problems.length, 1);
});
