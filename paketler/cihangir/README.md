# Cihangir: 10 commit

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

## Gürsel B7'yi push edince

### C4

M2: düz çizgileri bul, 4 çizgiden dörtgen kur.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/C4/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M2 Hough quadrilateral search"
git push
```

### C5

M2'nin iki eşiğinin validation'da seçilmesi.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/C5/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Tune M2 thresholds on validation"
git push
```

### C6

M2'nin test sonuçları.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/C6/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M2 test results"
git push
```

**Push edince Barlas'a haber ver.**

## Barlas D2'yi push edince

### E1

Eşik değişince JI nasıl değişiyor.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/E1/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add threshold sensitivity analysis"
git push
```

### E2

Sonuçları arka plana ve çekim koşuluna göre tabloya döken kod.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/E2/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add result tables by background and condition"
git push
```

### E3

Hata kategorileri ve en kötü karelerin galerisi.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/E3/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add error analysis and failure galleries"
git push
```

### G2

README'ye kendi bölümün.

```bash
git pull --rebase
cat ../CS423_Project_MainRepo/paketler/cihangir/G2/README_EK.md >> README.md
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Document M2 and error analysis in README"
git push
```

## Rapor: Gürsel F3'ü push edince

Önce `CS423_Project_MainRepo` klasöründe `git pull` yap, dosyalar yeni eklendi.
Sıra önemli: F1 → F2 → F3 → F4 → F5 → F6 → F7 → F8 → F9. Sıran gelmeden atma (F8 hariç: onda sıra yok).
Bu commit'lerde kod değişmiyor, `pytest` gerekmiyor.

### F4

M2 bölümü ve duyarlılık grafiği.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/F4/. .
git add -A
git commit -m "Add M2 section"
git push
```

**Push edince Barlas'a haber ver.**

Barlas F5'i push edince:

### F6

Hata analizi, sonuç bölümü ve tabloları.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/cihangir/F6/. .
git add -A
git commit -m "Add error analysis and conclusion"
git push
```

**Push edince Barlas'a haber ver.**

### F8

✅ Barlas F8'i attı. **Sıra beklemene gerek yok, hazırsan at.** Önce [rapor düzeltmelerini](../../notlar/03-rapor-duzeltmeleri.md) ve kendi bölümlerini oku.

```bash
git pull --rebase
```

Sonra `report/acknowledgement.tex` dosyasını aç, **kendi adının geçtiği iki `\TBD{...}` satırını** silip yerine kendi cümlelerini yaz. Başkasının satırına dokunma.

- **Katkı:** görev dağılımına göre örnek, gerçekte yaptığına göre düzelt:
  `Cihangir Akg\"un: the M2 method, threshold sensitivity and the error analysis; M2, error analysis and conclusion sections.`
- **AI kullanımı:** hangi aracı gerçekte ne için kullandıysan onu yaz. Biçim: `Cihangir used <araç> for <ne için>.`
  Kod, commit dosyası ya da rapor metni AI ile hazırlandıysa onu da yaz.

Kaydettikten sonra:

```bash
git add -A
git commit -m "Add contribution and AI statement for Cihangir"
git push
```

**Push edince Barlas'a haber ver.**
