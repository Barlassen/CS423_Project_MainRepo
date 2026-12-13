# Barlas: 10 commit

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

### C7

M3 ve M4'ün ortak kodu ve eğitim verisi; torch kurulumu (ilk seferde indirme uzun sürer).

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/C7/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add dataset and shared code for the learned models"
git push
```

### C8

M3: her piksel için "sayfa mı?" diyen ağ, maskeden 4 köşe.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/C8/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M3 segmentation model"
git push
```

### C9

M4: her köşe için bir olasılık haritası çıkaran ağ.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/C9/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add M4 corner heatmap model"
git push
```

### C10

Eğitim betiği ve Colab defteri.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/C10/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add training script and Colab notebook"
git push
```

### C11

6 eğitimin kayıtları (2 model, 3 seed).

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/C11/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add training logs"
git push
```

## Gürsel C3'ü, Cihangir C6'yı push edince

### D1

Dört yöntemi iki test setinde çalıştıran betik.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/D1/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add full evaluation script"
git push
```

### D2

Nihai sonuçlar ve özet tablo.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/D2/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add final test results and summary tables"
git push
```

**Push edince Cihangir'e haber ver.**

### D3

CPU süresi ölçümü ve sonuçları.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/D3/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add CPU timing"
git push
```

### D4

Fotoğraftan düz taramaya demo.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/D4/. .
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Add scan demo"
git push
```

### G3

README'ye kendi bölümün.

```bash
git pull --rebase
cat ../CS423_Project_MainRepo/paketler/barlas/G3/README_EK.md >> README.md
pip install -q -e ".[dev]"
pytest -q
git add -A
git commit -m "Document M3, M4 and full evaluation in README"
git push
```
