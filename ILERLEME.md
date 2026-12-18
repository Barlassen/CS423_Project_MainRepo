# İlerleme günlüğü

Ne planladık, ne konuştuk, ne yaptık. En yeni kayıt en üstte.
Güncel plan: [COMMIT_PLANI.md](COMMIT_PLANI.md) · Anlatımlar: [anlatim/](anlatim/) · Teslim reposu: https://github.com/Barlassen/CS423-DocLoc

## Durum

| Dalga | Sahibi | Durum |
|---|---|---|
| A — İskelet | Barlas | ✅ A1, A2 |
| B — Altyapı | Gürsel | ✅ B1-B8 |
| C — Yöntemler | Üçümüz | ✅ C1-C11 |
| D — Tam değerlendirme | Barlas | ✅ D1-D4 |
| E — Analiz | Cihangir | ✅ E1-E3 |
| G — README | Herkes | ✅ G1-G3 |
| F — Rapor | Sırayla | ✅ F1-F7 · F8: ✅ Barlas · **bekleniyor:** [Gürsel](paketler/gursel/README.md) ve [Cihangir](paketler/cihangir/README.md), sıra beklemeden |
| Sunum | Hepimiz | — |

## 17 Aralık

- **Rapor yönergeyle karşılaştırıldı, düzeltmeler DocLoc'ta (`061d9c9`, Barlas):** veri lisansı ve gizlilik bölümü
  eklendi, sonuçların desteklemediği ifadeler ve bir atıf düzeltildi. Hâlâ 9 sayfa, boş kalan yalnızca F8.
  Gürsel ve Cihangir kendi bölümlerindeki değişikliklere baksın: [notlar/03-rapor-duzeltmeleri.md](notlar/03-rapor-duzeltmeleri.md)
- Barlas kendi F8 satırlarını attı (`a79c578`). **Gürsel ve Cihangir sıra beklemesin:** önce `git pull`, sonra yalnızca kendi iki satırı.
  Ortak cümleyi ("All") Barlas en son yazar.
- **Projenin tamamı denetlendi.** Temiz kurulumda 125 test geçti, dört yöntem 243 karede yeniden çalıştırıldı (skorlar aynı),
  rapordaki tablolar sonuç dosyalarıyla birebir aynı.
- `7cb5d1a` (Barlas): README'ye sürümler, seed 1-2 eğitimi ve Şekil 3 komutu eklendi; raporda M4'ün kayıp fonksiyonu netleşti;
  taslak öneri PDF'i DocLoc'tan silindi (teslim için gerekmiyor).
- `9556716` (Barlas): M2'nin diğer sabitlerinin nasıl seçildiği rapora yazıldı. Yapay görüntüler ve 114 SmartDoc doğrulama
  karesi kullanılmış, test kareleri kullanılmamış. MIDV-500'e yalnızca sabitler seçildikten sonra, kodun çalıştığını görmek için
  bir kez bakılmış (100 kare). Sunumda sorulursa cevap bu. Cihangir `git pull` yapsın, `method_m2.tex` değişti.
- **Sunum:** Barlas'ın 6 slaytı taslak olarak hazır (M3, M4, eğitim, doğruluk, hız, demo). Önizleme: `sunum/barlas_taslak.png`; görseller ve üreten betik `sunum/` altında. Ortak sunuma eklendi (Cihangir'in M2 slaytlarından sonra, konuşma notlarıyla); şablondan kalan dört slayt silindi.
- **F8 bitti:** herkes kendi satırını yazdı, ortak cümle eklendi (`df320fa`, Barlas). Raporda boş yer yok, 9 sayfa.
  **Gürsel ve Cihangir:** ortak cümle üçümüz adına "önerileri inceledik ve doğruladık" diyor. Okuyun, katılmıyorsanız bugün söyleyin.
- `d81b4dc` (Barlas): raporda dört cümle sadeleştirildi (Related Work, Results, Conclusion). Anlam ve sayılar değişmedi.
- **Model ağırlıkları yayımlandı:** DocLoc'ta ayrı `weights` dalında (M3 ve M4, üçer seed). Link README'de (`c4d82b3`, Barlas),
  giriş yapmadan indirilip denendi. Bu dal silinmesin, ana dalla birleştirilmesin.
