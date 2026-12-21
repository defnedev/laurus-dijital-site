# ===== v22: CV hazırlama ve kariyer danışmanlığı sayfaları =====
CV_DATE = "2026-11-10"
KBAR = [("cv-hazirlama.html","CV Hazırlama"),("cv-analiz.html","CV Analizi"),("cv-ornekleri.html","CV Örnekleri"),("ats-uyumlu-cv.html","ATS Uyumlu CV"),("ingilizce-cv.html","İngilizce CV"),("on-yazi-ornegi.html","Ön Yazı")]
def KMENU(slug):
    return "\n".join(f'<a href="{h}"{" aria-current=\"page\"" if h==slug else ""}>{t}</a>' for h,t in KBAR)
def kbar(slug):
    return ""
def _kbar_unused(slug):
    it = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==slug else ""}>{t}</a>' for h,t in KBAR)
    return f'''<nav class="kbar" aria-label="Laurus Kariyer"><div class="wrap kbar-in"><span class="kbar-id"><svg viewBox="0 0 40 40" aria-hidden="true"><use href="#logo"/></svg><span>Laurus <b>Kariyer</b></span></span><div class="kbar-l">{it}</div></div></nav>'''
from urllib.parse import quote as _q
CV_MSG = "Merhaba, sitenizin CV bölümünden yazıyorum. CV hazırlatmak istiyorum."
WA_CV = "https://wa.me/905434309702?text=" + _q(CV_MSG)

def cv_scanner():
    rows = [("İletişim bilgileri","",False),("Deneyim tarihleri","",False),("Yetenekler","tablo içinde",True),("Unvan","ikonla birleşmiş",True),("Eğitim","iki kolonlu düzen",True)]
    rh = "".join(f'<li><span class="cr-ic {"fx" if fx else "ok"}" aria-hidden="true"></span><span class="cr-t">{t}{f" <small>({n})</small>" if n else ""}</span>'
                 f'<span class="cr-s">{"<b class=no>okunmadı</b><b class=yes>okundu</b>" if fx else "<b class=ok>okundu</b>"}</span></li>' for t,n,fx in rows)
    return f'''<div class="cvscan" role="img" aria-label="Örnek CV okunabilirlik raporu: düzeltmeden önce 100 üzerinden 61, düzeltmeden sonra 94">
<div class="cvs-doc" aria-hidden="true"><div class="cd-top"><i class="cd-av"></i><div><i class="cd-l w60 g"></i><i class="cd-l w40"></i></div></div>
<div class="cd-cols"><div><i class="cd-h"></i><i class="cd-l"></i><i class="cd-l w80"></i><i class="cd-l w70"></i><i class="cd-h"></i><i class="cd-l w90"></i><i class="cd-l w60"></i><i class="cd-l w75"></i></div>
<div class="cd-side"><i class="cd-h"></i><i class="cd-chip"></i><i class="cd-chip"></i><i class="cd-chip s"></i><i class="cd-h"></i><i class="cd-l w80"></i><i class="cd-l w60"></i></div></div>
<i class="cvs-beam"></i></div>
<div class="cvs-rep" aria-hidden="true"><div class="cvr-h"><b>CV okunabilirlik raporu</b><small>örnek</small></div>
<div class="cvr-sc"><span class="sc-b">61</span><span class="sc-a">94</span><small><span class="sc-bt">/ 100 · 3 alan okunmuyor</span><span class="sc-at">/ 100 · tüm alanlar okunuyor</span></small></div>
<ul class="cvr-rows">{rh}</ul><p class="cvr-f">Rapor hangi alanın neden okunmadığını ve nasıl düzeltileceğini satır satır yazar.</p></div>
</div>'''

def cv_cta(title="CV'n okunuyor mu?|Ücretsiz öğren.", sub="CV'ni tara ya da WhatsApp'tan gönder; okunabilirlik raporun ücretsiz. CV'ni biz hazırlarsak önce taslağı görürsün, beğenirsen ödersin: 250 ₺'den başlar."):
    return f'''<section class="ctab cvcta" aria-label="Ücretsiz CV taraması"><div class="ctab-bg cvcta-bg" aria-hidden="true"><i class="cvcta-p p1"></i><i class="cvcta-p p2"></i><i class="cvcta-p p3"></i><i class="cvcta-beam"></i></div>
<div class="wrap ctab-in" data-rv><span class="eyebrow">Ücretsiz CV taraması</span><h2>{_words(title)}</h2><p class="lead">{sub}</p>
<div class="actions"><a class="btn btn-gold" href="cv-analiz.html">CV'mi ücretsiz tarat</a><a class="btn btn-line" href="cv-hazirlama.html#paketler">Paketleri gör</a></div></div></section>'''

CV_FAQ = [
 ("Ödemeyi nasıl yapıyorum?","Taslağı beğendikten sonra, havale/EFT ile. Hesap Batuhan Selbes adına; açıklamaya adını ve soyadını yazman yeterli. Şahıs olarak çalışıyoruz, şimdilik fatura kesemiyoruz. Ödemenin karşılığı, WhatsApp'tan yazılı olarak teslim ettiğimiz dosyalarındır."),
 ("Beğenmezsem ne olur?","Taslak aşamasında beğenmezsen ödeme yapmazsın; konuşma orada biter, sana hiçbir şey borçlanmazsın. Ödemeden sonra iki düzeltme turu hakkın var: istediğin değişiklikleri yazarsın, dosyaları yeniden göndeririz."),
 ("Gerçekten abonelik yok mu?","Yok. Her paket tek seferlik ödenir; otomatik yenilenen hiçbir ödeme kurmuyoruz."),
 ("ATS nedir, CV'm neden eleniyor?","ATS, başvuruları insan görmeden önce okuyan yazılımdır. İki kolonlu düzenler, tablolar, ikonlar ve grafikler bu yazılımda parçalanır; adın bile yanlış alana düşebilir. Ücretsiz raporumuz hangi alanın okunmadığını gösterir."),
 ("Benim yerime başvuru yapıyor musunuz?","Hayır. Hesap şifreni istemiyoruz ve senin adına hiçbir siteye giriş yapmıyoruz. Danışmanlıkta profilini birlikte dolduruyor, ön yazını yazıyor ve sürecini takip ediyoruz; göndermek her zaman sende."),
 ("Kısa CV ile detaylı özgeçmiş arasındaki fark ne?","Kısa CV tek sayfadır; iş sitelerine yükleme ve hızlı başvurular içindir. Detaylı özgeçmiş iki sayfadır; e-postayla gönderdiğin kurumsal ve üst düzey başvurularda kullanılır. Pakette ikisi de var."),
 ("Ne kadar sürede hazır olur?","Okunabilirlik raporu aynı gün, taslağın 1 iş günü içinde, dosyaların toplam 2 iş günü içinde hazır olur. Danışmanlık görüşmesi için uygun saati sen seçersin."),
 ("Verilerim ne oluyor?","CV'n kişisel veridir ve yalnızca hizmeti vermek için kullanılır. Kimseyle paylaşılmaz; tek mesajla silinir, teslimden 90 gün sonra da kendiliğinden silinir."),
 ("İş bulma garantisi veriyor musunuz?","Hayır, veren kimseye de inanma. Verdiğimiz şey işe yarayan bir CV, doğru doldurulmuş profiller ve birlikte çalışılan zaman."),
]

CV_FIT_ROWS = [("Yeni mezunum","250 ₺","Deneyimin azsa stajını, projeni, kulüp çalışmanı CV'ye çeviririz."),
               ("İngilizce CV lazım","250 ₺","Kısa CV Türkçe ve İngilizce birlikte gelir."),
               ("Aktif başvurudayım","650 ₺","İlana özel ön yazı, maaş rakamı ve profil metinleri de hazır olsun."),
               ("Kariyer değiştiriyorum","650 ₺","Eski deneyimini yeni alana çeviren özet ve ön yazılar.")]
CV_FIT = """<style>.kfit{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 22px}.kfit a{display:block;padding:16px 18px;border-radius:16px;background:rgba(13,20,16,.05);border:1px solid rgba(13,20,16,.1);color:inherit;text-decoration:none}
.kfit b{display:block;font:700 17px var(--display)}.kfit i{font-style:normal;color:#9a7a22;font-weight:700;font-size:14px}.kfit span{display:block;font-size:14px;line-height:1.5;margin-top:6px;opacity:.8}
.kpay{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;justify-content:center;margin:22px 0 0;font-size:15px}.kpay b{font-weight:700}.kpay span::before{content:"·";margin-right:18px;opacity:.5}
@media(max-width:900px){.kfit{grid-template-columns:1fr 1fr}}@media(max-width:560px){.kfit{grid-template-columns:1fr 1fr;gap:8px}.kfit a{padding:12px 14px}.kfit b{font-size:15px}.kfit span{display:none}.kpay{flex-direction:column;gap:4px}.kpay span::before{display:none}}</style>
<div class="kfit" data-rv>""" + "".join(f'<a href="https://wa.me/905434309702?text={_q("Merhaba, sitenizin CV bölümünden yazıyorum. " + a + ", " + ("CV Oluşturma (250 ₺)" if p=="250 ₺" else "CV Oluşturma + Başvuru Kiti (650 ₺)") + " paketiyle ilgileniyorum.")}" class="js-wa"><b>{a}</b><i>{p}</i><span>{d}</span></a>' for a,p,d in CV_FIT_ROWS) + "</div>"
CV_PERSON = batu_card(["8 yıldır B2B satış ve iş geliştirmede çalışıyorum; çalıştığım şirketlerde ekip yönettim.",
                       "Laurus Kariyer'de CV'ni ben okuyorum, taslağını ben hazırlıyorum, WhatsApp'ta sorularına ben cevap veriyorum."], "Laurus Kariyer")

