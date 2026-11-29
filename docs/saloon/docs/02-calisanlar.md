# 02 · Çalışanlar

Oyuncu görünmediği için salondaki tüm işi çalışanlar yapar. Çalışan yapay zekâsı oyunun kalbidir: iyi çalışmazsa oyun kötü hissettirir.

## Roller

| Rol | Görevleri |
|---|---|
| **Barmen** | İçecek hazırlar, bar tezgâhındaki müşterilere servis yapar |
| **Aşçı** | Mutfakta yemek hazırlar |
| **Garson** | Sipariş alır, masalara servis yapar, boş tabak toplar |
| **Temizlikçi** | Masaları siler, kırıkları ve kiri temizler (bkz. 04) |
| **Koruma** | Kavgaları ayırır, soygunlarda savunma yapar (bkz. 06) |
| **Seyis** | Ahırdaki atlarla ilgilenir (bkz. 04) |
| **Oda görevlisi** | Otel odalarını hazırlar (bkz. 04) |
| **Müzisyen / Sahne sanatçısı** | Piyano çalar, gösteri yapar (bkz. 08) |
| **Damıtıcı** | Viski üretimini yürütür (bkz. 05) |

Roller seviye ve araştırma ile açılır. Başlangıçta yalnızca garson ve barmen vardır; küçük salonda bir kişi birden fazla rolü üstlenebilir.

## Görev sistemi

- Salondaki işler bir **görev kuyruğuna** düşer (sipariş al, içki hazırla, servis et, masa sil...).
- Her çalışan rolüne uygun görevleri öncelik sırasına göre alır.
- Oyuncu her çalışan için görev önceliklerini değiştirebilir (örneğin bir garsona "önce temizlik" demek).
- Çalışanlar NavMesh ile hareket eder. Oyuncu mekânı yeniden düzenlediğinde NavMesh oyun içinde yeniden hesaplanır.
- **Açık karar:** Çalışma saatleri/vardiya sistemi olacak mı, yoksa çalışanlar hep mi çalışacak.

## İşe alma

- Salonun ilan panosundan aday listesi görülür; adaylar belirli aralıklarla yenilenir.
- Her adayın rolü, beceri seviyesi, özellikleri ve maaş beklentisi görünür.
- Becerisi yüksek ve iyi özellikli çalışanlar daha pahalıdır.

## Beceri ve eğitim

- Her çalışanın rolüyle ilgili bir beceri seviyesi vardır (hız ve kalite).
- Beceri, çalıştıkça yavaşça ve eğitimle (dolar karşılığı) hızlıca artar.

## Özellikler (traits)

Her çalışanın 1-2 özelliği vardır. Özellikler artı ve eksiyi birlikte taşımalıdır ki seçim ilginç olsun. Örnekler:

| Özellik | Etki |
|---|---|
| Hızlı ama sakar | Hızlı çalışır, ara sıra bardak kırar |
| Güler yüzlü | Müşteri memnuniyetini artırır |
| Tembel | Yavaş, ama az maaş ister |
| Eski kanun kaçağı | Kaçaklarla ilişkiyi kolaylaştırır, şerif şüphelenir |
| Eski asker | Koruma olarak çok iyi |
| Dedikoducu | Aranan kişileri erken fark eder, bazen sır kaçırır |
| Viski tutkunu | Damıtmada usta, bazen stoktan içer |

Özellik listesi ScriptableObject olarak tanımlanır ve genişletilebilir.

## Moral

- Her çalışanın 0-100 arası bir morali vardır.
- Morali **düşüren** etkenler: uzun ve yoğun çalışma, düşük maaş, kirli salon, kavgalar ve soygunlar, dinlenme alanının olmaması.
- Morali **artıran** etkenler: zam, dinlenme odası, iyi giden günler, salonun ün kazanması, etkinlikler.
- Düşük moral: yavaşlama, hata yapma, kaba davranma; çok düşük morale uzun süre kalınırsa istifa.
- Yüksek moral: hız ve kalite bonusu, sadakat (rakip teklifleri reddetme gibi ileriki içerikler için).

## Maaş

- Maaşlar her oyun günü sonunda otomatik ödenir.
- Oyuncu zam yapabilir; zam morali artırır.
- Para yetmezse maaş ödenemez ve moral sert düşer.
- Çevrimdışı sürede maaş kesilmez; çevrimdışı kazanç zaten giderler düşülmüş gibi düşük tutulur.
