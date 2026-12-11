# Bölüm 1 — Problem ne?

*12 Aralık 2026 · Ortak bölüm*

## 1.1 Bilgisayar için bir fotoğraf nedir?

Bilgisayar fotoğrafı bir **sayı tablosu** olarak görür. Telefonla çekilmiş 1920×1080 bir fotoğraf
1080 satır ve 1920 sütundan oluşan bir ızgaradır. Izgaranın her hücresine **piksel** denir.

Her pikselde üç sayı vardır: kırmızı, yeşil ve mavi miktarı (RGB). Her biri 0 ile 255 arasındadır:

```
(0, 0, 0)        → siyah
(255, 255, 255)  → beyaz
(230, 230, 225)  → açık gri, ör. beyaz kağıt
(90, 60, 40)     → koyu kahve, ör. ahşap masa
```

Birçok klasik yöntem renkle uğraşmaz, görüntüyü önce **gri tonlamaya** çevirir. O zaman her
pikselde tek bir sayı kalır, 0 siyah ve 255 beyaz. Kenar bulmak için parlaklık farkı yeter,
renk gerekmez.

**Koordinat sistemi.** Bir pikselin yeri (x, y) ile gösterilir. Okulda öğrendiğimiz eksenlerden
bir farkı var:

```
(0,0) ───────────► x  (sağa doğru artar)
  │
  │
  ▼
  y  (AŞAĞI doğru artar)
```

Başlangıç noktası (orijin) **sol üst** köşededir ve y aşağı indikçe büyür. Matematikteki gibi
yukarı doğru artmaz. Bu ayrıntı kodda sürekli karşımıza çıkacak.

## 1.2 "Köşeleri bulmak" ne demek?

Fotoğrafta bir kağıt var. Görevimiz kağıdın 4 köşesinin piksel koordinatlarını vermek:

```
Sol üst (TL):  (412, 188)
Sağ üst (TR):  (1503, 240)
Sağ alt (BR):  (1580, 1010)
Sol alt (BL):  (350, 960)
```

Yani her yöntemin çıktısı **8 sayıdır**. Projedeki dört yöntem bu 8 sayıyı çok farklı yollardan
buluyor, ama hepsinin çıktısı aynı biçimde.

**Köşelerin sırası önemli.** Kodda her yerde TL, TR, BR, BL sırası kullanılıyor: sol üst, sağ üst,
sağ alt, sol alt, yani saat yönünde. Bunun iki sebebi var:

- Sıra karışırsa, örneğin TR ile TL yer değiştirirse, düzleştirilen sayfa ayna görüntüsü gibi
  ters çıkar.
- Köşe hatası ölçülürken "tahmindeki 1. köşe" ile "gerçekteki 1. köşe" karşılaştırılır. Sıra
  yanlışsa köşeler doğru bulunsa bile hata büyük görünür.

Gürsel'in kodunda bunun için `order_corners` diye bir fonksiyon var: dört noktayı alıp geometrik
olarak doğru sıraya diziyor.

İngilizce terim: bu işe **document localization** deniyor, yani belgenin yerini bulmak. Rapor ve
sunum İngilizce olduğu için terimleri ikisiyle birlikte veriyorum.

## 1.3 Tarama uygulaması adım adım ne yapar?

CamScanner ya da iPhone'daki "Belgeleri Tara" özelliği arka planda şu dört adımı uygular:

```
1. Çekim        →  2. Yerelleştirme    →  3. Düzleştirme        →  4. İyileştirme
   fotoğraf          4 köşeyi bul           sayfayı "tepeden          kontrast, siyah-beyaz,
                     (localization)         çekilmiş" gibi düzelt     gölge temizleme
                                            (rectification)
```

**Projemiz yalnızca 2. adımı inceliyor.** 3. adım dört yöntemde de aynı koddan geçiyor
(`rectify.py`).

Bunun sebebi deney tasarımında. Bir ilacın etkisini ölçerken bütün hastalara aynı koşulları
verip sadece ilacı değiştirirsin; yoksa iyileşmenin ilaçtan mı, başka bir şeyden mi geldiğini
bilemezsin. Burada da öyle: sadece köşe bulma adımı değişiyor, geri kalan her şey ortak. Böylece
sonuçlar arasındaki her fark doğrudan köşe bulma yöntemine bağlanabilir. Buna **kontrollü
karşılaştırma** diyoruz ve projenin bütün tasarımı bu fikre dayanıyor. 3. ve 4. bölümde bölme ve
metriklerde de aynı düşünceyi göreceksin.