def page_cv():
    promises = [("x","Abonelik diye bir şey yok","Hizmeti alırsın, dosyalarını indirirsin, biter. Otomatik yenilenen hiçbir ödeme kurmuyoruz."),
                ("lock","Taslağı görmeden ödeme yok","Yeni CV'nin ilk sayfasını sana gönderiyoruz. Beğenirsen havale/EFT ile ödersin; beğenmezsen hiçbir şey ödemezsin."),
                ("trash","İsteyince verin silinir","CV'n kişisel veridir. Tek mesajla tüm kaydını sileriz; teslimden 90 gün sonra kendiliğinden de silinir.")]
    PIC = {"x":'<path d="M18 6 6 18M6 6l12 12"/>',"lock":'<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',"trash":'<path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M10 11v6M14 11v6M9 6V4h6v2"/>'}
    pr = "".join(f'<div class="cvp" data-rv style="--d:{i*90}ms"><span class="cvp-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{PIC[k]}</svg></span><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d) in enumerate(promises))
    steps = [("5 dakika","CV'ni gönder","Mevcut CV'ni WhatsApp'tan yolla. CV'n yoksa 12 kısa soruyu birlikte cevaplayalım."),
             ("Aynı gün","Ücretsiz raporunu al","Hangi alanın neden okunmadığını satır satır görürsün."),
             ("1 iş günü","Taslağını gör","Yeni CV'nin ilk sayfasını filigranlı olarak gönderiyoruz. Beğenmezsen hiçbir şey ödemezsin."),
             ("2. iş günü","Beğenirsen öde, dosyalarını al","Havale/EFT ile ödersin; PDF ve Word dosyaların gelir. İki düzeltme turu dahil.")]
    st = "".join(f'<li data-rv style="--d:{i*120}ms"><span class="n">{i+1}</span><small>{d}</small><h3>{t}</h3><p>{x}</p></li>' for i,(d,t,x) in enumerate(steps))
    where = [("İş ilanı siteleri","Profil formu alanları, pozisyon ve şehir tercihi, yetenek etiketleri"),
             ("Profesyonel ağ","Başlık, hakkında metni, yetenek bölümü ve beceri sıralaması"),
             ("Kamu portalı","Meslek kodu seçimi ve beceri beyanı"),
             ("Şirket panelleri","Maaş beklentisi, ön yazı kutusu, “neden bu pozisyon” sorusu")]
    wh = "".join(f'<li data-rv style="--d:{i*80}ms"><b>{a}</b><span>{b}</span></li>' for i,(a,b) in enumerate(where))
    plans = [("CV Oluşturma","250 ₺","tek seferlik","Hızlıca okunur bir CV isteyenler",["Kısa CV, Türkçe ve İngilizce","Detaylı özgeçmiş, Türkçe","ATS okunabilirlik raporu","PDF ve Word","2 düzeltme turu"],"","CV paketi"),
             ("CV Oluşturma + Başvuru Kiti","650 ₺","tek seferlik","Aktif başvuru yapanlar",["CV paketinin tamamı","Detaylı özgeçmiş, İngilizce","5 ilana özel ön yazı","Başvurduğun 5 ilan için maaş rakamı ve gerekçesi","Profil alanları için hazır metinler"],"hot","CV + Başvuru Kiti"),
             ("Birebir Danışmanlık","Görüşmede netleşir","ihtiyacına göre","Süreci biriyle birlikte yürütmek isteyenler",["Başvuru Kiti'nin tamamı","60 dakika birebir görüşme","Şirkete özel İK ön görüşme provası ve mülakat hazırlığı","Profil kurulumu ve alan doldurma desteği","Başvurduğun sitelerde ön yazı yazımı","10 gün WhatsApp desteği ve süreç takibi"],"","Birebir danışmanlık")]
    ph = ""
    for n,p,u,f,l,h,key in plans:
        tag = '<span class="tag">En çok seçilen</span>' if h else ''
        bc = 'btn-gold' if h else 'btn-ink'
        msg = _q(f"Merhaba, sitenizin CV bölümünden yazıyorum. {n} ({p}) paketiyle ilgileniyorum." if not p.startswith("Görüşmede") else "Merhaba, sitenizin CV bölümünden yazıyorum. Birebir kariyer danışmanlığı hakkında bilgi almak istiyorum.")
        lab = "İletişime geç" if p.startswith("Görüşmede") else "Bu paketi seç"
        pcls = " ask" if p.startswith("Görüşmede") else ""
        ph += f'<div class="kplan {h}" data-rv>{tag}<h3>{n}</h3><p class="for">{f}</p><div class="price{pcls}">{p} <small>{u}</small></div>{checks(l)}<a class="btn {bc} js-wa" href="https://wa.me/905434309702?text={msg}">{lab}</a></div>'
    guides = [("cv-ornekleri.html","CV örnekleri","Mesleğine göre hazır örnekler ve güçlü madde önerileri."),
              ("ats-uyumlu-cv.html","ATS uyumlu CV","Yazılımın okuyabildiği CV için 10 kural ve kontrol listesi."),
              ("ingilizce-cv.html","İngilizce CV","Başlık karşılıkları, güçlü fiiller ve örnek özet."),
              ("on-yazi-ornegi.html","Ön yazı örnekleri","Deneyimli, yeni mezun ve kariyer değiştiren için 3 hazır şablon."),
              ("maas-beklentisi.html","Maaş beklentisi","Formdaki kutuya ve mülakatta ne yazılır, nasıl söylenir."),
              ("cv-nasil-hazirlanir.html","CV nasıl hazırlanır","Sıfırdan adım adım: bölümler, deneyim cümleleri, biçim."),
              ("is-basvuru-maili-ornegi.html","İş başvuru maili örnekleri","Konu satırı ve kopyalanabilir 6 hazır başvuru maili."),
              ("linkedin-profili.html","LinkedIn profili","Başlık, hakkında yazısı ve 10 maddelik kontrol listesi."),
              ("cv-hakkimda-yazisi.html","CV hakkımda yazısı","3 cümlelik formül ve kopyalanabilir 10 özet örneği."),
              ("yeni-mezun-cv.html","Yeni mezun CV örneği","Deneyim olmadan güçlü CV: bölüm sırası ve dolu örnek."),
              ("mulakatta-kendini-tanitma.html","Mülakatta kendini tanıtma","“Kendinizden bahseder misiniz?” için 60 saniyelik cevap.")]
    gh = "".join(f'<a class="cvg" href="{h}" data-rv style="--d:{i*70}ms"><b>{t}</b><span>{d}</span><i aria-hidden="true">{I["arrow"]}</i></a>' for i,(h,t,d) in enumerate(guides))
    body = f'''
{cine_hero("CV hazırlama","CV hazırlama ve kariyer danışmanlığı","CV'n işverene|ulaşmıyor olabilir.","Başvurular artık önce yazılıma düşüyor. Güzel görünen bir CV, yazılım onu okuyamıyorsa hiç gönderilmemiş sayılır. CV'ni okunur hale getiriyor, nereye nasıl yükleyeceğini gösteriyor, istersen telefonda birlikte oturuyoruz.",["planlama","tasarim-laptop","kadin-telefon"],f'<a class="btn btn-gold" href="cv-analiz.html">CV\'mi ücretsiz tarat</a><a class="btn btn-line" href="#paketler">Paketleri gör</a>','',
  '<ul class="cv-pills"><li>Taslağı görmeden ödeme yok</li><li>Abonelik yok</li><li>Tek seferlik ödeme</li></ul>').replace('<section class="chero ','<section class="chero cvh ',1).replace('<div class="ch-shade"','<div class="cv3d" aria-hidden="true"></div><div class="ch-shade"',1)}
{kbar("cv-hazirlama.html")}
<section class="cvx" aria-labelledby="h-cvx"><div class="wrap cvx-g">
<div class="cvx-tx" data-rv><span class="eyebrow">Ücretsiz CV analizi</span><h2 id="h-cvx">{_words("Yazılım senin CV'ni|nasıl okuyor?")}</h2>
<p class="lead">Başvurduğun şirketlerin çoğu CV'ni önce bir yazılıma okutur. Tablo içindeki yetenekler, ikonla birleşmiş unvanlar ve iki kolonlu düzenler bu yazılımda kaybolur. CV'ni yükle; hangi alanın okunmadığını ve nasıl düzeltileceğini birkaç saniyede gör.</p>
<div class="actions"><a class="btn btn-gold" href="cv-analiz.html">CV'mi şimdi tara</a><a class="btn btn-line" href="ats-uyumlu-cv.html" data-pt="ATS uyumlu CV">ATS nedir?</a></div></div>
<div data-rv>{cv_scanner()}</div></div></section>
<section class="light ksec" aria-labelledby="h-prom"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">Önce şunu netleştirelim</span><h2 id="h-prom">Üç yazılı söz.</h2></div><p>CV sitelerinden en çok duyulan şikayet ürünle değil ödemeyle ilgili: “tek seferlik” diye alınan hizmet aylık kesintiye dönüşüyor ya da para önden isteniyor. Bizde ikisi de yok.</p></div>
<div class="cvps">{pr}</div></div></section>
<section class="ksec" aria-labelledby="h-steps"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">Nasıl çalışır</span><h2 id="h-steps">Önce gör, sonra öde.</h2></div><p>Raporun aynı gün, taslağın ertesi iş günü, dosyaların iki iş günü içinde elinde.</p></div>
<ol class="proc3" data-line><span class="pl" aria-hidden="true"><i></i></span>{st}</ol></div></section>
<section class="cvw" aria-labelledby="h-cvw"><div class="wrap cvw-g">
<div data-rv><span class="eyebrow">Kimsenin söylemediği kısım</span><h2 id="h-cvw">{_words("Yüklediğin PDF çoğu zaman|işverene gitmiyor.")}</h2>
<p class="lead">Büyük iş sitelerinde başvurduğunda işverenin gördüğü şey çoğu zaman sitenin kendi profil formudur. O alanlar boşsa en güzel PDF bile fark etmez.</p>
<p class="lead">Başvuru Kiti'nde (650 ₺) o alanlara ne yazılacağını da veriyoruz: unvan, yetenek listesi, pozisyon tercihleri, maaş kutusu. Tek tek, kopyala-yapıştır hazır.</p></div>
<div class="cvw-card" data-rv><b>Nereye ne yazılır</b><ul>{wh}</ul></div></div></section>
<section class="light ksec" aria-labelledby="h-kim" style="padding-bottom:0"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">CV'ni kim hazırlıyor</span><h2 id="h-kim">Karşında gerçek biri var.</h2></div><p>Havale/EFT ödemelerinde alıcı adı olarak bu adı görürsün. Şahıs olarak çalışıyoruz; şimdilik fatura kesemiyoruz.</p></div>
{CV_PERSON}
</div></section>
<section id="paketler" class="light ksec" aria-labelledby="h-pk"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">Paketler</span><h2 id="h-pk">Fiyatlar açık.</h2></div><p>Deneme süresi, sepet ve otomatik yenileme yok. Danışmanlığın kapsamını ihtiyacına göre görüşmede birlikte belirliyoruz. Fiyatın neye göre değiştiğini merak ediyorsan: <a href="cv-hazirlama-fiyatlari.html">CV hazırlama fiyatları</a>.</p></div>
{CV_FIT}
<div class="kplans">{ph}</div>
<p class="kpay" data-rv><b>Ödeme taslağı beğendikten sonra</b><span>Havale/EFT</span><span>Beğenmezsen ödeme yok</span></p>

</div></section>
<section class="ksec" aria-labelledby="h-hum"><div class="wrap cvh-g">
<div data-rv><span class="eyebrow">İnsan desteği</span><h2 id="h-hum">{_words("Karşında konuşabileceğin|biri var.")}</h2>
<p class="lead">Hangi pozisyonlara başvurmalısın, profilindeki hangi alan boş kalmış, maaş kutusuna ne yazmalısın, mülakatta kariyer boşluğunu nasıl anlatmalısın? Bunlar form doldurarak çözülmüyor.</p>
<p class="lead">Danışmanlıkta profilini birlikte kuruyoruz, başvurduğun ilanlara ön yazıyı biz yazıyoruz ve 10 gün boyunca süreci birlikte takip ediyoruz.</p>
<p class="muted">İş bulma garantisi vermiyoruz, veren kimseye de inanma. Verdiğimiz şey yöntem, hazırlık ve birlikte çalışılan zaman.</p></div>
<div class="cvc" data-rv><b>Doğrudan iletişim</b>
<a class="btn btn-gold js-wa" href="{WA_CV}">{I["wa"] if "wa" in I else ""}WhatsApp'tan yaz</a>
<a class="btn btn-line" href="tel:+905434309702">Telefonla ara: 0543 430 97 02</a>
<!--email_off--><a class="cvc-l" href="mailto:merhaba@laurusdijital.com">merhaba@laurusdijital.com</a><!--/email_off-->
<small>Hafta içi 09.00–19.00 · aynı gün dönüş</small></div></div></section>
<section class="light ksec" aria-labelledby="h-gd"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">Ücretsiz rehberler</span><h2 id="h-gd">Kendin yapmak istersen.</h2></div><p>CV'ni kendin düzeltmek istersen ihtiyacın olan her şey burada; takılırsan yazman yeterli.</p></div>
<div class="cvgs">{gh}</div></div></section>
<section id="sss" class="ksec" aria-labelledby="h-sss"><div class="wrap kfaq">
<div data-rv><span class="eyebrow">Sık sorulanlar</span><h2 id="h-sss">Aklındaki sorular.</h2><p class="muted">Burada yoksa WhatsApp'tan yaz, aynı gün dönelim.</p></div>
{faq_list(CV_FAQ)}</div></section>
{cv_cta()}
'''
    return ("CV Hazırlama Hizmeti: ATS Uyumlu Profesyonel CV | Laurus",
            "Profesyonel CV hazırlama hizmeti: ATS uyumlu Türkçe ve İngilizce özgeçmiş, ön yazı ve kariyer danışmanlığı. 250 ₺'den, ücretsiz CV taraması, abonelik yok.", body)

# ---------- SEO rehberleri ----------
def _ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def _ol(items): return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
def _ex(title, txt): return f'<div class="gex"><b>{title}</b><p>{txt}</p></div>'

ROLES = [
 ("satis-temsilcisi","Satış temsilcisi CV örneği",
  "Hedef odaklı satış temsilcisi; 5 yıl boyunca B2B kurumsal müşterilerle çalıştım. Yeni müşteri kazanımı ve mevcut müşteri büyütmede düzenli olarak hedefin üzerinde kapattım.",
  ["Bölgedeki 40 kurumsal müşteriden oluşan portföyü yönettim, yıllık satışı yüzde 18 artırdım.","Soğuk aramayla ayda ortalama 12 yeni görüşme ayarladım; bunların üçte biri sözleşmeye döndü.","CRM kayıtlarını düzenleyerek teklif süresini 3 günden 1 güne indirdim.","Yeni katılan 4 temsilcinin işbaşı eğitimini verdim."],
  "Rakam ver. “Satışları artırdım” yerine “yüzde 18 artırdım” yaz; hangi dönemde, hangi portföyde olduğunu belirt."),
 ("muhasebe","Muhasebe CV örneği",
  "Genel muhasebe ve vergi süreçlerinde 6 yıllık deneyim. Ay sonu kapanışları, beyannameler ve bağımsız denetim hazırlıklarını zamanında ve hatasız yürüttüm.",
  ["Aylık KDV, muhtasar ve SGK bildirgelerini zamanında hazırladım.","Ay sonu kapanış süresini 8 iş gününden 5 iş gününe indirdim.","Bağımsız denetim için mutabakat ve dosya hazırlığını yönettim.","ERP geçişinde hesap planının yeni sisteme aktarılmasında görev aldım."],
  "Kullandığın programları (ERP, ön muhasebe yazılımları) ve sertifikalarını ayrı bir başlıkta yaz; ilanlar en çok bunlarla eşleşir."),
 ("muhendis","Mühendis CV örneği",
  "Üretim ve süreç iyileştirme alanında 4 yıllık deneyime sahip endüstri mühendisi. Veriyle karar alan, sahada çalışmayı seven bir ekip oyuncusu.",
  ["Montaj hattında çevrim süresini yüzde 12 kısaltan yerleşim değişikliğini yürüttüm.","Fire oranını yüzde 4,1'den yüzde 2,6'ya düşüren kalite projesini yönettim.","Haftalık üretim planlamasını tabloya dayalı bir modelle otomatikleştirdim.","3 vardiyada 25 kişilik ekibe iş güvenliği ve 5S eğitimleri verdim."],
  "Projeyi, senin rolünü ve sonucu aynı maddede yaz: ne yaptın, nasıl yaptın, ne değişti."),
 ("ogretmen","Öğretmen CV örneği",
  "8 yıllık deneyime sahip İngilizce öğretmeni. Ortaokul ve lise düzeyinde iletişim odaklı ders tasarımı ve sınav hazırlığında deneyimli.",
  ["Haftalık 24 saat ders yükünü 5 şubede yürüttüm.","Hazırladığım konuşma kulübüyle öğrenci katılımı bir dönemde iki katına çıktı.","Ortak sınav sorularını hazırlayan zümre ekibinde görev aldım.","Velilerle düzenli geri bildirim toplantıları planladım ve yürüttüm."],
  "Branşını, kademeni ve sertifikalarını (pedagojik formasyon, dil sınavı puanı) ilk satırlarda göster."),
 ("yeni-mezun","Yeni mezun CV örneği",
  "İşletme bölümü yeni mezunu. Staj ve kulüp deneyimlerimde etkinlik organizasyonu, sosyal medya ve veri tabloları üzerinde çalıştım; pazarlama alanında kariyerime başlamak istiyorum.",
  ["Üniversite kariyer kulübünde 300 kişilik kariyer gününün organizasyon ekibinde yer aldım.","Stajımda haftalık satış raporlarını hazırlayıp ekip toplantılarında sundum.","Kulübün Instagram hesabını bir yıl yönettim, takipçi sayısını 1.200'den 3.400'e çıkardım.","İleri düzey tablo programı ve temel veri görselleştirme bilgisine sahibim."],
  "İş deneyimin azsa staj, gönüllülük, kulüp ve bitirme projesini deneyim gibi yaz; ne yaptığını ve sonucu belirt."),
]

GUIDE_BOX = {
 "is-basvuru-maili-ornegi.html": ("Mail hazır, ya ekteki CV?","Maili açtıran şey ekteki CV'dir. CV'ni ilana göre düzenleyelim, başvuru mailini de birlikte yazalım.","250 ₺","CV'mi ve mailimi hazırlayın","iş başvuru maili sayfasından yazıyorum. CV'mi ve başvuru mailimi hazırlatmak istiyorum."),
 "cv-hakkimda-yazisi.html": ("Hakkımda yazını senin için yazalım","Deneyimine göre 3 cümlelik özetin, Türkçe ve İngilizce. CV Oluşturma paketine dahil.","250 ₺","Hakkımda yazımı yazın","hakkımda yazısı sayfasından yazıyorum. CV'mi ve hakkımda yazımı hazırlatmak istiyorum."),
 "linkedin-profili.html": ("Başlık ve hakkında metnin hazır gelsin","LinkedIn başlığın, hakkında yazın ve yetenek sıralaman; CV'nle uyumlu, kopyala-yapıştır hazır. Başvuru Kiti'ne dahil.","650 ₺","LinkedIn metnimi istiyorum","LinkedIn profili sayfasından yazıyorum. CV + Başvuru Kiti (650 ₺) ile ilgileniyorum."),
 "maas-beklentisi.html": ("Hangi rakamı yazacağını birlikte bulalım","Başvurduğun 5 ilan için maaş rakamı ve gerekçesi, ilana özel ön yazılarla birlikte. Başvuru Kiti'ne dahil.","650 ₺","Maaş rakamımı netleştirelim","maaş beklentisi sayfasından yazıyorum. CV + Başvuru Kiti (650 ₺) ile ilgileniyorum."),
 "cv-ornekleri.html": ("Örneği kendi CV'ne çevirelim","Mesleğine göre örnek yerine senin deneyiminle yazılmış CV; Türkçe ve İngilizce, PDF ve Word.","250 ₺","CV'mi hazırlayın","CV örnekleri sayfasından yazıyorum. CV hazırlatmak istiyorum."),
}
def guide_box(title, text, price, btn, msg):
    wa = "https://wa.me/905434309702?text=" + _q("Merhaba, sitenizdeki " + msg)
    return (f'<aside class="gnote cvnote gbox" style="border:1px solid rgba(217,178,76,.45)"><span class="eyebrow">Laurus Kariyer</span><b>{title}</b><p>{text}</p>'
            f'<p><b style="font-size:26px;color:#D9B24C">{price}</b> <span style="opacity:.75">tek seferlik · önce taslağı görürsün, beğenmezsen ödeme yok</span></p>'
            f'<div class="actions"><a class="btn btn-gold js-wa" href="{wa}">{btn}</a><a class="btn btn-line" href="cv-hazirlama.html#paketler">Paketleri gör</a></div></aside>')

def cvg_page(slug, kw, h1, lead, read, title, desc, sections, faq, related, upd="10 Kasım 2026"):
    toc = "".join(f'<li><a href="#{sid}">{t}</a></li>' for sid,t,_ in sections)
    secs = "".join(f'<section id="{sid}" class="gsec">' + (f"<h2>{t}</h2>" if t else "") + f'{b}</section>' for sid,t,b in sections)
    names = {"cv-hazirlama.html":"CV hazırlama hizmeti","cv-ornekleri.html":"CV örnekleri","ats-uyumlu-cv.html":"ATS uyumlu CV","ingilizce-cv.html":"İngilizce CV","on-yazi-ornegi.html":"Ön yazı örnekleri","maas-beklentisi.html":"Maaş beklentisi"}
    names.update({"cv-hazirlama-fiyatlari.html":"CV hazırlama fiyatları","cv-hakkimda-yazisi.html":"CV hakkımda yazısı örnekleri","yeni-mezun-cv.html":"Yeni mezun CV örneği","mulakatta-kendini-tanitma.html":"Mülakatta kendini tanıtma","is-basvuru-maili-ornegi.html":"İş başvuru maili örnekleri","linkedin-profili.html":"LinkedIn profili nasıl hazırlanır","cv-nasil-hazirlanir.html":"CV nasıl hazırlanır","cv-analiz.html":"Ücretsiz CV analizi"})
    rel = "".join(f'<a class="grel" href="{r}">{names.get(r,r)}</a>' for r in related)
    mid = f'<aside class="gnote cvnote"><b>CV\'ni biz hazırlayalım</b><p>ATS uyumlu Türkçe ve İngilizce CV, ilana özel ön yazı ve profil metinleri. Önce taslağını gör, beğenirsen öde: 250 ₺\'den başlar.</p><a class="btn btn-gold" href="cv-analiz.html">Ücretsiz CV analizi</a></aside>'
    gb = GUIDE_BOX.get(slug)
    if gb:
        mid = ""
        k = max(1, len(sections)//2)
        box = guide_box(*gb)
        secs = "".join(f'<section id="{sid}" class="gsec">' + (f"<h2>{t}</h2>" if t else "") + f'{b}</section>' + (box if i == k-1 else "") for i,(sid,t,b) in enumerate(sections))
    body = f'''
{cine_hero('<a href="cv-hazirlama.html">CV hazırlama</a> / ' + kw, "CV rehberi", h1, lead, ["planlama"], f'<a class="btn btn-gold" href="cv-analiz.html">CV\'mi ücretsiz tarat</a><a class="btn btn-line" href="cv-hazirlama.html#paketler">Paketler</a>', "sm cvgh", f'<p class="gmeta">Güncelleme: {upd} · Okuma: {read} · Laurus Kariyer</p>')}
{kbar(slug)}
<section class="light gbody"><div class="wrap ggrid">
<aside class="gtoc"><b>Bu rehberde</b><ol>{toc}</ol><a class="btn btn-gold" href="cv-analiz.html">Ücretsiz CV analizi</a></aside>
<article class="gart">{secs}{mid}
<section id="sss" class="gsec"><h2>Sık sorulan sorular</h2>{faq_list(faq)}</section>
<div class="grels"><b>İlgili sayfalar</b>{rel}</div></article>
</div></section>
{cv_cta()}
'''
    return (title, desc, body)

def page_cv_examples():
    roles = ""
    for rid,t,summary,bullets,tip in ROLES:
        roles += f'<section id="{rid}" class="gsec"><h2>{t}</h2>{_ex("Profil özeti", summary)}<p><b>Güçlü madde örnekleri</b></p>{_ul(bullets)}<p class="gtip"><b>İpucu:</b> {tip}</p></section>'
    how = _ol(["<b>İletişim bilgileri:</b> ad soyad, telefon, e-posta, şehir. Fotoğraf, doğum yeri ve kimlik numarası gerekmez.",
               "<b>Profil özeti:</b> 2–3 cümlede kim olduğunu, kaç yıllık deneyimin olduğunu ve ne aradığını yaz.",
               "<b>İş deneyimi:</b> en yeniden eskiye; şirket, unvan, tarih ve 3–5 sonuç odaklı madde.",
               "<b>Eğitim:</b> okul, bölüm, mezuniyet yılı. Deneyimin azsa not ortalamasını ve projeni ekle.",
               "<b>Yetenekler:</b> ilandaki kelimelerle eşleşen araçlar, programlar ve beceriler; tablo değil düz liste.",
               "<b>Sertifikalar ve diller:</b> dil seviyesini ve sınav puanını açıkça belirt.",
               "<b>Referanslar:</b> “istenirse verilir” yazmak yeterli; isim ve telefonu ilk başvuruda paylaşmana gerek yok."])
    secs = [("cv-nasil-yazilir","CV nasıl yazılır? Yedi bölüm, bu sırayla", "<p>İyi bir CV'nin sırrı tasarım değil, düzen. İşveren ve başvuru yazılımı aynı sırayı bekler:</p>"+how+"<p>Tek sayfa yeterli. Deneyimin 10 yılı geçiyorsa iki sayfa olabilir; daha fazlası okunmaz.</p>")] + \
           [(rid, None, "") for rid,*_ in []]
    body_secs = secs[:1]
    for rid,t,summary,bullets,tip in ROLES:
        body_secs.append((rid, t, f'{_ex("Profil özeti", summary)}<p><b>Güçlü madde örnekleri</b></p>{_ul(bullets)}<p class="gtip"><b>İpucu:</b> {tip}</p>'))
    body_secs.append(("ingilizce","İngilizce CV örneği",'<p>İngilizce CV başlıkları, güçlü fiiller ve örnek özet için <a href="ingilizce-cv.html">İngilizce CV rehberimize</a> bak.</p>'))
    faq = [("CV'de fotoğraf olmalı mı?","Zorunlu değil. Türkiye'de birçok ilan fotoğraf istemez; koyacaksan sade, güncel ve profesyonel bir vesikalık seç."),
           ("CV kaç sayfa olmalı?","Çoğu başvuru için tek sayfa. Uzun ve üst düzey deneyimlerde iki sayfa olabilir."),
           ("Hazır CV şablonu kullanmak sorun mu?","Tasarımı yoğun şablonlar (iki kolon, tablo, ikon) başvuru yazılımlarında okunmayabilir. Sade, tek kolonlu bir düzen daha güvenlidir.")]
    return cvg_page("cv-ornekleri.html","CV örnekleri","CV örnekleri:|mesleğine göre hazır.",
        "Satış, muhasebe, mühendislik, öğretmenlik ve yeni mezunlar için hazır profil özetleri ve güçlü madde örnekleri. Kopyala, kendine uyarla.","7 dakika",
        "CV Örnekleri 2026: Mesleğe Göre Hazır Özgeçmiş Örnekleri | Laurus",
        "CV örnekleri 2026: satış temsilcisi, muhasebe, mühendis, öğretmen ve yeni mezun için hazır profil özeti ve madde örnekleri. CV nasıl yazılır, adım adım.",
        body_secs, faq, ["cv-hazirlama.html","ats-uyumlu-cv.html","on-yazi-ornegi.html","ingilizce-cv.html"])

def page_cv_ats():
    rules = _ol(["Tek kolonlu düzen kullan; iki kolonlu tasarımlar yanlış sırada okunur.",
                 "Yetenekleri tablo ya da grafik içinde değil, virgülle ayrılmış düz liste olarak yaz.",
                 "Unvanı, iletişim bilgilerini ve başlıkları ikonlarla birleştirme; ikon yazılım için boşluktur.",
                 "Standart başlıklar kullan: “İş deneyimi”, “Eğitim”, “Yetenekler”.",
                 "Tarihleri aynı biçimde yaz: “03/2022 – 08/2025” gibi.",
                 "İlandaki anahtar kelimeleri birebir kullan; “müşteri ilişkileri” arıyorlarsa sen de öyle yaz.",
                 "Üst bilgi ve alt bilgi alanına önemli bilgi koyma; bazı yazılımlar bu alanları okumaz.",
                 "Yaygın yazı tipleri seç; süslü yazı tipleri karakter hatasına yol açabilir.",
                 "Dosyayı ilan Word istemiyorsa metin seçilebilir PDF olarak kaydet; taranmış resim PDF okunmaz.",
                 "Dosya adını düzgün ver: “Ad-Soyad-CV.pdf”."])
    chk = _ul(["PDF'te metni fareyle seçebiliyor musun?","Başlıkların standart mı?","Yetenekler düz liste mi?","Tarihler aynı biçimde mi?","İlandaki 5 temel kelime CV'nde geçiyor mu?","Tek sayfa mı (ya da en fazla iki)?"])
    secs = [("ats-nedir","ATS nedir?","<p>ATS (aday takip sistemi), şirketlerin başvuruları toplayıp sıraladığı yazılımdır. CV'ni okur, bilgileri alanlara ayırır ve ilana ne kadar uyduğuna göre sıralar. İnsan çoğu zaman önce bu listeye bakar.</p><p>Sorun şu: güzel görünen birçok CV bu yazılımda parçalanır. Adın yanlış alana düşer, yeteneklerin hiç görünmez, deneyim tarihleri karışır.</p>"),
            ("neden-eleniyor","CV'm neden eleniyor?","<p>En sık üç neden var: tasarım (tablo, ikon, iki kolon), ilandaki kelimelerle eşleşmeyen ifadeler ve okunamayan dosya biçimi. Üçü de düzeltilebilir.</p>"),
            ("10-kural","ATS uyumlu CV için 10 kural", rules),
            ("kontrol","Göndermeden önce 6 soruluk kontrol", chk + "<p>Hepsine “evet” diyemiyorsan CV'ni bize gönder; ücretsiz raporda hangi alanın okunmadığını satır satır gösterelim.</p>")]
    faq = [("ATS uyumlu CV şablonu nerede bulunur?","Sade, tek kolonlu ve tablo içermeyen her şablon ATS uyumludur. Ücretsiz raporla kendi CV'nin durumunu öğrenebilirsin."),
           ("ATS uyumlu CV PDF mi Word mü olmalı?","İlan özellikle Word istemiyorsa metni seçilebilir PDF yeterlidir. Taranmış (resim) PDF kullanma."),
           ("Canva ile hazırladığım CV ATS uyumlu mu?","Tasarıma bağlı. Kolonlu ve ikonlu şablonlar çoğu zaman okunmaz; metni seçilebilir ve tek kolonluysa sorun azdır.")]
    return cvg_page("ats-uyumlu-cv.html","ATS uyumlu CV","ATS uyumlu CV|nasıl hazırlanır?",
        "Başvuru yazılımlarının okuyabildiği CV için 10 kural ve göndermeden önce 6 soruluk kontrol listesi.","6 dakika",
        "ATS Uyumlu CV Nasıl Hazırlanır? 2026 Kontrol Listesi | Laurus",
        "ATS uyumlu CV nedir, CV neden elenir? Başvuru yazılımlarının okuyabildiği CV için 10 kural, PDF mi Word mü sorusu ve göndermeden önce kontrol listesi.",
        secs, faq, ["cv-hazirlama.html","cv-ornekleri.html","ingilizce-cv.html","on-yazi-ornegi.html"])

def page_cv_en():
    tbl = '<div class="gtbl"><table><thead><tr><th>Türkçe başlık</th><th>İngilizce karşılığı</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in [
        ("Kişisel bilgiler","Contact Information"),("Profil özeti","Professional Summary"),("İş deneyimi","Work Experience"),("Eğitim","Education"),
        ("Yetenekler","Skills"),("Sertifikalar","Certifications"),("Yabancı dil","Languages"),("Projeler","Projects"),("Gönüllü çalışmalar","Volunteer Experience"),("Referanslar","References")]) + "</tbody></table></div>"
    verbs = _ul(["<b>Led</b> (yönettim), <b>Managed</b> (sorumluydum), <b>Delivered</b> (teslim ettim)","<b>Increased</b> (artırdım), <b>Reduced</b> (azalttım), <b>Improved</b> (iyileştirdim)","<b>Launched</b> (başlattım), <b>Built</b> (kurdum), <b>Designed</b> (tasarladım)","<b>Negotiated</b> (müzakere ettim), <b>Trained</b> (eğittim), <b>Analyzed</b> (analiz ettim)"])
    secs = [("basliklar","İngilizce CV başlıkları ve karşılıkları", tbl),
            ("fiiller","Güçlü fiillerle başla","<p>İngilizce CV'de her madde geçmiş zaman bir fiille başlar; “I” kullanılmaz. En sık işe yarayanlar:</p>"+verbs),
            ("farklar","Türkçe CV'den farkları", _ul(["Fotoğraf, doğum tarihi ve medeni hal yazılmaz; özellikle yurt dışı başvurularda çıkar.","Tarih biçimi “Mar 2022 – Aug 2025” olur.","Not ortalaması 4'lük sistemde verilir: “GPA: 3.2/4.0”.","Dil seviyesini Avrupa çerçevesiyle yaz: “English – C1 (IELTS 7.0)”."])),
            ("ornek","Örnek profil özeti", _ex("Professional Summary","Results-driven sales specialist with 5 years of B2B experience. Grew a 40-account regional portfolio by 18% in one year and consistently closed above target. Looking to bring consultative selling skills to an international team."))]
    faq = [("İngilizce CV'yi çeviri programıyla yapabilir miyim?","Kelime kelime çeviri çoğu zaman yapay durur ve iş terimleri yanlış çıkar. Başlıkları ve fiilleri bu rehberdeki gibi kullan; emin değilsen kontrol ettir."),
           ("Resume ile CV aynı şey mi?","Amerika'da “resume” kısa iş başvurusu belgesi, “CV” akademik ve uzun özgeçmiştir. Türkiye ve Avrupa'da ikisi de genelde aynı anlamda kullanılır.")]
    return cvg_page("ingilizce-cv.html","İngilizce CV","İngilizce CV|nasıl yazılır?",
        "Başlık karşılıkları, güçlü fiiller, Türkçe CV'den farkları ve örnek profil özeti. Yurt dışı ve yabancı şirket başvuruları için.","6 dakika",
        "İngilizce CV Nasıl Yazılır? Örnek ve Başlık Karşılıkları | Laurus",
        "İngilizce CV hazırlama rehberi: başlıkların İngilizce karşılıkları, güçlü fiiller, tarih ve not biçimi, örnek profil özeti (Professional Summary).",
        secs, faq, ["cv-hazirlama.html","cv-ornekleri.html","ats-uyumlu-cv.html","on-yazi-ornegi.html"])

