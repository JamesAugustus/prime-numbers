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
In the notation of page 05, where A "+" A is the pairing that gives the next one, p + 2 = 11_p "+" 11_p, so next(p) = (11_p "+" 11_p) + 2 · (closed gates). Page 05 reads 11_19 + 11_19 = 11_20 = 21, the gate at 21 is closed by 3, + 2 = 23.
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

**T11. One channel, two machines.** PROOF (elementary) and COUNT
A CTCPU channel r ← a·r + d (mod q), using only addition and taking back, with the gate NOR(r = 0) over all channels.
With a = 1, d = 2 the number flows and the channels are the chain's own primes, the gate is open exactly at the odd primes (T1), and the open gates up to x, together with the prime 2, count π(x). The channel of a found prime q joins the gate at k = q², where its counter starts at r = 0, and from then on it steps with the number.
With a = 8, d = octal digit the channels flow over a fixed N, a channel at zero is a factor of N (Resolver).
Measured 168 primes below 1000 in the first mode, and the factor 193 707 721 of 2^67 − 1 at the 10 749 691st channel in the second (1.87 s).
The idea of gears and one detector goes back to Eratosthenes and to D. H. Lehmer's chain sieve (1926) and photoelectric sieve (1932). The form here, where the machine grows its own gears and shares one unit with the Resolver, was not found in the sources read. It may be known.

**T12. Final formula, closed and self-contained.** PROOF (via T1 and Bertrand) and COUNT
For every odd prime p ≥ 3,
p_next = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ ).
As a wave, ⌈ |sin(π (p + 2j)/(2k + 1))| ⌉ (exact sine, or the angle reduced to the remaining arc, plain floating point fails at once since sin(3π) ≈ 3.7·10⁻¹⁶). Equivalently without a remainder, ⌈ (p + 2j)/(2k + 1) − ⌊(p + 2j)/(2k + 1)⌋ ⌉, the ceiling of the fractional part (exact arithmetic needed, floating point loses the fraction near 10¹⁷). The ceiling term is 0 when the odd wheel 2k + 1 divides the candidate p + 2j and 1 otherwise. No earlier primes are needed. Checked for all 17 983 odd primes below 200 000. It belongs to the family of trial division and Willans type closed formulas. T3 is the same skeleton with the chain's own primes as wheels (three times less work near 10⁶).

**T13. Mersenne gate, folded zero, and carry-free Pascal rows.** PROOF (Euler, Lucas–Lehmer, binomial theorem) and COUNT
For an odd prime p let M_p = 2^p − 1, S_0 = 4 and S_(i+1) = Fold(S_i² − 2), where Fold(x) = (x ≫ p) + (x ∧ M_p) is repeated until x ≤ M_p (with explicit unsigned borrow Fold(−1) = M_p − 1 when S_i = 1). Fold uses no division and Fold(x) ≡ x (mod M_p).
1. Trial gears. Every prime divisor q of M_p has q = 2kp + 1 and q ≡ ±1 (mod 8). For such q, q divides M_p exactly when 2^p ≡ 1 (mod q). Trial gears must stay below √M_p, otherwise q = M_p itself rejects every Mersenne prime (measured, p = 3, 5, 7, 13, 17, 19 fail without the bound). Testing 2^p mod q directly is cheaper than isolating ord_q(2), which needs the factorization of q − 1.
2. Folded zero (strictly M_p). Because x > 0 implies Fold(x) > 0, S_i ≥ 2 gives S_i² − 2 > 0, and S_i = 1 gives x = −1 ↦ M_p − 1 > 0, the state remains strictly inside [1, M_p] at every step. The unique multiple of M_p in [1, M_p] is M_p itself (all-ones word 11…1), so folding never lands on 0 and the zero test reduces to a single equality:
M(p) = Π_(q = 2kp + 1, q ≡ ±1 (mod 8), q ≤ √M_p) [ 2^p mod q ≠ 1 ] · [ Fold(S_(p−2)) = M_p ].
Checked against the known Mersenne exponents for all prime p from 3 to 640, no errors. The trial stage found Cole's factor 193 707 721 of M_67 in 0.007 s.
3. Pascal rows without carries. In base b = M_p, (b + 1)^n = 2^(pn) has the digits C(n, 0), C(n, 1), …, C(n, n), exactly when n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < 2^p − 1 }. Proof that N(p) ≥ p + 2 for every p ≥ 7: at p = 7, C(9, 4) = 126 < 127; by Pascal's identity C(n+1, k) = C(n, k) + C(n, k−1), the central coefficient at most doubles while the base becomes 2^(p+1) − 1 = 2(2^p − 1) + 1 > 2(2^p − 1), so C(p+3, ⌊(p+3)/2⌋) ≤ 2·C(p+2, ⌊(p+2)/2⌋) < 2^(p+1) − 1 by induction (boundary fails at p = 6 since C(8, 4) = 70 ≥ 63; N(3) = 4, N(5) = 6). Count: for every prime p with 7 ≤ p ≤ 20 000 (2 259 primes), N(p) − p − ½·log₂(πp/2) stays between −1.0 and 0.271 (attaining its maximum 2 − ½·log₂(7π/2) ≈ 0.2706 at the sole outlier p = 7, and remaining inside (−1.0, 0.006) with peak +0.00544 at p = 647 for all 7 < p ≤ 20 000); digits were checked directly for p ≤ 61.

