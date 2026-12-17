"""悠三堂のお茶ができるまで — infographic (ja + en). Writes preview.html."""
import html, pathlib

ICON = {
 "harvest": '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l8-8"/>',
 "flower":  '<circle cx="12" cy="10" r="2"/><path d="M12 8c-1-3 1-5 0-5M12 8c1-3 3-3 3-1M10 10c-3-1-5 1-5 0M14 10c3-1 5 1 5 0M11 12c-2 2-2 4-3 4M13 12c2 2 2 4 3 4"/><path d="M12 12v9"/>',
 "steam":   '<path d="M8 3c-1.5 1.5 1.5 3 0 5M12 3c-1.5 1.5 1.5 3 0 5M16 3c-1.5 1.5 1.5 3 0 5"/><path d="M4 12h16l-2 8H6z"/>',
 "roll":    '<path d="M12 4a8 8 0 1 1-8 8"/><path d="M12 8a4 4 0 1 1-4 4"/><path d="M4 7v5h5"/>',
 "dry":     '<path d="M3 8c3-2 6 2 9 0s6 2 9 0M3 13c3-2 6 2 9 0s6 2 9 0M3 18c3-2 6 2 9 0s6 2 9 0"/>',
 "roast":   '<path d="M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-4.5 2.5-7 1.5 1 2.5 3 2.5 5"/>',
 "pan":     '<path d="M3 12h13a0 0 0 0 1 0 0 6 6 0 0 1-6 6H9a6 6 0 0 1-6-6z"/><path d="M16 13l5-2"/><path d="M7 9c0-1 1-1 1-2M11 9c0-1 1-1 1-2"/>',
 "wither":  '<path d="M4 6c6 0 12 3 14 10-6 1-12-3-14-10z"/><path d="M4 6c4 4 8 7 14 10"/><path d="M18 16c1 2 1 3 0 5"/>',
 "stir":    '<path d="M20 12a8 8 0 0 1-14 5"/><path d="M4 12a8 8 0 0 1 14-5"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 "ferment": '<path d="M7 4h10M8 4v3c-2 1-3 3-3 6v5a3 3 0 0 0 3 3h8a3 3 0 0 0 3-3v-5c0-3-1-5-3-6V4"/><circle cx="10" cy="15" r="1.2"/><circle cx="14" cy="12" r="1"/><circle cx="14" cy="17" r="1.5"/>',
 "oxid":    '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><circle cx="11" cy="12" r="1"/><circle cx="14" cy="9" r="1"/><circle cx="9" cy="16" r="1"/>',
 "barrel":  '<path d="M7 3h10c2 5 2 13 0 18H7C5 16 5 8 7 3z"/><path d="M5.6 8h12.8M5.6 16h12.8"/>',
 "boil":    '<path d="M4 10h16v6a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M2 10h20"/><path d="M9 6c0-1 1-1 1-2M14 6c0-1 1-1 1-2"/>',
 "crush":   '<path d="M4 20L20 4"/><path d="M14 4h6v6"/><path d="M5 9l2 1M9 5l1 2M15 17l2 1M17 13l1 2M8 15l1 1"/>',
 "mill":    '<ellipse cx="12" cy="7" rx="8" ry="3"/><path d="M4 7v4c0 1.7 3.6 3 8 3s8-1.3 8-3V7"/><path d="M4 14v3c0 1.7 3.6 3 8 3s8-1.3 8-3v-3"/><path d="M12 4V1"/>',
}
S = {  # step key -> (icon, ja, en)
 "harvest": ("harvest", "収穫", "Harvest"), "flower": ("flower", "花と葉を収穫", "Leaves + flowers"),
 "steam": ("steam", "蒸し", "Steam"), "roll": ("roll", "揉捻", "Roll"), "dry": ("dry", "乾燥", "Dry"),
 "roast": ("roast", "ほうじ加工", "Roast"), "pan": ("pan", "釜炒り", "Pan-fire"), "wither": ("wither", "萎凋", "Wither"),
 "stir": ("stir", "攪拌", "Toss"), "ferment": ("ferment", "発酵", "Ferment"), "oxid": ("oxid", "酸化発酵", "Oxidize"),
 "barrel": ("barrel", "樽詰め", "Pack in barrels"), "boil": ("boil", "煮る", "Boil"), "crush": ("crush", "粉砕", "Cut"),
 "dry_nr": ("dry", "乾燥（揉まない）", "Dry (unrolled)"), "mill": ("mill", "石臼で挽く", "Stone-grind"),
}
GROUPS = [
 ("緑茶", "Green tea", [
   ("煎茶", "Sencha", "5月", "May", "harvest steam roll dry"),
   ("ほうじ茶", "Hojicha", "6〜7月", "Jun–Jul", "harvest steam roll dry roast"),
   ("釜炒り茶", "Kamairicha", "5月", "May", "harvest pan roll dry"),
   ("碾茶・抹茶", "Tencha & Matcha", "5月", "May", "harvest steam dry_nr mill"),
 ]),
 ("紅茶・烏龍茶・白茶", "Black, oolong & white tea", [
   ("和紅茶", "Wakocha (black tea)", "6〜7月", "Jun–Jul", "harvest wither roll ferment dry"),
   ("烏龍茶", "Oolong", "6月", "Jun", "harvest wither stir pan roll dry"),
   ("白茶", "White tea", "4〜5月", "Apr–May", "harvest wither dry"),
 ]),
 ("悠三堂の番茶", "Yusando's bancha", [
   ("はるばんちゃ（大五郎番茶）", "Haru bancha (Daigoro bancha)", "3月", "Mar", "harvest dry roast"),
   ("三年番茶", "Sannen bancha", "1〜2月", "Jan–Feb", "harvest crush dry roast"),
   ("はなばんちゃ", "Hana bancha", "10〜11月", "Oct–Nov", "flower dry"),
   ("くろばんちゃ", "Kuro bancha", "9月", "Sep", "harvest boil roll barrel ferment dry"),
   ("あかばんちゃ", "Aka bancha", "9月", "Sep", "harvest roll oxid barrel ferment dry"),
   ("しろばんちゃ", "Shiro bancha", "6〜7月", "Jun–Jul", "harvest wither dry"),
 ]),
]
def svg(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'
rows = []
for gja, gen, teas in GROUPS:
    rows.append(f'<h2><span>{gja}</span><small>{gen}</small></h2>')
    for ja, en, sj, se, steps in teas:
        li = "".join(f'<li><span class="ic">{svg(S[s][0])}</span><span class="lb">{S[s][1]}</span><span class="le">{S[s][2]}</span></li>' for s in steps.split())
        rows.append(f'<div class="tea"><div class="nm"><b>{ja}</b><i>{en}</i><span class="se">{sj}<em>{se}</em></span></div><ol>{li}</ol></div>')
CSS = """
*{box-sizing:border-box}body{margin:0;background:#faf7f0}
.ysd-tp2{width:1080px;margin:0 auto;background:#faf7f0;color:#2b2a26;font-family:'Shippori Mincho',serif;padding:72px 64px 0}
.k{font-size:15px;letter-spacing:.35em;color:#b89a5a;margin:0 0 10px;text-align:center}
h1{font-weight:500;font-size:48px;letter-spacing:.08em;margin:0;text-align:center}
.sub{text-align:center;margin:10px 0 0;font-size:19px;color:#4f5f3a;font-style:italic;font-family:Georgia,serif}
.bar{width:44px;height:2px;background:#b89a5a;margin:22px auto 8px}
h2{display:flex;align-items:baseline;gap:14px;margin:44px 0 6px;font-weight:500;font-size:24px;letter-spacing:.08em;border-bottom:1px solid #e3dccb;padding-bottom:10px}
h2 small{font-size:14px;color:#b89a5a;letter-spacing:.12em;font-family:Georgia,serif;font-style:italic}
.tea{display:grid;grid-template-columns:196px 1fr;align-items:center;padding:18px 0;border-bottom:1px dashed #e3dccb}
.nm b{display:block;font-weight:500;font-size:24px;letter-spacing:.04em;line-height:1.3}
.nm i{display:block;font-size:13px;color:#4f5f3a;font-family:Georgia,serif;margin-top:2px}
.se{display:inline-block;margin-top:8px;font-size:13px;background:#f2ede1;border:1px solid #e3dccb;border-radius:999px;padding:1px 10px}
.se em{font-style:normal;font-size:11px;opacity:.65;margin-left:6px;font-family:Georgia,serif}
ol{list-style:none;margin:0;padding:0;display:flex}
li{flex:0 0 128px;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}
li+li::before{content:"";position:absolute;top:30px;left:-64px;width:128px;border-top:1px dashed #cfc6b0;z-index:0}
.ic{position:relative;z-index:1;width:60px;height:60px;border-radius:50%;background:#fff;border:1px solid #e3dccb;color:#4f5f3a;display:flex;align-items:center;justify-content:center}
.ic svg{width:32px;height:32px}
.lb{margin-top:8px;font-size:15px;line-height:1.3;padding:0 4px}
.le{font-size:11px;color:#8a8577;font-family:Georgia,serif;margin-top:2px}
.foot{margin:48px -64px 0;background:#2b2a26;color:#fff;text-align:center;padding:40px 0 44px}
.foot p{margin:0}.foot .c1{font-size:22px;letter-spacing:.06em}.foot .c2{opacity:.8;font-size:14px;margin-top:6px;font-family:Georgia,serif}
.foot .sg{color:#b89a5a;letter-spacing:.25em;font-size:14px;margin-top:16px}
"""
page = f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>悠三堂のお茶ができるまで</title>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;500;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="ysd-tp2"><p class="k">FROM LEAF TO CUP</p><h1>悠三堂のお茶ができるまで</h1><p class="sub">How each Yusando tea is made</p><div class="bar"></div>
{''.join(rows)}
<div class="foot"><p class="c1">自然と人間に、やさしいお茶を。</p><p class="c2">Tea that is kind to nature and to people.</p><p class="sg">奈良・都祁 ｜ 悠三堂</p></div></div></body></html>"""
out = pathlib.Path(__file__).with_name("preview.html"); out.write_text(page, encoding="utf-8"); print(out)