def page_cv_cover():
    secs = [("yapi","İyi bir ön yazının yapısı", _ol(["<b>Giriş:</b> hangi pozisyona başvurduğunu ve neden bu şirketi seçtiğini bir cümlede söyle.","<b>Kanıt:</b> ilandaki en önemli iki ihtiyaca, kendi deneyiminden birer somut örnekle cevap ver.","<b>Kapanış:</b> görüşme isteğini net ve kısa yaz; teşekkür et."]) + "<p>Toplam 150–250 kelime yeter. Herkese aynı metni göndermek yerine her ilana iki cümleyi değiştirmek bile fark yaratır.</p>"),
            ("deneyimli","Örnek 1: deneyimli aday", _ex("Ön yazı","Merhaba, şirketinizin Satış Uzmanı ilanını büyük bir ilgiyle okudum. Son 5 yılda B2B kurumsal müşterilerle çalıştım ve sorumlu olduğum 40 müşterilik portföyde yıllık satışı yüzde 18 artırdım. İlanda vurguladığınız yeni pazar açma hedefine, bir önceki görevimde iki yeni şehirde kurduğum bayi ağıyla katkı sunabileceğime inanıyorum. Bu deneyimi ekibinize nasıl taşıyabileceğimi bir görüşmede anlatmak isterim. Zaman ayırdığınız için teşekkür ederim.")),
            ("yeni-mezun","Örnek 2: yeni mezun", _ex("Ön yazı","Merhaba, İşletme bölümünden bu yıl mezun oldum ve Pazarlama Asistanı pozisyonunuza başvuruyorum. Stajım boyunca haftalık satış raporları hazırladım, kariyer kulübümüzde 300 kişilik bir etkinliğin organizasyonunda yer aldım ve kulübün Instagram hesabını bir yıl yönettim. Markanızın dijital kanallardaki büyümesine öğrenmeye açık ve çalışkan bir ekip arkadaşı olarak katkı sunmak isterim. Görüşme fırsatı için şimdiden teşekkür ederim.")),
            ("kariyer-degisimi","Örnek 3: kariyer değiştiren aday", _ex("Ön yazı","Merhaba, 6 yıllık öğretmenlik deneyimimin ardından insan kaynakları alanına geçiyorum ve Eğitim ve Gelişim Uzmanı ilanınıza başvuruyorum. Yıllarca farklı yaş gruplarına program tasarladım, ölçme ve değerlendirme yaptım ve velilerle zor görüşmeleri yönettim. Bu sene tamamladığım insan kaynakları sertifika programıyla bu deneyimi kurumsal eğitimlere taşımaya hazırım. Deneyimimin ekibinize nasıl katkı sağlayacağını konuşmak isterim.")),
            ("kisa","İş sitelerindeki kısa ön yazı kutusu", "<p>Birçok başvuru formunda 500 karakterlik bir kutu çıkar. Buraya yukarıdaki yapının kısa hâlini yaz: pozisyon, en güçlü bir kanıt ve görüşme isteği. Üç cümle yeter.</p>"),
            ("hatalar","Sık yapılan hatalar", _ul(["Her ilana aynı metni göndermek.","CV'deki her şeyi tekrar anlatmak.","“Her türlü işe hazırım” gibi hedefsiz ifadeler.","Şirketin ya da yetkilinin adını yanlış yazmak."]))]
    faq = [("Ön yazı zorunlu mu?","Her ilanda değil ama yazıldığında öne geçirir; özellikle kutu boş bırakıldığında bu bir fırsat kaybıdır."),
           ("Ön yazı ile niyet mektubu aynı şey mi?","İş başvurularında evet, aynı anlamda kullanılır. Akademik başvurularda niyet mektubu daha uzun ve kişiseldir.")]
    return cvg_page("on-yazi-ornegi.html","Ön yazı örnekleri","Ön yazı örnekleri:|kopyala, uyarla.",
        "Deneyimli, yeni mezun ve kariyer değiştiren adaylar için üç hazır ön yazı; iş sitelerindeki kısa kutu için de üç cümlelik versiyon.","5 dakika",
        "Ön Yazı Örnekleri 2026: İş Başvurusu İçin Hazır Şablon | Laurus",
        "İş başvurusu ön yazı örnekleri: deneyimli, yeni mezun ve kariyer değiştiren adaylar için hazır şablonlar, ön yazı nasıl yazılır ve sık yapılan hatalar.",
        secs, faq, ["cv-hazirlama.html","maas-beklentisi.html","cv-ornekleri.html","ats-uyumlu-cv.html"])