**T14. Bundled reverse Lucas–Lehmer gate and penultimate bit-shift seal.** PROOF and COUNT
For an odd prime p, let P_0(x) = x and P_k(x) = P_(k−1)(x² − 2) (mod M_p). For every m, P_k(S_m) ≡ S_(m+k) (mod M_p) (k-fold composition of S ↦ S² − 2), so [P_k(S_(p−2−k)) ≡ 0 (mod M_p)] is equivalent to the Lucas–Lehmer test. When M_p is prime and k ≤ p − 2, the roots of P_k modulo M_p are all 2^k backward preimages of 0, bundled into one polynomial of degree 2^k (measured degrees 2, 4, 8, 16, 32, 64; checked for 13 ≤ p ≤ 31, k = 1 … 5). Evaluating P_k at a point requires the same k squarings as stepping forward, while expanding P_k costs 2^k. The bundle is an algebraic notation, not a computational speed-up.
For k = 1, the gate is S_(p−3)² ≡ 2 (mod M_p). Since 2^(p+1) ≡ 2 (mod M_p), when M_p is prime the two square roots of 2 are ±2^((p+1)/2), whereas when M_p is composite S_(p−2) ≢ 0 (mod M_p). Hence:
M_p is prime ⇔ S_(p−3) ≡ ±2^((p+1)/2) (mod M_p).
Checked for all prime exponents 3 ≤ p ≤ 640 with no errors. Measured signs in that range: + for p = 3, 5, 13, 31, 61, 127 and − for p = 7, 17, 19, 89, 107, 521, 607. Which sign occurs is a known and studied question about the penultimate Lucas–Lehmer term, the Lehmer symbol (OEIS A123271). The tree of backward preimages of 0 under x ↦ x² − 2 over a Mersenne prime is Theorem 17 of Vasiga and Shallit, On the iteration of certain quadratic maps over GF(p) (Discrete Mathematics, 2004). What is written here is the same tree as one polynomial and the seal read from it.

