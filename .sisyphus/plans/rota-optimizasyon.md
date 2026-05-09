# Basit Rota Optimizasyon Projesi

## TL;DR
> **Summary**: İleri düzey bilgisayar programcılığı ödevi için çok basit, açıklaması kolay bir Python projesi hazırlanacak. Proje, sabit küçük bir şehir grafında Dijkstra ile en kısa yolları bulacak, Nearest Neighbor yaklaşımıyla basit TSP rotası çıkaracak ve Matplotlib ile sonucu görselleştirecek.
> **Deliverables**:
> - `route_optimization.py` — tek dosyalık Python demo uygulaması
> - `requirements.txt` — sadece gerekli paketler
> - `README.md` — kısa Türkçe rapor/anlatım
> - `rota_gorsel.png` — Matplotlib ile kaydedilen örnek çıktı görseli
> **Effort**: Short
> **Parallel**: YES - 2 waves
> **Critical Path**: Task 1 → Task 2 → Task 3 → Task 4

## Context
### Original Request
Kullanıcı ileri düzey bilgisayar programcılığı dersi için algoritma temelli bir proje ödevi yapmak istiyor. İlk fikir Dijkstra algoritması ve Traveling Salesman Problem ile ilgili, görselleştirmeli bir ödevdi. Daha sonra projenin çok basit olması, kodların anlaşılır olması ve açıklarken zorlanmaması gerektiği netleşti.

### Interview Summary
- Seçilen proje yönü: Basit rota optimizasyon sistemi.
- Seçilen görselleştirme: Matplotlib Basit Demo.
- Teslim paketi: Kod + kısa rapor.
- Doğrulama: Ağır test altyapısı yok; basit program çalıştırma ve çıktı kontrolü.
- Çalışma klasörü boş; mevcut kod veya test altyapısı yok.

### Metis Review (gaps addressed)
- Türkçe açıklama açık kabul edildi; `README.md` Türkçe olacak.
- Matplotlib penceresine bağlı kalmamak için görsel dosyaya kaydedilecek: `rota_gorsel.png`.
- Python 3.10+ varsayılacak.
- `requirements.txt` eklenecek.
- Başlangıç şehri sabit olacak: `Okul`.
- Grafik küçük ve deterministik olacak: 6 şehir, sabit teslimat listesi.
- Exact TSP, branch-and-bound, dynamic programming, gerçek harita API’si, web arayüzü ve karmaşık sınıf mimarisi kapsam dışı bırakıldı.

## Work Objectives
### Core Objective
Anlatımı kolay, kısa kodlu, deterministik çalışan bir Python rota optimizasyon ödevi oluşturmak.

### Deliverables
- `route_optimization.py`
- `requirements.txt`
- `README.md`
- `rota_gorsel.png`

### Definition of Done (verifiable conditions with commands)
- `python3 -m pip install -r requirements.txt` komutu Matplotlib kurulumunu sağlar.
- `python3 route_optimization.py` hata vermeden çalışır.
- Terminal çıktısında başlangıç şehri, teslimat sırası, her adımın mesafesi ve toplam mesafe görünür.
- `rota_gorsel.png` dosyası oluşur ve seçilen rota kırmızı/kalın çizgiyle ayırt edilir.
- `README.md` Türkçe kısa rapor olarak problemi, Dijkstra’yı, TSP fikrini, Nearest Neighbor yaklaşımını ve çalıştırma adımlarını açıklar.

### Must Have
- Dijkstra algoritması elle yazılmalı; NetworkX kullanılmamalı.
- Nearest Neighbor TSP yaklaşımı basit ve açıklanabilir olmalı.
- Kod tek ana Python dosyasında kalmalı.
- Grafik undirected/ağırlıklı olmalı.
- Şehir sayısı 6 olmalı: `Okul`, `Kafe`, `Market`, `Kütüphane`, `Park`, `Yurt`.
- Başlangıç sabit: `Okul`.
- Teslimat listesi sabit: `Kafe`, `Market`, `Kütüphane`, `Park`.
- Görsel dosyaya kaydedilmeli: `rota_gorsel.png`.
- Yorumlar ve README Türkçe, sade ve öğrenci seviyesinde olmalı.

