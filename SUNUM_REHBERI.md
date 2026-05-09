# Sunum Rehberi: Rota Optimizasyonu Projesi

Bu rehber, arkadaşının sunum hazırlarken kullanabileceği slayt başlıkları, konuşma notları ve görsel önerilerini içerir.

---

## Önerilen Slayt Yapısı (8-10 slayt)

### Slayt 1: Başlık
- **Başlık:** Rota Optimizasyonu — Dijkstra ve TSP
- **Alt Başlık:** İleri Düzey Bilgisayar Programcılığı Projesi
- **İsimler:** [Kendi adınız ve arkadaşınızın adı]
- **Görsel:** `rota_gorsel.png` dosyasının küçük bir önizlemesi

**Konuşma Notu:**
> "Bugün size Dijkstra algoritması ve Gezgin Satıcı Problemi (TSP) kullanarak basit bir rota optimizasyon projesi sunacağız."

---

### Slayt 2: Projenin Amacı
- **Başlık:** Projenin Amacı
- **Madde 1:** Bir kuryenin birden fazla teslimat noktasını en kısa yoldan ziyaret etmesi
- **Madde 2:** Günlük hayattan bir örnek: kargo dağıtımı, servis planlaması
- **Madde 3:** Algoritmaların somut bir problem üzerinde gösterilmesi

**Konuşma Notu:**
> "Projemizde basit bir senaryo ele aldık: Okul’dan çıkan bir kurye, belirli noktalara teslimat yapıyor. Amacımız, bu rotayı mümkün olduğunca kısa tutmak."

---

### Slayt 3: Problem Tanımı
- **Başlık:** Problem Tanımı
- **Metin:**
  - 6 şehir/düğüm var: Okul, Kafe, Market, Kütüphane, Park, Yurt
  - Şehirler arası mesafeler biliniyor (graf olarak modellendi)
  - Tüm teslimat noktaları bir kez ziyaret edilmeli
  - Toplam mesafe minimize edilmeli
- **Görsel:** Şehirlerin bağlantı grafiği (el çizimi veya `rota_gorsel.png`’nin gri çizgili hali)

**Konuşma Notu:**
> "Elimizde bir graf var. Her düğüm bir şehir, her kenar bir yol. Kenarların üzerindeki sayılar mesafeler. Kurye her teslimat noktasına bir kez uğramalı."

---

### Slayt 4: Kullanılan Algoritmalar
- **Başlık:** Kullanılan Algoritmalar
- **2 Sütunlu yapı:**
  - **Sol:** Dijkstra Algoritması
    - İki şehir arasındaki en kısa yolu bulur
    - Öncelik kuyruğu (heap) kullanır
  - **Sağ:** Nearest Neighbor (En Yakın Komşu)
    - Tüm şehirleri dolaşan bir tur oluşturur
    - Her adımda en yakın ziyaret edilmemiş şehri seçer

**Konuşma Notu:**
> "Projede iki algoritma kullandık. Dijkstra, ‘A şehrinden B şehrine en kısa nasıl giderim?’ sorusunu yanıtlıyor. Nearest Neighbor ise ‘Tüm şehirleri nasıl dolaşırım?’ sorusuna pratik bir çözüm sunuyor."

---

### Slayt 5: Dijkstra Nasıl Çalışır?
- **Başlık:** Dijkstra Algoritması — Adım Adım
- **Adımlar:**
  1. Başlangıç şehrinin mesafesini 0 yap, diğerlerini sonsuz yap
  2. Henüz ziyaret edilmemiş en yakın şehri seç
  3. Komşularına git; daha kısa yol bulursan mesafeyi güncelle
  4. Hedefe ulaşana kadar tekrarla
- **Görsel:** Basit bir graf üzerinde Dijkstra’nın adımlarını gösteren diyagram (Okul → Kafe → Market)

**Konuşma Notu:**
> "Dijkstra, bir başlangıç noktasından tüm diğer noktalara olan en kısa mesafeyi bulur. Her adımda en yakın şehri seçer ve komşularının mesafelerini günceller."

---

### Slayt 6: TSP ve Nearest Neighbor
- **Başlık:** Gezgin Satıcı Problemi (TSP) ve En Yakın Komşu
- **Metin:**
  - TSP: Tüm şehirleri en kısa tur ile dolaşmak
  - En iyi çözümü bulmak çok zaman alabilir (kombinasyonel patlama)
  - Pratikte sezgisel (heuristic) yöntemler kullanılır
- **Nearest Neighbor Adımları:**
  1. Bir şehirden başla
  2. En yakın ziyaret edilmemiş şehre git
  3. Tüm şehirler bitene kadar tekrarla
- **Görsel:** Rota animasyonu veya adım adım rota gösterimi

**Konuşma Notu:**
> "TSP’nin en iyi çözümünü bulmak teorik olarak çok zor. Biz basit ama hızlı bir yöntem olan En Yakın Komşu’yu kullandık. Her adımda o anki konumdan en yakın teslimat noktasını seçiyoruz."