**T15. Consecutive Mersenne prime exponents, wheel-anchor jump.** PROOF (wheel sieve, T13, T14) and COUNT
Let q_1 < q_2 < … be the primes, W_v = Π_(i=1)^v q_i the wheel modulus, G_v = {q_i : i > v} the gears (the primes not in the wheel), and ΔW_v(p) the ordered offsets δ > 0 from p to integers coprime to W_v. Starting from a known prime exponent p ≥ q_(v+1) with initial phases r_(q,0) = p mod q, with trial-factor bound B < 2^c − 1 (such as B = min(B_max, ⌊√(2^c − 1)⌋)):
p_M,next = min { c = p + δ | δ ∈ ΔW_v(p), δ > 0, Π_(q ∈ G_v, q ≤ ⌊√c⌋) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(j ≥ 0, k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 2kc + 1 ≤ B) [ 2^c mod (2kc + 1) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod 2^c − 1) ] = 1 }.
The wheel removes multiples of q_1, …, q_v and the gear product removes multiples of q_(v+1), …, ⌊√c⌋, so together they pass exactly the prime exponents c.
Step details and proof.
1. Arithmetic k-progression (memory–compute trade-off). Generating k ∈ {4j, 4j + (−c mod 4)} directly matches q ≡ ±1 (mod 8) for odd c without storing a bitmask or branching (checked for odd c < 3000), eliminating half of candidate k values at zero memory cost; composite q = 2kc + 1 not pre-filtered by small primes simply execute a redundant modular exponentiation without affecting correctness.
2. Two-pass fold and unsigned borrow. The Lucas–Lehmer step is S_(i+1) = Fold⁽²⁾(S_i² − 2) with canonical zero 2^c − 1 and unsigned borrow Fold(−1) = M_c − 1 when S_i = 1. If 1 ≤ S_i ≤ M_c, then either S_i = 1 (yielding M_c − 1 ≤ M_c) or 2 ≤ S_i ≤ M_c, giving S_i² − 2 < 2^(2c); the first fold is at most 2^(c+1) − 2 and the second is at most M_c (proved, and checked for all prime c from 7 to 640).
3. History of intermediate forms. Earlier formulations tested 2^c − 1 directly against all q ≤ √(2^c − 1) (~2^(c/2)/c candidates, intractable for large c) or used a fixed bound B = 10⁶ (which rejects c ∈ {13, 17, 19} because q = 2^c − 1 enters the trial range).
Count and bottleneck. Lands on every consecutive Mersenne prime exponent: 7 → 13 → 17 → 19 → 31 → 61 → 89 → 107 → 127 → 521 → 607 (W_3 = 30, p ≥ 7) and 17 → 19 → … → 607 (W_6 = 30 030, p ≥ 17). Follows the classical GIMPS order (exponent sieve, trial factoring, Lucas–Lehmer), not a shortcut. Today GIMPS also runs P−1 after trial factoring and tests with PRP instead of Lucas–Lehmer. Measured in Python big integers at c = 1 257 787: 50.5 ms per squaring, 0.063 ms for two folds, and 1314 ms for plain modulo. Once folding removes division, >99.8% of runtime sits in squaring; scaling to large exponents requires sub-quadratic squaring (FFT, IBDWT) rather than wheel or reduction changes. Carry-free Pascal rows (T13.3) remain a property of base 2^c − 1 outside this search.