def page_cv_salary():
    secs = [("arastir","Önce piyasayı araştır", _ul(["Aynı pozisyon için yayımlanan ilanlarda maaş aralığı yazıyorsa not al.","Maaş karşılaştırma sitelerine ve sektör raporlarına bak; şehir, deneyim yılı ve şirket büyüklüğüne göre süz.","Aynı işi yapan tanıdıklarına aralık sor; tek rakam değil, aralık iste."])),
            ("cvde","CV'de ücret beklentisi yazılır mı?", "<p>İlan özellikle istemiyorsa CV'ye ücret beklentisi yazılmaz. CV yeteneklerini anlatır; rakam erken yazılırsa ya eleme sebebi olur ya da pazarlık payını daraltır. İlan “ücret beklentinizi belirtin” diyorsa rakamı CV'ye değil, ön yazıya ya da başvuru formundaki ilgili alana yaz ve net mi brüt mü olduğunu belirt.</p>"),
            ("kutu","Formdaki maaş kutusuna ne yazılır?", "<p>Kutu tek rakam istiyorsa araştırdığın aralığın üst yarısından bir rakam yaz. Aralık yazılabiliyorsa alt sınırın, kabul edebileceğin en düşük rakamdan biraz yukarıda olsun. Rakamın <b>net mi brüt mü</b> olduğunu mutlaka belirt; açıklama alanı varsa “net, yan haklar hariç” gibi kısa bir not ekle.</p><p>Kutuyu boş bırakmak ya da “1” yazmak bazı sistemlerde başvurunu filtreye takar.</p>"),
            ("mulakat","Mülakatta nasıl söylenir?", _ex("Örnek cevap","Araştırmalarım ve deneyimim doğrultusunda net 55–65 bin TL aralığını düşünüyorum. Yan haklar ve sorumluluklar netleştiğinde bu konuyu birlikte değerlendirmekten memnuniyet duyarım.") + "<p>Örnekteki rakamlar yalnızca cümle yapısını göstermek içindir; kendi araştırmanla değiştir.</p>"),
            ("yan-haklar","Yan hakları da hesaba kat", _ul(["Yemek, yol ve özel sağlık sigortası","Prim ve ikramiye düzeni","Uzaktan ya da hibrit çalışma","Yıllık izin ve eğitim bütçesi"]) + "<p>Toplam paketi karşılaştır; bazen daha düşük maaş, yan haklarla daha yüksek bir toplam eder.</p>")]
    faq = [("Maaş beklentisi net mi brüt mü yazılır?","Hangisini yazdığını açıkça belirt. Türkiye'de adaylar genelde net konuşur; şirket brüt düşünebilir, karışıklık pazarlıkta sorun çıkarır."),
           ("Maaş beklentisini düşük yazarsam işe alınma şansım artar mı?","Her zaman değil. Çok düşük rakam deneyimsizlik gibi okunabilir; araştırmaya dayalı makul bir aralık daha güven verir.")]
    return cvg_page("maas-beklentisi.html","Maaş beklentisi","Maaş beklentisi|ne yazılmalı?",
        "Başvuru formundaki kutuya ve mülakatta ne yazılır, nasıl söylenir? Araştırma yöntemi, net ve brüt farkı, örnek cevap ve yan haklar.","5 dakika",
        "Maaş Beklentisi Ne Yazılmalı? Formda ve Mülakatta Doğru Cevap | Laurus",
        "Maaş beklentisi ne yazılır, CV'de ücret beklentisi belirtilir mi? Formdaki maaş kutusu, mülakatta maaş sorusuna örnek cevap, net ve brüt farkı ve yan haklar.",
        secs, faq, ["cv-hazirlama.html","on-yazi-ornegi.html","cv-ornekleri.html","ats-uyumlu-cv.html"])

CV_PAGES = {
  "cv-hazirlama.html": page_cv,
  "cv-ornekleri.html": page_cv_examples,
  "ats-uyumlu-cv.html": page_cv_ats,
  "ingilizce-cv.html": page_cv_en,
  "on-yazi-ornegi.html": page_cv_cover,
  "maas-beklentisi.html": page_cv_salary,
}
CV_NAMES = {"cv-ornekleri.html":"CV örnekleri","ats-uyumlu-cv.html":"ATS uyumlu CV","ingilizce-cv.html":"İngilizce CV","on-yazi-ornegi.html":"Ön yazı örnekleri","maas-beklentisi.html":"Maaş beklentisi"}
for _s,_f in CV_PAGES.items():
    PAGES[_s] = (_f, "cv")
    if _s == "cv-hazirlama.html":
        PAGE_META[_s] = dict(crumb=[("CV hazırlama","/cv-hazirlama")], service=("CV hazırlama ve kariyer danışmanlığı","250","ATS uyumlu Türkçe ve İngilizce CV, ilana özel ön yazı ve kariyer danışmanlığı."), offers=[("CV Oluşturma","250"),("CV Oluşturma + Başvuru Kiti","650")])
    else:
        PAGE_META[_s] = dict(crumb=[("CV hazırlama","/cv-hazirlama"),(CV_NAMES[_s],"/"+_s.replace(".html",""))], article=True)
PT_NAMES.update({"cv-hazirlama":"CV Hazırlama","cv-ornekleri":"CV Örnekleri","ats-uyumlu-cv":"ATS Uyumlu CV","ingilizce-cv":"İngilizce CV","on-yazi-ornegi":"Ön Yazı","maas-beklentisi":"Maaş Beklentisi"})

# ---------- v24: keyword guides (fiyat, hakkımda, yeni mezun, mülakat) ----------
def _exs(items): return "".join(_ex(t, x) for t, x in items)

