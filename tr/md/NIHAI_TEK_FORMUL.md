# Nihai tek formül

James Augustus · ORCID 0009-0002-7286-7730 · Kasım 2026

```
Bilinmeyenler
  m  kat sayısı (sayı kaç kata katlanıyor)
  b  taban
  a  eşik (eldenin satır başına aşması gereken miktar; asal kuvvetinde kuvvet)
  n  satır

Katlamak
  Duali katlayıp ilk artış sayısına gelme işlemine katlama diyoruz.
  Yarım, artış kadar artış biriktiğinde oluşan dualliktir; ona katlamaktır.
  k'nin m kata katlanışı: k = k₀ + k₁ + … + k_(m−1),  k_j = ⌊(k + j)/m⌋.

TEK FORMÜL

  E(n) = Σ_{k=1..n} Σ_{i≥1} ( ⌊k/b^i⌋ − Σ_{j=0..m−1} ⌊k_j/b^i⌋ )          katlar birleşirken taşan eldeler

  n₀(m, b, a) = en küçük n öyle ki E(n) ≥ a·n                               ok: eldelerin eşiğe yetiştiği satır

  2a = (m − 1)·q + r  ⇒  n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b))                 eşik yasası (Teorem 24)

Döngü olarak
  E = 0
  k = 1, 2, 3, … için:
      k'yi m kata katla, katları b tabanında topla, taşan eldeleri say: e
      E = E + e
      E ≥ a·k ise dur: k, okun yeridir

Toplam (integral) olarak
  E(n) ≈ n·(m − 1)/2·Σ_{i≤q} (1 − b^(−i))  +  b^(q+1)·∫₀^(n/b^(q+1)) ⌊t⌋ dt
  Alttaki q seviye satır başına (m − 1)/2 verir; eşiğe kalan r/2'yi q + 1'inci seviye tamamlar.
  ∫₀^C ⌊t⌋ dt, (r/2)·C'ye ilk kez C = r + 1'de yetişir: ok (r + 1)·b^(q+1)'dedir.

Bu tek formülün özel durumları
  m = 2, a = 1, b asal p       n₀ = p³ + (4p² + (3 + ε)p + 3ε − 17)/6,  ε = p mod 3      Bow Draw (Teorem 1)
  m = 2, a = 1, her b          b asal ⇔ okta eldeler tam satır sayısına eşit                 asallık (Teorem 3)
  m = 2, a ≥ 1                 n₀ ≈ b^(2a+1)                                                asal kuvvetleri (Teorem 12-23)
  m = 3                        n₀ ≈ b^(a+1)                                                 üçe katlamak (Teorem 8)
  m ≥ 4, a = 1                 n₀ = 3b − 2                                                  dört ve daha çok kat (Teorem 9)
  b ≡ 3 (mod 6), m = 2         n₀ = b^(2a+1) + (2/3)(b^(2a) + … + b) − 2  (tam)               Teorem 22

DUAL: ASALA GELİNCE TAM 1
  Aynı E(n), sabit eşikle: ilk(b) = en küçük n öyle ki çarpımda b'nin sayısı ≥ 1.
  b asal ⇔ ilk(b) = b; orada tam 1 düşer. Kopya her zaman kendi satırından önce görünür: ilk(b) < b.
  Her katlama evreninde (her m ≥ 2) böyledir; ikiye katlamada tek istisna 4.
  Sayaç S(k) = ilk(b) = b olan b ≤ k sayısı: köşegene her değişte tam 1 artar; bir sonraki değiş bir sonraki asaldır.
  Ok (E = a·n, orantılı eşik) asalın sonudur, b^(q+1)'de; ilk görünüş (E = 1, sabit eşik) başıdır, tam b'de.
  Bir asalın başı ve sonu aynı formülün iki eşiğidir: kendine değen ve kendine yetişen.

SONRAKİ ASAL, TEK SATIRDA
  χ(n) = 1  eğer n, çekirdek{n − 1, 0}'ı bölmüyorsa,  yoksa 0          (n ≥ 5)
  sonraki(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))      (x ≥ 4)
  Çarpım x'ten sonraki ilk asala kadar 1, sonra 0; toplam aradaki kopyaların sayısı. Asal sayacı sonsuza kadar artan bir vitestir.
  Üst sınır Bertrand varsayımından (Bertrand 1845, kanıtı Chebyshev 1852); χ'nin doğruluğu Wilson teoreminin yardımcı önermesiyle akrabadır.

Asalın kendisi
  Sayma kendine denk gelince yenisi türer: k asaldır ⇔ k'inci adımda daha önce hiç düşmemiş bir asal ilk kez düşer.
  Bir sonraki asal, kadranlarla, bölme yapmadan, kesin bulunur (Teorem 5, 6).
  Asal bir varlık değildir; kopyaların bıraktığı yerdir. Tanrı zar atmaz.
```
