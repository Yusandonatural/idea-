"""悠三堂リーフレット（三つ折り・A4チラシ・はがきカード／日本語・英語）を HTML で書き出す。

  python3 build.py        … HTML と QR を作る
  node render.js          … PDF（塗り足し3mmつき）と確認用 PNG を ../out に書き出す

文章を直すときは、下の T（"ja" と "en"）だけを書き換える。
"""
from pathlib import Path
import segno

HERE = Path(__file__).parent
B = 3  # 塗り足し mm

T = {
"ja": dict(
    lang="ja",
    kicker="自然栽培　無農薬・無肥料",
    tag="自然と人間に、<br>やさしいお茶を。",
    tagSub="Tea that is kind to nature and to people",
    place="奈良・都祁（大和高原）",
    aboutH="悠三堂のこと", aboutE="ABOUT",
    aboutP=["2015年、奈良・都祁（大和高原）で、ゼロから茶畑を始めました。農薬も肥料も使わない自然栽培で、お茶を育てています。",
            "まわりで慣行農法をやめた茶畑を引き継ぎ、少しずつ自然栽培へ。11年あまりで、3.5ヘクタールの茶畑が自然栽培に変わりました。",
            "自然と人間に、やさしいお茶作りを心がけています。"],
    stats=[("2016", "年", "株式会社悠三堂を<br>設立"), ("3.5", "ha", "自然栽培に<br>変わった茶畑"), ("12", "種類＋", "いま作っている<br>お茶")],
    natH="自然栽培とは", natE="NATURAL AGRICULTURE",
    natP="化学肥料はもちろん、有機肥料も含めて肥料を一切与えず、農薬も使いません。土と茶の木が本来もつ力だけで、時間をかけてゆっくり育てます。",
    cols=["慣行栽培", "有機栽培", "自然栽培"],
    rows=[("農薬", ["使用", "原則不使用<small>一部認可資材あり</small>", "不使用"]),
          ("化学肥料", ["使用", "不使用", "不使用"]),
          ("有機肥料", ["使用", "使用", "不使用"])],
    instead=[("肥料を使わないことで", "茶の木が、自然の中から自分で栄養をつくります。"),
             ("農薬を使わないことで", "茶の木そのものが強くなり、まわりの環境と調和して育ちます。")],
    teaH="悠三堂のお茶", teaE="OUR TEAS",
    teaLead="2015年は、抹茶・煎茶・ほうじ茶の3種類から。いまは12種類以上のお茶を作っています。",
    groups=[("自然栽培の日本茶", [("抹茶", "石臼挽き"), ("煎茶", ""), ("ほうじ茶", ""), ("玄米茶", "")]),
            ("森で作る自然茶", [("和紅茶", ""), ("白茶", ""), ("釜炒り茶", ""), ("烏龍茶", "")]),
            ("自然発酵番茶", [("しろばんちゃ", ""), ("あかばんちゃ", ""), ("くろばんちゃ", ""), ("三年番茶", "")])],
    teaNote="和紅茶・白茶・釜炒り茶は、自然栽培だからこそおいしいと言われるお茶です。",
    teaFoot="季節限定のお茶もあります。種類と価格は、オンラインショップをご覧ください。",
    brewH="おいしい淹れ方", brewE="HOW TO BREW", brewSub="お湯100mlあたりのめやす（1煎目）",
    brewCols=["お茶", "茶葉", "お湯", "時間"],
    brew=[("煎茶", "5g", "60℃", "50秒"),
          ("釜炒り茶", "4g", "70℃", "1分15秒"),
          ("ほうじ茶", "3g", "80℃", "2分"),
          ("玄米茶", "4g", "70℃", "2分"),
          ("和紅茶", "3g", "85℃", "3分"),
          ("烏龍茶", "4g", "80℃", "45秒"),
          ("三年番茶・はなばんちゃ", "4g", "90℃", "2分"),
          ("抹茶", "1.5g", "75〜80℃<small>70ml</small>", "茶筅で点てる")],
    brewTip=("水出しもおすすめ", "茶葉10gに水500ml。冷蔵庫で、煎茶は約3時間、ほうじ茶・番茶は約6時間。"),
    brewNote="濃さはお好みで。茶葉の量と時間で調整してください。",
    shopH="オンラインショップ", shopU="yusando.com", shopQR="qr_shop_ja",
    ytH="YouTube", ytU="YUSANDO CHANNEL　@yusando",
    tour="茶畑を訪ねるツアーも行っています。",
    company="株式会社 悠三堂", addr="〒632-0113　奈良県奈良市都祁吐山町920",
    foot="株式会社 悠三堂　｜　奈良・都祁（大和高原）", footR="yusando.com",
    thanksH="お茶をお迎えいただき、<br>ありがとうございます。",
    thanksP="奈良・都祁（大和高原）で、<br>農薬も肥料も使わずに育てたお茶です。<br>ゆっくり、お楽しみください。",
    flyLead="奈良・都祁（大和高原）の茶畑で、農薬も肥料も使わない自然栽培のお茶を作っています。",
    callH="悠三堂のお茶を、暮らしの中に。",
    hf="'Shippori Mincho', serif",
),
"en": dict(
    lang="en",
    kicker="Natural Agriculture · Shizen Saibai",
    tag="Tea that is kind<br>to nature<br>and to people.",
    tagSub="自然と人間に、やさしいお茶を。",
    place="Yamato Plateau, Nara, Japan",
    aboutH="About Yusando", aboutE="奈良・都祁",
    aboutP=["We started our tea fields from zero in 2015, on the Yamato Plateau in Nara. Our tea is grown by Natural Agriculture: pesticide-free and fertilizer-free.",
            "As neighbouring farmers gave up conventional tea farming, we took over their fields and converted them one by one. In more than 11 years, we have converted 3.5 hectares to Natural Agriculture.",
            "We make tea that is kind to nature and to people."],
    stats=[("2016", "", "Yusando Inc.<br>founded"), ("3.5", "ha", "converted to<br>Natural Agriculture"), ("12", "+", "kinds of tea<br>made today")],
    natH="What is Natural Agriculture?", natE="自然栽培 SHIZEN SAIBAI",
    natP="No fertilizer at all, not even organic fertilizer, and no pesticides. Only the soil and the tea plant’s own vitality, given time to grow slowly.",
    cols=["Conventional", "Organic", "Natural"],
    rows=[("Pesticides", ["Used", "Mostly not<small>some approved inputs</small>", "None"]),
          ("Chemical fertilizer", ["Used", "None", "None"]),
          ("Organic fertilizer", ["Used", "Used", "None"])],
    instead=[("By using no fertilizer", "The plant makes its own nourishment from nature."),
             ("By using no pesticides", "The plant itself grows stronger, and lives in harmony with its environment.")],
    teaH="Our teas", teaE="悠三堂のお茶",
    teaLead="In 2015 we began with three teas: matcha, sencha and hojicha. Today we make more than twelve.",
    groups=[("Natural Agriculture Japanese teas", [("Matcha", "stone-milled"), ("Sencha", ""), ("Hojicha", "roasted"), ("Genmaicha", "")]),
            ("Natural teas made in the forest", [("Wakocha", "Japanese black tea"), ("White tea", ""), ("Kamairicha", "pan-fired"), ("Oolong", "")]),
            ("Naturally fermented bancha", [("Shiro bancha", ""), ("Aka bancha", ""), ("Kuro bancha", ""), ("Sannen bancha", "")])],
    teaNote="Wakocha, white tea and kamairicha are said to taste even better when grown by Natural Agriculture.",
    teaFoot="Seasonal teas are also available. See the full range and prices in our online store.",
    brewH="How to brew", brewE="おいしい淹れ方", brewSub="Per 100 ml of water (first infusion)",
    brewCols=["Tea", "Leaf", "Water", "Time"],
    brew=[("Sencha", "5 g", "60°C", "50 sec"),
          ("Kamairicha", "4 g", "70°C", "1 min 15 sec"),
          ("Hojicha", "3 g", "80°C", "2 min"),
          ("Genmaicha", "4 g", "70°C", "2 min"),
          ("Wakocha", "3 g", "85°C", "3 min"),
          ("Oolong", "4 g", "80°C", "45 sec"),
          ("Sannen &amp; Hana bancha", "4 g", "90°C", "2 min"),
          ("Matcha", "1.5 g", "75–80°C<small>70 ml</small>", "Whisk")],
    brewTip=("Try it cold-brewed", "10 g of leaf in 500 ml of cold water. In the fridge: about 3 hours for sencha, 6 hours for hojicha and bancha."),
    brewNote="Adjust the amount of leaf and the time to your taste.",
    shopH="Online store", shopU="yusando.com/en", shopQR="qr_shop_en",
    ytH="YouTube", ytU="YUSANDO CHANNEL  @yusando",
    tour="We also welcome visitors on tea field tours.",
    company="Yusando Inc.", addr="920 Tsugehayama-cho, Nara-shi, Nara 632-0113, Japan",
    foot="Yusando Inc.  |  Yamato Plateau, Nara, Japan", footR="yusando.com",
    thanksH="Thank you for<br>choosing our tea.",
    thanksP="Grown on the Yamato Plateau in Nara,<br>pesticide-free and fertilizer-free.<br>Please take your time and enjoy.",
    flyLead="On the Yamato Plateau in Nara, we make tea by Natural Agriculture: pesticide-free and fertilizer-free.",
    callH="Bring Yusando tea into your day.",
    hf="'Cormorant Garamond', 'Shippori Mincho', serif",
),
}

