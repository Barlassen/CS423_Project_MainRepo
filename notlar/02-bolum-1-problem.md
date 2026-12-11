# Bölüm 1 — Problem (12 Aralık)

**Dijital görüntü:** H × W piksellik ızgara, her pikselde 3 renk değeri (0-255). Orijin sol üst
köşede, x sağa, y aşağı doğru artar.

**Köşeler:** 4 nokta = 8 sayı. Sıra her yerde TL, TR, BR, BL (sol üst, sağ üst, sağ alt, sol alt).
Sıra karışırsa düzleştirilen sayfa aynalanır ya da döner, köşe hatası da şişer.

**Tarama hattı:** çekim → **yerelleştirme** (köşeleri bul) → **düzleştirme** (homografi ile
sayfayı düz görüntüye çevir) → iyileştirme. Proje yalnızca yerelleştirmeyi karşılaştırıyor.
Düzleştirme dört yöntem için ortak (`rectify.py`), böylece sonuçtaki fark yalnızca
yerelleştirmeden gelir.

**Perspektif:** Dikdörtgen sayfa fotoğrafta genel bir dörtgen olarak görünür. Uzak kenar kısalır,
paralel kenarlar paralelliğini kaybeder. **Düz çizgiler ise düz kalır**; M2 bu özelliğe dayanır.

**Zorluklar:** düşük kontrast, dağınık arka plan, sayfayı tutan el, kadraj dışı köşe,
bulanıklık, parlama.

**İki aile:**

| | Klasik (M1, M2) | Öğrenen (M3, M4) |
|---|---|---|
| Kural | İnsan yazar ("kenar bul, dörtgen seç") | Örneklerden öğrenilir |
| Veri | Gerekmez (sadece eşik ayarı) | Etiketli veri gerekir |
| Hız | Çok hızlı | Daha yavaş |
| Zayıf yanı | Varsayımı bozulunca çöker | Eğitim verisine benzemeyen görüntüde çöker |

**Araştırma sorusu:** Hangi aile hangi koşulda bozuluyor, eğitimde görmediği veride ne kadar
kaybediyor? Literatürdeki sayılar farklı kurulumlarla ölçüldüğü için doğrudan
karşılaştırılamaz. Bu proje hepsini **tek protokolde** ölçüyor.
