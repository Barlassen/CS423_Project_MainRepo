# Gürsel: 15 commit

Her klasör bir commit. Dosyalar hazır; sırayla kopyala, test et, commit'le, push et.
Dosyaları buradan al, eski parça repodan değil.

## Bir kez yapılacaklar

Windows'ta komutları Git Bash'te çalıştır. Önce `CS423-DocLoc` davetini kabul et.

```bash
git clone https://github.com/Barlassen/CS423_Project_MainRepo.git
git clone https://github.com/Barlassen/CS423-DocLoc.git
cd CS423-DocLoc
git config user.name "GitHub kullanıcı adın"
git config user.email "GitHub hesabındaki e-postan"
python3 -m venv .venv
source .venv/bin/activate      # Windows: source .venv/Scripts/activate
```

E-posta GitHub hesabında kayıtlı olmalı, yoksa commit senin profiline bağlanmaz.

Sonraki günlerde `CS423-DocLoc` klasörüne girip yalnızca son satırı (`source ...`) çalıştır.

## Kurallar

- Komutları `CS423-DocLoc` klasörünün içinde, sırayla çalıştır.
- `pytest` sonunda `failed` ya da `error` görürsen commit atma, gruba yaz. `2 skipped` normal.
- Commit mesajını olduğu gibi kullan, altına satır ekleme.

## Hemen başlayabilirsin

### B1

Kurulum dosyaları ve herkesin kullandığı ortak tipler (`Sample`, `Method`, köşe sırası).

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B1/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add package setup and shared types"
git push
```

### B2

SmartDoc ve MIDV-500'ü indiren betik.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B2/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add dataset download script"
git push
```

### B3

Veriyi okuyan kod; eğitim/validation/test sayfaya göre ayrılıyor.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B3/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add SmartDoc and MIDV-500 loaders with page-level split"
git push
```

### B4

Hangi bölmede kaç kare olduğunu sayan betik ve sonucu.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B4/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add dataset statistics"
git push
```

### B5

Tahminin ne kadar doğru olduğunu ölçen iki metrik.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B5/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add Jaccard index and corner error metrics"
git push
```

### B6

4 köşeden sayfayı düzleştiren adım.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B6/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add page rectification from four corners"
git push
```

### B7

Bir yöntemi test setinde çalıştırıp sonuçları yazan kod.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B7/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add evaluation runner"
git push
```

**Push edince gruba haber ver: Cihangir ve Barlas bunu bekliyor.**

### B8

Veri, metrik ve ölçüm kurallarının yazılı hali.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B8/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Document the evaluation protocol"
git push
```

## B8'den sonra devam et

### C1

M1: kenarları bul, en büyük kapalı şekli 4 köşeye indir.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/C1/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M1 contour baseline"
git push
```

### C2

M1'in iki eşiğinin validation'da seçilmesi ve grafiği.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/C2/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Tune M1 thresholds on validation"
git push
```

### C3

M1'in test sonuçları.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/C3/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M1 test results"
git push
```

**Push edince Barlas'a haber ver.**

### G1

README'ye kurulum, veri hazırlama ve M1; protokolde eski repolara kalan atıfların düzeltilmesi; M1 grafiği. Önce `CS423_Project_MainRepo` klasöründe `git pull` yap.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/G1/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Document M1 and evaluation in README"
git push
```

## Rapor: Barlas F1'i push edince

Önce `CS423_Project_MainRepo` klasöründe `git pull` yap, dosyalar yeni eklendi.
Sıra önemli: F1 → F2 → F3 → F4 → F5 → F6 → F7 → F8 → F9. Sıran gelmeden atma (F8 hariç: onda sıra yok).
Bu commit'lerde kod değişmiyor, `pytest` gerekmiyor.

### F2

Ortak LaTeX ayarları, kaynakça, giriş ve ilgili çalışmalar.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/F2/. .
git add -A
git commit -m "Add preamble, bibliography, introduction and related work"
git push
```

### F3

Veri, protokol ve M1 bölümleri.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/F3/. .
git add -A
git commit -m "Add data, protocol and M1 sections"
git push
```

**Push edince Cihangir'e haber ver.**

### F8

✅ Barlas F8'i attı. **Sıra beklemene gerek yok, hazırsan at.** Önce [rapor düzeltmelerini](../../notlar/03-rapor-duzeltmeleri.md) ve kendi bölümlerini oku.

```bash
git pull --rebase
```

Sonra `report/acknowledgement.tex` dosyasını aç, **kendi adının geçtiği iki `\TBD{...}` satırını** silip yerine kendi cümlelerini yaz. Başkasının satırına dokunma.

- **Katkı:** görev dağılımına göre örnek, gerçekte yaptığına göre düzelt:
  `G\"ursel Cesur: data pipeline, evaluation code and the M1 baseline; introduction, related work, data, protocol and M1 sections.`
- **AI kullanımı:** hangi aracı gerçekte ne için kullandıysan onu yaz. Biçim: `G\"ursel used <araç> for <ne için>.`
  Kod, commit dosyası ya da rapor metni AI ile hazırlandıysa onu da yaz.

Kaydettikten sonra:

```bash
git add -A
git commit -m "Add contribution and AI statement for Gürsel"
git push
```

**Push edince Cihangir'e haber ver.**
