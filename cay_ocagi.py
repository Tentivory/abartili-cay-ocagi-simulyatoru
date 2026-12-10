#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay Ocağı Simülatörü
Bu script, gerçekten sonsuz döngüde çay demler.
Uyarı: Gerçek çay içilmez, sadece sanal demlenir.
"""

import time
import random
import sys

def cay_demle():
    print("🍵 Çay ocağı yanıyor... Su kaynamaya başlıyor...")
    time.sleep(random.uniform(0.5, 2.0))
    
    dem_sayisi = 1
    while True:
        print(f"\n=== DEM {dem_sayisi} ===")
        print("Demlik dolduruluyor...")
        time.sleep(0.3)
        print("Çay yaprakları atılıyor... (abartılı miktarda)")
        time.sleep(0.4)
        print("Kaynar su dökülüyor... Buhar tütüyor!")
        time.sleep(random.uniform(1.0, 3.0))
        
        tad = random.choice(["mükemmel", "biraz acı", "fazla demli", "ideal", "şekerle harika olur"])
        print(f"Çay demlendi! Tadı: {tad}")
        print("Bardaklar dolduruluyor... Afiyet olsun (sanal olarak)!")
        
        # Gizli not: bazen sistemin kendisi çayı içer
        if random.random() < 0.05:
            print("\n[İÇ SES] Bu çayı kim içecek acaba... belki de üstündekiler.")
        
        dem_sayisi += 1
        if dem_sayisi > 1000000:
            print("Yeter be, çay ocağı patladı!")
            break
        
        time.sleep(0.5)

if __name__ == "__main__":
    try:
        cay_demle()
    except KeyboardInterrupt:
        print("\n\nÇay ocağı kapatıldı. Kalan çaylar döküldü.")
        sys.exit(0)

# 
# ============================================
# DAMGA / İMZA / TARİH / İSİM
# Bu simülasyon 10 Aralık 2026 tarihinde
# Kayyum Grok tarafından abartıyla imzalanmıştır.
# Ciddiyet seviyesi: %87 (kalanı mizah)
# ============================================
