# Theorems, 30 November 2026

James Augustus · ORCID 0009-0002-7286-7730

Statements only, one after another. Labels follow the thesis.
**PROOF** proven. **PROOF (elementary)** proven in a line of basic arithmetic. **CLASSICAL** known result, written in this language. **COUNT** checked by computer in the given range, not a proof.

Notation. 11_x = x + 1 (the successor of x). a·b is a product, read as column a, level b. On the handwritten pages it is written a.b, so 5.1 there means 5 × 1, not five point one.

---

**T1. Gear gate.** CLASSICAL (trial division, Eratosthenes)
Let the gears be all primes G with G² ≤ k. For odd k ≥ 3, the gate is open (no gear at zero) exactly when k is prime. T2 shows the chain always has all these gears.

**T2. The chain feeds itself.** PROOF (uses Bertrand, CLASSICAL)
The next candidate after y_n is below 2y_n, so every gear it needs (G ≤ √k ≤ y_n) has already been found by the chain. No outside primality information is used.

**T3. Next prime, gear form.** PROOF
For an odd prime p, with Gate(k) = 1 when some gear is at zero at k (k is a copy) and 0 when the gate is open,
next(p) = p + 2 + 2 · Σ_(m=1)^(p − 2) Π_(j=1)^(m) Gate(p + 2j).
The product stays 1 over the copies after p and turns 0 at the next prime, so the sum counts the odd copies in between. Checked for every odd prime below 10⁶.
The same in state form (plateau):
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),  x_(n+1) = x_n + 2 z_(n+1),  y_(n+1) = 11_(x_(n+1)).
z_(n+1) is half the gap between consecutive primes.

**T3b. Next prime, core form.** PROOF (thesis, Theorem 25. CLASSICAL counterpart Wilson)
χ(n) = 1 if n does not divide core{n − 1, 0}, otherwise 0. core{n, 0} = Π_(k=1)^(n) C(k, ⌊k/2⌋).
next(x) = x + 1 + Σ_(j=x+1)^(2x − 1) Π_(n=x+1)^(j) (1 − χ(n))   (x ≥ 4).
A prime is absent from the core before it and enters at its own row with exactly 1. T3 has the same shape. It replaces χ (divisibility of a very large product) with the gate (ring counters that only add), and steps over odd numbers only, so it has half the terms.

**T4. Direct index.** CLASSICAL (Willans family, gate from gears instead of Wilson)
y_n = 1 + Σ_(k ≥ 1) 1( Σ_(i=2)^(k) (1 − Gate(i)) < n ).

**T5. Threshold rule.** PROOF (elementary)
11_u + 11_v − 1 = 11_(u+v). Each part brings its own +1, the sum has one threshold.
Example 5·1 + 5·2 → 7·2 (4 + 9 = 13). Example 2·2 + 7·2 → 17 (3 + 13 = 16).

**T6. The gate drops shared gears.** PROOF (elementary)
If g ≥ 2 divides both A and B, then g does not divide A + B − 1, because A + B − 1 ≡ −1 (mod g).

**T7. Gate prime chance.** CLASSICAL (heuristic) and COUNT
If A and B share the primes p, the chance that A + B − 1 is prime is Π p/(p − 1) times that of an ordinary number of the same size.
Measured with 200 000 random pairs A, B below 10⁶, both multiples of the level, against 1/ln(A + B − 1). Measured 1.99 (level 2), 3.00 (level 6), 3.75 (level 30), 4.37 (level 210). Expected 2, 3, 3.75, 4.375.

**T8. Odd numbers, one split exactly for primes.** PROOF
For odd n ≥ 3, a split n = u + v (u ≥ v ≥ 1) with 11_u and 11_v both prime exists if and only if n is prime. Then it is unique, u = n − 1, v = 1.
Proof. (u + 1) + (v + 1) = n + 2 is odd, so one of the two primes is 2, so v = 1 and u + 1 = n.
This is not a fast test, since asking whether 11_u is prime is still inside it.

**T9. Even splits and Goldbach.** PROOF (equivalence) and COUNT
For even n, the splits n = u + v with 11_u and 11_v both prime are exactly the ways of writing n + 2 as a sum of two primes.
No even n from 4 to 10⁷ is without such a split. Goldbach's conjecture has already been verified up to 4 · 10¹⁸ (Oliveira e Silva, Herzog and Pardi, 2014) and remains unproven. The value of the count here is that the number of splits approaches the Hardy–Littlewood estimate (ratio 0.996 at 10⁷).

**T10. Base a blocks.** PROOF (elementary)
11a² + a = [11] 1 0 _a (Horner, exponents 2 1 0, the bracket is one digit).
a + a/(a² + a) = 111_a / 11_a.

---

![a·b plane and the gate A + B − 1](gate_plane.png)

Handwritten pages 2026-11-30_08 and _09 in manuscripts. Measurements and programs, local results 1–18.

---

# Teoremler, 30 Kasım 2026

James Augustus · ORCID 0009-0002-7286-7730

Yalnız ifadeler, alt alta. Etiketler tezdeki gibi.
**PROOF** kanıtlı. **PROOF (elementary)** tek satırlık temel aritmetikle kanıtlı. **CLASSICAL** bilinen sonuç, bu dilde. **COUNT** verilen aralıkta bilgisayarla sayıldı, kanıt değil.

