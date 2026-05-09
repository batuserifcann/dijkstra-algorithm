# Sunum Rehberi

Bu dosya, proje sunumunu hazırlamak için kısa slayt planıdır.

---

## Slayt 1: Başlık

**Başlık:** Şehir İçi Kurye Rota Optimizasyonu

**Alt başlık:** Dijkstra ve Nearest Neighbor ile rota planlama

**Görsel:** `kurye_gorsel.png`

**Konuşma Notu:**
> Bu projede bir kuryenin şehir içinde 6 farklı eve hangi sırayla gitmesi gerektiğini hesaplayan basit bir rota optimizasyon uygulaması yaptık.

---

## Slayt 2: Problem Tanımı

- Kurye `Kargo Merkezi`nden başlar.
- 6 farklı eve teslimat yapması gerekir.
- Şehirde kavşaklar ve farklı uzunlukta yollar vardır.
- Amaç toplam mesafeyi azaltacak mantıklı bir rota bulmaktır.

**Konuşma Notu:**
> Problemimizi bir şehir haritası gibi düşündük. Evler, kavşaklar ve yollar bir graf yapısı oluşturuyor.

---

## Slayt 3: Graf Modeli

- Noktalar: Kargo merkezi, evler, kavşaklar
- Kenarlar: Yollar
- Kenar ağırlıkları: Kilometre cinsinden mesafeler

**Görsel:** `kurye_gorsel.png`

**Konuşma Notu:**
> Graf üzerindeki her çizgi bir yolu, çizginin üzerindeki sayı ise mesafeyi gösteriyor.

---

## Slayt 4: Kullanılan Algoritmalar

**Dijkstra Algoritması**
- İki nokta arasındaki en kısa yolu bulur.

**Nearest Neighbor**
- Kurye için sıradaki en yakın teslimat evini seçer.

**Konuşma Notu:**
> Dijkstra ile iki nokta arasındaki en kısa yolu hesaplıyoruz. Nearest Neighbor ile de kuryenin sıradaki hangi eve gideceğini seçiyoruz.

---

## Slayt 5: Dijkstra Nasıl Çalışır?

1. Başlangıç noktasının mesafesi 0 yapılır.
2. Diğer noktalar sonsuz kabul edilir.
3. En kısa mesafeli nokta seçilir.
4. Komşu noktaların mesafeleri güncellenir.
5. Hedefe ulaşana kadar devam edilir.

**Konuşma Notu:**
> Dijkstra her adımda şu ana kadar bilinen en kısa mesafeli noktayı seçer ve komşularını kontrol eder.

---

## Slayt 6: Nearest Neighbor Nasıl Çalışır?

1. Kurye başlangıç noktasından başlar.
2. Henüz teslimat yapılmamış evler arasından en yakını bulunur.
3. O eve gidilir.
4. Bu işlem tüm evler bitene kadar devam eder.

**Konuşma Notu:**
> Bu yöntem her zaman matematiksel olarak en iyi sonucu garanti etmez ama basit ve hızlıdır.

---

## Slayt 7: Program Çıktısı

```text
Başlangıç: Kargo Merkezi
Teslimat sayısı: 6
Kargo Merkezi -> Ev 1 - Atatürk Mah.: 2.3 km
Ev 1 - Atatürk Mah. -> Ev 4 - Park Sokak: 2.6 km
Ev 4 - Park Sokak -> Ev 5 - Üniversite Cad.: 2 km
Ev 5 - Üniversite Cad. -> Ev 6 - Yeni Mahalle: 2.2 km
Ev 6 - Yeni Mahalle -> Ev 3 - Sahil Mah.: 3.4 km
Ev 3 - Sahil Mah. -> Ev 2 - Cumhuriyet Mah.: 2.4 km
Toplam mesafe: 14.9 km
```

**Konuşma Notu:**
> Program, kuryenin hangi eve hangi sırayla gideceğini ve toplam mesafeyi terminalde gösteriyor.

---

## Slayt 8: Görselleştirme

**Görsel:** `kurye_gorsel.png`

- Yeşil kare: Kargo merkezi
- Turuncu daireler: Teslimat evleri
- Gri elmaslar: Kavşaklar
- Kırmızı oklar: Seçilen rota
- Yol etiketleri: Mesafeler

**Konuşma Notu:**
> Görselde kuryenin rotasını kırmızı oklarla görebiliyoruz. Yol mesafeleri de görsel üzerinde yazıyor.

---

## Slayt 9: Animasyon

**Dosya:** `kurye_animasyon.gif`

Animasyon, kuryenin rota üzerinde adım adım ilerlemesini gösterir.

**Demo komutu:**

```bash
.venv/bin/python kurye_animasyon.py
open kurye_animasyon.gif
```

**Konuşma Notu:**
> Animasyon sayesinde algoritmanın seçtiği rotayı daha kolay takip edebiliriz.

---

## Slayt 10: Sonuç

- Şehir içi teslimat problemi graf ile modellendi.
- Dijkstra ile iki nokta arasındaki en kısa yollar bulundu.
- Nearest Neighbor ile teslimat sırası oluşturuldu.
- Sonuç terminalde, görselde ve animasyonda gösterildi.

**Konuşma Notu:**
> Bu proje sayesinde graf, Dijkstra ve rota optimizasyonu konularını gerçekçi bir kurye senaryosu üzerinden göstermiş olduk.

---

## Canlı Demo Komutları

```bash
.venv/bin/python kurye_6_ev.py
open kurye_gorsel.png
.venv/bin/python kurye_animasyon.py
open kurye_animasyon.gif
```

---

## Soru-Cevap Hazırlığı

**Nearest Neighbor her zaman en iyi sonucu verir mi?**  
Hayır. Basit ve hızlıdır ama kesin en iyi sonucu garanti etmez.

**Neden BFS değil Dijkstra kullanıldı?**  
BFS eşit mesafeli yollar için uygundur. Bu projede yolların mesafeleri farklı olduğu için Dijkstra kullanıldı.

**Kavşaklar neden var?**  
Şehir içi yol ağını daha gerçekçi göstermek için. Kurye evlere giderken bu ara noktalardan geçebilir.
