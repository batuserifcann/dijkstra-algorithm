# Kod Açıklaması: route_optimization.py

Bu dosya, projenin tamamını tek bir Python dosyasında barındırır. Her bölümün ne yaptığını ve neden öyle yazıldığını aşağıda adım adım açıklıyorum.

---

## 1. Dosya Başlangıcı ve Kütüphaneler

```python
"""Basit rota optimizasyonu: Dijkstra + Nearest Neighbor."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from heapq import heappop, heappush
```

**Ne yapar?**
- `matplotlib` ile grafik çizeceğiz ama programı otomatik çalıştırırken ekrana pencere açmadan dosyaya kaydetmek istiyoruz.
- `matplotlib.use("Agg")` satırı, "sadece dosyaya kaydet, pencere açma" anlamına gelir.
- `pyplot` kütüphanesini `plt` adıyla kullanacağız.
- `heapq` Python’un standart kütüphanesinden gelir; Dijkstra algoritmasında en kısa mesafeyi hızlıca bulmak için öncelik kuyruğu (priority queue) olarak kullanılır.

---

## 2. Sabit Veriler

```python
START_CITY = "Okul"
DELIVERIES = ["Kafe", "Market", "Kütüphane", "Park"]
```

**Ne yapar?**
- `START_CITY`: Kuryenin başladığı yer. Bu sabit; değiştirmek istersen buradan değiştirebilirsin.
- `DELIVERIES`: Kuryenin uğraması gereken noktalar. Bu da sabit bir liste.

**Neden sabit?**
- Proje basit olsun diye kullanıcıdan input almadık. Değerleri buradan değiştirirsen program başka rotalar da hesaplayabilir.

---

## 3. Graf (Şehirler ve Yollar)

```python
EDGE_LIST = [
    ("Okul", "Kafe", 2),
    ("Okul", "Market", 6),
    ...
]
```

**Ne yapar?**
- Her satır `(şehir1, şehir2, mesafe)` şeklinde.
- Bu, şehirler arasındaki yolları ve mesafeleri tanımlar.
- Örneğin `("Okul", "Kafe", 2)` demek, Okul ile Kafe arasında 2 km’lik bir yol var.

**Undirected (çift yönlü) graf:**
- Kodda her kenar iki yöne de ekleniyor. Yani Okul’dan Kafe’ye gidilebildiği gibi, Kafe’den Okul’a da gidilebilir.

---

## 4. Koordinatlar (Görselleştirme için)

```python
POSITIONS = {
    "Okul": (0, 0),
    "Kafe": (1, 2),
    ...
}
```

**Ne yapar?**
- Matplotlib şehirleri bir düzlemde nokta olarak çizecek.
- Her şehrin `(x, y)` koordinatı burada tanımlı.
- Bu koordinatlar gerçek dünya konumları değil; sadece görselde güzel dursun diye seçilmiş basit sayılar.

---

## 5. Grafı Oluşturan Fonksiyon

```python
def build_graph(edge_list):
    graph = {}
    for city1, city2, distance in edge_list:
        graph.setdefault(city1, []).append((city2, distance))
        graph.setdefault(city2, []).append((city1, distance))
    for city in graph:
        graph[city].sort(key=lambda item: item[0])
    return graph

GRAPH = build_graph(EDGE_LIST)
```

**Ne yapar?**
- `EDGE_LIST`’i okuyarak bir sözlük (dictionary) oluşturur.
- `graph["Okul"]` dediğinde, Okul’un komşularını ve mesafelerini liste olarak verir.
- `setdefault` ile şehir daha önce yoksa boş liste oluşturur, varsa mevcut listeye ekler.
- Komşuları alfabetik sıralar; bu eşitlik durumlarında tutarlı sonuç almak içindir.

**Örnek:**
```python
graph["Okul"]  # [("Kafe", 2), ("Market", 6), ("Park", 9)]
```

---

## 6. Dijkstra Algoritması

```python
def dijkstra(graph, start, end):
```

**Ne yapar?**
- Bir başlangıç şehrinden bir hedef şehire en kısa yolu bulur.
- İki değer döndürür: `(en_kisa_mesafe, yol_listesi)`.

**Adım adım çalışması:**

1. **Başlangıç kontrolü:**
   ```python
   if start not in graph or end not in graph:
       return float("inf"), []
   ```
   - Eğer şehirler grafın içinde yoksa, `inf` (sonsuz) ve boş liste döner.

2. **Mesafe tablosu hazırlığı:**
   ```python
   distances = {city: float("inf") for city in graph}
   previous = {city: None for city in graph}
   distances[start] = 0
   ```
   - Başlangıç şehrinin mesafesi 0, diğerlerinin mesafesi "sonsuz" olarak işaretlenir.
   - `previous` sözlüğü, her şehrin hangi şehirden gelindiğini kaydeder; böylece yolu geriye doğru takip edebiliriz.

