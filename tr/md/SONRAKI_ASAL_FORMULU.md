# Bir sayıdan sonraki asalın formülü

James Augustus · ORCID 0009-0002-7286-7730 · Kasım 2026

## 1. Formül

Çekirdek{n, 0}, 0'dan n'ye kadar orta hanelerin çarpımıdır (FactorX notasyonu):

```
çekirdek{n, 0} = Π_{k = 0}^{n} C(k, ⌊k/2⌋)
```

```
sonraki(x) = en küçük n > x öyle ki  n,  çekirdek{n − 1, 0}'ı bölmez.
```

Okunuşu: bir sayı asalsa, kendinden önceki çekirdekte hiç yoktur ve kendi satırında tam 1 ile girer.

Bir kopya ise kendinden önceki çekirdekte zaten vardır. Bu yüzden x'ten sonra çekirdeğe "yeni" giren ilk sayı, x'ten sonraki asaldır. Tek istisna 4'tür.

Aynı formül eldelerle yazılırsa: n = q₁^e₁ · q₂^e₂ · … için

```
n asal  ⇔  bir q_i için  E(n − 1, q_i) < e_i      (n ≠ 4),
```

E(n − 1, q), q'nun tabanında 1'den n − 1'e kadar katlarken taşan eldelerin toplamıdır.

Asalda (n = p, e = 1) bu, E(p − 1, p) = 0 demektir: p'ye gelene kadar p tabanında hiç taşma olmaz.

## 2. Sayaç olarak

```
S(k) = çekirdek{k, 0}'ı bölen farklı asalların sayısı.
```

S, her asalda tam 1 artar, başka hiçbir yerde artmaz. Yani S(k) = π(k), ve

```
sonraki(x) = en küçük n > x öyle ki S(n) = S(x) + 1.
```

Sayma kendine denk gelince yenisi türer.

## 3. Kadranlarla, bölmeden