# 各面の「くわしくはこちら」のリンク先。ページができたら path を差し替える（"" はトップページ）。
LINKS = {"about": "/pages/ayumi", "natural": "/pages/shizensaibai", "teas": "/collections/all", "brew": "/pages/brewing-guide"}
MORE = {"ja": dict(about="悠三堂について", natural="自然栽培について", teas="お茶の一覧・ご購入", teasS="お茶の一覧", brew="淹れ方をくわしく", lead="くわしくはこちら"),
        "en": dict(about="More about Yusando", natural="More on Natural Agriculture", teas="See and buy our teas", teasS="Our teas", brew="More on brewing", lead="Read more")}
def link(lang, key):
    return "yusando.com" + ("/en" if lang == "en" else "") + LINKS[key]

QRS = {"qr_shop_ja": "https://yusando.com", "qr_shop_en": "https://yusando.com/en", "qr_yt": "https://www.youtube.com/@yusando"}

CSS = """
:root{--kinari:#faf7f0;--kinari2:#f2ede1;--ink:#2b2a26;--soft:#57554c;--green:#4f5f3a;--greend:#3d4a2d;--greenl:#e7ebdc;--gold:#b89a5a;--goldl:#d9c79a;--line:#e3dccb}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#bbb}
body{font-family:'Shippori Mincho',serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.sheet{position:relative;overflow:hidden;background:var(--kinari);page-break-after:always;break-after:page}
.en{font-family:'Cormorant Garamond','Shippori Mincho',serif}
.lat{font-family:'Cormorant Garamond',serif}
h2{font:600 13pt/1.3 var(--hf);letter-spacing:.1em;color:var(--green)}
.en h2{font-size:16pt;letter-spacing:.02em}
.eyebrow{font:600 6.6pt/1 'Cormorant Garamond','Shippori Mincho',serif;letter-spacing:.26em;color:var(--gold);margin-bottom:1.6mm}
.rule{width:9mm;height:.3mm;background:var(--gold);margin:2.6mm 0 3.6mm}
p{font-size:8.2pt;line-height:1.85;color:var(--soft);text-align:justify}
.en p{font-size:9.8pt;line-height:1.38;text-align:left}
p+p{margin-top:2.2mm}
table{width:100%;border-collapse:collapse}
th,td{border-bottom:.2mm solid var(--line);padding:1.7mm .8mm;text-align:center;vertical-align:middle;font-size:7.2pt;font-weight:400;line-height:1.3}
.en th,.en td{font-size:8.4pt;line-height:1.15}
thead th{color:var(--soft);font-size:6.6pt}
.en thead th{font-size:7.8pt}
tbody th{text-align:left;color:var(--ink);font-weight:600}
td small{display:block;font-size:5.6pt;color:#85826f;margin-top:.3mm}
.en td small{font-size:6.6pt}
.cmp thead th.nat{background:var(--green);color:var(--kinari);border-radius:1mm 1mm 0 0;font-weight:600}
.cmp td.nat{background:var(--greenl);color:var(--greend);font-weight:600}
.brew tbody th{white-space:nowrap}
.en .brew tbody th{white-space:normal}
.brew td:last-child{white-space:nowrap}
.stats{display:flex;gap:2mm;margin-top:5mm}
.stat{flex:1;text-align:center;border-top:.3mm solid var(--gold);padding-top:2.4mm}
.stat b{font:500 21pt/1 'Cormorant Garamond',serif;color:var(--green)}
.stat i{font:600 6.6pt/1 var(--hf);font-style:normal;color:var(--green);margin-left:.5mm}
.stat span{display:block;font-size:6.2pt;line-height:1.45;color:var(--soft);margin-top:1.6mm}
.en .stat span{font-size:7.4pt;line-height:1.15}
.ins{margin-top:4mm}
.ins>div{display:flex;gap:2.6mm;align-items:flex-start;margin-top:2.6mm}
.ins svg{flex:0 0 7mm;height:9mm}
.ins b{display:block;font:600 8.6pt/1.3 var(--hf);color:var(--green);letter-spacing:.06em}
.en .ins b{font-size:10.6pt;letter-spacing:0}
.ins span{font-size:7.4pt;line-height:1.6;color:var(--soft)}
.en .ins span{font-size:8.8pt;line-height:1.25}
.grp{margin-top:3.6mm}
.grp h3{font:600 7.4pt/1 var(--hf);letter-spacing:.16em;color:var(--gold);margin-bottom:1.2mm}
.en .grp h3{font-size:8.6pt;letter-spacing:.14em;text-transform:uppercase}
.grp ul{list-style:none;display:grid;grid-template-columns:1fr 1fr}
.grp li{font:600 9.6pt/1.2 var(--hf);padding:1.5mm 0;border-bottom:.2mm solid var(--line);letter-spacing:.06em}
.en .grp li{font-size:11pt;letter-spacing:0}
.grp li small{font:400 6pt/1 var(--hf);color:#85826f;margin-left:1.4mm;letter-spacing:0}
.en .grp li small{font-size:7.2pt;font-style:italic;display:block;margin:.5mm 0 0}
.note{font-size:6.6pt;line-height:1.6;color:var(--soft);margin-top:3mm}
.en .note{font-size:7.8pt;line-height:1.25}
.tip{background:var(--kinari2);border-radius:1.4mm;padding:3mm 3.4mm;margin-top:4mm}
.tip b{display:block;font:600 8.4pt/1.3 var(--hf);color:var(--green);letter-spacing:.06em;margin-bottom:.8mm}
.en .tip b{font-size:10.4pt;letter-spacing:0}
.tip span{font-size:7.2pt;line-height:1.6;color:var(--soft);display:block}
.en .tip span{font-size:8.6pt;line-height:1.25}
.more{display:flex;align-items:center;gap:3mm;margin-top:5mm}
.pn>.more{position:absolute;bottom:15mm;margin:0}
.more img{width:18mm;height:18mm;padding:1.2mm;background:#fff;border:.25mm solid var(--line);border-radius:1.2mm;box-sizing:border-box;flex:none}
.more .l{font:600 5.6pt/1 'Cormorant Garamond','Shippori Mincho',serif;letter-spacing:.24em;color:var(--gold);text-transform:uppercase}
.more .t{font:600 8pt/1.3 var(--hf);color:var(--green);letter-spacing:.06em;margin-top:1.2mm}
.en .more .t{font-size:9.6pt;letter-spacing:0}
.more .s{font:500 7pt/1.2 'Cormorant Garamond',serif;letter-spacing:.04em;color:var(--soft);margin-top:.6mm}
.qr{text-align:center}
.qr .box{background:#fff;border:.25mm solid var(--line);border-radius:1.4mm;padding:2mm;margin:0 auto}
.qr img{width:100%;display:block}
.qr .t{font:600 8pt/1.3 var(--hf);color:var(--green);margin-top:1.8mm;letter-spacing:.06em}
.en .qr .t{font-size:10pt;letter-spacing:0}
.qr .s{font:500 7.4pt/1.2 'Cormorant Garamond','Shippori Mincho',serif;letter-spacing:.06em;color:var(--gold);margin-top:.6mm}
.addr{font-size:6.8pt;line-height:1.7;color:var(--soft);text-align:center}
.en .addr{font-size:8pt;line-height:1.3}
.addr b{display:block;font:600 8.6pt/1.4 var(--hf);color:var(--ink);letter-spacing:.1em}
.en .addr b{font-size:10.4pt;letter-spacing:.02em}
/* 表紙まわり */
.cover{background:var(--green);color:var(--kinari)}
.cover .logo{display:block}
.cover .k{font:600 6.8pt/1 var(--hf);letter-spacing:.3em;color:var(--goldl)}
.en .cover .k{font-size:8.4pt;letter-spacing:.14em}
.cover h1{font:500 19pt/1.6 var(--hf);letter-spacing:.14em;color:var(--kinari)}
.en .cover h1{font-size:23pt;line-height:1.14;letter-spacing:.01em}
.cover .sub{font:italic 500 9pt/1.3 'Cormorant Garamond',serif;color:var(--goldl)}
.en .cover .sub{font:400 7.4pt/1.3 'Shippori Mincho',serif;font-style:normal;letter-spacing:.14em}
.cover .place{font:400 7pt/1 var(--hf);letter-spacing:.2em;color:#dfe3d2}
.en .cover .place{font-size:8.4pt;letter-spacing:.12em}
.field{position:absolute;left:0;right:0;bottom:0;width:100%}
.sprig{position:absolute;opacity:.3}
"""

