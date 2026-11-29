# 01 · Çekirdek Döngü ve Ekonomi

## Çekirdek döngü

Müşteri gelir → oturur ve sipariş verir → çalışan hazırlar ve servis eder → müşteri öder (ve memnuniyetine göre bahşiş bırakır) → oyuncu para ve ün kazanır → salonu genişletir, eşya ve menü geliştirir, araştırma yapar → daha fazla ve daha zengin müşteri gelir.

Bu döngünün üstüne kanun/kaçak kararları, ilişkiler ve olaylar biner; ama döngünün kendisi tek başına da keyifli olmalı.

## Kaynaklar

| Kaynak | Nasıl kazanılır | Ne için harcanır |
|---|---|---|
| **Dolar** | Satışlar, bahşiş, otel, ahır, ödül paraları | Eşya, inşa, malzeme, maaş, araştırma |
| **Ün** | Müşteri memnuniyeti, etkinlikler, efsanevi misafirler | Salon seviyesi atlama; yeni müşteri tipleri ve içerik açar |
| **Araştırma puanı** | Zamanla birikir; seviye atlama ve özel olaylar ek verir | Araştırma ağacı (bkz. 07) |
| **Şerif itibarı / Kaçak itibarı** | Aranma panosu ve olay kararları | Karar ağacı dallarını açar (bkz. 06, 07) |

**Açık karar:** Uygulama içi satın almaya bağlı ikinci bir para birimi (örneğin altın külçe) olup olmayacağı, para kazanma modeli kesinleşince belirlenecek.

## Salon seviyesi

Ün belirli eşiklere ulaştıkça salon seviye atlar. Her seviye yeni müşteri tipleri, yeni eşyalar, yeni araştırma düğümleri veya yeni alanlar (üst kat otel, ahır) açar. Seviye eşikleri ScriptableObject ile tanımlanır ve test edilerek ayarlanır.

## Müşteri memnuniyeti

Memnuniyet birkaç etkenden oluşur: bekleme süresi, yemek/içecek kalitesi, salonun temizliği, oturma konforu ve dekorasyon, eğlence (piyano, sahne). Memnuniyet bahşişi, ünü ve ilişki puanını etkiler. Ayrıntılar 03'te.

## Çevrimdışı ilerleme

Oyuncu yokken salon **çok az** kazanır. Amaç oyuncuya "hoş geldin" hissi vermek, oyunun kendi kendine oynanması değil.

- Formül: `çevrimdışı kazanç = son aktif saatlik ortalama kazanç × verim oranı × min(geçen süre, üst sınır)`
- Başlangıç değerleri (test ile ayarlanacak): **verim oranı %15**, **üst sınır 6 saat**.
- Çevrimdışı sürede yalnızca dolar birikir. Ün, ilişki, araştırma puanı ve olaylar çevrimdışı ilerlemez.
- Dönüşte kısa bir "Yokluğunda salon şu kadar kazandı" penceresi gösterilir.
- Hile önlemi: kayıtta son çıkış zamanı tutulur. Cihaz saati geri alınmışsa (şimdiki zaman < son kayıt) çevrimdışı kazanç verilmez. Aşırı büyük süreler zaten üst sınırla kesilir.

**Açık karar:** Ödüllü reklam izleyerek çevrimdışı kazancı katlama seçeneği, para kazanma modeline bağlı.

## Ekonomi dengesi ilkeleri

- Tüm fiyat, maliyet ve süreler ScriptableObject'lerde durur; koda sayı gömülmez.
- İlk 10 dakika hızlı ilerlemeli (sık satın alma, sık yeni şey), sonra ritim yavaşça açılmalı.
- Maaş ve malzeme gideri, kazancın anlamlı ama boğucu olmayan bir kısmı olmalı; salonu kötü yöneten oyuncu zorlanmalı ama iflas sarmalına girmemeli.