def page_cv_prices():
    tbl = '<div class="gtbl"><table><thead><tr><th>Paket</th><th>İçerik</th><th>Fiyat</th></tr></thead><tbody><tr><td>CV Oluşturma</td><td>Kısa CV (Türkçe ve İngilizce), detaylı Türkçe özgeçmiş, ATS okunabilirlik raporu, PDF ve Word, 2 düzeltme turu</td><td><b>250 ₺</b></td></tr><tr><td>CV Oluşturma + Başvuru Kiti</td><td>CV paketi, İngilizce detaylı özgeçmiş, 5 ilana özel ön yazı, maaş rakamı ve gerekçesi, profil metinleri</td><td><b>650 ₺</b></td></tr><tr><td>Birebir danışmanlık</td><td>60 dakika görüşme, şirkete özel İK ön görüşme provası ve mülakat hazırlığı, profil kurulumu, başvuru desteği</td><td>Görüşmede netleşir</td></tr></tbody></table></div>'
    secs = [("etkenler","CV hazırlama fiyatını belirleyen 5 etken", _ol(["<b>Deneyim seviyesi:</b> yeni mezun CV'si ile 15 yıllık yönetici özgeçmişi aynı emek değildir.","<b>Dil:</b> yalnızca Türkçe mi, İngilizce de isteniyor mu?","<b>Kapsam:</b> sadece CV mi; ön yazı, profil metni ve maaş araştırması da var mı?","<b>Düzeltme hakkı:</b> kaç tur revizyon dahil?","<b>Teslim süresi:</b> acil işler genelde daha pahalıdır."]) + "<p>Türkiye'de profesyonel CV hazırlama hizmeti, kapsamına göre birkaç yüz liradan birkaç bin liraya kadar değişiyor. Fiyatı karşılaştırırken rakama değil, pakete ne girdiğine bak.</p>"),
            ("paketler","Laurus Kariyer paketleri ve fiyatları", tbl + '<p>Tüm ödemeler tek seferliktir; abonelik yoktur. Paketlerin ayrıntısı ve kimin hazırladığı için <a href="cv-hazirlama.html#paketler">CV hazırlama hizmeti</a> sayfasına bak.</p>'),
            ("odeme","Ödeme nasıl yapılır?", _ol(["<b>Önce taslak:</b> CV'ni gönderirsin, yeni CV'nin ilk sayfasını 1 iş günü içinde görürsün.","<b>Beğenmezsen ödeme yok:</b> taslağı beğenmezsen hiçbir şey ödemezsin.","<b>Beğenirsen havale/EFT:</b> hesap Batuhan Selbes adına; açıklamaya adını ve soyadını yazarsın.","<b>Dosyaların gelir:</b> PDF ve Word dosyaların WhatsApp'tan teslim edilir, iki düzeltme turu dahildir."]) + "<p>Şahıs olarak çalışıyoruz; şimdilik fatura kesemiyoruz. Ödemenin karşılığı, yazılı olarak teslim ettiğimiz dosyalarındır.</p>"),
            ("ucretsiz","Ücretsiz araçlar ne zaman yeter?", "<p>Deneyimin azsa, başvurduğun ilan sayısı sınırlıysa ve yazı yazmakta rahatsan ücretsiz bir şablonla iyi bir CV çıkarabilirsin; <a href=\"cv-ornekleri.html\">CV örnekleri</a> ve <a href=\"ats-uyumlu-cv.html\">ATS uyumlu CV</a> rehberlerimiz bunun için var.</p><p>Şu durumlarda profesyonel destek almak mantıklıdır: çok başvurup dönüş alamıyorsan, sektör ya da kariyer değiştiriyorsan, yurt dışına başvuruyorsan ya da deneyimini kâğıda dökmekte zorlanıyorsan.</p>"),
            ("ucuz","Çok ucuz hizmetlerde nelere dikkat etmeli?", _ul(["Hazır şablona yalnızca bilgilerini yapıştıran işler; içerik aynı kalır.","Tablo ve grafik dolu, yazılımların okuyamadığı tasarımlar.","Düzeltme hakkı olmayan ya da Word dosyası vermeyen teslimler.","Kişisel verinin ne olacağını söylemeyen satıcılar."]) + "<p>Bizim fiyatımız neden 250 ₺? CV'ni kişiye özel yazıyoruz ama şablonlarımız ve kontrol araçlarımız hazır. Bir de taslağı görmeden ödeme almıyoruz; beğenmezsen hiçbir şey kaybetmezsin.</p>"),
            ("sure","Süreç ve teslim süresi", "<p>CV'ni WhatsApp'tan gönderirsin; aynı gün ücretsiz okunabilirlik raporunu alırsın. Devam etmek istersen ertesi iş günü yeni CV'nin ilk sayfasını görürsün. Beğenirsen ödersin, dosyaların 2 iş günü içinde hazır olur. İki düzeltme turu fiyata dahildir.</p>")]
    faq = [("CV hazırlatmak ne kadar tutar?","Laurus Kariyer'de CV Oluşturma paketi 250 ₺, CV Oluşturma + Başvuru Kiti 650 ₺'dir. Ödeme tek seferliktir ve taslağı beğendikten sonra yapılır. Piyasada fiyatlar kapsama göre birkaç yüz liradan birkaç bin liraya kadar değişir."),
           ("CV'yi profesyonele yazdırmak işe yarar mı?","CV tek başına iş buldurmaz; ama okunmayan bir CV hiç değerlendirilmez. Profesyonel destek, deneyimini doğru kelimelerle ve yazılımların okuyabildiği bir düzende sunmanı sağlar."),
           ("CV kaç günde teslim edilir?","Ücretsiz rapor aynı gün, taslak 1 iş günü içinde, CV dosyaları toplam 2 iş günü içinde teslim edilir."),
           ("Ödemeyi ne zaman yapıyorum?","Taslağı gördükten ve beğendikten sonra, havale/EFT ile. Beğenmezsen ödeme yapmazsın."),
           ("İngilizce CV ayrıca ücretli mi?","Kısa İngilizce CV, CV paketine dahildir. Detaylı İngilizce özgeçmiş Başvuru Kiti'nde yer alır.")]
    return cvg_page("cv-hazirlama-fiyatlari.html","CV hazırlama fiyatları","CV hazırlama|fiyatları",
        "Profesyonel CV hazırlama ne kadar tutar, fiyat neye göre değişir? Paket içerikleri, ücretsiz araçların yettiği durumlar ve ucuz hizmetlerde dikkat edilecekler.","4 dakika",
        "CV Hazırlama Fiyatları 2026: Hizmet Ne Kadar Tutar?",
        "Profesyonel CV hazırlama fiyatları neye göre değişir? Paket içerikleri, ATS uyumlu CV ve ön yazı ücretleri, ucuz hizmetlerde dikkat edilecekler.",
        secs, faq, ["cv-hazirlama.html","ats-uyumlu-cv.html","cv-ornekleri.html","on-yazi-ornegi.html"])

def page_cv_about():
    secs = [("nedir","CV'de hakkımda kısmına ne yazılır?", "<p>CV'de hakkımda kısmına üç şey yazılır: kim olduğun, rakamla desteklenmiş en güçlü sonucun ve ne aradığın. Hakkımda (profil özeti), CV'nin en üstünde duran 2–4 cümlelik tanıtımdır. İşe alımcı çoğu zaman önce burayı okur; yazılımlar da pozisyonla eşleşen kelimeleri burada arar. İyi bir özet, özgeçmişin geri kalanının okunmasını sağlar.</p>"),
            ("formul","3 cümlelik formül", _ol(["<b>Kimsin:</b> unvanın ve deneyim yılın.","<b>Ne yaptın:</b> rakamla desteklenmiş en güçlü sonucun.","<b>Ne arıyorsun:</b> hedeflediğin rol ve katacağın değer."]) + _ex("Formülün uygulanmış hali","7 yıllık deneyime sahip dijital pazarlama uzmanıyım. Son görevimde reklam bütçesini değiştirmeden dönüşüm oranını yüzde 32 artırdım. Performans pazarlama ekibini büyütebileceğim bir yönetici rolü arıyorum.")),
            ("yeni-mezun","Yeni mezun ve öğrenci için hakkımda örnekleri", _exs([("İşletme yeni mezunu","İşletme bölümünden 2026'da mezun oldum. Stajımda haftalık satış raporlarını hazırladım, kariyer kulübünde 300 kişilik bir etkinliğin organizasyonunda görev aldım. Pazarlama alanında öğrenerek büyüyebileceğim bir başlangıç pozisyonu arıyorum."),("Bilgisayar mühendisliği öğrencisi","Bilgisayar mühendisliği 4. sınıf öğrencisiyim. Bitirme projemde mobil bir rezervasyon uygulaması geliştirdim; iki yaz stajında web ön yüz ekibinde çalıştım. Mezuniyet sonrası tam zamanlı yazılım geliştirici olarak çalışmak istiyorum."),("Deneyimi olmayan aday","Lise mezunuyum ve ilk tam zamanlı işimi arıyorum. Yaz dönemlerinde aile işletmemizde kasa ve müşteri karşılama görevlerini yürüttüm. Dakik, öğrenmeye açık ve ekip içinde uyumlu çalışan biriyim.")])),
            ("deneyimli","Deneyimli adaylar için hakkımda örnekleri", _exs([("Satış","B2B satışta 7 yıllık deneyime sahibim. 40 kurumsal müşteriden oluşan portföyde yıllık satışı yüzde 18 artırdım. Bölge satış yöneticiliği sorumluluğu almak istiyorum."),("Muhasebe","Genel muhasebe ve vergi süreçlerinde 6 yıllık deneyimim var. Ay sonu kapanış süresini 8 iş gününden 5 iş gününe indirdim. Kurumsal bir finans ekibinde kıdemli uzman olarak çalışmayı hedefliyorum."),("Müşteri hizmetleri","Çağrı merkezi ve canlı destek kanallarında 4 yıl çalıştım. Günde ortalama 70 görüşme yürütürken memnuniyet puanımı yüzde 92'nin üzerinde tuttum. Ekip liderliğine geçmek istiyorum."),("Proje yönetimi","Yazılım projelerinde 9 yıllık deneyime sahip proje yöneticisiyim. 12 kişilik ekiplerle 15'ten fazla projeyi zamanında teslim ettim. Çevik yöntemlerle çalışan, ürün odaklı bir ekip arıyorum.")])),
            ("kariyer-degisikligi","Kariyer değiştirenler için örnekler", _exs([("Öğretmenlikten insan kaynaklarına","8 yıl İngilizce öğretmenliği yaptım; eğitim tasarımı, sunum ve birebir geri bildirim konularında deneyimliyim. İnsan kaynakları sertifika programını tamamladım. Eğitim ve gelişim alanında uzman yardımcısı olarak çalışmak istiyorum."),("Bankacılıktan veri analizine","Bireysel bankacılıkta 5 yıl çalıştım, müşteri verisiyle günlük raporlama yaptım. Son bir yılda SQL ve veri görselleştirme eğitimlerini tamamlayıp üç portföy projesi hazırladım. Veri analisti olarak kariyerime devam etmeyi hedefliyorum.")]) + "<p>Kariyer değiştirirken eski işindeki <b>aktarılabilir becerileri</b> ve yeni alan için attığın somut adımı (eğitim, sertifika, proje) aynı paragrafta göster.</p>"),
            ("ingilizce","İngilizce “summary” örneği", _ex("Professional summary","Sales professional with 7 years of B2B experience. Grew a 40-account corporate portfolio by 18% year over year. Seeking a regional sales manager role where I can lead a team and expand key accounts.") + '<p>Daha fazlası için <a href="ingilizce-cv.html">İngilizce CV</a> rehberine bak.</p>'),
            ("klise","Kaçınılacak klişeler", _ul(["“Dinamik, yenilikçi, sonuç odaklı” gibi kanıtsız sıfat dizileri.","“Kendimi geliştirebileceğim bir kurum arıyorum”: ne katacağını söylemiyor.","Beş cümleyi aşan, paragraf paragraf hayat hikâyesi.","Her ilana aynı özet: ilandaki unvanı ve iki anahtar beceriyi özete taşı."]))]
    faq = [("CV'de hakkımda kısmı kaç cümle olmalı?","2–4 cümle, en fazla 60–70 kelime. Daha uzunu okunmaz."),
           ("Hakkımda yazısı ile kariyer hedefi aynı şey mi?","Değil. Kariyer hedefi yalnızca ne istediğini söyler; hakkımda yazısı kim olduğunu, neyi başardığını ve ne aradığını birlikte anlatır."),
           ("Deneyimim yoksa hakkımda kısmına ne yazarım?","Eğitimini, stajını, projelerini ve gönüllü işlerini yaz. Hangi alanda başlamak istediğini net söyle."),
           ("Hakkımda yazısında “ben” diye mi yazılır?","Türkçede birinci tekil şahıs doğaldır (“çalıştım”, “yönettim”). “Ben” zamirini tekrar etmeye gerek yok.")]
    return cvg_page("cv-hakkimda-yazisi.html","CV hakkımda yazısı","CV hakkımda yazısı|örnekleri",
        "CV'de hakkımda kısmına ne yazılır? 3 cümlelik formül ve yeni mezun, deneyimli ve kariyer değiştirenler için kopyalayıp uyarlayabileceğin 10 örnek.","6 dakika",
        "CV Hakkımda Kısmına Ne Yazılır? 10 Hakkımda Yazısı Örneği",
        "CV'de hakkımda kısmına ne yazılır? Yeni mezun, deneyimli ve kariyer değiştirenler için kopyalanabilir 10 hakkımda yazısı örneği ve yazım formülü.",
        secs, faq, ["cv-hazirlama.html","cv-ornekleri.html","yeni-mezun-cv.html","ingilizce-cv.html"])

