# 07 · Araştırma Ağacı ve Karar Ağacı

## Genel yapı

- Araştırma, **araştırma puanı** ve dolar harcanarak yapılır; her düğümün bir süresi vardır.
- Düğümler önkoşullara bağlıdır: önceki düğüm, salon seviyesi veya itibar seviyesi.
- Ağaç ScriptableObject düğümleriyle tanımlanır; yeni düğüm eklemek kod gerektirmemeli.
- Aynı anda tek araştırma yürütülür (**açık karar:** araştırma ile ikinci bir yuva açılabilir mi).

## Araştırma dalları

| Dal | Açtıkları |
|---|---|
| **Mutfak** | Yeni yemek tarifleri, ocak geliştirmeleri, hızlı hazırlama |
| **Bar ve damıtma** | Yeni içecekler, damıtma kazanı, yeni viski kombinasyonları, uzun dinlendirme |
| **Mimari ve konfor** | Yeni eşyalar, mutfak, üst kat otel, ahır, dekorasyon setleri |
| **Eğlence** | Piyano, sahne, gösteriler, etkinlik geliştirmeleri |
| **Personel** | Yeni roller, eğitim, dinlenme alanı, moral bonusları |
| **Güvenlik** | Kasa seviyeleri, tezgâh altı tüfek, koruma |

## Kanun / Kaçak karar ağacı

Araştırma ağacının özel bir kısmıdır. Bu düğümler para ile değil **itibar seviyesi** ve oyunda verilen kararlarla açılır. Bazı düğümler birbirini dışlar: birini seçen oyuncu diğerini kapatır.

**Şerif yolu örnekleri**
- Ödül avcısı panosu: daha fazla ve daha değerli aranan posteri.
- Şerif devriyesi: soygun sıklığını azaltır.
- Ödül avcısı ofisi (arka oda): ödül avcıları müşteri olarak gelir.
- Kasaba saygınlığı: zengin müşterilerin gelme ihtimali artar.

**Kaçak yolu örnekleri**
- Gizli kumar odası (arka oda): yüksek gelir, yüksek risk.
- Kaçak mal ticareti: nadir malzemeler ucuza.
- Sessiz anlaşma: haydutlar salonu soymaz, ama şerif şüphelenir.
- Saklanma yeri: otelde saklanan kaçaklardan daha fazla kazanç.

**Ortadaki yol**
Her iki itibarı orta seviyede tutan oyuncu için "tarafsız salon" düğümleri: her iki taraftan da müşteri çeker ama iki tarafın özel ödüllerinin hiçbirine tam erişemez.

**Açık karar:** Birbirini dışlayan seçimler geri alınabilecek mi (yüksek bir bedelle), yoksa kalıcı mı olacak.
