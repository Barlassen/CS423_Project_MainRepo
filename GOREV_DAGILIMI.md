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

| Kişi | Kod | Rapor bölümü | Sunum bölümü |
|---|---|---|---|
| **Gürsel** | Veri yükleyiciler, split, değerlendirme kodu, **M1 (kontur)** | Data, Evaluation Protocol, M1, genel sonuç tablosu | Veri + protokol + M1 + genel sonuçlar |
| **Cihangir** | **M2 (Hough dörtgen arama)**, eşik ayarı, duyarlılık analizi | M2, hata analizi (klasik yöntemler) | M2 + hata galerisi |
| **Barlas** | **M3 (segmentasyon) + M4 (köşe heatmap)**, CPU süre ölçümü, demo | Introduction, Related Work, M3/M4, Conclusion, birleştirme | Giriş + M3/M4 + demo + sonuç |
| **Hepimiz** | Kampüs seti: kişi başı ~30 fotoğraf + köşe etiketleme | Acknowledgement (katkı + AI beyanı) | — |

---

## 2. Kişi bazında görevler

### Gürsel: Altyapı + M1

Herkes bu altyapıyı kullanacağı için **ilk başlaması gereken iş** bu.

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
- [ ] Genel sonuç tablosu: 4 yöntem × 3 test seti

**Bitti sayılır:** Herhangi bir yöntem `(görüntü) → 4 köşe` fonksiyonu verdiğinde tek komutla
üç test setinde tüm metrikler çıkıyor.

### Cihangir: M2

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

**Bitti sayılır:** M2 üç test setinde çalışıyor, süresi makul, hata galerisi hazır.

### Barlas: M3 + M4, süre ölçümü, birleştirme

- [ ] **M3 (segmentasyon):** U-Net + ImageNet ön eğitimli MobileNetV3 encoder, sayfa maskesi
      tahmini, maskeye dörtgen oturtma. Colab, 384 px girdi, 3 seed.
- [ ] **M4 (köşe heatmap):** Aynı encoder + 4 kanallı heatmap başlığı, soft-argmax ile köşe.
      Colab, 3 seed.
- [ ] Öğrenen modeller için ortalama ± std (3 seed)
- [ ] **CPU süre ölçümü:** 4 yöntem aynı laptopta, aynı koşulda; model boyutları
- [ ] **Demo:** telefon fotoğrafından düzleştirilmiş taramaya
- [ ] Raporun birleştirilmesi, IEEE formatı, kaynakça

**Bitti sayılır:** M3 SmartDoc testinde JI ≥ 0.95; M3/M4 üç test setinde değerlendirilmiş.

### Hepimiz: Kampüs seti

- [ ] Kişi başı ~30 fotoğraf: kampüste farklı yüzeylerde (masa, zemin, duvar, dağınık masa)
      kişisel bilgi içermeyen belgeler. **Kadrajda insan olmasın.**
- [ ] Kendi fotoğraflarının 4 köşesini etiketle (sırası: sol üst, sağ üst, sağ alt, sol alt)
- [ ] Toplam hedef ~150 fotoğraf; sıkışırsak 80.

---

## 3. Takvim

| Tarih | Gürsel | Cihangir | Barlas |
|---|---|---|---|
| **4-5 Ara** | SmartDoc indirme, yükleyicilere başla | M2'ye başla | İş bölümü, repo |
| **5-8 Ara** | Değerlendirme kodu + M1 | M2 ilk sürüm | Kampüs fotoğrafları, Colab iskeleti *(9 Ara CS 321 teslimi)* |
| **10-12 Ara** | MIDV-500 + kampüs yükleyicisi, M1 tüm setlerde | M2 ayarı (validation) | M3 eğitimi → M4 eğitimi |
| **13-14 Ara** | **Kod dondurma.** 4 yöntem × 3 test setinde tam değerlendirme | ← | CPU süre ölçümü |
| **15 Ara** | Genel sonuç tablosu | Hata tabloları + galeri | Demo |
| **16 Ara** | Kendi rapor bölümlerinin taslağı | ← | Giriş + birleştirme |
| **17 Ara** | Kendi slaytları | Kendi slaytları | Slaytların birleştirilmesi, prova |
| **18 Ara** | **Rapor + kod ZIP'i LMS'e** | | |

Kampüs fotoğrafları ve etiketleri herkes için en geç **12 Aralık**.

---

## 4. Rapor (IEEE, 6-10 sayfa)

| Bölüm | Yazan |
|---|---|
| Abstract, Introduction, Related Work | Barlas |
| Data, Evaluation Protocol | Gürsel |
| Methods: M1 | Gürsel |
| Methods: M2 | Cihangir |
| Methods: M3, M4 | Barlas |
| Results: genel tablo | Gürsel |
| Results: hata analizi ve galeri | Cihangir |
| Results: CPU süresi | Barlas |
| Conclusion | Barlas |
| **Acknowledgement** (zorunlu: kim ne yaptı + AI kullanım beyanı) | Herkes kendi satırını yazar |

---

## 5. Sunum (10-15 dk, 10-15 slayt): herkes kendi bölümünü anlatır

| Sıra | Konuşan | Slaytlar | Süre |
|---|---|---|---|
| 1 | **Barlas** | Problem ve motivasyon, araştırma sorusu, ilgili çalışmalar (2-3 slayt) | ~2 dk |
| 2 | **Gürsel** | Veri setleri, split, değerlendirme protokolü, M1 (3 slayt) | ~3 dk |
| 3 | **Cihangir** | M2: Hough dörtgen arama, kadraj dışı köşe (2 slayt) | ~2,5 dk |
| 4 | **Barlas** | M3 ve M4 (2 slayt) | ~2,5 dk |
| 5 | **Gürsel** | Genel sonuç tablosu: 4 yöntem × 3 set (1 slayt) | ~1,5 dk |
| 6 | **Cihangir** | Hata analizi: nerede bozuluyor? Galeri (2 slayt) | ~2 dk |
| 7 | **Barlas** | Canlı demo + sonuç (1-2 slayt) | ~1,5 dk |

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
