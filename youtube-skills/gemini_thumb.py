#!/usr/bin/env python3
"""YUSANDO CHANNEL のサムネ案（A/B/C）を Gemini の画像生成APIで作る。

APIキーは環境の Network secrets（host: generativelanguage.googleapis.com,
header: x-goog-api-key）から自動で付くので、このスクリプトはキーを持たない。

使い方:
  python3 gemini_thumb.py --photo guest.jpg --logo yusando_logo_white.png \
      --title "時間が耕す" --sub "自然栽培29年の答え" --line "土は急がない／時間が耕す" \
      --name "自然栽培29年　橋本進" --out out_dir [--variants A,B,C] [--model MODEL]
  python3 gemini_thumb.py --list-models   # 使える画像モデルを確認
"""
import argparse, base64, json, mimetypes, os, sys, urllib.request

API = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-2.5-flash-image")

COMMON = """YouTubeサムネイル（1280×720、横長16:9）を1枚作ってください。
・1枚目の画像（ゲストの写真）の人物はそのまま使う。顔・体・服装を描き直したり、別人にしたりしない。暖色・やや暗めに補正するだけ
・2枚目の画像（白いロゴ）を右上に小さく置く
・文字は日本語を正確に、指定どおりの文字だけを書く。誤字・余計な文字・英語の飾り文字を入れない
・書体は明朝体（しっぽり明朝ExtraBoldの雰囲気）。色は白と金(#ECC470)。黒い縁取り文字は使わない
・文字は少なく上品に。煽る表現・誰かを批判する表現は入れない
・右下に小さく「{name}」"""

VARIANTS = {
    "A": """・左側に墨色のグラデーション。左側に大きな縦書きタイトル「{title}」（白、1列5字以内）
・その隣に金色の縦書きサブ「{sub}」、間に金の細い縦線を1本""",
    "B": """・ゲストの顔を大きくアップ
・大きな横書き2行「{line1}」（白）／「{line2}」（金）
・左上に朱色(#C44E34)の小さなタグ「{tag}」（白文字）""",
    "C": """・写真全体を見せる
・下部に黒のグラデーションの帯、その上に決め台詞2行「{line1}」（白）／「{line2}」（金）""",
}


def call(path, body=None):
    req = urllib.request.Request(f"{API}/{path}", data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def part(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    return {"inline_data": {"mime_type": mime, "data": base64.b64encode(open(path, "rb").read()).decode()}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list-models", action="store_true")
    ap.add_argument("--photo"); ap.add_argument("--logo")
    ap.add_argument("--title", default=""); ap.add_argument("--sub", default="")
    ap.add_argument("--line", default="", help="決め台詞を／で2行に分けて")
    ap.add_argument("--tag", default="自然栽培"); ap.add_argument("--name", default="")
    ap.add_argument("--variants", default="A,B,C"); ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--out", default="thumbs")
    a = ap.parse_args()

    if a.list_models:
        for m in call("models?pageSize=200").get("models", []):
            if "image" in m["name"]:
                print(m["name"], "-", m.get("displayName", ""))
        return
    if not a.photo or not a.logo:
        sys.exit("--photo と --logo が必要です")
    l1, _, l2 = a.line.partition("／")
    os.makedirs(a.out, exist_ok=True)
    for v in a.variants.split(","):
        prompt = (COMMON + "\n" + VARIANTS[v]).format(name=a.name, title=a.title, sub=a.sub,
                                                      line1=l1, line2=l2, tag=a.tag)
        body = {"contents": [{"parts": [{"text": prompt}, part(a.photo), part(a.logo)]}],
                "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9"}}}
        res = call(f"models/{a.model}:generateContent", body)
        imgs = [p["inlineData"]["data"] for c in res.get("candidates", [])
                for p in c.get("content", {}).get("parts", []) if "inlineData" in p]
        if not imgs:
            print(v, "画像が返りませんでした:", json.dumps(res, ensure_ascii=False)[:400]); continue
        out = os.path.join(a.out, f"thumb_{v}.png")
        open(out, "wb").write(base64.b64decode(imgs[0]))
        print(v, "->", out)


if __name__ == "__main__":
    main()
