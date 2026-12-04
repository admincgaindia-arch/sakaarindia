"""Render a 1080x1080 Hindi social card for each item in data/yojana-updates.json.

Output: assets/social/<djb2(id)>.jpg  (same hash is computed by the n8n social-post workflow)
Run from the repo root:  python tools/social/make_cards.py
Needs: pip install playwright && playwright install chromium
"""
import html, json, os, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = pathlib.Path(__file__).resolve().parent / "fonts"
OUT = ROOT / "assets" / "social"
EMBLEM = ROOT / "assets" / "sakaar-emblem.png"
SKY = ROOT / "assets" / "monuments-gold.svg"

LEVEL_HI = {"Central": "केंद्र सरकार", "Haryana": "हरियाणा", "Delhi": "दिल्ली"}
CAT_HI = {"Farmers": "किसान", "Women & SHG": "महिलाएँ व SHG", "Youth & Skills": "युवा व कौशल", "MSME & Business": "MSME व व्यापार",
          "Students": "विद्यार्थी", "Startups": "स्टार्टअप", "Artisans": "कारीगर", "Social Welfare": "सामाजिक कल्याण", "Housing": "आवास", "Health": "स्वास्थ्य"}


def djb2(s: str) -> str:
    h = 5381
    for ch in s:
        h = ((h * 33) + ord(ch)) & 0xFFFFFFFF
    return format(h, "08x")


def font_face(name, file, weight):
    return f"@font-face{{font-family:'{name}';src:url('{(FONTS / file).as_uri()}') format('woff2');font-weight:{weight};}}"


def card_html(item):
    hi = item.get("hi") or {}
    e = lambda s: html.escape(str(s or "").strip())
    title = e(hi.get("t"))
    what = e(hi.get("w"))
    who = e(hi.get("who"))
    level = e(LEVEL_HI.get(item.get("level"), item.get("level") or ""))
    cat = e(CAT_HI.get(item.get("cat"), item.get("cat") or ""))
    size = 64 if len(title) < 60 else 56 if len(title) < 90 else 48
    faces = "".join([
        font_face("NSD", "noto-serif-devanagari-devanagari-400-normal.woff2", 400),
        font_face("NSD", "noto-serif-devanagari-devanagari-700-normal.woff2", 700),
        font_face("NSD", "noto-serif-devanagari-latin-400-normal.woff2", 400),
        font_face("NSD", "noto-serif-devanagari-latin-700-normal.woff2", 700),
        font_face("Cinzel", "cinzel-latin-700-normal.woff2", 700),
    ])
    chips = "".join(f"<span>{c}</span>" for c in (level, cat) if c)
    who_html = f'<p class="who"><b>किसके लिए:</b> {who}</p>' if who else ""
    return f"""<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><style>{faces}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1080px}}
body{{font-family:'NSD',serif;background:radial-gradient(circle at 50% 0%,#7a1d2b 0%,#4a0f18 55%,#2c080e 100%);color:#fbf3df;position:relative;overflow:hidden}}
.frame{{position:absolute;inset:28px;border:2px solid rgba(214,166,78,.75);border-radius:6px}}
.frame::after{{content:"";position:absolute;inset:10px;border:1px solid rgba(214,166,78,.35)}}
.top{{position:absolute;top:70px;left:90px;right:90px;display:flex;align-items:center;gap:22px}}
.top img{{width:104px;height:104px;border-radius:50%;background:#fbf3df;padding:4px}}
.brand b{{display:block;font-family:'Cinzel',serif;font-size:50px;letter-spacing:8px;color:#f3d48a;line-height:1}}
.brand small{{display:block;margin-top:8px;font-size:21px;color:#e9d6a8;letter-spacing:.5px}}
.kick{{position:absolute;top:232px;left:90px;right:90px;display:flex;gap:12px;align-items:center}}
.kick em{{font-style:normal;font-weight:700;font-size:26px;color:#3b0c13;background:linear-gradient(180deg,#f3d48a,#c9953f);padding:6px 18px;border-radius:4px}}
.kick span{{font-size:24px;color:#f6e6c6;border:1px solid rgba(214,166,78,.6);padding:5px 16px;border-radius:999px}}
.body{{position:absolute;top:320px;left:90px;right:90px}}
h1{{font-weight:700;font-size:{size}px;line-height:1.32;color:#fff;margin-bottom:26px}}
.w{{font-size:33px;line-height:1.5;color:#f1e2c2}}
.who{{margin-top:20px;font-size:29px;line-height:1.45;color:#e9d6a8}}
.who b{{color:#f3d48a}}
.foot{{position:absolute;left:28px;right:28px;bottom:28px;background:linear-gradient(180deg,#f3d48a,#c9953f);color:#3b0c13;padding:24px 62px 22px;display:flex;justify-content:space-between;align-items:center;border-radius:0 0 6px 6px}}
.foot b{{display:block;font-size:31px;font-weight:700}}
.foot small{{display:block;font-size:21px;margin-top:2px}}
.foot .r{{text-align:right;font-size:27px;font-weight:700;line-height:1.35}}
.sky{{position:absolute;left:40px;right:40px;bottom:132px;height:230px;opacity:.16;background:url('{SKY.as_uri()}') center bottom/contain no-repeat}}
.note{{position:absolute;left:90px;right:90px;bottom:150px;font-size:19px;color:#cdb98f;opacity:.9}}
</style></head><body>
<div class="frame"></div>
<div class="top"><img src="{EMBLEM.as_uri()}" alt=""><div class="brand"><b>SAKAAR</b><small>India Development &amp; Empowerment Council</small></div></div>
<div class="kick"><em>योजना अपडेट</em>{chips}</div>
<div class="body"><h1>{title}</h1><p class="w">{what}</p>{who_html}</div>
<div class="sky"></div>
<p class="note">समाचार रिपोर्ट पर आधारित · अंतिम नियम आधिकारिक पोर्टल पर देखें · SAKAAR सरकारी संस्था नहीं है</p>
<div class="foot"><div><b>मुफ़्त योजना सहायता — ₹0 फ़ीस</b><small>जानकारी · फ़ॉर्म सहायता · गाँव में शिविर</small></div><div class="r">sakaarindia.org<br>WhatsApp 85100 97300</div></div>
</body></html>"""


def main():
    data = json.loads((ROOT / "data" / "yojana-updates.json").read_text(encoding="utf-8"))
    items = [i for i in data.get("items", []) if i.get("id") and (i.get("hi") or {}).get("t")]
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = {djb2(i["id"]) + ".jpg": i for i in items}
    todo = {k: v for k, v in wanted.items() if not (OUT / k).exists()}
    print(f"{len(items)} items, {len(todo)} new cards")
    if todo:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1080, "height": 1080})
            for name, item in todo.items():
                tmp = OUT / "_card.html"
                tmp.write_text(card_html(item), encoding="utf-8")
                pg.goto(tmp.as_uri())
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(300)
                pg.screenshot(path=str(OUT / name), type="jpeg", quality=88)
                tmp.unlink()
                print("made", name)
            b.close()
    # keep only the last 60 cards
    cards = sorted(OUT.glob("*.jpg"), key=lambda f: f.stat().st_mtime)
    keep = set(wanted)
    for f in cards[:-60]:
        if f.name not in keep:
            f.unlink()
    return 0


if __name__ == "__main__":
    sys.exit(main())
