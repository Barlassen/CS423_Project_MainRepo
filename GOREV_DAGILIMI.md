# Görev ve Sorumluluk Dağılımı

**Proje:** Where Does Geometry Break? Classical vs. Learned Document Localization for Smartphone Scanning
**Ders:** CS 423 Computer Vision · Track A (Application)
**Ekip:** Barlas Şen · Cihangir · Gürsel
**Teslim:** 18 Aralık 2026 (rapor + kod ZIP'i LMS'e), ardından sunum

> Kural: Herkesin kendi yöntemi, kendi kodu, kendi rapor bölümü ve kendi sunum bölümü var.
> Bireysel katkı ayrıca notlanıyor; kimin ne yaptığı commit geçmişinden ve bu dosyadan
> net görünmeli. Herkes **kendi GitHub hesabından** commit atsın.

---

## 1. Özet tablo

Proposal'ın 7. bölümündeki (Project schedule) alt görevler üç eşit parçaya bölündü.
Proposal'da "Responsible" sütunu boştu; alt görevler ve yöntemler aynı kaldı, sadece sahipleri yazıldı.

| Kişi | Proposal alt görevleri | Rapor bölümü | Sunum bölümü (~5 dk) |
|---|---|---|---|
| **Gürsel** | Literature and protocol · Data pipeline · Evaluation code and **M1** | Introduction, Related Work, Data, Evaluation Protocol, M1 | Problem, veri, protokol, M1 |
| **Cihangir** | **M2** Hough search · Error analysis and figures | M2, hata analizi, Conclusion | M2, nerede bozuluyor (galeri), sonuç |
| **Barlas** | **M3** segmentation · **M4** corner heatmaps · Full evaluation (CPU timing) | M3, M4, genel sonuç tablosu, CPU süresi | M3/M4, genel sonuçlar, demo |
| **Hepimiz** | Campus set (kişi başı ~50 fotoğraf + etiket) · Slides · Submission | Acknowledgement (katkı + AI beyanı) | — |

---

## 2. Kişi bazında görevler

### Gürsel: Literatür ve protokol, altyapı, M1

Herkes bu altyapıyı kullanacağı için **ilk başlaması gereken iş** bu.

- [ ] **Literatür ve protokol:** kaynaklar [1]–[10]; split, metrikler ve girdi boyutunun
      (384 px) kesinleştirilmesi
- [ ] **Veri yükleyiciler**
  - SmartDoc 2015 Challenge 1: videolardan kareler + kare başına 4 köşe
  - MIDV-500: klip başına ~30 kare (tamamı gerekmez) + köşe etiketleri
  - Kampüs seti: fotoğraf + etiket dosyası
- [ ] **Split** (belge bazlı, kare bazlı değil): her türde `001-003` eğitim, `004` validation,
      `005` test; 5 arka planın hepsinde. Eğitimde her 5. kare.
- [ ] **Değerlendirme kodu** (tüm yöntemler bunu kullanır):
  - JI (Jaccard): SmartDoc'ta belge düzleminde (tahmin ve gerçek dörtgen, gerçek köşelerden
    hesaplanan homografiyle belgenin referans boyutuna taşınır), diğer setlerde görüntü koordinatında
  - Ortalama JI ve JI ≥ 0.9 olan karelerin oranı
  - Köşe hatası (sayfa köşegenine oranla)
  - Kare başına CPU süresi
  - Ortak düzleştirme adımı: 4 köşe → homografi → sayfa gerçek en-boy oranında
- [ ] **M1 (kontur baseline):** Canny → morfolojik kapama → en büyük konveks kontur → 4 köşe

**Bitti sayılır:** Herhangi bir yöntem `(görüntü) → 4 köşe` fonksiyonu verdiğinde tek komutla
üç test setinde tüm metrikler çıkıyor.

### Cihangir: M2, hata analizi

- [ ] **M2 (Hough dörtgen arama):** Canny → `HoughLinesP` → çizgileri yaklaşık yatay/dikey
      gruplara ayır → yönelim başına en güçlü çizgileri tut, açı ve ofsete göre birbirine çok
      yakın olanları ele → 2 yatay × 2 dikey dörtlüleri dene → kenar desteği, konvekslik ve
      alana göre puanla → kesişimler köşe
