# 06 · Kanun ve Kaçaklar

Oyunun kimliğini belirleyen sistem. Oyuncu kanunun yanında, kaçakların yanında ya da ikisinin arasında dengede durabilir; her yolun avantajı ve riski vardır.

## İki itibar

- **Şerif itibarı** (0-100) ve **Kaçak itibarı** (0-100) ayrı ayrı tutulur.
- Bunlar birbirine zıt değildir ama çoğu karar birini artırırken diğerini düşürür.
- İtibar seviyeleri karar ağacındaki dalları açar (bkz. 07) ve olayların sıklığını değiştirir.

| | Yüksek şerif itibarı | Yüksek kaçak itibarı |
|---|---|---|
| Soygunlar | Şerif yardıma gelir | Soygunlar seyrekleşir |
| Kazanç | Ödül paraları, kanun adamı müşteriler | Yüksek bahşiş, nadir eşya ve tarifler |
| Risk | Kaçaklar kin tutar, soygun saldırganlaşır | Şerif baskını, ceza, el koyma |

## Aranma panosu

- Salonda bir aranma panosu bulunur; üzerinde 3-5 aranan kişinin posteri olur.
- Her posterde isim, görünüş (voxel portre), suç, ödül miktarı ve tehlike seviyesi yazar.
- Posterler belirli aralıklarla yenilenir.
- Panodaki kişiler zaman zaman salona müşteri olarak gelir. Oyuncu onları posterle karşılaştırarak fark edebilir; bazı çalışan özellikleri (dedikoducu) ve ilişkiler bunu kolaylaştırır.

## Aranan biri geldiğinde: oyuncunun kararı

Aranan kişi tanındığında kısa bir karar penceresi açılır:

| Seçenek | Sonuç |
|---|---|
| **Şerife haber ver** | Ödül parası, şerif itibarı artar, kaçak itibarı düşer. Kaçak yakalanırken küçük bir arbede çıkabilir. |
| **Görmezden gel ve servis et** | Yüksek bahşiş, kaçak itibarı biraz artar. Şerif sonradan öğrenirse şerif itibarı düşer. |
| **Kaçmasına yardım et** | Kaçak itibarı çok artar, nadir eşya veya tarif ödülü. Şerif itibarı düşer, baskın riski doğar. |

Karar sonuçları isimli kovboyların ilişkilerini de etkiler (bkz. 03).

## Otelde saklanan kaçak (nadir)

Çok seyrek olarak bir kaçak otel odası tutar ve saklanır. Oyuncu bunu fark edebilir veya bir çalışan haber verebilir. Seçenekler: şerife teslim etmek, saklamaya devam etmek (her gün para öder ama baskın riski artar) ya da kapıya koymak.

## Haydut soygunları

- Haydutlar belirli aralıklarla salonu soymaya gelir. Sıklık; salonun zenginliği, kaçak itibarı ve şerif itibarına bağlıdır.
- Soygun sırasında kasadaki paranın bir kısmı, eşyalar ve müşteri memnuniyeti risk altındadır.
- Savunma unsurları:
  - **Kasa:** Çalınabilecek para miktarını sınırlar; seviyesi yükseldikçe korur.
  - **Tezgâh altı tüfek:** Barmenin direnme şansını artırır.
  - **Koruma çalışanı:** Soygunu püskürtme şansı (bkz. 02).
  - **Şerif:** Şerif itibarı yüksekse yardıma gelir.
  - **Dost kovboylar:** İlişkisi yüksek kovboylar salondaysa yardım eder.
- Soygun sonrası kir, kırık eşya ve çalışan moral kaybı olur (bkz. 02, 04).
- Püskürtülen soygun ün kazandırır; yakalanan haydutun posteri varsa ödül parası gelir.
- **Açık karar:** Soygun anı otomatik mi çözülecek, yoksa oyuncunun hızlı bir karar veya dokunma etkileşimi mi olacak.

## Kavgalar (nadir)

- Sarhoş kovboylar veya kumarbazlar arasında seyrek olarak kavga çıkar.
- Oyuncu seçimi: korumaya ayırmasını söylemek, kavgacıları dışarı attırmak ya da (kaçak yolundaysa) iddia almak.
- Kavga eşya kırar, kir üretir, yakındaki müşterilerin memnuniyetini düşürür.
