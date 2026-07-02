# Satranç

Python ile yazılmış, konsol üzerinden oynanan iki kişilik satranç oyunu.
Tüm taşların (piyon, kale, at, fil, vezir, şah) hareket kuralları
nesne yönelimli programlama (kalıtım) ile ayrı sınıflarda uygulanmıştır.

## Özellikler

- Standart 8x8 satranç tahtası ve başlangıç dizilimi
- Her taş için kurallara uygun hareket mantığı (kale/fil/vezir için engel
  kontrolü, at için L hareketi, piyon için ilk hamlede iki kare ve çapraz
  yeme, şah için tek kare hareket)
- Sırayla oynama, geçersiz hamle kontrolü
- Rakip şahı yakalayan taraf oyunu kazanır

## Çalıştırma

```bash
cd app
python main.py
```

Hamleler algebraik notasyonla girilir, örnek: `e2 e4`
Çıkmak için `q` yazabilirsiniz.

## Proje Yapısı

```
app/
├── main.py       # Oyun döngüsü, tahta çizimi, hamle girişi
├── board.py       # Tahta durumu ve yardımcı fonksiyonlar
├── piece.py         # Tüm taşların temel sınıfı
├── pawn.py            # Piyon
├── rook.py             # Kale
├── knight.py            # At
├── bishop.py              # Fil
├── queen.py                 # Vezir
└── king.py                    # Şah
```

## Kullanılan Teknolojiler

- Python (harici bağımlılık yok, sadece standart kütüphane)
- Nesne yönelimli programlama / kalıtım (her taş `Piece` sınıfından türetilir)
