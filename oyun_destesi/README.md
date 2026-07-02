# Pişti (Kart Oyunu)

Python ve Tkinter ile geliştirilmiş, klasik Türk kart oyunu "Pişti"nin
grafik arayüzlü versiyonu.

## Özellikler

- 52 kartlık standart deste, karıştırma ve dağıtma
- Oyuncu ve masa (orta alan) yönetimi
- Aynı değerde kart / Vale ile toplama kuralları
- Pişti (üst üste aynı kart) tespiti ve ekstra puan
- Skor hesaplama (toplanan kartlar + pişti sayısı)
- Tkinter tabanlı görsel arayüz (kart sembolleri ile)

## Çalıştırma

```bash
cd oyuncu_destesi
python pisti_gui.py
```

## Proje Yapısı

```
oyuncu_destesi/
├── pisti_gui.py    # Tkinter arayüzü ve oyun akışı
├── masa.py           # Masa/tur mantığı, kart toplama kuralları
├── oyuncu.py           # Oyuncu sınıfı (el, toplanan kartlar, skor)
├── deste.py              # 52 kartlık deste oluşturma ve karıştırma
└── kart.py                 # Tek bir kartı temsil eden sınıf
```

## Kullanılan Teknolojiler

- Python
- Tkinter — grafik arayüz (standart kütüphane, ekstra kurulum gerekmez)
