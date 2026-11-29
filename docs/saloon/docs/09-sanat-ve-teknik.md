# 09 · Sanat ve Teknik

## Görsel stil

- Pixel art çizimler, voxel 3D modellere dönüştürülür.
- Tüm modeller **ortak bir renk paletini** kullanır; böylece görsel tutarlılık sağlanır ve hepsi tek bir materyal ve dokuyla çizilir.
- Kamera: yukarıdan çapraz bakan, kaydırılabilir, yakınlaştırılabilir ve döndürülebilir.

## Sanat hattı

1. **Çizim:** Gemini ile pixel art üretilir. Prompt'a eklenenler: düz tek renk arka plan (örn. saf macenta), tek nesne ve ortalanmış, sınırlı renk paleti, kenar yumuşatması yok, önden düz görünüm.
2. **Temizleme ve dönüştürme:** `Tools/pixel2voxel.py` ile:
   ```
   python Tools/pixel2voxel.py all gemini_gorseller -o cikti --palette Tools/palet.hex
   ```
   Yuvarlak nesnelerde `--inflate`, yassı nesnelerde `--depth N` kullanılır.
3. **Unity'ye aktarma:** `.obj`, `.mtl` ve `palet.png` birlikte `Assets/_Project/Art/Models/` altına alınır.
   palet.png ayarları: **Filter Mode: Point**, **Compression: None**, **Generate Mip Maps: kapalı**.
4. Ölçek: 16 voxel = 1 Unity birimi (1 metre). Pivot modelin tabanının ortasındadır.

Ortak palet `Tools/palet.hex` dosyasında tutulur. Palete renk eklemek tüm ekibin ortak kararıdır.

**Açık karar:** Karakter modelleri (araca önden+yandan görünüm modu eklemek ya da MagicaVoxel ile elle modellemek).

## Teknik altyapı

- Unity 6.3 LTS, URP (Universal 3D şablonu)
- Giriş: Input System (dokunma, kaydırma, iki parmakla yakınlaştırma)
- Yol bulma: AI Navigation, oyun içinde yeniden hesaplanan NavMesh (NavMeshSurface)
- Kamera: Cinemachine
- Prototip geometri: ProBuilder
- Kayıt: JSON (Newtonsoft Json), cihazda yerel dosya
- Diller: Localization paketi, Türkçe ve İngilizce
- Animasyon ve arayüz hareketleri: DOTween
- Arayüz: uGUI (Canvas) + TextMeshPro

Daha sonra eklenecekler: Mobile Notifications, In-App Purchasing ve reklam (para kazanma modeli kesinleşince), Addressables, analitik.

## Kayıt sistemi

Kaydedilenler: salon yerleşimi, eşyalar ve seviyeleri, stok, çalışanlar (beceri, özellik, moral), ilişkiler, itibarlar, araştırma durumu, damıtma fıçıları, oyun zamanı ve son çıkış zamanı (çevrimdışı ilerleme için, bkz. 01).
Kayıt otomatik yapılır: belirli aralıklarla, önemli işlemlerden sonra ve uygulama arka plana alındığında.

## Performans hedefleri

- Orta seviye Android telefonlarda sabit 30 FPS, iyi cihazlarda 60 FPS.
- Tek paylaşılan materyal ile düşük draw call.
- Greedy meshing ile düşük üçgen sayısı.
- Aydınlatma mümkün olduğunca basit; gece atmosferi az sayıda ışık ve renk ayarıyla sağlanır.
- Müşteri ve efektler için object pooling.

## Ekip çalışması

- Git + GitHub, büyük dosyalar Git LFS ile.
- İki kişi aynı anda aynı sahneyi düzenlemez; işler prefab'lara bölünür.
- Her özellik ayrı branch, Pull Request ile birleştirme; deneyimli geliştirici PR'ları gözden geçirir.
- Unity sürümü iki bilgisayarda birebir aynıdır.
