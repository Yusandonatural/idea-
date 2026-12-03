# 悠三堂 海外向けストア：日本茶情報の競合調査と反映テンプレート

海外で日本茶を売っている主要サイトを調べ、悠三堂の商品ページとガイドページに載せるべき情報をまとめたものです。

> **調べ方の注意**：Web検索の結果（各ページの要約）をもとにしています。この作業環境から各サイトの本文を直接開くことはできなかったため、数字や規制の内容は**公開前にリンク先で最終確認**してください。

## 1. 競合の商品ページに載っている情報

| 項目 | 載せているサイト | 悠三堂の対応 |
|---|---|---|
| 産地（地域名まで） | Yunomi（静岡・藤枝）、Kettl（八女）、Sazen（和束・宇治田原） | `origin` |
| 生産者の名前 | Kettl（生産者名を最初に出す）、Yunomi（農家別のページ） | `producer` ＋農園ページ |
| 品種 | Kettl、Sazen、Yoshien（独）。Yunomi は品種で絞り込める | `cultivar` |
| 摘採の時期・年 | Yoshien（一番茶 2025年4月）、Kettl（生産年） | `harvest` |
| 標高 | Yoshien（160 m） | `elevation_m`（都祁は約470 mとされる・要確認） |
| 被覆の有無 | 一保堂（shade-grown）、Sazen（露地か被覆か） | `shading` |
| 旨味・渋味の説明 | 一保堂（"How does it taste?"） | `taste_*`（5段階） |
| 淹れ方（2つの単位） | Yunomi：3 g / 60 ml / 60 °C (140 °F) / 90秒。一保堂：210 mL (7 oz)・80 °C (176 °F) | `brew_*`（°F・ozは自動計算） |
| 2煎目以降 | Yoshien（2煎目以降は約75 °Cで15〜20秒） | `brew_note` |
| 認証ラベル | Yoshien（EU有機） | `certification`（有機JASマーク付きの商品だけ） |

**一番の差**：海外の上位サイトは「産地・品種・摘採・淹れ方」を**どの商品でも同じ形の表で出しています**。悠三堂は説明文の中に書いているため、比べにくい状態です。

## 2. 抹茶の「ceremonial grade」
- 一保堂：海外向けの売り文句として生まれた言葉で、日本では使わないとしています。濃茶・薄茶という**用途**で分けています。
- 一休：ceremonial・culinary のどちらにも、JASの基準・業界団体・検査・法的な定義がないとしています。
- Tezumi・Matcha.com：意味がない、または誤解を招く言葉としています。
- → 悠三堂は**用途（薄茶・濃茶・ラテ）＋摘採・被覆・品種・石臼挽き**で書きます。正直に書くこと自体が、自然栽培のブランドに合います。

## 3. 表示の規制（いちばん大事）
- **悠三堂は栽培の有機JAS認証を持っています**（2026-11 確認）。日米・日EUの同等性の取り決めで、米国・EUでも organic / bio と書けます。ただし**有機JASマークを付けた商品だけ**です。仕上げ・袋詰めの事業者の認証と、輸出ごとの証明書（米国はTM-11、EUはCOI）が必要です。
- 競合との差：「有機」だけの店は多いですが、「有機JAS＋無肥料（有機肥料も使わない）の自然栽培」はほとんど見当たりません。これを商品ページの最初に出します。
- **健康の効果は書かない**：EUでは緑茶・カテキンの体重や血糖への効果は認められていません。成分（カテキン・テアニン・カフェイン）の事実だけにします。
- **残留農薬**：EUや英国は、基準のない農薬を一律 0.01 mg/kg で判断します。自然栽培は有利なので、検査結果があれば強みとして出せます。
- 具体的な言い方は `copy/claims-wording.md`（5言語）にまとめています。

## 4. 送料・関税の見せ方（参考）
| 店 | 送料無料ライン | 関税 |
|---|---|---|
| Sazen | 150ドル（200ドルから引き下げ）＋試飲サンプル | 米国の制度変更をブログで説明 |
| 一休 | 150ドル / 150ユーロ | FedExは関税込み（DDP）、DHLは受取人払い（DDU） |
| 響庵 | 通常便50ドル・速達150ドルの2段階 | 関税の案内あり |
| Yunomi | — | 米国向けは関税を別の行で表示し、合計に含める |

- 米国：少額の荷物の関税免除（de minimis）は2025年8月に終了しました。一休によると、お茶は2025年11月13日から米国の特別関税の対象外です。
- EU：2026年7月から150ユーロ以下の免税が終わり、1品目ごとに手数料がかかる可能性があります（日本のShopify店の告知による・要確認）。

## 5. ガイドページ（教育コンテンツ）
競合の作り方：一保堂はお茶の種類別・淹れ方別（温かい・冷たい・水出し）に分けて、すべて2つの単位で数字を出し、ガイドから商品ページへリンクしています。

