# 商品メタフィールドの定義（namespace: `tea`）

Shopify管理画面 →「設定」→「カスタムデータ」→「商品」で、次の項目を作ります。
文字の項目は「Translate & Adapt」で en / fr / de / zh-TW に翻訳できます。数字の項目は翻訳しなくてよく、°F・oz・fl oz は `tea-spec.liquid` が自動で計算します。

| キー | 型 | 例（英語で入れる値） | 必須度 |
|---|---|---|---|
| `origin` | 1行テキスト | Tsuge, Nara — Yamato highlands | ★★★ |
| `elevation_m` | 整数 | 470 | ★ |
| `producer` | 1行テキスト | Yusando (Ryotaro Isozaki) | ★★ |
| `cultivar` | 1行テキストのリスト | Yabukita / Zairai (native seedling) | ★★★ |
| `harvest` | 1行テキスト | First flush (Ichibancha), May 2026 | ★★★ |
| `cultivation` | 1行テキスト | Natural farming: grown without pesticides or fertilizers since 2015 | ★★★ |
| `certification` | 1行テキスト | JAS Organic certified (Certifier: ○○) ※有機JASマーク付きの商品だけ | ★★★ |
| `shading` | 1行テキスト | Unshaded (full sun) / Shaded approx. 20 days | ★★ |
| `processing` | 1行テキスト | Steamed (Sencha) / Pan-fired (Kamairicha) / Stone-milled | ★★ |
| `matcha_use` | 1行テキスト | Usucha (thin tea), lattes | 抹茶のみ★★★ |
| `caffeine_level` | 整数 0–4 | 3（0=なし 1=とても少ない 2=少なめ 3=ふつう 4=多め。付け方は caffeine.md） | ★★★ |
| `caffeine_mg` | 整数 | 30（**検査した値がある商品だけ**。1杯あたりのmg） | ★ |
| `taste_umami` | 整数 1–5 | 3 | ★★★ |
| `taste_astringency` | 整数 1–5 | 2 | ★★★ |
| `taste_roast` | 整数 1–5 | 0（使わないときは空） | ★ |
| `brew_leaf_g` | 小数 | 4 | ★★★ |
| `brew_water_ml` | 整数 | 200 | ★★★ |
| `brew_temp_c` | 整数 | 80 | ★★★ |
| `brew_time_s` | 整数 | 60 | ★★★ |
| `brew_infusions` | 整数 | 3 | ★★ |
| `brew_note` | 複数行テキスト | Second infusion: hotter water, 15–20 s. Cold brew: 10 g in 500 ml, 3 h in the fridge. | ★★ |
| `net_weight_g` | 整数 | 80 | ★★★ |
| `ingredients` | 1行テキスト | Green tea (Camellia sinensis), Japan | ★★★ |
| `best_before` | 1行テキスト | 12 months from packing (unopened) | ★★ |
| `storage` | 複数行テキスト | Keep sealed, cool and away from light. Use within 1 month after opening. | ★★ |

## 味の指標の付け方（全商品で同じ基準にする）
- 旨味 5 = 玉露なみ、3 = 一般的な煎茶、1 = ほうじ茶・番茶
- 渋味 5 = 強い（高温で淹れた深い苦み）、1 = ほとんどない
- 焙煎感 は、ほうじ茶・釜炒り茶・番茶だけに入れる

## コレクションの絞り込み
`cultivar`・`cultivation`・`caffeine` は、Search & Discovery アプリでストアの絞り込み項目にできます。Yunomi は品種で絞り込めるようにしています。
