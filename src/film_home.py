# Ana sayfa: "Başrolde sen" filmi. Başlık, açıklama, şema ve alt bilgi bağlantıları sitenin geri kalanıyla aynı kaynaktan gelir.
import os, re, shutil, hashlib
def build_film_home(OUT, SRC):
    F = os.path.join(SRC, "film"); D = os.path.join(OUT, "film")
    old = open(os.path.join(OUT, "index.html")).read()
    if os.path.exists(D): shutil.rmtree(D)
    os.makedirs(D)
    for d in ("img", "clips", "media"): shutil.copytree(os.path.join(F, d), os.path.join(D, d))
    v = hashlib.md5()
    for f in ("film.css", "film.js", "sahne.js"):
        shutil.copy(os.path.join(F, f), os.path.join(D, f)); v.update(open(os.path.join(F, f), "rb").read())
    head = old[old.index('<meta charset'):old.index('</head>')]
    schema = re.search(r'<script type="application/ld\+json">.*?</script>', head, re.S).group(0)
    head = head.replace(schema, "")
    schema = schema.replace("/og.png", "/og-ana.jpg").replace('"isPartOf": {"@id": "https://laurusdijital.com/#site"}}]}', '"isPartOf": {"@id": "https://laurusdijital.com/#site"}, "primaryImageOfPage": {"@type": "ImageObject", "url": "https://laurusdijital.com/og-ana.jpg", "width": 1200, "height": 630}}]}')
    assert "primaryImageOfPage" in schema
    head = re.sub(r'<link rel="(?:stylesheet|preload)"[^>]*>\n?|<meta name="theme-color"[^>]*>\n?', "", head)
    head = head.replace("/og.png?v=2\">", "/og-ana.jpg?v=2\">\n<meta property=\"og:image:width\" content=\"1200\"><meta property=\"og:image:height\" content=\"630\"><meta property=\"og:image:alt\" content=\"Tabelasında Senin İşletmen yazan, ışığı yanan bir dükkân\">").strip()
    cols = re.findall(r'<div[^>]*><h4>(.*?)</h4><ul>(.*?)</ul></div>', old[old.index('<nav class="flinks"'):], re.S)
    foot = "".join(f"<div><h2>{t}</h2><ul>{u}</ul></div>" for t, u in cols)
    cf = "".join(re.findall(r'<script defer src="https://static\.cloudflareinsights[^>]*></script>\n?', old))
    t = open(os.path.join(F, "home.html")).read()
    for k, x in {"HEAD": head, "SCHEMA": schema, "FOOT": foot, "CF": cf, "LOGO": __import__("marka").satir("logo", "lg"), "V": "?v=" + v.hexdigest()[:10]}.items(): t = t.replace("{{%s}}" % k, x)
    assert "{{" not in t and len(cols) == 3
    open(os.path.join(OUT, "index.html"), "w").write(t)
    shutil.copy(os.path.join(F, "og-ana.jpg"), os.path.join(OUT, "og-ana.jpg"))