def sprig(color="#d9c79a", w=1.4, cls="sprig", style=""):
    return (f'<svg class="{cls}" style="{style}" viewBox="0 0 60 84" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M30 82V42"/><path d="M30 44C24 33 25 15 30 3c5 12 6 30 0 41Z"/><path d="M30 12v30"/>'
            '<path d="M30 56C17 55 7 44 4 29c13 2 24 12 26 27Z"/><path d="M8 33c8 5 15 12 21 21"/>'
            '<path d="M30 66C43 65 53 54 56 39c-13 2-24 12-26 27Z"/><path d="M52 43c-8 5-15 12-21 21"/></svg>')

def field(c1="#3d4a2d", c2="#33402a", h="26mm"):
    a = "".join(f'<path d="M{x} 90Q{x+45} {28+(i%3)*9} {x+90} 90Z"/>' for i, x in enumerate(range(-40, 640, 78)))
    b = "".join(f'<path d="M{x} 90Q{x+55} {54+(i%2)*7} {x+110} 90Z"/>' for i, x in enumerate(range(-60, 660, 96)))
    return f'<svg class="field" style="height:{h}" viewBox="0 0 600 90" preserveAspectRatio="none"><g fill="{c1}">{a}</g><g fill="{c2}">{b}</g></svg>'

def head(d, h, e):
    return f'<div class="eyebrow">{d[e]}</div><h2>{d[h]}</h2><div class="rule"></div>'

def about(d, stats=True):
    s = head(d, "aboutH", "aboutE") + "".join(f"<p>{p}</p>" for p in d["aboutP"])
    return s + (statsrow(d) if stats else "")

def statsrow(d):
    return '<div class="stats">' + "".join(f'<div class="stat"><b>{n}</b><i>{u}</i><span>{t}</span></div>' for n, u, t in d["stats"]) + '</div>'

def cmp_table(d):
    cols = "".join(f'<th class="{"nat" if i == 2 else ""}">{c}</th>' for i, c in enumerate(d["cols"]))
    rows = "".join(f'<tr><th>{h}</th>' + "".join(f'<td class="{"nat" if i == 2 else ""}">{v}</td>' for i, v in enumerate(vals)) + '</tr>' for h, vals in d["rows"])
    return f'<table class="cmp"><thead><tr><th></th>{cols}</tr></thead><tbody>{rows}</tbody></table>'

def instead(d):
    return '<div class="ins">' + "".join(f'<div>{sprig("#4f5f3a", 2.2, "")}<div><b>{t}</b><span>{p}</span></div></div>' for t, p in d["instead"]) + '</div>'

def natural(d, with_instead=True):
    return head(d, "natH", "natE") + f'<p>{d["natP"]}</p><div style="height:3.4mm"></div>' + cmp_table(d) + (instead(d) if with_instead else "")

