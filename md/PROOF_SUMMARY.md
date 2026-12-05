# Where primes form: what is proved

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730)

November 2026 · Proof summary

Private work. It has not been read by an independent reader. The detailed proofs are in the thesis "Primes: the place the copies leave". Here each result is given together with the type of its proof.

## Abstract

Folding a number onto itself and counting the carries that overflow while the folds are added shows exactly where primes form. Every prime has an arrow. The position of the arrow is a closed formula, and the path to the arrow is the same rhythm for every odd prime. If a number is prime, the carries stop exactly at the arrow. If it is a copy, they go past the arrow. The next prime is found without dividing, as the prime that drops for the first time when the counting meets itself. The same method also works when the number is folded into more than two parts and for all powers of primes. Some of the results are proved by hand, some with computer assistance (polynomial certificate and exact computation for a whole class). All of them were also checked by three independent counting methods.

## 1. Introduction

The distribution of primes looks irregular. In this work I do not search for primes. I look at the copies. Every prime produces its own copies, and what remains when the copies are removed are the primes. A prime is not a thing in itself. It is the place the copies leave.

The operation that separates a copy from a prime is folding. The central coefficient of row n is C(n, ⌊n/2⌋). The number of times a prime p divides it is the number of carries that occur when ⌊n/2⌋ and ⌈n/2⌉ are added in base p (Kummer). The sum of these numbers from 1 to n is E(n, p): the total count of p in the product of central coefficients. A prime plays a single rhythm in its own base. Inside a copy, the rhythms of several primes are stacked on top of each other. All results come from this difference.

I did not find these results in the sources I read. They may be known results. If earlier sources are pointed out, I will be glad and will add them in the next version. In 2026 Levent Alpöge announced a proof of the Riemann hypothesis. That Alpöge is an excellent mathematician is beyond question.

### 1.2 God does not play dice

The idea behind this work is this: God does not play dice. The distribution of primes looks random, but no prime is random. Every prime plays a single rhythm and stops at its own arrow, on the row given by an exact formula. What looks random is the stacking of these definite rhythms in the copies. Nothingness begins with a carry, with a debt. The number changes without pause to escape nothingness, and each change determines the next step exactly.

This idea was measured. The sign the dial rule puts on each number is the Möbius function μ(n): every prime flips the sign once, and numbers with a square factor get 0. The sum of the signs is the Mertens function M(x). Model: put +1 or −1 with equal probability at the same square-free positions (a coin toss). For 1000 ≤ x ≤ 10⁷ the largest |M(x)|/√x of the rule is 0.472. Forty coin-toss trials in two separate runs stayed between 1.15 and 3.27. None of them is as calm as the rule. In the prime count itself the gap is smaller: the largest |π(x) − li(x)|/√x is 0.367. In Cramér's model (each n counts as prime with probability 1/ln n) ten trials stayed between 0.32 and 0.87, and one went below the real value. So the calm is clear against the coin toss on square-free positions, and only a tendency against Cramér's model. This is a known phenomenon (Cramér 1936, Granville 1995). The measurement agrees with it.

### 1.3 Proof types

| label | meaning |
|---|---|
| **BY HAND** | a proof on paper with every step written out. The steps were also checked by counting |
| **CERTIFICATE** | computer assisted: polynomial identities and inequalities, for every base in a class |
| **CLASS COMPUTATION** | computer assisted: the exact computation carried out for a whole class (b = M·t + c, t symbolic) |
| **EQUIVALENCE** | a proved translation of a known statement into this language |
| **COUNT** | measurement. Not a proof |

## 2. Where primes form

This section is the core of the work: where a prime stops, how a prime is separated from a copy, and how the next one forms.

### 2.1 The position of the arrow

> **Theorem 1 (Bow Draw).** Let p be prime. The total of the carries equals the row number at exactly one place: E(n, p) = n only at n = n(p). Before it the total carry is always smaller, after it always larger. n(2) = 12, n(3) = 33, and for p ≥ 5
>
> n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17) / 6,  ε = the remainder of p modulo 3.