3. **Öncelik kuyruğu (Priority Queue):**
   ```python
   queue = [(0, start)]
   visited = set()
   ```
   - Kuyruğa `(mesafe, şehir)` çiftleri eklenir.
   - `heappop` her zaman en küçük mesafeli şehri çıkarır.

4. **Ana döngü:**
   ```python
   while queue:
       current_distance, current_city = heappop(queue)
       if current_city in visited:
           continue
       visited.add(current_city)
       
       if current_city == end:
           break
       
       for neighbor, weight in graph[current_city]:
           new_distance = current_distance + weight
           if new_distance < distances[neighbor]:
               distances[neighbor] = new_distance
               previous[neighbor] = current_city
               heappush(queue, (new_distance, neighbor))
   ```
   - En kısa mesafeli şehri al.
   - Eğer daha önce ziyaret edildiyse atla.
   - Hedefe ulaştıysan dur.
   - Komşulara git; daha kısa bir yol bulursan mesafeyi güncelle ve kuyruğa ekle.

5. **Yolu geri izleme:**
   ```python
   path = []
   current = end
   while current is not None:
       path.append(current)
       current = previous[current]
   path.reverse()
   ```
   - Hedeften başlayarak `previous` sözlüğünü takip ederiz.
   - Listeyi ters çevirirsek başlangıçtan hedefe doğru yolu elde ederiz.

**Örnek:**
```python
dijkstra(GRAPH, "Okul", "Kafe")
# (2, ["Okul", "Kafe"])
```

---

## 7. Nearest Neighbor (En Yakın Komşu) Rota Fonksiyonu

```python
def nearest_neighbor_route(graph, start, deliveries):
```

**Ne yapar?**
- Tüm teslimat noktalarını tek tek ziyaret eden bir rota oluşturur.
- Her seferinde o an bulunduğun şehirden, henüz ziyaret edilmemiş en yakın teslimat noktasını seçer.
- Dönüş değerleri: `(ziyaret_sirasi, toplam_mesafe, adim_detaylari)`.

**Adım adım çalışması:**

1. **Boş liste kontrolü:**
   ```python
   if not deliveries:
       return [start], 0, []
   ```
   - Teslimat yoksa sadece başlangıç şehrini döndür, mesafe 0 olsun.

2. **Kalan teslimatları takip et:**
   ```python
   remaining = list(deliveries)
   route = [start]
   step_details = []
   total_distance = 0
   current_city = start
   ```
   - `remaining`: Henüz ziyaret edilmemiş teslimatlar.
   - `route`: Şimdiye kadar gidilen şehirler listesi.
   - `step_details`: Her adımda `(nereden, nereye, mesafe)` bilgisi.

3. **Ana döngü:**
   ```python
   while remaining:
       best_choice = None
       
       for candidate in sorted(remaining):
           distance, _ = dijkstra(graph, current_city, candidate)
           choice = (distance, candidate)
           if best_choice is None or choice < best_choice:
               best_choice = choice
   ```
   - Kalan her teslimat noktası için Dijkstra ile mesafe hesapla.
   - En kısa mesafeli olanı `best_choice` olarak seç.
   - Eşitlik olursa `sorted(remaining)` sayesinde alfabetik sıradaki şehir seçilir.

4. **Ulaşılamayan kontrolü:**
   ```python
   if best_choice is None or best_choice[0] == float("inf"):
       error = ValueError(f"Ulaşılamayan teslimat noktası var: {remaining}")
       error.route = route
       error.total_distance = total_distance
       error.step_details = step_details
       raise error
   ```
   - Eğer bir teslimat noktasına hiç yol yoksa hata ver.
   - Hata mesajına kısmi rota bilgilerini de ekleyerek programın anlamlı çıktı vermesini sağla.

5. **Rota güncelleme:**
   ```python
   best_distance, best_city = best_choice
   step_details.append((current_city, best_city, best_distance))
   total_distance += best_distance
   route.append(best_city)
   current_city = best_city
   remaining.remove(best_city)
   ```
   - En yakın şehri rotaya ekle.
   - Mesafeyi toplama ekle.
   - Bu şehri "kalan" listeden çıkar.

**Örnek:**
```python
nearest_neighbor_route(GRAPH, "Okul", ["Kafe", "Market", "Kütüphane", "Park"])
# (["Okul", "Kafe", "Market", "Kütüphane", "Park"], 7, [...])
```

---

## 8. Grafik Çizim Fonksiyonu

```python
def draw_graph(graph, positions, final_route, output_file="rota_gorsel.png"):
```