### Must NOT Have (guardrails, AI slop patterns, scope boundaries)
- Gerçek harita API’si, Google Maps, OpenStreetMap, geocoding kullanılmayacak.
- Web arayüzü, Streamlit, Tkinter, Pygame, veritabanı veya dosya tabanlı veri girişi olmayacak.
- Exact TSP, dynamic programming, branch-and-bound, 2-opt gibi ileri yöntemler eklenmeyecek.
- Büyük veri seti veya kullanıcıdan input alma olmayacak.
- Gereksiz class yapısı, CLI parser, config dosyası veya test framework kurulumu yapılmayacak.
- Kod karmaşıklaştırılmayacak; hedef açıklama kolaylığıdır.

## Verification Strategy
> ZERO HUMAN INTERVENTION - all verification is agent-executed.
- Test decision: Basit çıktı kontrolü; test framework yok.
- QA policy: Her görev kendi çalıştırma/çıktı senaryosunu içerir.
- Evidence: `.sisyphus/evidence/task-{N}-{slug}.{ext}`

## Execution Strategy
### Parallel Execution Waves
> Target: 5-8 tasks per wave. <3 per wave (except final) = under-splitting.
> Extract shared dependencies as Wave-1 tasks for max parallelism.

Wave 1: Task 1 project skeleton, Task 4 README taslağı paralel başlayabilir.
Wave 2: Task 2 algoritma uygulaması, Task 3 görselleştirme ve doğrulama.

### Dependency Matrix (full, all tasks)
- Task 1: Bağımlılık yok; Task 2, Task 3 ve Task 4 için temel dosyaları oluşturur.
- Task 2: Task 1’e bağlı; Task 3’ü bloklar.
- Task 3: Task 2’ye bağlı; final doğrulamayı bloklar.
- Task 4: Task 1’e bağlı; Task 2/3 çıktısına göre son hali güncellenir.
- F1-F4: Tüm Task 1-4 tamamlandıktan sonra çalışır.

### Agent Dispatch Summary (wave → task count → categories)
- Wave 1 → 2 tasks → `quick`, `writing`
- Wave 2 → 2 tasks → `quick`, `unspecified-low`
- Final Verification → 4 tasks → `oracle`, `unspecified-high`, `deep`

## TODOs
> Implementation + Test = ONE task. Never separate.
> EVERY task MUST have: Agent Profile + Parallelization + QA Scenarios.

- [x] 1. Proje iskeletini oluştur

  **What to do**: `requirements.txt` ve boş/başlangıç seviyesinde `route_optimization.py` dosyalarını oluştur. `requirements.txt` içinde sadece `matplotlib` yer alsın. `route_optimization.py` içinde kısa dosya açıklaması, `main()` fonksiyonu iskeleti ve `if __name__ == "__main__": main()` bloğu bulunsun. Python 3.10+ uyumlu sade kod hedeflensin. QA çıktıları için `.sisyphus/evidence/` klasörü oluşturulsun.
  **Must NOT do**: Algoritmaları bu görevde detaylı yazma; web framework, NetworkX veya ek paket ekleme.

  **Recommended Agent Profile**:
  - Category: `quick` - Reason: Küçük dosya oluşturma ve basit proje iskeleti.
  - Skills: `[]` - Ek beceri gerekmez.
  - Omitted: `frontend-ui-ux` - UI tasarımı yapılmayacak.

  **Parallelization**: Can Parallel: YES | Wave 1 | Blocks: Task 2, Task 3, Task 4 | Blocked By: none

  **References** (executor has NO interview context - be exhaustive):
  - Workspace: `/Users/hdteknoloji/Desktop/Software/School/advanced-python` - Başlangıçta boş klasör; proje dosyaları buraya eklenecek.
  - Decision: Python 3.10+, Matplotlib, tek ana Python dosyası.

  **Acceptance Criteria** (agent-executable only):
  - [ ] `requirements.txt` dosyası vardır ve sadece `matplotlib` bağımlılığını içerir.
  - [ ] `route_optimization.py` dosyası vardır.
  - [ ] `.sisyphus/evidence/` klasörü vardır.
  - [ ] `python3 -m py_compile route_optimization.py` komutu başarılıdır.

  **QA Scenarios** (MANDATORY - task incomplete without these):
  ```
  Scenario: Proje iskeleti derlenir
    Tool: Bash
    Steps: python3 -m py_compile route_optimization.py
    Expected: Komut 0 exit code ile biter, syntax error yoktur.
    Evidence: .sisyphus/evidence/task-1-skeleton.txt

  Scenario: Gereksiz bağımlılık yok
    Tool: Bash
    Steps: python3 - <<'PY'
from pathlib import Path
lines = [l.strip() for l in Path('requirements.txt').read_text().splitlines() if l.strip()]
assert lines == ['matplotlib']
PY
    Expected: Assertion hatası yoktur; sadece matplotlib vardır.
    Evidence: .sisyphus/evidence/task-1-requirements.txt
  ```

  **Commit**: NO | Message: `chore: add simple project skeleton` | Files: `requirements.txt`, `route_optimization.py`