Status: **BY HAND**, for all primes (Bow Draw, doi:10.5281/zenodo.24451375, Sections 5.4-5.5). Count: all 455 052 509 primes with 5 ≤ p < 10¹⁰.

The position of the arrow is the formula that shows where primes form: every prime stops at its own arrow on the number line, on an exact row just beyond p³.

### 2.2 The path to the arrow

> **Theorem 2 (rhythm).** Let b ≥ 3 be odd. For 0 ≤ n ≤ b³ − 1 − 2b², d(n + 2b²) = d(n) − (b + 1), where d(n) = E(n, b) − n.

Each full beat (2b² rows) is the same as the one before, only b + 1 lower. Status: **BY HAND**. Count: odd bases 3 ≤ b ≤ 151, 66 718 575 rows.

### 2.3 Prime or copy

> **Theorem 3 (primality).** For b ≥ 2: b is prime ⇔ V<sub>b</sub>(n(b)) = n(b). If b is a copy, V<sub>b</sub>(n(b)) > n(b).

In a prime the overflows stop exactly where the arrow falls. In a copy they go past the arrow. Status: **BY HAND**. The finite part reduces to checking eleven bases one by one. Count: 2 ≤ b < 10⁶.

### 2.4 The next prime

> **Theorem 5 (prime tracking).** k is prime ⇔ at step k a prime that has not dropped at any earlier step drops for the first time. That prime is k itself, and its drop is exactly 1.

> **Theorem 6 (dials).** Let p be prime, and let the dial of every prime q ≤ p stand at its position at p. For p < n < p²: n is prime ⇔ at n no dial is at nothingness.

When the counting meets itself, a new one is born: the next prime is the prime that drops for the first time, and it is found exactly with the dials, without dividing. Status: **BY HAND**. Count: the 169 dials at p = 1009, 79 661 primes up to 1 018 081.

### 2.4.1 Exactly 1 on reaching the prime: the counter

Let first<sub>m</sub>(b) be the row where b first appears in the product of central coefficients when the number is folded into m parts (for every q^e ‖ b, the carries of q catch up with e).

> **Theorem 25 (counter).** Let m ≥ 2. If b is prime, first<sub>m</sub>(b) = b, and at that row b goes from 0 to exactly 1. If b is a copy, first<sub>m</sub>(b) < b. In folding into two the only exception is 4 (first₂(4) = 4).

