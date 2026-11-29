# 00 · Genel Bakış

## Tek cümlede oyun

Vahşi batıda küçük, tozlu bir salonu devralıp onu kovboyların, kanun adamlarının ve kaçakların uğrak yeri olan efsanevi bir mekâna dönüştürdüğün, yukarıdan yönettiğin bir işletme oyunu.

## Platform ve hedef

- Platform: iOS ve Android, telefon öncelikli.
- Oynanış ritmi: kısa oturumlar (2-10 dakika) tatmin edici olmalı, uzun oturumlar da derinlik sunmalı.
- Oyuncu karakteri **yok**. Oyuncu görünmeyen bir patrondur: inşa eder, çalışanları yönetir, araştırma yapar ve olaylarda karar verir.

## Temel ilkeler

1. **Özgür oyun:** Herkes salonunu kendi istediği gibi kurar ve kendi yolunu seçer. Tek bir doğru strateji olmamalı.
2. **Kararların sonucu olur:** Aranma panosu, kanun/kaçak dalları ve ilişkiler gibi sistemlerde oyuncunun seçimleri salonun kimliğini kalıcı olarak şekillendirir.
3. **Canlı bir salon:** Çalışanlar, müşteriler ve olaylar sayesinde oyuncu hiçbir şey yapmadan izlerken bile salon yaşıyor hissi vermeli.
4. **Nadir anlar değerlidir:** Kavgalar, efsanevi misafirler, otelde saklanan kaçaklar gibi olaylar seyrek olmalı ki her biri özel hissettirsin.
5. **Mobil saygısı:** Oyun oyuncuyu zorla tutmaz; çevrimdışı ilerleme küçüktür ama hissedilir.

## Özellik durumu

Durum anlamları: **Kesin** (oyunda olacak), **Nadir** (olacak ama seyrek görülecek), **Belki** (karar verilmedi), **Sonra** (ilk sürümde yok).

| Özellik | Durum | Doküman |
|---|---|---|
| Müşteri servisi ve çekirdek döngü | Kesin | 01 |
| Çevrimdışı ilerleme (az, sınırlı) | Kesin | 01 |
| Çalışan yönetimi, özellikler, moral, maaş | Kesin | 02 |
| Kovboylarla ilişkiler | Kesin | 03 |
| Düzenli müşteri hikâyeleri | Nadir | 03 |
| Efsanevi misafirler | Nadir | 03 |
| Serbest mekân tasarımı | Kesin | 04 |
| Otel odaları | Kesin | 04 |
| Ahır ve atlar | Kesin | 04 |
| Temizlik ve düzen | Kesin | 04 |
| Ganimet duvarı | Belki | 04, 06 |
| Menü ve eşya geliştirme | Kesin | 05 |
| Kendi viskini damıtma | Kesin | 05 |
| Kendi malzemeni üretme (bahçe, kümes) | Sonra | 05 |
| Aranma panosu ve şerif ilişkisi | Kesin | 06 |
| Haydut soygunları | Kesin | 06 |
| Otelde saklanan kaçak | Nadir | 06 |
| Kavgalar | Nadir | 06 |
| Araştırma ağacı + kanun/kaçak karar ağacı | Kesin | 07 |
| Gün-gece döngüsü | Kesin | 08 |
| Tren olayları | Kesin | 08 |
| Hava olayları | Kesin | 08 |
| Gezgin tüccar | Kesin | 08 |
| Piyano ve sahne | Kesin | 08 |
| Etkinlikler (panayır, rodeo vb.) | Kesin | 08 |
| Düellolar | Belki | 08 |
| Kasaba gazetesi | Belki | 08 |
| Arkadaşla oynama / rakip salon | Belki (asenkron, sonra) | 08 |

Oyunda **olmayacak** olanlar: kasabanın salonla birlikte büyümesi, altına hücum dalgaları, posta arabası siparişleri.

## Açık kararlar

Bu konular henüz karara bağlanmadı. Uygulama sırasında varsayım yapılmamalı, ekip karar vermeli.

- **Ekran yönü:** dikey mi yatay mı.
- **Para kazanma modeli:** ücretsiz + uygulama içi satın alma + ödüllü reklam önerildi, kesinleşmedi.
- **Karakter modelleri:** pixel2voxel aracına önden+yandan görünüm birleştirme modu eklemek mi, yoksa MagicaVoxel ile elle modellemek mi.
- **Düello, gazete, ganimet duvarı:** eklenip eklenmeyeceği.
- **Arkadaşla oynama modunun** biçimi (ziyaret, hediye, sıralama, rakip salon).
- Oyunun kalıcı adı.

## İlk somut hedef (prototip)

Kaba şekillerle (ProBuilder) kurulmuş tek odalı bir salonda: bir müşteri gelir, masaya oturur, sipariş verir; bir çalışan siparişi hazırlayıp servis eder; müşteri öder; oyuncu kazandığı parayla yeni bir masa satın alıp yerleştirir. Bu döngü eğlenceliyse geri kalan sistemler üzerine kurulur.