def teas(d, lead=True, foot=True):
    g = "".join(f'<div class="grp"><h3>{n}</h3><ul>' + "".join(f'<li>{t}<small>{s}</small></li>' for t, s in items) + '</ul></div>' for n, items in d["groups"])
    return (head(d, "teaH", "teaE") + (f'<p>{d["teaLead"]}</p>' if lead else "") + g + f'<div class="note">{d["teaNote"]}</div>'
            + (f'<div class="note" style="margin-top:1.4mm">{d["teaFoot"]}</div>' if foot else ""))

def brew_table(d):
    cols = "".join(f"<th>{c}</th>" for c in d["brewCols"])
    rows = "".join(f"<tr><th>{a}</th><td>{b}</td><td>{c}</td><td>{e}</td></tr>" for a, b, c, e in d["brew"])
    return f'<table class="brew"><thead><tr>{cols}</tr></thead><tbody>{rows}</tbody></table>'

def brew(d, tip=True, note=True):
    s = head(d, "brewH", "brewE") + f'<div class="note" style="margin:-1.4mm 0 2mm">{d["brewSub"]}</div>' + brew_table(d)
    if tip:
        s += f'<div class="tip"><b>{d["brewTip"][0]}</b><span>{d["brewTip"][1]}</span></div>'
    return s + (f'<div class="note">{d["brewNote"]}</div>' if note else "")

def more(d, key):
    lang = d["lang"]; m = MORE[lang]
    return (f'<div class="more"><img src="img/qr_{key}_{lang}.svg"><div><div class="l">{m["lead"]}</div>'
            f'<div class="t">{m[key]}</div><div class="s">{link(lang, key)}</div></div></div>')

def qr(d, kind, size="24mm"):
    if kind == "shop":
        img, t, s = d["shopQR"], d["shopH"], d["shopU"]
    else:
        img, t, s = "qr_yt", d["ytH"], d["ytU"]
    return f'<div class="qr"><div class="box" style="width:{size}"><img src="img/{img}.svg"></div><div class="t">{t}</div><div class="s">{s}</div></div>'

def doc(d, title, size, body, extra=""):
    w, h = size
    return f"""<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="fonts.css">
<style>@page{{size:{w}mm {h}mm;margin:0}}{CSS}.sheet{{width:{w}mm;height:{h}mm}}{extra}</style></head>
<body class="{d['lang']}" style="--hf:{d['hf']}">{body}</body></html>"""

# ---------- 1. A4 三つ折り（巻き三つ折り・両面） ----------
# 外面：左＝中に折り込む面(97mm)／中央＝裏表紙(100mm)／右＝表紙(100mm)
# 中面：左(100mm)／中央(100mm)／右＝折り込む面の裏(97mm)
# 三つ折りだけの文章（合言葉・ツアー・有機JAS・一年のお茶）
TRI = {
"ja": dict(
    tag="地球と人間、<br>心と体に優しい<br>お茶つくり", tagLine="地球と人間、心と体に優しいお茶つくり",
    tagSub="Tea making that is kind to the earth and to people, to mind and body",
    aboutLast="地球と人間、心と体に優しいお茶つくりを心がけています。",
    tlLead="奈良・都祁（大和高原）で、農薬も肥料も使わない自然栽培のお茶を作っています。",
    tl=[("2016", "", "株式会社悠三堂を設立", "奈良・都祁で茶畑を借り、会社を立ち上げました。"),
        ("2016", "〜", "茶畑を引き継ぐ", "まわりで慣行農法をやめた茶畑を引き継ぎ、少しずつ自然栽培へ。"),
        ("2018", "", "有機JAS認証を取得", "そのうえで、有機肥料も使わない自然栽培で育てています。"),
        ("2020", "", "古民家を借り、拠点に", "築百年以上の古民家が、悠三堂の拠点になりました。"),
        ("2023", "", "世界から仲間が集まる", "日本と海外から集まった仲間が、国や言葉をこえて一緒にお茶を作っています。"),
        ("いま", "", "茶畑3.5ha、お茶は12種類以上", "3.5ヘクタールの茶畑が、自然栽培に変わりました。"),
        ("これから", "", "心と体に優しいお茶を", "地球と人間、心と体に優しいお茶つくりを続けていきます。")],
    extra=[("有機JAS", "有機JAS認証を取得。そのうえで、有機肥料も使わない自然栽培で育てています。"),
           ("世界から集まる仲間", "日本と海外から集まった仲間が、国や言葉をこえて一緒にお茶を作っています。")],
    cups=[("cup_sencha","煎茶"),("cup_kamairi","釜炒り茶"),("cup_hojicha","ほうじ茶"),("cup_koucha","和紅茶")],
    packs=[("pack_shiro","しろばんちゃ"),("pack_aka","あかばんちゃ"),("pack_kuro","くろばんちゃ"),("pack_hakucha","白茶")],
    backP="奈良市の東部、標高約500mの大和高原。悠三堂の茶畑は、この都祁の里にあります。",
    backInfo=[("茶畑ツアー", "茶畑を歩きながら、お茶づくりの現場をご案内します。"),
              ("畑の学校", "季節の畑仕事をいっしょに行う、参加無料のボランティアプログラムです。"),
              ("古民家", "築百年以上の古民家。カフェとして開く準備をしています。")],
    mapNara="奈良県", mapDot="都祁", mapCap="奈良・都祁（大和高原）",
    lineH="お茶のラインナップ", lineE="LINEUP",
    cycH="季節に合わせたお茶作り", cycE="WITH THE SEASONS", cycC=["自然の動きに", "合わせて"],
    months=["はるばんちゃ", "白茶", "森のお茶", "碾茶", "ほうじ茶", "お休み", "発酵番茶", "花茶・はなばんちゃ", "三年番茶", "三年番茶", "お休み", "寒茶"],
    monSub={2: "紅茶・烏龍茶・釜炒り茶"}, mu="月",
    seasons=["春", "夏", "秋", "冬"],
),
"en": dict(
    tag="Tea making<br>kind to the earth<br>and to people,<br>to mind and body.", tagLine="Tea making that is kind to the earth and to people, to mind and body.",
    tagSub="地球と人間、心と体に優しいお茶つくり",
    aboutLast="We make tea that is kind to the earth and to people, to mind and body.",
    tlLead="We make tea on the Yamato Plateau in Nara by Natural Agriculture: pesticide-free and fertilizer-free.",
    tl=[("2016", "", "Yusando Inc. is founded", "We rented tea fields in Tsuge, Nara, and set up the company."),
        ("2016", "–", "Taking over tea fields", "We took over fields our neighbours had stopped farming, and converted them one by one."),
        ("2018", "", "Organic JAS certified", "Beyond that, we use no fertilizer at all, not even organic."),
        ("2020", "", "A farmhouse becomes our base", "We rented a farmhouse over a hundred years old."),
        ("2023", "", "An international team", "People from Japan and abroad make our tea together, across countries and languages."),
        ("Today", "", "3.5 hectares, 12+ kinds of tea", "3.5 hectares of tea fields have been converted to Natural Agriculture."),
        ("Ahead", "", "Tea kind to mind and body", "We will keep making tea that is kind to the earth and to people."),],
    extra=[("Organic JAS", "Certified under Japan’s Organic JAS standard. Beyond that, we use no fertilizer at all, not even organic."),
           ("An international team", "People from Japan and abroad make our tea together, across countries and languages.")],
    cups=[("cup_sencha","Sencha"),("cup_kamairi","Kamairicha"),("cup_hojicha","Hojicha"),("cup_koucha","Wakocha")],
    packs=[("pack_shiro","Shiro bancha"),("pack_aka","Aka bancha"),("pack_kuro","Kuro bancha"),("pack_hakucha","White tea")],
    backP="The Yamato Plateau, about 500 m above sea level in the east of Nara City. Our tea fields are here, in the village of Tsuge.",
    backInfo=[("Tea field tours", "Walk the tea fields with us and see how the tea is made."),
              ("Field School", "A free volunteer programme: join us for the season’s work in the fields."),
              ("Old farmhouse", "Over a hundred years old. We are preparing to open it as a café.")],
    mapNara="Nara", mapDot="Tsuge", mapCap="Tsuge, Yamato Plateau, Nara",
    lineH="Our range", lineE="ラインナップ",
    cycH="Tea making with the seasons", cycE="", cycC=["in tune", "with nature"],
    months=["Haru bancha", "White tea", "Forest teas", "Tencha", "Hojicha", "Rest", "Fermented bancha", "Flower tea, Hana bancha", "Sannen bancha", "Sannen bancha", "Rest", "Kancha"],
    monSub={2: "black, oolong, kamairicha"}, mu="",
    seasons=["Spring", "Summer", "Autumn", "Winter"],
),
}

