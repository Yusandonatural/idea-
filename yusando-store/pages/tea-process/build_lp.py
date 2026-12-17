"""LP body (Shopify page) + Instagram carousel (1080x1350) for 悠三堂のお茶ができるまで."""
import pathlib, re
src = pathlib.Path(__file__).with_name("build.py").read_text(encoding="utf-8")
ns = {}; exec(src.split("CSS = ")[0].replace('"""LP', '"""x'), ns)  # ICON, S, GROUPS, svg
ICON, S, GROUPS, svg = ns["ICON"], ns["S"], ns["GROUPS"], ns["svg"]
here = pathlib.Path(__file__).parent

def rows_html(teas, sprite=False):
    out = []
    for ja, en, sj, se, steps in teas:
        ico = (lambda k: f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#mk-{k}"/></svg>') if sprite else svg
        li = "".join(f'<li><span class="ic">{ico(S[s][0])}</span><span class="lb">{S[s][1]}</span><span class="le">{S[s][2]}</span></li>' for s in steps.split())
        name = re.sub(r"（(.+)）", r'<span class="alt">（\1）</span>', ja)
        out.append(f'<div class="tea"><div class="nm"><b>{name}</b><i>{en}</i><span class="se">{sj}<em>{se}</em></span></div><ol>{li}</ol></div>')
    return "".join(out)

# ---------- LP (Shopify page body) ----------
LPCSS = """
.ysd-mk{--ink:#2b2a26;--green:#4f5f3a;--gold:#b89a5a;--line:#e3dccb;--paper:#faf7f0;--paper2:#f2ede1;margin:0 calc(50% - 50vw);width:100vw;background:var(--paper);color:var(--ink);font-family:'Shippori Mincho',serif;line-height:1.8;overflow-x:clip;text-align:left}
.ysd-mk *{box-sizing:border-box}
.ysd-mk .in{max-width:960px;margin:0 auto;padding:0 20px}
.ysd-mk .hero{background:var(--ink);padding:80px 0 64px;text-align:center}
.ysd-mk .hero p,.ysd-mk .hero h1{color:#fff !important}
.ysd-mk .hero .k{font-size:12px;letter-spacing:.3em;color:var(--gold) !important;margin:0 0 12px}
.ysd-mk .hero h1{font-family:inherit;font-weight:500;font-size:clamp(28px,6vw,46px);letter-spacing:.08em;line-height:1.4;margin:0 0 10px}
.ysd-mk .hero .en{font-family:Georgia,serif;font-style:italic;opacity:.85;margin:0 0 20px}
.ysd-mk .hero .lead{max-width:560px;margin:0 auto;opacity:.9}
.ysd-mk .nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;padding:28px 20px 0}
.ysd-mk .nav a{padding:5px 16px;border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--ink);text-decoration:none;font-size:14px}
.ysd-mk .nav a:hover{border-color:var(--green);color:var(--green)}
.ysd-mk section{padding:44px 0 8px;scroll-margin-top:20px}
.ysd-mk h2{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin:0 0 6px;font-family:inherit;font-weight:500;font-size:clamp(21px,4.4vw,26px);letter-spacing:.06em;line-height:1.4;border-bottom:1px solid var(--line);padding-bottom:12px;color:var(--ink)}
.ysd-mk h2 small{font-size:14px;color:var(--gold);letter-spacing:.12em;font-family:Georgia,serif;font-style:italic}
.ysd-mk .tea{display:grid;grid-template-columns:200px 1fr;align-items:center;gap:12px;padding:20px 0;border-bottom:1px dashed var(--line)}
.ysd-mk .nm b{display:block;font-weight:500;font-size:22px;letter-spacing:.04em;line-height:1.35}
.ysd-mk .nm .alt{display:block;font-size:14px;letter-spacing:0}
.ysd-mk .nm i{display:block;font-size:13px;color:var(--green);font-family:Georgia,serif;margin-top:2px}
.ysd-mk .se{display:inline-block;margin-top:8px;font-size:13px;background:var(--paper2);border:1px solid var(--line);border-radius:999px;padding:1px 10px}
.ysd-mk .se em{font-style:normal;font-size:11px;opacity:.65;margin-left:6px;font-family:Georgia,serif}
.ysd-mk ol{list-style:none;margin:0;padding:0;display:flex}
.ysd-mk li{flex:1 1 0;max-width:124px;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}
.ysd-mk li+li::before{content:"";position:absolute;top:29px;right:50%;width:100%;border-top:1px dashed #cfc6b0;z-index:0}
.ysd-mk .ic{position:relative;z-index:1;width:58px;height:58px;border-radius:50%;background:#fff;border:1px solid var(--line);color:var(--green);display:flex;align-items:center;justify-content:center}
.ysd-mk .ic svg{width:30px;height:30px}
.ysd-mk .lb{margin-top:8px;font-size:14px;line-height:1.3;padding:0 2px}
.ysd-mk .le{font-size:11px;color:#8a8577;font-family:Georgia,serif;margin-top:2px;line-height:1.3}
.ysd-mk .words{padding-top:56px;padding-bottom:8px}
.ysd-mk .words dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:18px 0 0}
.ysd-mk .words div{background:#fff;border:1px solid var(--line);border-radius:6px;padding:14px 16px}
.ysd-mk .words dt{font-weight:500;color:var(--green)}
.ysd-mk .words dd{margin:4px 0 0;font-size:14px}
.ysd-mk .cta{text-align:center;padding-top:48px;padding-bottom:56px}
.ysd-mk .btn{display:inline-block;margin:6px;background:var(--gold);color:#fff !important;text-decoration:none;padding:12px 28px;border-radius:4px;letter-spacing:.06em}
.ysd-mk .btn.ghost{background:none;color:var(--ink) !important;border:1px solid var(--ink)}
.ysd-mk .close{background:var(--ink);text-align:center;padding:56px 0}
.ysd-mk .close p{color:#fff !important;margin:0}
.ysd-mk .close .c1{font-size:clamp(18px,4vw,22px)}
.ysd-mk .close .c2{opacity:.8;font-size:14px;margin-top:6px}
.ysd-mk .close .sg{color:var(--gold) !important;margin-top:16px;font-size:13px;letter-spacing:.2em}
.ysd-mk br.sp{display:none}
@media (max-width:700px){
  .ysd-mk br.sp{display:inline}
  .ysd-mk .tea{grid-template-columns:1fr;gap:14px}
  .ysd-mk .nm{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 10px}
  .ysd-mk .nm b{font-size:20px}.ysd-mk .nm .alt{display:inline}
  .ysd-mk .se{margin-top:0}
  .ysd-mk .ic{width:44px;height:44px}.ysd-mk .ic svg{width:24px;height:24px}
  .ysd-mk li+li::before{top:22px}
  .ysd-mk .lb{font-size:12px}.ysd-mk .le{font-size:10px}
}
"""
WORDS = [("萎凋（いちょう）", "摘んだ葉をしばらく置き、しおれさせること。香りが生まれます。"),
         ("揉捻（じゅうねん）", "葉を揉んで形を整え、味が出やすくすること。"),
         ("発酵", "番茶では、樽に詰めて微生物の力で発酵させます。紅茶の「発酵」は葉の酸化のことです。"),
         ("ほうじ加工", "高い温度で焙って、香ばしく仕上げること。")]
groups_lp, nav = [], []
SPRITE = "".join(f'<symbol id="mk-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in ICON.items())
for i, (gja, gen, teas) in enumerate(GROUPS, 1):
    nav.append(f'<a href="#mk-{i}">{gja}</a>')
    groups_lp.append(f'<section id="mk-{i}"><div class="in"><h2>{gja}<small>{gen}</small></h2>{rows_html(teas, True)}</div></section>')
body = f"""<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;700&display=swap" rel="stylesheet">
<style>{LPCSS}</style>
<div class="ysd-mk">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{SPRITE}</defs></svg>
<header class="hero"><div class="in"><p class="k">FROM LEAF TO CUP</p><h1>悠三堂の<br class="sp">お茶ができるまで</h1><p class="en">How each Yusando tea is made</p>
<p class="lead">同じお茶の木の葉でも、摘む季節と作り方で、まったく違うお茶になります。都祁の畑で、農薬も肥料も使わずに育てた葉を、季節ごとの方法でお茶にしています。</p></div></header>
<nav class="nav" aria-label="お茶の種類">{''.join(nav)}</nav>
{''.join(groups_lp)}
<div class="in words"><h2>ことばの説明<small>Glossary</small></h2><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in WORDS)}</dl></div>
<div class="in cta"><a class="btn" href="/collections/all">お茶を見る</a><a class="btn ghost" href="/pages/brewing-guide">淹れ方ガイド</a></div>
<footer class="close"><div class="in"><p class="c1">自然と人間に、やさしいお茶を。</p><p class="c2">2015年から、農薬も肥料も使わずに育てています。</p><p class="sg">奈良・都祁 ｜ 悠三堂</p></div></footer>
</div>"""
(here / "body.html").write_text(body, encoding="utf-8")
(here / "lp-preview.html").write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LP preview</title><style>body{{margin:0;background:#faf7f0}}.ysd-mk{{margin:0!important;width:100%!important}}</style></head><body>{body}</body></html>', encoding="utf-8")

# ---------- Instagram carousel ----------
IGCSS = LPCSS.replace(".ysd-mk{", ".ysd-x{") + """
body{margin:0}
.ig{width:1080px;height:1350px;background:#faf7f0;color:#2b2a26;font-family:'Shippori Mincho',serif;position:relative;overflow:hidden;display:flex;flex-direction:column}
.ig .top{padding:64px 64px 0}
.ig .k{font-size:16px;letter-spacing:.35em;color:#b89a5a;margin:0}
.ig h2{display:flex;align-items:baseline;gap:16px;margin:10px 0 0;font-weight:500;font-size:44px;letter-spacing:.06em;border-bottom:1px solid #e3dccb;padding-bottom:18px}
.ig h2 small{font-size:20px;color:#b89a5a;font-family:Georgia,serif;font-style:italic;letter-spacing:.08em}
.ig .body{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:8px 64px}
.ig .tea{display:grid;grid-template-columns:250px 1fr;align-items:center}
.ig .nm b{display:block;font-weight:500;font-size:34px;letter-spacing:.04em;line-height:1.25}
.ig .nm .alt{display:block;font-size:20px;letter-spacing:0}
.ig .nm i{display:block;font-size:18px;color:#4f5f3a;font-family:Georgia,serif;margin-top:2px}
.ig .se{display:inline-block;margin-top:10px;font-size:18px;background:#f2ede1;border:1px solid #e3dccb;border-radius:999px;padding:2px 14px}
.ig .se em{font-style:normal;font-size:14px;opacity:.65;margin-left:8px;font-family:Georgia,serif}
.ig ol{list-style:none;margin:0;padding:0;display:flex}
.ig li{flex:0 0 125px;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}
.ig li+li::before{content:"";position:absolute;top:36px;right:50%;width:125px;border-top:2px dashed #cfc6b0;z-index:0}
.ig .ic{position:relative;z-index:1;width:72px;height:72px;border-radius:50%;background:#fff;border:1.5px solid #e3dccb;color:#4f5f3a;display:flex;align-items:center;justify-content:center}
.ig .ic svg{width:38px;height:38px}
.ig .lb{margin-top:10px;font-size:20px;line-height:1.25}
.ig .le{font-size:14px;color:#8a8577;font-family:Georgia,serif;margin-top:3px}
.ig .foot{display:flex;justify-content:space-between;align-items:center;padding:24px 64px 40px;font-size:16px;letter-spacing:.2em;color:#b89a5a}
.ig .foot .pg{font-family:Georgia,serif;letter-spacing:.1em;color:#8a8577}
.cover{background:#2b2a26;color:#fff;justify-content:center;align-items:center;text-align:center}
.cover .k{font-size:20px}
.cover h1{font-weight:500;font-size:76px;letter-spacing:.1em;line-height:1.35;margin:24px 0 16px}
.cover .en{font-family:Georgia,serif;font-style:italic;font-size:28px;opacity:.85;margin:0}
.cover .bar{width:60px;height:2px;background:#b89a5a;margin:44px auto}
.cover .lead{font-size:26px;line-height:1.9;opacity:.9;margin:0}
.cover .lead small{display:block;font-family:Georgia,serif;font-size:19px;opacity:.75;margin-top:14px;line-height:1.6}
.cover .row{display:flex;gap:22px;justify-content:center;margin-top:60px}
.cover .row span{width:84px;height:84px;border-radius:50%;border:1.5px solid rgba(184,154,90,.6);display:flex;align-items:center;justify-content:center;color:#b89a5a}
.cover .row svg{width:42px;height:42px}
.cover .sg{position:absolute;bottom:56px;left:0;right:0;color:#b89a5a;letter-spacing:.3em;font-size:18px}
.cover .logo{width:320px;height:auto;margin:0 0 56px}
.ig .foot .brand{display:flex;align-items:center;gap:14px}
.ig .foot img{height:28px;width:auto;display:block}
/* per-slide backgrounds */
.t-green{background:#4f5f3a;color:#faf7f0}
.t-green .k,.t-green h2 small{color:#e0c98f}
.t-green h2{border-color:rgba(250,247,240,.28)}
.t-green .nm i{color:#d4dcbf}
.t-green .se{background:rgba(250,247,240,.12);border-color:rgba(250,247,240,.35)}
.t-green li+li::before{border-top-color:rgba(250,247,240,.45)}
.t-green .ic{border-color:transparent}
.t-green .le{color:#cdd3bd}
.t-green .foot{color:#e0c98f}.t-green .foot .pg{color:#cdd3bd}
.t-gold{background:#dccaa2}
.t-gold .k,.t-gold h2 small{color:#7a5f2a}
.t-gold h2{border-color:#b9a175}
.t-gold .se{background:#efe5cf;border-color:#c4ad80}
.t-gold li+li::before{border-top-color:#a48b5c}
.t-gold .ic{border-color:#c4ad80}
.t-gold .le{color:#6b5e45}
.t-gold .foot{color:#7a5f2a}.t-gold .foot .pg{color:#6b5e45}
"""
import base64
def logo(c): return "data:image/png;base64," + base64.b64encode((here / "assets" / f"wordmark-{c}.png").read_bytes()).decode()
THEMES = [("t-green", "white"), ("t-gold", "green"), ("", "green")]
slides = []
slides.append(f"""<div class="ig cover"><img class="logo" src="{logo('gold')}" alt="悠三堂"><p class="k">FROM LEAF TO CUP</p><h1>悠三堂の<br>お茶ができるまで</h1><p class="en">How each Yusando tea is made</p><div class="bar"></div>
<p class="lead">同じ茶の木の葉が、<br>季節と作り方で、13のお茶に。<small>One tea plant. Thirteen teas,<br>shaped by the season and the craft.</small></p>
<div class="row">{''.join(f'<span>{svg(k)}</span>' for k in ['harvest','steam','roll','ferment','roast'])}</div><p class="sg">奈良・都祁 ｜ 悠三堂</p></div>""")
n = len(GROUPS) + 1
for i, (gja, gen, teas) in enumerate(GROUPS, 2):
    th, lc = THEMES[i - 2]
    slides.append(f'<div class="ig {th}"><div class="top"><p class="k">FROM LEAF TO CUP</p><h2>{gja}<small>{gen}</small></h2></div><div class="body">{rows_html(teas)}</div><div class="foot"><span class="brand"><img src="{logo(lc)}" alt="YUSANDO"></span><span class="pg">{i} / {n}</span></div></div>')
igdir = here / "insta"; igdir.mkdir(exist_ok=True)
for i, s in enumerate(slides, 1):
    (igdir / f"slide{i}.html").write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;700&display=swap" rel="stylesheet"><style>{IGCSS}</style></head><body>{s}</body></html>', encoding="utf-8")
print("ok", len(slides))
