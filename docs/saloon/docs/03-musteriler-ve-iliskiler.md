# 03 · Müşteriler ve İlişkiler

## Müşteri tipleri

Her müşteri tipinin bütçesi, tercih ettiği yiyecek-içecek, sabrı ve geldiği saatler farklıdır. Tipler ScriptableObject ile tanımlanır.

| Tip | Ne zaman gelir | Özellik |
|---|---|---|
| Çiftçi | Gündüz | Az harcar, yemek ister, sabırlı |
| Yolcu | Tren saatleri | Acele eder, otelde kalabilir |
| Kovboy | Akşam ve gece | Viski içer, ilişki kurulabilir, kavgaya meyilli |
| Kumarbaz | Gece | Çok harcar, sorun çıkarabilir |
| Kanun adamı | Değişken | Şerif itibarını etkiler |
| Kaçak | Gece | Aranma panosuyla bağlantılı (bkz. 06) |
| Zengin yolcu | Salon seviyesi yükseldikçe | Çok harcar, yüksek kalite ve temizlik ister |

## Müşteri davranışı

1. Salona girer, boş yer arar (masa, bar tezgâhı). Yer yoksa bir süre bekler, sabrı biterse gider.
2. Menüden bütçesine ve zevkine göre sipariş verir.
3. Servis edilir, yer, içer.
4. Öder ve memnuniyetine göre bahşiş bırakır.
5. Bazıları otelde oda tutar, atını ahıra bırakır, piyanoyu dinlemek için kalır.

## Memnuniyet

Memnuniyet 0-100 arası hesaplanır. Etkenler: bekleme süresi, ürün kalitesi, temizlik, oturma konforu, dekorasyon, eğlence. Ağırlıklar müşteri tipine göre değişir (örneğin zengin yolcu temizliğe, kovboy viski kalitesine daha çok önem verir).

Memnuniyet bahşişi, ünü ve ilişki puanını etkiler. Çok memnun olmayan müşteri salonun ününe küçük bir eksi yazar.

## Kovboylarla ilişkiler

Bazı kovboylar **isimli** karakterlerdir: kendi adları, görünüşleri ve kişilikleri vardır, düzenli olarak salona gelirler.

- Her isimli kovboyun oyuncuyla 0-100 arası bir **ilişki puanı** vardır.
- İlişki şu yollarla ilerler: iyi servis, sevdiği içeceği menüde bulmak, ona özel iyilik yapmak (olay kararlarıyla), salonun kanun/kaçak yönelimi onun yanında olmak.
- İlişki seviyeleri: Yabancı → Tanıdık → Müdavim → Dost → Sırdaş.
- Her seviye bir ödül açar: indirimli malzeme, nadir tarif, soygunda yardıma koşma, aranan kişiler hakkında ipucu, özel dekorasyon eşyası.
- Kovboyların kendi yönelimleri vardır: bazıları kanuna yakın, bazıları kaçaklara. Oyuncunun kararları bir kovboyla ilişkiyi geliştirirken diğeriyle bozabilir.

## Düzenli müşteri hikâyeleri (nadir)

İsimli kovboylardan bazılarının ilişki ilerledikçe açılan küçük hikâye zincirleri vardır (kaybolan atını bulmak, eski bir düşmanının kasabaya gelmesi gibi). Bunlar **seyrek** tetiklenir, her biri birkaç karar adımından oluşur ve sonunda özel bir ödül verir.

## Efsanevi misafirler (nadir)

Çok seyrek gelen ünlü karakterler: tanınmış bir silahşor, gezgin bir hikâyeci, ünlü bir şarkıcı gibi. Belirli koşullarda (salon seviyesi, ün, belirli eşyalar) gelme ihtimalleri doğar. İstekleri yüksektir; memnun kalırlarsa büyük ün ve özel ödül bırakırlar.