def page_cv_grad():
    sample = '<div class="gex"><b>Örnek yeni mezun CV</b><p><b>Deniz Kaya</b> · İstanbul · 05xx xxx xx xx · <!--email_off-->deniz.kaya@ornek.com<!--/email_off--></p><p><b>Profil:</b> İşletme bölümü 2026 mezunuyum. Stajımda haftalık satış raporlarını hazırladım, kariyer kulübünde etkinlik organizasyonu yürüttüm. Pazarlama alanında başlangıç pozisyonu arıyorum.</p><p><b>Eğitim:</b> İşletme, Lisans · 2022–2026 · Ortalama 3,2/4</p><p><b>Staj:</b> Satış Stajyeri, Örnek Dağıtım A.Ş. · Tem–Ağu 2025<br>• Haftalık satış raporlarını hazırlayıp ekip toplantısında sundum.<br>• 120 müşterilik listeyi güncelleyip CRM\'e aktardım.</p><p><b>Proje ve kulüp:</b> Kariyer Kulübü, Etkinlik Ekibi · 2024–2026<br>• 300 kişilik kariyer gününün organizasyonunda görev aldım.<br>• Kulübün Instagram hesabını 1.200\'den 3.400 takipçiye çıkardım.</p><p><b>Yetenekler:</b> Excel (ileri), sunum hazırlama, İngilizce B2, sosyal medya yönetimi</p></div>'
    secs = [("ne-yazilir","Deneyim yoksa CV'ye ne yazılır?", "<p>“Deneyimim yok” çoğu zaman doğru değildir; yalnızca maaşlı iş deneyimin yoktur. Staj, bitirme projesi, kulüp, gönüllülük, yarı zamanlı iş ve aldığın eğitimler deneyimdir. Önemli olan bunları iş diliyle yazmak: ne yaptın, nasıl yaptın, ne değişti.</p>"),
            ("sira","Yeni mezun CV'sinde bölüm sırası", _ol(["İletişim bilgileri","Profil özeti (2–3 cümle)","Eğitim: deneyim azken eğitimi üste al","Staj ve iş deneyimi","Projeler, kulüpler ve gönüllülük","Yetenekler, diller ve sertifikalar"])),
            ("staj","Staj, proje ve kulüpleri deneyim gibi yazmak", _ul(["Her maddeye bir fiille başla: hazırladım, yürüttüm, geliştirdim, sundum.","Mümkünse rakam ver: kişi sayısı, süre, artış oranı.","Bitirme projeni tek satırda anlat: konu, kullandığın araç, sonuç.","Yarı zamanlı işleri küçümseme; kasiyerlik ve garsonluk sorumluluk ve müşteri iletişimi gösterir."])),
            ("ornek","Dolu bir yeni mezun CV örneği", sample + '<p>Farklı meslekler için <a href="cv-ornekleri.html">CV örnekleri</a> sayfasına bak.</p>'),
            ("ats","ATS için anahtar kelimeler", '<p>Başvurduğun ilanda geçen unvanı ve becerileri CV\'nde aynı kelimelerle yaz. İlan “Excel” diyorsa “tablo programı” yazma. Tek sütunlu, sade bir düzen kullan; ayrıntılar <a href="ats-uyumlu-cv.html">ATS uyumlu CV</a> rehberinde.</p>'),
            ("hatalar","Sık yapılan hatalar", _ul(["Kimlik numarası, doğum yeri, medeni durum gibi gereksiz kişisel bilgiler.","İki sayfayı aşan CV: yeni mezun için tek sayfa yeter.","“Öğrenmeye açık, takım oyuncusu” gibi kanıtsız sıfatlar.","Her ilana aynı CV'yi göndermek.","Ciddi olmayan e-posta adresi."]))]
    faq = [("Yeni mezun CV'sine not ortalaması yazılır mı?","Ortalaman 3,0/4 ve üzerindeyse yazmak avantajdır. Düşükse yazmak zorunda değilsin; proje ve stajlarını öne çıkar."),
           ("Yeni mezun CV'si kaç sayfa olmalı?","Tek sayfa. İşe alımcı ilk bakışta eğitimini, stajını ve becerilerini görebilmeli."),
           ("CV'ye fotoğraf konur mu?","Zorunlu değil. Türkiye'de hâlâ yaygın; koyacaksan sade, güncel ve profesyonel bir fotoğraf seç. Yurt dışı başvurularında genellikle konmaz."),
           ("Hiç stajım yoksa ne yazarım?","Ders projelerini, bitirme tezini, kulüp ve gönüllü çalışmalarını, çevrimiçi sertifikalarını ve yarı zamanlı işlerini yaz.")]
    return cvg_page("yeni-mezun-cv.html","Yeni mezun CV","Yeni mezun|CV örneği",
        "İş deneyimi olmadan da güçlü bir CV yazılır. Bölüm sırası, staj ve projeleri deneyim gibi yazma, dolu bir örnek ve sık yapılan hatalar.","6 dakika",
        "Yeni Mezun CV Örneği: Deneyimsiz CV Nasıl Hazırlanır?",
        "İş deneyimi olmadan güçlü CV yazılır. Yeni mezun ve öğrenci CV örneği, staj ve projeleri öne çıkarma, deneyimsiz CV'de sık yapılan hatalar.",
        secs, faq, ["cv-hazirlama.html","cv-hakkimda-yazisi.html","cv-ornekleri.html","on-yazi-ornegi.html"])

def page_cv_intro():
    secs = [("neyi-olcer","İK bu soruyla neyi ölçer?", "<p>“Bize kendinizden bahseder misiniz?” çoğu mülakatın ilk sorusudur. Karşındaki kişi hayat hikâyeni değil; kendini derli toplu anlatıp anlatamadığını, pozisyonla bağ kurup kuramadığını ve iletişim tarzını görmek ister.</p>"),
            ("formul","Geçmiş, bugün, gelecek formülü", _ol(["<b>Bugün:</b> şu an ne yapıyorsun, en güçlü yanın ne?","<b>Geçmiş:</b> buraya nasıl geldin; bir ya da iki somut başarı.","<b>Gelecek:</b> neden bu pozisyon, neden bu şirket?"]) + "<p>Toplam süre 60–90 saniye olsun. Cevabını yaz, sesli prova et; ama ezberleme, ana başlıkları aklında tut.</p>"),
            ("yeni-mezun","Yeni mezun için örnek cevap", _ex("Örnek","Bu yıl işletme bölümünden mezun oldum. Okul boyunca pazarlamaya ilgi duydum; kariyer kulübünde etkinlik ekibindeydim, kulübün sosyal medya hesabını yönettim ve takipçi sayısını üç katına yakın artırdım. Geçen yaz bir dağıtım şirketinde satış stajı yaptım, haftalık raporları ben hazırlıyordum. Sizin ilanınızda içerik ve raporlama birlikte geçtiği için başvurdum; ikisini de severek yapıyorum ve bu alanda kendimi geliştirmek istiyorum.")),
            ("deneyimli","Deneyimli aday için örnek cevap", _ex("Örnek","Yedi yıldır B2B satış alanında çalışıyorum; şu an 40 kurumsal müşteriden oluşan bir portföyü yönetiyorum. Son iki yılda bu portföyde satışı yüzde 18 büyüttüm ve ekibe yeni katılan dört arkadaşın işbaşı eğitimini verdim. Bir sonraki adımda ekip yönetmek istiyorum; sizin bölge satış yöneticisi pozisyonunuz hem sektör hem de sorumluluk açısından tam aradığım yer.")),
            ("kariyer","Kariyer değiştiren için örnek cevap", _ex("Örnek","Sekiz yıl İngilizce öğretmenliği yaptım. Bu süreçte en çok keyif aldığım iş, yeni öğretmenlere verdiğim eğitimleri tasarlamaktı. Geçen yıl insan kaynakları sertifika programını tamamladım ve bir derneğin gönüllü oryantasyon programını hazırladım. Eğitim ve gelişim alanına geçmek istiyorum; öğretmenlikteki deneyimim bu rolde doğrudan işime yarayacak.")),
            ("ingilizce","İngilizce örnek: “Tell me about yourself”", _ex("Sample answer","I’m a sales professional with seven years of B2B experience. I currently manage a portfolio of 40 corporate accounts and grew it by 18 percent over the last two years. I also onboarded four new team members. I’m now looking for a role where I can lead a team, which is why this regional sales manager position caught my attention.")),
            ("hatalar","Kaçınılacak hatalar", _ul(["Doğum yerinden başlayıp bütün hayatını anlatmak.","CV'yi satır satır okumak.","Üç dakikayı aşmak.","Önceki işyeri ya da yönetici hakkında olumsuz konuşmak.","Pozisyonla hiç bağ kurmadan bitirmek."]) + '<p>Mülakattan önce <a href="maas-beklentisi.html">maaş beklentisi</a> sorusuna da hazırlan; çoğu zaman aynı görüşmede gelir.</p>')]
    faq = [("“Kendinizden bahseder misiniz?” cevabı kaç dakika sürmeli?","60–90 saniye idealdir. İki dakikayı aşarsan dinleyicinin dikkati dağılır."),
           ("Mülakatta özel hayattan bahsedilir mi?","Gerek yok. Yaş, medeni durum ya da aile bilgisi yerine işle ilgili deneyimini ve hedefini anlat."),
           ("Cevabı ezberlemeli miyim?","Ezber robotik durur. Üç ana başlığı aklında tut, birkaç kez sesli prova et."),
           ("Online mülakatta ne değişir?","İçerik aynı kalır. Kameraya bak, sessiz ve aydınlık bir ortam seç, notlarını ekranın yanında anahtar kelimeler halinde tut.")]
    return cvg_page("mulakatta-kendini-tanitma.html","Mülakatta kendini tanıtma","Mülakatta|kendini tanıtma",
        "“Bize kendinizden bahseder misiniz?” sorusuna 60 saniyelik cevap formülü; yeni mezun, deneyimli ve kariyer değiştirenler için örnek metinler.","5 dakika",
        "Mülakatta Kendini Tanıtma Örnekleri ve Hazır Cevaplar",
        "“Bize kendinizden bahseder misiniz?” sorusuna 60 saniyelik cevap formülü, yeni mezun ve deneyimli için örnek metinler, kaçınılacak hatalar.",
        secs, faq, ["cv-hazirlama.html","maas-beklentisi.html","cv-hakkimda-yazisi.html","on-yazi-ornegi.html"])

_NEW = {"cv-hazirlama-fiyatlari.html":(page_cv_prices,"CV hazırlama fiyatları","CV Hazırlama Fiyatları"),
        "cv-hakkimda-yazisi.html":(page_cv_about,"CV hakkımda yazısı","CV Hakkımda Yazısı"),
        "yeni-mezun-cv.html":(page_cv_grad,"Yeni mezun CV","Yeni Mezun CV"),
        "mulakatta-kendini-tanitma.html":(page_cv_intro,"Mülakatta kendini tanıtma","Mülakatta Kendini Tanıtma")}
for _s,(_f,_n,_pt) in _NEW.items():
    PAGES[_s] = (_f, "cv"); CV_NAMES[_s] = _n
    PAGE_META[_s] = dict(crumb=[("CV hazırlama","/cv-hazirlama"),(_n,"/"+_s.replace(".html",""))], article=True)
    PT_NAMES[_s.replace(".html","")] = _pt

