# Rapor düzeltmeleri ve kalan işler (16 Aralık)

Rapordaki iddialar sonuç dosyalarıyla karşılaştırıldı. Sayılarda hata çıkmadı, ama bazı ifadeler
yanlış ya da fazla iddialıydı. Barlas hepsini DocLoc'ta düzeltti: `683d103` (özet) ve
`493d083` (beş bölüm). **Geçerli metin DocLoc'taki `report/` klasörü.**

## Ne değişti?

| Dosya | Sahibi | Önceki | Şimdi | Neden |
|---|---|---|---|---|
| `abstract.tex` | Barlas | Test: "a held-out SmartDoc page" | "six held-out SmartDoc pages"; M1'in MIDV-500 skoru (0.242) eklendi | Test seti 005 numaralı sayfalar: 6 belge türü, her birinden bir sayfa |
| `introduction.tex` | Gürsel | "SmartDoc documents", "a separate validation document" | "pages", "separate validation pages" | Aynı neden |
| `method_m3_m4.tex`, `results.tex` | Barlas | "document 005", "a single held-out document" | "page 005 of each of the six document types", "one page per document type" | Aynı neden |
| `error_analysis.tex` | Cihangir | Öğrenen modeller klasiklerin hatalarını paylaşmıyor | Daha dayanıklılar; M4'ün düşük kontrast skoru (0.864) ve arka plan 04'teki düşüşü (0.817) eklendi | M4, arka plan 04'te M1'in (0.899) altında kalıyor |
| `conclusion.tex` | Cihangir | "do not break on low contrast or clutter" | Düşük kontrastta daha iyiler, M4 arka plan 04'te düşüyor; "clutter" çıktı | SmartDoc'ta dağınık arka planı ayrıca ölçmedik |
| `conclusion.tex` | Cihangir | MIDV-500'deki düşüşün nedeni kesin: alan değişimi | Ana neden gibi görünüyor, ama parçalarını ayrı ayrı test etmedik | Hata analizinde de nedenleri ayırmadığımızı söylüyoruz |
| Özet, giriş, sonuç | Hepimiz | MIDV-500'de "the order reverses" | "the ranking changes" | M2 birinci ama M1 sonuncu, tam tersine dönüş yok |

## 17 Aralık düzeltmeleri (`061d9c9`)

Rapor yönergenin zorunlu maddeleriyle karşılaştırıldı. Eksikler ve hatalı ifadeler DocLoc'ta düzeltildi.

| Dosya | Sahibi | Ne değişti? | Neden |
|---|---|---|---|
| `data.tex` | Gürsel | "Licensing and privacy" bölümü eklendi | Yönerge (bölüm 3) veri lisansı ve gizliliğini istiyor |
| `related_work.tex` | Gürsel | M3 ve M4 "decoder, output and loss" bakımından farklı | "Yalnızca çıkışları farklı" doğru değildi |
| `method_m2.tex` | Cihangir | Olasılıksal Hough için Matas vd. (2000) atfı | Önceki atıf klasik Hough makalesiydi |
| `error_analysis.tex` | Cihangir | Elde tutulan kartta M4, M1'den "daha iyi değil" | Fark (0.361 ± 0.052 ve 0.365) anlamlı değil |
| `conclusion.tex` | Cihangir | "Öğrenen yöntemler M1'den fazla kaybediyor" yerine "diğer üçü puanının yarısından fazlasını kaybediyor" | M3'ün üç denemesinden ikisi M1'den az kaybediyor |
| `conclusion.tex` | Cihangir | M2'nin bozulduğu yerlerden "elde tutma" çıktı; öğrenen yöntemlerin düz masada iyi olduğu eklendi | M2'nin eldeki puanı (0.688) ortalamasıyla (0.690) aynı |
| `results.tex` | Barlas | "Sıralama tamamen değişiyor" yerine "M2 sonunculuktan birinciliğe çıkıyor" | Diğer üçünün kendi arasındaki sırası aynı |
| `method_m3_m4.tex` | Barlas | Repo linki eklendi | "Kod repomuzda" deniyordu, link yoktu |

**Sunumda sorulursa, MIDV-500 ve gizlilik:** kaynak görseller Wikimedia Commons'tan, kamu malı ya da
açık lisanslı. Kâğıda basılıp lamine edilmiş örnekler çekilmiş, gerçek kimlik kartları değil
(MIDV-500 makalesi). Makale kişilerin hayali olduğunu söylemiyor, biz de söylemeyelim. SmartDoc: CC BY 4.0.

**Hata örneği görselleri:** AI'a ürettirilmiş görsel kullanılmaz. Gerçek örnekler DocLoc'ta
`results/error_analysis/` ve `report/figures/gallery_overview.jpg` içinde. Bunlar en kötü karelerdir,
slaytta bunu belirtin.

## Kim ne yapacak?

Herkes önce DocLoc'ta `git pull --rebase` yapsın.

**Gürsel**
1. `introduction.tex` içindeki düzeltmeyi oku. Giriş, ilgili çalışmalar, veri, protokol ve M1 bölümlerini baştan sona kontrol et.
2. F8'i at: [sayfan](../paketler/gursel/README.md). Sonra Cihangir'e haber ver.

**Cihangir**
1. `error_analysis.tex` ve `conclusion.tex` içindeki düzeltmeleri oku. M2, hata analizi ve sonuç bölümlerini baştan sona kontrol et.
2. Gürsel'in F8'inden sonra kendi F8'ini at: [sayfan](../paketler/cihangir/README.md). Sonra Barlas'a haber ver.

**Barlas**
1. M3/M4, sonuçlar ve özeti baştan sona kontrol et.
2. Cihangir'in F8'inden sonra kendi F8'ini at.
3. F9: PDF'i derle, sayfa sayısına ve boş yer kalmadığına bak.

**Hepimiz**
- Anlamadığın ya da katılmadığın cümleyi kendi sözlerinle değiştir ve gruba yaz. Sunumda sorulabilir.
- F8'deki AI cümlesinde gerçek kullanımını yaz. Kod, commit dosyası ya da rapor metni AI ile hazırlandıysa o da yazılmalı.
- Kapaktaki adının yazımını kontrol et: Barlas Şen, Cihangir Akgün, Gürsel Cesur.