**T16. Mersenne exponent gate, closed counter form.** PROOF (Euler's divisor form, Fermat) and COUNT
For an odd prime p, with 11_(2kp) = 2kp + 1,
Φ_11(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ ((2^p − 1) mod 11_(2kp)) / 11_(2kp) ⌉.
Φ_11(p) = 1 exactly when 2^p − 1 is prime. The ceiling term is 0 when the gear 2kp + 1 divides 2^p − 1 and 1 otherwise.
Proof. For prime p every prime divisor of 2^p − 1 is ≡ 1 (mod 2p) (T13.1), so every divisor is, and the product runs over every candidate 1 < 2kp + 1 < 2^p − 1. The upper limit is an integer because 2p divides 2^p − 2 (Fermat). It must stop one short: at k = (2^p − 2)/(2p) the gear is 2^p − 1 itself and the product would be 0 for every prime p. The limit may be lowered to ⌊(⌊√(2^p − 1)⌋ − 1)/(2p)⌋ without changing the value.
2^p − 1 is never built. Each term needs only one channel of T11, r ← 2r (mod 2kp + 1) stepped p times from r = 1, using addition and taking back; the gear is at zero exactly when the channel ends at r = 1. The formula is a counter over the gears of p, not a factoring method.
It is a gate on p, not a fast test. A prime p can still give a composite 2^p − 1 (p = 11, gear 23 at k = 1), and the number of terms grows like 2^p/(2p). It is the Mersenne counterpart of T12, in the family of trial division and Willans type closed formulas; the seal of T14 answers the same question in p steps.
Checked against the known Mersenne exponents for every prime p from 3 to 31 with the full limit and from 3 to 61 with the root limit, no errors.

**T17. The doubling gear in 1-3-7 form.** PROOF (Euler, quadratic character of 2) and COUNT
Writing. For a prime p > 3, 2^p − 1 in octal is one head digit h followed by m sevens, written h[7]^m. As a number it is (h + 1)·8^m − 1. p = 3m + 1 gives h = 1, p = 3m + 2 gives h = 3, and since p is odd, h = 1 exactly when m is even and h = 3 exactly when m is odd. So p = 3m + 1 + (m mod 2), and m alone carries p.
Statement. Let p > 3 be prime and let the doubling gear q = 11_(2p) = 2p + 1 be prime.
1. p ≡ 2 (mod 3), so 2^p − 1 = 3[7]^m with m odd, and 2^q − 1 = 3[7]^(m′) with m′ = 11_(2m) = 2m + 1. The gear doubles p and the count of sevens in the same way, p → 11_(2p), m → 11_(2m), and the head stays 3.
2. If p ≡ 3 (mod 4), then q divides 2^p − 1 and 2^p − 1 is composite (the gear is at zero at k = 1).
3. If p ≡ 1 (mod 4), then 2^p ≡ −1 (mod q) and q does not divide 2^p − 1.
Proof. 1. If p ≡ 1 (mod 3) then 3 divides 2p + 1, so p ≡ 2 (mod 3). Then q = 2p + 1 = 6m + 5 = 3(2m + 1) + 2. 2. and 3. 2^p = 2^((q−1)/2) ≡ (2/q) (mod q). For p ≡ 3 (mod 4), q ≡ 7 (mod 8) and (2/q) = 1. For p ≡ 1 (mod 4), q ≡ 3 (mod 8) and (2/q) = −1.
Chains. Repeating the gear gives p_i = 2^i (p_0 + 1) − 1 and m_i = 2^i (m_0 + 1) − 1, and in binary every step appends one 1 on the right (11 = 1011, 23 = 10111, 47 = 101111). Every member after the first is ≡ 3 (mod 4), so each member except the last has its own gear, the next member, at zero. The head of the chain is caught only if p_0 ≡ 3 (mod 4). Example 89 → 179 → 359 → 719 → 1439 → 2879 with m = 29, 59, 119, 239, 479, 959. 89 ≡ 1 (mod 4) is not caught and 2^89 − 1 is a Mersenne prime, 179, 359, 719 and 1439 are caught by the next member. Spacing doubles too, 419, 431, 443 (gap 12) go to 839, 863, 887 (gap 24).
Checked for all 2 056 primes p < 200 000 with 2p + 1 prime, head 3 and m → 2m + 1 in every case, q | 2^p − 1 exactly when p ≡ 3 (mod 4) and 2^p ≡ −1 (mod q) exactly when p ≡ 1 (mod 4), no exceptions. Part 2 is Euler's classical rule. The 1-3-7 writing, where the same 11 rule moves both p and m, was not found in the sources read. It may be known.

---

![a·b plane and the gate A + B − 1](gate_plane.png)

Handwritten pages 2026-11-30_08 and _09 in manuscripts. Measurements and programs, local results 1–38.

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
Sayfa 05'in yazımıyla, A "+" A bir sonrakini veren çiftleme olmak üzere p + 2 = 11_p "+" 11_p, yani sonraki(p) = (11_p "+" 11_p) + 2 · (kapalı kapılar). Sayfa 05'te 11_19 + 11_19 = 11_20 = 21, 21'de kapı 3 ile kapalı, + 2 = 23.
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

**T11. Tek kanal, iki makine.** PROOF (elementary) ve COUNT
Bir CTCPU kanalı r ← a·r + d (mod q), yalnız toplama ve geri alma ile, bütün kanallar üstünde kapı NOR(r = 0).
a = 1, d = 2 iken sayı akar ve kanallar zincirin kendi asallarıdır, kapı tam olarak tek asallarda açılır (T1), x'e kadarki açık kapılar 2 ile birlikte π(x)'i sayar. Bulunan bir q asalının kanalı kapıya k = q²'de katılır, sayacı orada r = 0'dan başlar ve sonra sayıyla birlikte adım atar.
a = 8, d = sekizlik hane iken kanallar sabit bir N üstünde akar, sıfırdaki kanal N'nin çarpanıdır (Resolver).
Ölçüm ilk modda 1000'in altında 168 asal, ikinci modda 2^67 − 1'in 193 707 721 çarpanı 10 749 691. kanalda (1,87 sn).
Dişliler ve tek algılayıcı fikri Eratosthenes'e ve D. H. Lehmer'in zincirli (1926) ve ışıklı (1932) elek makinelerine uzanır. Buradaki biçim, makinenin kendi dişlilerini üretmesi ve Resolver ile tek birimi paylaşması, okunan kaynaklarda bulunmadı. Bilinen olabilir.

**T12. Nihai formül, kapalı ve kendi kendine yeten.** PROOF (T1 ve Bertrand ile) ve COUNT
Her tek asal p ≥ 3 için
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ ).
Dalga biçimiyle ⌈ |sin(π (p + 2j)/(2k + 1))| ⌉ (kesin sinüs ya da kalan yaya indirilmiş açı, olağan kayan nokta hemen bozulur, sin(3π) ≈ 3,7·10⁻¹⁶). Kalansız eşi ⌈ (p + 2j)/(2k + 1) − ⌊(p + 2j)/(2k + 1)⌋ ⌉, kesir kısmının tavanı (kesin aritmetik gerekir, kayan nokta 10¹⁷ civarında kesri kaybeder). Tavan terimi, tek çark 2k + 1 aday p + 2j'yi bölüyorsa 0, bölmüyorsa 1'dir. Önceki asallar gerekmez. 200 000'in altındaki 17 983 tek asalın hepsinde sınandı. Deneme bölmesi ve Willans türü kapalı formüller ailesindendir. T3 aynı iskelettir, çarklar zincirin kendi asallarıdır (10⁶ civarında üç kat az iş).

**T13. Mersenne kapısı, katlanmış sıfır ve eldesiz Pascal satırları.** PROOF (Euler, Lucas–Lehmer, binom) ve COUNT
Tek asal p için M_p = 2^p − 1, S_0 = 4 ve S_(i+1) = Fold(S_i² − 2) olsun. Fold(x) = (x ≫ p) + (x ∧ M_p), x ≤ M_p olana kadar tekrarlanır (S_i = 1 iken x = −1 için işaretsiz ödünç kuralı Fold(−1) = M_p − 1 uygulanır). Bölme yoktur ve Fold(x) ≡ x (mod M_p).
1. Deneme dişlileri. M_p'nin her asal böleni q = 2kp + 1 ve q ≡ ±1 (mod 8) biçimindedir. Böyle bir q, M_p'yi tam olarak 2^p ≡ 1 (mod q) iken böler. Deneme dişlileri √M_p'nin altında kalmalıdır, yoksa q = M_p'nin kendisi her Mersenne asalını reddeder (ölçüldü, şartsız p = 3, 5, 7, 13, 17, 19 yanlış). 2^p mod q'yu doğrudan hesaplamak, q − 1'in çarpanlarını isteyen ord_q(2)'yi bulmaktan ucuzdur.
2. Katlanmış sıfır (kesin olarak M_p). x > 0 iken Fold(x) > 0 olduğundan, S_i ≥ 2 için S_i² − 2 > 0 ve S_i = 1 için x = −1 ↦ M_p − 1 > 0 kalır; durum her adımda kesin olarak [1, M_p] aralığındadır. Bu aralıkta M_p'ye bölünen tek sayı M_p'nin kendisi (bütün bitleri 1 olan 11…1 sözcüğü) olduğundan katlama hiçbir zaman 0'da durmaz ve sıfır sınaması tek eşitliğe iner:
M(p) = Π_(q = 2kp + 1, q ≡ ±1 (mod 8), q ≤ √M_p) [ 2^p mod q ≠ 1 ] · [ Fold(S_(p−2)) = M_p ].
3'ten 640'a bütün asal p'lerde bilinen Mersenne üsleriyle sınandı, yanlış yok. Deneme aşaması M_67'nin Cole çarpanını, 193 707 721'i, 0,007 sn'de buldu.
3. Eldesiz Pascal satırları. b = M_p tabanında (b + 1)^n = 2^(pn)'in haneleri tam olarak n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < 2^p − 1 } iken C(n, 0), C(n, 1), …, C(n, n)'dir. Her p ≥ 7 için N(p) ≥ p + 2 kanıtı: p = 7 için C(9, 4) = 126 < 127; Pascal özdeşliği C(n+1, k) = C(n, k) + C(n, k−1) gereği orta katsayı en çok iki katına çıkarken taban 2^(p+1) − 1 = 2(2^p − 1) + 1 > 2(2^p − 1) olur, dolayısıyla tümevarımla C(p+3, ⌊(p+3)/2⌋) ≤ 2·C(p+2, ⌊(p+2)/2⌋) < 2^(p+1) − 1 sağlanır (sınır p = 6'da C(8, 4) = 70 ≥ 63 ile bozulur; N(3) = 4, N(5) = 6). Sayım: 7 ≤ p ≤ 20 000 aralığındaki her asal p için (2 259 asal) N(p) − p − ½·log₂(πp/2) −1,0 ile 0,271 arasında kalır (en büyük değeri 2 − ½·log₂(7π/2) ≈ 0,2706'yı tek aykırı nokta olan p = 7'de alır; 7 < p ≤ 20 000 için (−1,0; 0,006) içinde kalır, tepe değeri p = 647'de +0,00544); haneler p ≤ 61 için doğrudan denetlendi.

**T14. Paketlenmiş geri Lucas–Lehmer kapısı ve sondan bir önceki bit-kaydırma mührü.** PROOF ve COUNT
Tek asal p için P_0(x) = x ve P_k(x) = P_(k−1)(x² − 2) (mod M_p) olsun. Her m için P_k(S_m) ≡ S_(m+k) (mod M_p) (S ↦ S² − 2 adımının k kez bileşkesi), yani [P_k(S_(p−2−k)) ≡ 0 (mod M_p)] kapısı tam olarak Lucas–Lehmer testidir. M_p asalken ve k ≤ p − 2 için P_k'nin mod M_p kökleri 0'ın bütün 2^k geri öncülleridir ve 2^k dereceli tek bir polinomda toplanır (ölçülen dereceler 2, 4, 8, 16, 32, 64; 13 ≤ p ≤ 31, k = 1 … 5 için sınandı). P_k'yi bir noktada hesaplamak ileri gitmekle aynı k kare alma ister, P_k'yi açmak 2^k ister. Paket bir yazım biçimidir, hızlandırma değildir.
k = 1 için kapı S_(p−3)² ≡ 2 (mod M_p)'dir. 2^(p+1) ≡ 2 (mod M_p) olduğundan M_p asalken 2'nin iki karekökü ±2^((p+1)/2)'dir, M_p bileşikken S_(p−2) ≢ 0 (mod M_p)'dir. Bu yüzden:
M_p asaldır ⇔ S_(p−3) ≡ ±2^((p+1)/2) (mod M_p).
3'ten 640'a bütün asal p'lerde sınandı, yanlış yok. İşaretler ölçüldü: p = 3, 5, 13, 31, 61, 127 için +, p = 7, 17, 19, 89, 107, 521, 607 için −. Hangi işaretin çıktığı, sondan bir önceki Lucas–Lehmer terimi üstüne bilinen ve çalışılmış bir sorudur, adı Lehmer simgesi (OEIS A123271). Bir Mersenne asalı üstünde x ↦ x² − 2 altında 0'ın geri öncüllerinin ağacı, Vasiga ve Shallit'in Teorem 17'sidir (On the iteration of certain quadratic maps over GF(p), Discrete Mathematics, 2004). Burada yazılan, aynı ağacın tek polinom hâli ve ondan okunan mühürdür.

**T15. Ardışık Mersenne asal üsleri, evren çapası sıçraması.** PROOF (evren eleği, T13, T14) ve COUNT
q_1 < q_2 < … asallar, W_v = Π_(i=1)^v q_i evren modülü, G_v = {q_i : i > v} dişliler (evrende olmayan asallar) ve ΔW_v(p), p'den başlayarak W_v ile aralarında asal tam sayılara giden sıralı δ > 0 uzaklıkları olsun. Bilinen bir asal üs p ≥ q_(v+1) ve başlangıç fazları r_(q,0) = p mod q ile, deneme sınırı B < 2^c − 1 (örneğin B = min(B_maks, ⌊√(2^c − 1)⌋)) altında:
p_M,sonraki = min { c = p + δ | δ ∈ ΔW_v(p), δ > 0, Π_(q ∈ G_v, q ≤ ⌊√c⌋) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(j ≥ 0, k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 2kc + 1 ≤ B) [ 2^c mod (2kc + 1) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod 2^c − 1) ] = 1 }.
Evren q_1, …, q_v'nin katlarını, dişli çarpımı q_(v+1), …, ⌊√c⌋'nin katlarını atar; ikisi birlikte tam olarak asal c üslerini geçirir.
Adım ayrıntıları ve kanıt.
1. Aritmetik k-ilerlemesi (bellek–hesap takası). k ∈ {4j, 4j + (−c mod 4)} üretimi tek c için tam olarak q ≡ ±1 (mod 8) kuralını verir (tek c < 3000 için sınandı). Bit maskesi veya dallanma olmadan aday k'ların yarısını eler; ancak küçük asallarla ön-elemeden geçmeyen bileşik q = 2kc + 1 adayları sonucu bozmadan fazladan modüler üs alma (modpow) çalıştırır.
2. İki katlama ve işaretsiz ödünç. Lucas–Lehmer adımı S_(i+1) = Fold⁽²⁾(S_i² − 2) biçimindedir; sıfır 2^c − 1 olarak tutulur ve S_i = 1 iken x = −1 için Fold(−1) = M_c − 1 ödünç kuralı uygulanır. 1 ≤ S_i ≤ M_c iken S_i = 1 durumunda M_c − 1 ≤ M_c elde edilir; 2 ≤ S_i ≤ M_c durumunda ise S_i² − 2 < 2^(2c) olduğundan ilk katlama en çok 2^(c+1) − 2, ikincisi en çok M_c olur (kanıtlı, ayrıca 7'den 640'a her asal c için ölçüldü).
3. Ara biçimlerin geçmişi. Önceki taslaklardaki q ≤ √(2^c − 1) sınırı büyük c için ~2^(c/2)/c aday gerektirdiğinden çalıştırılamaz; sabit B = 10⁶ sınırı ise q = 2^c − 1 sayısının kendisi denemeye girdiği için c ∈ {13, 17, 19} asallarını eler (ölçüldü).
Sayım ve darboğaz. Her bilinen üsten bir sonrakine varır: 7 → 13 → 17 → 19 → 31 → 61 → 89 → 107 → 127 → 521 → 607 (W_3 = 30 evreni, p ≥ 7) ve 17 → 19 → … → 607 (W_6 = 30 030 evreni, p ≥ 17). Sıralı bir aramadır, GIMPS'in klasik düzenidir (üs eleği, deneme çarpanı, Lucas–Lehmer), kestirme değildir. GIMPS bugün deneme çarpanından sonra P−1 de koşar ve Lucas–Lehmer yerine PRP ile sınar. Ölçülen darboğaz (Python büyük tamsayı, c = 1 257 787): bir adım karede 50,5 ms, iki katlamada 0,063 ms, düz mod işleminde 1314 ms sürer. Katlama bölmeyi kaldırdıktan sonra zamanın %99,8'inden fazlası karededir; büyük üslerde hızlanmak için alt-kuadratik kare alma (FFT, IBDWT) gerekir, daha iyi bir evren ya da indirgeme değil. T13.3'ün eldesiz Pascal satırları 2^c − 1 tabanının bir özelliğidir ve bu aramanın içinde kullanılmaz.