Prime part: for k < p, k! contains no p. At k = p, p! contains a single p, and m times p is smaller than p: exactly 1. Status: **BY HAND**. Copy part: when q^e ‖ b and q + e − 1 ≤ m·(q − 1), every row after q gives at least one q, so first(q^e) ≤ q + e − 1 < b. For folding in two, **BY HAND** for every copy: if q is odd, rows k = q and k = (q + 1)·q^i (i = 0, …, e − 2) give at least e carries. For q = 2, rows 2, 4, …, 2^(e−1) and row 6 (n ≠ 4). For m ≥ 3, **COUNT** (b ≤ 3000. No counterexample). Classical counterparts: the prime part is p ∤ (p − 1)!, the copy part is "if n is a copy and n ≠ 4 then n | (n − 1)!" (the lemma of Wilson's theorem), the dials are the sieve of Eratosthenes. No speed advantage is claimed.

The counter S(k) is the number of b up to k with first(b) = b: the points that touch the diagonal in the graph. Each time it touches the diagonal it increases by exactly 1, and S(k) = π(k). The next touch is the next prime. This is the dual of the arrow. The same E(n) gives the end of a prime with a proportional threshold (E = a·n), around b^(q+1), and gives its beginning with a constant threshold (E = 1), exactly b. A prime touches itself and catches up with itself. The two are two thresholds of the same formula.

### 2.5 The arrow of a copy

> **Theorem 4 (arrow of a copy).** The arrow of a squarefree copy is the arrow of its largest prime factor.

> **Theorem 11 (arrow of a copy, general).** Let m be a copy with prime power factors q₁^a₁, …, q<sub>k</sub>^a<sub>k</sub>. At row n the count of m in the product equals n ⇔ for one of the factors K<sub>i</sub>(n) = n and for all the other factors K<sub>j</sub>(n) ≥ n.

Status: **BY HAND**. Count: 367 copies up to 1000. Only 72, 360 and 544 have overlapping windows (the three exceptions published in the paper).

## 3. Other universes

When the number is folded into m parts instead of two:

> **Theorem 7 (common increase).** Over m·p^i consecutive rows, the average carry passing to level i is exactly (m − 1)/2 · (1 − 1/p^i). When the number of parts increases by one, this average increases by ½ · (1 − 1/p^i).

> **Theorem 8 (folding into three).** Let m = 3 and p ≥ 5 prime. If p ≡ 2 (mod 3), the region of the arrow is p² + p − 2 ≤ n ≤ p² + 2p − 1. If p ≡ 1 (mod 3), the carries skip zero at p² + (3p − 3)/2.

> **Theorem 9 (four or more parts).** Let m ≥ 4 and p ≥ 3 prime. The arrow is at 3p − 2. The only exception is m = 4, p = 5: there also n = 24.

Status: all three **BY HAND**. Count: m = 2 … 17, p < 10⁶ for m = 11, 13, 17.

> **Theorem 10 (Riemann in the language of arrows).** Riemann hypothesis ⇔ for every ε > 0, Θ<sub>arrow</sub>(y) − t(y) = O(y^(1/6 + ε)).

In folding into two the exponent is 1/6, in folding into three it is 1/4. Status: **EQUIVALENCE**. The Riemann hypothesis itself is not the subject of this work.

## 4. Powers of primes

For a prime power (p^a) the arrow does not fall on a single row. Its solutions spread over a window. n₀ is the first row where the count catches up with the row number.

### 4.1 Proved by hand

| theorem | what it says | status |
|---|---|---|
| 12 | The window of 2^a starts at 4^(a+1) − 4. It contains a copy of the path of 2^(a−1) | BY HAND |
| 14 | The window of 3^a starts at 4·9^a − 3 | BY HAND |
| 15 | The end of the window for 2^a and 3^a: a chain of copies, ω ≈ 4^(a+2)/3 and ω ≈ 9^(a+1)/2, deviation proportional to a | BY HAND |
| 16 | For every odd base and every power, the path of the carries comes from a single recursion | BY HAND |
| 17 | For b ≥ 5 all solutions lie between b^(2a+1) and (b + 1)·b^(2a). There the path is a copy of the path of a lower power | BY HAND |
| 18 | For an odd power a solution always exists. For an even power it may not, and then the carries jump from a·n − 1 to a·n + a | BY HAND |
| 19 | When the power increases by one, the path grows b² times and everything shifts by two digits | BY HAND |
| 21 | The first two coefficients of n₀ are 1 and 2/3 in every base and every power: \|n₀ − b^(2a+1) − (2/3)b^(2a)\| < 3·b^(2a−1) | BY HAND |
| 22 | b ≡ 3 (mod 6): n₀ = b^(2a+1) + (2/3)·(b^(2a) + … + b) − 2, for every a. It is the first solution | BY HAND |

In Theorem 22 the base and the power vary together. At b = 3 it gives Theorem 14.

### 4.2 Proved with computer assistance

| theorem | what it says | status |
|---|---|---|
| 13 | The arrow of a prime square: α(p) = p⁵ + (2/3)p⁴ + c₃p³ + c₂p² + c₁p + c₀ (eight classes, p mod 6, 36, 60). First and only solution | BY HAND (form of the path) + CERTIFICATE (four rows) |
| 18 (iii) | For every base with b ≡ 911 (mod 2520) the fourth power skips, 911 is prime and 911⁴ has no equality row | CERTIFICATE |
| 20 | The arrow of the cube: a degree 7 formula with 42 classes | CERTIFICATE (48 certificates) |
| 23 | a = 1 … 5: n₀ is a class polynomial (number of classes 2, 9, 42, 188, 916). The cube formula is the first solution in all bases. The bases with no solution for the fourth power are exactly b ≡ 911 (mod 2520). The top coefficients of every class polynomial come from the previous power | CLASS COMPUTATION |

These theorems do not use primality: the same identity holds as the count of carries for every base in the class. The pattern is not a number or a constant. It is a formula.

Every prime has an arrow. Not every prime power has one.

## 5. General formula: all universes in terms of the unknowns

All results so far are special cases of a single formula. The unknowns: m (number of parts), b (base), a (threshold: the amount by which the carry must exceed per row. For a prime power, the power), n (row).

### 5.1 As a loop

```
E = 0
for k = 1, 2, 3, …:
    fold k into m parts: k = k₀ + k₁ + … + k_(m−1),  k_j = ⌊(k + j)/m⌋
    e = number of carries when the parts are added in base b
    E = E + e
    if E ≥ a·k: k is the position of the arrow (the first catch-up)
```

e is the count of b inside the central coefficient (the multinomial coefficient of k folded into m parts): e = Σ<sub>i≥1</sub> (⌊k/b^i⌋ − Σ<sub>j</sub> ⌊k<sub>j</sub>/b^i⌋). m = 2, a = 1 is Bow Draw (Theorem 1). m = 3 and m ≥ 4 are Theorems 8 and 9. a ≥ 2 are the prime powers (Theorems 12-23).

### 5.2 As a sum (integral)

Written level by level, E<sub>m</sub>(n) = Σ<sub>i</sub> Σ<sub>k≤n</sub> g<sub>i</sub>(k), g<sub>i</sub>(k) = ⌊s/b^i⌋ − max(0, s + m − m·b^i), s = k mod m·b^i. The average of each level over one full cycle is Theorem 7:

```
(1 / (m·b^i)) · Σ g_i  =  (m − 1)/2 · (1 − b^(−i))
```

So E<sub>m</sub>(n) ≈ n · (m − 1)/2 · (L − 1/(b − 1)), where L is the number of levels of n in base b with full cycles. The arrow falls when this average catches up with a: (m − 1)/2 · L ≈ a.

### 5.3 Threshold law

> **Threshold law.** Write 2a = (m − 1)·q + r (0 ≤ r < m − 1). The first catch-up row is
>
> n₀ ≈ (r + 1) · b^(q + 1).

All universes are connected to each other in this single line. In folding into two (m − 1 = 1), r = 0 and n₀ ≈ b^(2a+1) (Theorems 1, 17). In folding into three (m − 1 = 2), n₀ ≈ b^(a+1) (Theorem 8). For m ≥ 4 and a = 1, q = 0, r = 2 and n₀ ≈ 3b (Theorem 9: exactly 3p − 2). When the threshold increases by one, either the coefficient increases by one or the arrow shifts one digit forward.

Status: **BY HAND**, for every sufficiently large b (Theorem 24): (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ), B = b^(q+1). That is, n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b)). The core of the proof is the average in 5.2: the carries give q·(m − 1)/2 per row. The remaining r/2 up to the threshold is completed by level q + 1, and ∫₀^C ⌊t⌋ dt first catches up with (r/2)·C at C = r + 1. Proof: `KANIT_ESIK_YASASI_271126.md`. Count: in 79 cases the exponent is always q + 1. In large bases the deviation is proportional to 1/b. In small and deep universes (m = 5, a = 6, b = 11) the ratio goes up to 1.44. That lies outside the "sufficiently large b" region of the proof.