悠三堂で作るページ（各言語）：
1. **Brewing Guide**（`/pages/brewing-guide`）：種類ごとの基本の数字の表、水出し、急須がない場合の淹れ方。仕様表からリンクします。
2. **Types of Japanese Tea**：煎茶・抹茶・ほうじ茶・釜炒り茶・紅茶・烏龍茶・白茶・番茶。悠三堂の商品へのリンク付き。
3. **Natural Farming at Yusando**：無農薬・無肥料（2015年から）、有機JAS認証を持ちながら有機肥料も使わない理由、畑の写真。響庵が「自然栽培・有機・慣行栽培」を比べたページを参考にします。
4. **Yamato Tea & Tsuge**：大和茶は奈良県北部の大和高原など（標高200〜500 m）で育ち、806年に空海が唐から種を持ち帰ったのが始まりとされます（農水省の英語ページ）。都祁の標高と気候。
5. **About Matcha Grades**：上の2の内容。

## 6. 進める順番
| 順 | やること | 担当 |
|---|---|---|
| 1 | 有機JASマーク付きの商品・認証機関名・仕上げ/袋詰めの認証の有無を確認する | 代表 |
| 2 | 説明文から "organic"・健康効果の表現を探して直す | Claude（Shopify接続後） |
| 3 | メタフィールドを作り、主力10商品に値を入れる | 値は代表、登録はClaude |
| 4 | `tea-spec.liquid` をテーマに入れ、まずプレビューのテーマで確認 | Claude |
| 5 | 4言語に翻訳する（Translate & Adapt） | Claude → 代表が確認 |
| 6 | Brewing Guide と Natural Farming のページを作る | Claude |
| 7 | 残りのガイドページ、絞り込み（品種・カフェイン） | Claude |

## ファイル
- `tea-spec/tea-spec.liquid`：テーマのスニペット（仕様表）
- `tea-spec/locales/*.json`：表の見出し（ja / en / fr / de / zh-TW）
- `tea-spec/metafields.md`：メタフィールドの定義と、味の5段階の付け方
- `tea-spec/preview.html`：英語版の見え方の見本
- `copy/claims-wording.md`：使ってよい表現・避ける表現

## 出典（検索結果で確認）
- 一保堂 FAQ（ceremonial grade）https://ippodotea.com/blogs/frequently-asked-questions/is-ippodos-matcha-ceremonial-grade
- 一保堂 淹れ方 https://ippodotea.com/blogs/recipes-to-brew-japanese-tea ／ 玉露 https://ippodotea.com/products/ippoen
- 一休 ceremonial vs culinary https://shop.ikkyu-tea.com/blogs/around-the-cup/ceremonial-vs-culinary-matcha ／ 送料 https://shop.ikkyu-tea.com/pages/shipping-returns
- Tezumi https://www.tezumi.com/blogs/tezumi-insights/why-ceremonial-grade-is-meaningless
- Matcha.com https://matcha.com/blogs/news/why-ceremonial-grade-meaningless-and-even-misleading-2019
- Yunomi 商品例 https://yunomi.life/collections/japanese-shincha-green-tea/products/ayumi-farms-cyittorattu-sencha-that-laughs-with-the-mountains ／ 関税 https://yunomi.life/blogs/captains-log/incorporating-tariff-duties-taxes-and-customs-fees-into-pricing ／ 自然栽培の例 https://yunomi.life/collections/okada-tea-farm
- Kettl https://kettl.co/products/miyabi-sencha
- Yoshien https://www.yoshien.com/en/sencha-hioki-yutakamidori-organic.html
- Sazen https://sazentea.com/en/products/p1383-wazuka-sencha-hoshun.html ／ https://www.sazentea.com/en/blog/owners-blog/changes-in-the-u-s-a-tariffs.html
- 響庵 送料 https://www.hibiki-an.com/contents.php/cnID/29 ／ 栽培方法 https://www.hibiki-an.com/contents.php/cnID/19
- USDA 有機表示 https://www.ams.usda.gov/rules-regulations/organic/labeling ／ 日米同等性 https://www.ams.usda.gov/services/organic-certification/international-trade/japan
- 農水省 日EU同等性 https://www.maff.go.jp/e/policies/standard/jas/specific/attach/pdf/Organic_equivalency-21.pdf
- JETRO 緑茶EU輸出 https://www.jetro.go.jp/world/europe/eu/foods/exportguide/greentea.html
- EFSA 緑茶の健康強調表示 https://www.efsa.europa.eu/en/efsajournal/pub/1791
- 農水省 大和茶 https://traditional-foods.maff.go.jp/en/menu/yamatocha
- 奈良市 大和茶 https://www.city.nara.lg.jp/narajikan/en/introduction/yamatocha/index.html
- Ichimonji EU配送の変更 https://global.ichimonji.co.jp/blogs/news/eu-shipping-reform-changes-2026

## 淹れ方ガイドページ（`pages/brewing-guide/`）
- Shopifyの固定ページ（handle: `brewing-guide`）の本文です。日本語の本文で作り、en / fr / de / zh-TW は翻訳として登録します。
- 数字や文言を直すときは `build.py` の `TEAS`・`TEXT` を直して `python3 build.py` を実行します（°F・fl oz は自動計算）。
- 確認用：`preview.html`（言語をタブで切り替え）
- 数字は一般的な目安です。悠三堂のお茶に合わせて、代表の確認後に直してください（とくに、はなばんちゃ・白茶・和紅茶）。
