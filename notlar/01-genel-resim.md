# O1 — Genel resim (12 Aralık)

## Problem

Telefonla tarama uygulaması önce fotoğraftaki sayfanın 4 köşesini bulur, sonra bu köşelerle
sayfayı düz, tepeden çekilmiş gibi bir görüntüye çevirir (homografi). Zor olan köşeleri bulmak:
dağınık masa, sayfa ile masanın renginin benzemesi, sayfayı tutan el, kadrajdan taşan köşeler.

**Araştırma sorusu:** Klasik ve öğrenen yöntemler hangi çekim koşullarında bozuluyor, eğitimde
görmedikleri türden görüntülerde ne kadar kaybediyorlar?

## Veri

- **SmartDoc 2015:** 30 belge × 5 arka plan videosu, her karede köşeler etiketli. Bölme belgeye
  göre: 001-003 eğitim, 004 validation, 005 test. Aynı videonun kareleri birbirine çok benzediği
  için kareye göre bölmek sızıntı olurdu.
- **MIDV-500:** kimlik kartı videoları, yalnızca test. Koşullar: masa, klavye, elde, kısmen
  kadraj dışı, dağınık ortam.

## Dört yöntem (hepsi 4 köşe döndürür)

| | Yöntem | Nasıl |
|---|---|---|
| M1 (Gürsel) | Kontur | Canny kenarları → kapama → en büyük kapalı şekil → 4 köşe |
| M2 (Cihangir) | Hough | Kenarlardan düz çizgiler → iki yön grubu → 2+2 çizgili dörtgenler puanlanır → kesişimler köşe |
| M3 (Barlas) | Segmentasyon | U-Net her piksel için "sayfa mı?" der → maskeye dörtgen oturtulur |
| M4 (Barlas) | Köşe haritası | Her köşe için olasılık haritası → ağırlıklı ortası (soft-argmax) köşe |

M3 ve M4 ImageNet ön eğitimli MobileNetV3 üzerinde, SmartDoc'ta 3 seed ile ince ayarlandı.
M1 ve M2'nin eşikleri yalnızca validation'da ayarlandı.

## Ölçüm

JI (tahmin ile gerçek dörtgenin örtüşmesi, 1 = kusursuz), köşe hatası (sayfa köşegenine oranla),
kare başına CPU süresi.

## Sonuçlar

| | SmartDoc JI | MIDV-500 JI | CPU |
|---|---|---|---|
| M1 | 0.78 | 0.24 | 4 ms |
| M2 | 0.77 | **0.69** | 14 ms |
| M3 | **0.98** | 0.41 | 157 ms |
| M4 | 0.95 | 0.28 | 64 ms |

1. Eğitim verisine benzer görüntülerde öğrenen yöntemler önde. En zor arka planda (05) klasikler
   0.1-0.2'ye düşüyor, M3/M4 ~0.94'te kalıyor.
2. Farklı veride sıralama tersine dönüyor: MIDV-500'de en iyisi M2. Öğrenen modeller yalnızca
   A4 sayfa gördü; M2 sadece düz kenar arıyor, kartta da var.
3. Klasikler kendi varsayımları bozulunca çöküyor: düşük kontrast (ikisi), dağınıklık (M1),
   el ve kadraj dışı köşe (M2). Bulanıklık tek başına hata nedeni çıkmadı. Öğrenen modeller
   MIDV-500'de kartın bir parçasını buluyor ve sonuç seed'e göre değişiyor.
4. M3, M2'den ~11 kat yavaş; MIDV-500'de bu fazladan süre bir şey kazandırmıyor.

**Sonuç:** iki aile farklı yerlerde bozuluyor. Öğrenen modelin bulduğu bölgede Hough araması
yapan karma bir yöntem gelecek çalışma olarak öneriliyor.
