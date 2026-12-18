# EXIF Forensics Tool

Görsellerin EXIF meta verisini okuyarak **çekim zamanı** ile **dosyanın bilgisayardaki zaman damgası** arasındaki farkı karşılaştıran ve varsa **GPS konumunu** çıkaran küçük bir Python komut satırı aracı.

## Ne yapar?

- Dosyanın sistemdeki zaman damgasını (`os.path.getctime`) "İndirilme Tarihi" olarak gösterir. *(Linux'ta bu değer dosyanın oluşturulma değil, meta veri değişim zamanıdır.)*
- EXIF içindeki `DateTimeOriginal`, `DateTime` veya `DateTimeDigitized` etiketinden gerçek çekim zamanını okur.
- İki zaman arasındaki mutlak fark **600 saniyeden (10 dakika)** fazlaysa fotoğrafın arşivden/galeriden gönderildiğini belirten uyarı verir ve farkı gün/saat/dakika olarak yazar; 10 dakika veya daha azsa fotoğrafı "taze" olarak doğrular.
- EXIF'te `GPSInfo` varsa koordinatları derece/dakika/saniye biçiminden ondalık dereceye çevirir, Güney/Batı yönleri için işareti düzeltir ve bir Google Maps bağlantısı üretir.
- EXIF tarihi yoksa (sıkıştırılmış medya, ekran görüntüsü vb.) veya GPS bilgisi yoksa bunu açıkça bildirir.

## Gereksinimler

- Python 3
- [Pillow](https://pypi.org/project/Pillow/)

```bash
pip install Pillow
```

## Kullanım

```bash
python3 exif_detector.py <dosya>
```

Dosya yolu verilmezse betik kullanım satırını yazdırır:

```
Kullanım: python3 exif_detector.py <gorsel_yolu>
```

## Örnek çıktılar

Aşağıdaki çıktılar betik gerçekten çalıştırılarak, örnek olarak üretilmiş test görselleriyle alınmıştır.

**GPS bilgisi olan bir fotoğraf:**

```
🕵️‍♂️ --- GELİŞMİŞ DİJİTAL ADLİ BİLİŞİM RAPORU --- 🕵️‍♂️

📁 Dosya Adı        : anlik_fotograf.jpg
📥 İndirilme Tarihi  : 2026-12-18 10:34:27
📸 Gerçek Çekim (EXIF): 2026-12-18 10:15:30
--------------------------------------------------
🚨 YALAN TESPİT EDİLDİ! (Arşivden / Galeriden Gönderilmiş)
⏳ Zaman Uçurumu    : 0 gün, 0 saat, 18 dakika önce çekilmiş.

📍 --- COĞRAFİ KONUM (GPS) BİLGİSİ --- 📍
🌐 Koordinatlar     : 37.870000, 32.485000
🗺️ Google Maps Linki : https://www.google.com/maps?q=37.87,32.485
```

**Daha eski tarihli, GPS bilgisi olmayan bir fotoğraf:**

```
🕵️‍♂️ --- GELİŞMİŞ DİJİTAL ADLİ BİLİŞİM RAPORU --- 🕵️‍♂️

📁 Dosya Adı        : galeriden_gonderilen.jpg
📥 İndirilme Tarihi  : 2026-12-18 10:34:27
📸 Gerçek Çekim (EXIF): 2026-11-02 18:40:05
--------------------------------------------------
🚨 YALAN TESPİT EDİLDİ! (Arşivden / Galeriden Gönderilmiş)
⏳ Zaman Uçurumu    : 45 gün, 15 saat, 54 dakika önce çekilmiş.

📍 Konum Bilgisi: Fotoğrafta GPS koordinatları yer almıyor (Gizlilik amacıyla silinmiş olabilir).
```

**EXIF verisi olmayan bir görsel (ör. ekran görüntüsü):**

```
🕵️‍♂️ --- GELİŞMİŞ DİJİTAL ADLİ BİLİŞİM RAPORU --- 🕵️‍♂️

📁 Dosya Adı        : ekran_goruntusu.png
📥 İndirilme Tarihi  : 2026-12-18 10:34:27
--------------------------------------------------
❌ HATA: Ham çekim tarihi (EXIF) bulunamadı (Sıkıştırılmış medya veya ekran görüntüsü).

📍 Konum Bilgisi: Fotoğrafta GPS koordinatları yer almıyor (Gizlilik amacıyla silinmiş olabilir).
```

**Dosya bulunamazsa:**

```
❌ Hata: 'yok.jpg' dosyası bulunamadı, efendim.
```

## Notlar

- WhatsApp, Telegram gibi mesajlaşma uygulamaları ve sosyal medya platformları görselleri genellikle yeniden sıkıştırır ve EXIF verisini siler; bu tür dosyalarda çekim tarihi ve GPS bilgisi bulunmayabilir.
- Sonuçlar yalnızca dosyadaki meta veriye dayanır; meta veri değiştirilebilir olduğu için tek başına kesin kanıt olarak değerlendirilmemelidir.