---

### Slayt 7: Program Çıktısı
- **Başlık:** Program Çıktısı
- **Terminal Çıktısı:**
  ```
  Başlangıç: Okul
  Okul -> Kafe: 2 km
  Kafe -> Market: 2 km
  Market -> Kütüphane: 1 km
  Kütüphane -> Park: 2 km
  Teslimat sırası: ['Okul', 'Kafe', 'Market', 'Kütüphane', 'Park']
  Toplam mesafe: 7 km
  ```
- **Görsel:** Terminal ekran görüntüsü

**Konuşma Notu:**
> "Programımızı çalıştırdığımızda bu çıktıyı alıyoruz. Kurye önce Kafe’ye, sonra Market’e, ardından Kütüphane’ye ve son olarak Park’a gidiyor. Toplam mesafe 7 km."

---

### Slayt 8: Görselleştirme
- **Başlık:** Rota Görselleştirmesi
- **Görsel:** `rota_gorsel.png` (tam boyut)
- **Açıklama:**
  - Gri çizgiler: Tüm yollar
  - Kırmızı kalın çizgiler: Seçilen rota
  - Siyah noktalar: Şehirler
  - Etiketler: Şehir isimleri

**Konuşma Notu:**
> "Matplotlib kütüphanesi ile rotayı görselleştirdik. Gri çizgiler tüm olası yolları, kırmızı çizgiler ise programımızın seçtiği en kısa rotayı gösteriyor."

---

### Slayt 9: Teknik Detaylar (Opsiyonel — Hoca sorarsa)
- **Başlık:** Teknik Detaylar
- **Madde 1:** Python 3.10+ ve Matplotlib kullanıldı
- **Madde 2:** Dijkstra’da `heapq` öncelik kuyruğu ile verimli arama
- **Madde 3:** Graf undirected (çift yönlü) ve ağırlıklı
- **Madde 4:** Hata yönetimi: Ulaşılamayan şehirlerde `ValueError`

**Konuşma Notu:**
> "Teknik olarak, Dijkstra’da Python’un standart `heapq` kütüphanesini kullandık. Bu, en kısa mesafeli şehri hızlıca bulmamızı sağlıyor. Ayrıca ulaşılamayan şehir durumunda program anlamlı bir hata mesajı veriyor."

---

### Slayt 10: Sonuç ve Değerlendirme
- **Başlık:** Sonuç
- **Madde 1:** Dijkstra ile iki nokta arası en kısa yol başarıyla bulundu
- **Madde 2:** Nearest Neighbor ile pratik bir tur planı oluşturuldu
- **Madde 3:** Algoritmalar somut bir örnekle anlaşılır hale getirildi
- **Madde 4:** Proje gerçek harita kullanmaz; basit örnek graf üzerinde çalışır

**Konuşma Notu:**
> "Sonuç olarak, Dijkstra algoritması ile en kısa yolları hesapladık ve Nearest Neighbor ile tüm teslimat noktalarını kapsayan bir tur planladık. Projemiz algoritma mantığını basit ve anlaşılır bir şekilde gösteriyor. Teşekkürler!"

---

## Sunum İçin Pratik İpuçları

**Süre:** 5-7 dakika

**Önerilen zaman dağılımı:**
- Giriş (Slayt 1-2): 1 dakika
- Problem ve Algoritmalar (Slayt 3-6): 3 dakika
- Çıktı ve Görsel (Slayt 7-8): 1.5 dakika
- Sonuç (Slayt 10): 1 dakika

**Dikkat Edilecekler:**
- Kod satırlarını slaytta çok küçük gösterme; yerine akış diyagramı veya pseudo-code kullan.
- `rota_gorsel.png` görselini büyük ve net göster; bu slayt en dikkat çekeni olacak.
- Hoca algoritma sorusu sorarsa Dijkstra’nın adımlarını kağıt üzerinde çizebilirsin.
- "Bu proje gerçek harita kullanmaz; küçük örnek graf üzerinde çalışır" cümlesini mutlaka söyle.

**Demo Yapmak İsterseniz:**
```bash
.venv/bin/python route_optimization.py
```
Komutunu canlı olarak çalıştırıp terminal çıktısını gösterebilirsiniz.

**Soru-Cevap Hazırlığı:**
- "Neden Dijkstra yerine BFS kullanmadınız?" → BFS sadece eşit ağırlıklı graflerde çalışır; bizim grafımız farklı mesafelere sahip.
- "Nearest Neighbor her zaman en iyi çözümü bulur mu?" → Hayır, bazen daha uzun bir tur seçebilir ama hızlıdır.
- "Projeyi nasıl geliştirebilirsiniz?" → Daha fazla şehir, farklı sezgisel yöntemler (örneğin 2-opt), animasyonlu görselleştirme.