## 6. Numerical verification

The results were counted in three mutually independent ways:

| method | what it does | coverage |
|---|---|---|
| direct count on the graphics card | the carry of every row digit by digit. No recursion is used | 638 (base, power) pairs, ~1.4·10¹³ rows |
| exact computation for a single base | scan with block intervals | 3 ≤ b ≤ 30 001, a ≤ 9: 135 000 pairs, a = 3, 4 up to 200 001 |
| exact computation for a whole class | t symbolic, comparisons proved for every t ≥ t₀ | a = 1 … 5 complete (a = 5: 917 classes, least common multiple of the moduli 2 444 904 000), a = 6 in progress |

The three methods did not disagree anywhere. The only bases that do not fit the class formulas are the known small bases below the thresholds (5, 7, 17, 19, 41).

Additional counts:

| what | range | result |
|---|---|---|
| removing the copies | 168 strips up to 10⁶ | exactly 78 498 remain (π(10⁶)). The irregularity grows with the number of strips |
| bases with no solution for the sixth power | odd b ≤ 400 001 | 55 bases, all skips. All have b ≡ 2 (mod 3), b ≡ 3 (mod 4), b ≡ ±1 (mod 5) (COUNT) |
| two digit law | 5 ≤ b ≤ 30 001, a ≤ 9 | n₀(b^a) = b²·n₀(b^(a−1)) + Q, 2.2·b² < Q < 2.2·a·b² (COUNT) |