- [ ] Köşe kadraj dışındaysa çizgi kesişimiyle görüntü dışına yerleştirme
- [ ] Eşiklerin **sadece validation** setinde ayarlanması (test'e bakılmaz)
- [ ] İki ana eşik için duyarlılık analizi (M1 ve M2): eşik değişince JI nasıl değişiyor
- [ ] Hata analizi: SmartDoc arka plan bazında, MIDV-500 koşul bazında, kampüs yüzeyi bazında
      tablolar + tipik hata örnekleri galerisi (düşük kontrast, dağınık arka plan, el,
      bulanıklık, kadraj dışı köşe). En az 3 hata türü örnekle gösterilmeli.

- [ ] Raporun **Conclusion** bölümü (hata analizinden çıkan sonuçlar)

**Bitti sayılır:** M2 üç test setinde çalışıyor, süresi makul, hata galerisi hazır.

### Barlas: M3 + M4, tam değerlendirme ve süre ölçümü

- [ ] **M3 (segmentasyon):** U-Net + ImageNet ön eğitimli MobileNetV3 encoder, sayfa maskesi
      tahmini, maskeye dörtgen oturtma. Colab, 384 px girdi, 3 seed.
- [ ] **M4 (köşe heatmap):** Aynı encoder + 4 kanallı heatmap başlığı, soft-argmax ile köşe.
      Colab, 3 seed.
- [ ] Öğrenen modeller için ortalama ± std (3 seed)
- [ ] **Tam değerlendirme:** 4 yöntem × 3 test seti koşusu, genel sonuç tablosu
- [ ] **CPU süre ölçümü:** 4 yöntem aynı laptopta, aynı koşulda; model boyutları
- [ ] **Demo:** telefon fotoğrafından düzleştirilmiş taramaya

**Bitti sayılır:** M3 SmartDoc testinde JI ≥ 0.95; M3/M4 üç test setinde değerlendirilmiş.

### Hepimiz: Kampüs seti, slaytlar, teslim

- [ ] Kişi başı ~50 fotoğraf: kampüste farklı yüzeylerde (masa, zemin, duvar, dağınık masa)
      kişisel bilgi içermeyen belgeler. **Kadrajda insan olmasın.**
- [ ] Kendi fotoğraflarının 4 köşesini etiketle (sırası: sol üst, sağ üst, sağ alt, sol alt)
- [ ] Toplam hedef ~150 fotoğraf; sıkışırsak 80 (kişi başı ~27).
- [ ] Herkes kendi slaytlarını hazırlar; rapor ve slaytlar 17 Aralık'ta birlikte birleştirilir.
- [ ] Rapor (IEEE formatı) + kod ZIP'i + README birlikte kontrol edilip 18 Aralık'ta LMS'e yüklenir.

---

## 3. Takvim

| Tarih | Gürsel | Cihangir | Barlas |
|---|---|---|---|
| **4-5 Ara** | Literatür ve protokol, SmartDoc indirme, yükleyicilere başla | M2'ye başla | İş bölümü, repo |
| **5-8 Ara** | Değerlendirme kodu + M1 | M2 ilk sürüm | Kampüs fotoğrafları, Colab iskeleti *(9 Ara CS 321 teslimi)* |
| **10-12 Ara** | MIDV-500 + kampüs yükleyicisi, M1 tüm setlerde | M2 ayarı (validation) | M3 eğitimi → M4 eğitimi |
| **13-14 Ara** | **Kod dondurma.** Değerlendirme kodu desteği | M2 son hali | 4 yöntem × 3 test setinde tam değerlendirme, CPU süre ölçümü |
| **15 Ara** | Introduction + Related Work taslağı | Hata tabloları + galeri | Genel sonuç tablosu, demo |
| **16 Ara** | Kendi rapor bölümleri | Kendi rapor bölümleri + Conclusion | Kendi rapor bölümleri |
| **17 Ara** | Kendi slaytları | Kendi slaytları | Kendi slaytları |
| **17 Ara akşam** | **Hepimiz:** rapor ve slaytların birleştirilmesi, prova | | |
| **18 Ara** | **Rapor + kod ZIP'i LMS'e** | | |

Kampüs fotoğrafları ve etiketleri herkes için en geç **12 Aralık**.

---

## 4. Rapor (IEEE, 6-10 sayfa)

| Bölüm | Yazan |
|---|---|
| Introduction, Related Work | Gürsel |
| Data, Evaluation Protocol | Gürsel |
| Methods: M1 | Gürsel |
| Methods: M2 | Cihangir |
| Methods: M3, M4 | Barlas |
| Results: genel tablo, CPU süresi | Barlas |
| Results: hata analizi ve galeri | Cihangir |
| Conclusion | Cihangir |
| Abstract | Hepimiz, birleştirme sırasında |
| **Acknowledgement** (zorunlu: kim ne yaptı + AI kullanım beyanı) | Herkes kendi satırını yazar |

---

## 5. Sunum (10-15 dk, 10-15 slayt): herkes kendi bölümünü anlatır

Herkes kendi yaptığı işi anlatır; kişi başı süre eşit (~5 dk, 4-5 slayt). Cihangir'in bölümü
yöntem sırasına uymak için ikiye ayrıldı (M2 yöntemlerle, hata analizi sonuçlardan sonra).

| Sıra | Konuşan | Slaytlar | Süre |
|---|---|---|---|
| 1 | **Gürsel** | Problem ve araştırma sorusu, ilgili çalışmalar, veri setleri ve split, değerlendirme protokolü, M1 | ~5 dk |
| 2 | **Cihangir** | M2: Hough dörtgen arama, kadraj dışı köşe | ~2 dk |
| 3 | **Barlas** | M3 ve M4, genel sonuç tablosu (4 yöntem × 3 set) ve CPU süreleri, canlı demo | ~5 dk |
| 4 | **Cihangir** | Hata analizi: nerede bozuluyor? (galeri), sonuç | ~3 dk |

Herkes kendi bölümündeki sorulara cevap verir. Slaytlar **17 Aralık**'ta birleştirilip bir kez prova edilir.

---

## 6. Yedek plan (proposal'daki gibi)

| Sorun | Yapılacak |
|---|---|
| M4 eğitimi yetişmezse | M4 çıkarılır; M1, M2, M3 Track A minimumunu karşılar |
| Kampüs etiketleme uzarsa | 80 fotoğrafa inilir |
| Colab yavaş/kararsız | 256 px girdi, daha küçük encoder |
| Hough çok yavaş | Yönelim başına çizgi sayısı sınırlanır, yakın çizgiler elenir |

---

## 7. Çalışma kuralları

- Herkes kendi dalında çalışır, `main`'e PR ile birleştirir. Kod dondurma 14 Aralık.
- Test setine bakarak ayar yapılmaz; tüm ayarlar validation'da.
- Veri setleri (büyük dosyalar) repoya konmaz; indirme talimatı README'de olur.
- Sorun ya da gecikme olursa gruba hemen yazılır. Takvimdeki bir tarih kaçacaksa bir gün önceden haber verilir.