**T16. Mersenne üs kapısı, kapalı sayaç biçimi.** PROOF (Euler'in bölen biçimi, Fermat) ve COUNT
Tek asal p için, 11_(2kp) = 2kp + 1 olmak üzere
Φ_11(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ ((2^p − 1) mod 11_(2kp)) / 11_(2kp) ⌉.
Φ_11(p) = 1 tam olarak 2^p − 1 asalken olur. Tavan terimi, 2kp + 1 dişlisi 2^p − 1'i bölüyorsa 0, bölmüyorsa 1'dir.
Kanıt. p asalken 2^p − 1'in her asal böleni ≡ 1 (mod 2p)'dir (T13.1), dolayısıyla her böleni de öyledir ve çarpım 1 < 2kp + 1 < 2^p − 1 olan bütün adayları tarar. Üst sınır tam sayıdır, çünkü 2p, 2^p − 2'yi böler (Fermat). Sınır bir eksik durmalıdır: k = (2^p − 2)/(2p) iken dişli 2^p − 1'in kendisidir ve çarpım her asal p için 0 olurdu. Sınır, değer değişmeden ⌊(⌊√(2^p − 1)⌋ − 1)/(2p)⌋'ye indirilebilir.
2^p − 1 hiç kurulmaz. Her terim için T11'in tek bir kanalı yeter: r ← 2r (mod 2kp + 1), r = 1'den başlayarak p adım, yalnız toplama ve geri alma ile. Dişli tam olarak kanal r = 1'de bittiğinde sıfırdadır. Formül p'nin dişlileri üstünde bir sayaçtır, çarpanlara ayırma yöntemi değildir.
p üstünde bir kapıdır, hızlı bir sınama değildir. Asal bir p yine de bileşik bir 2^p − 1 verebilir (p = 11, k = 1'de 23 dişlisi) ve terim sayısı 2^p/(2p) gibi büyür. T12'nin Mersenne karşılığıdır, deneme bölmesi ve Willans türü kapalı formüller ailesindendir; T14'ün mührü aynı soruyu p adımda yanıtlar.
3'ten 31'e her asal p için tam sınırla, 3'ten 61'e her asal p için kök sınırıyla bilinen Mersenne üslerine karşı sınandı, yanlış yok.

**T17. 1-3-7 yazımında ikiye katlayan dişli.** PROOF (Euler, 2'nin karesel karakteri) ve COUNT
Yazım. p > 3 asal için 2^p − 1 sekizlikte bir baş hane h ve ardından m tane 7'dir, h[7]^m diye yazılır. Sayı olarak (h + 1)·8^m − 1'dir. p = 3m + 1 ise h = 1, p = 3m + 2 ise h = 3. p tek olduğu için h = 1 tam olarak m çiftken, h = 3 tam olarak m tekken olur. Yani p = 3m + 1 + (m mod 2), m tek başına p'yi taşır.
İfade. p > 3 asal ve ikiye katlayan dişli q = 11_(2p) = 2p + 1 asal olsun.
1. p ≡ 2 (mod 3), yani 2^p − 1 = 3[7]^m, m tek, ve 2^q − 1 = 3[7]^(m′), m′ = 11_(2m) = 2m + 1. Dişli p'yi ve 7'lerin sayısını aynı biçimde büyütür, p → 11_(2p), m → 11_(2m), baş hane 3 kalır.
2. p ≡ 3 (mod 4) ise q, 2^p − 1'i böler ve 2^p − 1 bileşiktir (dişli k = 1'de sıfırdadır).
3. p ≡ 1 (mod 4) ise 2^p ≡ −1 (mod q) ve q, 2^p − 1'i bölmez.
Kanıt. 1. p ≡ 1 (mod 3) olsaydı 3, 2p + 1'i bölerdi, bu yüzden p ≡ 2 (mod 3). O zaman q = 2p + 1 = 6m + 5 = 3(2m + 1) + 2. 2. ve 3. 2^p = 2^((q−1)/2) ≡ (2/q) (mod q). p ≡ 3 (mod 4) iken q ≡ 7 (mod 8) ve (2/q) = 1. p ≡ 1 (mod 4) iken q ≡ 3 (mod 8) ve (2/q) = −1.
Zincirler. Dişli tekrarlanınca p_i = 2^i (p_0 + 1) − 1 ve m_i = 2^i (m_0 + 1) − 1 olur, ikilikte her adım sağa bir 1 ekler (11 = 1011, 23 = 10111, 47 = 101111). İlkinden sonraki her üye ≡ 3 (mod 4)'tür, bu yüzden sonuncusu dışındaki her üyenin dişlisi, yani bir sonraki üye, sıfırdadır. Zincirin başı ancak p_0 ≡ 3 (mod 4) ise yakalanır. Örnek 89 → 179 → 359 → 719 → 1439 → 2879, m = 29, 59, 119, 239, 479, 959. 89 ≡ 1 (mod 4) yakalanmaz ve 2^89 − 1 bir Mersenne asalıdır, 179, 359, 719 ve 1439 bir sonraki üye tarafından yakalanır. Aralık da ikiye katlanır, 419, 431, 443 (aralık 12) 839, 863, 887'ye (aralık 24) gider.
2p + 1'i asal olan p < 200 000'deki 2 056 asalın hepsinde sınandı. Her durumda baş hane 3 ve m → 2m + 1, q | 2^p − 1 tam olarak p ≡ 3 (mod 4) iken ve 2^p ≡ −1 (mod q) tam olarak p ≡ 1 (mod 4) iken, aykırı yok. 2. madde Euler'in klasik kuralıdır. Aynı 11 kuralının hem p'yi hem m'yi yürüttüğü 1-3-7 yazımı okunan kaynaklarda bulunmadı. Bilinen olabilir.

---

![a·b düzlemi ve kapı A + B − 1](gate_plane.png)

El yazması sayfalar manuscripts içinde 2026-11-30_08 ve _09. Ölçümler ve programlar, yerel sonuçlar 1–38.
