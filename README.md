# Şehir İçi Kurye Rota Optimizasyonu

Bu proje, bir kuryenin şehir içindeki 6 farklı eve hangi sırayla giderse daha kısa yol kullanacağını hesaplar.

Projede iki temel algoritma fikri vardır:

- **Dijkstra algoritması:** İki nokta arasındaki en kısa yolu bulur.
- **Nearest Neighbor:** Kurye için sıradaki en yakın teslimat evini seçer.

Bu proje gerçek harita API'si kullanmaz. Şehir, örnek bir graf yapısı ile modellenmiştir.

---

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `kurye_6_ev.py` | Ana proje kodu |
| `kurye_animasyon.py` | Rota animasyonu üretir |
| `requirements.txt` | Gerekli Python paketi |
| `kurye_gorsel.png` | Üretilen rota görseli |
| `kurye_animasyon.gif` | Üretilen rota animasyonu |
| `KOD_ACIKLAMASI.md` | Kodu anlatmak için rehber |
| `SUNUM_REHBERI.md` | Sunum hazırlama rehberi |

---

## Senaryo

Kurye **Kargo Merkezi**nden çıkar ve şu 6 eve teslimat yapar:

1. Ev 1 - Atatürk Mah.
2. Ev 2 - Cumhuriyet Mah.
3. Ev 3 - Sahil Mah.
4. Ev 4 - Park Sokak
5. Ev 5 - Üniversite Cad.
6. Ev 6 - Yeni Mahalle

Graf içinde sadece evler yoktur. Daha gerçekçi görünmesi için ara yol noktaları da eklenmiştir:

- Kavşak A
- Kavşak B
- Meydan
- Kavşak C
- Park Yolu
- Sahil Yolu

Bu ara noktalar teslimat noktası değildir. Kurye bazı evlere giderken bu kavşaklardan geçebilir.

---

## Kurulum

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

---

## Programı Çalıştırma

```bash
.venv/bin/python kurye_6_ev.py
```

Görseli açmak için:

```bash
open kurye_gorsel.png
```

Animasyonu üretmek ve açmak için:

```bash
.venv/bin/python kurye_animasyon.py
open kurye_animasyon.gif
```

---

## Örnek Çıktı

```text
Başlangıç: Kargo Merkezi
Teslimat sayısı: 6
Kargo Merkezi -> Ev 1 - Atatürk Mah.: 2.3 km | Yol: Kargo Merkezi -> Kavşak A -> Ev 1 - Atatürk Mah.
Ev 1 - Atatürk Mah. -> Ev 4 - Park Sokak: 2.6 km | Yol: Ev 1 - Atatürk Mah. -> Ev 4 - Park Sokak
Ev 4 - Park Sokak -> Ev 5 - Üniversite Cad.: 2 km | Yol: Ev 4 - Park Sokak -> Ev 5 - Üniversite Cad.
Ev 5 - Üniversite Cad. -> Ev 6 - Yeni Mahalle: 2.2 km | Yol: Ev 5 - Üniversite Cad. -> Ev 6 - Yeni Mahalle
Ev 6 - Yeni Mahalle -> Ev 3 - Sahil Mah.: 3.4 km | Yol: Ev 6 - Yeni Mahalle -> Sahil Yolu -> Kavşak C -> Ev 3 - Sahil Mah.
Ev 3 - Sahil Mah. -> Ev 2 - Cumhuriyet Mah.: 2.4 km | Yol: Ev 3 - Sahil Mah. -> Ev 2 - Cumhuriyet Mah.
Ziyaret sırası: ['Kargo Merkezi', 'Ev 1 - Atatürk Mah.', 'Ev 4 - Park Sokak', 'Ev 5 - Üniversite Cad.', 'Ev 6 - Yeni Mahalle', 'Ev 3 - Sahil Mah.', 'Ev 2 - Cumhuriyet Mah.']
Toplam mesafe: 14.9 km
Görsel kaydedildi: kurye_gorsel.png
```

---

## Görseldeki Anlamlar

- Yeşil kare: Kargo merkezi
- Turuncu daireler: Teslimat evleri
- Gri elmaslar: Kavşak veya ana yol noktaları
- Gri yollar: Şehir içi yollar
- Yol üstündeki etiketler: Mesafeler
- Kırmızı oklar: Kuryenin izlediği rota

---

## Sonuç

Program, kurye için 6 teslimat evinin hepsini ziyaret eden bir rota oluşturur. Dijkstra ile iki nokta arasındaki en kısa yollar bulunur, Nearest Neighbor ile sıradaki en yakın teslimat noktası seçilir. Sonuç hem terminalde yazdırılır hem de görsel olarak kaydedilir.
