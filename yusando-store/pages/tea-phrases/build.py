P=[("自然栽培のお茶です。","Shizen saibai no ocha desu.","This is natural-farming tea."),
("農薬を使いません。","Nōyaku o tsukaimasen.","We use no pesticides."),
("肥料も使いません。","Hiryō mo tsukaimasen.","We use no fertilizer either."),
("奈良のお茶です。","Nara no ocha desu.","It's tea from Nara."),
("私たちの畑で作りました。","Watashitachi no hatake de tsukurimashita.","We made it on our own farm."),
("飲んでみてください。","Nonde mite kudasai.","Please try it."),
("試飲できます。","Shiin dekimasu.","You can taste it."),
("やさしい味です。","Yasashii aji desu.","It has a gentle taste."),
("甘いです。","Amai desu.","It's sweet."),
("苦くないです。","Nigakunai desu.","It isn't bitter."),
("香ばしいです。","Kōbashii desu.","It has a toasty aroma."),
("カフェインが少ないです。","Kafein ga sukunai desu.","It's low in caffeine."),
("夜も飲めます。","Yoru mo nomemasu.","You can drink it at night too."),
("一番人気です。","Ichiban ninki desu.","It's our most popular."),
("おすすめです。","Osusume desu.","I recommend it."),
("お湯を入れて、二分です。","Oyu o irete, ni-fun desu.","Pour hot water and wait 2 minutes."),
("二回、三回飲めます。","Ni-kai, san-kai nomemasu.","You can brew it 2 or 3 times."),
("ギフトにいいです。","Gifuto ni ii desu.","It's good as a gift."),
("のしもできます。","Noshi mo dekimasu.","We can add noshi gift paper."),
("ありがとうございます。","Arigatō gozaimasu.","Thank you very much.")]
css="""<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;700&display=swap" rel="stylesheet">
<style>
.ysd-phr{margin:0 calc(50% - 50vw);width:100vw;background:#faf7f0;color:#2b2a26;font-family:'Shippori Mincho',Georgia,serif;line-height:1.7;overflow-x:hidden}
.ysd-phr *{box-sizing:border-box}
.ysd-phr .in{max-width:760px;margin:0 auto;padding:0 20px}
.ysd-phr .hero{background:#2b2a26;padding:64px 0 48px;text-align:center}
.ysd-phr .hero p,.ysd-phr .hero h1{color:#fff !important}
.ysd-phr .hero .k{font-size:12px;letter-spacing:.3em;color:#b89a5a !important;margin:0 0 10px}
.ysd-phr .hero h1{font-size:clamp(26px,6vw,40px);margin:0 0 14px;font-family:inherit;letter-spacing:.04em;line-height:1.4}
.ysd-phr .hero .lead{max-width:520px;margin:0 auto;opacity:.9}
.ysd-phr .list{list-style:none;margin:0;padding:40px 0 56px;display:grid;gap:12px;counter-reset:n}
.ysd-phr .list li{counter-increment:n;background:#fff;border:1px solid #e3dccb;border-radius:6px;padding:14px 16px 14px 56px;position:relative}
.ysd-phr .list li::before{content:counter(n);position:absolute;left:14px;top:16px;width:30px;height:30px;border-radius:50%;background:#4f5f3a;color:#fff;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700}
.ysd-phr .ja{font-size:20px;font-weight:700;margin:0;color:#2b2a26}
.ysd-phr .ro{margin:2px 0 0;color:#4f5f3a;font-style:italic;font-family:Georgia,serif}
.ysd-phr .en{margin:2px 0 0;font-size:14px;opacity:.75;font-family:system-ui,-apple-system,sans-serif}
.ysd-phr .close{background:#2b2a26;text-align:center;padding:48px 0}
.ysd-phr .close p{color:#fff !important;margin:0}
.ysd-phr .close .sg{color:#b89a5a !important;margin-top:14px;font-size:13px;letter-spacing:.2em}
.ysd-phr .btn{display:inline-block;margin-top:18px;background:#b89a5a;color:#fff !important;text-decoration:none;padding:12px 28px;border-radius:4px;letter-spacing:.06em}
</style>"""
items="".join(f'<li><p class="ja">{j}</p><p class="ro">{r}</p><p class="en">{e}</p></li>' for j,r,e in P)
html=f"""{css}
<div class="ysd-phr">
<header class="hero"><div class="in"><p class="k">TEA JAPANESE</p><h1>お茶の日本語 20</h1><p class="lead">Simple Japanese for talking about tea. Each phrase comes with how to say it and what it means.</p></div></header>
<div class="in"><ol class="list">{items}</ol></div>
<footer class="close"><div class="in"><p>自然と人間に、やさしいお茶を。</p><p style="opacity:.8;font-size:14px">Tea that is kind to nature and to people.</p><a class="btn" href="/collections/all">Shop our teas</a><p class="sg">奈良・都祁 ｜ 悠三堂</p></div></footer>
</div>"""
open("body.html","w").write(html)
open("preview.html","w").write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="margin:0">'+html)
