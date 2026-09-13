#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import datetime
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def derece_donusturucu(deger):
    # GPS koordinatlarını ondalık dereceye çeviren yardımcı fonksiyon
    d = float(deger[0])
    m = float(deger[1])
    s = float(deger[2])
    return d + (m / 60.0) + (s / 3600.0)

def gercek_zamanli_adli_analiz(dosya_yolu):
    if not os.path.exists(dosya_yolu):
        print(f"❌ Hata: '{dosya_yolu}' dosyası bulunamadı, efendim.")
        return

    dosya_adi = os.path.basename(dosya_yolu)
    indirilme_zamani = datetime.datetime.fromtimestamp(os.path.getctime(dosya_yolu))
    
    orijinal_cekilme_str = None
    gps_bilgileri = None

    try:
        gorsel = Image.open(dosya_yolu)
        exif_verisi = gorsel._getexif()
        
        if exif_verisi:
            for etiket, deger in exif_verisi.items():
                etiket_adi = TAGS.get(etiket, etiket)
                if etiket_adi in ['DateTimeOriginal', 'DateTime', 'DateTimeDigitized']:
                    orijinal_cekilme_str = deger
                elif etiket_adi == 'GPSInfo':
                    gps_bilgileri = {}
                    for t in deger:
                        sub_tag = GPSTAGS.get(t, t)
                        gps_bilgileri[sub_tag] = deger[t]
    except Exception as e:
        print(f"⚠️ Görsel okunurken bir hata oluştu, efendim: {e}")

    print("🕵️‍♂️ --- GELİŞMİŞ DİJİTAL ADLİ BİLİŞİM RAPORU --- 🕵️‍♂️\n")
    print(f"📁 Dosya Adı        : {dosya_adi}")
    print(f"📥 İndirilme Tarihi  : {indirilme_zamani.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Tarih ve zaman analizi
    if orijinal_cekilme_str:
        try:
            gercek_cekilme_zamani = datetime.datetime.strptime(orijinal_cekilme_str, "%Y:%m:%d %H:%M:%S")
            print(f"📸 Gerçek Çekim (EXIF): {gercek_cekilme_zamani.strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 50)
            
            zaman_farki = abs((indirilme_zamani - gercek_cekilme_zamani).total_seconds())
            if zaman_farki > 600:
                print("🚨 YALAN TESPİT EDİLDİ! (Arşivden / Galeriden Gönderilmiş)")
                fark_gun = int(zaman_farki // 86400)
                fark_saat = int((zaman_farki % 86400) // 3600)
                fark_dakika = int((zaman_farki % 3600) // 60)
                print(f"⏳ Zaman Uçurumu    : {fark_gun} gün, {fark_saat} saat, {fark_dakika} dakika önce çekilmiş.")
            else:
                print("✅ DOĞRULANDI: Fotoğraf taze ve anlık olarak gönderilmiş.")
        except ValueError:
            print("❌ EXIF tarihi okunamayan formatta.")
    else:
        print("-" * 50)
        print("❌ HATA: Ham çekim tarihi (EXIF) bulunamadı (Sıkıştırılmış medya veya ekran görüntüsü).")

    # GPS Konum Analizi
    if gps_bilgileri:
        try:
            lat = derece_donusturucu(gps_bilgileri['GPSLatitude'])
            lat_ref = gps_bilgileri['GPSLatitudeRef']
            lon = derece_donusturucu(gps_bilgileri['GPSLongitude'])
            lon_ref = gps_bilgileri['GPSLongitudeRef']
            
            if lat_ref != 'N':
                lat = -lat
            if lon_ref != 'E':
                lon = -lon
                
            print("\n📍 --- COĞRAFİ KONUM (GPS) BİLGİSİ --- 📍")
            print(f"🌐 Koordinatlar     : {lat:.6f}, {lon:.6f}")
            print(f"🗺️ Google Maps Linki : https://www.google.com/maps?q={lat},{lon}")
        except KeyError:
            print("\n📍 GPS Verisi eksik veya okunamadı.")
    else:
        print("\n📍 Konum Bilgisi: Fotoğrafta GPS koordinatları yer almıyor (Gizlilik amacıyla silinmiş olabilir).")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python3 exif_detector.py <gorsel_yolu>")
    else:
        gercek_zamanli_adli_analiz(sys.argv[1])