def cycle(d, t):
    """3月を真上に、時計回りの一年の輪。"""
    import math
    SP, SU, AU, WI, RE = "#8fae72", "#4f5f3a", "#b08f5c", "#6b7890", "#dcd9cd"
    cols = [SP, SP, SP, SU, SU, RE, AU, AU, AU, WI, RE, WI]   # 3月〜2月
    nums = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 2]
    W, H, cx, cy, r1, r2 = 340, 250, 165, 125, 52, 78
    ff = "'Shippori Mincho',serif" if d["lang"] == "ja" else "'Cormorant Garamond','Shippori Mincho',serif"
    fs = 11.5 if d["lang"] == "ja" else 12.5
    P = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    s = f'<svg viewBox="0 0 {W} {H}" style="width:100%;display:block;margin-top:2mm" font-family="{ff}">'
    for i in range(12):
        a0, a1, am = -105 + i * 30 + 1.2, -75 + i * 30 - 1.2, -90 + i * 30
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = P(r2, a0), P(r2, a1), P(r1, a1), P(r1, a0)
        s += f'<path d="M{x0:.1f} {y0:.1f}A{r2} {r2} 0 0 1 {x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}A{r1} {r1} 0 0 0 {x3:.1f} {y3:.1f}Z" fill="{cols[i]}"/>'
        nx, ny = P((r1 + r2) / 2, am)
        nc = "#7a776a" if cols[i] == RE else "#fff"
        s += f'<text x="{nx:.1f}" y="{ny+4:.1f}" text-anchor="middle" font-size="11" font-family="\'Cormorant Garamond\',serif" font-weight="600" fill="{nc}">{nums[i]}</text>'
        lx, ly = P(r2 + 9, am)
        c = math.cos(math.radians(am))
        anc = "middle" if abs(c) < 0.2 else ("start" if c > 0 else "end")
        if anc == "middle":
            ly += -3 if math.sin(math.radians(am)) < 0 else 11
        else:
            ly += 3.5
        fill = "#9a9788" if cols[i] == RE else "#2b2a26"
        s += f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" font-size="{fs}" font-weight="600" fill="{fill}">{t["months"][i]}</text>'
        if i in t["monSub"]:
            s += f'<text x="{lx:.1f}" y="{ly+10:.1f}" text-anchor="{anc}" font-size="{fs-3.2}" fill="#85826f">{t["monSub"][i]}</text>'
    for k, line in enumerate(t["cycC"]):
        s += f'<text x="{cx}" y="{cy-3+k*13}" text-anchor="middle" font-size="{fs-1}" fill="#4f5f3a" font-weight="600">{line}</text>'
    s += '</svg>'
    leg = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in zip([SP, SU, AU, WI], t["seasons"]))
    return s + f'<div class="leg">{leg}</div>'

def japan_map(d, t):
    import json
    m = json.load(open(HERE / "map.json", encoding="utf-8"))
    ox, oy = 268, 78
    dx, dy = m["dot"]; bx, by = m["dotBig"][0] + ox, m["dotBig"][1] + oy
    ff = "'Shippori Mincho',serif" if d["lang"] == "ja" else "'Cormorant Garamond','Shippori Mincho',serif"
    return (f'<svg viewBox="0 0 368 240" style="width:76mm;display:block;margin:0 auto" font-family="{ff}">'
            f'<path d="{m["japan"]}" fill="#d3cfbe"/><path d="{m["okinawa"]}" fill="#d3cfbe"/>'
            '<path d="M1 46H32L44 34" fill="none" stroke="#c9c5b4" stroke-width=".8"/>'
            f'<path d="{m["nara"]}" fill="#4f5f3a"/>'
            f'<path d="M{dx:.1f} {dy:.1f}L{ox+6} {oy+70}" stroke="#b89a5a" stroke-width=".8" fill="none"/>'
            f'<g transform="translate({ox} {oy})"><path d="{m["naraBig"]}" fill="#e7ebdc" stroke="#4f5f3a" stroke-width="1"/></g>'
            f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="2.6" fill="#b5523b"/>'
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="8" fill="#b5523b" opacity=".2"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="3.6" fill="#b5523b"/>'
            f'<text x="{bx+13:.1f}" y="{by+4.5:.1f}" font-size="13" font-weight="600" fill="#b5523b">{t["mapDot"]}</text>'
            f'<text x="{ox+44}" y="{oy+92}" text-anchor="middle" font-size="11" fill="#4f5f3a">{t["mapNara"]}</text>'
            '</svg>'
            f'<div style="text-align:center;font:600 7.6pt/1 var(--hf);letter-spacing:.14em;color:var(--green);margin-top:1mm">{t["mapCap"]}</div>')