## 7. Conclusion

Primes are found one by one and directly. Every prime has an arrow and its position is a closed formula. The path to the arrow is the same rhythm for every odd prime. At the arrow the prime stops and the copy passes. The next prime forms when the counting meets itself. The disorder is not in the primes. It is in the stacking of the copy strips. God does not play dice.

The same method works for every number of folds and for all powers of primes. All universes are connected to each other by a single loop and a single threshold law. When the power increases by one, everything shifts by two digits. In bases that are multiples of 3 the whole formula is a single line.

In this language the Riemann hypothesis takes a simple form: the deviation exponent ½ becomes 1/6 (Theorem 10). This is a translation, not a proof. The equivalence does not depend on whether the hypothesis is true. Proving the Riemann hypothesis is not my aim. In this language it looks natural to me, as it seemed very likely to Riemann in 1859. In 2026 Levent Alpöge announced a proof of it in Lean, and I cite his work. One half is not a number. It is the duality that forms when as much increase as the increase itself has accumulated. I call the operation of folding the dual and arriving at the first increase count folding.

To be treated in separate universes:

1. Even copy bases (4, 6, 8, …): as nested universes, in their own universes.
2. 2^p − 1: in binary it is a single universe (the inverse of the sign bit). In Mersenne numbers, as the exponent is decreased by one and the number in the base is increased, approaching −1, the value is not broken.

Refinement work:

1. Inheritance (the passing of coefficients from one power to the next): the mechanism is proved. The overflow that enters between digits was resolved with the single recursion (Theorem 16) and the two digit identity (Theorem 19). It is proved class by class up to the fifth power. The last step, from the mechanism to the coefficient equality for every power, is still to be written.
2. Small bases in the threshold law and the next coefficient.
3. Line by line checking of the proofs with Lean. The first target is Theorem 1.

## References

1. J. Augustus, "Bow Draw", version 1.0 (2026), doi:10.5281/zenodo.24451375.
2. J. Augustus, "Primes: the place the copies leave", thesis (2026), doi:10.5281/zenodo.24597090.
3. E. Kummer, "Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen", J. reine angew. Math. 44 (1852), 93-146.
4. A.-M. Legendre, *Essai sur la théorie des nombres*, 2nd edition (1808).
5. J. Wilson and E. Waring (1770), J.-L. Lagrange (1771): Wilson's theorem, (p − 1)! ≡ −1 (mod p).