- `feb90a9` (Gürsel): girişteki araştırma soruları ikiye ayrıldı, M1'in kontur kabul koşulu koddaki haliyle yazıldı. Koda göre kontrol edildi.
- **Teslim dosyaları hazır (`feb90a9`):** rapor PDF'i ve kod ZIP'i (7,4 MB). ZIP ayrı klasöre açılıp denendi, 125 test geçti.
- **LMS'e yüklendi (Barlas, `feb90a9` sürümü).** Artık DocLoc'a commit atılmasın.
- Kalan: sunum provası ve sunum.

## 18 Aralık

- Sunum yapıldı. Gürsel'in hazırladığı demo uygulaması sunumda canlı gösterildi.
- Asistanın geri bildirimi: uygulama repoya konmasın, ama raporda sunumda gösterildiği yazsın.
  `d9c146d` (Barlas): Sonuç'a "Demonstration" paragrafı, Katkılar'da Gürsel'e demo uygulaması.
- PDF ve ZIP `d9c146d`'den yeniden üretildi (9 sayfa, 125 test geçti); LMS'teki dosya
  Barlas tarafından değiştirilecek.

## 16 Aralık

- Cihangir E1-E3 ve G2'yi attı, kod commit'leri bitti. 125 test geçiyor.
- Windows'ta kalan `test_make_run` testi düzeltildi (Barlas). Sorun kodda değil, testteki dosya yolu biçimindeydi.
- **Kampüs seti rapordan çıkarıldı.** Sekiz bölüm düzenlendi; planlanıp zamanında toplanamadığı yalnızca
  Limitations kısmında yazıyor. Sonuçların hiçbiri değişmedi. PDF 9 sayfa (sınır 6-10).
- Raporda boş kalanlar: Gürsel ve Cihangir'in soyadları, katkı beyanı, AI beyanı.
- Bölümler artık `report/` altında düzenleniyor. `sync_sections.sh` çalıştırılmasın, eski metni geri getirir.
- Barlas G3'ü attı (README'de M3, M4 ve tam değerlendirme).
- **G1 ve rapor commit'lerinin (F1-F7) dosyaları hazır.** Güncel DocLoc'un temiz bir kopyasında sırayla denendi,
  125 test geçiyor, rapor bu dosyalardan derleniyor (9 sayfa).
