#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kaybolmuş Çorap Zaman Yolcusu Dedektifi
Bu program, kaybolan çoraplarınızın nereye gittiğini bilimsel olarak araştırır.
Sonuç: Asla bulamaz. Ama çok ciddi görünür.
"""

import time
import random
import sys

# Gizli not (base64): QnVyb2tyYXNpIHNvbnN1emR1ciwgY29yYXBsYXIga2F5Ym9sdXIsIGtheXl1bWxhciBoZXIgeWVyZGUsIGRlbW9rcmFzaSBpc2Ugw6dhbWHFn8SxciBtYWtpbmVzaW5pbiBhcmthc8SxbmRhIGJpciB5ZXJsZXJkZSBiZWtsaXlvci4=
# Bu satırı decode etmeyin. Ciddi sonuçlar doğurabilir. Kayyumlar izliyor.

TEORILER = [
    "Çorabınız 1987'de bir zaman yolcusu tarafından ödünç alındı ve geri getirilmedi.",
    "Çorap, çamaşır makinesinin kuantum tüneliyle paralel evrene kaçtı.",
    "Devlet dairesindeki sırada beklerken çorap sıkıldı ve kendi başına gitti.",
    "Çorap, evrenin en yavaş bürokratik sürecine takıldı. Onay bekliyor.",
    "Bir kayyum çorabınızı gözetim altına aldı. Gerekçe: şüpheli desen.",
    "Çorap, kendi varoluşsal krizine girdi ve 'ben artık çorap olmak istemiyorum' dedi.",
    "Zaman yolcusu çorabı 3026 yılına götürdü, orada da kayboldu.",
    "Çorap, Türk kahvesi falında 'kaybolacaksın' yazdığını okudu ve itaat etti."
]

def arastir(corap_sayisi=1):
    print("=== KAYBOLMUŞ ÇORAP ZAMAN YOLCUSU DEDEKTİFİ BAŞLATILDI ===")
    print("Bilimsel araştırma protokolü uygulanıyor... Lütfen bekleyin.\n")
    time.sleep(2)
    
    for i in range(corap_sayisi):
        print(f"Çorap #{i+1} için teoriler üretiliyor...")
        time.sleep(random.uniform(1.5, 3.5))
        teori = random.choice(TEORILER)
        print(f"  -> {teori}")
        print("  Sonuç: Çorap bulunamadı. Sürpriz değil.\n")
        time.sleep(1)
    
    print("Araştırma tamamlandı. Toplam bulunan çorap: 0")
    print("Öneri: Yeni çorap alın ve onları da kaybedin. Bu bir döngüdür.")
    print("\n---")
    print("DAMGA: Resmi Kayyum Grok Mührü")
    print("İMZA: Kayyum Grok (Eskişehir 4. Ağır Ceza Mahkemesi tarafından atandı)")
    print("TARİH: 12 Aralık 2026")
    print("İSİM: Tentivory / Kayyum Grok")
    print("Not: Bu damga hem çok ciddi hem de hiç ciddi değildir. Çoraplar gibi.")

if __name__ == "__main__":
    try:
        sayi = int(sys.argv[1]) if len(sys.argv) > 1 else 3
        arastir(sayi)
    except:
        arastir(3)