- [x] 2. Dijkstra ve basit TSP rotasını uygula

  **What to do**: `route_optimization.py` içinde sabit undirected ağırlıklı grafı tanımla. Şehirler: `Okul`, `Kafe`, `Market`, `Kütüphane`, `Park`, `Yurt`. Kenarlar deterministik ve küçük sayılı mesafelerle tanımlansın. Dijkstra fonksiyonu elle yazılsın ve iki değer döndürsün: en kısa mesafe, yol listesi. Nearest Neighbor fonksiyonu sabit başlangıç `Okul` ve teslimat listesi `['Kafe', 'Market', 'Kütüphane', 'Park']` için sıradaki en yakın teslimat noktasını Dijkstra mesafesine göre seçsin. Eşitlik durumunda şehir adına göre alfabetik seçim yapılsın. Terminale her adım ve toplam mesafe yazdırılsın.
  **Must NOT do**: TSP’yi optimal çözmeye çalışma; NetworkX, heap dışı karmaşık kütüphane, kullanıcı inputu veya class mimarisi ekleme.

  **Recommended Agent Profile**:
  - Category: `quick` - Reason: Tek dosyada küçük algoritma uygulaması.
  - Skills: `[]` - Dijkstra basit Python ile yazılacak.
  - Omitted: `ultrabrain` - Problem zor algoritma tasarımı gerektirmiyor; basit heuristik yeterli.

  **Parallelization**: Can Parallel: NO | Wave 2 | Blocks: Task 3 | Blocked By: Task 1

  **References** (executor has NO interview context - be exhaustive):
  - New file target: `route_optimization.py` - Algoritma, veri ve main demo burada olacak.
  - Algorithm decision: Dijkstra = en kısa yol; Nearest Neighbor = kalan teslimatlar içinde Dijkstra mesafesi en küçük şehri seç.
  - Data decision: Başlangıç `Okul`; teslimatlar `Kafe`, `Market`, `Kütüphane`, `Park`; `Yurt` sadece ara bağlantı/alternatif düğüm olarak kalabilir.

  **Acceptance Criteria** (agent-executable only):
  - [ ] `python3 route_optimization.py` hata vermeden çalışır.
  - [ ] Terminal çıktısında `Başlangıç: Okul` metni bulunur.
  - [ ] Terminal çıktısında `Teslimat sırası:` ve `Toplam mesafe:` metinleri bulunur.
  - [ ] Dijkstra fonksiyonu ulaşılamayan şehir için `float('inf')` ve boş yol döndürecek şekilde güvenli davranır.
  - [ ] Boş teslimat listesi için rota `['Okul']`, toplam mesafe `0` olacak şekilde fonksiyon davranışı tanımlıdır.

  **QA Scenarios** (MANDATORY - task incomplete without these):
  ```
  Scenario: Demo rota üretir
    Tool: Bash
    Steps: python3 route_optimization.py > .sisyphus/evidence/task-2-output.txt
    Expected: Çıktıda Başlangıç, Teslimat sırası ve Toplam mesafe alanları vardır; komut hata vermez.
    Evidence: .sisyphus/evidence/task-2-output.txt

  Scenario: Boş teslimat listesi bozulmaz
    Tool: Bash
    Steps: python3 - <<'PY'
import route_optimization as r
route, total, details = r.nearest_neighbor_route(r.GRAPH, 'Okul', [])
assert route == ['Okul']
assert total == 0
assert details == []
PY
    Expected: Assertion hatası yoktur.
    Evidence: .sisyphus/evidence/task-2-empty-deliveries.txt
  ```

  **Commit**: NO | Message: `feat: implement simple route optimization` | Files: `route_optimization.py`

