# Gürsel: B1-B8

Her klasör bir commit. Dosyalar hazır; sırayla kopyala, test et, commit'le, push et.
Parça repodaki eski dosyaları kullanma, onlarda kampüs seti kodu duruyor.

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

## Commit'ler

Hepsi `CS423-DocLoc` klasörünün içinde çalıştırılır. Commit mesajını olduğu gibi kullan, altına satır ekleme.

### B1

Kurulum dosyaları ve herkesin kullandığı ortak tipler (`Sample`, `Method`, köşe sırası).

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B1/. .
pip install -e ".[dev]"
pytest
git add -A
git commit -m "Add package setup and shared types"
git push
```

Beklenen: 8 test geçer.

### B2

SmartDoc ve MIDV-500'ü indiren betik.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B2/. .
pytest
git add -A
git commit -m "Add dataset download script"
git push
```

Beklenen: 8 test geçer.

### B3

Veriyi okuyan kod; eğitim/validation/test sayfaya göre ayrılıyor.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B3/. .
pytest
git add -A
git commit -m "Add SmartDoc and MIDV-500 loaders with page-level split"
git push
```

Beklenen: 17 test geçer (veri inik değilse 2'si atlanır).

### B4

Hangi bölmede kaç kare olduğunu sayan betik ve sonucu.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B4/. .
pytest
git add -A
git commit -m "Add dataset statistics"
git push
```

Beklenen: 17 test geçer (veri inik değilse 2'si atlanır).

### B5

Tahminin ne kadar doğru olduğunu ölçen iki metrik.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B5/. .
pytest
git add -A
git commit -m "Add Jaccard index and corner error metrics"
git push
```

Beklenen: 33 test geçer (veri inik değilse 2'si atlanır).

### B6

4 köşeden sayfayı düzleştiren adım.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B6/. .
pytest
git add -A
git commit -m "Add page rectification from four corners"
git push
```

Beklenen: 38 test geçer (veri inik değilse 2'si atlanır).

### B7

Bir yöntemi test setinde çalıştırıp sonuçları yazan kod. **Diğerleri bunu bekliyor, push edince haber ver.**

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B7/. .
pytest
git add -A
git commit -m "Add evaluation runner"
git push
```

Beklenen: 44 test geçer (veri inik değilse 2'si atlanır).

### B8

Veri, metrik ve ölçüm kurallarının yazılı hali.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/gursel/B8/. .
pytest
git add -A
git commit -m "Document the evaluation protocol"
git push
```

Beklenen: 44 test geçer (veri inik değilse 2'si atlanır).