- Yönergeye göre rapor düzeltildi: IEEE **journal** formatı (önceki conference'tı), Times yazı tipi, girişe katkı ve
  sonuç özeti, kullanılan kütüphanelere atıf (OpenCV, PyTorch, Segmentation Models PyTorch, timm, Shapely).
- F8'i herkes kendisi yazacak: katkısı ve AI'ı gerçekte ne için kullandığı. Plandaki AI listesi yalnızca taslaktı.
- Barlas F1'i attı (rapor iskeleti).
- Gürsel G1, F2 ve F3'ü, Cihangir F4'ü, Barlas F5'i attı. Kod ve README tamam, 125 test geçiyor.
- Cihangir F6'yı, Barlas F7'yi attı. Rapor DocLoc'tan derleniyor: 9 sayfa, boş kalan yalnızca F8.
- **Raporda ifade düzeltmeleri yapıldı (Barlas, beş bölüm ve özet).** Ne değişti, kim ne yapacak:
  [notlar/03-rapor-duzeltmeleri.md](notlar/03-rapor-duzeltmeleri.md)
- Herkes F8 cümlelerini (katkı ve gerçek AI kullanımı) şimdiden hazırlasın.
- Sıra: F1 Barlas → F2, F3 Gürsel → F4 Cihangir → F5 Barlas → F6 Cihangir → F7 Barlas → F8 herkes → F9 Barlas.

## 15 Aralık

- Gürsel B1-B7'yi, Cihangir C4-C6'yı attı. Güncel repoda testler geçiyor (59 test).
- Barlas C7-C11'i attı (M3, M4, eğitim kodu ve kayıtları), 79 test geçiyor.
- Gürsel B8 ve C1-C3'ü attı.
- Barlas D1-D4'ü attı (tam değerlendirme, sonuç tabloları, CPU süresi, demo), 101 test geçiyor.
  **Şimdi Cihangir'de: E1-E3.** README bölümleri (G1-G3) de atılabilir.
- Düzeltilecek: `docs/protocol.md` içinde eski repolara ve `surface` sütununa atıf kaldı; M1 grafiği repoda yok.
- Gürsel'in G1 bölümüne README'de eksik kalan kurulum ve veri hazırlama adımları eklendi.
- Kalan kod commit'lerinin hepsi güncel repo üzerinde denendi, testler geçti.

## 13 Aralık

- **Herkesin kod commit'leri hazır (B, C, D, E, G).** Herkes kendi sayfasındaki komutları sırayla çalıştırır.
  Zincirin tamamı temiz bir kopyada bu komutlarla denendi: 29 commit, testler geçti. Sonuç tabloları
  eskisiyle aynı; M1, M2, M3 ve M4 214 test karesinde yeniden çalıştırıldı, skorlar birebir aynı.
- `results/` altındaki `summary.json` dosyalarında `campus:test: empty` satırı duruyor. Ham çalıştırma
  kaydı olduğu için değiştirilmedi.
- Rapor commit'leri (F) henüz hazır değil.
- **Gürsel'in B1-B8 paketleri hazır:** [paketler/gursel](paketler/gursel/README.md). Her adım temiz bir
  kopyada sırayla denendi, testler geçti. M1'in sonuçları 818 test karesinde eskisiyle birebir aynı.
- Kampüs seti bu dosyalardan çıkarıldı; protokolde tek cümleyle belirtildi.
- Planda küçük düzeltme: `api.py` B7'den B1'e alındı, çünkü diğer dosyalar ona bağlı.
- Sıra: Gürsel B1-B8. Cihangir ve Barlas B7'yi bekliyor.

## 12 Aralık

- **Anlatımların tam metni eklendi:** [anlatim/](anlatim/) (Bölüm 1 hazır). `notlar/` altında kısa özetler duruyor.
- **Anlatım serisi başladı:** 14 bölümlük plan → [notlar/00-anlatim-plani.md](notlar/00-anlatim-plani.md).
  Bölüm 1 (problem) → [notlar/02-bolum-1-problem.md](notlar/02-bolum-1-problem.md)
- **Commit zinciri başladı.** Teslim reposu `CS423-DocLoc` açıldı. Barlas A1 (README, .gitignore)
  ve A2 (proposal, görev dağılımı) commit'lerini attı. Sıradaki: Gürsel B1.
- **Oturum O1, genel resim:** problem, veri, dört yöntem ve sonuçların özeti →
  [notlar/01-genel-resim.md](notlar/01-genel-resim.md)
- **Plan:** commit sırası, rapor, sunum ve AI beyanı planı yazıldı, dört repoya gönderildi
  (`COMMIT_PLANI.md`). Bu repodaki kopya güncel tutulur.
- **Kararlar:**
  - Herkes kendi hesabından, plandaki sırayla, parça parça commit atar.
  - Kampüs seti fotoğrafları çekilemiyor → kapsamdan çıkarılıyor. Rapor ve tablolar iki test
    setine (SmartDoc test, MIDV-500) iner. Ayrıntısı sonraki bir oturumda konuşulacak.
  - AI beyanı: bir öğrencinin zorlanıp AI'a danışacağı yerler (kişi başı maddeler planda).
  - Sunum yapılacak; konuşma sırası Gürsel → Cihangir (M2) → Barlas → Cihangir (hata analizi).
- **Bekleyenler:** Gürsel ve Cihangir'in soyadı ve öğrenci numarası (kapak için) ·
  Gürsel ve Cihangir'in `CS423-DocLoc`'a collaborator eklenmesi.