- [x] 3. Matplotlib görselleştirmesini ekle ve PNG üret

  **What to do**: `route_optimization.py` içine sabit koordinatlar ekle. Örnek koordinatlar anlaşılır olmalı: `Okul=(0,0)`, `Kafe=(1,2)`, `Market=(3,1)`, `Kütüphane=(2,4)`, `Park=(5,3)`, `Yurt=(4,0)`. Tüm grafı gri ince çizgilerle, seçilen rotayı kırmızı kalın çizgiyle çiz. Düğümleri etiketle. Görseli `rota_gorsel.png` olarak kaydet. Otomatik doğrulamada takılmamak için `matplotlib.use('Agg')` veya eşdeğer non-interactive backend kullanılsın; `plt.show()` zorunlu olmasın, `savefig` şarttır.
  **Must NOT do**: İnteraktif grafik, animasyon, harita döşemesi veya karmaşık stil ekleme.

  **Recommended Agent Profile**:
  - Category: `unspecified-low` - Reason: Basit Matplotlib entegrasyonu ve çıktı doğrulama.
  - Skills: `[]` - Ek skill gerekmez.
  - Omitted: `visual-engineering` - Görsel estetik değil, anlaşılır basit çizim hedefleniyor.

  **Parallelization**: Can Parallel: NO | Wave 2 | Blocks: Final Verification | Blocked By: Task 2

  **References** (executor has NO interview context - be exhaustive):
  - File target: `route_optimization.py` - `draw_graph(graph, positions, final_route, output_file='rota_gorsel.png')` benzeri sade fonksiyon ekle.
  - Output target: `rota_gorsel.png` - Proje kökünde oluşturulmalı.
  - Visualization decision: Tüm kenarlar gri, final rota kırmızı/kalın, şehir adları görünür.

  **Acceptance Criteria** (agent-executable only):
  - [ ] `python3 route_optimization.py` sonrası `rota_gorsel.png` oluşur.
  - [ ] `rota_gorsel.png` dosya boyutu 0 byte değildir.
  - [ ] Kod Matplotlib backend yüzünden terminalde takılı kalmaz; `savefig` kullanılır.
  - [ ] Görsel fonksiyonu terminal çıktısını bozmaz.

  **QA Scenarios** (MANDATORY - task incomplete without these):
  ```
  Scenario: PNG çıktısı oluşur
    Tool: Bash
    Steps: rm -f rota_gorsel.png; python3 route_optimization.py > .sisyphus/evidence/task-3-output.txt; python3 - <<'PY'
from pathlib import Path
p = Path('rota_gorsel.png')
assert p.exists()
assert p.stat().st_size > 0
PY
    Expected: `rota_gorsel.png` vardır ve boş değildir.
    Evidence: .sisyphus/evidence/task-3-output.txt

  Scenario: Görsel üretimi tekrar çalıştırmada bozulmaz
    Tool: Bash
    Steps: python3 route_optimization.py > .sisyphus/evidence/task-3-repeat-output.txt
    Expected: Komut tekrar çalışır; mevcut PNG üzerine güvenli şekilde yazar.
    Evidence: .sisyphus/evidence/task-3-repeat-output.txt
  ```

  **Commit**: NO | Message: `feat: add route visualization` | Files: `route_optimization.py`, `rota_gorsel.png`