## 1.4 Kağıt fotoğrafta neden yamuk görünür?

Gerçekte kağıt bir **dikdörtgendir**: karşılıklı kenarlar paralel, köşeler 90°. Ama fotoğrafta
neredeyse hiçbir zaman dikdörtgen görünmez. Bunun sebebi **perspektif**:

- Kameraya uzak olan şeyler küçük görünür. Telefonu kağıda eğik tutarsan uzaktaki kenar kısa,
  yakındaki kenar uzun çıkar.
- Gerçekte paralel olan çizgiler fotoğrafta paralel kalmaz, uzakta bir noktada birleşmeye başlar.
  Uzayıp giden tren raylarını düşün: ufukta birleşiyor gibi görünürler.

```
Gerçekte:              Fotoğrafta:
┌──────────┐              ______
│          │             /      \
│  KAĞIT   │            /  KAĞIT \
│          │           /          \
└──────────┘          /____________\
 dikdörtgen            yamuk, genel bir dörtgen
```

Perspektif açıları ve uzunlukları bozar, ama **bir şeyi korur: düz bir çizgi fotoğrafta da düz
kalır.** Kağıdın kenarı eğilmez, sadece yönü ve boyu değişir. Bu yüzden fotoğraftaki kağıt hep
dört düz kenarlı bir şekil, yani bir **dörtgendir**. Bu özellik ileride iki kez önemli olacak:

1. Cihangir'in **M2** yöntemi tam buna dayanıyor: "Fotoğrafta 4 düz çizgi ara, kesiştikleri
   yerler köşelerdir."
2. Düzleştirme için **homografi** kullanıyoruz. Homografi bir dörtgeni başka bir dörtgene eşleyen
   bir dönüşüm, ve bunun için 4 köşe yeterli. Matematiğini 2. bölümde ayrıntılı göreceğiz.
   Şimdilik şu kadarını bil: 4 köşeyi doğru bulursan sayfayı tepeden çekilmiş gibi
   düzeltebilirsin. Sayfanın gerçek en-boy oranını da (A4 için yaklaşık 1:1.41) yine bu 4
   köşeden tahmin edebiliyoruz.

## 1.5 Neden zor? Gerçek hayattaki sorunlar

Beyaz kağıt koyu bir masada dümdüz duruyorsa iş kolay: kenarlar net görünür. Gerçek hayatta durum
çoğu zaman böyle değil:

| Durum | Neden zor | Örnek |
|---|---|---|
| **Düşük kontrast** | Kağıtla zemin aynı renkte, kenar neredeyse görünmüyor | Beyaz kağıt beyaz masada ya da başka kağıtların üstünde |
| **Dağınık arka plan** | Ortamda başka düz kenarlı şeyler var | Klavye, kalem, yapışkan notlar, kitaplar |
| **El** | Parmaklar kenarı ya da köşeyi kapatıyor | Kimlik kartını elde tutarak çekmek |
| **Kadraj dışı köşe** | Köşe fotoğrafın içinde hiç yok | Kağıda çok yakın çekmek |
| **Bulanıklık** | Kenarlar yumuşuyor | Elin titremesi, hareket |
| **Parlama** | Işık yansıması kenarı siliyor | Plastik kaplı kimlik kartı |

Bu tablo önemli, çünkü Cihangir'in **hata analizi** tam bu kategorilere göre yapılıyor
(13. bölüm). Projenin asıl sorusu da bu: hangi yöntem hangi satırda çöküyor?

## 1.6 Problemi çözmenin iki yolu

### Klasik yöntemler (M1, M2): kuralları insan yazar

Programcı, problemin nasıl çözüleceğini adım adım tarif eder:

> "Görüntüde parlaklığın aniden değiştiği yerleri bul, bunlar kenardır. Kenarlardan oluşan en
> büyük kapalı şekli al. Onu 4 köşeye indir."

Bu tarifte öğrenilen hiçbir şey yok, yalnızca birkaç **eşik** değeri var, örneğin "ne kadar
parlaklık farkına kenar diyeyim?" sorusunun cevabı. Bu eşikleri ayarlamak için az miktarda veri
kullanılıyor (7. bölüm).

