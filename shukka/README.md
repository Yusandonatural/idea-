# 出荷（shukka）

Shopify の未発送注文 → 送り状CSV（ヤマト B2クラウド／クリックポスト／佐川 e飛伝）→ 追跡番号の登録と発送通知メール、を1つの画面で行う悠三堂用のツール。

1. **注文を選ぶ**：直近（3〜60日）の未発送注文を一覧。配送手段の案が出るので、ちがうものだけ選び直す
2. **送り状CSVを作る**：配送手段ごとのCSVをダウンロードして、B2クラウドなどに取り込んで印刷する
3. **追跡番号を入れて発送通知**：B2クラウドの「発行済みデータ」CSVなどを読み込む（または貼り付ける）と注文番号で突き合わせる。確かめて押すと Shopify が発送済みになり、お客様に追跡番号つきの発送通知メールが届く

## 決まりごと

- **出荷対象**：支払い済み／郵便振替（後払い）／代引き。それ以外の未入金・海外あては「要確認」に出すだけで、選べない
- **配送手段の案**（`public/rules.js`）
  - 代引きは必ず佐川（代引き）
  - クリックポストに入る量：リーフ5袋／ティーバッグ 2g×10P 5袋／袋入り抹茶5袋／お試し 2g×2P 20個。混ざるときは割合の合計が100%まで
  - それ以外（30P・50P の大袋、缶、ギフト・セット、コーヒー、米、日本酒 など）はヤマト宅急便。宅急便コンパクト・クール・お届け日時は画面で選ぶ
- **送り状CSV**（`public/labels.js`）
  - ヤマト：Shift_JIS・見出しあり。お客様管理番号＝注文番号。住所は全角32字で切り、あふれた分は建物名へ
  - クリックポスト：Shift_JIS・8列・住所は1行20字・1ファイル40件（超えたら分ける）・内容品「日本茶」
  - 佐川 e飛伝：UTF-8・74列。**代引金額と消費税は、その注文の Shopify の税込合計・消費税そのまま**
  - 郵便番号・電話がない、字数が超える、Shift_JIS にない文字がある、などはダウンロードの下に警告を出す
- **追跡番号**（`public/tracking.js`）：12桁の数字だけ受け付ける。見つからない注文・同じ番号が2件・桁ちがいは登録せずに理由を出す（推測では割り当てない）
- **発送の登録**（`src/shopify.js`）：押した時点の状態を Shopify から取り直し、すでに発送済みの注文には何もしない

画面で選んだ配送手段と入れた追跡番号は、その端末のブラウザに覚えている（送り状を印刷して戻ってきても残る）。データベースは使わない。

## まだ確かめていないこと

- **B2クラウドの列**：`YAMATO_HEADER` は基本レイアウトの並びで作ってある。初回に B2クラウドの「外部データから発行」で取り込んで、項目がずれないか確かめる（ずれたら `public/labels.js` の並びを直す）
- 実際の Shopify への発送登録は、テストでは作りものの Shopify で確かめただけ。最初の1件は「発送通知メールを送る」を外して試すと安心
- 納品書・納品書兼請求書のPDFは、このアプリでは作らない

## 公開する（初回だけ）

Shopify 側で、次の権限を持つアプリを作る：`read_orders`、`read_products`、`read_inventory`、`read_merchant_managed_fulfillment_orders`、`write_merchant_managed_fulfillment_orders`

```bash
cd shukka
npm install
npx wrangler login
npx wrangler secret put ADMIN_PASSWORD        # 画面に入る合言葉（長めに）
npx wrangler secret put APP_SECRET            # 長いランダム文字列（例: openssl rand -base64 32）
npx wrangler secret put SHOPIFY_ACCESS_TOKEN  # shpat_… のトークン
# トークンではなく Dev Dashboard のアプリを使うときは、代わりにこの2つ
# npx wrangler secret put SHOPIFY_CLIENT_ID
# npx wrangler secret put SHOPIFY_CLIENT_SECRET
npm run deploy
```

`wrangler.toml` の `SHOPIFY_SHOP` にストアのドメイン（`xxxx.myshopify.com`）を書く。ご依頼主の住所・電話、B2クラウドの請求先顧客コードも `wrangler.toml` の `[vars]`。

お客様の名前と住所を扱うので、合言葉は長くして、URL は人に教えない。検索エンジンには載せない設定にしてある。

## 仕組み

```
ブラウザ（public/）──► Cloudflare Worker（src/）──► Shopify Admin API
   CSVを作る・読む           ログイン／注文の読み取り／発送の登録
```

| ファイル | 役割 |
|---|---|
| `src/index.js` | 画面の配信と API（`/api/orders`・`/api/fulfill` など） |
| `src/shopify.js` | 注文の取得、発送の登録（`fulfillmentCreate`） |
| `src/auth.js` | 合言葉でログイン（署名つき Cookie） |
| `public/rules.js` | 出荷対象の判定、配送手段の案 |
| `public/labels.js` | 送り状CSV 3種 |
| `public/sjis.js` | Shift_JIS の書き出し、CSV の読み書き |
| `public/tracking.js` | 追跡番号の読み取りと突き合わせ |
| `public/jp.js` | 住所・電話・郵便番号・字数 |

## テスト

```bash
npm test
```
