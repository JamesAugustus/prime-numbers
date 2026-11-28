# The formula for the next prime after a number

James Augustus · ORCID 0009-0002-7286-7730 · November 2026

## 1. The formula

core{n, 0} is the product of the central coefficients from row 0 to row n (FactorX notation):

```
core{n, 0} = Π_{k = 0}^{n} C(k, ⌊k/2⌋)
```

```
next(x) = the smallest n > x such that  n  does not divide  core{n − 1, 0}.
```

How to read it: if a number is prime, it is not present at all in the core before it, and it enters at its own row with exactly 1. A copy (composite) is already present in the core before it. So the first number after x that enters the core as something "new" is the next prime after x. The only exception is 4.

The same formula written with carries: for n = q₁^e₁ · q₂^e₂ · …

```
n is prime  ⇔  for some q_i,  E(n − 1, q_i) < e_i      (n ≠ 4),
```

where E(n − 1, q) is the total of the carries spilled when folding in base q from 1 to n − 1.

For a prime (n = p, e = 1) this says E(p − 1, p) = 0: until you reach p, there is no carry in base p.

## 2. As a counter

```
S(k) = the number of distinct primes dividing core{k, 0}.
```

S goes up by exactly 1 at each prime and nowhere else. So S(k) = π(k), and

```
next(x) = the smallest n > x such that S(n) = S(x) + 1.
```

When the count meets itself, a new one is born.

## 3. With dials, without division

Let p be prime. Every prime q ≤ p has a dial that moves one step at a time (returning to the start at q).

For p < n < p²:

```
n is prime  ⇔  at n, no dial is at zero (in nothingness).
```

The next prime is the first place, counting forward from p, where no dial is at zero.

## 4. Examples

after 97:   98, 99 and 100 are already in core{97, 0} (98 first appears at row 8, 99 at row 11, 100 at row 6).

```
101 is not. It enters at row 101 with exactly 1.        next(97) = 101
after 1000:                                                         next(1000) = 1009
after 7919:                                                         next(7919) = 7927
dials, after 97:                                                    101, 103, 107
```

## 5. In every universe

If the number is folded into m parts instead of two, the formula is the same: a prime enters at its own row with exactly 1, a copy appears before it. When folding into three or more parts there is no exception, 4 follows the rule as well.

## 6. Status of the proof

| | |
|---|---|
| Prime part (a prime is absent from the core before it and enters with exactly 1) | proved by hand (Theorems 5, 25) |
| Copy part (a copy appears before its own row), folding in two | proved by hand (below, 7) |
| Counter S(k) = π(k) | proved by hand (Theorem 5) |
| Dials | proved by hand (Theorem 6) |
| Copy part, m ≥ 3 folds | the same method seems to work, counted: 3, 4, 5, 7 folds up to 3000, no counterexample |

## 7. Proof of the copy part (folding in two)

By Kummer, the number of q in C(k, ⌊k/2⌋) is the number of carries when adding ⌊k/2⌋ + ⌈k/2⌉ in base q.

Let n be a copy, n ≠ 4, and q^e ‖ n. To show: in rows 1 ≤ k ≤ n − 1 the carries of q add up to at least e.

Since n is a copy and q divides n, n ≥ 2q.

| | |
|---|---|
| q odd: | row k = q gives 1 carry. For i = 0, …, e − 2, in row k = (q + 1)·q^i the i-th digit of the half is |

(q + 1)/2. Doubled it exceeds q, at least 1 carry. These rows are even, q is odd. All are different.

```
The largest is (q + 1)·q^(e−2) < q^e ≤ n. In total at least 1 + (e − 1) = e.
```

| | |
|---|---|
| q = 2: | for e = 1, row 2 gives 1 carry. For e ≥ 2, 4 divides n and since n ≠ 4, n ≥ 8. |

Rows 2, 4, …, 2^(e−1) give one carry each (e − 1 carries). In row 6 the half is 3 = 11₂, 2 carries, 6 ≤ n − 1. In total at least e + 1.

| | |
|---|---|
| For n = 4 only row 2 gives a carry: there is 1 carry and 2 are needed. This is why 4 is the only exception. | ∎ |

## 8. Classical counterparts

Since C(k, ⌊k/2⌋) = k! / (⌊k/2⌋! · ⌈k/2⌉!):

The prime part is the counterpart, in this product, of p not dividing (p − 1)!.

The copy part is the counterpart, in this product, of the classical result "if n is a copy and n ≠ 4, then n divides (n − 1)!".

The dials are the sieve of Eratosthenes itself.

S(k) = π(k) follows at once from the definition.

Wilson's theorem (Waring 1770, proved by Lagrange 1771): p is prime ⇔ (p − 1)! ≡ −1 (mod p). The result "if n is a copy and n ≠ 4 then n | (n − 1)!" on which the copy part rests is the known lemma of this theorem, the road that separates primes from copies through (n − 1)! is Wilson's. Our formula makes the same separation through core{n − 1, 0} instead of (n − 1)!, with carries.

The cost of the formula is the same as trial division. No speed advantage is claimed. What the formula says is not about speed but about where and how a prime is born: at its own row, with exactly 1.

To name the next prime, you have to know the one before it. To say 16 + 5 = 21, I first have to know 16 in order to know what is 5 more. This is why the counter is the natural form of the formula: when the count meets itself, a new one is born.

The reason 5 plus 3 is 8 is that we accept that 0 plus 1 is 1. Every count starts from an acceptance, and every step rests on the one before it. Reading the next prime from the one before it is as natural as the number itself.

## 9. In one line

```
χ(n) = 1  if n does not divide core{n − 1, 0},  otherwise 0              (n ≥ 5)
```

```
next(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))          (x ≥ 4)
```

The product is 1 up to the first prime after x and 0 after it. The sum is the number of copies in between.

The upper limit is 2x − 1, because there is always a prime between x and 2x (Bertrand). Counted: 4 ≤ x ≤ 5000, all correct.

Bertrand's postulate: stated by J. Bertrand (1845), proved by P. L. Chebyshev (1852).

The classical formula that finds primes by counting is C. P. Willans's (1964): it builds a primality sign from Wilson's theorem and counts up to the nth prime. Our formula takes the sign from the core, through carries, and goes from one prime to the next. Another known formula that gives the next prime from the previous ones is J. M. Gandhi's (1971). C. P. Willans, The Mathematical Gazette 48 (1964), 413-415.

J. M. Gandhi, Proc. Washington State Univ. Conference on Number Theory (1971), 96-106.

In the program: FACTORX_MINI_EN.html, "4. Counter: +1 at each prime" (next prime after) and "1. FactorX" (dials).