def trifold(d):
    t = TRI[d["lang"]]
    css = f"""
body{{--kinari:#fffefc;--kinari2:#f7f5ee;--line:#e6e1d3}}
.pn{{position:absolute;top:0;height:{210+2*B}mm;padding-top:{B+13}mm;padding-bottom:{B+12}mm}}
.oa{{left:0;width:{B+97}mm;padding-left:{B+10}mm;padding-right:9mm}}
.ob{{left:{B+97}mm;width:100mm;padding-left:10mm;padding-right:10mm;background:var(--kinari2)}}
.oc{{left:{B+197}mm;width:{100+B}mm;padding:0}}
.ia{{left:0;width:{B+100}mm;padding-left:{B+11}mm;padding-right:9mm}}
.ib{{left:{B+100}mm;width:100mm;padding-left:9mm;padding-right:9mm;background:var(--kinari2)}}
.ic{{left:{B+200}mm;width:{97+B}mm;padding-left:9mm;padding-right:{B+10}mm}}
.z{{zoom:1.16}}
.ia .z{{zoom:1.1}} .en .ia .z{{zoom:1.04}}
.ia .z>.eyebrow,.ia .z>h2,.ia .z>.rule{{zoom:1.0455}} .ib .z>.eyebrow,.ib .z>h2,.ib .z>.rule{{zoom:0.9583}} .ic .z>.eyebrow,.ic .z>h2,.ic .z>.rule{{zoom:1.1500}} .en .ia .z>.eyebrow,.en .ia .z>h2,.en .ia .z>.rule{{zoom:1.0577}} .en .ib .z>.eyebrow,.en .ib .z>h2,.en .ib .z>.rule{{zoom:0.9649}} .en .ic .z>.eyebrow,.en .ic .z>h2,.en .ic .z>.rule{{zoom:1.1000}} 
.ia .ins{{display:grid;grid-template-columns:1fr 1fr;gap:0 5mm}} .ia .ins span{{display:block}} .ib .z{{zoom:1.2}} .en .ib .z{{zoom:1.14}} .ic .z{{zoom:1.0}}
.tl{{margin-top:5mm;position:relative}} .tl:before{{content:"";position:absolute;left:17mm;top:2mm;bottom:2mm;width:.3mm;background:var(--gold);opacity:.7}}
.tl>div{{display:flex;position:relative;padding-bottom:3.6mm}} .tl>div:last-child{{padding-bottom:0}}
.tl>div:after{{content:"";position:absolute;left:16.15mm;top:1.5mm;width:2mm;height:2mm;border-radius:50%;background:var(--paper,#fdfdfb);border:.3mm solid var(--gold);box-sizing:border-box}}
.tl>div.yr:after{{background:var(--gold)}} .tl>div.no:after{{width:1.2mm;height:1.2mm;left:16.55mm;top:1.9mm;background:var(--gold);border:0}}
.tl i{{flex:0 0 14mm;font-style:normal;text-align:right;font:500 9pt/1.3 var(--hf);color:var(--green);letter-spacing:.04em;white-space:nowrap}} .tl .yr i{{font:500 13pt/1 'Cormorant Garamond',serif;letter-spacing:.02em}} .tl i small{{font-size:8pt}}
.tl>div>div{{margin-left:8mm}} .tl b{{display:block;font:600 8.8pt/1.35 var(--hf);color:var(--green);letter-spacing:.05em}} .tl span{{display:block;font-size:7.4pt;line-height:1.6;color:var(--soft);margin-top:.6mm}}
.en .tl i{{font-size:10.4pt;letter-spacing:0}} .en .tl .yr i{{font-size:13pt}} .en .tl b{{font-size:10.6pt;letter-spacing:0}} .en .tl span{{font-size:8.8pt;line-height:1.3}}
.ia .stats{{margin-top:5mm}} .ia .ins{{margin-top:6mm;border-top:.3mm solid var(--gold);padding-top:1.6mm}} .ia .ins>div{{margin-top:3.4mm}}
.ic .grp{{margin-top:3.6mm}} .ic .grp h3{{margin-bottom:.8mm}} .ic .grp li{{padding:1.3mm 0;font-size:9pt}} .en .ic .grp li{{font-size:10pt}} .en .ic .grp li small{{display:inline;margin-left:1.2mm;font-size:6.6pt}}
.ic h4{{font:600 10.5pt/1.3 var(--hf);letter-spacing:.1em;color:var(--green);margin-top:5mm;padding-top:4.2mm;border-top:.3mm solid var(--gold)}} .en .ic h4{{font-size:13pt;letter-spacing:.02em}}
.shots{{display:grid;gap:2mm;margin-top:4.5mm}} .shots.c4{{grid-template-columns:repeat(4,1fr)}} .shots.p3{{grid-template-columns:repeat(4,1fr);gap:2.4mm;margin-top:3.6mm}}
.shots figure{{margin:0}} .shots img{{display:block;width:100%;aspect-ratio:1;object-fit:cover;border-radius:1mm}} .shots.p3 img{{aspect-ratio:1}} .en .shots.p3 img{{aspect-ratio:4/3}} .shots .q img{{aspect-ratio:1;object-fit:contain;background:#fff;border:.25mm solid var(--line);padding:1.2mm;box-sizing:border-box;margin-top:2.6mm}} .shots .q figcaption{{color:var(--green);font-weight:600}} .en .ic svg{{width:78%!important}} .ic svg{{margin-top:3mm!important;width:84%;margin-left:auto;margin-right:auto}} .ic .shots svg{{width:auto!important}}
.shots figcaption{{font:500 6.4pt/1.2 var(--hf);letter-spacing:.06em;color:var(--soft);text-align:center;margin-top:1.2mm}} .en .shots figcaption{{font-size:7.6pt;letter-spacing:0}}
.ob .bp{{font:400 7.6pt/1.8 var(--hf);color:var(--ink);text-align:center;margin:3mm 2mm 0}} .en .ob .bp{{font-size:9pt;line-height:1.4}}
.ob .kom{{display:block;width:85%;margin-left:auto;margin-right:auto;height:auto;border-radius:1mm;margin-top:3mm}} .ob .mapw{{margin:4mm 0 0}}
.ob .binfo{{margin-top:6mm;border-top:.25mm solid var(--line)}} .ob .binfo>div{{display:flex;gap:3mm;padding:2.4mm 0;border-bottom:.25mm solid var(--line);align-items:baseline}}
.ob .binfo b{{flex:none;width:19mm;font:600 7.6pt/1.5 var(--hf);color:var(--green);letter-spacing:.06em}} .ob .binfo span{{font:400 7.2pt/1.6 var(--hf);color:var(--ink)}}
.en .ob .binfo b{{font-size:9pt;letter-spacing:0;width:25mm}} .en .ob .binfo span{{font-size:8.4pt;line-height:1.35}}
.ob .bbot{{position:absolute;left:0;right:0;bottom:38mm;text-align:center}} .ob .more2{{position:absolute;left:7mm;right:5mm;bottom:15mm;display:flex;gap:3mm}} .ob .more2 .more{{margin:0;gap:2.4mm;flex:1}} .ob .more2 .t{{font-size:6.8pt;letter-spacing:0;margin-top:0;white-space:nowrap}} .en .ob .more2 .t{{font-size:9pt}} .ob .bbot .addr{{position:static}}
.ob .qr .box{{padding:1.2mm;box-sizing:border-box;border-radius:1.2mm}} .ib p,.ib .ins span,.ib .more .s{{color:var(--ink)}} .ib .fieldbg{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:.3}} .ib .z,.ib>.more{{position:relative}} .ib>.more{{position:absolute}} .ib .cmp{{background:rgba(255,254,252,.72)}}
.ic h4.first{{border-top:0;margin-top:0;padding-top:0}} .ic h4 small{{font:600 5.8pt/1 'Cormorant Garamond','Shippori Mincho',serif;letter-spacing:.24em;color:var(--gold);margin-left:2.4mm}}
.leg{{display:flex;justify-content:center;gap:4mm;font-size:6.2pt;color:var(--soft);margin-top:.6mm}} .en .leg{{font-size:7.4pt}}
.leg i{{display:inline-block;width:2.2mm;height:2.2mm;border-radius:50%;margin-right:1mm;vertical-align:-.2mm}}
.ib .ins{{margin-top:9mm}} .ib .ins>div{{margin-top:6mm}} .ib .cmp{{margin-top:6mm}}
.oa .brew th,.oa .brew td{{padding:1.75mm .8mm}} .oa .tip{{margin-top:4.5mm}} .oa .shots{{margin-top:4mm}} .oa .shots img{{aspect-ratio:4/3}} .oa .brew tbody th,.oa .brew td{{white-space:nowrap}} .en .oa .z{{zoom:1.04}} .en .oa .brew th,.en .oa .brew td{{padding:1.5mm .6mm}}
.ia .ins svg,.ib .ins svg{{display:none}}
.cv{{background:var(--kinari);color:var(--ink)}}
.cv .ph{{position:absolute;left:0;bottom:0;width:100%;height:{B+94}mm;object-fit:cover;object-position:50% 70%}}
.cv .fade{{position:absolute;left:0;right:0;bottom:{B+70}mm;height:25mm;background:linear-gradient(0deg,rgba(255,254,252,0),#fffefc)}}
.cv .tx{{position:absolute;left:11mm;right:{B+10}mm;top:{B+17}mm}}
.cv .k{{font:600 6.8pt/1 var(--hf);letter-spacing:.3em;color:var(--gold)}} .en .cv .k{{font-size:8.4pt;letter-spacing:.14em}}
.cv h1{{font:500 18pt/1.62 var(--hf);letter-spacing:.12em;color:var(--green);margin-top:5mm}} .en .cv h1{{font-size:20pt;line-height:1.16;letter-spacing:.01em}}
.cv .sub{{font:italic 500 8.2pt/1.35 'Cormorant Garamond',serif;color:var(--gold);margin-top:4mm}} .en .cv .sub{{font:400 7.2pt/1.3 'Shippori Mincho',serif;letter-spacing:.12em}}
.cv .place{{font:400 7pt/1 var(--hf);letter-spacing:.2em;color:var(--soft)}} .en .cv .place{{font-size:8.4pt;letter-spacing:.12em}}
.cv .lg{{position:absolute;left:0;right:0;bottom:{B+11}mm;text-align:center}} .cv .lg span{{display:inline-block}} .cv .logo{{display:block;width:60mm}}
"""
    kom = '<img class="kom" src="img/kominka.jpg">' if (HERE / "img" / "kominka.jpg").exists() else ""
    info = "".join(f"<div><b>{h}</b><span>{p}</span></div>" for h, p in t["backInfo"])
    back = f"""<div style="text-align:center">
<img src="img/logo_ink.png" style="width:46mm;display:block;margin:0 auto 4mm">
<div style="font:500 9pt/1.7 var(--hf);letter-spacing:{'.1em' if d['lang']=='ja' else '.02em'};color:var(--green)">{t['tagLine']}</div>
<div style="width:9mm;height:.3mm;background:var(--gold);margin:4.5mm auto 4mm"></div>
</div>
<div class="mapw">{japan_map(d, t)}</div>
<p class="bp">{t['backP']}</p>
<div class="binfo">{info}</div>{kom}
<div class="bbot"><div class="addr"><b>{d['company']}</b>{d['addr']}</div></div>
<div class="more2">{"".join(f'<div class="more"><img src="img/{im}.svg"><div><div class="t">{a}</div><div class="s">{b}</div></div></div>' for im, a, b in ((d["shopQR"], d["shopH"], d["shopU"]), ("qr_yt", "YouTube", "@yusando")))}</div>"""
    cover = f"""<img class="ph" src="img/chabatake.jpg"><div class="fade"></div>
<div class="tx"><h1 style="margin-top:0">{t['tag']}</h1>
<div style="width:9mm;height:.3mm;background:var(--gold);margin:6mm 0 4mm"></div><div class="place">{d['place']}</div></div><div class="lg"><span><img class="logo" src="img/logo_white.png"></span></div>"""
    ab = (head(d, "aboutH", "aboutE") + f"<p>{t['tlLead']}</p>" + '<div class="tl">'
          + "".join(f'<div class="{"yr" if y[:1].isdigit() else ("" if y else "no")}"><i>{y}<small>{u}</small></i><div><b>{h}</b><span>{p}</span></div></div>' for y, u, h, p in t["tl"]) + '</div>')
    def shots(items, cls):
        return f'<div class="shots {cls}">' + "".join(f'<figure><img src="img/{f}.jpg"><figcaption>{c}</figcaption></figure>' for f, c in items) + '</div>'
    grp = teas(d, lead=False, foot=False).split('<div class="rule"></div>', 1)[1]
    tea = (head(d, "teaH", "teaE") + f'<h4 class="first">{t["cycH"]}<small>{t["cycE"]}</small></h4>' + cycle(d, t)
           + f'<h4>{t["lineH"]}<small>{t["lineE"]}</small></h4>' + grp.split('<div class="note">')[0] )
    out = f'<section class="sheet"><div class="pn oa"><div class="z">{brew(d)}{shots(t["cups"], "c4")}</div>{more(d, "brew")}</div><div class="pn ob">{back}</div><div class="pn oc cv">{cover}</div></section>'
    ins = f'<section class="sheet"><div class="pn ia"><div class="z">{ab}</div>{more(d, "about")}</div><div class="pn ib"><img class="fieldbg" src="img/chabatake_photo.jpg"><div class="z">{natural(d)}</div>{more(d, "natural")}</div><div class="pn ic"><div class="z">{tea}</div>{more(d, "teas")}</div>{field("#eeece0", "#e6e3d5", "15mm")}</section>'
    return doc(d, f"Yusando trifold {d['lang']}", (297+2*B, 210+2*B), out + ins, css)

