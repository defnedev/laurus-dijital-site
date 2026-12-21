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
    durum = _tbl(["Durum", "Ne yazılır / ne denir?"], [
        ("İlan maaş beklentisi istemiyor", "CV'ye ve maile rakam yazma. Konu mülakatta açılır."),
        ("İlan “ücret beklentinizi belirtiniz” diyor", "Rakamı CV'ye değil, ön yazıya ya da mailin son paragrafına yaz: aralık ver, net mi brüt mü olduğunu belirt."),
        ("Form serbest metin kabul ediyor", "“Net 55.000–65.000 TL, yan haklara göre görüşülebilir” gibi aralık + kısa not."),
        ("Form yalnız tek rakam kabul ediyor", "Araştırdığın aralığın orta-üst noktası. Açıklama kutusu varsa net/brüt notunu ekle."),
        ("İlan maaş aralığı vermiş", "Aralığın içinde, deneyimine göre orta ya da üst kısmı söyle; aralığın altına inme."),
        ("İK telefonda ilk görüşmede soruyor", "Önce pozisyonun bandını sor; ısrar ederse araştırmana dayalı aralığı söyle."),
        ("Teklif aşaması", "Artık tek rakam konuşulur; toplam paketi (prim, yan haklar, çalışma düzeni) birlikte değerlendir."),
    ])
    netbrut = _tbl(["Kavram", "Ne demek?", "Dikkat"], [
        ("Brüt maaş", "Şirketin bordroda gösterdiği, kesintiler düşülmeden önceki tutar.", "Kurumsal şirketler bütçeyi çoğu zaman brüt düşünür."),
        ("Net maaş", "SGK primi, işsizlik sigortası, gelir vergisi ve damga vergisi düşüldükten sonra hesabına yatan tutar.", "Adaylar genelde net konuşur; hangisini söylediğini mutlaka belirt."),
        ("Yıl içi değişim", "Gelir vergisi dilimli olduğu için kümülatif matrah arttıkça ilerleyen aylarda net maaş düşebilir.", "Teklifte “net tutar yıl boyunca sabit mi?” diye sor."),
        ("Toplam paket", "Maaş + prim + yemek, yol, sağlık sigortası gibi yan haklar.", "Düşük maaş, güçlü yan haklarla daha yüksek bir toplam edebilir."),
    ])
    seviye = _tbl(["Seviye", "Örnek cevap yapısı"], [
        ("Yeni mezun", "“Önceliğim öğrenebileceğim bir ekip; piyasa araştırmama göre net X–Y aralığı benim için uygun.”"),
        ("2–5 yıl deneyim", "“Benzer pozisyonlardaki ilanlara ve deneyimime göre net X–Y aralığını düşünüyorum; yan haklara göre esneyebilirim.”"),
        ("Uzman / kıdemli", "“Sorumluluk kapsamı ve yönettiğim işler düşünüldüğünde beklentim brüt X civarında; toplam paketi birlikte değerlendirmeye açığım.”"),
        ("Yönetici", "“Ekip büyüklüğü ve hedeflere bağlı olarak beklentim brüt X–Y aralığında; prim yapısını da konuşmak isterim.”"),
    ])
    cumleler = [
        ("Erken aşamada erteleme", "Pozisyonun sorumluluklarını ve yan hakları biraz daha dinledikten sonra daha sağlıklı bir rakam söyleyebilirim. Bu konuya görüşmenin sonunda dönebilir miyiz?"),
        ("Bandı sorma", "Bu pozisyon için belirlediğiniz bir ücret aralığı varsa öğrenebilir miyim? Böylece beklentimin ona uyup uymadığını açıkça konuşabiliriz."),
        ("Aralık verme", "Araştırmam ve deneyimim doğrultusunda net X ile Y arasını düşünüyorum. Yan haklar ve çalışma düzeni netleştiğinde birlikte değerlendirmekten memnuniyet duyarım."),
        ("Mevcut maaş sorulunca", "Şu anki toplam paketim yan haklarla birlikte X civarında. Bu pozisyonun sorumlulukları daha geniş olduğu için beklentim Y aralığında."),
        ("Teklif beklentinin altında gelince", "Teklif için teşekkür ederim, pozisyon beni gerçekten heyecanlandırıyor. Beklentim Y idi; aradaki farkı maaşta ya da prim ve yan haklarda kapatabileceğimiz bir yol var mı?"),
    ]
    secs = [
        ("kisa", "Maaş beklentisi ne yazılmalı?",
         _qa("İlan istemiyorsa CV'ye maaş beklentisi yazılmaz. İlan ya da form soruyorsa piyasa araştırmasına dayalı bir aralık yaz ve net mi brüt mü olduğunu belirt. Form tek rakam istiyorsa aralığın orta-üst noktasını gir. Mülakatta önce pozisyonun ücret bandını sor, sonra aralığını gerekçesiyle söyle.")
         + "<p>Maaş beklentisi sorusu tuzak değildir; işveren bütçesiyle uyumlu olup olmadığını ve piyasayı bilip bilmediğini anlamak ister. Hazırlıksız söylenen tek bir rakam ise ya eleme sebebi olur ya da yıllarca seni takip eden bir pazarlık payını daraltır. Bu rehberde hangi durumda ne yazacağını, rakamı nasıl bulacağını ve mülakatta kullanabileceğin hazır cümleleri bulacaksın.</p>"),
        ("durum", "Hangi durumda ne yazılır?", durum
         + "<p>Tablodaki rakamlar yalnızca biçimi göstermek içindir; kendi araştırmanla değiştir.</p>"),
        ("arastir", "Doğru rakamı nasıl bulursun?",
         _ol(["<b>Alt sınırını hesapla:</b> kira, faturalar, ulaşım, borç ödemeleri ve birikim hedefini topla. Bu tutar, kabul edebileceğin en düşük net maaştır; aralığın alt ucu bunun biraz üstünde olmalı.",
              "<b>Piyasayı tara:</b> aynı unvan için maaş aralığı yazan ilanları, maaş karşılaştırma sitelerini ve sektör raporlarını not al. Şehir, deneyim yılı ve şirket büyüklüğüne göre süz; İstanbul'daki büyük bir şirketle küçük bir işletme aynı bütçeyle çalışmaz.",
              "<b>İnsanlara sor:</b> aynı işi yapan tanıdıklarına tek rakam değil aralık sor; çoğu kişi aralık söylemekte daha rahattır.",
              "<b>Kendini konumla:</b> ilandaki şartların hepsini karşılıyorsan ve fazladan bir becerin (yabancı dil, sertifika, ekip yönetimi) varsa aralığın üst yarısını hedefle.",
              "<b>Aralığı kur:</b> alt ucu gerçekten kabul edebileceğin rakam olsun; üst ucu alt ucun yüzde 15–20 kadar üzerinde tut. Çok geniş bir aralık, ne istediğini bilmiyormuşsun gibi görünür."])),
        ("cvde", "CV'de ücret beklentisi yazılır mı?",
         "<p>İlan özellikle istemiyorsa yazılmaz. CV yeteneklerini anlatır; rakam erken yazılırsa ya eleme sebebi olur ya da pazarlık payını daraltır. İlan “ücret beklentinizi belirtin” diyorsa rakamı CV'ye değil, ön yazıya ya da başvuru formundaki ilgili alana yaz. Ön yazıda nasıl ifade edeceğini görmek için <a href=\"on-yazi-ornegi.html\">ön yazı örneklerine</a> bak; e-postayla başvuruyorsan rakamı mailin son paragrafına ekleyebilirsin, mail kalıpları <a href=\"is-basvuru-maili-ornegi.html\">iş başvuru maili örneklerinde</a>.</p>"),
        ("kutu", "Form yalnız rakam kabul ediyorsa ne yazılır?",
         "<p>Bazı başvuru sistemleri maaş kutusuna yalnızca sayı kabul eder. Bu durumda araştırdığın aralığın orta-üst noktasını yaz; gerçekte kabul etmeyeceğin bir rakamı “başvuru geçsin” diye girme, ilerleyen görüşmelerde sana geri döner. Kutuyu “0” ya da “1” diye doldurmak da bazı sistemlerde başvurunu otomatik filtreye takar.</p><p>Formda açıklama alanı varsa “net, yan haklar hariç, görüşülebilir” gibi kısa bir not ekle. Açıklama alanı yoksa net mi brüt mü sorusunu ilk görüşmede netleştir.</p>"),
        ("net-brut", "Net mi brüt mü yazılır?", netbrut),
        ("seviye", "Deneyim seviyene göre nasıl cevap verilir?", seviye),
        ("mulakat", "Mülakatta maaş sorulunca ne denir? 5 hazır cümle",
         "<p>Maaş sorusu genelde görüşmenin sonunda gelir; ama bazı şirketler ilk telefon görüşmesinde sorar. Aşağıdaki cümleleri kendi rakamlarınla doldur ve sesli olarak birkaç kez prova et. Görüşmenin başındaki <a href=\"mulakatta-kendini-tanitma.html\">kendini tanıtma cevabın</a> ne kadar netse, maaş konuşmasında elin o kadar güçlü olur.</p>" + _cps(cumleler)),
        ("yan-haklar", "Yan haklar maaş beklentisini nasıl etkiler?",
         _ul(["Yemek, yol ve özel sağlık sigortası", "Prim ve ikramiye düzeni (kaç maaş, hangi şarta bağlı)", "Uzaktan ya da hibrit çalışma; ulaşıma harcamadığın süre ve para", "Yıllık izin, eğitim bütçesi ve sertifika desteği"])
         + "<p>Teklifleri karşılaştırırken yalnızca maaşa değil toplam pakete bak. Haftada üç gün evden çalışmak, aylık ulaşım masrafını ve yolda geçen saatleri düşürür; bu da daha düşük görünen bir teklifi daha avantajlı hale getirebilir.</p>"),
        ("hatalar", "Hangi hatalar pazarlık payını daraltır?",
         _ul(["Net mi brüt mü olduğunu söylemeden rakam vermek.", "Kabul etmeyeceğin kadar düşük bir rakam yazıp sonra yükseltmeye çalışmak.", "Mevcut maaşını olduğundan yüksek söylemek; İK piyasayı iyi bilir ve güven sarsılır.", "Görüşmenin ilk dakikasında konuyu kendin açmak.", "Teklifi aynı gün, toplam paketi görmeden kabul etmek."])
         + "<p>Rakamını gerekçesiyle birlikte hazırlamak istersen <a href=\"cv-hazirlama.html\">CV ve başvuru kitini birlikte hazırlıyoruz</a>; Başvuru Kiti'nde maaş rakamı ve gerekçesi de yer alıyor, ayrıntılar <a href=\"cv-hazirlama-fiyatlari.html\">CV hazırlama fiyatları</a> sayfasında. Başvurmadan önce CV'nin okunup okunmadığını <a href=\"cv-analiz.html\">ücretsiz CV analiziyle</a> kontrol edebilirsin.</p>"),
    ]
    faq = [("Maaş beklentisi net mi brüt mü yazılır?", "Hangisini yazdığını açıkça belirt. Türkiye'de adaylar genelde net konuşur; şirket brüt düşünebilir, karışıklık pazarlıkta sorun çıkarır."),
           ("CV'de ücret beklentisi yazılır mı?", "İlan özellikle istemiyorsa hayır. İstiyorsa rakamı ön yazıya ya da başvuru formundaki alana, net mi brüt mü olduğunu belirterek yaz."),
           ("Maaş beklentisi tek rakam mı, aralık mı olmalı?", "Mümkünse aralık. Alt ucu gerçekten kabul edebileceğin rakam olsun. Form tek rakam istiyorsa aralığın orta-üst noktasını gir."),
           ("Maaş beklentisini düşük yazarsam işe alınma şansım artar mı?", "Her zaman değil. Çok düşük rakam deneyimsizlik gibi okunabilir; araştırmaya dayalı makul bir aralık daha güven verir.")]
    return cvg_page("maas-beklentisi.html", "Maaş beklentisi", "Maaş beklentisi|ne yazılmalı?",
        "Maaş beklentisi formda, CV'de ve mülakatta nasıl yazılır? Durum tablosu, net ve brüt farkı, deneyime göre cevaplar ve kopyalanabilir 5 hazır cümle.", "8 dakika",
        "Maaş Beklentisi Ne Yazılmalı? Form, CV ve Mülakat Cevabı",
        "Maaş beklentisi ne yazılır, CV'ye yazılır mı? Durum tablosu, form kutusu, net-brüt farkı ve mülakatta kullanılacak 5 hazır cümle.",
        secs, faq, ["on-yazi-ornegi.html", "mulakatta-kendini-tanitma.html", "is-basvuru-maili-ornegi.html", "cv-hazirlama.html"], upd="12 Aralık 2026")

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
    ogrenci = [
        ("Lise mezunu, ilk iş", "Lise mezunuyum ve ilk tam zamanlı işimi arıyorum. İki yaz boyunca bir kırtasiyede kasa ve raf düzeninden sorumluydum; okul açılışı yoğunluğunda günde 150'yi aşkın müşteriye hizmet verdik. Dakik, düzenli ve müşteriyle rahat iletişim kuran biriyim."),
        ("Üniversite öğrencisi, staj arayan", "Bilgisayar mühendisliği 3. sınıf öğrencisiyim. Bitirme öncesi projemde mobil bir rezervasyon uygulamasının ön yüzünü geliştirdim; kodu herkese açık hesabımda. Yaz döneminde 30 iş günlük zorunlu stajımı bir yazılım ekibinde yapmak istiyorum."),
        ("İşletme yeni mezunu", "İşletme bölümünden bu yıl mezun oldum. Stajımda haftalık satış raporlarını hazırladım, kariyer kulübünde 300 kişilik bir etkinliğin organizasyonunda görev aldım. Pazarlama ya da satış operasyonu alanında başlangıç pozisyonu arıyorum."),
        ("Mühendislik yeni mezunu", "Endüstri mühendisliği yeni mezunuyum. Üretim stajımda ERP üzerinden malzeme ve stok takibine çalıştım, bitirme projemde bir depo yerleşimini yeniden planlayarak toplama süresini yüzde 15 kısaltan bir öneri hazırladım. Üretim planlama alanında çalışmak istiyorum."),
    ]
    meslek = [
        ("Satış temsilcisi", "B2B satışta 7 yıllık deneyimim var. 40 kurumsal müşteriden oluşan portföyde yıllık satışı yüzde 18 artırdım ve teklif süresini 3 günden 1 güne indirdim. Bölge satış sorumluluğu alabileceğim bir rol arıyorum."),
        ("Muhasebe uzmanı", "Genel muhasebe ve vergi süreçlerinde 6 yıllık deneyimim var. Ay sonu kapanış süresini 8 iş gününden 5 iş gününe indirdim, iki bağımsız denetim dönemini sorunsuz tamamladım. Kurumsal bir finans ekibinde kıdemli uzman olarak çalışmayı hedefliyorum."),
        ("Ön muhasebe elemanı", "3 yıldır ön muhasebede çalışıyorum. Fatura, cari hesap takibi ve banka mutabakatlarını günlük olarak yürütüyor, Logo ve Excel'i aktif kullanıyorum. Daha geniş sorumluluk alabileceğim bir muhasebe ekibine katılmak istiyorum."),
        ("Üretim mühendisi", "Otomotiv yan sanayinde 5 yıllık deneyime sahip makine mühendisiyim. Pres hattında kalıp değişim süresini 48 dakikadan 19 dakikaya indiren çalışmayı yürüttüm. Yalın üretim projelerinde sorumluluk alacağım bir rol arıyorum."),
        ("Öğretmen", "8 yıllık deneyime sahip İngilizce öğretmeniyim. Ortaokulda iletişim odaklı ders planları hazırlıyor, kurduğum konuşma kulübüyle öğrenci katılımını bir dönemde iki katına çıkardım. Özel okul ya da kurs kademesinde çalışmak istiyorum."),
        ("Hemşire", "Dahiliye servisinde 4 yıl çalışmış hemşireyim. Vardiya başına ortalama 10 hastanın bakımını, ilaç uygulamalarını ve kayıtlarını yürütüyorum; yeni başlayan hemşirelerin servis uyumuna destek veriyorum. Yoğun bakım alanında kendimi geliştirmek istiyorum."),
        ("Yazılım geliştirici", "4 yıldır web uygulamaları geliştiriyorum; ağırlıklı olarak React ve Node.js ile çalışıyorum. Son projemde sayfa açılış süresini yarıya indiren yeniden yapılandırmayı yürüttüm. Ürün odaklı bir ekipte kıdemli geliştirici olarak çalışmak istiyorum."),
        ("Müşteri temsilcisi", "Çağrı merkezi ve canlı destek kanallarında 4 yıl çalıştım. Günde ortalama 70 görüşme yürütürken memnuniyet puanımı yüzde 92'nin üzerinde tuttum. Ekip liderliğine ya da kalite birimine geçmek istiyorum."),
        ("İnsan kaynakları uzmanı", "6 yıldır işe alım ve çalışan deneyimi alanında çalışıyorum. Yılda ortalama 60 pozisyonun işe alım sürecini yürüttüm, oryantasyon programını yeniden kurarak ilk üç aydaki ayrılmaları azalttım. İK iş ortağı rolüne geçmek istiyorum."),
        ("Otel ön büro", "Dört ve beş yıldızlı otellerde 3 sezon ön büroda çalıştım. Giriş-çıkış işlemlerini, rezervasyon değişikliklerini ve misafir şikâyetlerini İngilizce ve Almanca yürütüyorum. Ön büro şefliği yolunda ilerlemek istiyorum."),
        ("Lojistik ve sevkiyat", "Depo ve sevkiyat operasyonunda 5 yıllık deneyimim var. Günlük 40 araçlık dağıtım planını hazırlıyor, rota değişikliklerini müşteri hizmetleriyle koordine ediyorum. Planlama biriminde sorumluluk almak istiyorum."),
        ("Bakım teknisyeni", "Elektrik-elektronik bakım alanında 7 yıllık deneyime sahip teknisyenim. Üretim hattındaki arızalara ilk müdahaleyi yapıyor, planlı bakım takvimini uyguluyorum; hattın plansız duruşunu bir yılda belirgin biçimde azalttık. Bakım ekip liderliği hedefliyorum."),
        ("Grafik tasarımcı", "5 yıldır marka kimliği, ambalaj ve sosyal medya tasarımı yapıyorum. Bir yerel gıda markasının yeniden tasarlanan ambalajı, raf görünürlüğünü artırdığı için yeni ürün serisine de uygulandı. Ajans ya da kurum içi tasarım ekibinde çalışmak istiyorum."),
        ("Mağaza sorumlusu", "Hazır giyim perakendesinde 6 yıllık deneyimim var; son 3 yıldır 12 kişilik bir mağaza ekibini yönetiyorum. Vardiya planı, stok sayımı ve vitrin düzeninden sorumluyum; mağazamız bölgede satış hedefini üst üste iki yıl geçti. Bölge yöneticiliğine hazırlanıyorum."),
    ]
    degisen = [
        ("Öğretmenlikten insan kaynaklarına", "8 yıl İngilizce öğretmenliği yaptım; eğitim tasarımı, sunum ve birebir geri bildirim konularında deneyimliyim. İnsan kaynakları sertifika programını tamamladım. Eğitim ve gelişim alanında uzman yardımcısı olarak çalışmak istiyorum."),
        ("Bankacılıktan veri analizine", "Bireysel bankacılıkta 5 yıl çalıştım, müşteri verisiyle günlük raporlama yaptım. Son bir yılda SQL ve veri görselleştirme eğitimlerini tamamlayıp üç portföy projesi hazırladım. Veri analisti olarak çalışmayı hedefliyorum."),
    ]
    kanit = _tbl(["Meslek", "Hakkımda kısmında öne çıkar", "Örnek kanıt"], [
        ("Satış", "Hedef, portföy, büyüme", "Yıllık satış artışı, yeni müşteri sayısı"),
        ("Muhasebe", "Doğruluk, süre, mevzuat", "Kapanış süresi, kullandığın program"),
        ("Mühendislik", "Proje, verim, maliyet", "Çevrim süresi, fire oranı"),
        ("Öğretmenlik", "Kademe, branş, öğrenci sonucu", "Katılım, sınav başarısı"),
        ("Sağlık", "Birim, hasta güvenliği, sertifika", "Servis türü, vardiya yükü"),
        ("Yazılım", "Teknoloji, ürün, etki", "Hız, hata oranı, kullanıcı sayısı"),
        ("Müşteri hizmetleri", "Hacim, memnuniyet, çözüm", "Günlük görüşme, memnuniyet puanı"),
        ("Perakende", "Ekip, stok, satış hedefi", "Ekip büyüklüğü, hedef gerçekleşmesi"),
    ])
    secs = [
        ("nedir", "CV'de hakkımda kısmına ne yazılır?",
         _qa("CV'de hakkımda kısmına 2–4 cümle, yaklaşık 40–70 kelime yazılır. İlk cümlede kim olduğunu ve kaç yıllık deneyimin olduğunu, ikincisinde rakamla desteklenmiş en güçlü sonucunu, üçüncüsünde hangi rolü aradığını söyle. Deneyimin yoksa staj, proje ve eğitimini kanıt olarak kullan.")
         + "<p>Hakkımda bölümü CV'nin en üstünde, iletişim bilgilerinin hemen altında durur. İşe alımcı çoğu zaman önce burayı okur; başvuru yazılımları da pozisyonla eşleşen kelimeleri ilk olarak burada arar. İyi yazılmış bir özet, CV'nin geri kalanının okunmasını sağlar.</p>"),
        ("ayni-mi", "Hakkımda, profil ve özet bilgi aynı şey mi?",
         _tbl(["Başlık adı", "Ne zaman kullanılır?"], [("Hakkımda", "Türkçe CV'lerde en yaygın başlık; her seviyeye uyar."), ("Profil / Profesyonel özet", "Kurumsal başvurularda ve deneyimli adaylarda daha resmî durur."), ("Özet bilgi", "Kamu ve klasik formatlı CV'lerde görülür; içerik aynıdır."), ("Kariyer hedefi", "Yalnızca ne istediğini söyler; tek başına zayıf kalır, özetin son cümlesine eklenmesi daha iyidir."), ("Summary", "İngilizce CV'deki karşılığıdır.")])
         + "<p>Hangisini seçtiğin fark etmez; önemli olan içeriğin kim olduğunu, neyi başardığını ve ne aradığını birlikte anlatmasıdır.</p>"),
        ("uzunluk", "Hakkımda kısmı kaç cümle olmalı?",
         _tbl(["Seviye", "Cümle", "Kelime"], [("Öğrenci, ilk iş", "2–3", "35–55"), ("Yeni mezun", "3", "40–60"), ("Deneyimli", "3–4", "50–70"), ("Yönetici", "3–4", "60–80")])
         + "<p>Beş cümleyi aşan özet paragraf yığını gibi görünür ve okunmadan geçilir. Türkçede birinci tekil şahıs doğaldır (“çalıştım”, “yönettim”); “ben” zamirini tekrar etmene gerek yok.</p>"),
        ("formul", "3 cümlelik formül nasıl işler?",
         _ol(["<b>Kimsin:</b> unvanın ve deneyim yılın.", "<b>Ne yaptın:</b> rakamla desteklenmiş en güçlü sonucun.", "<b>Ne arıyorsun:</b> hedeflediğin rol."])
         + _ex("Formülün uygulanmış hali", "7 yıllık deneyime sahip dijital pazarlama uzmanıyım. Son görevimde reklam bütçesini değiştirmeden dönüşüm oranını yüzde 32 artırdım. Performans pazarlama ekibini büyütebileceğim bir yönetici rolü arıyorum.")),
        ("ogrenci", "Öğrenci ve yeni mezun için hakkımda örnekleri",
         "<p>Aşağıdaki 20 örneği kopyalayıp kendi bilgilerinle değiştir. Rakamlar yalnızca cümle yapısını göstermek içindir; kendi gerçek sonuçlarını yaz.</p>" + _cps(ogrenci, 1)
         + "<p>Deneyimin azsa CV'nin geri kalanını nasıl dolduracağını <a href=\"yeni-mezun-cv.html\">yeni mezun CV örneği</a> rehberinde adım adım anlattık.</p>"),
        ("meslek", "Mesleğe göre hakkımda örnekleri",
         "<p>Her meslekte işe alımcının aradığı kanıt farklıdır. Önce kendi alanında hangi rakamı öne çıkaracağına bak, sonra örneği uyarla.</p>" + kanit + _cps(meslek, 5)),
        ("kariyer-degisikligi", "Kariyer değiştirenler hakkımda kısmına ne yazmalı?",
         _cps(degisen, 19) + "<p>Eski işindeki <b>aktarılabilir becerileri</b> ve yeni alan için attığın somut adımı (eğitim, sertifika, proje) aynı paragrafta göster.</p>"),
        ("duzeltme", "Kötü yazılmış bir hakkımda nasıl düzeltilir?",
         _tbl(["Önce", "Sonra", "Ne değişti?"], [
             ("Dinamik, yenilikçi ve sonuç odaklı bir bireyim.", "4 yıldır e-ticaret operasyonunda çalışıyorum; iade sürecini 5 günden 2 güne indirdim.", "Sıfatın yerine kanıt geldi."),
             ("Kendimi geliştirebileceğim bir kurum arıyorum.", "Tedarik zinciri planlama alanında uzman yardımcısı olarak çalışmak istiyorum.", "Ne istediğin netleşti."),
             ("Bilgisayar programlarını iyi derecede kullanırım.", "Excel'de pivot tablo ve makrolarla haftalık stok raporu hazırlıyorum.", "Belirsiz beceri, ilandaki kelimeyle eşleşti.")])
         + "<p>Hakkımda kısmının ve CV'nin geri kalanının başvuru yazılımlarında nasıl okunduğunu <a href=\"cv-analiz.html\">ücretsiz CV analizi</a> aracında birkaç saniyede görebilirsin.</p>"),
        ("klise", "Hangi klişelerden kaçınmalı?",
         _ul(["“Dinamik, yenilikçi, sonuç odaklı” gibi kanıtsız sıfat dizileri.", "“Kendimi geliştirebileceğim bir kurum arıyorum”: ne katacağını söylemiyor.", "Beş cümleyi aşan hayat hikâyesi.", "Her ilana aynı özet: ilandaki unvanı ve iki anahtar beceriyi özete taşı."])
         + "<p>Aynı metni biraz uzatıp kişiselleştirerek <a href=\"linkedin-profili.html\">LinkedIn Hakkında bölümüne</a> de uyarlayabilirsin; mülakatta “kendinizden bahseder misiniz” sorusunda da <a href=\"mulakatta-kendini-tanitma.html\">bu özeti sesli anlatman</a> yeterli bir başlangıçtır.</p>"
         + "<p>Özetini ve CV'nin tamamını ilana göre yazdırmak istersen <a href=\"cv-hazirlama.html\">CV'ni birlikte hazırlayalım</a>; neyin kaç lira olduğunu <a href=\"cv-hazirlama-fiyatlari.html\">fiyatlar sayfasında</a> açıkça yazdık.</p>"),
    ]
    faq = [("CV'de hakkımda kısmı kaç cümle olmalı?", "2–4 cümle, yaklaşık 40–70 kelime. Daha uzunu okunmaz."),
           ("Hakkımda yazısı ile kariyer hedefi aynı şey mi?", "Değil. Kariyer hedefi yalnızca ne istediğini söyler; hakkımda yazısı kim olduğunu, neyi başardığını ve ne aradığını birlikte anlatır."),
           ("Deneyimim yoksa hakkımda kısmına ne yazarım?", "Eğitimini, stajını, projelerini ve gönüllü işlerini yaz. Hangi alanda başlamak istediğini net söyle."),
           ("CV'de profil kısmına ne yazılır?", "Profil kısmı hakkımda bölümüyle aynıdır: kim olduğun, en güçlü sonucun ve hedeflediğin rol, 2–4 cümlede."),
           ("Hakkımda yazısında “ben” diye mi yazılır?", "Türkçede birinci tekil şahıs doğaldır (“çalıştım”, “yönettim”). “Ben” zamirini tekrar etmeye gerek yok.")]
    return cvg_page("cv-hakkimda-yazisi.html", "CV hakkımda yazısı", "CV hakkımda kısmına|ne yazılır?",
        "CV'de hakkımda kısmına ne yazılır, kaç cümle olmalı? 3 cümlelik formül ve öğrenciden yöneticiye, mesleğe göre kopyalayıp uyarlayabileceğin 20 örnek.", "8 dakika",
        "CV Hakkımda Kısmına Ne Yazılır? 20 Örnek (Öğrenci ve Meslek)",
        "CV'de hakkımda kısmına ne yazılır, kaç cümle olmalı? Öğrenci, yeni mezun ve 14 meslek için kopyalanabilir 20 hakkımda yazısı örneği ve formül.",
        secs, faq, ["yeni-mezun-cv.html", "linkedin-profili.html", "is-basvuru-maili-ornegi.html", "cv-hazirlama.html"], upd="12 Aralık 2026")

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
    S = "<br>"
    ornekler = [
        ("İlana başvuru (deneyimli)", f"Konu: Satış Uzmanı Başvurusu – [Ad Soyad]{S}{S}Merhaba,{S}{S}Kariyer sitenizde yayımlanan Satış Uzmanı ilanına başvurmak istiyorum. B2B satışta 5 yıldır çalışıyorum; son görevimde 40 kurumsal müşteriden oluşan portföyde yıllık satışı yüzde 18 artırdım.{S}{S}CV'm ekte. Uygun gördüğünüz bir zamanda görüşmekten memnuniyet duyarım.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("Yeni mezun", f"Konu: Pazarlama Uzman Yardımcısı Başvurusu – [Ad Soyad]{S}{S}Merhaba,{S}{S}Bu yıl işletme bölümünden mezun oldum ve Pazarlama Uzman Yardımcısı ilanınıza başvuruyorum. Stajımda haftalık satış raporlarını hazırladım, üniversite kariyer kulübünün sosyal medya hesabını bir yıl yönettim.{S}{S}CV'm ve ön yazım ekte. Görüşme için hafta içi her gün uygunum.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("Staj başvurusu", f"Konu: Yaz Dönemi Yazılım Stajı Başvurusu – [Ad Soyad]{S}{S}Merhaba,{S}{S}Bilgisayar mühendisliği 3. sınıf öğrencisiyim ve yaz dönemi yazılım stajı için başvurmak istiyorum. Okul projelerimde web ön yüz geliştirme üzerine çalıştım; projelerimin bağlantısı CV'mde.{S}{S}Zorunlu staj sürem 30 iş günü, sigortam üniversite tarafından karşılanıyor. CV'm ekte.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("Açık ilan olmadan genel başvuru", f"Konu: Genel Başvuru – Grafik Tasarımcı – [Ad Soyad]{S}{S}Merhaba,{S}{S}Şirketinizin işlerini bir süredir takip ediyorum. Şu an açık bir ilanınız olmasa da tasarım ekibinizde değerlendirilmek üzere CV'mi paylaşmak istedim. 4 yıldır marka kimliği ve sosyal medya tasarımı yapıyorum; portfolyomun bağlantısı CV'mde.{S}{S}Uygun bir pozisyon açıldığında görüşmekten mutluluk duyarım.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("Referansla başvuru", f"Konu: [Referans Adı] yönlendirmesiyle – İK Uzmanı Başvurusu{S}{S}Sayın [Yetkili Adı] Hanım,{S}{S}Ekibinizden [Referans Adı], açılan İK Uzmanı pozisyonu için sizinle iletişime geçmemi önerdi. 6 yıldır işe alım alanında çalışıyorum; son görevimde yılda ortalama 60 pozisyonun sürecini yürüttüm.{S}{S}CV'm ekte. Uygun olduğunuz bir zamanda kısa bir görüşme yapmayı çok isterim.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("Mağaza, kafe ya da part-time iş", f"Konu: Part-time Satış Danışmanı Başvurusu – [Ad Soyad]{S}{S}Merhaba,{S}{S}Mağazanızın kapısındaki ilanı gördüm. Hafta sonları ve hafta içi akşamları çalışabilirim. Geçen yaz bir giyim mağazasında kasa ve reyon düzeninde çalıştım.{S}{S}CV'm ekte; isterseniz mağazaya gelip tanışabilirim.{S}{S}İyi çalışmalar,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("İnsan kaynaklarına doğrudan mail", f"Konu: Muhasebe Pozisyonları İçin Başvuru – [Ad Soyad]{S}{S}Sayın İnsan Kaynakları Ekibi,{S}{S}Muhasebe ekibinizde açılacak pozisyonlarda değerlendirilmek istiyorum. 6 yıldır genel muhasebe ve beyanname süreçlerinde çalışıyorum; ay sonu kapanış süresini 8 iş gününden 5 iş gününe indiren ekipteydim.{S}{S}CV'mi aday havuzunuza eklemenizi rica ederim.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx"),
        ("LinkedIn'de görülen ilan", f"Konu: Veri Analisti İlanı (LinkedIn) – [Ad Soyad]{S}{S}Merhaba [Yetkili Adı] Bey,{S}{S}LinkedIn'de paylaştığınız Veri Analisti ilanını gördüm ve e-postayla başvurmak istedim. 3 yıldır satış verisiyle raporlama yapıyorum; haftalık raporları otomatik hale getirerek ekibe haftada yaklaşık 6 saat kazandırdım.{S}{S}CV'm ekte, profilimin bağlantısı imzamda.{S}{S}Saygılarımla,{S}[Ad Soyad] · 05xx xxx xx xx · linkedin.com/in/adsoyad"),
        ("İngilizce başvuru maili", f"Subject: Customer Success Specialist Application – [Name Surname]{S}{S}Dear Hiring Team,{S}{S}I am writing to apply for the Customer Success Specialist position listed on your careers page. I have four years of experience in customer support and kept my satisfaction score above 92% while handling around 70 conversations a day.{S}{S}My résumé is attached. I would welcome the chance to discuss the role.{S}{S}Kind regards,{S}[Name Surname] · +90 5xx xxx xx xx"),
        ("Takip maili (cevap gelmediyse)", f"Konu: Re: Satış Uzmanı Başvurusu – [Ad Soyad]{S}{S}Merhaba,{S}{S}[Tarih] tarihinde Satış Uzmanı pozisyonu için başvurmuştum. Sürecin durumu hakkında bilgi alabilir miyim? Ek bilgi ya da belge gerekirse hemen iletebilirim.{S}{S}Saygılarımla,{S}[Ad Soyad]"),
        ("Mülakat sonrası teşekkür", f"Konu: Bugünkü görüşme için teşekkürler – [Ad Soyad]{S}{S}Merhaba [Yetkili Adı] Hanım,{S}{S}Bugün zaman ayırdığınız için teşekkür ederim. Görüşmede konuştuğumuz bayi raporlama sürecini sadeleştirme işi, en çok katkı verebileceğimi düşündüğüm alan.{S}{S}Ek bir bilgi gerekirse memnuniyetle iletirim.{S}{S}Saygılarımla,{S}[Ad Soyad]"),
        ("Olumsuz dönüş sonrası", f"Konu: Re: Başvurunuz Hakkında{S}{S}Merhaba,{S}{S}Bilgilendirmeniz için teşekkür ederim. Süreçte ekibinizi tanımak benim için değerliydi. İleride benzer bir pozisyon açılırsa yeniden değerlendirilmekten memnuniyet duyarım.{S}{S}İyi çalışmalar dilerim,{S}[Ad Soyad]"),
    ]
    konu = _tbl(["Doğru", "Yanlış", "Neden"], [
        ("Satış Uzmanı Başvurusu – [Ad Soyad]", "CV", "Hangi pozisyon olduğu ve kimden geldiği anlaşılmaz."),
        ("Muhasebe Uzmanı (İlan No: 2451) – [Ad Soyad]", "İş başvurusu", "Aynı gün onlarca “iş başvurusu” gelir; ilan numarası maili doğru klasöre götürür."),
        ("Genel Başvuru – Grafik Tasarımcı – [Ad Soyad]", "Merhaba", "Konu satırı selamlaşma yeri değildir; arandığında bulunmaz."),
        ("[Referans Adı] yönlendirmesiyle – İK Uzmanı Başvurusu", "Acil iş arıyorum", "Ricayı değil, katkıyı göster; referans varsa en başa yaz."),
        ("Yaz Dönemi Yazılım Stajı Başvurusu – [Ad Soyad]", "staj", "Küçük harf, tek kelime ve dönem bilgisi yok."),
        ("Re: Satış Uzmanı Başvurusu – [Ad Soyad]", "Neden dönüş yapmadınız?", "Takip maili aynı zincirde, kısa ve nazik olur."),
    ])
    hitap = _tbl(["Durum", "Hitap", "Kapanış"], [
        ("Yetkilinin adını biliyorsun", "Sayın [Ad] Hanım, / Sayın [Ad] Bey,", "Saygılarımla,"),
        ("Yalnızca unvanı biliyorsun", "Sayın İnsan Kaynakları Müdürü,", "Saygılarımla,"),
        ("Kimin okuyacağını bilmiyorsun", "Merhaba, / Sayın İnsan Kaynakları Ekibi,", "Saygılarımla, / İyi çalışmalar,"),
        ("Küçük işletme, mağaza, kafe", "Merhaba,", "İyi çalışmalar,"),
        ("İngilizce mail", "Dear Hiring Team, / Dear Ms. [Surname],", "Kind regards,"),
    ])
    takip = _tbl(["Ne zaman", "Ne yap"], [
        ("Gönderdiğin gün", "Maili kendine de yolla; ekin açıldığını ve telefonda nasıl göründüğünü kontrol et."),
        ("7–10 gün sonra", "Aynı mail zincirine 2–3 satırlık bir takip yaz (örnek 10)."),
        ("Takipten 7 gün sonra", "Hâlâ dönüş yoksa ikinci ve son kez kısa bir not bırak."),
        ("Mülakattan sonra aynı gün", "Kısa bir teşekkür maili gönder (örnek 11)."),
        ("Olumsuz cevap geldiğinde", "Kısa ve nazik bir cevapla kapıyı açık bırak (örnek 12)."),
    ])
    secs = [
        ("nasil", "İş başvuru maili nasıl yazılır?",
         _qa("İş başvuru mailinin konu satırına pozisyonu ve adını yaz. Gövdede 3–5 cümleyle hangi ilana başvurduğunu, deneyimini ve ilanla en çok örtüşen bir sonucunu anlat; CV'nin ekte olduğunu belirt. Ad, telefon ve LinkedIn adresinden oluşan bir imzayla bitir. Toplam 5–8 satır yeter.")
         + _ol(["<b>Konu satırı:</b> pozisyon + ad soyad, varsa ilan numarası.", "<b>Hitap:</b> isim biliyorsan isimle, bilmiyorsan “Merhaba”.", "<b>Neden yazdığın:</b> hangi pozisyona, ilanı nerede gördüğün.", "<b>Seni anlatan iki cümle:</b> deneyim yılın ve rakamla desteklenmiş bir sonucun.", "<b>Ek ve kapanış:</b> CV'nin ekte olduğu, ne zaman görüşebileceğin ve imza."])
         + "<p>Mail, CV'nin tekrarı değildir; CV'yi açtıracak kısa bir giriştir. Gövdedeki iki cümleyi CV'nin en üstündeki özetten türetebilirsin; bunun için <a href=\"cv-hakkimda-yazisi.html\">CV'deki hakkımda bölümünü nasıl yazacağına</a> bak.</p>"),
        ("konu", "Konu satırına ne yazılır?",
         "<p>İşe alımcı gelen kutusunda önce konu satırını görür ve maili çoğu zaman konu satırıyla arar. İlanda bir konu biçimi verilmişse aynen onu kullan; verilmemişse aşağıdaki doğru örnekler işini görür.</p>" + konu),
        ("hitap", "Hitap ve kapanış nasıl olmalı?", hitap + "<p>“Selam”, “Kolay gelsin” ya da “Hocam” gibi gündelik hitaplar, mail ne kadar iyi yazılmış olursa olsun özensiz görünür.</p>"),
        ("ornekler", "12 hazır iş başvuru maili örneği",
         "<p>Her örneği kopyalayıp köşeli parantezli yerleri kendi bilgilerinle değiştir. Örneklerdeki rakamlar yalnızca cümle yapısını göstermek içindir; kendi gerçek sonuçlarını yaz.</p>" + _cps(ornekler)
         + "<p>İlan ayrıca ön yazı istiyorsa maili kısa tut ve ön yazıyı ayrı PDF olarak ekle; hazır metinler için <a href=\"on-yazi-ornegi.html\">ön yazı örneklerine</a> göz at.</p>"),
        ("is-isteme", "İş isteme maili ile başvuru maili arasındaki fark ne?",
         "<p>Başvuru maili belli bir ilana cevap verir; konu satırında ilanın adı ve varsa numarası geçer. İş isteme maili ise açık ilan olmadan, şirkete kendini tanıtmak için gönderilir. İş isteme mailinde neden o şirketi seçtiğini bir cümleyle söyle ve hangi alanda çalışmak istediğini net yaz; “her işe açığım” demek, seni hiçbir pozisyona yerleştirmeyi kolaylaştırmaz. Örnek 4 ve örnek 7 bu tür mailler içindir.</p>"),
        ("ek", "CV maile nasıl eklenir?",
         _ul(["CV'yi <b>PDF</b> olarak ekle; Word dosyası karşı tarafta kayabilir. İlan Word istiyorsa ilana uy.", "Dosya adı düzgün olsun: <b>Ad-Soyad-CV.pdf</b>. “cv son son2.pdf” özensiz görünür.", "Ön yazı istenmişse ayrı bir PDF olarak ekle ya da metni gövdeye yaz; ikisini birden yapma.", "Dosya boyutunu 2 MB'ın altında tut; fotoğraflı ve tasarımı ağır dosyalar bazı sistemlere takılır."])
         + "<p>Eklediğin dosyanın başvuru yazılımlarında düzgün okunup okunmadığını göndermeden önce <a href=\"cv-analiz.html\">ücretsiz CV analizi</a> ile birkaç saniyede görebilirsin.</p>"),
        ("hatalar", "Hangi hatalar başvuruyu boşa çıkarır?",
         _ul(["Konu satırını boş bırakmak ya da yalnızca “CV” yazmak.", "Gövdeye hiçbir şey yazmadan yalnızca dosya eklemek.", "Aynı maili onlarca şirkete toplu göndermek; alıcı listesi görünürse başvuru ciddiye alınmaz.", "Şirket ya da pozisyon adını önceki başvurudan kopyalayıp değiştirmeyi unutmak.", "Ciddi olmayan bir e-posta adresi kullanmak; ad ve soyadından oluşan sade bir adres aç.", "Gece yarısı göndermek; hafta içi sabah saatlerinde gönderilen mail daha dikkatli okunur."])),
        ("takip", "Cevap gelmezse ne yapmalı?", takip
         + "<p>Görüşmeye çağrıldığında ilk soru neredeyse her zaman “Bize kendinizden bahseder misiniz?” olur; <a href=\"mulakatta-kendini-tanitma.html\">mülakatta kendini tanıtma örneklerine</a> şimdiden göz atmak iyi bir hazırlıktır.</p>"
         + "<p>Mailini ve CV'ni tek seferde toparlamak istersen <a href=\"cv-hazirlama.html\">CV ve başvuru kitini birlikte hazırlayabiliriz</a>; paketlerin neleri kapsadığını <a href=\"cv-hazirlama-fiyatlari.html\">CV hazırlama fiyatları</a> sayfasında görebilirsin.</p>"),
    ]
    faq = [("İş başvuru maili kaç satır olmalı?", "5–8 satır yeterli. Kim olduğunu, hangi pozisyona başvurduğunu ve CV'nin ekte olduğunu söylemesi yeter; ayrıntı CV'de."),
           ("Mailin gövdesine mi yazmalıyım, ön yazıyı mı eklemeliyim?", "İlan ön yazı istiyorsa ekle ve gövdeye iki üç satırlık kısa bir not yaz. İstemiyorsa gövdedeki kısa metin ön yazı görevini görür."),
           ("CV PDF mi Word mü gönderilir?", "İlan aksini söylemiyorsa PDF. Düzen her cihazda aynı kalır. İçindeki metnin seçilebilir olduğundan emin ol; taranmış resim PDF'leri yazılımlar okuyamaz."),
           ("Başvuru mailine ne zaman cevap gelir?", "Şirkete göre değişir; çoğu ilan kapanış tarihinden sonra değerlendirilir. 7–10 gün sonra tek bir takip maili atmak uygundur."),
           ("İnsan kaynaklarına mail atarken kime hitap etmeliyim?", "Yetkilinin adını şirketin kariyer sayfasında ya da LinkedIn'de bulabiliyorsan isimle hitap et. Bulamıyorsan “Sayın İnsan Kaynakları Ekibi” yeterlidir."),
           ("WhatsApp'tan CV gönderilir mi?", "İlan özellikle WhatsApp numarası veriyorsa evet. Kısa bir tanıtım mesajı yaz, CV'yi PDF olarak gönder; resim olarak gönderme.")]
    return cvg_page("is-basvuru-maili-ornegi.html", "İş başvuru maili", "İş başvuru maili|örnekleri",
        "İş başvurusu maili nasıl yazılır? Konu satırı tablosu, hitap kuralları ve ilana, staja, genel başvuruya, takibe uygun kopyalanabilir 12 hazır mail örneği.", "8 dakika",
        "İş Başvuru Maili Örneği: 12 Hazır CV Gönderme Maili (2026)",
        "İş başvuru maili nasıl yazılır? Doğru ve yanlış konu satırları, hitap tablosu ve ilan, staj, genel başvuru, takip için kopyalanabilir 12 mail örneği.",
        secs, faq, ["on-yazi-ornegi.html", "cv-hakkimda-yazisi.html", "mulakatta-kendini-tanitma.html", "cv-hazirlama.html"], upd="12 Aralık 2026")

def page_cv_linkedin():
    S = "<br><br>"
    basliklar = _tbl(["#", "Meslek / durum", "Başlık örneği"], [
        ("1", "B2B satış", "B2B Satış Uzmanı | Kurumsal Müşteri Yönetimi | Yeni Müşteri Kazanımı"),
        ("2", "Muhasebe", "Muhasebe Uzmanı | Ay Sonu Kapanış · Vergi Beyannameleri · ERP"),
        ("3", "Ön muhasebe", "Ön Muhasebe Elemanı | Fatura, Cari Hesap ve Banka Mutabakatı | Logo"),
        ("4", "Frontend geliştirici", "Frontend Geliştirici | React · TypeScript | Hızlı ve Erişilebilir Arayüzler"),
        ("5", "Veri analisti", "Veri Analisti | SQL · Power BI | İş Birimlerine Anlaşılır Raporlama"),
        ("6", "Üretim mühendisi", "Üretim Mühendisi | Yalın Üretim · OEE · Kalıp Değişim Süresi"),
        ("7", "İnsan kaynakları", "İK Uzmanı | İşe Alım ve Oryantasyon | Çalışan Deneyimi"),
        ("8", "Öğretmen", "İngilizce Öğretmeni | Ortaokul · LGS Hazırlık | İletişim Odaklı Ders Tasarımı"),
        ("9", "Hemşire", "Yoğun Bakım Hemşiresi | Ventilatör Hasta Bakımı · Hasta Güvenliği"),
        ("10", "Dijital pazarlama", "Performans Pazarlama Uzmanı | Google Ads · Meta | Dönüşüm Odaklı Kampanyalar"),
        ("11", "Müşteri hizmetleri", "Müşteri Deneyimi Uzmanı | Canlı Destek · Şikâyet Yönetimi · Kalite"),
        ("12", "Lojistik", "Lojistik Planlama Uzmanı | Rota ve Sevkiyat Planı | Depo Operasyonu"),
        ("13", "Grafik tasarımcı", "Grafik Tasarımcı | Marka Kimliği · Ambalaj · Sosyal Medya"),
        ("14", "Yeni mezun", "İşletme Mezunu | Pazarlama ve Satış Operasyonu | Başlangıç Pozisyonu Arıyorum"),
        ("15", "Stajyer", "Bilgisayar Mühendisliği 3. Sınıf | Web Geliştirme | 2027 Yaz Stajı Arıyorum"),
    ])
    hakkinda = [
        ("B2B satış uzmanı", f"7 yıldır B2B satışta çalışıyorum. Kurumsal müşterilerle uzun soluklu ilişki kurmayı ve karmaşık teklifleri sadeleştirmeyi seviyorum.{S}Son görevimde 40 kurumsal müşteriden oluşan portföyü yönettim ve yıllık satışı yüzde 18 artırdım. Teklif hazırlama süresini 3 günden 1 güne indiren düzeni ekipçe kurduk.{S}Bölge satış sorumluluğu alabileceğim yeni fırsatlara açığım. Satış süreçleri üzerine konuşmak isterseniz mesaj atabilirsiniz."),
        ("Muhasebe uzmanı", f"Genel muhasebe ve vergi süreçlerinde 6 yıldır çalışıyorum. İşimin en sevdiğim yanı, karışık görünen kayıtları düzenli bir kapanışa çevirmek.{S}Ay sonu kapanış süresini 8 iş gününden 5 iş gününe indiren ekipte yer aldım, iki bağımsız denetim dönemini sorunsuz tamamladık. ERP geçişinde hesap planının yeni sisteme aktarılmasında görev aldım.{S}Kurumsal bir finans ekibinde kıdemli uzman olarak çalışmayı hedefliyorum."),
        ("Yeni mezun", f"İşletme bölümünden bu yıl mezun oldum. Okul boyunca en çok organizasyon gerektiren işlerde keyif aldım; kariyer kulübünde 300 kişilik bir kariyer gününün saha düzenini yürüttüm.{S}Son sınıf stajımı bir dağıtım firmasının satış biriminde yaptım. Haftalık satış raporlarını hazırladım ve 120 müşterilik listeyi CRM'e aktardım.{S}Pazarlama ya da satış operasyonu alanında başlangıç pozisyonu arıyorum."),
        ("Yazılım geliştirici", f"4 yıldır web uygulamaları geliştiriyorum; ağırlıklı olarak React ve Node.js ile çalışıyorum. Kodun yanında ürünün kullanıcıya nasıl göründüğüyle de ilgileniyorum.{S}Son projemde ödeme sayfasının açılış süresini yarıya indiren yeniden yapılandırmayı yürüttüm. Ekibe yeni katılan iki geliştiricinin işbaşı sürecinde mentorluk yaptım.{S}Ürün odaklı bir ekipte kıdemli geliştirici rolüne açığım."),
        ("Kariyer değiştiren (öğretmenlikten İK'ya)", f"8 yıl İngilizce öğretmenliği yaptım. Ders tasarlamak, kalabalık bir gruba sunum yapmak ve birebir geri bildirim vermek her günkü işimdi.{S}Son iki yılda bu becerilerin kurumlarda da karşılığı olduğunu gördüm ve insan kaynakları sertifika programını tamamladım. Okulumuzun yeni öğretmen oryantasyonunu baştan kurdum.{S}Eğitim ve gelişim alanında uzman yardımcısı olarak çalışmak istiyorum."),
        ("Hemşire", f"Dahiliye servisinde 4 yıldır hemşire olarak çalışıyorum. Hasta güvenliği, doğru kayıt ve ekip içi iletişim benim için işin temeli.{S}Servisimizde ilaç uygulamasında çift kontrol düzenini başlatan ekipteydim; yeni başlayan hemşirelerin servise uyumuna destek veriyorum.{S}Yoğun bakım alanında kendimi geliştirebileceğim bir pozisyon arıyorum."),
    ]
    sinir = _tbl(["Alan", "Sınır", "Öneri"], [
        ("Başlık (headline)", "220 karakter", "Unvan + uzmanlık + değer; en önemli kelimeyi başa koy."),
        ("Hakkında", "2.600 karakter", "3 kısa paragraf, 80–150 kelime; ilk iki satır en güçlü cümle."),
        ("Deneyim açıklaması", "2.000 karakter", "Pozisyon başına 3–4 madde, her biri bir fiille başlar."),
        ("Yetenekler", "100 yetenek", "10–15 hedef beceri yeter; en önemli üçünü üste al."),
        ("Profil fotoğrafı", "400 × 400 piksel önerilir", "Yüz karenin yarısından fazlasını kaplasın."),
        ("Kapak görseli", "1584 × 396 piksel", "Sol alt köşeye yazı koyma; fotoğraf oraya biner."),
    ])
    profil = ('<div class="lip" role="img" aria-label="Doldurulmuş örnek LinkedIn profili: başlık, hakkında, deneyim ve yetenekler bölümleri">'
              '<div class="lip-cv"></div><div class="lip-in"><div class="lip-av"></div>'
              '<p class="lip-n">[Ad Soyad]</p><p class="lip-h">B2B Satış Uzmanı | Kurumsal Müşteri Yönetimi | Yeni Müşteri Kazanımı</p><p class="lip-l">İstanbul · 500+ bağlantı</p>'
              '<div class="lip-s"><b>Hakkında</b><p>7 yıldır B2B satışta çalışıyorum. Kurumsal müşterilerle uzun soluklu ilişki kurmayı ve karmaşık teklifleri sadeleştirmeyi seviyorum…</p></div>'
              '<div class="lip-s"><b>Deneyim</b><p><b>Satış Uzmanı</b> · [Şirket] · 2022 – Halen</p><ul><li>40 kurumsal müşterilik portföyde yıllık satışı yüzde 18 artırdım.</li><li>Teklif süresini 3 günden 1 güne indirdim.</li><li>Yeni katılan 4 temsilcinin işbaşı eğitimini verdim.</li></ul></div>'
              '<div class="lip-s"><b>Yetenekler</b><div class="lip-ch"><span>B2B Satış</span><span>Müşteri İlişkileri</span><span>CRM</span><span>Teklif Hazırlama</span><span>Müzakere</span></div></div>'
              '</div></div>')
    wa = WA_CV.split("?")[0] + "?text=" + _q("LinkedIn profilimi düzenletmek istiyorum.")
    secs = [
        ("nasil", "LinkedIn profili nasıl olmalı?",
         _qa("İyi bir LinkedIn profilinde net bir yüz fotoğrafı, unvanını ve uzmanlığını söyleyen bir başlık, 3 kısa paragraflık bir Hakkında yazısı, her pozisyonun altında rakamlı 3–4 madde ve hedef ilanlarla eşleşen 10–15 yetenek bulunur. Tarihler ve unvanlar CV'nle birebir aynı olmalı.")
         + "<p>İşe alımcılar adayı çoğu zaman önce LinkedIn'de arar; CV'ni açan kişi ikinci iş olarak profiline bakar. Profil ile CV birbirini tutmuyorsa ya da profil boşsa güven azalır. Dolu ve tutarlı bir profil ise sen başvurmadan da sana teklif getirebilir.</p>"),
        ("sinirlar", "Hangi alana ne kadar yazılır?", sinir),
        ("ornek-profil", "Örnek LinkedIn profili nasıl görünür?",
         "<p>Aşağıda baştan sona doldurulmuş bir profilin ilk ekranı var. Ziyaretçi yalnızca bu kadarını görür; geri kalanına bakıp bakmayacağına burada karar verir.</p>" + profil),
        ("foto", "Profil fotoğrafı ve kapak görseli nasıl seçilir?",
         _ul(["Yüzün net görünsün; omuzdan yukarı, sade arka plan, gün ışığı.", "Selfie, tatil fotoğrafı ya da kesilmiş grup fotoğrafı kullanma.", "Kapak görseline mesleğini anlatan sade bir görsel ya da tek satırlık bir cümle koy; boş gri alan bırakma."])),
        ("baslik", "15 LinkedIn başlık örneği",
         "<p>Başlık, adının hemen altında ve arama sonuçlarında görünen satırdır. Yalnızca “İş arıyorum” ya da yalnızca şirket adı yazmak yerine <b>unvan + uzmanlık + değer</b> yaz. Aşağıdaki 15 başlığı kendi alanına göre uyarla.</p>" + basliklar),
        ("hakkinda", "Hakkında bölümüne ne yazılır? 6 hazır örnek",
         "<p>Hakkında yazısı üç kısa paragraftan oluşur: ne iş yaptığın, bunu kanıtlayan bir iki sonuç ve ne aradığın. CV'deki özetten biraz daha uzun ve kişisel yazılır; <a href=\"cv-hakkimda-yazisi.html\">CV'ndeki profil özetini</a> başlangıç noktası olarak kullanabilirsin. Rakamlar yalnızca örnek içindir.</p>" + _cps(hakkinda)),
        ("cvden", "CV'den LinkedIn profili nasıl oluşturulur?",
         _ol(["CV'ndeki unvan ve deneyim yılını başlığa taşı; ilandaki kelimeleri kullan.", "CV özetini üç paragrafa açarak Hakkında bölümüne yaz.", "Her pozisyonu aynı tarih ve unvanla ekle, CV maddelerini birebir ya da biraz genişleterek yapıştır.", "Eğitim, sertifika ve dilleri ilgili bölümlere gir.", "CV'nin altındaki becerileri Yetenekler bölümüne ekle.", "Profil adresini sadeleştir ve CV'nin iletişim satırına ekle."])
         + "<p>Kaynağın olan CV'nin okunabilir olduğundan emin olmak için önce <a href=\"cv-analiz.html\">CV'ni ücretsiz analiz et</a>.</p>"),
        ("deneyim", "Deneyim bölümü nasıl yazılır?",
         _ul(["Her pozisyonun altına 3–4 madde yaz; her madde bir fiille başlasın ve mümkünse rakam içersin.", "CV'ndeki tarihler, unvanlar ve şirket adlarıyla birebir aynı olsun.", "Terfi ettiysen aynı şirketin altında ayrı pozisyonlar olarak göster.", "Projelerini, sertifikalarını ve gönüllü çalışmalarını ilgili bölümlere ekle; yeni mezunlarda bunlar deneyim yerine geçer."])),
        ("yetenek", "Yetenekler ve anahtar kelimeler nasıl seçilir?",
         "<p>LinkedIn araması başlıktaki ve yetenekler bölümündeki kelimelerle çalışır. Hedeflediğin ilanlarda en sık geçen 10–15 beceriyi ekle; en önemli üçünü üste al. İlan “Excel” diyorsa profilde de “Excel” yazsın. LinkedIn'de gördüğün bir ilana e-postayla da başvuracaksan <a href=\"is-basvuru-maili-ornegi.html\">başvuru maili örneklerinden</a> birini kullanabilirsin.</p>"),
        ("ayarlar", "Hangi küçük ayarlar fark yaratır?",
         _ul(["<b>Profil adresi:</b> linkedin.com/in/adsoyad biçiminde sadeleştir ve CV'ne ekle.", "<b>İşe alımcılara açık ol:</b> “Yeni iş fırsatlarına açığım” ayarını yalnızca işe alımcıların göreceği biçimde açabilirsin; mevcut işverenin görmesini istemiyorsan yeşil çerçeveyi kullanma.", "<b>Konum ve sektör:</b> doğru şehir seçilmezse yerel aramalarda çıkmazsın.", "<b>Dil:</b> uluslararası şirket hedefliyorsan ikinci dilde profil ekle.", "<b>Tavsiyeler:</b> birlikte çalıştığın iki üç kişiden kısa bir tavsiye iste; somut bir işten söz etmelerini rica et."])),
        ("kontrol", "10 maddelik profil kontrol listesi",
         _ol(["Net bir profil fotoğrafı var.", "Başlıkta hedef unvanım geçiyor.", "Hakkında bölümü dolu ve rakam içeriyor.", "Her deneyimin altında en az üç madde var.", "Tarihler ve unvanlar CV ile aynı.", "En az 10 yetenek ekli.", "Eğitim ve sertifikalar güncel.", "Profil adresim sade.", "İletişim bilgilerim (e-posta) görünür.", "Son üç ayda en az bir paylaşım ya da yorum yaptım."])),
        ("birlikte", "Profilini birlikte düzenleyelim",
         "<p>Başlığını, Hakkında yazını ve deneyim maddelerini hedeflediğin ilanlara göre birlikte yazalım. Mevcut profilinin bağlantısını WhatsApp'tan gönder, nereden başlayacağımızı konuşalım. CV'ni de baştan ele almak istersen <a href=\"cv-hazirlama.html\">CV hazırlama hizmetine</a> göz at; paketlerin içeriğini <a href=\"cv-hazirlama-fiyatlari.html\">fiyat sayfasında</a> görebilirsin.</p>"
         + f'<p><a class="btn btn-gold" href="{wa}" target="_blank" rel="noopener">WhatsApp\'tan yaz</a></p>'),
    ]
    faq = [("LinkedIn profili CV yerine geçer mi?", "Geçmez; çoğu başvuru yine CV ister. İkisi birbirini tamamlar: CV ilana göre uyarlanır, LinkedIn genel vitrinindir."),
           ("LinkedIn başlığına “iş arıyorum” yazmalı mıyım?", "Yalnızca bunu yazma. Önce unvanını ve uzmanlığını yaz; iş aradığını sona ekleyebilir ya da “fırsatlara açığım” ayarını kullanabilirsin."),
           ("LinkedIn Hakkında bölümü kaç kelime olmalı?", "Çoğu profil için 80–150 kelimelik üç kısa paragraf yeterli. Üst sınır 2.600 karakterdir ama ziyaretçi önce yalnızca ilk iki satırı görür."),
           ("Çalışırken iş aradığım şirketim tarafından görülür mü?", "“Yalnızca işe alımcılar” seçeneğini işaretlersen ayar herkese açık görünmez. LinkedIn kendi şirketindeki işe alımcılardan gizlemeye çalışır ama tam garanti vermez."),
           ("LinkedIn Premium almak gerekir mi?", "İş bulmak için şart değil. Dolu bir profil, doğru anahtar kelimeler ve düzenli başvuru ücretsiz hesapla da sonuç verir.")]
    return cvg_page("linkedin-profili.html", "LinkedIn profili", "LinkedIn profili|nasıl olmalı?",
        "Örnek bir LinkedIn profili, alan sınırları tablosu, 15 başlık örneği ve 6 hazır Hakkında yazısı. CV'den profil oluşturma ve 10 maddelik kontrol listesi.", "9 dakika",
        "LinkedIn Profili Nasıl Olmalı? 15 Başlık, 6 Hakkında Örneği",
        "LinkedIn profili nasıl olmalı? Örnek profil, alan sınırları, mesleğe göre 15 başlık örneği, kopyalanabilir 6 Hakkında yazısı ve kontrol listesi.",
        secs, faq, ["cv-hakkimda-yazisi.html", "is-basvuru-maili-ornegi.html", "cv-nasil-hazirlanir.html", "cv-hazirlama.html"], upd="12 Aralık 2026")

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

# ---------- v40: rehber yardımcıları (kısa cevap, tablo, kopyalanabilir örnek) ----------
_GSTYLE = '''<style>
.gqa{background:var(--night);color:var(--snow);border-left:3px solid #D9B24C;border-radius:0 18px 18px 0;padding:20px 24px;margin:0 0 22px}
.gqa b{display:block;font:700 .78rem/1.2 var(--body);letter-spacing:.14em;text-transform:uppercase;color:#D9B24C;margin-bottom:8px}
.gqa p{margin:0;font-size:17px;line-height:1.6;color:var(--snow)}
.gcp .gcp-h{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:6px}
.gcp .gcp-h b{margin:0}
.gcp-b{flex:none;display:inline-flex;align-items:center;min-height:32px;min-width:44px;justify-content:flex-end;background:none;border:0;padding:4px 0;text-decoration:underline;text-underline-offset:4px;font:600 .74rem/1.2 var(--body);letter-spacing:.14em;text-transform:uppercase;color:#9C7A1E;cursor:pointer}
.gcp-b:hover,.gcp-b:focus-visible{color:var(--night)}
.gtbl td b{color:inherit}
.lip{background:var(--night);color:var(--snow);border-radius:20px;overflow:hidden;margin:16px 0 22px}
.lip-cv{height:74px;background:linear-gradient(120deg,#1C2A21,#2B3A2F 60%,rgba(217,178,76,.2))}
.lip-in{padding:0 22px 20px}
.lip-av{width:84px;height:84px;border-radius:50%;margin-top:-42px;border:3px solid var(--night);background:radial-gradient(circle at 50% 38%,#C9C2AE 0 22%,#7E8A7F 23% 100%)}
.lip-n{font:700 22px var(--display);margin:10px 0 2px}
.lip-h{color:var(--snow);margin:0 0 4px;font-size:15px}
.lip-l{color:var(--mist);font-size:14px;margin:0 0 14px}
.lip-s{border-top:1px solid #2A382E;padding-top:12px;margin-top:12px}
.lip-s>b{display:block;font:600 .74rem/1.2 var(--body);letter-spacing:.14em;text-transform:uppercase;color:#D9B24C;margin-bottom:6px}
.lip-s p,.lip-s li{color:#DCD8CC;font-size:15px;margin:0 0 4px}
.lip-s ul{margin:0;padding-left:18px}
.lip-ch{display:flex;flex-wrap:wrap;gap:6px}
.lip-ch span{border:1px solid #3A4A3E;border-radius:999px;padding:4px 10px;font-size:13px;color:#DCD8CC}
@media (max-width:560px){.gqa{padding:16px 18px}.gqa p{font-size:16px}.lip-in{padding:0 16px 16px}}
</style><script>
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-cp]");if(!b)return;var p=b.closest(".gcp").querySelector("p");if(!p||!navigator.clipboard)return;navigator.clipboard.writeText(p.innerText).then(function(){b.textContent="Kopyalandı";setTimeout(function(){b.textContent="Kopyala"},1600)})});
</script>'''

def _qa(txt):
    return _GSTYLE + f'<div class="gqa"><b>Kısa cevap</b><p>{txt}</p></div>'

def _tbl(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="gtbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def _cp(title, txt):
    return f'<div class="gex gcp"><div class="gcp-h"><b>{title}</b><button type="button" class="gcp-b" data-cp aria-label="{title} metnini kopyala">Kopyala</button></div><p>{txt}</p></div>'

def _cps(items, start=1):
    return "".join(_cp(f"{i}. {t}", x) for i, (t, x) in enumerate(items, start))
