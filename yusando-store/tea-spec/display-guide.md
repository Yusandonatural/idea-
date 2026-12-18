# 産地・生産者・品種・摘採時期・被覆・淹れ方の表示ルール

## 1. ページのどこに出すか（2か所）

```
┌───────────────────────────────┐
│ 写真        │ 商品名                         │
│             │ 価格・カートに入れる           │
│             │ ① 要点の4行（ひと目で分かる）  │ ← カートボタンのすぐ下
│             │   Origin   Tsuge, Nara · 470 m  │    tea-summary.liquid
│             │   Cultiv.  JAS Organic · No fert│
│             │   Harvest  First flush, May 2026│
│             │   Caffeine ▮▮▮▯ Medium          │
├───────────────────────────────┤
│ 説明文（物語・味・飲む場面）                  │
│ ② Tea Details の表（全項目）                 │ ← tea-spec.liquid
│   産地 / 生産者 / 品種 / 摘採 / 栽培 / 認証  │
│   被覆 / 製法 / 味の5段階 / 淹れ方の数字     │
└───────────────────────────────┘
```

- ①は迷っている人に向けたもの：「どこの・どう育てた・いつの・カフェインは」の4つだけ出します。カフェインの付け方は `caffeine.md`。
- ②は比べたい人に向けたもの：全商品を同じ順番・同じ書き方にします（競合と比べやすくなります）。

## 2. 項目ごとの書き方

| 項目 | 書き方のルール | 英語の例 | よくない例 |
|---|---|---|---|
| 産地 | **町 → 県 → 地域**の順。海外の人は「奈良」を知らないので地域の説明を足す。標高は数字で | Tsuge, Nara — Yamato highlands · 470 m | Japan |
| 生産者 | 会社名＋人の名前。人の名前があると信頼につながる（Kettl は生産者を最初に出している） | Yusando — grown by Ryotaro Isozaki | Yusando Co., Ltd. |
| 品種 | 品種名をローマ字で。在来種は説明を足す。ブレンドは "Blend of ..." | Yabukita / Zairai (native seedling, not cloned) | Japanese tea |
| 摘採時期 | **何番茶＋年月**。一番茶は英語圏で通じる "First flush" を先に | First flush (Ichibancha), May 2026 | Spring |
| 被覆 | **かぶせたか・何日か**。露地は "full sun" と書くと伝わる | Shaded 20 days before harvest / Unshaded (full sun) | Kabuse |
| 淹れ方 | **5つの数字を同じ順番で**：茶葉 g → 湯 ml → 温度 ℃ → 時間 → 回数。°F・oz・fl oz は自動で併記 | 4 g · 200 ml · 80 °C (176 °F) · 60 s · 3 infusions | 適量・お好みで |

### 決まりごと
- **表の値は短く、文章は説明文へ**：表は1行で読めるようにします。
- **毎年変わるものは年を入れる**：摘採の年（例：May 2026）。新茶のたびに更新します。
- **不確かな値は空欄に**：空の項目は表に出ません。推測で埋めないでください。
- **数字の基準を全商品でそろえる**：同じ種類のお茶は、同じ茶葉の量と湯量で書きます（例：煎茶は 4 g / 200 ml）。

## 3. 1つの商品を5言語で書いた例（煎茶・仮の値）

| 項目 | ja | en | fr | de | zh-TW |
|---|---|---|---|---|---|
| 産地 | 奈良県奈良市都祁（大和高原）・標高470 m | Tsuge, Nara — Yamato highlands · 470 m | Tsuge, Nara — hauts plateaux de Yamato · 470 m | Tsuge, Nara — Yamato-Hochland · 470 m | 奈良縣都祁（大和高原）· 海拔470公尺 |
| 生産者 | 悠三堂（礒崎遼太郎） | Yusando — grown by Ryotaro Isozaki | Yusando — cultivé par Ryotaro Isozaki | Yusando — angebaut von Ryotaro Isozaki | 悠三堂（礒崎遼太郎） |
| 品種 | やぶきた | Yabukita | Yabukita | Yabukita | 藪北（Yabukita） |
| 摘採 | 一番茶・2026年5月 | First flush (Ichibancha), May 2026 | Première récolte (Ichibancha), mai 2026 | Erste Ernte (Ichibancha), Mai 2026 | 一番茶（春摘）· 2026年5月 |
| 被覆 | なし（露地栽培） | Unshaded (full sun) | Sans ombrage (plein soleil) | Unbeschattet (volle Sonne) | 無遮蔭（露天栽培） |
| 淹れ方 | 4 g・200 ml・80 °C・60秒・3煎 | 4 g · 200 ml · 80 °C (176 °F) · 60 s · 3 infusions | 4 g · 200 ml · 80 °C · 60 s · 3 infusions | 4 g · 200 ml · 80 °C · 60 s · 3 Aufgüsse | 4 g · 200 ml · 80 °C · 60 秒 · 可沖3次 |

※ 数字（4 g・80 °C など）は管理画面に1回だけ入れれば、全言語に同じものが出ます。翻訳が要るのは文字の項目（産地・摘採など）だけです。
