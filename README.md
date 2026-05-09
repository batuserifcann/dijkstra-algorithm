# Rota Optimizasyonu

Bu proje, bir kuryenin birden fazla şehri en kısa yoldan dolaşmasını sağlayan bir rota optimizasyon uygulamasıdır.

**Not:** Bu proje gerçek harita kullanmaz; küçük örnek şehir grafı üzerinde çalışır.

---

## 1. Projenin Amacı

Bir kuryenin belirli şehirleri ziyaret edip başlangıç noktasına geri dönmesi gerektiğinde, toplam mesafeyi en aza indiren rotayı bulmak. Bu tür problemler günlük hayatta kargo dağıtımı, servis planlaması ve turistik gezilerde sıkça karşımıza çıkar.

---

## 2. Problem Tanımı

Elimizde birkaç şehir var ve bu şehirler arasındaki mesafeler biliniyor. Kurye her şehre bir kez uğramalı ve sonunda başladığı yere dönmeli. Amaç, bu turun toplam uzunluğunu mümkün olduğunca kısaltmaktır.

---

## 3. Kullanılan Algoritmalar

Bu projede iki temel algoritma kullanılmıştır:

- **Dijkstra Algoritması:** İki şehir arasındaki en kısa yolu bulur.
- **Nearest Neighbor (En Yakın Komşu):** Tüm şehirleri dolaşan bir tur oluşturmak için kullanılan basit bir sezgisel yöntemdir.

---

## 4. Dijkstra Nasıl Çalışır?

Dijkstra algoritması, bir başlangıç noktasından graf üzerindeki diğer tüm noktalara olan en kısa mesafeyi bulur. Adım adım şöyle çalışır:

1. Başlangıç şehrinin mesafesini 0, diğerlerini sonsuz olarak işaretle.
2. Henüz ziyaret edilmemiş en yakın şehri seç.
3. Bu şehrin komşularına gitmek için daha kısa bir yol varsa mesafeleri güncelle.
4. Tüm şehirler ziyaret edilene kadar 2. ve 3. adımları tekrarla.

---

## 5. TSP ve Nearest Neighbor Yaklaşımı

**TSP (Traveling Salesman Problem - Gezgin Satıcı Problemi),** bir satıcının tüm şehirleri en kısa yoldan dolaşıp başlangıç noktasına dönmesi problemidir. En iyi çözümü bulmak çok zaman alabileceği için pratikte sezgisel yöntemler kullanılır.

**Nearest Neighbor** yöntemi şu şekilde çalışır:

1. Herhangi bir şehirden başla.
2. Henüz ziyaret edilmemiş en yakın şehre git.
3. Tüm şehirler bitene kadar 2. adımı tekrarla.
4. Son şehirden başlangıç şehrine dön.

Bu yöntem her zaman en kısa turu bulamaz ama hızlı ve anlaşılırdır.

---

## 6. Program Nasıl Çalıştırılır?

Öncelikle sanal ortam oluştur:

```bash
python3 -m venv .venv
```

Gerekli paketi kur:

```bash
.venv/bin/pip install -r requirements.txt
```

Sonra programı çalıştır:

```bash
.venv/bin/python route_optimization.py
```

**Not:** Eğer sisteminiz `pip install` komutunu engelliyorsa yukarıdaki sanal ortam adımlarını kullanabilirsiniz.

---

## 7. Örnek Çıktı

```
Başlangıç: Okul
Okul -> Kafe: 2 km
Kafe -> Market: 2 km
Market -> Kütüphane: 1 km
Kütüphane -> Park: 2 km
Teslimat sırası: ['Okul', 'Kafe', 'Market', 'Kütüphane', 'Park']
Toplam mesafe: 7 km
```

---

## 8. Sonuç

Bu projede Dijkstra algoritması ile iki şehir arasındaki en kısa yol bulunmuş, ardından Nearest Neighbor yöntemiyle tüm şehirleri kapsayan bir tur planlanmıştır. Proje, algoritma mantığını somut bir örnekle anlamaya yardımcı olur.

---
