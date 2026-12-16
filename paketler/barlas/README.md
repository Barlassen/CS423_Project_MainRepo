# Barlas: 15 commit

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

## Rapor: hemen başlayabilirsin

Önce `CS423_Project_MainRepo` klasöründe `git pull` yap, dosyalar yeni eklendi.
Sıra önemli: F1 → F2 → F3 → F4 → F5 → F6 → F7 → F8 → F9. Sıran gelmeden atma.
Bu commit'lerde kod değişmiyor, `pytest` gerekmiyor.

### F1

Ana dosya ve boş katkı/AI beyanı. Tüm bölümler gelene kadar derlenmez, normal.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/F1/. .
git add -A
git commit -m "Add IEEE report skeleton"
git push
```

**Push edince Gürsel'e haber ver.**

Cihangir F4'ü push edince:

### F5

M3, M4 ve sonuçlar.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/F5/. .
git add -A
git commit -m "Add learned methods and results sections"
git push
```

**Push edince Cihangir'e haber ver.**

Cihangir F6'yı push edince:

### F7

Özet.

```bash
git pull --rebase
cp -R ../CS423_Project_MainRepo/paketler/barlas/F7/. .
git add -A
git commit -m "Add abstract"
git push
```

**Push edince Gürsel'e haber ver.**

### F8

Cihangir kendi F8'ini push edince. Önce [rapor düzeltmelerini](../../notlar/03-rapor-duzeltmeleri.md) ve kendi bölümlerini oku.

```bash
git pull --rebase
```

Sonra `report/acknowledgement.tex` dosyasını aç, **kendi adının geçtiği iki `\TBD{...}` satırını** silip yerine kendi cümlelerini yaz. Başkasının satırına dokunma.

- **Katkı:** görev dağılımına göre örnek, gerçekte yaptığına göre düzelt:
  `Barlas \c{S}en: the M3 and M4 models, training, the full evaluation and CPU timing; learned methods and results sections.`
- **AI kullanımı:** hangi aracı gerçekte ne için kullandıysan onu yaz. Biçim: `Barlas used <araç> for <ne için>.`
  Kod, commit dosyası ya da rapor metni AI ile hazırlandıysa onu da yaz.

Kaydettikten sonra:

```bash
git add -A
git commit -m "Add contribution and AI statement for Barlas"
git push
```

Sonda kalan ortak satır (`All: ...`) yönergenin istediği cümle: önerilerin yazarlarca gözden geçirilip doğrulandığı. Üçünüz de kendi kısmınızı kontrol ettikten sonra bu satırı da sen yaz.

### F9

Herkesin F8'i gelince `report/main.tex` derlenir, sayfa sayısı (6-10) ve boş kalan `[TBD]` kontrol edilir,
`report/main.pdf` eklenir. Mesaj: `Build report and fix layout`
