#!/usr/init/env python3
# -*- coding: utf-8 -*-

import os
import sys
import datetime
from PIL import Image
from PIL.ExifTags import TAGS

def gercek_zamanli_adli_analiz(dosya_yolu):
    if not os.path.exists(dosya_yolu):
        print(f"❌ Hata: '{dosya_yolu}' dosyası bulunamadı! İsmi veya yolu doğru yazdığınızdan emin olun, efendim.")
        return

    dosya_adi = os.path.basename(dosya_yolu)
    
    # Adım 1: Dosyanın sisteme kaydedildiği (indirildiği) anı alıyoruz
    indirilme_zamani = datetime.datetime.fromtimestamp(os.path.getctime(dosya_yolu))
    
    # Adım 2: Görselin EXIF verilerini inceliyoruz
    orijinal_cekilme_str = None
    try:
        gorsel = Image.open(dosya_yolu)
        exif_verisi = gorsel._getexif()
        
        if exif_verisi:
            for etiket, deger in exif_verisi.items():
                etiket_adi = TAGS.get(etiket, etiket)
                if etiket_adi in ['DateTimeOriginal', 'DateTime', 'DateTimeDigitized']:
                    orijinal_cekilme_str = deger
                    break
    except Exception as e:
        print(f"⚠️ Görsel okunurken bir hata oluştu, efendim: {e}")

    print("🕵️‍♂️ --- DİJİTAL DELİL / ADLİ SİBER ANALİZ RAPORU --- 🕵️‍♂️\n")
    print(f"📁 Dosya Adı        : {dosya_adi}")
    print(f"📥 İndirilme Tarihi  : {indirilme_zamani.strftime('%Y-%m-%d %H:%M:%S')}")
    
    if orijinal_cekilme_str:
        try:
            gercek_cekilme_zamani = datetime.datetime.strptime(orijinal_cekilme_str, "%Y:%m:%d %H:%M:%S")
        except ValueError:
            print("❌ HATA: EXIF tarihi okunamayan bir formatta.")
            return

        print(f"📸 Gerçek Çekim (EXIF): {gercek_cekilme_zamani.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 50)
        
        zaman_farki = abs((indirilme_zamani - gercek_cekilme_zamani).total_seconds())
        
        # 10 dakikadan (600 saniye) uzun farklar şüpheli kabul edilir
        if zaman_farki > 600:
            fark_gun = int(zaman_farki // 86400)
            fark_saat = int((zaman_farki % 86400) // 3600)
            fark_dakika = int((zaman_farki % 3600) // 60)
            
            print("🚨 YALAN TESPİT EDİLDİ! 🚨")
            print("⚠️ Bu fotoğraf anlık değil; galeriden veya arşivden seçilip gönderilmiş.")
            print(f"⏳ Zaman Uçurumu    : {fark_gun} gün, {fark_saat} saat, {fark_dakika} dakika önce çekilmiş.")
        else:
            print("✅ DOĞRULANDI: Fotoğraf taze ve anlık olarak gönderilmiş.")
    else:
        print("-" * 50)
        print("❌ HATA: Görselin içinde ham çekim tarihi (EXIF) bulunamadı.")
        print("💡 İpucu: Karşı taraf fotoğrafı Telegram üzerinden sıkıştırarak veya ekran görüntüsü olarak gönderdiyse EXIF verileri silinmiş olabilir. 'Dosya/Belge' olarak göndermesini isteyin.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python3 exif_detector.py <gorsel_yolu>")
    else:
        gercek_zamanli_adli_analiz(sys.argv[1])