- ✅ Çok hızlı (M1 kare başına yaklaşık 4 milisaniye), eğitim verisi gerekmiyor, ne yaptığı tam
  olarak anlaşılır.
- ❌ Tarifin dayandığı varsayım bozulursa çöker. "Kenarlar görünür" varsayımı düşük kontrastta,
  "en büyük şekil kağıttır" varsayımı dağınık bir masada bozulur.

### Öğrenen yöntemler (M3, M4): kuralları veri öğretir

Kimse tarif yazmıyor. Sinir ağına binlerce fotoğraf ve her birinin doğru köşeleri gösteriliyor.
Ağ, fotoğraftan köşelere nasıl gidileceğini kendisi öğreniyor.

Bir çocuğa "kedi dört bacaklı, bıyıklı, sivri kulaklı hayvandır" diye tarif etmek klasik yönteme
benzer. Çocuğa yüz tane kedi fotoğrafı gösterip "bu kedi" demek ise öğrenen yönteme.

- ✅ Eğitildiği türden görüntülerde çok başarılı. Düşük kontrast bile sorun olmuyor, çünkü ağ
  sadece kenara değil, kağıdın dokusuna ve yazısına da bakmayı öğreniyor.
- ❌ Etiketli veri ve eğitim gerekiyor, daha yavaş (M3 kare başına yaklaşık 157 ms). Asıl
  zayıflığı şu: **eğitimde gördüğüne benzemeyen bir görüntüde ne yapacağı belli değil.** A4
  kağıtla eğitilmiş bir ağ, elde tutulan küçük ve parlak bir kimlik kartında şaşırabiliyor.

İkisinin farkını tek cümleyle şöyle söyleyebiliriz: klasik yöntem **varsayımı bozulunca**,
öğrenen yöntem **eğitim verisinden uzaklaşınca** çöker.

## 1.7 Araştırma sorusu ve neden önemli

Bu alanda yayınlanmış çok sayıda sonuç var. Ama her makale kendi verisinde, kendi bölmesiyle ve
kendi ayarlarıyla ölçüm yapıyor. Birinin 0.98'i ile diğerinin 0.97'si **doğrudan
karşılaştırılamaz**. Durum, farklı sınavlardan alınmış notları karşılaştırmaya benziyor.

Projemizin sorusu:

> **Hangi yöntem ailesi hangi çekim koşulunda bozuluyor, ve eğitimde görmediği türden
> görüntülerde ne kadar başarı kaybediyor?**

Yaptığımız iş de dört yöntemi **aynı veri, aynı bölme, aynı metrik ve aynı bilgisayarda** ölçmek.
Sonra sonuçları tek bir ortalamayla bırakmayıp koşullara göre (arka plan, el, dağınıklık…)
ayırmak.

Bu proje dersin **Track A (Application)** türünde. Yeni bir yöntem icat etmiyoruz; var olan
yöntemleri bir probleme uyguluyoruz ve titizce karşılaştırıyoruz. Bu yüzden notlandırmada öne
çıkan şeyler adil protokol, doğru bölme ve iyi hata analizi.

## 1.8 Bu bölümden akılda kalması gerekenler

1. Her yöntemin çıktısı aynı: **4 köşe = 8 sayı**, sırası TL, TR, BR, BL.
2. Proje sadece **yerelleştirmeyi** karşılaştırıyor; düzleştirme herkes için ortak. Buna
   kontrollü karşılaştırma diyoruz.
3. Perspektif dikdörtgeni yamuk bir dörtgene çevirir, ama **düz çizgiler düz kalır**.
4. **Klasik** yöntem kuralı insanın yazdığı, hızlı, varsayımı bozulunca çöken yöntemdir.
   **Öğrenen** yöntem örnekten öğrenen, güçlü ama eğitim verisinden uzaklaşınca çöken yöntemdir.
5. Araştırma sorusu: **kim, nerede, neden bozuluyor?**

## Kendini sına

1. Bir yöntem köşeleri doğru buluyor ama TL ile TR'yi ters sırada veriyor. Düzleştirilmiş sayfada
   ve köşe hatasında ne olur?
2. Düzleştirmeyi her yöntem kendi koduyla yapsaydı neden sorun olurdu?
3. Perspektif kağıdın hangi özelliklerini bozar, hangisini korur? Korunan özellik M2'ye nasıl
   yarıyor?
4. Beyaz masada duran beyaz bir kağıt sence hangi aileyi daha çok zorlar, neden?
