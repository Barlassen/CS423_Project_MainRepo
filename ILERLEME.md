# İlerleme günlüğü

Ne planladık, ne konuştuk, ne yaptık. En yeni kayıt en üstte.
Güncel plan: [COMMIT_PLANI.md](COMMIT_PLANI.md) · Anlatımlar: [anlatim/](anlatim/) · Teslim reposu: https://github.com/Barlassen/CS423-DocLoc

## Durum

| Dalga | Sahibi | Durum |
|---|---|---|
| A — İskelet | Barlas | ✅ A1, A2 |
| B — Altyapı | Gürsel | ✅ B1-B7 · B8 kaldı: [sayfası](paketler/gursel/README.md) |
| C — Yöntemler | Üçümüz | ✅ Cihangir C4-C6 · **Sırada:** [Barlas C7-C11](paketler/barlas/README.md), [Gürsel C1-C3](paketler/gursel/README.md) |
| D — Tam değerlendirme | Barlas | Dosyalar hazır, C3 bekleniyor |
| E — Analiz | Cihangir | Dosyalar hazır, D2 bekleniyor |
| F — Rapor | Sırayla | — |
| Sunum | Hepimiz | — |

## 15 Aralık

- Gürsel B1-B7'yi, Cihangir C4-C6'yı attı. Güncel repoda testler geçiyor (59 test).
- Barlas'ın C7 dosyaları güncel `pyproject.toml`'a göre düzeltildi. **Barlas başlamadan önce MainRepo'da `git pull` yapmalı.**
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