p asal olsun. Her q ≤ p asalının bir kadranı vardır ve her adımda bir ilerler (q'da başa döner). p < n < p² için:

```
n asal  ⇔  n'de hiçbir kadran sıfırda (hiçlikte) değil.
```

Bir sonraki asal, p'den ileri sayarken hiçbir kadranın sıfırda olmadığı ilk yerdir.

## 4. Örnekler

97'den sonra: 98, 99, 100 çekirdek{97, 0}'da zaten var (98 ilk kez 8. satırda, 99 11.'de, 100 6.'da görünür).

```
101 yok, 101. satırda tam 1 ile girer.          sonraki(97) = 101
1000'den sonra:                                                  sonraki(1000) = 1009
7919'dan sonra:                                                  sonraki(7919) = 7927
Kadranlar, 97'den sonra:                                         101, 103, 107
```

## 5. Her evrende

Sayı ikiye değil m kata katlansa da formül aynıdır: asal, kendi satırında tam 1 ile girer. Kopya kendinden önce görünür. Üçe ve daha çok kata katlamada istisna yoktur, 4 de kurala uyar.

## 6. Kanit durumu

| | |
|---|---|
| Asal kısmı (asal kendinden önceki çekirdekte yoktur, kendi satırında tam 1 girer) | elle kanıtlı (Teorem 5, 25) |
| Kopya kısmı (kopya kendinden önce görünür), ikiye katlama | elle kanıtlı (aşağıda, 7) |
| Sayaç S(k) = π(k) | elle kanıtlı (Teorem 5) |
| Kadranlar | elle kanıtlı (Teorem 6) |
| Kopya kısmı, m ≥ 3 kat | aynı yöntem işler görünüyor, sayıldı: 3, 4, 5, 7 kata 3000'e kadar, aykırı yok |

## 7. Kopya kisminin kaniti (i̇ki̇ye katlama)

Kummer'e göre C(k, ⌊k/2⌋)'deki q sayısı, ⌊k/2⌋ + ⌈k/2⌉ toplamını q tabanında yaparken çıkan elde sayısıdır. n bir kopya, n ≠ 4, ve q^e ‖ n olsun. Gösterilecek olan: 1 ≤ k ≤ n − 1 satırlarında q'nun eldeleri toplamı en az e. n bir kopya ve q, n'yi böldüğü için n ≥ 2q.

| | |
|---|---|
| q tek ise: | k = q satırı 1 elde verir. i = 0, …, e − 2 için k = (q + 1)·q^i satırında yarımın i'nci hanesi |

(q + 1)/2'dir. İkiyle toplanınca q'yu aşar, en az 1 elde. Bu satırlar çift, q tek. Hepsi farklı.

```
En büyüğü (q + 1)·q^(e−2) < q^e ≤ n. Toplam en az 1 + (e − 1) = e.
```

| | |
|---|---|
| q = 2 ise: | e = 1 için 2. satır 1 elde verir. e ≥ 2 için 4, n'yi böler ve n ≠ 4 olduğundan n ≥ 8. |

2, 4, …, 2^(e−1) satırları birer elde verir (e − 1 elde). 6. satırda yarım 3 = 11₂, 2 elde verir, 6 ≤ n − 1. Toplam en az e + 1.

| | |
|---|---|
| n = 4'te yalnız 2. satır elde verir: 1 elde var, 2 gerekir. Tek istisnanın 4 olmasının nedeni budur. | ∎ |

## 8. Klasi̇k karşiliklari

C(k, ⌊k/2⌋) = k! / (⌊k/2⌋! · ⌈k/2⌉!) olduğundan:

Asal kısmı, p'nin (p − 1)!'i bölmemesinin bu çarpımdaki karşılığıdır.

Kopya kısmı, "n bir kopya ve n ≠ 4 ise n, (n − 1)!'i böler" klasik sonucunun bu çarpımdaki karşılığıdır.

Kadranlar, Eratosthenes eleğinin kendisidir.

S(k) = π(k), tanımdan hemen çıkar.

Wilson teoremi (Waring 1770, kanıtı Lagrange 1771): p asaldır ⇔ (p − 1)! ≡ −1 (mod p). Kopya kısmının dayandığı "n kopya ve n ≠ 4 ise n | (n − 1)!" sonucu bu teoremin bilinen yardımcı önermesidir. Asal ile kopyayı (n − 1)! üzerinden ayıran yol Wilson'ındır. Bizim formül aynı ayrımı (n − 1)! yerine çekirdek{n − 1, 0} üzerinden, eldelerle yapar.

Formülün hesap yükü deneme bölmesiyle aynıdır. Bir hız üstünlüğü iddiası yoktur. Formülün söylediği hızla ilgili değil, asalın nerede ve nasıl doğduğuyla ilgilidir: kendi satırında, tam 1 ile.

Bir sonraki asalı söylemek için bir öncekini bilmek gerekir. 16 + 5 = 21 demek için önce 16'yı bilmem gerekir ki 5 fazlasını bileyim. Sayaç bu yüzden formülün doğal biçimidir: sayma kendine denk gelince yenisi türer. 5'e 3 eklenince 8 olmasının sebebi de, 0'a 1 eklenince 1 olduğunu kabul etmemizdir. Her sayma bir kabulle başlar ve her adım bir öncekine dayanır. Bir sonraki asalı bir öncekinden okumak da sayının kendisi kadar doğaldır.

## 9. Tek satirda

```
χ(n) = 1  eğer n, çekirdek{n − 1, 0}'ı bölmüyorsa,  yoksa 0          (n ≥ 5)
```

```
sonraki(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))      (x ≥ 4)
```

Çarpım, x'ten sonraki ilk asala kadar 1, sonra 0'dır. Toplam, aradaki kopyaların sayısıdır. Üst sınır 2x − 1, çünkü x ile 2x arasında her zaman bir asal vardır (Bertrand). Sayıldı: 4 ≤ x ≤ 5000, hepsi doğru.

Bertrand varsayımı: J. Bertrand (1845) ortaya attı, P. L. Chebyshev (1852) kanıtladı.

Asalları sayarak bulan klasik formül C. P. Willans'ındır (1964): Wilson teoremiyle bir asallık işareti kurar ve n'inci asala kadar sayar. Bizim formül işareti çekirdekten, eldelerle alır ve bir öncekinden sonrakine gider. Bir öncekinden sonrakini veren bir başka bilinen formül J. M. Gandhi'nindir (1971).

C. P. Willans, The Mathematical Gazette 48 (1964), 413-415. J. M. Gandhi, Proc. Washington State Univ.

Conference on Number Theory (1971), 96-106.

Programda: FACTORX_MINI.html, "4. Sayaç: asala gelince 1" (şu sayıdan sonraki asal) ve "1. FactorX" (kadranlar).

