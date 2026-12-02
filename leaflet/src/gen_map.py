"""日本地図（都道府県の形）を簡略化して map.json に書き出す。
元データ: https://github.com/dataofjapan/land の japan.geojson を引数で渡す。
  python3 gen_map.py japan.geojson
"""
import json, math, sys

g = json.load(open(sys.argv[1], encoding="utf-8"))
K = math.cos(math.radians(36))
TSUGE = (135.985, 34.63)   # 奈良市上深川町のあたり

def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [p[0] for p in polys]

def area(r):
    return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2

def dp(pts, eps):
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    st = [(0, len(pts) - 1)]
    while st:
        a, b = st.pop()
        (x1, y1), (x2, y2) = pts[a][:2], pts[b][:2]
        dx, dy = x2 - x1, y2 - y1; n = math.hypot(dx, dy) or 1e-12
        m, mi = 0, None
        for i in range(a + 1, b):
            d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / n
            if d > m: m, mi = d, i
        if mi is not None and m > eps:
            keep[mi] = True; st += [(a, mi), (mi, b)]
    return [p for p, k in zip(pts, keep) if k]

def path(rs, proj, eps, amin):
    out = []
    for r in rs:
        if area(r) < amin: continue
        h = len(r) // 2
        s = dp(r[:h + 1], eps)[:-1] + dp(r[h:], eps)
        if len(s) < 4: continue
        out.append("M" + "L".join("%.1f %.1f" % proj(p[0], p[1]) for p in s) + "Z")
    return "".join(out)

S = 15.0   # 1度あたりの大きさ
main = lambda lo, la: ((lo - 128.4) * K * S, (45.8 - la) * S)
oki = lambda lo, la: ((lo - 126.4) * K * S + 2, (27.2 - la) * S + 22)      # 沖縄は左上の枠に
SB = 150.0
big = lambda lo, la: ((lo - 135.5) * K * SB, (34.8 - la) * SB)

japan, nara, nara_big, okin = [], "", "", ""
for f in g["features"]:
    name = f["properties"].get("nam_ja") or f["properties"].get("name") or ""
    rs = rings(f["geometry"])
    if "沖縄" in name:
        okin = path([r for r in rs if 126 < r[0][0] < 129], oki, 0.02, 0.004)
        continue
    rs = [r for r in rs if r[0][1] > 30.0 and r[0][0] > 128.4]   # 小笠原・奄美などは省く
    d = path(rs, main, 0.035, 0.012)
    if "奈良" in name:
        nara = d
        nara_big = path(rs, big, 0.004, 0.0)
    else:
        japan.append(d)
json.dump({"japan": "".join(japan), "nara": nara, "okinawa": okin, "naraBig": nara_big,
           "dot": main(*TSUGE), "dotBig": big(*TSUGE), "naraC": main(135.87, 34.3)},
          open("map.json", "w"), ensure_ascii=False)
print("ok", len("".join(japan)), len(nara_big))