# ---------- 2. A4 チラシ（片面） ----------
def flyer(d):
    M = B + 15
    css = f"""
body{{--kinari:#fffefc;--kinari2:#f7f5ee;--line:#e6e1d3}}
.hero{{height:{B+90}mm;position:relative;overflow:hidden}}
.hero .ph{{position:absolute;left:0;bottom:0;width:100%;height:60mm;object-fit:cover;object-position:50% 68%}}
.hero .fade{{position:absolute;left:0;right:0;bottom:38mm;height:22mm;background:linear-gradient(0deg,rgba(255,254,252,0),#fffefc)}}
.hero h1{{position:absolute;left:{M}mm;right:{M}mm;top:{B+15}mm;font:500 22pt/1.5 var(--hf);letter-spacing:.12em;color:var(--green)}} .en .hero h1{{font-size:24pt;line-height:1.16;letter-spacing:.01em}}
.hero .hr{{position:absolute;left:{M}mm;top:{B+33}mm;width:9mm;height:.3mm;background:var(--gold)}} .en .hero .hr{{top:{B+39}mm}}
.hero .place{{position:absolute;left:{M}mm;top:{B+37.5}mm;font:400 7.6pt/1 var(--hf);letter-spacing:.2em;color:var(--soft)}} .en .hero .place{{top:{B+43.5}mm;font-size:9pt;letter-spacing:.12em}}
.hero .logo{{position:absolute;right:{M}mm;bottom:9mm;width:62mm}}
.g2 .ins svg{{display:none}} .en .g2 p{{font-size:9.2pt}} .en .g2 .ins span{{font-size:8.4pt}}
.lead{{padding:6.5mm {M}mm 0;font-size:9.6pt;line-height:1.9;text-align:left}} .en .lead{{font-size:12pt;line-height:1.35}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:10mm;padding:6mm {M}mm 0}} .en .g2 .grp li small{{display:inline;margin-left:1.6mm}} .g2 .ins{{margin-top:3mm}} .g2 .ins>div{{margin-top:2mm}}
.strip{{margin:6mm {M}mm 0}} .strip .stats{{margin-top:0;gap:6mm}}
.call{{position:absolute;left:{M}mm;right:{M}mm;bottom:{B+19}mm;background:var(--kinari2);border-radius:2mm;padding:5mm 8mm;display:flex;align-items:center;gap:8mm}}
.call h3{{font:600 13pt/1.5 var(--hf);color:var(--green);letter-spacing:.1em}} .en .call h3{{font-size:17pt;letter-spacing:.01em;line-height:1.15}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:{B+12}mm;padding:0 {M}mm {B}mm;background:var(--kinari2);color:var(--soft);display:flex;align-items:center;justify-content:space-between;font-size:7.4pt;letter-spacing:.08em}}
.en .foot{{font-size:9pt}} .foot .lat{{font-size:9.6pt;letter-spacing:.12em}}
"""
    t = TRI[d["lang"]]
    h1 = t["tagLine"] if d["lang"] == "ja" else "Tea making that is kind to the earth<br>and to people, to mind and body."
    body = f"""<section class="sheet">
<div class="hero"><img class="ph" src="img/chabatake.jpg"><div class="fade"></div>
<h1>{h1}</h1><div class="hr"></div><div class="place">{d['place']}</div>
<img class="logo" src="img/logo_white.png"></div>
<p class="lead">{d['flyLead']}</p>
<div class="strip">{statsrow(d)}</div>
<div class="g2"><div>{natural(d)}</div><div>{teas(d, lead=False, foot=False)}</div></div>
<div class="call"><div style="flex:1"><h3>{d['callH']}</h3><div class="note" style="margin-top:2mm">{d['teaFoot']}<br>{d['tour']}</div></div>{qr(d,'shop','23mm')}{qr(d,'yt','23mm')}</div>
<div class="foot"><span>{d['foot']}</span><span class="lat">{d['footR']}</span></div>
</section>"""
    return doc(d, f"Yusando flyer {d['lang']}", (210+2*B, 297+2*B), body, css)