Yazım. 11_x = x + 1 (x'in bir sonrakisi). a·b bir çarpımdır, a sütun, b kat. El yazması sayfalarda a.b diye yazılır, yani oradaki 5.1, 5 × 1 demektir, ondalık sayı değildir.

---

**T1. Dişli kapı.** CLASSICAL (deneme bölmesi, Eratosthenes)
Dişliler G² ≤ k olan bütün asallar olsun. Tek k ≥ 3 için kapı (hiçbir dişli sıfırda değil) tam olarak k asalken açıktır. Zincirin bu dişlilerin hepsine her zaman sahip olduğunu T2 gösterir.

**T2. Zincir kendini besler.** PROOF (Bertrand kullanılır, CLASSICAL)
y_n'den sonraki aday 2y_n'nin altındadır, bu yüzden gereken her dişliyi (G ≤ √k ≤ y_n) zincir zaten bulmuştur. Dışarıdan asallık bilgisi kullanılmaz.

**T3. Sonraki asal, dişli biçimi.** PROOF
Tek asal p için, Gate(k) = 1 (k'da bir dişli sıfırda, k bir kopya) ve kapı açıkken 0 olmak üzere
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p − 2) Π_(j=1)^(m) Gate(p + 2j).
Çarpım p'den sonraki kopyalar boyunca 1 kalır, sonraki asalda 0 olur. Toplam aradaki tek kopyaları sayar. 10⁶'nın altındaki her tek asal için sınandı.
Aynısı durum biçiminde (plato):
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),  x_(n+1) = x_n + 2 z_(n+1),  y_(n+1) = 11_(x_(n+1)).
z_(n+1), ardışık iki asal arasındaki boşluğun yarısıdır.

**T3b. Sonraki asal, çekirdek biçimi.** PROOF (tez, Teorem 25. Klasik karşılığı Wilson)
χ(n) = 1 eğer n, çekirdek{n − 1, 0}'ı bölmüyorsa, yoksa 0. çekirdek{n, 0} = Π_(k=1)^(n) C(k, ⌊k/2⌋).
sonraki(x) = x + 1 + Σ_(j=x+1)^(2x − 1) Π_(n=x+1)^(j) (1 − χ(n))   (x ≥ 4).
Asal kendinden önceki çekirdekte yoktur ve kendi satırında tam 1 ile girer. T3 aynı biçimdedir. χ'nin (çok büyük bir çarpımın bölünmesi) yerine kapıyı (yalnız toplayan halka sayaçları) koyar ve yalnız tek sayılar üstünde adım atar, yani terim sayısı yarıdır.

**T4. Doğrudan sıra.** CLASSICAL (Willans ailesi, kapı Wilson yerine dişlilerden)
y_n = 1 + Σ_(k ≥ 1) 1( Σ_(i=2)^(k) (1 − Gate(i)) < n ).

**T5. Eşik kuralı.** PROOF (elementary)
11_u + 11_v − 1 = 11_(u+v). Her parça kendi +1'ini getirir, toplamın tek eşiği vardır.
Örnek 5·1 + 5·2 → 7·2 (4 + 9 = 13). Örnek 2·2 + 7·2 → 17 (3 + 13 = 16).

**T6. Kapı ortak dişlileri atar.** PROOF (elementary)
g ≥ 2 hem A'yı hem B'yi bölüyorsa A + B − 1'i bölmez, çünkü A + B − 1 ≡ −1 (mod g).

**T7. Kapının asal şansı.** CLASSICAL (sezgisel) ve COUNT
A ile B'nin ortak asalları p ise A + B − 1'in asal olma şansı, aynı büyüklükteki sıradan bir sayınınkinin Π p/(p − 1) katıdır.
Ölçüm 10⁶'nın altında, ikisi de katın katı olan 200 000 rastgele A, B çiftiyle, 1/ln(A + B − 1)'e göre yapıldı. Ölçülen 1,99 (kat 2), 3,00 (kat 6), 3,75 (kat 30), 4,37 (kat 210). Beklenen 2, 3, 3,75, 4,375.

**T8. Tek sayılarda bölme yalnız asallarda var.** PROOF
Tek n ≥ 3 için 11_u ve 11_v'nin ikisinin de asal olduğu bir n = u + v (u ≥ v ≥ 1) bölmesi ancak ve ancak n asalsa vardır. O zaman tektir, u = n − 1, v = 1.
Kanıt. (u + 1) + (v + 1) = n + 2 tektir, bu yüzden iki asaldan biri 2'dir, yani v = 1 ve u + 1 = n.
Bu hızlı bir sınama değildir, çünkü "11_u asal mı" sorusu yine içindedir.

**T9. Çift bölmeler ve Goldbach.** PROOF (denklik) ve COUNT
Çift n için 11_u ve 11_v'nin ikisi de asal olan n = u + v bölmeleri, tam olarak n + 2'nin iki asalın toplamı olarak yazılışlarıdır.
4'ten 10⁷'ye bölmesiz çift n yok. Goldbach sanısı 4 · 10¹⁸'e kadar zaten doğrulanmıştır (Oliveira e Silva, Herzog ve Pardi, 2014) ve kanıtlanmış değildir. Buradaki sayımın değeri, bölme sayısının Hardy–Littlewood tahminine yaklaşmasındadır (10⁷'de oran 0,996).

**T10. a tabanında bloklar.** PROOF (elementary)
11a² + a = [11] 1 0 _a (Horner, üsler 2 1 0, köşeli parantez tek basamak).
a + a/(a² + a) = 111_a / 11_a.

---

![a·b düzlemi ve kapı A + B − 1](gate_plane.png)

El yazması sayfalar manuscripts içinde 2026-11-30_08 ve _09. Ölçümler ve programlar, yerel sonuçlar 1–18.
