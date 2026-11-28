# The single formula

James Augustus · ORCID 0009-0002-7286-7730 · November 2026

```
Unknowns
  m  number of folds (into how many parts the number is folded)
  b  base
  a  threshold (how many carries per row must be reached; for a prime power, the power)
  n  row

Folding
  Folding is the operation of folding the dual back onto the first increment.
  A half is the duality that forms when increment accumulates on increment; it is a fold.
  The m-fold of k: k = k₀ + k₁ + … + k_(m−1),  k_j = ⌊(k + j)/m⌋.

THE SINGLE FORMULA

  E(n) = Σ_{k=1..n} Σ_{i≥1} ( ⌊k/b^i⌋ − Σ_{j=0..m−1} ⌊k_j/b^i⌋ )          carries spilled while the folds join

  n₀(m, b, a) = the smallest n such that E(n) ≥ a·n                         arrow: the row where the carries reach the threshold

  2a = (m − 1)·q + r  ⇒  n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b))                 threshold law (Theorem 24)

As a loop
  E = 0
  for k = 1, 2, 3, …:
      fold k into m parts, add the parts in base b, count the spilled carries: e
      E = E + e
      if E ≥ a·k: stop; k is the place of the arrow

As a sum (integral)
  E(n) ≈ n·(m − 1)/2·Σ_{i≤q} (1 − b^(−i))  +  b^(q+1)·∫₀^(n/b^(q+1)) ⌊t⌋ dt
  The lower q levels give (m − 1)/2 per row; level q + 1 makes up the remaining r/2.
  ∫₀^C ⌊t⌋ dt first reaches (r/2)·C at C = r + 1: the arrow is at (r + 1)·b^(q+1).

Special cases of this one formula
  m = 2, a = 1, b a prime p    n₀ = p³ + (4p² + (3 + ε)p + 3ε − 17)/6,  ε = p mod 3      Bow Draw (Theorem 1)
  m = 2, a = 1, every b        b is prime ⇔ at the arrow the carries equal the rows exactly  primality (Theorem 3)
  m = 2, a ≥ 1                 n₀ ≈ b^(2a+1)                                                prime powers (Theorems 12-23)
  m = 3                        n₀ ≈ b^(a+1)                                                 folding in three (Theorem 8)
  m ≥ 4, a = 1                 n₀ = 3b − 2                                                  four or more folds (Theorem 9)
  b ≡ 3 (mod 6), m = 2         n₀ = b^(2a+1) + (2/3)(b^(2a) + … + b) − 2  (exact)            Theorem 22

DUAL: EXACTLY 1 AT EACH PRIME
  The same E(n), with a constant threshold: first(b) = the smallest n such that the number of b in the product ≥ 1.
  b is prime ⇔ first(b) = b; exactly 1 appears there. A copy always appears before its own row: first(b) < b.
  This holds in every fold universe (every m ≥ 2); when folding in two the only exception is 4.
  Counter S(k) = how many b ≤ k have first(b) = b: it goes up by exactly 1 at each touch of the diagonal; the next touch is the next prime.
  The arrow (E = a·n, proportional threshold) is the end of a prime, at b^(q+1); the first appearance (E = 1, constant threshold) is its beginning, exactly at b.
  The beginning and the end of a prime are two thresholds of the same formula: touching itself and catching up with itself.

THE NEXT PRIME, IN ONE LINE
  χ(n) = 1  if n does not divide core{n − 1, 0},  otherwise 0              (n ≥ 5)
  next(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))          (x ≥ 4)
  The product is 1 up to the first prime after x, then 0; the sum is the number of copies in between. The prime counter is a gear that turns forever.
  The upper limit comes from Bertrand's postulate (Bertrand 1845, proved by Chebyshev 1852); the correctness of χ is related to the lemma of Wilson's theorem.

The prime itself
  When the count meets itself, a new one is born: k is prime ⇔ at step k a prime appears that never appeared before.
  The next prime is found exactly, without division, with dials (Theorems 5, 6).
  A prime is not a thing; it is the place the copies leave. God does not play dice.
```