# ---------- 3. はがきサイズの同梱カード（両面） ----------
def card(d):
    M = B + 8
    css = f"""
.front{{padding:{B+12}mm {M+2}mm 0;text-align:center}}
body{{--kinari:#fffefc;--kinari2:#f7f5ee;--line:#e6e1d3}}
.front h1{{font:500 14pt/1.7 var(--hf);letter-spacing:.14em;color:var(--green)}} .en .front h1{{font-size:20pt;line-height:1.14;letter-spacing:.01em}}
.cph{{position:absolute;left:0;bottom:0;width:100%;height:{B+60}mm;object-fit:cover;object-position:50% 70%}} .cfade{{position:absolute;left:0;right:0;bottom:{B+38}mm;height:22mm;background:linear-gradient(0deg,rgba(255,254,252,0),#fffefc)}} .front{{position:relative;z-index:1}}
.front p{{color:var(--soft);text-align:center;font-size:7.6pt;line-height:1.9}} .en .front p{{font-size:9.6pt;line-height:1.3;text-align:center}}
.backp{{padding:{B+9}mm {M}mm 0}} .backp .brew th,.backp .brew td{{white-space:nowrap}}
.bot{{position:absolute;left:{M}mm;right:{M}mm;bottom:{B+8}mm;display:flex;align-items:flex-end;gap:5mm;border-top:.3mm solid var(--gold);padding-top:4mm}}
.bot .addr{{text-align:left;flex:1}}
"""
    front = f"""<section class="sheet"><img class="cph" src="img/chabatake.jpg"><div class="cfade"></div><div class="front">
<img class="logo" src="img/logo_ink.png" style="width:44mm;margin:0 auto;display:block">
<h1 style="margin-top:11mm">{d['thanksH']}</h1>
<div style="width:9mm;height:.3mm;background:var(--gold);margin:5.5mm auto"></div>
<p>{d['thanksP']}</p></div></section>"""
    back = f"""<section class="sheet"><div class="backp">{brew(d, tip=False, note=False)}</div>
<div class="bot"><div class="addr"><div style="font:500 {"6.6pt" if d["lang"]=="ja" else "7.4pt"}/1.5 var(--hf);color:var(--green);letter-spacing:{".06em" if d["lang"]=="ja" else "0"};margin-bottom:1.6mm">{TRI[d['lang']]['tagLine']}</div><b>{d['company']}</b>{d['addr']}</div>{qr(d,'shop','20mm')}</div></section>"""
    return doc(d, f"Yusando card {d['lang']}", (100+2*B, 148+2*B), front + back, css)

if __name__ == "__main__":
    for lang in ("ja", "en"):
        for key in LINKS:
            QRS[f"qr_{key}_{lang}"] = "https://" + link(lang, key)
    for name, url in QRS.items():
        segno.make(url, error="m").save(str(HERE / "img" / f"{name}.svg"), scale=10, border=0, dark="#2b2a26")
    for k, d in T.items():
        (HERE / f"trifold_{k}.html").write_text(trifold(d), encoding="utf-8")
        (HERE / f"flyer_{k}.html").write_text(flyer(d), encoding="utf-8")
        (HERE / f"card_{k}.html").write_text(card(d), encoding="utf-8")
    print("ok")
