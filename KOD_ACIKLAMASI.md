# Kod Açıklaması

Bu dosya, `kurye_6_ev.py` kodunu anlatırken kullanman için hazırlandı.

---

## 1. Projenin Mantığı

Program bir şehir içi kurye problemi çözer.

- Başlangıç noktası: `Kargo Merkezi`
- Teslimat noktaları: 6 ev
- Ara noktalar: kavşaklar ve ana yollar
- Amaç: Kuryenin evleri hangi sırayla ziyaret edeceğini bulmak

Programda iki ana fikir vardır:

1. **Dijkstra:** İki nokta arasındaki en kısa yolu bulur.
2. **Nearest Neighbor:** Kuryenin sıradaki en yakın teslimat evini seçmesini sağlar.

---

## 2. Sabit Veriler

```python
START_CITY = "Kargo Merkezi"
```

Kuryenin başladığı yerdir.

```python
DELIVERIES = [
    "Ev 1 - Atatürk Mah.",
    "Ev 2 - Cumhuriyet Mah.",
    "Ev 3 - Sahil Mah.",
    "Ev 4 - Park Sokak",
    "Ev 5 - Üniversite Cad.",
    "Ev 6 - Yeni Mahalle",
]
```

Kuryenin gitmesi gereken 6 evdir.

---

## 3. EDGE_LIST Ne İşe Yarar?

```python
EDGE_LIST = [
    ("Kargo Merkezi", "Kavşak A", 1.2),
    ("Kavşak A", "Ev 1 - Atatürk Mah.", 1.1),
    ...
]
```

Bu liste şehirdeki yolları gösterir.

Her satır şu anlama gelir:

```text
(başlangıç noktası, varış noktası, mesafe)
```

Örnek:

```python
("Kargo Merkezi", "Kavşak A", 1.2)
```

Bu satır, Kargo Merkezi ile Kavşak A arasında 1.2 km yol olduğunu gösterir.

---

## 4. POSITIONS Ne İşe Yarar?

```python
POSITIONS = {
    "Kargo Merkezi": (1.0, 1.0),
    "Kavşak A": (2.5, 2.4),
    ...
}
```

Bu sözlük görsel çizim için kullanılır. Her noktanın ekranda nerede çizileceğini belirtir.

Bu koordinatlar gerçek harita koordinatı değildir. Sadece şehir ağı görselinin anlaşılır görünmesi için seçilmiştir.

---

## 5. build_graph Fonksiyonu

```python
def build_graph(edge_list):
```

`EDGE_LIST` listesini graf yapısına çevirir.

Kod her yolu iki yönlü ekler. Yani A'dan B'ye gidilebiliyorsa B'den A'ya da gidilebilir.

Bu yüzden graf **çift yönlü ve ağırlıklı** bir graftır.

---

## 6. dijkstra Fonksiyonu

```python
def dijkstra(graph, start, end):
```

Bu fonksiyon iki nokta arasındaki en kısa yolu bulur.

Döndürdüğü değer:

```python
(mesafe, yol_listesi)
```

Örnek:

```python
(2.3, ["Kargo Merkezi", "Kavşak A", "Ev 1 - Atatürk Mah."])
```

Bu sonuç şu anlama gelir:

```text
Kargo Merkezi'nden Ev 1'e en kısa yol 2.3 km'dir.
Bu yol Kargo Merkezi -> Kavşak A -> Ev 1 şeklindedir.
```

---

## 7. nearest_neighbor_route Fonksiyonu

```python
def nearest_neighbor_route(graph, start, deliveries):
```

Bu fonksiyon kuryenin teslimat sırasını belirler.

Çalışma mantığı:

1. Kurye başlangıç noktasından başlar.
2. Henüz gidilmemiş evler arasından en yakını seçilir.
3. En yakın evi bulmak için her aday eve Dijkstra uygulanır.
4. Seçilen ev rotaya eklenir.
5. Tüm evler bitene kadar devam eder.

Bu yöntem en iyi rotayı her zaman garanti etmez ama basit, hızlı ve açıklaması kolaydır.

---

## 8. draw_graph Fonksiyonu

```python
def draw_graph(graph, positions, route, step_details, output_file="kurye_gorsel.png"):
```

Bu fonksiyon şehir ağı görselini çizer.

Görselde:

- Yeşil kare: Kargo merkezi
- Turuncu daire: Teslimat evi
- Gri elmas: Kavşak veya yol noktası
- Gri çizgiler: Tüm şehir yolları
- Kırmızı oklar: Kuryenin izlediği rota
- Yol üstündeki yazılar: Mesafeler

Görsel `kurye_gorsel.png` olarak kaydedilir.

---

## 9. main Fonksiyonu

```python
def main():
```

Programın ana akışıdır.

Şunları yapar:

1. Rota hesaplanır.
2. Adım adım gidilen yollar terminale yazdırılır.
3. Toplam mesafe yazdırılır.
4. Görsel dosyası oluşturulur.

---

## 10. Animasyon Dosyası

`kurye_animasyon.py`, ana kodda hesaplanan rotayı kullanır ve adım adım animasyon üretir.

Çalıştırma:

```bash
.venv/bin/python kurye_animasyon.py
```

Çıktı dosyası:

```text
kurye_animasyon.gif
```

---

## Hocaya Kısa Anlatım

Şöyle anlatabilirsin:

> Bu projede şehir içi kurye teslimatını graf yapısı ile modelledim. Noktalar evler, kavşaklar ve kargo merkezi; kenarlar ise yolları temsil ediyor. Dijkstra algoritması iki nokta arasındaki en kısa yolu buluyor. Nearest Neighbor yöntemi ise kuryenin sıradaki en yakın teslimat evini seçmesini sağlıyor. Sonuçta kurye 6 evin tamamına gidiyor ve rota görsel olarak çiziliyor.

---

## Sorulabilecek Sorular

**Dijkstra ne yapıyor?**  
İki nokta arasındaki en kısa yolu buluyor.

**Nearest Neighbor ne yapıyor?**  
Kuryenin bulunduğu noktadan en yakın teslimat evini seçiyor.

**Bu yöntem kesin en iyi rota mı?**  
Hayır. Bu basit bir sezgisel yöntemdir. Her zaman en iyi sonucu garanti etmez ama hızlı ve anlaşılırdır.

**Neden kavşaklar var?**  
Şehir içi yol ağını daha gerçekçi göstermek için. Kurye bazı evlere doğrudan değil, kavşaklardan geçerek gidiyor.
