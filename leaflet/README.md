# 悠三堂リーフレット（2026-11）

`out/` に入稿用PDF、`out/preview/` に確認用の画像があります。

| 種類 | 仕上がり | 面 | 主な使い道 |
|---|---|---|---|
| 三つ折りA4 | 297×210mm（巻き三つ折り） | 両面 | イベント・店頭・取引先 |
| チラシA4 | 210×297mm | 片面 | イベント配布 |
| はがきカード | 100×148mm | 両面 | 商品に同梱 |

それぞれ日本語版と英語版があります。

## 入稿のしかた
- PDFは上下左右に塗り足し3mmつき。トンボは付けていない
- 色はRGB。印刷所でCMYKに変換されるため、緑が少し沈むことがある
- 三つ折りは1ページ目が外面（左から 折り込む面97mm／裏表紙100mm／表紙100mm）、2ページ目が中面

## 印刷の前に確かめること
- 淹れ方の数字（茶葉の量・温度・時間）は一般的なめやす。悠三堂の数字に直す
- お茶の一覧と分け方（定番／新しいお茶／番茶）
- 英語の住所の読み（Kamifukawa-cho）
- QRコード3つ（yusando.com、yusando.com/en、YouTube @yusando）をスマホで読む
- ロゴは幅444pxの画像を使っている。大きく刷るなら元データ（ai）に差し替える
- 三つ折りの表紙の絵は 1024×768px。きれいに刷るなら大きい元画像に差し替える（`src/img/chabatake.jpg`）
- 三つ折りの「有機JAS」「古民家」「世界から集まる仲間」「茶畑ツアー」の文章と、一年の輪の月ごとのお茶
- 日本地図は `src/gen_map.py` で作った `src/map.json`（元データ: dataofjapan/land の japan.geojson）

## 作り直す
```bash
cd src
python3 fetch_fonts.py   # 初回だけ。フォントを src/fonts に取得
python3 build.py         # 文章は build.py の T を直す
node render.js           # out/ にPDFと画像を書き出す
```

## 三つ折りのQRと写真（追記）

- 各面の「くわしくはこちら」のリンク先は `src/build.py` の `LINKS`。自然栽培・淹れ方は専用ページのURLが未定で、いまはトップページ
- 写真は Drive の `Photos/product_image_vincent`（商品）と `Photos from nini`（茶畑）から切り出したもの（`src/img/cup_*.jpg`, `pack_*.jpg`, `field.jpg`）
- 住所は 奈良市都祁吐山町920。郵便番号 632-0221 は要確認

