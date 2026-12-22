# Laurus Builder: Dersler Defteri

Her işin sonunda buraya en fazla üç satır eklenir: ne oldu, neden oldu, bundan sonra ne yapılacak.
Aynı ders ikinci kez yazılıyorsa satır eklenmez; skill'in "Kalıcı kurallar" bölümüne taşınması önerilir.

## 10 Kasım 2026
- Yuvarlak çerçeveli ok düğmeleri "yapay" bulundu; yerine konan "KEŞFET →" etiketi de hiç beğenilmedi. Kartlarda ok ve etiket yok: kartın tamamı tıklanır, üstüne gelince başlık altına döner ve altta altın çizgi uzar.
- Bir kusuru düzeltirken ikinci bir şeyi (görsel karartma) abartıp yeni kusur üretildi. Düzeltme, şikâyet edilen şeyle sınırlı tutulur; yan değişiklik ayrı gösterilir.
- Küçük, kalabalık 3D cihazlar "dandik" bulundu. Az sayıda, büyük, ayrıntılı cihaz: metal çerçeve, kenardan kenara cam, kamera adası, arka kamera, cam yansıması. Marka logosu yok.
- Sayfa açılışında fotoğraftan 3D'ye geçiş "bir anda değişti" diye fark edildi. 3D sahnesi olan girişte ilk karede koyu zemin gösterilir; fotoğraf yalnızca WebGL yoksa görünür.
- Ajans ve Kariyer menüleri farklı görününce rahatsız etti. Bir tarafta yapılan gezinme değişikliği aynı turda diğer tarafa da uygulanır.
- Kısa ekranda (yükseklik 760 px altı) 3D sahne menünün altına taştı. Her 3D sahne 1440×900, 1511×757, 1366×650, 1024×768 ve 390×844'te ayrı ayrı görülmeden teslim edilmez.
- Görsel üstündeki yazı, görselin kendi yazısıyla çakıştı (Uygulamalar kartı). Yazı taşıyan görsel üstüne metin konuyorsa görsel karartılır ve alt gölge güçlendirilir.
- Fiyatlar üç kez indirildi (1.290 → 790 → 250). Fiyat önerirken pazarın alt bandı da gösterilir, karar Defne'nindir.
- Canlıya gönderme, Defne açıkça "canlıya al" yazmadan yapılamıyor; önizleme dalına gönderilir ve link mesajda verilir.
- Tarama betiğinde olmayan bir adres (/uygulamalar) denendi; sayfa adları sitemap.xml'den okunur, ezberden yazılmaz.

## 11 Kasım 2026 — CV Analizi aracı ve canlı tarama
- Tarayıcıda çalışan araç (cvscan.js) onaylandı: dosya sunucuya gitmez, pdf.js yalnız dosya seçilince yüklenir. İyi, kötü, taranmış ve docx örnek dosyalarıyla puan ayarı yapılmadan teslim edilmez.
- Cloudflare e-posta gizleme, sayfadaki her e-postayı `/cdn-cgi/l/email-protection` bağlantısına çeviriyor; Google bunu 404 sayıyor. E-posta geçen her yer `<!--email_off-->` ile sarılır, robots.txt `/cdn-cgi/` yolunu kapatır.
- Başlık uzunluğu derlemeden sonra ölçülür (62 karakter üstü kalmaz); kaynak koddaki başlığa bakmak yetmez, META_FIX/TITLE_FIX son sözü söyler.

## 17 Kasım 2026 — Rehber gövdesi masaüstünde görünmüyordu
- `.ggrid` kart animasyonu grubundaydı; 2000 px'lik makale döndürülmüş kart sayılınca tarayıcı onu ekranın çok altında sanıp göstermiyordu. Uzun içerik kutuları kart animasyonuna sokulmaz.
- Tam sayfa görüntüsü yetmez: her şablonda masaüstünde 1000 px aşağı kaydırıp ekran görüntüsü alınır. `getBoundingClientRect` dönüşümden etkilenir; yer kontrolü `offsetTop` ile yapılır.
- SEO işine başlamadan önce Search Console'daki tüm sorgular sıra sütunuyla okunur; ilk 10 satır yanıltır.

## 12 Aralık 2026 — Sprint 1 dönüşüm
- WhatsApp'a gelen 3-4 kişi ödeme şeklini (şahıs IBAN'ı, faturasız, önden) öğrenince kayboldu. Ödeme modeli ve alıcı adı sitede açıkça yazılır; CV'de de "önce taslak, beğenirsen öde" uygulanır.
- build.py'ye dokunmadan ajans sayfalarındaki metin düzeltmeleri v20.py içindeki `sprint1_post` ile yapılır; footer ve meta açıklamaları build.py'de kalır, oraya teknik ekip dokunur.
- Ekran görüntüsünde `scrollIntoView` işe yaramadı; konum `offsetTop` toplamı ile hesaplanıp `scrollTo` kullanılır.
## 12 Aralık 2026 — Sprint 1 teknik SEO
- Kaydırınca beliren bölümler uzun pencerede (Googlebot) açılmıyordu: 92vh kahraman alanı içeriği görünür alanın dışında tutuyordu. Gizleme artık yalnız `rvon` sınıfıyla, uzun pencerede hepsi açılır; yeni animasyon eklerken JS kapalı ve 12000 px yüksek pencerede test et.
- Açılış perdesi her sayfada, her girişte oynuyordu ve 6 görseli her sayfaya indiriyordu ("noin" hiç yazılmıyordu). Perde yalnız ana sayfada ve oturumun ilk sayfasında; görseller ancak perde oynarsa yüklenir.
- Tarihler tek kaynaktan (build.py PAGE_DATES): sitemap, Article ve ekrandaki "Güncelleme" aynı değeri okur; sayfa değişince yalnız bu harita güncellenir.

## 22 Aralık 2026 — "Başrolde sen" ana sayfası
- Telefon hatalarının en kötüleri (kutuya dokununca açılışın kaybolması, düğme dokunuşunun boşa gitmesi) masaüstü taklidinde çıkmadı; yalnız iPhone simülatöründe (gerçek Safari + Maestro) görüldü. Telefon işi simülatörde yazıp kaydırmadan teslim edilmez.
- Doğrulanmamış özellik "çalışır" diye anlatıldı (?ad= bağlantısı), denetçi hiç çalışmadığını buldu. Denenmeyen şey Defne'ye çalışıyor denmez.
- pages.dev adresleri bazı Türk internet bağlantılarında Safari'de açılmıyor; müşteriye yalnız laurusdijital.com adresi gönderilir.

## 22 Aralık 2026: Kapı logosu
- Logo tek kaynaktan gelir: `src/marka/marka.json` + `marka.py`; favicon, logo.png, apple-touch-icon ve og görselleri `python3 src/marka/gorseller.py` ile üretilir. Elle SVG yapıştırma.
- `<symbol>` kendi viewBox'ını taşıyorsa dıştaki svg'nin viewBox'ı 0 0'dan başlar; aynı eksi değer iki kez verilince logo aşağı kayar.
- Logo genişliği değişince önce Kariyer üst çubuğunu ölç: menü uzun, düğme dışarı taşar. Orada iki satırlı kilit kullanılır.
