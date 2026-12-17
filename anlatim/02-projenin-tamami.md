# CS 423 Projesi — Baştan sona ne yaptık, neden yaptık?

*17 Aralık 2026 · Kaynak: `Barlassen/CS423-DocLoc` reposunun 17 Aralık hali (kod, rapor, sonuç dosyaları)*

Piksel, perspektif ve "köşe bulmak ne demek" kısmı [01-problem.md](01-problem.md) içinde. Bu dosya
projenin geri kalanını anlatıyor. Senin bölümün (M3, M4, eğitim, sonuçlar) en ayrıntılı kısım.

**İçindekiler:** [1 Özet](#1-bir-dakikalık-özet) · [2 Hipotez](#2-ne-bekliyorduk-ne-çıktı) ·
[3 Veri](#3-veri) · [4 Metrikler](#4-nasıl-ölçtük) · [5 M1](#5-m1--kontur-gürsel) ·
[6 M2](#6-m2--hough-cihangir) · [7 M3/M4 ortak](#7-m3-ve-m4ün-ortak-kısmı-senin-kısmın) ·
[8 M3](#8-m3--segmentasyon) · [9 M4](#9-m4--köşe-haritaları) · [10 Eğitim](#10-eğitim) ·
[11 Sonuçlar](#11-sonuçlar) · [12 Hata analizi](#12-hata-analizi-cihangir) ·
[13 Sınırlar](#13-sınırlar-bunları-biz-söyleyelim) · [14 Sorular](#14-gelebilecek-sorular-ve-cevapları) ·
[15 Ezber kartı](#15-ezber-kartı)

---

## 1. Bir dakikalık özet

Telefonla belge tararken uygulama önce kağıdın 4 köşesini bulur, sonra sayfayı düzleştirir. Köşe
bulma yanlışsa tarama bozuk çıkar. Biz bu köşe bulma adımı için **iki klasik, iki öğrenen yöntemi**
aynı veri, aynı bölme ve aynı metrikle karşılaştırdık:

| | Yöntem | Tek cümleyle | Yapan |
|---|---|---|---|
| **M1** | Kontur | Kenarları bul, en büyük kapalı şekli al, 4 köşeye indir | Gürsel |
| **M2** | Hough | Düz çizgileri bul, 4 çizgiyi kesiştir, en iyi dörtgeni seç | Cihangir |
| **M3** | Segmentasyon (U-Net) | Her piksele "kağıt mı?" diye sor, çıkan maskeye dörtgen oturt | Barlas |
| **M4** | Köşe haritası | Her köşe için bir olasılık haritası üret, haritanın ortalama konumunu al | Barlas |

**Ana bulgu:** Eğitim verisine benzeyen testte (SmartDoc) M3 açık ara birinci (0.984). Hiç görülmemiş
türden testte (MIDV-500, kimlik belgeleri) sıralama değişiyor: M2 birinci (0.690), M3 0.414'e düşüyor.

**Tek cümlelik ders:** Klasik yöntem *varsayımı* bozulunca, öğrenen yöntem *eğitim verisinden
uzaklaşınca* çöküyor. Projenin adı (*Where Does Geometry Break?*) bunu soruyor.

---

## 2. Ne bekliyorduk, ne çıktı?

Proposal'da sonuçları önceden tahmin etmiştik. Sunumda anlatması kolay bir hikâye:

| Beklenti | Sonuç |
|---|---|
| M3 ve M4 SmartDoc'ta ≥ 0.95 alır | ✅ M3 0.984, M4 0.952 (M4 kıl payı) |
| M1 ve M2 arka plan 01–04'te öğrenenlere yetişir | ❌ Yetişemedi. M2 arka plan 04'te 0.547, M1 arka plan 02'de 0.733 |
| Klasikler arka plan 05'te geride kalır | ✅ Tamamen çöktüler: 0.197 ve 0.120 |
| MIDV-500'e geçişte ne olur? (açık soru) | Öğrenenler sert düştü, M2 öne geçti |
| Kadraj dışı köşeyi yalnızca M2 bulabilir | Doğru, ama pratikte az işe yaradı |
| Üç test seti | ⚠️ İki set. Kampüs fotoğrafları yetişmedi, raporda sınır olarak yazılı |

---

## 3. Veri

### SmartDoc 2015: eğitim, ayar ve test

- 6 belge türü × 5 sayfa × 5 arka plan = **150 video, 24.889 kare**. A4 kağıtlar, 1920×1080, tabletle çekilmiş.
- Her karede 4 köşenin doğru yeri hazır geliyor. Buna **ground truth** denir.

| Bölme | Sayfalar | Kare | Ne için |
|---|---|---:|---|
| Train | 001–003 | 14.926 (her 5. kare → 3.018) | Ağları eğitmek |
| Validation | 004 | 4.908 | Eşik ayarı, en iyi epoch'u seçmek |
| Test | 005 | 5.055 | Yalnızca son ölçüm |

**Neden sayfaya göre böldük?** Bir videonun ardışık kareleri neredeyse aynıdır. Kareleri rastgele
dağıtsaydık testteki karenin ikizi eğitimde olurdu ve model ezberle yüksek puan alırdı. Buna
**veri sızıntısı (leakage)** denir. Ders yönergesi de bunu özellikle istiyor.

**Neden her 5. kare?** Yine benzerlik yüzünden: kalan kareler az yeni bilgi verir, eğitim süresini
beşe katlar. Testte ise bütün kareleri kullandık.

**Zayıf nokta:** Beş arka plan üç bölmede de var. Yani SmartDoc "yeni sayfaya" genellemeyi ölçer,
"yeni ortama" genellemeyi ölçmez. MIDV-500 bu yüzden var.

### MIDV-500: yalnızca test

- 50 kimlik belgesi türünden 10'u, her biri 10 klip = **3.000 kare**.
- Beş koşul, iki telefon. İlk harf koşul, ikinci harf telefon (S veya A):
  **T** masa · **K** klavye · **H** elde · **P** kısmen kadraj dışı · **C** dağınık zemin.
- Hiçbir yöntem bu sette eğitilmedi ya da ayarlanmadı. Buradaki düşüşe **alan kayması (domain
  shift)** denir: test verisi eğitim verisinden farklı bir dünyadan geliyor.

---

## 4. Nasıl ölçtük?

Her yöntem aynı arayüze uyuyor: `predict(görüntü) → 4 köşe` ya da `None` (bulamadım). Tek bir
değerlendirme kodu hepsini ölçüyor, böylece fark yöntemden geliyor.

### JI (Jaccard index, diğer adıyla IoU): ana metrik

```
JI = tahmin ile gerçeğin kesişim alanı / birleşim alanı
1.0 = kusursuz örtüşme     0 = hiç örtüşmüyor ya da yöntem "bulamadım" dedi
```

- **JI ≥ 0.9 oranı:** Karelerin yüzde kaçında tarama gerçekten kullanılabilir? Ortalama bunu gizleyebilir.
- **SmartDoc'ta belge düzleminde** hesaplanıyor: homografiyle önce sayfa düz dikdörtgene çevriliyor.
  Yoksa kameraya yakın kenar daha çok piksel kapladığı için fazla ağırlık alırdı. Benchmark'ın tanımı bu.
- **MIDV-500'de görüntü koordinatında** hesaplanıyor. Bu yüzden iki setin sayılarını birebir kıyaslama;
  aynı set içindeki sıralamayı kıyasla.

### Köşe hatası (CE)

Dört köşenin ortalama uzaklığı / sayfanın köşegeni. M3'ün %0.51'i, köşegenin iki yüzde biri kadar hata demek.

- Köşe listesi hangi köşeden başlarsa başlasın en iyi döngüsel kaydırma alınıyor (dönük belgeler için).
- **Tuzak:** Yalnızca tespit yapılan karelerde hesaplanıyor. M2 SmartDoc'ta 496 karede sustu; o kareler
  CE'sine girmiyor ama JI'sına 0 olarak giriyor. CE'yi "tespit yok" sayısıyla birlikte oku.

### Düzleştirme (ortak adım)

4 köşe → homografi → tepeden görünüm (`rectify.py`). Sayfanın en-boy oranı Zhang & He (2007)
yöntemiyle 4 köşeden tahmin ediliyor. Dört yöntemde aynı, o yüzden karşılaştırmayı etkilemiyor.

---

## 5. M1 — Kontur (Gürsel)

**Varsayım:** Sayfanın kenarı görüntüdeki en büyük kapalı şekildir.

```
küçült (640 px) → gri → Gaussian blur → Canny → closing → konturlar → en büyük uygun dörtgen
```

| Adım | Neden |
|---|---|
| Gaussian blur 5×5 | Gürültüyü yumuşatır, yoksa Canny her noktaya kenar der |
| Canny | Parlaklığın aniden değiştiği yerleri bulur. Üst eşik `tc`, alt eşik `tc/2` |
| Closing (k×k) | Parmak ya da parlamayla kopan kenar parçalarını birleştirir |
| Convex hull + Douglas-Peucker | Pürüzlü konturu 4 köşe kalana kadar sadeleştirir |

**Ayar:** Validation'da 81 kombinasyonluk grid search → `tc = 30`, `k = 19`, JI 0.804.

**Nerede bozuluyor:** Dağınık zeminde en büyük şekil kağıt değildir. MIDV-500 dağınık karelerinde JI
0.078. Closing, kartı arkasındaki dokuyla birleştiriyor; tahminlerinin %72'si kartın iki katından büyük.

---

## 6. M2 — Hough (Cihangir)

**Varsayım:** Sayfanın dört kenarı düz çizgidir. Kapalı şekil gerekmez; çizginin bir parçası görünse yeter.

1. Aynı ön işlem ve Canny.
2. **Hough dönüşümü:** Her kenar pikseli, üzerinden geçebilecek çizgilere "oy" verir. Çok oy alan çizgi
   gerçektir. Parça parça görünen kenar bile yeterince oy toplar.
3. Çizgiler yönlerine göre **iki aileye** ayrılır (karşılıklı kenar çiftleri), benzerler birleştirilir,
   aile başına en güçlü 16'sı kalır.
4. Her aileden 2 çizgi seçilir: C(16,2)² = **en fazla 14.400 aday dörtgen**. Köşeler çizgi kesişimleridir.
5. Her aday puanlanır ve en yükseği seçilir:

```
puan = kenar desteği × alan^(1/4) × (1 − ½ · açı bozukluğu)
       kenarın ne       büyük olanı     köşeler 90°'den
       kadarı gerçek?   hafifçe seç     uzaksa cezalandır
```

**Ayar:** `tc = 30`, Hough eşiği `th = 50`, validation JI 0.800. Tropin vd. (2021) yönteminin basitleştirilmiş hali.

**Güçlü yanı:** Dağınıklık. Aynı MIDV-500 karelerinde M1 0.078, M2 0.761. Köşeyi görüntünün dışına da koyabilir.

**Nerede bozuluyor:** Kenar görünmüyorsa (beyaz kağıt, açık masa) oy verecek piksel yok. Sahnede başka
düz kenarlı nesne varsa (gitar sapı, yapışkan notlar) ona kilitlenebiliyor.

---

## 7. M3 ve M4'ün ortak kısmı (senin kısmın)

İki model **aynı encoder'ı, aynı girdiyi ve aynı eğitim verisini** kullanıyor. Farklı olan yalnızca
decoder, çıktı ve loss. Bilerek böyle: aradaki fark "maske mi, köşe haritası mı?" sorusundan gelsin.

- **Girdi:** Görüntü 384×384'e, en-boy oranı korunmadan sıkıştırılıyor. Köşeler genişlik ve yüksekliğe
  bölünüp 0–1 arası saklanıyor; geri dönmek için tek çarpma yetiyor.
- **Encoder: MobileNetV3-Large.** Görüntüden özellik çıkaran kısım. Telefon için tasarlanmış hafif bir
  ağ, çünkü problem telefonda çalışacak bir tarayıcı.
- **Transfer öğrenme:** Encoder sıfırdan değil, ImageNet'te eğitilmiş ağırlıklarla başlıyor. Kenar, doku
  ve şekil tanımayı zaten biliyor; biz belge için ince ayar (fine-tune) yapıyoruz. 3.018 kareyle bu kadar
  hızlı yüksek sonuca çıkmasının makul açıklaması bu (ön eğitimsiz denemedik).

**Ne hazır, ne bizim?** (sorulabilir)

- *Hazır:* encoder (`timm`) ve M3'ün U-Net'i (`segmentation_models_pytorch`).
- *Bizim:* M4'ün decoder'ı, loss'lar, maskeden dörtgen çıkarma, veri artırma ve eğitim kodu.

---

## 8. M3 — Segmentasyon

Kod: `docloc_learned/m3.py`

### Ağ

**U-Net** iki kollu: encoder görüntüyü küçültüp "burada ne var?" sorusunu çözer, decoder tekrar
384×384'e büyütüp "tam olarak nerede?" sorusunu. Aradaki **skip connection**'lar küçültürken kaybolan
ince ayrıntıyı decoder'a taşır. Çıktı: her piksel için kağıt olma olasılığı.

### Loss: BCE + Dice

- **BCE** her piksele ayrı bakar: doğru sınıfladın mı?
- **Dice** bütüne bakar: tahmin maskesi ile gerçek maske ne kadar örtüşüyor? Kağıt görüntünün küçük bir
  kısmıysa, BCE "her yer arka plan" diyerek düşük kalabilir; Dice bunu engeller.

### Maskeden köşeye

1. Olasılık > 0.5 → ikili maske.
2. En büyük bağlı parça kalır. Alanın %0.2'sinden küçükse "tespit yok".
3. Convex hull → Douglas-Peucker ile 4 köşe.
4. **Kenar iyileştirme:** 384 px'te bir piksel, orijinal karede yatayda 5 piksele denk gelir. Bu yüzden her
   kenarın **orta %80'indeki** sınır noktalarına en küçük karelerle doğru oturtulur, köşeler doğruların
   kesişiminden yeniden hesaplanır. Uçları atıyoruz ki köşedeki parmak doğruyu çekmesin.

**Sınırı:** Maske görüntünün dışına çıkamaz, yani kadraj dışı köşeyi doğru yere koyamaz.

---

## 9. M4 — Köşe haritaları

Kod: `docloc_learned/m4.py`

### Ağ

Encoder'ın dört ölçekteki özellikleri 64 kanala indirilip yukarıdan aşağı toplanır (**FPN** tarzı hafif
decoder). Çıktı **dört adet 96×96 harita**, her köşe için bir tane. Tam çözünürlüğe çıkmadığı için
M3'ten hafif: 3.12M parametreye karşı 6.69M.

### Soft-argmax: en önemli kavram

Haritada "en yüksek nokta nerede?" sorusunun düz cevabı **argmax**'tır. İki sorunu var: türevi yok, yani
ağ bununla eğitilemez; bir de yalnızca tam piksel verir (bir harita pikseli orijinalde yatayda 20 piksel).

**Soft-argmax:** Haritayı softmax ile olasılığa çevir (toplamı 1), sonra **konumların ağırlıklı
ortalamasını** al:

```
x = Σ olasılık(p) · x(p)        y = Σ olasılık(p) · y(p)

Örnek: x=10'da 0.75, x=11'de 0.25 → x = 10.25   (piksel altı hassasiyet)
```

Türevlenebilir olduğu için ağ doğrudan köşe koordinatı hatasıyla, uçtan uca eğitilir.

**Zayıflığı da buradan geliyor:** Ağ kararsızsa harita yayılır, ortalama da hiçbir köşeye denk gelmeyen
*orta* bir noktaya düşer. Dört köşe birden ortaya çekilince dörtgen büzüşür. MIDV-500'de tam bu görüntü
var: tahmin alanı gerçeğin medyan 0.20'si. Ayrıca her zaman bir cevap verir, "bulamadım" diyemez.

### Loss: L1 + 0.01 × harita hatası

- **L1:** tahmin köşe ile gerçek köşe arasındaki fark. Asıl hedef.
- **Harita terimi:** haritanın, gerçek köşenin etrafında dar bir Gaussian tepe (σ = 2) gibi görünmesini
  ister. L1 tek başına yalnızca ortalamaya bakar; yayvan bir harita da doğru ortalamayı verebilir.
- Kadraj dışındaki köşeler harita teriminden çıkarılır, çünkü harita onları gösteremez.

### M3 ile M4 yan yana

| | M3 | M4 |
|---|---|---|
| Ağın çıktısı | Sayfa maskesi (384×384) | 4 köşe haritası (96×96) |
| Köşeler | Maskeden geometriyle, sonradan | Ağın kendisinden, uçtan uca |
| Bilgi kaynağı | Bütün sayfanın pikselleri | Yalnızca köşeler |
| Parametre / tek thread CPU | 6.69M / 157 ms | 3.12M / 64 ms |
| "Bulamadım" diyebilir mi | Evet | Hayır |

---

## 10. Eğitim

| Ayar | Değer | Neden |
|---|---|---|
| Optimizer | AdamW, lr 5e-4, weight decay 1e-4 | Fine-tuning için standart; weight decay ezberi azaltır |
| LR planı | Cosine decay | Başta büyük, sonda küçük adım: hızlı başla, hassas bitir |
| Batch | 16 | Laptop belleği |
| Epoch | M3: 6, M4: 12 | Bir koşu yaklaşık 25 dakika olsun diye, yani eşit süre bütçesi |
| Model seçimi | Validation JI'sı en yüksek epoch | Test seti seçimde kullanılmaz |
| Seed | 0, 1, 2 | Tek koşu şans olabilir; ortalama ± std veriyoruz |
| Donanım | Apple M2 GPU, altı koşu toplam 150.6 dk | Yönerge bütçenin yazılmasını istiyor |

**Veri artırma (augmentation):** Rastgele dönme (±10°), ölçek, kaydırma, köşe oynatma, parlaklık,
kontrast, renk, blur. Model aynı kareyi her seferinde biraz farklı görüyor. Görüntü dönünce köşeler de
aynı homografiyle dönüyor, maske köşelerden yeniden çiziliyor; üçü hep tutarlı.

**Loglardan okunanlar:**

- M3 ilk epoch'ta validation JI 0.98'e ulaştı, sonrası ince ayar. Final: 0.9870 ± 0.0004.
- M4: 0.9707 ± 0.0066. Son train loss ≈ 0.002, validation loss ≈ 0.02. On katlık fark **aşırı öğrenme**
  işareti; seed'ler arası fark da M3'ten büyük.

---

## 11. Sonuçlar

### Ana tablo

| | SmartDoc JI | ≥0.9 | CE | MIDV-500 JI | ≥0.9 | CPU (1 thread) |
|---|---:|---:|---:|---:|---:|---:|
| M1 | 0.782 | %75.0 | %24.98 | 0.242 | %0.1 | **4.3 ms** |
| M2 | 0.767 | %67.3 | %10.49 | **0.690** | **%53.6** | 14.0 ms |
| M3 | **0.984 ± 0.001** | **%97.9** | **%0.51** | 0.414 ± 0.092 | %9.7 | 156.9 ms |
| M4 | 0.952 ± 0.004 | %94.5 | %1.72 | 0.275 ± 0.059 | %3.1 | 64.3 ms |

### SmartDoc, arka plana göre

| Arka plan | M1 | M2 | M3 | M4 |
|---|---:|---:|---:|---:|
| 01 | 0.861 | 0.910 | 0.991 | 0.985 |
| 02 | 0.733 | 0.880 | 0.986 | 0.979 |
| 03 | 0.921 | 0.938 | 0.993 | 0.986 |
| 04 (düşük kontrast) | 0.899 | **0.547** | 0.988 | 0.817 |
| 05 (düşük kontrast + nesneler) | **0.197** | **0.120** | 0.939 | 0.949 |

- **M1 neden M2'nin üstünde görünüyor?** M2 arka plan 01, 02 ve 03'te M1'den iyi. Ortalamayı 04
  düşürüyor. Tek sayıyla yetinmeyip koşullara ayırmamızın sebebi tam bu.
- **M1'in CE'si neden daha kötü?** M1 SmartDoc'ta her karede cevap veriyor ve yanlışsa çok uzağa
  gidiyor. M2 çoğu zaman susuyor.

### MIDV-500'de sıralama neden değişti?

- Düz masada M3 hâlâ iyi (0.862 ve 0.797). Klavye, el, dağınık zemin ve kısmi görünümde düşüyor.
- M3 ve M4 yalnızca beş masa üstünde A4 kağıt gördü. Küçük, parlak bir kart, klavye önünde ve dikey
  karede onlar için yeni bir dünya. Dikey kareyi 384×384'e sıkıştırmak da görüntüyü eğitimdekinin tersi
  yönde bozuyor.
- M2'nin bilgisi "kenarlar düzdür". Bu kartta da doğru.
- Öğrenenler burada **kararsız**: M3'ün üç seed'i 0.309 ile 0.478 arasında. Tek seed'le rapor yazsaydık
  yanıltıcı olurdu.

### Hız

Süre `predict()` çağrısının tamamı (boyutlandırma ve son işlem dahil), 500 kare, 10 ısınma karesi, medyan.
Telefonda GPU varsaymamak ve adil olmak için CPU'da tek thread. M3, SmartDoc'ta M2'nin yaklaşık 11 katı
süreyle +0.2 JI getiriyor; MIDV-500'de bu ek süre hiçbir şey kazandırmıyor.

---

## 12. Hata analizi (Cihangir)

| Kategori | M1 | M2 | M3 | M4 | Ne oluyor |
|---|---:|---:|---:|---:|---|
| Düşük kontrast, SmartDoc | 0.382 | 0.261 | **0.953** | 0.864 | Kenar yok → klasikler çöküyor |
| Dağınık zemin, MIDV | 0.078 | **0.761** | 0.189 | 0.189 | En büyük şekil kağıt değil → M1 çöküyor |
| Elde tutma, MIDV | 0.365 | **0.688** | 0.504 | 0.361 | M1 kartı elle birleştiriyor |
| Köşe kadraj dışı, MIDV | 0.259 | **0.375** | 0.213 | 0.102 | Hepsi zayıf |
| Hareket bulanıklığı, SmartDoc | 0.792 | 0.714 | **0.984** | 0.950 | Tek başına sorun **değil** |

**Hata biçimleri birbirinden farklı (MIDV-500):** M1 fazla büyük seçiyor (medyan alan 2.49 kat), M2'nin
medyanı doğru boyda (0.99), M3 kartın bir kısmını buluyor (0.39), M4 içeri büzüşüyor (0.20).

**Kadraj dışı:** M2 köşeyi dışarı koyabiliyor, ama sayfanın %50–99'u görünürken JI'sı 0.280'de kalıyor.
Görünen iki-üç kenar sahnedeki diğer çizgilerle yarışıyor.

---

## 13. Sınırlar (bunları biz söyleyelim)

1. Kampüs seti yetişmedi; iki test seti var.
2. SmartDoc'ta test arka planları eğitimde de var.
3. MIDV-500'ün 50 türünden 10'u kullanıldı, hepsi kimlik belgesi.
4. M3/M4'ün MIDV-500'deki düşüşünde birkaç şey aynı anda değişiyor (belge türü, zemin, dikey kare).
   **Hangisinin ne kadar etkilediğini ayrı ayrı test etmedik.** Kesin sebep söyleme.
5. Kısa eğitim, tek makinede süre ölçümü.
6. Belge hiç görünmüyorsa "belge yok" demek de 0 alıyor; protokol bunu ödüllendirmiyor.

**Gelecek iş:** Daha çeşitli eğitim verisi, en-boy oranını koruyan boyutlandırma, M3 maskesi + M2 çizgi
araması birleşimi, kenarı boşluklu tuvalde M4 (kadraj dışı köşe için), güven skoru.

---

## 14. Gelebilecek sorular ve cevapları

**Neden iki klasik yöntem?** M1 yönergenin istediği basit baseline. M2 daha güçlü bir klasik yöntem;
"klasik zayıf" sonucunun yalnızca zayıf bir baseline'dan gelmediğini görmek için. MIDV-500'de birinci çıktı.

**M3 neden M4'ten iyi?** Ölçtüğümüz: JI daha yüksek, seed farkı daha küçük, M4'te aşırı öğrenme var.
Makul açıklama: M3 bütün sayfanın piksellerinden öğreniyor ve dörtgeni uzun kenarlara oturtuyor, M4 dört
noktaya bağlı. Bunu ayrı bir deneyle kanıtlamadık, öyle söyle.

**M4 hiç daha iyi değil mi?** Arka plan 05'te az farkla önde (0.949'a 0.939), yaklaşık 2.4 kat hızlı ve
yarı boyutta.

**Literatürle kıyas?** LDRNet 0.985, HU-PageScan 0.992; M3 0.984 ile aynı aralıkta. Birebir kıyas değil:
onlar 150 videonun tamamında ölçtü, biz test ayırdığımız 30 videoda.

**Neden 384 px?** Hız ve bellek dengesi. Kaybolan hassasiyeti M3'te doğru oturtma, M4'te soft-argmax geri
kazandırıyor.

**M3/M4'ü MIDV-500'de eğitseniz düzelmez miydi?** Muhtemelen düzelirdi, ama o zaman "eğitimde görmediği
veride ne olur?" sorusunu ölçemezdik. MIDV-500'ü bilerek yalnızca teste ayırdık.

**Eşikleri test setinde ayarladınız mı?** Hayır. Validation'da, 505 karede. M2'nin elle seçilen diğer
sabitlerinde de sentetik görüntüler ve validation kareleri kullanıldı.

**Klasiklerde neden ± yok?** Rastgelelik içermiyorlar; tekrar çalıştırınca aynı sonuç çıkıyor. Onlar için
eşik duyarlılığını raporladık.

**Kötüye kullanım?** Yöntem metin okumuyor, ama kimlik belgesinin izinsiz kopyalanmasında kullanılabilir.
Raporun veri bölümünde yazıyor.

**Gerçek bir uygulama için hangisini seçersin?** Yalnızca masada A4 ise M3 (ya da hız için M4). Ne geleceği
belli değilse ve yeni eğitim verisi yoksa M2. En iyisi muhtemelen ikisinin birleşimi.

---

## 15. Ezber kartı

- 4 yöntem, 2 veri seti, 3 seed · test: 5.055 + 3.000 kare
- SmartDoc: **M3 0.984** > M4 0.952 > M1 0.782 > M2 0.767
- MIDV-500: **M2 0.690** > M3 0.414 > M4 0.275 > M1 0.242
- Tek thread: 4.3 / 14 / 157 / 64 ms (M1 / M2 / M3 / M4)
- M1 dağınıklıkta, M2 düşük kontrastta, M3 ve M4 alan kaymasında bozuluyor
- M3 = maske + doğru oturtma, loss BCE + Dice · M4 = harita + soft-argmax, loss L1 + 0.01 × harita

## Kendini sına

Cevaba bakmadan, yüksek sesle:

1. Projeyi 60 saniyede anlat.
2. Kareleri rastgele bölseydik ne olurdu?
3. Argmax yerine neden soft-argmax? Bu seçim MIDV-500'de neye yol açıyor?
4. M3'te ağ maskeyi verdikten sonra 4 köşeye nasıl geçiyoruz? Kenarların uçlarını neden atıyoruz?
5. M1'in SmartDoc JI'sı M2'den yüksek. O zaman M1 daha mı iyi?
6. MIDV-500'de sıralama neden değişti? Bunun ne kadarını kanıtladık, ne kadarı yorum?