# ---------- v31: SEO guides (başvuru maili, LinkedIn profili, CV nasıl hazırlanır) ----------
def page_cv_mail():
    secs = [("konu","Konu satırına ne yazılır?", "<p>İşe alımcı gelen kutusunda önce konu satırını görür. Konu; pozisyonu, adını ve varsa ilan numarasını içermeli. İlanda konu biçimi belirtilmişse aynen onu kullan.</p>" + _ul(["<b>İlanlı başvuru:</b> Satış Uzmanı Başvurusu – Ayşe Yılmaz","<b>İlan numarası varsa:</b> Muhasebe Uzmanı (İlan No: 2451) – Mehmet Demir","<b>Genel başvuru:</b> Genel Başvuru – Grafik Tasarımcı – Elif Kara","<b>Referansla başvuru:</b> Ali Öztürk'ün yönlendirmesiyle – İK Uzmanı Başvurusu"])),
            ("yapi","İş başvuru maili nasıl yazılır? 5 parça", _ol(["<b>Hitap:</b> isim biliyorsan “Sayın Ayşe Hanım”, bilmiyorsan “Merhaba” ya da “Sayın İnsan Kaynakları Ekibi”.","<b>Neden yazdığın:</b> hangi pozisyona, ilanı nerede gördüğün.","<b>Seni anlatan iki cümle:</b> deneyim yılın ve ilanla en çok örtüşen sonucun.","<b>Ekler ve uygunluk:</b> CV'nin ekte olduğu, görüşmeye ne zaman uygun olduğun.","<b>Kapanış ve imza:</b> ad soyad, telefon, LinkedIn adresi."]) + "<p>Toplam uzunluk 5–8 satır olsun. Mail, CV'nin tekrarı değil; CV'yi açtıran kısa bir davettir.</p>"),
            ("ornekler","Kopyalayıp uyarlayabileceğin başvuru maili örnekleri", _exs([
                ("İlana başvuru","Merhaba,<br><br>Kariyer sitenizde yayımlanan Satış Uzmanı ilanına başvurmak istiyorum. B2B satışta 5 yıllık deneyimim var; son görevimde 40 kurumsal müşteriden oluşan portföyde yıllık satışı yüzde 18 artırdım.<br><br>CV'm ekte. Uygun gördüğünüz bir zamanda görüşmekten memnuniyet duyarım.<br><br>Saygılarımla,<br>Ad Soyad · 05xx xxx xx xx"),
                ("Yeni mezun","Merhaba,<br><br>Pazarlama Uzman Yardımcısı ilanınıza başvuruyorum. Bu yıl işletme bölümünden mezun oldum; stajımda haftalık satış raporlarını hazırladım, üniversite kariyer kulübünün sosyal medya hesabını bir yıl yönettim.<br><br>CV'm ve ön yazım ekte. Görüşme için hafta içi her gün uygunum.<br><br>Saygılarımla,<br>Ad Soyad · 05xx xxx xx xx"),
                ("Staj başvurusu","Merhaba,<br><br>Bilgisayar mühendisliği 3. sınıf öğrencisiyim ve yaz dönemi yazılım stajı için başvurmak istiyorum. Okul projelerimde web ön yüz geliştirme üzerine çalıştım; örnek projelerimin bağlantısı CV'mde yer alıyor.<br><br>Zorunlu staj sürem 30 iş günü, sigortam üniversite tarafından karşılanıyor. CV'm ekte.<br><br>Saygılarımla,<br>Ad Soyad · 05xx xxx xx xx"),
                ("Genel (ilansız) başvuru","Merhaba,<br><br>Şirketinizin çalışmalarını bir süredir takip ediyorum. Açık bir ilanınız olmasa da grafik tasarım ekibinizde değerlendirilmek üzere CV'mi paylaşmak istedim. 4 yıldır marka kimliği ve sosyal medya tasarımı üzerine çalışıyorum; portfolyom CV'mde bağlantılı.<br><br>Uygun bir pozisyon açıldığında görüşmekten mutluluk duyarım.<br><br>Saygılarımla,<br>Ad Soyad · 05xx xxx xx xx"),
                ("Referansla başvuru","Sayın Ayşe Hanım,<br><br>Ekibinizden Ali Öztürk, açılan İK Uzmanı pozisyonu için sizinle iletişime geçmemi önerdi. İşe alım ve çalışan deneyimi alanında 6 yıldır çalışıyorum; son görevimde yılda ortalama 60 pozisyonun işe alım sürecini yürüttüm.<br><br>CV'm ekte. Uygun olduğunuz bir zamanda kısa bir görüşme yapmayı çok isterim.<br><br>Saygılarımla,<br>Ad Soyad · 05xx xxx xx xx"),
                ("İngilizce başvuru maili","Dear Hiring Team,<br><br>I am writing to apply for the Customer Success Specialist position listed on your careers page. I have four years of experience in customer support and kept my satisfaction score above 92% while handling around 70 conversations a day.<br><br>My résumé is attached. I would welcome the opportunity to discuss the role.<br><br>Kind regards,<br>Name Surname · +90 5xx xxx xx xx")]) + "<p>Örneklerdeki rakamlar yalnızca cümle yapısını göstermek içindir; kendi gerçek sonuçlarınla değiştir.</p>"),
            ("ek","CV maile nasıl eklenir?", _ul(["CV'yi <b>PDF</b> olarak ekle; Word dosyası karşı tarafta kayabilir. İlan Word istiyorsa ilana uy.","Dosya adı düzgün olsun: <b>Ad-Soyad-CV.pdf</b>. “cv son son2.pdf” gibi adlar özensiz görünür.","Ön yazı istenmişse ayrı bir PDF olarak ekle ya da metni mailin gövdesine yaz; ikisini birden yapma.","Dosya boyutunu 2 MB'ın altında tut; fotoğraflı, tasarımı ağır CV'ler bazı sistemlere takılır.","Göndermeden önce maili kendine yolla; ek açılıyor mu, telefonunda nasıl görünüyor bak."]) + '<p>CV\'nin yazılımlar tarafından okunup okunmadığını göndermeden önce <a href="cv-analiz.html">ücretsiz CV analizi</a> ile kontrol edebilirsin. Ön yazı metni için <a href="on-yazi-ornegi.html">ön yazı örnekleri</a> sayfasına bak.</p>'),
            ("hatalar","Sık yapılan hatalar", _ul(["Konu satırını boş bırakmak ya da yalnızca “CV” yazmak.","Gövdeye hiçbir şey yazmadan yalnızca dosya eklemek.","Aynı maili onlarca şirkete toplu göndermek; alıcı listesi görünürse başvuru ciddiye alınmaz.","Şirket ya da pozisyon adını önceki başvurudan kopyalayıp değiştirmeyi unutmak.","Ciddi olmayan bir e-posta adresi kullanmak; ad ve soyadından oluşan sade bir adres aç.","Mesai dışında, gece yarısı göndermek; hafta içi sabah saatleri daha çok okunur."])),
            ("takip","Cevap gelmezse takip maili", "<p>Başvurudan sonra 7–10 gün bekle. Hâlâ dönüş yoksa aynı mail zincirine kısa bir takip yaz; ikinci takipten sonra bırak.</p>" + _ex("Takip maili örneği","Merhaba,<br><br>10 Kasım'da Satış Uzmanı pozisyonu için başvurmuştum. Sürecin durumu hakkında bilgi alabilir miyim? Ek bilgi ya da belge gerekirse hemen iletebilirim.<br><br>Saygılarımla,<br>Ad Soyad"))]
    faq = [("İş başvuru maili kaç satır olmalı?","5–8 satır yeterli. Kim olduğunu, hangi pozisyona başvurduğunu ve CV'nin ekte olduğunu söylemesi yeter; ayrıntı CV'de."),
           ("Mailin gövdesine mi yazmalıyım, ön yazıyı mı eklemeliyim?","İlan ön yazı istiyorsa ekle ve gövdeye iki üç satırlık kısa bir not yaz. İstemiyorsa gövdedeki kısa metin ön yazı görevini görür."),
           ("CV PDF mi Word mü gönderilir?","İlan aksini söylemiyorsa PDF. Düzen her cihazda aynı kalır. İçindeki metnin seçilebilir olduğundan emin ol; taranmış resim PDF'leri yazılımlar okuyamaz."),
           ("Başvuru mailine ne zaman cevap gelir?","Şirkete göre değişir; çoğu ilan kapanış tarihinden sonra değerlendirilir. 7–10 gün sonra tek bir takip maili atmak uygundur."),
           ("WhatsApp'tan CV gönderilir mi?","İlan özellikle WhatsApp numarası veriyorsa evet. Kısa bir tanıtım mesajı yaz, CV'yi PDF olarak gönder; resim olarak gönderme.")]
    return cvg_page("is-basvuru-maili-ornegi.html","İş başvuru maili","İş başvuru maili|örnekleri",
        "İş başvurusu maili nasıl yazılır? Konu satırı, 5 parçalı yapı ve ilana, staja, genel başvuruya uygun kopyalanabilir 6 örnek. CV maile nasıl eklenir, cevap gelmezse ne yapılır?","6 dakika",
        "İş Başvuru Maili Örneği: 6 Hazır CV Gönderme Maili",
        "İş başvuru maili nasıl yazılır? Konu satırı, hazır başvuru maili örnekleri (ilan, staj, yeni mezun, İngilizce), CV'yi maile ekleme ve takip maili.",
        secs, faq, ["on-yazi-ornegi.html","cv-hazirlama.html","cv-nasil-hazirlanir.html","mulakatta-kendini-tanitma.html"], upd="17 Kasım 2026")

def page_cv_linkedin():
    secs = [("neden","LinkedIn profili neden CV kadar önemli?", "<p>İşe alımcılar adayı çoğu zaman önce LinkedIn'de arar; başvurduğun ilanda CV'ni açan kişi ikinci iş olarak profiline bakar. Profil ile CV birbirini tutmuyorsa ya da profil boşsa güven azalır. Dolu ve tutarlı bir profil ise sen başvurmadan da sana iş teklifi getirebilir.</p>"),
            ("foto","Profil fotoğrafı ve kapak görseli", _ul(["Yüzün net görünsün; omuzdan yukarı, sade arka plan, gün ışığı.","Selfie, tatil fotoğrafı ya da kesilmiş grup fotoğrafı kullanma.","Kapak görseline mesleğini anlatan sade bir görsel ya da tek satırlık bir cümle koy; boş gri alan bırakma."])),
            ("baslik","Başlık (headline) nasıl yazılır?", "<p>Başlık, adının hemen altında görünen ve aramalarda çıkan satırdır. Yalnızca “İş arıyorum” ya da yalnızca şirket adı yazmak yerine <b>unvan + uzmanlık + değer</b> yaz.</p>" + _exs([("Satış","B2B Satış Uzmanı · Kurumsal Müşteri Yönetimi · Yeni Müşteri Kazanımı"),("Muhasebe","Muhasebe Uzmanı · Ay Sonu Kapanış · Vergi Beyannameleri · ERP"),("Yeni mezun","İşletme Mezunu · Pazarlama ve Sosyal Medya · Başlangıç Pozisyonu Arıyorum"),("Yazılım","Frontend Geliştirici · React · TypeScript · Erişilebilir Arayüzler")]) + "<p>İşe alımcılar unvanla arama yapar; hedeflediğin pozisyonun adı başlıkta geçmeli.</p>"),
            ("hakkinda","Hakkında bölümüne ne yazılır?", "<p>Hakkında bölümü 3–5 kısa paragraf olabilir; CV'deki özetten biraz daha uzun ve kişisel yazılır. Sırası: ne iş yaptığın, somut bir iki sonucun, hangi konularda güçlü olduğun ve ne aradığın.</p>" + _ex("Hakkında örneği","7 yıldır B2B satışta çalışıyorum. Kurumsal müşterilerle uzun soluklu ilişki kurmayı ve karmaşık teklifleri sadeleştirmeyi seviyorum.<br><br>Son görevimde 40 kurumsal müşteriden oluşan portföyü yönettim ve yıllık satışı yüzde 18 artırdım. Teklif süresini kısaltan CRM düzenini kurdum, yeni katılan dört temsilcinin eğitimini verdim.<br><br>Güçlü olduğum konular: yeni müşteri kazanımı, müzakere, satış raporlama.<br><br>Bölge satış yöneticiliği sorumluluğu alabileceğim fırsatlara açığım. Bana buradan ya da e-postayla ulaşabilirsiniz.") + '<p>Daha kısa özet örnekleri için <a href="cv-hakkimda-yazisi.html">CV hakkımda yazısı örnekleri</a> sayfasına bak.</p>'),
            ("deneyim","Deneyim bölümünü görev listesi gibi yazma", _ul(["Her pozisyonun altına 3–4 madde yaz; her madde bir fiille başlasın ve mümkünse rakam içersin.","CV'ndeki tarihler, unvanlar ve şirket adlarıyla birebir aynı olsun.","Terfi ettiysen aynı şirketin altında ayrı pozisyonlar olarak göster.","Projelerini, sertifikalarını ve gönüllü çalışmalarını ilgili bölümlere ekle; yeni mezunlar için bunlar deneyim yerine geçer."])),
            ("yetenek","Yetenekler ve anahtar kelimeler", "<p>LinkedIn araması yetenekler ve başlıktaki kelimelerle çalışır. Hedeflediğin ilanlarda en sık geçen 10–15 beceriyi yetenekler bölümüne ekle; en önemli üçünü üste sabitle. İlan “Excel” diyorsa profilde de “Excel” yazsın.</p>"),
            ("ayarlar","Küçük ama etkili ayarlar", _ul(["<b>Profil adresi:</b> linkedin.com/in/adsoyad biçiminde sadeleştir ve CV'ne ekle.","<b>İşe alımcılara açık ol:</b> “Yeni iş fırsatlarına açığım” ayarını yalnızca işe alımcıların göreceği biçimde açabilirsin; mevcut işverenin görmesini istemiyorsan yeşil çerçeveyi kullanma.","<b>Konum ve sektör:</b> doğru şehir ve sektör seçilmezse yerel aramalarda çıkmazsın.","<b>Dil:</b> yurt dışı ya da uluslararası şirket hedefliyorsan ikinci dilde profil ekle.","<b>Tavsiyeler:</b> birlikte çalıştığın iki üç kişiden kısa tavsiye yazısı iste."])),
            ("kontrol","10 maddelik profil kontrol listesi", _ol(["Net bir profil fotoğrafı var.","Başlıkta hedef unvanım geçiyor.","Hakkında bölümü dolu ve rakam içeriyor.","Her deneyimin altında en az üç madde var.","Tarihler ve unvanlar CV ile aynı.","En az 10 yetenek ekli.","Eğitim ve sertifikalar güncel.","Profil adresim sade.","İletişim bilgilerim (e-posta) görünür.","Son üç ayda en az bir paylaşım ya da yorum yaptım."]))]
    faq = [("LinkedIn profili CV yerine geçer mi?","Geçmez; çoğu başvuru yine CV ister. İkisi birbirini tamamlar: CV ilana göre uyarlanır, LinkedIn genel vitrinindir."),
           ("LinkedIn başlığına “iş arıyorum” yazmalı mıyım?","Yalnızca bunu yazma. Önce unvanını ve uzmanlığını yaz; iş aradığını sona ekleyebilir ya da “fırsatlara açığım” ayarını kullanabilirsin."),
           ("Çalışırken iş aradığım şirketim tarafından görülür mü?","“Yalnızca işe alımcılar” seçeneğini işaretlersen ayar herkese açık görünmez. LinkedIn kendi şirketindeki işe alımcılardan gizlemeye çalışır ama tam garanti vermez."),
           ("LinkedIn Premium almak gerekir mi?","İş bulmak için şart değil. Dolu bir profil, doğru anahtar kelimeler ve düzenli başvuru ücretsiz hesapla da sonuç verir."),
           ("Profilimi sizin hazırlamanız mümkün mü?","CV Oluşturma + Başvuru Kiti paketinde CV ile birlikte profil metinleri de hazırlanır. Önce ücretsiz CV analiziyle mevcut durumunu görebilirsin.")]
    return cvg_page("linkedin-profili.html","LinkedIn profili","LinkedIn profili|nasıl hazırlanır?",
        "İşe alımcıların seni bulması için LinkedIn profilini adım adım düzenle: fotoğraf, başlık, hakkında yazısı, deneyim, yetenekler ve 10 maddelik kontrol listesi.","7 dakika",
        "LinkedIn Profili Nasıl Hazırlanır? Başlık ve Hakkında Örneği",
        "LinkedIn profili nasıl düzenlenir? Başlık ve hakkında yazısı örnekleri, deneyim bölümü, yetenekler, işe alımcılara açık olma ayarı ve kontrol listesi.",
        secs, faq, ["cv-hazirlama.html","cv-hakkimda-yazisi.html","cv-nasil-hazirlanir.html","is-basvuru-maili-ornegi.html"], upd="17 Kasım 2026")

