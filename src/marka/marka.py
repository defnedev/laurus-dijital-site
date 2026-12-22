# Laurus logosu (Kapı) - tek kaynak. Vektörler marka.json içinde; site, simge ve paylaşım görselleri buradan beslenir.
import json, os
_M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "marka.json")))
def _yol(s, renk):
    # renk: {"m":…,"v":…,"k":…} sabit renk; None ise CSS değişkenleri (açık/koyu zeminde kendiliğinden döner)
    c = {"m": "currentColor", "v": "var(--lv,#D9B24C)", "k": "var(--lv,#D9B24C)"}
    return "".join(f'<path d="{d}" fill="{renk[r]}"/>' if renk else f'<path d="{d}" style="fill:{c[r]}"/>' for d, r in s["p"])
def _vb(s): return " ".join(f"{x:g}" for x in s["vb"])
def symbol(ad, kimlik): s = _M[ad]; return f'<symbol id="{kimlik}" viewBox="{_vb(s)}">{_yol(s, None)}</symbol>'
def kullan(ad, kimlik, sinif): s = _M[ad]; return f'<svg class="{sinif}" viewBox="0 0 {s["vb"][2]:g} {s["vb"][3]:g}" aria-hidden="true"><use href="#{kimlik}"/></svg>'
def satir(ad, sinif): s = _M[ad]; return f'<svg class="{sinif}" viewBox="{_vb(s)}" aria-hidden="true">{_yol(s, None)}</svg>'
def dosya(ad, renk, pay=0.0, zemin=None, kare=False, stil=""):
    s = _M[ad]; x, y, w, h = s["vb"]; W, H = (max(w, h),) * 2 if kare else (w, h); p = pay * max(W, H)
    vb = f"{x-(W-w)/2-p:g} {y-(H-h)/2-p:g} {W+2*p:g} {H+2*p:g}"; a = vb.split()
    z = f'<rect x="{a[0]}" y="{a[1]}" width="{a[2]}" height="{a[3]}" fill="{zemin}"/>' if zemin else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{stil}{z}{_yol(s, renk)}</svg>'