**Ne yapar?**
- Matplotlib kullanarak şehirleri nokta olarak, yolları çizgi olarak çizer.
- Seçilen rota kırmızı kalın çizgiyle, diğer yollar gri ince çizgiyle gösterilir.

**Adım adım çalışması:**

1. **Figür oluşturma:**
   ```python
   plt.figure(figsize=(6, 4))
   ```
   - 6x4 inç boyutunda bir görsel alanı açar.

2. **Tüm kenarları çizme:**
   ```python
   drawn_edges = set()
   for city, neighbors in graph.items():
       ...
       plt.plot([x1, x2], [y1, y2], color="gray", linewidth=0.8, zorder=1)
   ```
   - Her şehir çifti arasındaki yolu gri ince çizgiyle çizer.
   - `drawn_edges` set’i sayesinde aynı kenarı iki kez çizmeyiz.

3. **Seçilen rotayı çizme:**
   ```python
   for from_city, to_city in zip(final_route, final_route[1:]):
       plt.plot([x1, x2], [y1, y2], color="red", linewidth=2.5, zorder=2)
   ```
   - `zip(final_route, final_route[1:])` komşu şehir çiftlerini verir.
   - Örneğin `["Okul", "Kafe", "Market"]` → `("Okul", "Kafe")`, `("Kafe", "Market")`.
   - Bu çizgiler kırmızı ve kalındır (`zorder=2` sayesinde gri çizgilerin üstünde kalır).

4. **Şehirleri nokta ve etiket olarak çizme:**
   ```python
   plt.scatter(x, y, color="black", s=35, zorder=3)
   plt.text(x + 0.08, y + 0.08, city, fontsize=9)
   ```
   - Her şehir siyah bir noktadır.
   - Noktanın yanında şehir adı yazar.

5. **Kaydetme ve kapatma:**
   ```python
   plt.axis("off")
   plt.savefig(output_file, dpi=150, bbox_inches="tight")
   plt.close()
   ```
   - Eksenleri gizle (daha temiz görünüm).
   - 150 DPI çözünürlükle PNG olarak kaydet.
   - Figürü kapat (bellek temizliği).

---

## 9. Ana Program (main)

```python
def main():
    try:
        route, total_distance, step_details = nearest_neighbor_route(GRAPH, START_CITY, DELIVERIES)
    except ValueError as e:
        print(e)
        route = getattr(e, "route", [START_CITY])
        total_distance = getattr(e, "total_distance", 0)
        step_details = getattr(e, "step_details", [])

    print(f"Başlangıç: {START_CITY}")
    for from_city, to_city, distance in step_details:
        print(f"{from_city} -> {to_city}: {distance} km")
    print(f"Teslimat sırası: {route}")
    print(f"Toplam mesafe: {total_distance} km")
    draw_graph(GRAPH, POSITIONS, route)
```

**Ne yapar?**
1. `nearest_neighbor_route` fonksiyonunu çağırarak rotayı hesaplar.
2. Eğer ulaşılamayan bir nokta varsa `ValueError` yakalar; hata mesajını ve kısmi rotayı yazdırır.
3. Terminal çıktısını basar: başlangıç, adımlar, teslimat sırası, toplam mesafe.
4. `draw_graph` ile görseli `rota_gorsel.png` olarak kaydeder.

---

## 10. Programı Çalıştırma

```python
if __name__ == "__main__":
    main()
```

**Ne yapar?**
- Dosya doğrudan çalıştırıldığında (`python route_optimization.py`) `main()` fonksiyonu çalışır.
- Eğer bu dosya başka bir dosyadan `import` edilirse `main()` otomatik çalışmaz.
- Bu, Python’un standart bir kalıbıdır.

---

## Hoca Size Ne Sorabilir?

**Soru:** Dijkstra ile Nearest Neighbor’ın farkı nedir?  
**Cevap:** Dijkstra iki nokta arasındaki en kısa yolu bulur. Nearest Neighbor ise birden fazla noktayı gezmek için “o an en yakın olanı seç” mantığıyla çalışan basit bir sezgisel yöntemdir. En iyi turu garanti etmez ama hızlıdır.

**Soru:** Neden `heapq` kullandınız?  
**Cevap:** Dijkstra’da her seferinde en kısa mesafeli şehri seçmemiz gerekir. `heapq` bu seçimi verimli şekilde yapar; her seferinde tüm listeyi dolaşmamıza gerek kalmaz.

**Soru:** `matplotlib.use("Agg")` ne işe yarıyor?  
**Cevap:** Programı otomatik çalıştırırken veya sunucuda çalıştırırken ekrana pencere açmadan doğrudan dosyaya kaydetmemizi sağlar.
