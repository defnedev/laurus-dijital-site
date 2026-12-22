# favicon, logo.png, apple-touch-icon, og görselleri: python3 src/marka/gorseller.py  (site/ içine yazar)
import os, sys, base64
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); import marka as M
R = os.path.join(K, "..", ".."); S = os.path.join(R, "site")
KOYU = {"m": "#F4EFD9", "v": "#D9B24C", "k": "#D9B24C"}
s = M._M["simge"]; x, y, w, h = s["vb"]; W = max(w, h)
fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x-(W-w)/2:g} {y:g} {W:g} {W:g}"><style>.m{{fill:#12291F}}.v{{fill:#B98A1E}}@media(prefers-color-scheme:dark){{.m{{fill:#F4EFD9}}.v{{fill:#D9B24C}}}}</style>' + "".join(f'<path class="{r}" d="{d}"/>' for d, r in s["p"]) + "</svg>"
open(os.path.join(S, "favicon.svg"), "w").write(fav)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    def cek(html, w, h, yol, **k):
        g = b.new_page(viewport={"width": w, "height": h}); g.set_content(f'<body style="margin:0;background:#0C1A17">{html}'); g.wait_for_timeout(300); g.screenshot(path=yol, **k); g.close()
    kare = M.dosya("simge", KOYU, pay=.42, zemin="#0C1A17", kare=True)
    cek(f'<div style="width:512px;height:512px">{kare}</div>', 512, 512, os.path.join(S, "logo.png"))
    cek(f'<div style="width:180px;height:180px">{kare}</div>', 180, 180, os.path.join(S, "apple-touch-icon.png"))
    # genel paylaşım kartı
    lg = M.dosya("logo", KOYU).replace("<svg ", '<svg style="display:block;width:860px" ', 1)
    cek(f'<div style="width:1200px;height:630px;display:grid;place-items:center;align-content:center">{lg}</div>', 1200, 630, os.path.join(S, "og.png"))
    # ana sayfa kartı: filmin son karesi + logo
    im = base64.b64encode(open(os.path.join(K, "og-ana-zemin.jpg"), "rb").read()).decode()
    lg = M.dosya("logo", KOYU).replace("<svg ", '<svg style="position:absolute;right:48px;bottom:44px;height:46px;overflow:visible" ', 1)
    cek(f'<img src="data:image/jpeg;base64,{im}" style="display:block;width:1200px;height:630px">{lg}', 1200, 630, os.path.join(K, "..", "film", "og-ana.jpg"), type="jpeg", quality=90)
    b.close()
