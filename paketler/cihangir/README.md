# Cihangir: 7 commit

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