def page_cv_how():
    secs = [("once","Başlamadan önce: 15 dakikalık hazırlık", _ul(["Başvurmak istediğin 3–5 ilanı aç; tekrar eden unvan ve becerileri not al.","Çalıştığın yerleri, tarihleri ve her işte elde ettiğin somut sonuçları listele.","Diploma, sertifika ve dil sınavı bilgilerini bir araya getir.","Ad ve soyadından oluşan sade bir e-posta adresin olsun."])),
            ("bolumler","CV'de hangi bölümler olur?", _ol(["<b>İletişim bilgileri:</b> ad soyad, telefon, e-posta, şehir, LinkedIn adresi.","<b>Profil özeti (hakkımda):</b> 2–4 cümle.","<b>İş deneyimi:</b> en yeniden eskiye.","<b>Eğitim:</b> okul, bölüm, yıllar.","<b>Yetenekler:</b> programlar, diller, teknik beceriler.","<b>Sertifika, proje, gönüllülük:</b> varsa."]) + '<p>Yeni mezunsan eğitimi deneyimin üstüne al; ayrıntılar <a href="yeni-mezun-cv.html">yeni mezun CV örneği</a> sayfasında.</p>'),
            ("iletisim","1. İletişim bilgileri", "<p>Ad soyad en üstte ve büyük yazılır. Telefon, e-posta ve yaşadığın şehir yeterlidir; açık adres, kimlik numarası, doğum yeri, medeni durum ve askerlik dışındaki kişisel bilgiler gereksizdir. Askerlik durumu Türkiye'de erkek adaylar için hâlâ sorulduğundan tek kelimeyle yazılabilir.</p>"),
            ("ozet","2. Profil özeti", '<p>Kim olduğunu, en güçlü sonucunu ve ne aradığını üç cümlede söyle. Hazır metinler için <a href="cv-hakkimda-yazisi.html">CV hakkımda yazısı örnekleri</a> sayfasındaki formülü kullan.</p>' + _ex("Örnek özet","Genel muhasebe ve vergi süreçlerinde 6 yıllık deneyimim var. Ay sonu kapanış süresini 8 iş gününden 5 iş gününe indirdim. Kurumsal bir finans ekibinde kıdemli uzman olarak çalışmayı hedefliyorum.")),
            ("deneyim","3. İş deneyimi nasıl yazılır?", "<p>Her pozisyon için unvan, şirket, şehir ve tarih aralığını yaz; altına 3–5 madde ekle. Görevi değil sonucu yaz.</p>" + gtable(["Zayıf","Güçlü"],[["Müşterilerle ilgilendim.","Günde ortalama 70 müşteri görüşmesi yürüttüm, memnuniyet puanımı yüzde 92'nin üzerinde tuttum."],["Satış yaptım.","40 kurumsal müşterilik portföyde yıllık satışı yüzde 18 artırdım."],["Raporlama görevlerinden sorumluydum.","Haftalık satış raporunu otomatikleştirip hazırlama süresini 3 saatten 30 dakikaya indirdim."]]) + "<p>Formül: <b>fiil + ne yaptın + sonuç (rakam)</b>. Rakamın yoksa ölçek ver: kaç kişi, kaç şube, ne sıklıkla.</p>"),
            ("egitim","4. Eğitim, yetenekler ve diller", _ul(["Eğitimde en yüksek derece yeter; üniversite mezunuysan liseyi yazmana gerek yok.","Yetenekleri “iyi iletişim” gibi sıfatlarla değil, ölçülebilir becerilerle doldur: Excel, SAP, Photoshop, B sınıfı ehliyet.","Dil seviyesini açık yaz: “İngilizce – B2” ya da sınav puanı. “Orta” herkes için farklı anlam taşır."])),
            ("bicim","5. Biçim: kaç sayfa, hangi yazı tipi?", _ul(["10 yıldan az deneyim için <b>tek sayfa</b>, daha fazlası için en çok iki sayfa.","Tek sütun, sade yazı tipi (Arial, Calibri), 10–12 punto.","Başlıkları bilinen adlarla yaz: “İş Deneyimi”, “Eğitim”, “Yetenekler”.","Tablo, metin kutusu, ikon ve yetenek çubukları yazılımların okumasını bozar.","<b>PDF</b> olarak kaydet; dosya adı Ad-Soyad-CV.pdf olsun."]) + '<p>Başvuru sistemlerinin CV\'yi nasıl okuduğunu <a href="ats-uyumlu-cv.html">ATS uyumlu CV</a> rehberinde anlattık.</p>'),
            ("kontrol","6. Göndermeden önce kontrol et", _ol(["Yazım hatası var mı? Sesli oku ya da birine okut.","Telefon ve e-posta doğru mu?","Tarihlerde boşluk ya da çakışma var mı?","İlandaki unvan ve iki üç anahtar beceri CV'de geçiyor mu?","PDF'te metin seçilebiliyor mu?"]) + '<p>Son adım olarak dosyanı <a href="cv-analiz.html">ücretsiz CV analizi</a> aracına yükle; 100 üzerinden puanını ve eksik bölümleri hemen görürsün.</p>'),
            ("hatalar","En sık yapılan 7 hata", _ul(["Her ilana aynı CV'yi göndermek.","Görev listesi yazıp sonuç yazmamak.","İki sayfayı aşan, paragraf paragraf anlatım.","Kanıtsız sıfatlar: dinamik, yenilikçi, takım oyuncusu.","Süslü şablon yüzünden yazılımın okuyamadığı CV.","Eski ya da ciddi olmayan e-posta adresi.","Güncel olmayan telefon numarası."]))]
    faq = [("CV kaç sayfa olmalı?","10 yıldan az deneyim için tek sayfa yeterli. Uzun kariyerlerde iki sayfa olabilir; üçüncü sayfa okunmaz."),
           ("CV'ye fotoğraf konur mu?","Zorunlu değil. Türkiye'de yaygın; koyacaksan sade ve güncel olsun. Yurt dışı başvurularında genellikle konmaz."),
           ("CV Word'de mi hazırlanır?","Word ya da Google Dokümanlar yeterli. Tek sütunlu sade bir düzen kur, PDF olarak kaydet. Tasarım programlarıyla yapılan süslü CV'ler başvuru sistemlerinde sorun çıkarabilir."),
           ("CV ile özgeçmiş aynı şey mi?","Günlük kullanımda evet. İkisi de eğitim ve iş deneyimini özetleyen belgeyi anlatır."),
           ("CV'mi hazırlatmak ne kadar tutar?","Laurus Kariyer'de CV Oluşturma 250 ₺, CV Oluşturma + Başvuru Kiti 650 ₺. Ayrıntılar CV hazırlama fiyatları sayfasında.")]
    return cvg_page("cv-nasil-hazirlanir.html","CV nasıl hazırlanır","CV nasıl hazırlanır?|Adım adım.",
        "Sıfırdan CV hazırlama rehberi: hangi bölümler olur, iş deneyimi nasıl yazılır, kaç sayfa olmalı, hangi biçimde gönderilir? Örnek cümleler ve kontrol listesiyle.","8 dakika",
        "CV Nasıl Hazırlanır? Adım Adım Özgeçmiş Yazma Rehberi",
        "CV nasıl hazırlanır? Bölümler, iş deneyimi yazma formülü, zayıf ve güçlü cümle örnekleri, sayfa sayısı, PDF biçimi ve göndermeden önce kontrol listesi.",
        secs, faq, ["cv-ornekleri.html","cv-hakkimda-yazisi.html","ats-uyumlu-cv.html","cv-hazirlama.html"], upd="17 Kasım 2026")

_NEW2 = {"is-basvuru-maili-ornegi.html":(page_cv_mail,"İş başvuru maili","İş Başvuru Maili"),
         "linkedin-profili.html":(page_cv_linkedin,"LinkedIn profili","LinkedIn Profili"),
         "cv-nasil-hazirlanir.html":(page_cv_how,"CV nasıl hazırlanır","CV Nasıl Hazırlanır")}
for _s,(_f,_n,_pt) in _NEW2.items():
    PAGES[_s] = (_f, "cv"); CV_NAMES[_s] = _n
    PAGE_META[_s] = dict(crumb=[("CV hazırlama","/cv-hazirlama"),(_n,"/"+_s.replace(".html",""))], article=True)
    PT_NAMES[_s.replace(".html","")] = _pt

# ---------- v30: real CV analyzer (runs in the browser) ----------
def cv_tool():
    return f'''<div id="cvscan" class="cva" data-v="1">
<div class="cva-in">
<label class="cva-drop" for="cva-file"><input id="cva-file" type="file" accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document">
<span class="cva-ico" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M28 6H14a4 4 0 0 0-4 4v28a4 4 0 0 0 4 4h20a4 4 0 0 0 4-4V16z"/><path d="M28 6v10h10M24 34V22M19 27l5-5 5 5"/></svg></span>
<b>CV'ni buraya bırak ya da seç</b><small>PDF veya Word (.docx) · en fazla 12 MB</small>
<span class="btn btn-gold" aria-hidden="true">Dosya seç</span></label>
<div class="cva-side">
<label for="cva-job"><b>Başvurduğun ilan</b> <small>isteğe bağlı</small></label>
<textarea id="cva-job" rows="6" placeholder="İlan metnini buraya yapıştırırsan, ilandaki anahtar kelimelerin CV'nde geçip geçmediğine de bakarız."></textarea>
<ul class="cva-safe"><li>Dosyan tarayıcında incelenir, hiçbir sunucuya gönderilmez.</li><li>Kayıt, e-posta ya da kart bilgisi istenmez.</li><li>Sonuç birkaç saniyede çıkar.</li></ul>
</div></div>
<p class="cva-err" role="alert" hidden></p>
<div class="cva-stage" hidden aria-live="polite"><div class="cva-doc"><canvas class="cva-page" width="520" height="735"></canvas><i class="cva-beam"></i></div>
<div class="cva-st"><b>CV'n taranıyor</b><span class="cva-fn"></span><ol><li>Metin katmanı okunuyor</li><li>Bölümler ve başlıklar aranıyor</li><li>İletişim bilgileri kontrol ediliyor</li><li>İçerik ve rakamlar değerlendiriliyor</li></ol></div></div>
<div class="cva-out" hidden></div>
</div>'''

CVA_FAQ = [("CV analizi ücretli mi?","Hayır. Analiz ücretsizdir; kayıt, e-posta ya da kart bilgisi istenmez."),
           ("CV'm bir yere yükleniyor mu?","Hayır. Dosya yalnızca kendi tarayıcında açılıp incelenir. Sunucularımıza gönderilmez, saklanmaz. Sayfayı kapattığında hiçbir iz kalmaz."),
           ("Puan neye göre hesaplanıyor?","Beş başlığa bakılır: yazılım okunabilirliği (30 puan), bölümler ve başlıklar (20), iletişim bilgileri (15), içerik gücü (25), uzunluk ve dosya (10). Her başlığın altında neyin eksik olduğunu ve nasıl düzelteceğini görürsün."),
           ("Bu, şirketlerin kullandığı ATS ile aynı sonucu verir mi?","Birebir aynı değil. Her başvuru sistemi farklı çalışır. Bu araç, sistemlerin ortak olarak zorlandığı noktaları (resim olarak kaydedilmiş CV, sütunlar, tablolar, eksik başlıklar) ve işe alımcının aradığı içeriği kontrol eden bir ön kontroldür."),
           ("Hangi dosya türleri destekleniyor?","PDF ve Word (.docx). Eski .doc dosyasını Word'de açıp .docx ya da PDF olarak yeniden kaydedebilirsin."),
           ("Puanım düşük çıktı, ne yapmalıyım?","Önce kırmızı maddeleri düzelt; çoğu on dakikalık iştir. Uğraşmak istemiyorsan raporu WhatsApp'tan bize gönder, CV'ni biz düzeltelim.")]

def page_cv_scan():
    how = [("Yazılım okunabilirliği","30","Dosyandan metin çıkıyor mu, sütun, tablo ya da metin kutusu var mı, yazı tipleri okunuyor mu?"),
           ("Bölümler ve başlıklar","20","Profil, deneyim, eğitim ve yetenek bölümleri standart başlıklarla ayrılmış mı?"),
           ("İletişim bilgileri","15","E-posta, telefon ve LinkedIn düz metin olarak okunuyor mu, gereksiz kişisel bilgi var mı?"),
           ("İçerik gücü","25","Başarılar rakamla yazılmış mı, maddeler eylem fiiliyle başlıyor mu, tarihler tam mı?"),
           ("Uzunluk ve dosya","10","Kelime sayısı, sayfa sayısı ve dosya boyutu başvuru formlarına uygun mu?")]
    hw = "".join(f'<article class="cvah" data-rv style="--d:{i*70}ms"><b class="n">{p}<i>puan</i></b><h3>{t}</h3><p>{d}</p></article>' for i,(t,p,d) in enumerate(how))
    body = f'''
{cine_hero('<a href="cv-hazirlama.html">CV hazırlama</a> / CV analizi', "Ücretsiz CV analizi", "CV'ni yükle,|puanını gör.", "CV'ni yükle; başvuru yazılımlarının onu okuyup okuyamadığını, hangi bölümün eksik olduğunu ve nasıl düzelteceğini birkaç saniyede gör. Dosyan tarayıcından çıkmaz.", ["planlama"], "<a class=\"btn btn-gold\" href=\"#analiz\">CV'mi tara</a><a class=\"btn btn-line\" href=\"#nasil\">Nasıl puanlanıyor?</a>", "sm cvgh")}
<section class="light ksec cva-sec" id="analiz" aria-labelledby="h-cva"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">CV analiz aracı</span><h2 id="h-cva">CV'n 100 üzerinden kaç?</h2></div><p>Dosyanı seç, raporun hemen altında açılsın. İlan metnini de eklersen anahtar kelime uyumunu ayrıca gösteririz.</p></div>
{cv_tool()}
</div></section>
<section class="ksec" id="nasil" aria-labelledby="h-cvah"><div class="wrap">
<div class="khead" data-rv><div><span class="eyebrow">Puanlama</span><h2 id="h-cvah">Nasıl puanlanıyor?</h2></div><p>Beş başlık, toplam 100 puan. Her başlığın altında neyin eksik olduğunu ve nasıl düzelteceğini yazıyoruz.</p></div>
<div class="cvahs">{hw}</div>
<p class="cva-disc" data-rv>Bu araç otomatik bir ön kontroldür; belirli bir şirketin başvuru sistemini birebir taklit etmez. Sistemlerin ortak olarak zorlandığı noktaları ve işe alımcının aradığı içeriği kontrol eder.</p>
</div></section>
<section class="light ksec" aria-labelledby="h-cvaf"><div class="wrap"><div class="khead" data-rv><div><span class="eyebrow">Merak edilenler</span><h2 id="h-cvaf">Sık sorulan sorular</h2></div></div>{faq_list(CVA_FAQ)}</div></section>
{cv_cta()}
'''
    return ("Ücretsiz CV Analizi: CV Puanını ve ATS Uyumunu Gör | Laurus",
            "CV'ni yükle, 100 üzerinden puanını gör: ATS okunabilirliği, eksik bölümler, içerik gücü ve ilan uyumu. Ücretsiz, kayıt yok, dosyan tarayıcından çıkmaz.", body)

PAGES["cv-analiz.html"] = (page_cv_scan, "cv")
CV_NAMES["cv-analiz.html"] = "CV analizi"
PAGE_META["cv-analiz.html"] = dict(crumb=[("CV hazırlama","/cv-hazirlama"),("CV analizi","/cv-analiz")])
PT_NAMES["cv-analiz"] = "CV Analizi"
