# CLAUDE.md

Bu dosya Claude Code'un her oturumda okuduğu proje rehberidir. Kısa tutulur; ayrıntılar `docs/` klasöründedir.

## Proje

Vahşi batı temalı, mobil (iOS + Android) bir salon/taverna işletme oyunu. Çalışma adı: **Saloon**.
Oyuncu ekranda görünmeyen bir patrondur; salonu yukarıdan yönetir, işleri çalışanlar yapar.
Görsel stil: pixel art çizimlerden üretilmiş voxel 3D modeller.

- Motor: **Unity 6.3 LTS**, **URP**, dil C#
- Ekip: 2 kişi. Biri deneyimli geliştirici, diğeri (çoğunlukla Claude Code ile çalışan) oyun geliştirmede yeni.

## Benimle nasıl çalışmalısın

- Yanıtları **Türkçe** ver. Kod, değişken ve dosya adları İngilizce olsun.
- Kullanıcı Unity'de yeni olabilir. Kod yazdıktan sonra Unity Editor'de yapılması gerekenleri (hangi nesneye hangi bileşen eklenecek, Inspector'da hangi alan doldurulacak) **adım adım** yaz.
- Bir özelliği yazmadan önce `docs/` içindeki ilgili tasarım dosyasını oku. Tasarımla çelişen ya da tasarımda olmayan bir karar gerekiyorsa **varsayım yapmadan sor**.
- Tasarım dosyasında "Açık karar" olarak işaretlenen konuları kendi başına karara bağlama.
- Uygulama sırasında tasarım değişirse ilgili `docs/` dosyasının güncellenmesini öner.
- Büyük işleri küçük, test edilebilir adımlara böl.

## Tasarım dokümanları (docs/)

| Dosya | Konu |
|---|---|
| `00-genel-bakis.md` | Vizyon, temel ilkeler, kapsam, açık kararlar |
| `01-cekirdek-dongu-ve-ekonomi.md` | Çekirdek döngü, para, ün, çevrimdışı ilerleme |
| `02-calisanlar.md` | Çalışan yapay zekâsı, görevler, özellikler, moral, maaş |
| `03-musteriler-ve-iliskiler.md` | Müşteri tipleri, memnuniyet, kovboy ilişkileri |
| `04-insa-ve-mimari.md` | İnşa modu, eşyalar, otel, ahır, temizlik |
| `05-menu-ve-uretim.md` | Tarifler, menü geliştirme, viski damıtma |
| `06-kanun-ve-kacaklar.md` | Aranma panosu, şerif/kaçak itibarı, soygun, kavga |
| `07-arastirma-agaci.md` | Araştırma dalları ve kanun/kaçak karar ağacı |
| `08-dunya-ve-olaylar.md` | Gün-gece, tren, hava, tüccar, etkinlikler, gazete |
| `09-sanat-ve-teknik.md` | Sanat hattı, voxel aracı, teknik altyapı, performans |

## Klasör yapısı

```
Assets/_Project/
  Scripts/
    Core/        (oyun döngüsü, zaman, servis yöneticileri)
    Customers/   Staff/   Building/   Economy/
    Law/         Research/   Events/   UI/   Save/
  Data/          (ScriptableObject varlıkları: tarifler, eşyalar, müşteri tipleri...)
  Prefabs/   Scenes/   Audio/
  Art/Models/   Art/Textures/   Art/Materials/
Tools/pixel2voxel.py   (pixel art -> voxel .obj aracı)
docs/                  (tasarım dokümanları)
```

Projeye ait her şey `Assets/_Project/` altında durur; Asset Store paketleri kendi klasörlerinde kalır.

## Kod kuralları

- Namespace: `Saloon.<Modül>` (örn. `Saloon.Staff`, `Saloon.Law`).
- Sınıf ve metotlar PascalCase; private alanlar `_camelCase`; Inspector alanları `[SerializeField] private`.
- **Tasarım verileri ScriptableObject olur** (tarif, eşya, müşteri tipi, araştırma düğümü, olay...). Fiyat ve süre gibi sayılar koda gömülmez; kullanıcı bunları editörde değiştirebilmeli.
- MonoBehaviour'lar ince tutulur; oyun mantığı mümkün olduğunca düz C# sınıflarında olur.
- Sistemler arası iletişim C# event'leri ile yapılır; sistemler birbirini doğrudan arayarak sıkı bağlanmaz.
- Mobil performans: `Update` içinde bellek ayırma, `Find`, `GetComponent` yok. Müşteri ve efekt gibi sık oluşan nesneler için object pooling kullan.
- Oyuncuya görünen **tüm metinler Localization tablolarından** gelir (Türkçe + İngilizce). Koda düz metin yazılmaz.

## Paketler

Input System (yeni giriş sistemi; eski Input sınıfını kullanma), AI Navigation (oyun içinde yeniden hesaplanan NavMesh), Cinemachine, ProBuilder, Newtonsoft Json, Localization, DOTween.
Yeni bir paket gerekiyorsa kendin ekleme; kullanıcıya hangi paketi neden kurması gerektiğini söyle.

## Unity'ye özel kurallar

- `.unity`, `.prefab`, `.asset` dosyalarını (YAML) **elle düzenleme**; bu değişiklikler editörde yapılır, nasıl yapılacağını kullanıcıya anlat.
- `Library/`, `Temp/`, `Logs/`, `UserSettings/` klasörlerine dokunma.
- `.meta` dosyalarını sen oluşturma veya silme; Unity yönetir. Bir dosyayı taşıman gerekirse kullanıcıdan editör içinde taşımasını iste.
- Derleme hatalarını görmek için Unity Editor log'unu okuyabilirsin:
  - Windows: `%LOCALAPPDATA%\Unity\Editor\Editor.log`
  - macOS: `~/Library/Logs/Unity/Editor.log`

## Git

- `main` her zaman çalışır durumdadır. Her özellik ayrı branch'te geliştirilir (`feature/aranma-panosu` gibi) ve Pull Request ile birleştirilir.
- Kullanıcı istemeden commit veya push yapma.
- Büyük dosyalar Git LFS ile takip edilir (.gitattributes'a bak).