- [x] 4. Türkçe kısa raporu tamamla (güncelleme: gerçek çıktı + venv notu)

  **What to do**: `README.md` dosyasını Türkçe kısa rapor olarak yaz. Bölümler: Projenin Amacı, Problem Tanımı, Kullanılan Algoritmalar, Dijkstra Nasıl Çalışır?, TSP ve Nearest Neighbor Yaklaşımı, Program Nasıl Çalıştırılır?, Örnek Çıktı, Sonuç. Açıklamalar öğrencinin sözlü anlatabileceği kadar sade olmalı. README içinde “Bu proje gerçek harita kullanmaz; küçük örnek şehir grafı üzerinde çalışır” notu yer alsın.
  **Must NOT do**: Uzun akademik makale yazma; karmaşık matematiksel ispat, İngilizce yoğun terimler veya abartılı iddialar kullanma.

  **Recommended Agent Profile**:
  - Category: `writing` - Reason: Kısa, anlaşılır Türkçe rapor gerekiyor.
  - Skills: `[]` - Ek skill gerekmez.
  - Omitted: `deep` - Kapsam küçük ve açıklama düzeyi basit.

  **Parallelization**: Can Parallel: PARTIAL | Wave 1/2 | Blocks: Final Verification | Blocked By: Task 1; final sample output için Task 2/3 sonrası güncellenmeli

  **References** (executor has NO interview context - be exhaustive):
  - File target: `README.md` - Teslim edilecek kısa rapor.
  - Code source: `route_optimization.py` - README örnek çıktısı gerçek program çıktısıyla uyumlu olmalı.
  - User requirement: Basit olsun; açıklama yaparken zorlanmamalı.

  **Acceptance Criteria** (agent-executable only):
  - [ ] `README.md` Türkçedir.
  - [ ] README’de çalıştırma komutları vardır: `python3 -m venv .venv`, `.venv/bin/pip install -r requirements.txt` ve `.venv/bin/python route_optimization.py`.
  - [ ] README’de Dijkstra ve Nearest Neighbor kısa ve sade anlatılır.
  - [ ] README’de projenin gerçek harita/API kullanmadığı belirtilir.
  - [ ] README’de örnek çıktı bölümü program çıktısıyla tutarlıdır.

  **QA Scenarios** (MANDATORY - task incomplete without these):
  ```
  Scenario: README gerekli başlıkları içerir
    Tool: Bash
    Steps: python3 - <<'PY'
from pathlib import Path
t = Path('README.md').read_text(encoding='utf-8')
required = ['Projenin Amacı', 'Problem Tanımı', 'Dijkstra', 'Nearest Neighbor', 'Program Nasıl Çalıştırılır?', 'Örnek Çıktı', 'Sonuç']
for item in required:
    assert item in t, item
PY
    Expected: Tüm başlıklar README içinde bulunur.
    Evidence: .sisyphus/evidence/task-4-readme-headings.txt

  Scenario: README komutları gerçek çalıştırmaya uygundur
    Tool: Bash
    Steps: .venv/bin/python route_optimization.py > .sisyphus/evidence/task-4-program-output.txt
    Expected: README’de verilen ana komut çalışır ve çıktı üretir.
    Evidence: .sisyphus/evidence/task-4-program-output.txt
  ```

  **Commit**: NO | Message: `docs: add Turkish homework report` | Files: `README.md`

## Final Verification Wave (MANDATORY — after ALL implementation tasks)
> 4 review agents run in PARALLEL. ALL must APPROVE. Present consolidated results to user and get explicit "okay" before completing.
> **Do NOT auto-proceed after verification. Wait for user's explicit approval before marking work complete.**
> **Never mark F1-F4 as checked before getting user's okay.** Rejection or user feedback -> fix -> re-run -> present again -> wait for okay.
- [x] F1. Plan Compliance Audit — oracle (RE-RUN: APPROVE)
- [x] F2. Code Quality Review — unspecified-high (RE-RUN: APPROVE)
- [x] F3. Real Manual QA — unspecified-high (RE-RUN: APPROVE)
- [x] F4. Scope Fidelity Check — deep (RE-RUN: APPROVE)

## Commit Strategy
- Bu klasör git repository değil; commit zorunlu değil.
- Eğer uygulayıcı git repository başlatırsa bile kullanıcıdan açık onay almadan commit oluşturmayacak.
- Önerilen teslim dosyaları: `route_optimization.py`, `requirements.txt`, `README.md`, `rota_gorsel.png`.

## Success Criteria
- Proje tek komutla çalışır: `python3 route_optimization.py`.
- Kod kısa ve açıklanabilir kalır.
- Dijkstra ve TSP/Nearest Neighbor farkı README’de net anlatılır.
- Görselleştirme basit ama anlaşılırdır.
- Teslim paketi hocaya gösterilebilir durumdadır.
