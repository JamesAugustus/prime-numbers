# Primes: the place the copies leave

Finding primes directly with Bow Draw and FactorX

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730)

November 2026 · Preprint, version 1.1 · [doi:10.5281/zenodo.24637346](https://doi.org/10.5281/zenodo.24637346)

Independent work. Not yet read by an independent reviewer.

Version 1.1 (29 November 2026): Theorem 23 and the inheritance now hold for every power a ≤ 6 (5 218 classes in the sixth power, none unproved). The classes without a solution in the sixth power are listed completely (30 classes). Version 1.0: 27 November 2026.

| label | meaning |
|---|---|
| **PROOF** | it has a proof. By hand. If a step is a finite computer calculation, it is written "computer-assisted" |
| **CLASSICAL** | a known result. Here I wrote it in my own language, with its proof |
| **COUNT** | counted by computer only in the stated range. Not a proof |
| **OPEN** | it has no proof or no answer |

## Abstract

This thesis looks at prime numbers with a single operation: folding a number and counting the carries that overflow as the folds join. Every prime has an arrow: the one place where the carries catch up with the number of rows. The place of the arrow is given by a closed formula, and the path to the arrow is the same rhythm for every odd prime. If a number is prime, the carries stop exactly at the arrow. If it is a copy (composite), they go past the arrow. The arrow of a squarefree copy is the arrow of its largest prime factor. The solutions of every copy are read from the windows of its prime power factors. For the powers of 2 and 3 the start of the window, and for the squares of primes the place of the arrow, are given by closed formulas. The end of the window is also found by a chain. For every power of every odd base, the path of the carries is given by a single recursion. When the power goes up by one, everything shifts by two digits. Every prime has an arrow, but not every prime power does: 911⁴ has no solution. For bases that are multiples of 3 there is a single closed formula in which the base and the power vary together. The next prime forms by itself when the counting comes back onto itself, and it is found exactly with dials, without division. I also prove where the arrow falls when the number is folded not in two but in three or more folds. The universes in which the arrow falls deep are only folding in two and in three. A prime is born exactly at its own row, with exactly 1, a copy appears before it, and with this counter the next prime is written in a one-line formula. All of these results are proved: some by hand, some with computer assistance.

The thesis does not prove the Riemann hypothesis and does not aim to. It translates what the Riemann hypothesis says into the language of arrows: in folding in two the exponent becomes 1/6, in folding in three it becomes 1/4. This translation is a proved equivalence.

## 1. Introduction

### 1.1 Outlook

Primes never looked random to me. Since I got stuck on Pascal's triangle in sixth grade, I have seen the relations between numbers as rhythms. Where I look, the primes are not the strange ones. The strange ones are the other odd and even numbers. Primes are always there. What looks irregular is their copies piling on top of each other.

The reason I built this order of numbers is a simple discomfort: things that look the same can be different, and things that look different can be the same. A kilo of cotton and a kilo of iron are equal on the scale, but they are not the same load. You put a kilo of iron in your pocket and go on your way. A kilo of cotton is big, delicate and hard to carry. Ten kilos of cotton, if it is not compressed, becomes a needless load you have to hold with both hands. It is the same with numbers. 2 and 3 look different, but each is the same thing in its own universe: the first pair. 9 and 13 are both pairs, but one is a copy and the other is not. Beings that look different show the same behaviour when they meet in the same place. The theorems in this thesis write down that behaviour.

My method is not to line numbers up as "after 50 comes 51". I look at each number in its own universe and do a single operation: folding. The overflows of the folded number work like a logic gate. These overflows separate the prime from the copy. This order also gives the next prime: when the counting comes back onto itself, a new one is born. The number that has to be added is known. Only the calculation is long and detailed.

Three people influenced this way of seeing the most. Cristiane de Morais Smith asked, in her talk at the Betweter Festival, whether we can explain consciousness with quantum theory. Her work on electrons living in a fractional dimension looks with the same eye (de Morais Smith 2021, Kempkes et al. 2019, Xu et al. 2021). Robbert Dijkgraaf described, in his talk "The Art of Physics", how physics is done like an art (Dijkgraaf 2018, Flexner and Dijkgraaf 2017). And C. P. Willans built, in 1964, a counter that counts the primes, and wrote the nth prime as a single formula (Willans 1964). My formula for the next prime belongs to the same family: it counts, and when the counting meets itself, the new one is born.

### 1.2 Results

1. **Arrow.** Every prime has a single arrow and its place is given by a formula (Theorem 1).
2. **Rhythm.** The path to the arrow is the repetition of the same beat in every odd base (Theorem 2).
3. **Primality.** In a prime the carries stop exactly at the arrow. In a copy they go past it (Theorem 3).
4. **The arrow of a copy.** The arrow of a squarefree copy is the arrow of its largest prime factor (Theorem 4). The solutions of every copy are read from the windows of its prime power factors (Theorem 11). For the powers of 2 the window starts at 4^(a+1) − 4 (Theorem 12), for the powers of 3 at 4·9^a − 3 (Theorem 14). The arrow of the square of a prime is a fifth degree polynomial in p, and it is the first and only solution (Theorem 13). For the powers of 2 and 3 the end of the window is given by the chain of copies inside it (Theorem 15). For every odd base and every power the path comes from a single recursion (Theorem 16). All the solutions lie in a single block, and the path there is a copy of the path of a lower power (Theorem 17). For an odd power a solution always exists, for an even power it may not (Theorem 18). When the power goes up by one, everything shifts by two digits (Theorem 19). The arrow of the cube is given by a formula with 42 classes (Theorem 20). The first two coefficients are the same for every power (Theorem 21). For bases that are multiples of 3 the whole formula is a single line (Theorem 22). Up to the fifth power, all classes are proved by running the scan over the whole of the class (Theorem 23).
5. **The next prime.** When the counting comes back onto itself, a new prime is born. The dials give it without division (Theorems 5 and 6).
6. **Other universes.** When the number of folds goes up by one, the average carry goes up by a half (Theorem 7). In folding in three the arrow falls around p² (Theorem 8), in folding in four or more folds it falls to 3p − 2 (Theorem 9).
7. **Riemann's arrow language.** What the Riemann hypothesis says is written with the places where the arrows fall (Theorem 10).
8. Window laws, the carry-free last row in the 2^p − 1 universe, the theorems of the FactorX core, and the others (Section 11, Appendix C).

### 1.3 The Riemann hypothesis and this thesis

The Riemann hypothesis says how irregular all the primes together can be. In 2026 Levent Alpöge announced a proof of it in the Lean language (Alpöge 2026). That Levent Alpöge is an excellent mathematician cannot be disputed. I am only a wanderer, curious about the fantastic world and about science, who studied physics and wants to learn by living, with empathy and with dissent. What I wanted to put on paper did not take 250 000 pages or 17 million lines of code, because I already knew the answer. That is why my work could fit into twenty-some pages with striking sentences (the main text, without the appendices). That is also why the Riemann hypothesis never felt like a mystery to me. Mersenne primes and Pascal's triangle were a completely different matter. In every one of my works, Pascal, Lucas and Lehmer had already built the computer I wanted to build, without even using a circuit. I am good at copying from life. You will understand this when you read what I wrote.

Proving the Riemann hypothesis is not the aim of this thesis. I look at the same numbers from another place: without the zeta function, with carries and arrows, at what the primes form according to. There are places where this view touches what Riemann said. I give them in Section 10 as a proved equivalence.

## 2. Language

| word | meaning | known equivalent |
|---|---|---|
| nothingness | 0. Not a value, a starting point | zero |
| being | the unit standing alone | 1 |
| threshold | the number that has to fill in a universe to pass from nothingness to being | base. But not a fixed 10, every universe has its own base |
| pair | the same being coming a second time: `11` | 11 in base b |
| universe | the place where a number is a pair, 13 is the pair of the universe whose threshold is 12 | base n − 1 |
| copy | a multiple of an old pair: 26 is `22` in the universe of 13 | composite number |
| folding | bringing the number onto itself in equal folds. When the folds join, it is the same number again | k = ⌊k/2⌋ + ⌈k/2⌉ |
| carry (overflow) | the unit that passes from one digit to the digit above as the folds join | carry |
| row | the k-th row of Pascal's triangle. Its central coefficient is c(k) | C(k, ⌊k/2⌋) |
| arrow | the place where the carries catch up with the number of rows, n(b) | Bow Draw point |
| dial | the counter of a prime. When it reaches its threshold it returns to nothingness | k mod q |

**Threshold.** Every universe has a threshold. In the universe of 13 the threshold is 12: when the counting reaches 12, a being is born. When one more being comes to it, it becomes a pair, `11`, that is 13. The 1 on the left and the 1 on the right are not the same 1: the one on the left is a filled threshold. This universe grows by 12s. Its copies `22`, `33`, … line up threshold by threshold. That is why I describe a universe not by "one more" but by its threshold.

**Prime.** Every number is the pair of its own universe. So being a pair does not by itself single out the prime.

> A prime is a pair that is not a copy in any universe built before it.

13 is not a copy in any old universe: it is prime. 9 is the pair of the universe whose threshold is 8, but in the universe of 3 it is `33`: it is a copy. This is the known definition of primality in this language (**CLASSICAL**).

**What "directly" means in this thesis.** In this thesis "directly" does not mean "fast". It means "by rule, without chance". We say 16 + 1 = 17 not because we search for 17, but because in a world that grows by one, the rule of overflow is fixed: once 16 is known, 17 follows with certainty. Primes are found in the same sense. Once the previous prime is known, the next one follows from the counter with certainty, by a fixed rule, with no guessing and no chance at any step. The computation is as long as trial division, and no speed advantage is claimed. What is claimed is that every step is determined exactly by the one before it.

## 3. Folding and counting carries

The whole thesis rests on a single operation.

1. k is folded at its middle. Its two ends come on top of each other. When 6 is folded, 3 and 3 come on top of each other. When 7 is folded, 3 and 4 do.
2. The two folds on top of each other are written in base b (in the counting whose threshold is b) and joined. The result is again k itself: nothing is lost by folding.
3. The number of carries produced while joining is counted.

Folding is not dividing in two. The number is not split into two separate pieces. It folds onto itself and is still a single number.

Example, in base 2, k = 6: the folds are 3 and 3, that is `11` and `11`. Joined they give `110`: the ones digit overflows, the twos digit overflows again with the incoming carry. 2 carries.

If p is prime this number has a meaning: the number of carries is how many times p is contained in the central coefficient of the k-th row (Kummer 1852, **CLASSICAL**). Since ⌊k/2⌋ + ⌈k/2⌉ = k, the central coefficient is C(⌊k/2⌋ + ⌈k/2⌉, ⌊k/2⌋). Kummer's theorem is usually stated for C(a + b, a), here with a = ⌊k/2⌋ and b = ⌈k/2⌉. For k = 6 the central coefficient is 20 = 2·2·5. It contains two 2s.

The rows are visited in order and the carries are accumulated. E(n, b) is the total of the carries produced in base b over all rows from 1 to n. d(n) = E(n, b) − n is the difference between the carries and the number of rows. For 2, the first twelve rows:

| row k | central coefficient c(k) | carry in this row | total carry | number of rows |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1 |
| 2 | 2 | 1 | 1 | 2 |
| 3 | 3 | 0 | 1 | 3 |
| 4 | 6 | 1 | 2 | 4 |
| 5 | 10 | 1 | 3 | 5 |
| 6 | 20 | 2 | 5 | 6 |
| 7 | 35 | 0 | 5 | 7 |
| 8 | 70 | 1 | 6 | 8 |
| 9 | 126 | 1 | 7 | 9 |
| 10 | 252 | 2 | 9 | 10 |
| 11 | 462 | 1 | 10 | 11 |
| 12 | 924 | 2 | **12** | **12** |

Up to the eleventh row the total carry is always behind the number of rows. At the twelfth row it catches up: the arrow of 2 falls at 12.

## 4. Arrow

> **Theorem 1 (Bow Draw).** Let p be prime. The total of the carries equals the number of rows in exactly one place: E(n, p) = n only at n = n(p). Before it the total carry is always smaller, after it always larger. n(2) = 12, n(3) = 33, and for p ≥ 5
>
> n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17) / 6,  ε = the remainder of p on division by 3.

| p | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| n(p) | 12 | 33 | 144 | 378 | 1419 | 2316 | 5118 | 7110 | 12537 | 24972 | 30450 |

Status: **PROOF**, by hand, for all primes. The proof is for every odd base (prime or copy) and for base 2. Every prime is either odd or 2. Published: Bow Draw, version 1.0, doi:10.5281/zenodo.24451375 (Sections 5.4 and 5.5). The full proof is in Appendix D.

The place of the arrow for every base:

```
b even:             n(b) = b³ + b² + b − 2
b ≡ 1 (mod 6):      n(b) = b³ + (2b² + 2b − 7) / 3
b ≡ 3 (mod 6):      n(b) = b³ + (2b² + 2b − 6) / 3
b ≡ 5 (mod 6):      n(b) = b³ + (4b² + 5b − 11) / 6
```

The other properties of the arrow (all **PROOF**):

- b³ < n(b) < (b + 1)³. The arrow falls a little beyond the cube of the base. The arrows line up in the order of the bases, and the integer part of the cube root of the arrow's place is the base itself.
- In an odd base the carries fall at most (b − 1)(b + 2) behind the number of rows. This lowest point is at n = b³ − 1.
- The total of the carries is computed with a closed sum, without visiting the rows one by one.

The even bases other than 2 (4, 6, 8, …) are not prime. They are copies. For them it is proved that the carries catch up with the rows at the place in the formula (computer-assisted: 54 polynomial certificates). That they do not catch up anywhere else has been counted for b < 2000. This note is not about primes: for primes Theorem 1 is complete.

## 5. Rhythm

The arrow is the place where d reaches zero. The path there is not random.

> **Theorem 2 (rhythm).** Let b ≥ 3 be odd. For 0 ≤ n ≤ b³ − 1 − 2b², d(n + 2b²) = d(n) − (b + 1).

Every full beat (2b² rows) is the same as the one before, only b + 1 lower. That is why in odd primes the path of d is always the same:

- it goes down for b² rows: on average half a carry per row is produced (only the low digit overflows).
- it goes up for b² rows: one and a half carries per row (the second digit also overflows).
- it repeats this for b half beats. At the places where the climbs end, d = −(b + 1)·j.
- the last beat is a descent and ends at n = b³ − 1: the lowest point, −(b − 1)(b + 2).
- then it climbs with two and a half carries per row and, about (2/3)·b² rows later, exactly at the arrow, catches up with the row.

Under this path there is a single rule: in an odd base, with r = (b − 1)/2, a digit puts out the incoming carry if it is smaller than r, passes it on if it is r, and produces a carry if it is larger than r. These three jobs are three settings of a logic gate.

![Figure 1. Left: 7 and 13, each in its own range (n/p³): the same band, a different number of beats. Right: 13, 19, 31 and 41 on the beat scale (n/p²): the curves lie on top of each other.](figures/sekil_ritim_en.png)

On the same axis the curves of the primes do not resemble each other: that of 7 ends at 378, that of 13 at 2316, and their numbers of beats are different. Drawn each with its own beat measure (b² rows), they give the same curve: d(n)/b², on the n/b² axis, is within at most 3/(2b) of the same triangle wave in every odd base (Appendix A).

| neighbouring primes | largest difference of the curves in their own range (n/p³) | on the beat scale (n/p², first six half beats) |
|---|---|---|
| 13, 17 | 0.47 | 0.09 |
| 19, 23 | 0.48 | 0.05 |
| 29, 31 | 0.49 | 0.02 |
| 37, 41 | 0.49 | 0.02 |

Primes look different and behave the same.

Status: **PROOF**. Theorem 2 follows from Step 0 and Step 1 of the published Bow Draw proof. The full proof is in Appendix A. The theorem is for every odd base. Odd copies beat the same rhythm too. The prime and the copy are separated not in the rhythm but at the arrow (Section 6). 2 is the only even prime and has the shape of the even bases: its lowest point comes earlier.

## 6. Prime or copy

At the place where the arrow falls, two numbers are looked at: the number of rows n(b), and how many times b really occurs in the product of the central coefficients, V_b(n(b)).

> **Theorem 3 (primality).** For b ≥ 2: b is prime ⇔ V_b(n(b)) = n(b). If b is a copy, V_b(n(b)) > n(b).

If the pair is prime, the overflows stop exactly where the arrow falls. If it is a copy, they go past the arrow.

| b | arrow n(b) | number of b in the product | difference | |
|---|---|---|---|---|
| 2 | 12 | 12 | 0 | prime |
| 3 | 33 | 33 | 0 | prime |
| 4 | 82 | 84 | 2 | copy (2·2) |
| 5 | 144 | 144 | 0 | prime |
| 6 | 256 | 424 | 168 | copy (2·3) |
| 7 | 378 | 378 | 0 | prime |
| 8 | 582 | 668 | 86 | copy (2·2·2) |
| 9 | 787 | 859 | 72 | copy (3·3) |
| 10 | 1 108 | 1 952 | 844 | copy (2·5) |
| 11 | 1 419 | 1 419 | 0 | prime |
| 12 | 1 882 | 4 074 | 2 192 | copy (2·2·3) |
| 13 | 2 316 | 2 316 | 0 | prime |

The narrowest place is 4. The arrow of 4 falls at 82. Up to that row the carries of 2 number 169. Since 4 = 2·2, the number of 4s in the product is 84, and it passes 82.

![Figure 2. At the place where the arrow falls, the ratio of the number of b in the product to the number of rows, 2 ≤ b ≤ 100. The primes are exactly on the line 1. The copies are all above the line.](figures/sekil_asal_kopya_en.png)

The figure shows the outlook from the introduction. At the arrow all the primes stop at the same place: for all 25 primes from 2 to 100 the ratio is exactly 1. It is the copies that are scattered: the ratios of the 74 copies are spread irregularly between 1.02 (b = 4) and 3.23 (b = 60).

Status: **PROOF**, a finite part by computer. The proof rests on the counting of carries (Kummer), on Theorem 1, and on this lemma: if p is prime, a ≥ 2 and N ≥ n(p^a), then E(N, p) ≥ a·(N + 1). In the proof of the lemma the carry share in a block is computed exactly (for odd p, ½·(1 − 1/p^(j+1))). For p ≥ 11, and for large powers of small primes, this is enough. For Theorem 3 only eleven bases remain: 4, 8, 9, 16, 18, 25, 27, 32, 49, 64 and 81. In each of them a single number is computed and the inequality holds (for b = 4, 169 against 166). The full proof and the table of the eleven numbers are in Appendix E.

The theorem defines primality. It is not a fast test (like Wilson's theorem).

## 7. Copies

Copies are regular stripes. The copies of 2 come every 2 numbers, those of 3 every 3 numbers, those of 5 every 5 numbers. Each stripe on its own is a flawless pattern. When all the stripes are laid over the numbers and the places they cover are taken out, the places that remain are the primes.

![Figure 3. The copies of 2, 3, 5 and 7, and what remains, up to 120. Everything that remains is prime.](figures/yokluk_seritler_en.png)

| | numbers (from 2 to 30) |
|---|---|
| copies of 2 | 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30 |
| copies of 3 (newly covered) | 9, 15, 21, 27 |
| copies of 5 (newly covered) | 25 |
| remaining | 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 |

This idea itself is the sieve of Eratosthenes (**CLASSICAL**). What I add is recognising the copy with carries, without division (Theorem 3), and saying where the arrow of the copy falls:

> **Theorem 4 (the arrow of a copy).** Let m be a squarefree copy (its prime factors occur once each) and q its largest prime factor. The number of m in the product of the central coefficients equals the number of rows only at n = n(q). Before it it is smaller, after it larger.

6 → 33 (the arrow of 3), 15 → 144 (the arrow of 5), 77 → 1419 (the arrow of 11). A squarefree copy has no new arrow of its own. It falls at the place of an old arrow. A consequence: the integer part of the cube root of that place is the largest prime factor of the copy. The factors do not need to be known in advance.

Status: **PROOF** (Bow Draw paper, Section 5.7. Appendix D).

**Copies that are not squarefree.** In a prime power (4, 8, 9, 25, …) the arrow does not fall on a single row. Its solutions spread over a window. For q^a, let K(n) be the number of q^a in the product of the central coefficients (the integer part of the carries of q divided by a). The start of the window, α, is the first row with K(n) ≥ n. Its end, ω, is the last row with K(n) ≤ n. In a prime the window is a single row: the arrow itself. The window of a power may contain no solution at all (Theorem 18).

> **Theorem 11 (the arrow of a copy, general).** Let m be a copy and let its prime power factors be q₁^a₁, …, q_k^a_k.
>
> (i) At row n the number of m in the product equals n ⇔ for one of the factors K_i(n) = n and for all the other factors K_j(n) ≥ n.
>
> (ii) If the window of one factor starts after the windows of all the others, the solutions of m are exactly the solutions of that factor.

*Proof.* The number of m in the product is the smallest of the numbers of the factors: K_m(n) = the smallest K_i(n). (i) The smallest being n means that one of them is n and none is smaller than n. (ii) The windows are finite: for a prime by Theorem 1, and for a ≥ 2 by the lemma of Theorem 3, K_j(n) is always larger than n after n(q_j^a_j). Let the window of factor i start after the others: α<sub>i</sub> > ω<sub>j</sub>. If n is a solution of i, then since n ≥ α<sub>i</sub> > ω<sub>j</sub>, K_j(n) > n in the other factors. By (i), n is a solution of m. Conversely, if n is a solution of m, then K_i(n) ≥ n, that is n ≥ α<sub>i</sub> > ω<sub>j</sub>. Since K_j(n) > n in the other factors, the equality is at i. ∎

In a squarefree copy the windows are single rows and they are ordered. (ii) gives Theorem 4. For the general copy, the observation I published was "the solutions are the solutions of the factor that falls farthest", and up to 1000 it had three exceptions. Theorem 11 explains the exceptions: the rule is true when the windows are disjoint. The exceptions are the numbers whose windows overlap.

| prime power | window [α, ω] | number of solutions |
|---|---|---|
| 4 | [60, 75] | 12 |
| 8 | [252, 329] | 11 |
| 9 | [321, 356] | 7 |
| 16 | [1020, 1339] | 7 |
| 25 | [3668, 3669] | 2 |
| 27 | [2913, 3272] | 21 |
| 32 | [4092, 5435] | 15 |
| 49 | [18710, 18710] | 1 |

**COUNT.** Up to 1000 there are 367 copies that are not squarefree and have at least two prime factors. In 364 of them the windows are disjoint. The three numbers whose windows overlap are exactly the three published exceptions: 72 = 8·9 (windows [252, 329] and [321, 356]), 360 = 8·9·5 and 544 = 32·17 (the arrow of 17 is 5118, inside the window of 32). Their solutions follow from (i): for 72 and 360, 321, 323, 324, 325, 326, 327, 328, 340, 356. For 544, thirteen rows from 5118 to 5435.

The place of the windows is given by closed formulas in two families.

> **Theorem 12 (the window of the powers of 2).** Let a ≥ 2. For 1 ≤ n < 4^(a+1) − 4 the number of 2^a in the product is smaller than n. At n = 4^(a+1) − 4 it is exactly n. Inside the window there is a copy of the path of 2^(a−1), shifted by 4^(a+1) rows and raised by 2.

At a = 1 the same formula gives 12, the arrow of 2: arrows and windows are a single family. Status: **PROOF**, by hand (Appendix F).

> **Theorem 13 (the arrow of the square of a prime).** Let p ≥ 5 be prime. The row α(p) = p⁵ + (2/3)·p⁴ + c₃·p³ + c₂·p² + c₁·p + c₀ is the first row at which the number of p² in the product catches up with the number of rows, and there it is exactly equal. There is no other solution, except that when p ≡ 5 (mod 36), α(p) + 1 is also a solution. The coefficients depend on the remainder of p modulo 6, 36 and 60 (the table in Appendix F). For p ≡ 1 (mod 6), α(p) = p⁵ + (4p⁴ + 4p³ + 8p² + 9p − 13)/6.

α(5) = 3668, α(7) = 18 710, α(11) = 172 015, α(13) = 392 041. Status: **PROOF**. The shape of the path is proved by hand: before p⁵ the carries are always short, then they grow without ever decreasing and never fall back again (Lemma 13.1). The value of the four rows around the arrow is proved by polynomial certificates (computer-assisted, 13 or 17 certificates in each class). Count: the formula is exact for all 249 primes up to 1600.

> **Theorem 14 (the window of the powers of 3).** Let a ≥ 1. For 1 ≤ n < 4·9^a − 3 the number of 3^a in the product is smaller than n. At n = 4·9^a − 3 it is exactly n.

At a = 1 the formula gives 33, the arrow of 3. Status: **PROOF**, by hand (Appendix F).

> **Theorem 15 (the end of the window).** For the powers of 2 and 3, inside the window there is a copy of the path of the previous power, shifted and raised by 2. The length of the shift is 4^(a+1) for 2^a and 4·9^a for 3^a. The end of the window ω is found by the chain of these copies, and for 2^a, |ω − 4^(a+2)/3| < (64/3)·(a + 2), for 3^a, |ω − 9^(a+1)/2| < (27/2)·(2a + 5). The ratio of the length of the window to its start goes to 1/3 for the powers of 2 and to 1/8 for the powers of 3.

The last term of the chain is a small count. I do not give a closed form for it. The end of the window of 2^60 is a 37-digit number and it is found by counting 511 rows at the level b = 3. Status: **PROOF**, by hand (Appendix F).

**General power.** Cubes and higher powers are not treated one by one. The base, the power, the digit and the place of the digit are kept variable at the same time. Let b be an odd base, r = (b − 1)/2, c<sub>J</sub> = (b^J − 1)/2. Let κ(h) be the number of carries in the folding of h and V(m) = κ(0) + … + κ(m). The total of the carries in a block of b^J is A<sub>J</sub> = J·b^J/2 − (b^J − 1)/(2(b − 1)).

> **Theorem 16 (single recursion).** Let d be a digit and 0 ≤ y < b^J. Then V(d·b^J + y) = d·A<sub>J</sub> + [d > r]·(c<sub>J</sub> + (d − r − 1)·b^J) + V(y) + extra. The extra is 0 if d < r, max(0, y − c<sub>J</sub>) if d = r, and y + 1 if d > r.

The power enters this recursion only as a subtraction: for b^a the number looked at is 2·V(m) − 2a·m. Once the carry of a digit is settled, the remaining path is the path of a lower power. The path of b^a is woven from shifted copies of the paths of b^a and b^(a−1). Status: **PROOF**, by hand (Appendix G).

> **Theorem 17 (the place of the window).** Let b ≥ 5 be odd and a ≥ 1. For 1 ≤ n ≤ b^(2a+1) − 1 the number of b^a in the product is smaller than n. For n ≥ (b + 1)·b^(2a) it is larger than n. In between, for b^(2a) + 1 ≤ n′ ≤ 2·b^(2a) − 2, Δ<sub>a</sub>((b − 1)·b^(2a) + n′) = Δ<sub>a−1</sub>(n′) − (3/2)·(b^(2a) − 1).

That is, all the solutions of b^a are in a single block, and the window is the place where the path of b^(a−1) passes the height (3/2)(b^(2a) − 1). Status: **PROOF**, by hand (Appendix G).

> **Theorem 18 (existence).** If a is odd, b^a has at least one solution: the row at which the number first catches up with the number of rows is a solution. If a is even there may be no solution. Then the carries jump from a·n − 1 to a·n + a. In every base with b ≡ 911 (mod 2520) the fourth power jumps like this. 911 is prime and 911⁴ has no solution at all.

Every prime has an arrow, but not every prime power does. Status: the first two sentences **PROOF**, by hand. The jump in the class **PROOF**, computer-assisted (polynomial certificate). That 911⁴ has no other solution is an exact calculation. The bases whose fourth power has no solution are exactly this class (Theorem 23). The primes in it up to 30 001 are 911, 26 111 and 28 631. For the sixth power the first is 1031.

> **Theorem 19 (two digits).** For 0 ≤ z < b², κ(b²·h + z) = κ(z) + κ(h) + [z > c₂]·t<sub>r</sub>(h), where t<sub>r</sub>(h) is the number of r digits at the end of h. From this, G<sub>a</sub>(b²·m + z) = b²·G<sub>a−1</sub>(m − 1) + R and |R| < (2.5·a + 1)·b².

When the power goes up by one, the path grows b² times and everything shifts by two digits. Status: **PROOF**, by hand (Appendix G). The measured consequence of this (**COUNT**, 5 ≤ b ≤ 30 001, a ≤ 9): the first catch-up row is n₀(b^a) = b²·n₀(b^(a−1)) + Q, and Q is a small multiple of b² (for b ≥ 1001, between 2.2·b² and 2.2·a·b²). The top three coefficients are the same for every power: n₀(b^a) = b^(2a+1) + (2/3)·b^(2a) + k·b^(2a−1) + …, where k is 5/6 when b ≡ 5 (mod 6) and 2/3 in the other odd bases. The top coefficients of the class polynomial come as they are from the polynomial of the previous power. Each power adds three new coefficients below and refines the class. This inheritance is proved in all classes for a = 2, 3, 4, 5 (Theorem 23). For every a it has no proof.

> **Theorem 20 (the arrow of the cube).** Let b ≡ ±1 (mod 6), b ≥ 5. The row N(b) = b⁷ + (2/3)·b⁶ + ((3 + ε)/6)·b⁵ + … is a solution of b³, and at the row before it the number is short. The coefficients depend on the remainder of b modulo 36, 60, 108, 120, 180, 420 or 1260 (42 classes, the table in Appendix G).

Status: **PROOF**, computer-assisted (48 polynomial certificates). N(b) is the first solution: Theorem 23. For 5³, 91 848. For 7³, 916 972. For 11³, 20 814 137.

> **Theorem 21 (leading terms).** Let b ≥ 5 be odd and a ≥ 1. Then |n₀(b^a) − b^(2a+1) − (2/3)·b^(2a)| < 3·b^(2a−1).

The first two coefficients are 1 and 2/3 in every base and every power. Status: **PROOF**, by hand (Appendix G).

> **Theorem 22 (bases that are multiples of 3).** Let b ≡ 3 (mod 6) and a ≥ 1. Then n₀(b^a) = b^(2a+1) + (2/3)·(b^(2a) + b^(2a−1) + … + b) − 2. This row is the first solution, and there the carries are a·n + (a − 1).

The base and the power vary together in this formula. At b = 3 it gives 4·9^a − 3, that is Theorem 14. The number at the crossing is always written with the same digits: the leading digit r, and all of the next 2a digits (5b − 3)/6. Status: **PROOF**, by hand (Appendix G).

> **Theorem 23 (classes).** For a = 1, 2, 3, 4, 5, 6, the first catch-up row, in every odd b ≥ 5, is a polynomial of degree 2a + 1 according to the class of b. The number of classes (b ≡ ±1 mod 6) is 2, 9, 42, 188, 916, 5217 and the least common multiple of the moduli is 6, 180, 7 560, 1 587 600, 2 444 904 000, 40 047 527 520 000. For the cube, the N(b) of Theorem 20 is the first solution in all bases. The bases in which the fourth power has no solution at all are exactly those with b ≡ 911 (mod 2520). In the sixth power they are exactly 30 classes, modulo 180 180 and 360 360; the smallest base is 1031. The top coefficients of every class polynomial come from the polynomial of the previous power.

The proof is running the exact calculation for a whole class instead of a single base: b = M·t + c is written, t is kept as a symbol, and every comparison is proved for every t ≥ t₀. If a digit is not a polynomial in the class, the class is split. The classes are not searched for: the calculation produces them by itself. The bases below the threshold are computed one by one. The few small bases that do not fit the formula are in the table in Appendix G. Status: **PROOF**, computer-assisted. The same tool produces by itself the arrow formula of the paper at a = 1 and the table of Theorem 13 at a = 2.

Primality is not used in these theorems: the same identity is true as the number of carries for every base in the class. This is why the counts hold. The pattern is not a number or a constant. It is a formula, a method: with every power it produces two more digits.

Status: Theorem 11 **PROOF**. That the windows are finite rests on Theorem 1 and on the lemma of Theorem 3. The windows in the table are counts (every power was scanned up to 3·q^(2a+1)). For the powers of 2 and 3 the start and the end, and for the squares of primes the place of the arrow, are proved by Theorems 12-15.

A prime is not a being. A prime is the place the copies leave.

## 8. The next prime

The core of FactorX works by this rule: when the number coincides with itself, a new one is born. In the core, a large product of central coefficients is written with its prime exponents. As k is counted one by one, at each step one row leaves the product and the exponents of some primes drop.

> **Theorem 5 (prime tracking).** k is prime ⇔ at step k, a prime that has not dropped at any earlier step drops for the first time. That prime is k itself and its drop is exactly 1.

*Proof.* The primes that divide the central coefficient of a row do not exceed the row number. So p never drops while k < p. At k = p there is a single p in the numerator of the central coefficient and none in the denominator: p drops by exactly 1. If k is a copy, every prime q dividing the central coefficient of row k is smaller than k and has already dropped at its own step. ∎

Every prime stirs for the first time exactly when the counting reaches it. Before that it is frozen. The list marks the primes in order, with nothing missing and nothing wrong.

To read this forwards, dials are used. Every prime q has a dial. While counting, it advances by one at each step and when it reaches its threshold (q) it returns to nothingness. The numbers at which the dial returns to nothingness are the copies of q.

> **Theorem 6 (dials).** Let p be prime and let the dial of every prime q ≤ p stand at its position at p. For p < n < p²: n is prime ⇔ at n no dial is in nothingness.

*Proof.* If n is a copy, its smallest prime factor is q ≤ √n < p and the dial of q is in nothingness at n. If n is prime, no q ≤ p divides it. ∎

The dials set up to p give all primes up to p² without folding, only by counting. The next prime is determined: it is the first number at which none of the dials returns to nothingness. Every new prime opens its own dial and the counting goes on.

Example, p = 23 (dials 2, 3 and 5. The square of 7, 49, is further ahead):

| added | number | dials |
|---|---|---|
| 1 | 24 | dial of 2 in nothingness: copy |
| 2 | 25 | dial of 5 in nothingness: copy |
| 3 | 26 | dial of 2 in nothingness: copy |
| 4 | 27 | dial of 3 in nothingness: copy |
| 5 | 28 | dial of 2 in nothingness: copy |
| 6 | 29 | no dial in nothingness: **prime** |

The number to be added comes from the state of the dials at that moment: 6 after 23, 8 after 89, 14 after 113, 34 after 1327, 72 after 31 397. The number is determined. It has no short formula and its computation is long.

Status: Theorem 5 **PROOF** (above, by hand). Theorem 6 **PROOF** (above. The idea is the sieve of Eratosthenes, the dial language is mine). I make no claim of speed: the dials are a sieve.


The same thing, through the counter. core{n, 0} is the product of the central coefficients from row 0 to row n. While counting, one row is added to the core at every step.

> **Theorem 25 (counter: exactly 1 at each prime).** Let first(b) be the row where b first appears in the core (for every q^e ‖ b the carries of q reach e). If b is prime, first(b) = b, and there b goes from 0 to exactly 1. If b is a copy, first(b) < b. The only exception is 4.

*Proof.* Prime part: for k < p, k! contains no p. At k = p, p! contains a single p and both folds are smaller than p: exactly 1. Copy part (by Kummer, the number of q is the number of carries of ⌊k/2⌋ + ⌈k/2⌉ in base q): let n be a copy, n ≠ 4 and q^e ‖ n, n ≥ 2q. If q is odd, row k = q gives 1 carry. For i = 0, …, e − 2, in row k = (q + 1)·q^i the i-th digit of the half is (q + 1)/2, and doubled it exceeds q. These rows are different and the largest is smaller than q^e: at least e carries. If q = 2, rows 2, 4, …, 2^(e−1) give one carry each and row 6 gives 2 (n ≥ 8): at least e + 1. For n = 4 only row 2 gives a carry: there is 1 carry and 2 are needed. ∎

The counter S(k) is the number of b ≤ k with first(b) = b. It goes up by exactly 1 at each prime and nowhere else: a gear that turns forever. The next prime is where the counter goes up next. In one line, with χ(n) = 1 if n does not divide core{n − 1, 0} and 0 otherwise (x ≥ 4):

```
next(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))
```

The product is 1 up to the first prime after x and 0 after it. The sum is the number of copies in between. The upper limit comes from Bertrand's postulate (Bertrand 1845, proved by Chebyshev 1852). The classical formula that finds primes by counting is Willans's (Willans 1964). It builds a primality sign from Wilson's theorem and counts up to the nth prime. Our formula takes the sign from the core, through carries, and goes from one prime to the next. Another known formula that gives the next prime from the previous ones is Gandhi's (Gandhi 1971). Example: next(97) = 97 + 1 + 3 = 101, 98, 99 and 100 are already in the core (they first appear at rows 8, 11 and 6). Counted: 4 ≤ x ≤ 5000.

Classical counterparts: the prime part is the counterpart, in this product, of p not dividing (p − 1)!, and the copy part of the result "if n is a copy and n ≠ 4, then n divides (n − 1)!". Together they are the separation on which Wilson's theorem rests (Waring 1770, proved by Lagrange 1771). Our formula makes the same separation through core{n − 1, 0} instead of (n − 1)!, with carries. Reading the next prime from the one before it is as natural as the number itself: to say 16 + 5 = 21 you have to know 16. Because we accept that 0 plus 1 is 1, 5 plus 3 is 8. Status: Theorem 25 **PROOF**, by hand (for three or more folds the copy part was counted, b ≤ 3000).

## 9. Other universes: folding into three and more

A row can be folded not into two but into m equal folds: the folds become ⌊k/m⌋, ⌊(k + 1)/m⌋, …, ⌊(k + m − 1)/m⌋ and their sum is again k. The central coefficient of the folds is c_m(k) = k! / (product of the factorials of the folds), and the carries are again counted as the folds merge.

> **Theorem 7 (common increase).** Over m·p^i consecutive rows, the average carry passing to level i is exactly (m − 1)/2 · (1 − 1/p^i). When the number of folds increases by one, this average increases by ½ · (1 − 1/p^i).

So with no folding (m = 1) there is no carry, and the increase from universe to universe is a half: ½ when folding into two, 1 when folding into three, 5 when folding into eleven.

> **Theorem 8 (folding into three).** Let m = 3 and p ≥ 5 be prime.
>
> If p ≡ 2 (mod 3): for 1 ≤ n ≤ p² + p − 3, d(n) < 0. For p² + p − 2 ≤ n ≤ p² + 2p − 1, d(n) = 0 (p + 2 rows). For n ≥ p² + 2p, d(n) > 0.
>
> If p ≡ 1 (mod 3): for 1 ≤ n ≤ p² + (3p − 5)/2, d(n) < 0. For n ≥ p² + (3p − 3)/2, d(n) > 0. d is never 0. It jumps from −1 to +1.

| p | 5 | 7 | 11 | 13 | 17 | 19 |
|---|---|---|---|---|---|---|
| equality | 28 … 34 | none | 130 … 142 | none | 304 … 322 | none |
| first plus | 35 | 58 | 143 | 187 | 323 | 388 |

> **Theorem 9 (four and more folds).** Let m ≥ 4 and p ≥ 3 be prime. For 1 ≤ n ≤ 3p − 3, d(n) < 0, d(3p − 2) = 0. For n ≥ 3p − 1, d(n) > 0. The only exception is m = 4, p = 5: there, in addition, d(24) = 0.

When folding into four or more folds, the arrow does not depend on the number of folds: 11, 13 and 17 folds give the same place.

All universes merge in a single row. Let the number of folds m, the base b and the threshold a (the carry to be exceeded per row. The power, for a prime power) be unknowns, and let n₀ be the row where the carries first catch up with a per row.

> **Theorem 24 (threshold law).** Write 2a = (m − 1)·q + r (0 ≤ r < m − 1) and B = b^(q+1). For every sufficiently large b, (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ), K and δ are explicit numbers depending on m and a, and δ shrinks like m²/b. When r = 0, n₀ ≥ B. So n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b)).

The q lower levels give an average of q·(m − 1)/2 carries per row (Theorem 7). The remaining r/2 up to the threshold is completed by level q + 1. The total of that level is ∫₀^C ⌊t⌋ dt, and it first catches up with (r/2)·C at C = r + 1. This is why the arrow is at (r + 1)·b^(q+1). Bow Draw (m = 2, a = 1: b³), folding into three (b^(a+1)), four and more folds (3b. Exact value 3b − 2) and prime powers (b^(2a+1)) are special cases of this row. When the threshold increases by one, either the coefficient grows or the arrow shifts one digit ahead. Status: **PROOF**, by hand (Appendix H). In small bases it was only counted: in 79 cases the exponent is always q + 1.

**Why only two and three.** For the carries to catch up with the row, an average of 1 carry per row is needed. By Theorem 7, folding into two gives a half per level. Two levels are needed and the arrow falls at p³. Folding into three gives 1 − 1/p per level: the carries catch up with the row only when the second level begins, and the arrow falls just past p². With four and more, the first level alone is enough. This is why the universes in which the arrow falls deep are only folding into two and into three.

![Figure 4. Ratio of the carries to the row, p = 11 and p = 101, m = 2, 3, 4, 5, 11, 13, 17. The place where the curve crosses the line 1 is the arrow.](figures/artis_gidisat_en.png)

Status: Theorems 7, 8 and 9 **PROOF**, by hand. The proofs are in Appendix B. The only tool is Legendre's formula. I did not search for them in the sources I read. They may be known results.

What separates the prime from the copy at the arrow is folding into two. When folding into three and more, most copies also give exact equality at the arrow (**COUNT**): the counterpart of Theorem 3 does not exist in those universes.

## 10. The half and Riemann's arrow language

In this work "half" appears in three separate places. The three are not the same thing.

| half | what it says | status |
|---|---|---|
| carry half | the share of a carry appearing in a digit when two equal folds merge: exactly ½ for p = 2, ½·(1 − 1/p^(j+1)) for odd p | **PROOF** |
| universe increase | when the number of folds increases by one, the average carry increases by a half (Theorem 7) | **PROOF** |
| deviation half | the deviation of the prime count from the smooth curve is at most of size x^(½ + ε) | Riemann hypothesis |

The first two are averages: they say how much of the carries fall. The third is a bound: it says how far the count can move away from the average at most. A half is not dividing into two. It is folding. A pair does not mean 2 either: the pair of each universe is its own prime.

In the arrow language the deviation half changes place. Let Θ<sub>arrow</sub>(y) be the sum of ln p over the primes whose arrows fall up to y, and let t(y) be the root of t³ + (2/3)·t² = y.

> **Theorem 10 (Riemann's arrow language).** Riemann hypothesis ⇔ for every ε > 0, Θ<sub>arrow</sub>(y) − t(y) = O(y^(1/6 + ε)).

*Proof.* Let f(t) = t³ + (2/3)·t². t(y) is the root of f(t) = y. For p ≥ 5, the formula of Theorem 1 gives f(p) < n(p) < f(p) + p. So if n(p) ≤ y, then p < t(y). Conversely, if t(y) − p ≥ 1/(3p), then f(t(y)) − f(p) ≥ 3p²·(t(y) − p) ≥ p, that is n(p) < y. The primes left in between lie in an interval of length less than 1: at most one. So the difference between Θ<sub>arrow</sub>(y) and θ(t(y)) (the sum of ln p over primes up to t(y)) is O(ln y). The Riemann hypothesis is equivalent to θ(x) − x = O(x^(1/2 + ε)) for every ε > 0 (**CLASSICAL**. Von Koch 1901). t(y) takes every value and is of size y^(1/3). Putting x = t(y), y^(1/6 + ε) comes out in both directions. Explicitly: since t(y) ≍ y^(1/3), t(y)^(1/2 + ε) = O(y^(1/6 + ε/3)), and conversely y^(1/6 + ε) = O(t(y)^(1/2 + 3ε)). So the exponent drops from ½ to 1/6 because the row y of an arrow is roughly the cube of the prime itself. ∎

When folding into three, with the arrows given by Theorem 8, the same sentence is written with √y and y^(1/4 + ε) (Appendix B). When folding into four and more folds the arrow is at 3p − 2, so the exponent stays ½.

Status: the equivalence is **PROOF**. This is not a proof of the Riemann hypothesis. It is its exact counterpart in the arrow language. If the Riemann hypothesis holds, the right-hand sides hold as well. The equivalence does not depend on this. Measurement (**COUNT**):

| y | arrows fallen | Θ<sub>arrow</sub>(y) − t(y) | ratio to y^(1/6) |
|---|---|---|---|
| ≈ 10⁹ | 168 | −40.8 | −1.29 |
| ≈ 10¹² | 1 229 | −77.0 | −0.77 |
| ≈ 10¹⁸ | 78 498 | −1 498.8 | −1.50 |
| ≈ 10²¹ | 664 579 | −4 811.7 | −1.52 |
| ≈ 10²⁴ | 5 761 455 | −12 259.0 | −1.23 |

**Two views.** This thesis looks at each number one by one: is it a copy or not. Riemann looks at all primes at once: how far their count deviates from the smooth curve. Both describe the same primes and answer separate questions. Irregularity is not visible in single numbers. It comes from the stripes lying on top of each other. While only the stripe of 2 is present, the deviation of what remains does not exceed half a number. As the stripes pile on top of each other, it grows.

![Figure 5. Up to 10⁶, the largest deviation of what remains from the straight line, by the number of stripes laid on top of each other.](figures/yokluk_sapma_en.png)

When 168 stripes (from 2 to 997) are removed, exactly 78 498 numbers remain: the primes up to 10⁶. Their difference from the right curve (li) is −129.5, that is −0.13·√N (**COUNT**).

## 11. The other proven results

This section summarises the other proven results of the work topic by topic. The full statement of each and the place of its proof are in Appendix C.

**Window laws.** core{x, y} = c(y + 1)·…·c(x) is the product of consecutive central coefficients. Carry law: for odd p, the exponent of the window is twice the carries of the foldings of half length, and it does not depend on the start of the window. Wide shift law: when the window is shifted by 2·a·p^J, the exponent increases by a definite amount read from the digits of a. If all digits of a are smaller than r, it does not change at all. Shape table: the intervals on which a prime is full in the window (exponent = window length) are determined with exact endpoints. The exponent of the row product is written as a closed sum.

**The last carry-free row in the universe 2^p − 1, N(p).** N(p) is the last Pascal row written without carries in base 2^p − 1. The idea of choosing the base larger than the central coefficient so that a row can be read without carries appears in the work of Islam and colleagues (Islam et al. 2022). They fix the row and enlarge the base. Here the base is fixed at 2^p − 1, and the question is the largest row that stays carry-free. The central coefficients of the row are the sequence OEIS A001405. A related work on binomial identities in arbitrary bases is by Jiu and Vignat (2016). For every p ≥ 7, N(p) ≥ p + 2 (Theorem A). The value of N(p) − p is determined exactly by a sequence of thresholds (Theorem B1). The bounds of the thresholds, the error band and the ratio of consecutive thresholds tending to 4 are proven (Theorems B2-B4, C). The threshold formula p_k = 2·⌈4^k/π − 1/4⌉ − k − 1 is proven for 2 ≤ k ≤ 60 000 (computer-assisted). For all k it is **OPEN**.

**The FactorX core.** The closed form of the carries for n < p². For p ≥ 5, E(n, p) = p ⇔ n = 3p. Prime tracking (Theorem 5). The row at which the exponent of a prime is used up. Difference = exponent in the window. And the base correlation: in the universe whose threshold is p − 1, the carry of the row `aa` is written with two digits (`33` → `11`).

**Universe language.** Every number is the pair of a universe. A copy is a fold of an old pair. A prime falls into nothingness in no old universe. Most of these theorems are the writing, in this language, of known results (Fermat, Wilson, Lucas, Kummer. Brazilian numbers). The place where the Pascal row breaks is my proof: if d is prime, the row goes +1, −1 with respect to d along its whole length. If d is a copy, the pattern breaks exactly at the column of the smallest prime factor.

**Row chain.** The chain going from the carry count to the row, from the row to the factorial (halving), and from there to the score sum of the primes (ψ) is proven. The last link is the formula that gives ψ(x) directly from the rows with dial marks. The logarithmic integral is also read from the same row (**CLASSICAL** formulas, the reading is mine): with L = ln x, li(x) = γ + ln L + lim Σ C(n, k)·(L/n)^k / k and R(x) = 1 + Σ L^k / (k·k!·ζ(k + 1)) (Gram 1884).

**Square root and reverse-p.** The digits of a p are written in reverse and placed right after the decimal point of a square root. The window giving that square root and the square row (1 2 1) are proven. That there is a prime in the window is a count (52 of the 52 Mersenne exponents).

## 12. Counts

The counts made alongside the proofs. None of them replaces a proof. In none of them is there an exception.

| what | range |
|---|---|
| Theorem 1: place of the arrow and uniqueness | all primes 5 ≤ p < 10¹⁰ (455 052 509 primes). Before and after in 2 ≤ b ≤ 100. Uniqueness in even bases b < 2000 |
| Theorem 2: rhythm and the shape of the beat | odd bases 3 ≤ b ≤ 151, 66 718 575 rows |
| Theorem 3: primality | 2 ≤ b < 10⁶. The eleven bases required by the proof (Appendix E) |
| Theorem 6: dials | the 169 dials at p = 1009, 79 661 primes up to 1 018 081 |
| Theorem 25: counter | first(b) = b ⇔ b prime: folding in two for b ≤ 20 000 (only exception 4), 3, 4, 5, 7 folds for b ≤ 3000. One-line formula 4 ≤ x ≤ 5000 |
| removing the copies | 168 stripes up to 10⁶, 78 498 remain |
| Theorem 11: windows | 25 prime powers and 367 copies up to 1000. For 136 of them the solutions were counted directly |
| Theorem 12: powers of 2 | a = 1 … 9, every step of the proof |
| Theorem 13: prime squares | 5 ≤ p ≤ 1600 (249 primes): formula, first solution and number of solutions. The whole window for p ≤ 157. Every step of Lemma 13.1 for odd b = 5 … 29 |
| Theorem 14: powers of 3 | a = 1 … 6, every step of the proof |
| Theorem 15: end of the window | a ≤ 10 for 2^a, a ≤ 7 for 3^a: every step of the proof. The end given by the chain is the same as the direct count |
| Theorems 16-17: general power | 33 odd bases (3 … 127), direct count up to 6 000 000. Exact computation for 3 ≤ b ≤ 30 001, a ≤ 9 (135 000 pairs) |
| Theorem 18: existence | the same 135 000 pairs: no base without a solution at an odd power, 911⁴ with an independent closed sum |
| Theorem 19: two digits | 11 bases, 4400 examples. Two-digit law for 5 ≤ b ≤ 30 001, a ≤ 9 |
| Theorem 20: cubes | 42 classes, 48 certificates. Same as the exact computation in 10 000 bases. Fourth power: 188 classes, 207 certificates |
| Theorem 21: leading terms | 1206 (b, a) pairs, every step of the proof. Largest ratio 1.065 in 5 ≤ b ≤ 6001, a ≤ 9 |
| Theorem 22: bases that are multiples of 3 | 9 ≤ b ≤ 6001, a ≤ 9: all 8991 pairs. Every step of the proof for 10 bases, a ≤ 5 |
| Theorem 24: threshold law | every step of the proof. Both bounds in 35 cases (b = 31 … 1009). The exponent in 79 cases |
| Theorem 23: classes | all bases below the threshold one by one. Same as the class tables found by counting |
| Theorem 8: folding into three | 5 ≤ p < 76 005 (7484 primes), n ≤ 2p², n ≤ p³ for p < 3000. Every step of the proof for 5 ≤ p ≤ 199 |
| Theorem 9: four and more folds | p < 10⁶ (78 498 primes) for m = 11, 13, 17. Every step of the proof for m = 4 … 20, 3 ≤ p ≤ 101 |
| Theorem 7: common increase | m = 2 … 17 at p = 1009: 0.4995, 0.9990, …, 7.9921 |
| Theorem 10: arrow language | y ≈ 10⁹ … 10²⁴, eleven points |
| closed forms of the lemma (2^a and 3^a) | a ≤ 400. The proof was not written |

## 13. Conclusion

Primes are found one by one and directly. Every prime has an arrow. The path to the arrow is the same rhythm for every odd prime. At the arrow the prime stops and the copy passes. The solutions of a copy are read from the windows of its prime power factors. The next prime forms by itself when the counting coincides with itself. What happens when the number of folds changes is also determined: the average carry increases half by half, and the arrow falls deep only when folding into two and into three. All of these are proven.

The two things I said in the introduction find their counterpart in the theorems. Primes look different and behave the same: they beat the same rhythm and at the arrow they all stop at the same place. What is strange is not the primes but the copies: they are the ones scattered at the arrow, and the irregularity in the prime count comes from the copy stripes lying on top of each other.

This thesis describes only the character of the primes: every prime stops at its own arrow, is born at its own row with exactly 1, and they all show the same behaviour. With this, not only the value of the next prime but also whether a given number is prime is found directly (Theorems 3, 5, 6). My new number theory, writing a number as its prime increased by one, is not the subject of this thesis. It is a separate work.

What remains open:

1. A proof for every power of how the coefficients come from the previous power (b ≡ ±1 mod 6). The complete list of classes without solutions at the eighth and higher even powers (the sixth power is done: 30 classes, Theorem 23). The growth rule of the class moduli.
2. A proof of the threshold formula in the universe 2^p − 1 for all k.
3. A proof by hand of the uniqueness of the arrow in even copy bases (4, 6, 8, …).
4. Whether there is a path in this language from the carry half to the deviation half.

No independent person has read the proofs. I searched for the Bow Draw sequence (12, 33, 144, 378, 1419, …) and the equality E(n, p) = n in the OEIS and in the papers I read, and did not find them. For the other results I did not make a separate literature search. They may be known results. If earlier sources are pointed out, I will be glad and will add them in the next version.

## Acknowledgement

I thank artificial intelligence, because it kept my schedule, my sleep and my attention in line.

<div style="break-before: page"></div>

## References

1. C. de Morais Smith, "Kunnen we met quantumtheorie ons bewustzijn verklaren?" (Can we explain consciousness with quantum theory?), talk, Betweter Festival, Utrecht (2021), <https://www.betweterfestival.nl/video/2021/can-we-explain-consciousness-quantum-theory>.
2. S. N. Kempkes, M. R. Slot, S. E. Freeney, S. J. M. Zevenhuizen, D. Vanmaekelbergh, I. Swart, C. Morais Smith, "Design and characterization of electrons in a fractal geometry", Nature Physics 15 (2019), 127-131.
3. X.-Y. Xu, X.-W. Wang, D.-Y. Chen, C. Morais Smith, X.-M. Jin, "Quantum transport in fractal networks", Nature Photonics 15 (2021), 703-710.
4. R. Dijkgraaf, "The Art of Physics", talk, Feynman 100, Caltech, Pasadena (11 May 2018).
5. A. Flexner, R. Dijkgraaf, *The Usefulness of Useless Knowledge*, Princeton University Press (2017).
6. C. P. Willans, "On formulae for the nth prime number", The Mathematical Gazette 48 (1964), 413-415.
7. A.-M. Legendre, Essai sur la théorie des nombres, 2nd edition (1808).
8. E. Kummer, "Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen", J. reine angew. Math. 44 (1852), 93-146.
9. J. Augustus, "Bow Draw", version 1.0 (2026), doi:10.5281/zenodo.24451375.
10. B. Riemann, "Über die Anzahl der Primzahlen unter einer gegebenen Grösse", Monatsberichte der Berliner Akademie (1859).
11. L. Alpöge, Lean proof of the Riemann hypothesis (November 2026). Confirmed by the Lean FRO and the Mathlib Initiative. Announced 20 November 2026, see Scientific American, "Anthropic mathematician claims to prove Riemann hypothesis" (November 2026), <https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/>. The human-readable proof text had not been published while this thesis was being written.
12. J. P. Gram, "Undersøgelser angaaende Mængden af Primtal under en given Grænse", K. Danske Vidensk. Selsk. Skr. (1884).
13. H. Robbins, "A remark on Stirling's formula", Amer. Math. Monthly 62 (1955), 26-29.
14. B. Schott, "Les nombres brésiliens", Quadrature 76 (2010).
15. H. von Koch, "Sur la distribution des nombres premiers", Acta Math. 24 (1901), 159-182.
16. The sieve of Eratosthenes: reported by Nicomachus, *Introductio Arithmetica* I.13 (about AD 100).
17. B. Pascal, *Traité du triangle arithmétique* (1665).
18. É. Lucas, "Théorie des fonctions numériques simplement périodiques", Amer. J. Math. 1 (1878), 184-240, 289-321.
19. D. H. Lehmer, "An extended theory of Lucas' functions", Ann. of Math. 31 (1930), 419-448.
20. E. Waring, *Meditationes Algebraicae* (1770). J.-L. Lagrange, "Démonstration d'un théorème nouveau concernant les nombres premiers", Nouv. Mém. Acad. Berlin (1771): Wilson's theorem.
21. J. Bertrand, J. École Polytechnique 18 (1845), 123-140. P. L. Chebyshev, "Mémoire sur les nombres premiers", J. Math. Pures Appl. 17 (1852), 366-390: Bertrand's postulate.
22. M. S. Islam, M. R. Islam, M. S. Hossan, M. H. Kibria, "Generating binomial coefficients in a row of Pascal's triangle from extensions of powers of eleven", Heliyon 8 (2022), no. 11, e11651, doi:10.1016/j.heliyon.2022.e11651.
23. L. Jiu, C. Vignat, "On binomial identities in arbitrary bases", J. Integer Sequences 19 (2016), Article 16.5.5.
24. OEIS A001405, the central coefficients C(n, ⌊n/2⌋), <https://oeis.org/A001405>.
25. J. M. Gandhi, "Formulae for the nth prime", Proc. Washington State Univ. Conference on Number Theory (1971), 96-106.

<div style="break-before: page"></div>

## Appendix A. Proof of the rhythm theorem

Let b ≥ 3 be odd and r = (b − 1)/2. κ(h) is the number of carries that appear in base b when h is folded onto itself (h + h). G(m) = (κ(1) − 1) + … + (κ(m) − 1) and G(0) = 0. By Lemma 2 of the Bow Draw paper, d(2m) = 2·G(m) and d(2m + 1) = G(m) + G(m + 1).

**Digit rule** (paper, Section 5.4). A digit d, together with the incoming carry, extinguishes the carry (gives no carry) if d < r, passes it (gives one only if a carry has come in) if d = r, and produces it (always gives one) if d > r.

**Step A1.** Let 0 ≤ h ≤ (b³ − 1)/2 and h = d₂·b² + d₁·b + d₀. Then

```
κ(h) = [d₀ > r] + [d₁ > r] + [d₁ = r and d₀ > r]
```

([condition] is 1 if the condition is true, 0 otherwise.) *Proof.* The lowest digit gives a carry if d₀ > r. No carry comes into it. The second digit always gives one if d₁ > r, and only if a carry has come from below if d₁ = r. Third digit: since h ≤ (b³ − 1)/2 = r·b² + r·b + r, d₂ ≤ r. If d₂ < r, it extinguishes. If d₂ = r, it gives one only if a carry has come from the second digit. But then the bound on h says either d₁ < r or (d₁ = r and d₀ ≤ r), and in both cases no carry leaves the second digit. The higher digits are 0. ∎

So on this range κ(h) depends only on the lower two digits: κ(h + b²) = κ(h).

**Step A2.** On this range, the sum of κ(h) − 1 over b² consecutive h is −(r + 1). *Proof.* b² consecutive h take every value of the lower two digits once. [d₀ > r] holds for r·b of them, [d₁ > r] for r·b of them, [d₁ = r and d₀ > r] for r of them. The total is 2rb + r − b² = (b − 1)·b + r − b² = −(r + 1). ∎

**Proof of Theorem 2.** For 0 ≤ m ≤ (b³ − 1)/2 − b², G(m + b²) − G(m) is the sum of κ(h) − 1 over the b² consecutive h from m + 1 to m + b². By Step A2 it is −(r + 1). If n = 2m, d(n + 2b²) = 2·G(m + b²) = 2·G(m) − 2(r + 1) = d(n) − (b + 1). If n = 2m + 1, d(n + 2b²) = G(m + b²) + G(m + 1 + b²) = G(m) + G(m + 1) − 2(r + 1) = d(n) − (b + 1). The condition m + 1 + b² ≤ (b³ − 1)/2 needed here follows from n + 2b² ≤ b³ − 2, since n + 2b² is odd and b³ − 1 is even. ∎

**The shape of one beat.** For 0 ≤ x < b² and x = d₁·b + d₀,

```
d₁ < r :   G(x) = −(r + 1)·d₁ − min(d₀, r)                     (descent)
d₁ = r :   G(x) = −r(r + 1) − min(d₀, r) + max(0, d₀ − r)       (turn)
d₁ > r :   G(x) = r·d₁ − 2r(r + 1) + max(0, d₀ − r)             (rise)
```

The lowest point is at x = r·b + r: G = −r² − 2r. At the end of the beat, G(b² − 1) = −r.

*Proof.* By Step A1, κ(x) − 1 is: while d₁ < r, −1 for d₀ ≤ r and 0 for d₀ > r. While d₁ = r, −1 for d₀ ≤ r and +1 for d₀ > r. While d₁ > r, 0 for d₀ ≤ r and +1 for d₀ > r. These are summed starting from x = 1. ∎ (Step 0 of the paper.)

**Consequences.**

1. *Number of beats.* There are r full beats for d₂ = 0, …, r − 1 and one half beat (descent) at d₂ = r: in total 2r + 1 = b half beats, each b² rows.
2. *Endpoints.* For j = 0, …, r, d(2j·b²) = −(b + 1)·j.
3. *Lowest point.* G((b³ − 1)/2) = −r(r + 1) − r² − 2r = −2r² − 3r, that is d(b³ − 1) = −(b − 1)(b + 2) (Theorem 3 of the paper).
4. *Same shape.* Let T be the triangle wave starting from T(0) = 0, with slopes −½ and +½ in turn and period 2. For 0 ≤ n ≤ b³ − 1 and j = ⌊n/(2b²)⌋,

```
| d(n) + (b + 1)·j − b²·T(n/b²) |  ≤  3r + 1  <  3b/2
```

*Proof (4).* With Theorem 2 we reduce to j = 0. For n = 2x, 2·G(x) − b²·T(2x/b²) is computed from the shape formulas: while d₁ < r, −d₁ − d₀ or −d₁ + d₀ − 2r. While d₁ = r, −r − d₀ or −3r + 1 + d₀. While d₁ > r, −d₁ + 1 − d₀ or −d₁ + 1 + d₀ − 2r (in each pair the first is for d₀ ≤ r, the second for d₀ > r). All of them lie between −(3r − 1) and 0. For odd n, since d(2x + 1) = 2·G(x) + κ(x + 1) − 1, the difference changes by at most 1. The triangle changes by ½ per row in units of b². ∎

By Consequence 4, d(n)/b², on the n/b² axis, lies within 3/(2b) of the same triangle wave in every odd base (plus a shift of (b + 1)/b² per beat). This is why the curves of two different odd primes coincide on the scale of the beat.

Check: `tests/00_tez_dogrulama/tez_dogrula.py` section 5. In odd bases 3 ≤ b ≤ 151, Step A1, Theorem 2, the shape of the beat and Consequence 4 were counted one by one for every h and every n, with no exception.

## Appendix B. Proofs of folding into three and more

Let m ≥ 2 be the number of folds and p a prime. v(k) is the exponent of p in c_m(k): the number of carries that appear when m folds merge in base p. E(n) = v(1) + … + v(n) and d(n) = E(n) − n.

### B.1 Level decomposition

**Lemma 1.** For every k ≥ 1, v(k) = g₁(k) + g₂(k) + …, where, with s = k mod m·p^i,

```
g_i(k) = ⌊s / p^i⌋ − max(0, s + m − m·p^i)
```

and every g_i(k) ≥ 0.

*Proof.* By Legendre, the exponent of p in x! is ⌊x/p⌋ + ⌊x/p²⌋ + …. It is enough to take the i-th term. For the folds, ⌊⌊(k + t)/m⌋/p^i⌋ = ⌊(k + t)/(m·p^i)⌋. Writing Q = m·p^i and k = q·Q + s, ⌊(k + t)/Q⌋ is q while s + t < Q, and q + 1 otherwise. Among t = 0, …, m − 1, the number with s + t ≥ Q is max(0, s + m − Q). On the other hand ⌊k/p^i⌋ = q·m + ⌊s/p^i⌋. The difference is g_i(k). That it is not negative: if s ≤ Q − m, the second term is 0. If s = Q − 1 − j (0 ≤ j ≤ m − 2), then ⌊s/p^i⌋ = m − 1 − ⌊j/p^i⌋ and the second term is m − 1 − j, so g_i = j − ⌊j/p^i⌋ ≥ 0. ∎

g_i(k) is the carry passing to digit i as the folds are merged. Lemma 1 is this writing of a known result (Legendre, Kummer).

**Lemma 2.** (i) g_i(k) = 0 if and only if s ≤ p^i − 1 or s = m·p^i − 1. (ii) Over m·p^i consecutive rows, the sum of g_i is (p^i − 1)·m(m − 1)/2.

*Proof.* (i) While s ≤ Q − m, g_i = ⌊s/p^i⌋, which is 0 only for s < p^i. While s = Q − 1 − j, g_i = j − ⌊j/p^i⌋, which is 0 only for j = 0. (ii) The sum of ⌊s/p^i⌋ is p^i·(0 + 1 + … + (m − 1)), the sum of the second term is 1 + 2 + … + (m − 1). ∎

So at every level, the rows that give no carry are the p^i + 1 consecutive rows at the boundary of the period.

### B.2 Common increase

> **Theorem 7.** Over m·p^i consecutive rows, the average carry passing to level i is (m − 1)/2 · (1 − p^(−i)). When the number of folds increases by one, this average increases by ½ · (1 − p^(−i)).

*Proof.* The sum in Lemma 2 (ii) is divided by m·p^i. ∎

For m = 2 the value is ½ · (1 − p^(−i)) (the carry share in the proof of the primality theorem). Measurement: at p = 1009, at the first level, for m = 2, 3, …, 17: 0.4995, 0.9990, …, 7.9921. All equal to (m − 1)/2 · (1 − 1/1009).

### B.3 Folding into three

> **Theorem 8.** Let m = 3 and p ≥ 5 be prime.
>
> If p ≡ 2 (mod 3): for 1 ≤ n ≤ p² + p − 3, d(n) < 0. For p² + p − 2 ≤ n ≤ p² + 2p − 1, d(n) = 0 (p + 2 rows). For n ≥ p² + 2p, d(n) > 0.
>
> If p ≡ 1 (mod 3): for 1 ≤ n ≤ p² + (3p − 5)/2, d(n) < 0. For n ≥ p² + (3p − 3)/2, d(n) > 0. d is never 0. At the crossing it jumps from −1 to +1.

*Proof.* For m = 3 and p ≥ 5, with s = k mod 3p, Lemma 1 gives g₁ = ⌊s/p⌋ (s ≤ 3p − 3), g₁ = 1 (s = 3p − 2), g₁ = 0 (s = 3p − 1).

**Step 1 (two levels).** For k ≤ 3p² − 3, v(k) = g₁(k) + ⌊k/p²⌋. Because on this range k mod 3p² = k and k + 3 ≤ 3p², so g₂(k) = ⌊k/p²⌋. For i ≥ 3, ⌊k/p^i⌋ = 0.

**Step 2 (before p²).** For k < p², v = g₁. In one period (s = 0, …, 3p − 1), g₁ − 1 is in turn −1 for p rows, 0 for p rows, +1 for p − 2 rows, 0 for one row, −1 for one row. The sum over the period is −3. Let P(s) be the sum from the start of the period up to s: P(s) = −(s + 1) (s ≤ p − 1), −p (p ≤ s ≤ 2p − 1), s − 3p + 1 (2p ≤ s ≤ 3p − 3), −2 (s = 3p − 2), −3 (s = 3p − 1). Since the k = 0 term is −1, for n = 3p·j + s,

```
d(n) = 1 − 3j + P(s).
```

P(s) ≤ −1, and for s ≥ 1, P(s) ≤ −2. So for 1 ≤ n < p², d(n) < 0. At the end: if p ≡ 2 (mod 3), p² − 1 = 3p·(p − 2)/3 + (2p − 1) and d(p² − 1) = 3 − 2p. If p ≡ 1 (mod 3), p² − 1 = 3p·(p − 1)/3 + (p − 1) and d(p² − 1) = 2 − 2p.

**Step 3 (between p² and 3p² − 3).** By Step 1, here v − 1 = g₁ + ⌊k/p²⌋ − 1 ≥ g₁ ≥ 0: d does not decrease. While p² ≤ k < 2p², v − 1 = g₁. While 2p² ≤ k ≤ 3p² − 3, v − 1 ≥ 1.

**Step 4 (place of the arrow).** Write k = p² + i.

p ≡ 2 (mod 3): s = (2p + i) mod 3p. For i = 0, …, p − 3, g₁ = 2: d increases by 2 at every row, d(p² + p − 3) = 3 − 2p + 2(p − 2) = −1. At i = p − 2, g₁ = 1: d(p² + p − 2) = 0. At i = p − 1, g₁ = 0, and at i = p, …, 2p − 1 (s = 0, …, p − 1), g₁ = 0: d stays at 0 up to n = p² + 2p − 1. At i = 2p, g₁ = 1: d(p² + 2p) = 1.

p ≡ 1 (mod 3): s = (p + i) mod 3p. For i = 0, …, p − 1, g₁ = 1: d(p² + p − 1) = 2 − 2p + p = 2 − p. For i = p, …, 2p − 3, g₁ = 2: d(p² + p − 1 + j) = 2 − p + 2j (1 ≤ j ≤ p − 2). Since p is odd, 2 − p is odd. d does not pass through zero: it is −1 at j = (p − 3)/2 and +1 at j = (p − 1)/2. This is n = p² + (3p − 3)/2.

**Step 5 (after).** By Step 3, d is positive from its first positive value up to n = 3p² − 3, and d(3p² − 3) ≥ 1 + (p² − 2) = p² − 1. In the next two rows v ≥ 0, so d drops by at most 2. It stays positive. For n ≥ 3p²: let J = ⌊n/(3p²)⌋ ≥ 1. By Lemma 1, v ≥ g₁ + g₂. First level: the computation in Step 2 holds for every n, Σ (g₁ − 1) = 1 − 3j + P(s) ≥ 1 − 3j − p. Since j ≤ n/(3p) < p(J + 1), this sum is greater than 1 − 4p − 3pJ. Second level: by Lemma 2 every full period gives 3p² − 3, Σ g₂ ≥ J·(3p² − 3). Adding up,

```
d(n) > J·(3p² − 3p − 3) + 1 − 4p ≥ 3p² − 7p − 2 > 0.
```

∎

First arrows: p = 5: zeros 28 … 34, first plus 35. p = 7: no zero, first plus 58. p = 11: 130 … 142, first plus 143. p = 13: no zero, first plus 187.

**Corollary (Riemann's arrow language when folding into three).** Let n₃(p) be the first row at which d leaves the negatives: p² + p − 2 or p² + (3p − 3)/2. n₃(p) = p² + O(p), and it strictly increases with p. If Θ₃(y) is the sum of ln p over the primes with n₃(p) ≤ y, then Θ₃(y) = θ(√y) + O(ln y), and

```
Riemann hypothesis  ⇔  for every ε > 0, Θ₃(y) − √y = O(y^(1/4 + ε)).
```

This is an equivalence. It is not a proof of the Riemann hypothesis. If the Riemann hypothesis holds, the right-hand side holds. The equivalence itself does not depend on this. When folding into two the same sentence is written with y^(1/6).

### B.4 Folding into four and more folds

> **Theorem 9.** Let m ≥ 4 and p ≥ 3 be prime. For 1 ≤ n ≤ 3p − 3, d(n) < 0, d(3p − 2) = 0. For n ≥ 3p − 1, d(n) > 0. The only exception is (m, p) = (4, 5): there, in addition, d(24) = 0, and there is no other zero.

*Proof.*

**Step 1 (place of the arrow).** For k < p², v = g₁ (the upper levels are 0). For k ≤ m·p − m, g₁(k) = ⌊k/p⌋, and when m ≥ 4, p ≥ 3, 3p − 1 ≤ m·p − m and 3p − 1 < p². So for n ≤ 3p − 1, d(n) is the sum of the values ⌊k/p⌋ − 1: −n while n < p, −(p − 1) while p ≤ n ≤ 2p − 1, n − 3p + 2 while 2p ≤ n ≤ 3p − 1. So negative before the arrow, 0 at n = 3p − 2, 1 at n = 3p − 1.

**Step 2 (lower bound).** Let D₁(n) be the sum of the values g₁(k) − 1 from k = 1 to n. Since the other levels are not negative, d(n) ≥ D₁(n). By Lemma 2, g₁ − 1 is −1 only in the p + 1 consecutive rows around each multiple of m·p (k ≡ −1, 0, 1, …, p − 1), and is 0 or positive everywhere else. The sum over one period (m·p rows) is

```
K = (p − 1)·m(m − 1)/2 − m·p ≥ 0.
```

**Step 3 (pits).** Between 3p − 1 ≤ n ≤ m·p − 2, D₁ does not decrease: D₁(n) ≥ 1. D₁(m·p − 2) = K + 2. The first pit lasts p + 1 rows and ends at D₁(m·p + p − 1) = K − p + 1. The bottom of every following pit is K higher than the previous one. So for n ≥ 3p − 1, D₁(n) ≥ min(1, K − p + 1).

**Step 4.** K − p + 1 = (p − 1)·m(m − 1)/2 − (m + 1)·p + 1. It is p − 5 for m = 4 and 4p − 9 for m = 5, and it increases with m. If m ≥ 5 (p ≥ 3), or m = 4 and p ≥ 7, then K − p + 1 ≥ 1, and therefore d(n) ≥ 1.

**Step 5 (m = 4, p = 5).** K = 4. D₁ is at least 1 for n = 14 … 23. The bottom of the first pit is 0 at n = 24, and since v = g₁ for k ≤ 24 < p², d(24) = 0. At k = 25 the second level begins (g₂(25) = 1). For n ≥ 25, d(n) ≥ D₁(n) + 1 ≥ 1.

**Step 6 (m = 4, p = 3).** K = 0, and for n ≥ 8, D₁(n) ≥ −2. Between 8 ≤ n ≤ 11, D₁(n) ≥ 1. Since g₂ = 1 at k = 9, 10, 11, 12, for n ≥ 12, d(n) ≥ −2 + 4 = 2. ∎

So when folding into four and more folds, the arrow does not depend on the number of folds: 11, 13 and 17 folds give the same place. Since the arrow is at three times p, in these universes the exponent in Riemann's arrow language stays ½.

## Appendix C. List of the proved results

The proved results of the work, topic by topic. Each item gives first the name and identifier, then the status and the statement. Where the proof is in the Bow Draw paper, the section is given. Their counts and programs are in the tests/ folder. "CLASSICAL, in my own language" means a known theorem written in this language, with its proof. The identifiers are the numbers in the work catalogue. Theorem 2 and Theorems 7-9 are proved in this thesis, so they are not repeated here.

### C.1 Arrow (Bow Draw)

**Bow Draw theorem: existence and place of the arrow, odd bases and base 2** (K-003 + K-005). *PROOF.* If b ≥ 3 is odd or b = 2, then E_b(n(b)) = n(b). κ_b(k) = carry_b(⌊k/2⌋, ⌈k/2⌉), E_b(n) = κ_b(1) + … + κ_b(n). n(2) = 12, b ≡ 1 (mod 6): n(b) = b³ + (2b² + 2b − 7)/3, b ≡ 3 (mod 6): n(b) = b³ + (2b² + 2b − 6)/3, b ≡ 5 (mod 6): n(b) = b³ + (4b² + 5b − 11)/6. If p is prime, E_p(n) = v_p(c(1)·c(2)·…·c(n)), c(k) = C(k, ⌊k/2⌋). *Where the proof is:* Bow Draw paper, Section 5.4.

**Bow Draw theorem: existence of the arrow, even bases** (K-003 + K-005). *PROOF, computer-assisted.* For every even b ≥ 4, E_b(b³ + b² + b − 2) = b³ + b² + b − 2. *Where the proof is:* Bow Draw paper, Sections 4.4, 5.3.

**Uniqueness and sign pattern** (K-004). *PROOF.* Let b be odd or b = 2, and D_b(n) = E_b(n) − n. For n ≥ 1, E_b(n) = n ⇔ n = n(b). For 1 ≤ n < n(b), D_b(n) < 0, and for n > n(b), D_b(n) > 0. *Where the proof is:* Bow Draw paper, Sections 5.4, 5.5.

**Single row and values for a prime** (K-006). *PROOF.* p ≥ 5 prime, ε = p mod 3: n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17)/6, n(2) = 12, n(3) = 33. For every prime p and n ≥ 1, v_p(c(1)·…·c(n)) = n ⇔ n = n(p). *Where the proof is:* Bow Draw paper, Sections 5.1, 3.3, 5.4.

**Size and order** (K-007). *PROOF.* For every b ≥ 2, b³ < n(b) < (b + 1)³. Hence n(b) < n(b + 1) and ⌊∛n(b)⌋ = b. b odd: n(b) = b³ + (2/3)·b² + O(b), b even: n(b) = b³ + b² + O(b). *Where the proof is:* Bow Draw paper, Sections 5.2, 5.7.

**The very bottom, odd bases** (K-009). *PROOF.* If b is odd, min_{n ≥ 1} (E_b(n) − n) = −(b − 1)(b + 2), and this value is taken at n = b³ − 1. *Where the proof is:* Bow Draw paper, Section 5.4.

**Closed sum** (K-011). *PROOF.* f(m) = Σ_{i ≥ 1} ⌊m/b^i⌋, g(n, q) = Σ_{k=1..n} ⌊k/q⌋ = q·a(a − 1)/2 + a(r + 1), n = a·q + r, 0 ≤ r < q, S(n) = f(1) + … + f(n) = Σ_{i ≥ 1} g(n, b^i), E_b(n) = S(n) − T(n), T(2m) = 4·S(m) − f(m), T(2m + 1) = T(2m) + f(m) + f(m + 1). *Where the proof is:* Bow Draw paper, Section 4.2.

**Closed sum E_p(N)** (K-012). *PROOF.* E_p(N) = Σ_{i ≥ 1} [ F(N, pⁱ) − F(N, 2pⁱ) − F(N + 1, 2pⁱ) ], F(N, m) = Σ_{k ≤ N} ⌊k/m⌋ = m·Q(Q − 1)/2 + Q·(N + 1 − mQ), Q = ⌊(N + 1)/m⌋. Bridge rows: ⌊⌊k/2⌋/q⌋ = ⌊k/(2q)⌋ and ⌊⌈k/2⌉/q⌋ = ⌊(k + 1)/(2q)⌋, so the sums of the two folds are F(N, 2q) and F(N + 1, 2q). The closed form of F comes from counting k = 0, …, N. *Where the proof is:* Bow Draw paper, Section 4.2.

**Formulas of the uniqueness proof (odd b)** (K-013). *PROOF.* κ(h) = carry_b(h, h), G(m) = Σ_{h=1..m} (κ(h) − 1). Lemma 1: carry_b(h, h + 1) = κ(h + 1) (t(2h + 1) = t(h)). Lemma 2: E(2m) − 2m = 2·G(m), E(2m + 1) − (2m + 1) = G(m) + G(m + 1). Lemma 3, h = d·b^J + x, 0 ≤ x < b^J: d < r → κ(h) = κ(x), d = r → κ(x) + 1 if x > (b^J − 1)/2, otherwise κ(x), d > r → κ(h) = κ(x) + 1. G((b² − 1)/2) = −r² − 2r, G(b² − 1) = −r, G((b³ − 1)/2) = −2r² − 3r (the smallest value), G((r + 1)·b² − 1) = r², G(b³ − 1) = r·(b² − 1). For m ≥ b³, G(m) ≥ r(b² − 1) − 2r² − 3r − 1 = 4r³ + 2r² − 3r − 1. *Where the proof is:* Bow Draw paper, Section 5.4.

**Counter for base 2** (K-014). *PROOF.* s(j) = number of 1s in the binary form of j, H(m) = Σ_{j=1..m} (2·s(j) − 3). E_2(2m) − 2m = H(m), E_2(2m + 1) − (2m + 1) = H(m) + s(m + 1) − 2. H(1 … 7) = −1, −2, −1, −2, −1, 0, 3. For m ≥ 7, H(m) ≥ 2. For m ≥ 6, D_2(2m + 1) ≥ 1. *Where the proof is:* Bow Draw paper, Section 5.5.

**Arrow of a composite (squarefree m)** (K-015). *PROOF.* m = q₁·q₂·…·q_k squarefree, q_k the largest prime factor, K_m(n) = min_i E_{q_i}(n) (the exponent of m in the product c(1)·…·c(n)). K_m(n) = n ⇔ n = n(q_k). For n < n(q_k), K_m(n) < n, and for n > n(q_k), K_m(n) > n. *Where the proof is:* Bow Draw paper, Section 5.7.

**Largest prime factor without knowing the factors (squarefree m)** (K-018). *PROOF.* If m is squarefree and q_k is its largest prime factor, the only n for which the exponent of the largest power of m dividing the product c(1)·…·c(n) equals n is n(q_k), and q_k = ⌊∛n⌋. *Where the proof is:* Bow Draw paper, Section 5.7.

### C.2 Primality theorem and lemma

**Primality theorem** (K-023). *PROOF, computer-assisted.* For b ≥ 2: b is prime ⇔ V_b(n(b)) = n(b). For composite b, V_b(n(b)) > n(b). Here c(k) = C(k, ⌊k/2⌋), E_p(N) = the exponent of the prime p in the product c(1)·c(2)·…·c(N), V_b(N) = min_{p^a ∥ b} ⌊E_p(N)/a⌋ (the exponent of b in the same product), n(b): b even → b³ + b² + b − 2, b ≡ 1 (mod 6) → b³ + (2b² + 2b − 7)/3, b ≡ 3 (mod 6) → b³ + (2b² + 2b − 6)/3, b ≡ 5 (mod 6) → b³ + (4b² + 5b − 11)/6. *Where the proof is:* Bow Draw paper, Sections 5.4, 5.5.

**Lemma L\*** (K-024). *PROOF, computer-assisted.* If p is prime, a ≥ 2 and N ≥ n(p^a), then E_p(N) ≥ a·(N + 1).

**Carry share in a block** (K-025). *PROOF.* p an odd prime, κ(h) is the number of carries produced in base p when h is folded onto itself. A carry comes out of digit j ⇔ the digit is ≥ (p + 1)/2, or the digit = (p − 1)/2 and a carry came from below. The share of carries is c_j = ½·(1 − 1/p^(j+1)).

**Total carry in a block** (K-026). *PROOF.* In a block of p^L consecutive numbers, the sum of the carries in the lower L digits is exactly (p^L/2)·(L − (1 − p^(−L))/(p − 1)) ≥ (p^L/2)·(L − 1/(p − 1)).

**Block lower bound** (K-027). *PROOF.* E_p(N) ≥ (N/2)·r_j·(T − j − 1/(p − 1)), T = ⌊log_p N⌋, r_j = (p^j − 1)/(p^j + 1). p = 2: E_2(N) ≥ (N/2)·r_j·(T − j) − (N + 1)/2, r_j = 2^(j−1)/(2^(j−1) + 1).

**Closed form of D(p): p ≥ 5, a = 2** (K-030). *PROOF, computer-assisted.* p ≥ 5, a = 2: D(p) = E_p(n(p²)) − 2·(n(p²) + 1) = p⁶/2 − p⁵ + (2/3)p⁴ − p³ + c·p² − (4/3)p − 5/6, c = 1 (p ≡ 1 mod 3), c = 1/3 (p ≡ 2 mod 3). *Where the proof is:* general formula program. Certificate program.

### C.3 Rows of other universes

**Strip rule in another universe** (K-035). *PROOF.* S_p(n) = (p·n)!/(n!)^p. If q is prime and q² > p·n, then v_q(S_p(n)) = ⌊p·n/q⌋ mod p (= ⌊p·r/q⌋, r = n mod q). In the strips the exponent turns as 1, 2, …, p − 1, 0, 1, 2, …: there are p − 1 strips, the p-th strip is absent.

**In another universe too, no wave in the row sum** (K-036). *PROOF.* ln S_p(n) = Σ_{j ≥ 1} c_j·ψ(p·n/j), c_j = 1 (p ∤ j), c_j = 1 − p (p | j). S_p(n) = (p·n)!/(n!)^p.

### C.4 Window laws

**Carry law (the window does not depend on the start)** (K-047). *PROOF.* p an odd prime, 0 ≤ k ≤ m: v_p( core{2m, 2k} ) = 2·( κ(k+1) + κ(k+2) + … + κ(m) ). core{x,y} = c(y+1)·c(y+2)·…·c(x), c(n) = C(n, ⌊n/2⌋), κ(h) = the number of carries produced when the sum h + h is done in base p. *Where the proof is:* Bow Draw paper, Section 5.4.

**Wide shift law (forward and backward)** (K-048). *PROOF.* t = 2·a·p^J, 0 ≤ y ≤ x ≤ 2p^J − 2, r = (p − 1)/2. (i) p odd, no digit r among the base p digits of a: v_p(core{x+t, y+t}) = v_p(core{x,y}) + (x − y)·#{digits of a greater than r}. (ii) p odd, a = r: extra = #{ k ∈ (y, x] : ⌈k/2⌉ > (p^J − 1)/2 }. (iii) p = 2: extra = (x − y)·(number of 1s in the binary form of a). Special case (D27): if all digits of a are smaller than r, the exponent is the same. Proof of (iii): v₂(c(k)) = s₂(⌈k/2⌉) − [k odd]. Since the shift is even, parity is kept and the ones in the binary form add up. *Where the proof is:* Bow Draw paper.

**Band rule (there, not there, there, not there)** (K-049). *CLASSICAL, in my own language.* p an odd prime, p² > k + 1: p | c(k) ⇔ e mod 2p > p, e = k (k even), e = k + 1 (k odd). In this region v_p(c(k)) ∈ {0, 1}.

**Shape table: full families (same arithmetic, different scale)** (K-050). *PROOF.* For m ≥ 1, j ≥ 1, p an odd prime and p² > (j+1)m + 1: v_p(core{(j+1)m, jm}) = m ⇔ for some odd number q (1 ≤ q ≤ j), ⌈((j+1)m + 2)/(q+1)⌉ ≤ p ≤ ⌊(jm + 1)/q⌋. For core{3m, 2m}: every prime with (3m + 2)/2 ≤ p ≤ 2m + 1 is full.

**Vector language: position, velocity, acceleration** (K-053). *CLASSICAL, in my own language.* P(k) = core{k,0}, V(k) = c(k), A(k) = c(k)/c(k−1) (as a prime exponent vector, V(k) − V(k−1)). k even: c(k) = 2·c(k−1), A(k) = vec(2). k odd: c(k)/c(k−1) = k / ((k+1)/2), A(k) = vec(k) − vec((k+1)/2).

**Central number sieve** (K-056). *CLASSICAL, in my own language.* N = 2^q − 1, p₁ = the smallest prime divisor of N: for k < p₁, gcd(N, c(k)) = 1, and gcd(N, c(p₁)) > 1. (The proof is the same for every N > 1.)

**Row product out{}: closed form** (K-057). *PROOF.* R_n = Π_{j=0..n} C(n, j): v_p(R_n) = Σ_{i≥1} ⌊n/pⁱ⌋ · (pⁱ − 1 − (n mod pⁱ)). For n < p², n = q₀·p + s₀, v_p(R_n) = q₀·(p − 1 − s₀). Special: for n = a·p (a < p), v_p(R_n) = a·(p − 1).

**Number of repetition places** (TEK-D29). *PROOF.* p odd, r = (p − 1)/2, t = 2·a·p^J, 0 ≤ a < p^L. Of the p^L shift places: in r^L of them (all digits of a smaller than r), v_p(core{x+t, y+t}) = v_p(core{x,y}). In (p − 1)^L of them (no digit r), the difference is (x − y)·#{digits greater than r}, independent of the inside of the window. In the remaining p^L − (p − 1)^L places a has a digit r.

### C.5 Carry-free last row in the 2^p − 1 universe, N(p)

**N(p) ≥ p + 2** (K-060). *PROOF.* For every integer p ≥ 7, C(p + 2, ⌊(p + 2)/2⌋) < M_p = 2^p − 1. Hence N(p) ≥ p + 2, and 2^(p(p+2)) = (M_p + 1)^(p+2) is written in base M_p as row p + 2 of Pascal's triangle.

**Central coefficient and Catalan** (K-061). *CLASSICAL, in my own language.* Odd p ≥ 7, x = (p + 1)/2: C(2x + 1, x) = (2x + 1)·Cat_x, Cat_x = C(2x, x)/(x + 1). That is, the central coefficient of 2^(p(p+2)) in base M_p is (p + 2)·Cat_((p+1)/2). Result 4: every prime q with (p + 3)/2 < q ≤ p + 2 divides the central coefficient exactly once. If (p + 3)/2 is prime, it does not divide the central coefficient.

**Theorem B1 (characterisation: the threshold sequence p_k)** (K-062). *PROOF.* c(n) = C(n, ⌊n/2⌋), N(p) = max{ n : c(n) < 2^p − 1 }, m_k = min{ m : 2^k·C(2m, m) < 4^m }, p_k = 2·m_k − k − 1. For every p ≥ 7 and k ≥ 2: N(p) − p ≥ k ⇔ p ≥ p_k. Hence N(p) − p = max{ k : p_k ≤ p }, p<sub>k+1</sub> > p_k, N(p) − p does not decrease and grows by exactly 1 at each p_k. p_2 … p_12 = 7, 38, 159, 646, 2601, 10422, 41713, 166876, 667533, 2670166, 10680695.

**Theorem B2 (threshold bounds)** (K-063). *PROOF.* For every k ≥ 2: 4^k/π − 1/4 − 0.07/m_k < m_k < 4^k/π + 3/4 + 1/(36(m_k − 1)). p_k = (2/π)·4^k − k − 3/2 + 2φ_k, −0.07/m_k < φ_k < 1 + 1/(36(m_k − 1)). In particular 2·4^k/π − k − 1.53 < p_k < 2·4^k/π.

**Threshold formula: exact for k ≤ 60 000 (OPEN for all k)** (K-064). *PROOF, computer-assisted.* For 2 ≤ k ≤ 60 000, m_k = ⌈4^k/π − 1/4⌉ and p_k = 2·⌈4^k/π − 1/4⌉ − k − 1. (k = 1: m_1 = 2, p_1 = 2. The formula also gives 2.) With Theorem B1: for 7 ≤ p < p_60001, N(p) − p = max{ k ≤ 60 000 : 2·⌈4^k/π − 1/4⌉ − k − 1 ≤ p }. OPEN for all k.

**Theorem B3 (error band)** (K-065). *PROOF.* h(p) = ½·log₂(πp/2). For every p ≥ 7: h(p) − 1 < N(p) − p ≤ h(p) + E_max, E_max = 2 − h(7) = 0.270574474235… < 0.270575. Equality only at p = 7. If N(p) − p = k ≥ 3, then N(p) − p − h(p) < e(k) = −½·log₂(1 − (π/2)(k + 1.53)/4^k), e(3) < 0.0851, e(4) < 0.0250. Integer form: if p_k ≤ p < 2·4^k/π for some k, then N(p) − p = ⌊h(p)⌋ + 1, otherwise ⌊h(p)⌋. In this window there is an integer between k and k + 2.

**Theorem B4 (ratio of consecutive thresholds)** (K-066). *PROOF.* For every k ≥ 2: 3k − 5 < p<sub>k+1</sub> − 4·p_k < 3k + 6. Hence p<sub>k+1</sub>/p_k > 4 and p<sub>k+1</sub>/p_k → 4. (Approximately: p<sub>k+1</sub>/p_k − 4 ≈ 3πk/(2·4^k).)

**Theorem C (threshold rows are odd and almost fill the base)** (K-067). *PROOF.* k ≥ 3, p = p_k, N = N(p): N = 2·m_k − 1 (odd) and 1 − 1/(N + 1) ≤ c(N)/2^p < c(N)/M_p < 1.

**Lemma 1 (monotonicity) and Lemma 2 (the central coefficient is never 2^q − 1)** (K-068). *PROOF.* Lemma 1: c(0) = c(1) = 1. For n ≥ 1, c(n + 1) > c(n). For every n, c(n + 1) ≤ 2·c(n), with equality exactly when n is odd. Lemma 2: c(n) = 2^q − 1 holds only for n = 0, 1 (c = 1) and n = 3 (c = 3). Hence for n ≥ 4, c(n) < 2^p − 1 ⇔ c(n) < 2^p. Intermediate result: c(n) odd ⇔ n = 2^M − 1. For M ≥ 3, c(2^M − 1) ≡ 3 (mod 8).

**Lemma 3 (parity) and Lemma W (bounds on w(m)²)** (K-069). *CLASSICAL, in my own language.* w(m) = 4^m / C(2m, m). Lemma 3: for every n ≥ 1, 2^n/c(n) = w(⌈n/2⌉), w(m + 1)/w(m) = 2(m + 1)/(2m + 1) > 1. Lemma W: for every m ≥ 1, π(m + 1/4 − 1/(36m + 3)) < w(m)² < π(m + 1/4 + 0.07/m).

### C.6 The FactorX core

**Row rule (r < p²)**. *CLASSICAL, in my own language.* p an odd prime, 0 ≤ r < p², r = q·p + s (0 ≤ s < p): v_p(c(r)) = 1 if q is odd and s ≠ p − 1, = 0 otherwise.

**Closed form (n < p²)**. *PROOF.* p an odd prime, n < p², n = q₀·p + s₀: E(n,p) = v_p(c(0)·c(1)·…·c(n)) = ⌊q₀/2⌋·(p − 1) + [q₀ odd]·min(s₀ + 1, p − 1).

**The p^p event: E(n,p) = p ⇔ n = 3p**. *PROOF.* p ≥ 5 prime. For every n ≥ 0, E(n,p) = p ⇔ n = 3p. (p = 3 takes the value 3 at no n: E(8,3) = 2, E(9,3) = 4, p = 2 becomes 2 only at n = 4.)

**Freezing and the first drop**. *CLASSICAL, in my own language.* p ≤ T prime. For k < p, e_k(p) = E(T,p) (frozen). At k = p, e_p(p) = E(T,p) − 1. (e_k(p) = v_p(c(k + 1)·…·c(T)). That is, for r < p, v_p(c(r)) = 0 and v_p(c(p)) = 1.)

**Prime tracking (when it meets itself, a new one is born)**. *PROOF.* 2 ≤ k ≤ T. k is prime ⇔ among the primes that drop at step k (those dividing c(k)) there is a prime that has not dropped at any earlier step. This prime is k itself and its drop is exactly 1.

**Drop rhythm**. *CLASSICAL, in my own language.* p an odd prime, T < p². For p ≤ k ≤ T, δ_k(p) = v_p(c(k)) = 1 if ⌊k/p⌋ is odd and k mod p ≠ p − 1, = 0 otherwise, e_k(p) = E(T,p) − E(k,p).
**Exhaustion**. *PROOF.* p an odd prime, p ≤ T < p², T = q₀·p + s₀. The last row where p divides c(r): r\* = T (q₀ odd, s₀ ≠ p − 1), r\* = T − 1 (q₀ odd, s₀ = p − 1), r\* = q₀·p − 2 (q₀ even). e_k(p) = 0 ⇔ k ≥ r\*.

**Difference = exponent**. *PROOF.* If (T + 2)/2 ≤ p ≤ k + 1 (p prime), then e_k(p) = T − k.

**Base correlation: aa rows (33 → 11)**. *PROOF.* p ≥ 5, b = p − 1, 1 ≤ a < p − 1. For n = a·p = aa_b, E(aa_b, p) = ⌊a/2⌋·(p − 1) + (a mod 2), that is, two digits in base b: (⌊a/2⌋, a mod 2).

**Base correlation: general ac rows**. *PROOF.* n = ac_b = a·b + c, b = p − 1. a odd, c ≥ a: E = ((a − 1)/2)·b + (c − a + 1). a even, c ≥ a: (a/2)·b. a odd, c < a: ((a − 1)/2)·b. a even, a − 2 ≤ c < a: (a/2)·b. a even, c < a − 2: (a/2)·b − (a − 2 − c), that is, the digits (a/2 − 1, b − (a − 2 − c)).

### C.7 Universe language

**Language of being: every prime after 2 is an xx_(h+h)** (K-072). *CLASSICAL, in my own language.* Every odd number greater than 2 is one being added on top of an even base: 2h + 1 = xx<sub>h+h</sub> = (h + h) + x. Every even number greater than 2 can be split into pairs and cannot be prime. Hence every prime after 2 is an xx<sub>h+h</sub>.

**Theorem 1 (every number is a first pair)** (K-073). *CLASSICAL, in my own language.* For 1 ≤ a ≤ b − 1, aa_b = a·(b + 1). In particular every n ≥ 2 is the first pair of the universe whose base is n − 1 (11<sub>n−1</sub> = n, 10_b = b), and the pairs of the universe of d are written in base d − 1 as 11, 22, 33, …

**Theorem 6 (when the base is one more than a multiple of the number of beings)** (K-076). *CLASSICAL, in my own language.* p prime, b ≥ 2, R_p(b) = 1 + b + … + b^(p−1): R_p(b) ≡ 0 (mod p) if p | b − 1, R_p(b) ≡ 1 (mod p) otherwise.

**Main theorem (divisor structure of all-x)** (K-079). *CLASSICAL, in my own language.* b ≥ 2, p prime. The prime divisors of R_p(b) are exactly these: p itself (if p | b − 1) and the primes q with ord_q(b) = p. These have the form q = m·p + 1 (first pairs of universes whose base is a multiple of p). In particular, if R_L(b) is prime: (1) L = p is prime, (2) p ∤ b − 1, (3) the only prime in sync with p is R_p(b) itself. In addition: p = R_L(b) prime ⇒ L prime, b | p − 1, L | p − 1.

**Theorem 10 (where the Pascal row breaks)** (K-081). *PROOF.* d = b + 1. If d is prime, C(d − 1, j) ≡ (−1)^j (mod d) for every 0 ≤ j ≤ d − 1. If d is composite and r is the smallest prime divisor of d, then C(d − 1, j) ≡ (−1)^j (mod d) holds for j < r and breaks exactly at j = r. Hence: d is prime ⇔ the pattern holds along the whole row.

**Theorem 11 (central cell)** (K-082). *CLASSICAL, in my own language.* p an odd prime: c(p − 1) = C(p − 1, (p − 1)/2) ≡ 1 (mod p) if p ≡ 1 (mod 4), ≡ p − 1 (mod p) if p ≡ 3 (mod 4). The converse is false.

**Theorem 14 (overflow) and Result 14.1** (K-084). *CLASSICAL, in my own language.* Write the base T in binary. If T is even, its form ends with 0, and 11_T = T + 1 is that last 0 becoming 1: no overflow, the result is odd. If T is odd, the last digit is 1. The incoming being is packed with it, an overflow happens and the result is even. Result 14.1: for a prime greater than 2 the base cannot be odd.

**Theorem 16 (tower grouping), Results 16.1, 16.2** (K-086). *CLASSICAL, in my own language.* Let the tower of n go down to a base d. From d to n there are n − d steps of 11. If these steps split into full groups of d (d | n − d, that is, d | n), then n is a scale of d and is not prime. If they split for no 2 ≤ d < n, then n is prime. Result 16.1: it is enough to look only at 2 ≤ d ≤ √n. Result 16.2: it is enough to look only at the prime bases found so far, up to √n.

**Theorem 17 (boundary)** (K-087). *CLASSICAL, in my own language.* Every n ≥ 4 has at least three 0/1 forms: in base 2, 11_(n−1) and 10_n. Every number stands on the boundary of two universes: it is the pair of the previous one (11) and the threshold of its own (10).

**Theorem 18 (a prime never drops to zero in an earlier universe. The base divides)** (K-088). *CLASSICAL, in my own language.* Let p be prime. Every 0/1 form of p other than 10_p ends with 1, and the base of that form divides p − 1: p = Σ b^(eᵢ) (only 0 and 1, last digit 1) ⇒ b | p − 1.

**Theorem 19 (a composite is copies of an earlier 11)** (K-089). *CLASSICAL, in my own language.* For n ≥ 4: n is composite ⇔ in some base b < n − 1, n = aa_b (a ≥ 2), or in some base b < n, n has a 0/1 form ending with 0. The exceptional edges are the square of a prime (100_p) and 6 (110_2).

**Theorem 20 (Threeverse)** (K-090). *CLASSICAL, in my own language.* 11, 101, 111 (3, 5, 7) are three consecutive odd numbers and all three are prime. For n > 3, one of the odd numbers n, n + 2, n + 4 is always a fold in the universe of 3.

**Theorem 21 (shape)** (K-091). *CLASSICAL, in my own language.* If the binary form of n consists of k ≥ 2 equal blocks A, and A is not a single x, then n is a fold: n = a·(1 + 2^L + 2^(2L) + … + 2^((k−1)L)) (L = length of A, a = its value). If A is a single x, then n = 2^k − 1. D66 addition: A [j nothingness] A = A·(2^(L+j) + 1). If A ≥ 2 it is also a fold.

**Upper universe rule** (K-092). *CLASSICAL, in my own language.* If the L-digit all-1 (R_L(b)) splits into equal packets (L composite. In the upper universe 11, 111, … appear), it is a copy: if t | L, then R_L(b) = R_t(b)·R<sub>L/t</sub>(b^t). In a prime all-1, L is prime. For L ≥ 5 the only packing is [h][1][h] → 101.

**Base and number of beings in an all-1 prime** (K-093). *CLASSICAL, in my own language.* p = R_L(b) = 1 + b + … + b^(L−1) prime ⇒ L prime, b | p − 1 and L | p − 1.

**Digit reading and equal spacing** (K-094). *CLASSICAL, partly.* [1][0][0][1] = [1][1] × [1][−1][1] in every universe (b³ + 1 = (b + 1)(b² − b + 1)). If k beings are lined up with equal spacing d, the number is R_k(b^d). For it to be new: k is prime and d is a power of k. Otherwise the number is a fold of a shorter arrangement of the same kind. Proved part: the identity, that equal spacing gives R_k(b^d), and that k must be prime. The part "d must be a power of k" is a count.

**[A][0][A] and [A][1][A]** (K-095). *PROOF, partly.* [A][0][A] = A·(b^(L+1) + 1), [A][1][A] = A·(b^(L+1) + 1) + b^L (L = number of digits of A). [A][0][A] is always a copy (A ≥ 2), [A][1][A] is prime 1.45 times more often than odd numbers of the same length (base 2). Proved part: the two formulas and that [A][0][A] is a copy for A ≥ 2. The 1.45 times frequency is a count (base 2, 131 072 words).

**xx_(L+L) and sync** (K-096). *CLASSICAL, in my own language.* Let L be an odd prime and xx<sub>L+L</sub> = 2L + 1 be prime. 2L + 1 divides 2^L − 1 (in sync with L copies of x) ⇔ the half h = (L − 1)/2 is odd, that is, L ≡ 3 (mod 4). Thesis Result 8.1: p > 3 prime, 2p + 1 prime: 2p + 1 | 2^p − 1 ⇔ p ≡ 3 (mod 4). In this case 2^p − 1 is composite.

**Sieve with counters (channels without division, dials)** (K-097). *CLASSICAL, in my own language.* channel: r_p ← N mod p. One step: r_p ← r_p + 1. If r_p = p then r_p ← 0. A step of ADIM: r_p ← r_p + (ADIM mod p). If r_p ≥ p then r_p ← r_p − p. Fold: r_p = 0 ⇔ p | n. Next fold: K + (p − (K mod p)). Certainty: channels p ≤ K ⇒ for n < K², 'no channel is 0' ⇔ n is prime.

### C.8 Row chain and Riemann's arrow language

**Square root: halve the row (the root of the 2n-th power of a pair is its n-th power)** (K-100). *CLASSICAL, in my own language.* Let b > c(2n). If the base b digits of N are row 2n of Pascal's triangle (N = Σ_j C(2n, j)·b^j = (b + 1)^(2n)), then √N = (b + 1)^n and its base b digits are row n of Pascal's triangle. The proof in one line: (b + 1)^(2n) = ((b + 1)^n)².

**From rows to the factorial: halving** (K-105). *CLASSICAL, in my own language.* Let B(k) = k! / ((k // 2)!)². If k is even, B(k) = c(k). If k is odd, B(k) = c(k)·(k + 1)/2. And k! = B(k) · B(k // 2)² · B(k // 4)⁴ · B(k // 8)⁸ · … (the product stops when k // 2^i ≤ 1).

**From the row straight to a single strip** (K-111). *PROOF.* Let B(y) = ln ( y! / ((y // 2)!)² ). For every x ≥ 1, ψ(x) = Σ_{N ≤ x} a_N · B(x // N). If N is odd, a_N = sign(N). If N = 2^k·m (m odd, k ≥ 1), a_N = 2^(k−1)·sign(m). (sign = dial rule = Möbius sign.)

**Riemann's arrow language: a statement equivalent to where the arrows fall** (K-114). *PROOF.* Θ_arrow(y) = Σ_{p prime, n(p) ≤ y} ln p, t(y) is the positive root of the equation t³ + (2/3)·t² = y. Riemann hypothesis ⇔ for every ε > 0, Θ_arrow(y) − t(y) = O(y^(1/6 + ε)). *Where the proof is:* Bow Draw paper.

**The digit ratio does not depend on the base** (K-148). *CLASSICAL, in my own language.* For every b > 1, log_b|diff(x)| / log_b x = ln|diff(x)| / ln x. (The measured values are the same in bases 2, 10, 12, 28: 0.4106, 0.4754, 0.4444.)

**M_p in octal: leading 1 or 3, the rest 7** (K-160). *CLASSICAL, in my own language.* Let p = 3q + r (0 ≤ r ≤ 2). 2^p − 1 = (2^r − 1)·8^q + (8^q − 1). So M_p in octal: if r = 1 the leading digit is 1, if r = 2 the leading digit is 3, followed by q sevens. If r = 0, only q sevens (p = 3: 7).

### C.9 Square root and reverse-p

**Square-root reverse-p formula and the square row** (K-150). *PROOF, partly.* t = the digits of p reversed (k digits), T = 10^k, n starts from T, m = n·T + t. Window ⌈m²/T²⌉ … ⌊((m + 1)² − 1)/T²⌋, q is the first prime in the window, and if there is none, n grows by one. Square row: for n = T + j the start of the window is n² + 2t + ⌈2·j·t/T + t²/T²⌉, q = n² + 2t + c and √q = n,t…. Proved part: the square row and the window (for every digit string, √q = n,t…). That a prime is found in the window is a count (52 of the 52 Mersenne exponents).

### C.10 Direct consequences of the proved statements

- For b ≥ 2: b is prime ⇔ E_b(n) = V_b(n) at every n ≤ n(b) (Condition Ş2). For composite b, Ş2 breaks at n = n(b) at the latest. (K-032)
- For 2 ≤ a ≤ 12 and p ≥ 5, the leading coefficient of D = E_p(n(p^a)) − a(n(p^a) + 1) is (a − 1)/2·p^(3a). Hence E_p(n(p^a))/(a·n(p^a)) → (3a − 1)/(2a) (p → ∞). For every a ≥ 2, lower half: ratio ≥ ((p − 1)/(p + 1))·(3a − 1 − 1/(p − 1))/(2a). (K-031)
- The number of numbers in a block of p^L that give exactly k carries from the lower L digits: in the universe of 2, C(L, k). For odd p, the weighted triangle built by the two-state rule: a<sub>L+1</sub>(k) = ((p + 1)/2)·a_L(k) + ((p − 1)/2)·b_L(k), b<sub>L+1</sub>(k + 1) = ((p − 1)/2)·a_L(k) + ((p + 1)/2)·b_L(k) (a: no carry out of the top, b: a carry out). Row = a_L + b_L. Its mean is Σ c_j. (K-033)
- For m ≥ 4, Θ_m(y) = Σ_{n_m(p) ≤ y} ln p = θ(⌊(y + 2)/3⌋). In the arrow language Riemann's ½ stays as y^(1/2). (K-041)
- The exponent of the arrow: 3 for m = 2 (n(p) = p³ + O(p²)), 1 for m ≥ 4 (n_m(p) = 3p − 2). (K-045)
- The formula works in the same way for every digit string t: for every q in the window, √q = n,t…. None of its steps uses the fact that t comes from a Mersenne exponent. (K-154)
- If A ≤ B < 2A − 1 (A ≥ 2): for p prime and p > A − 1, v_p( core{2A − 2, B − 1} ) = 2A − 1 − B (window length) ⇔ A ≤ p ≤ B. That is, all the primes in [A, B] are the full family in the upper half of the window. Equivalent form (D48 'first band'): for p > x/2, p is full in core{x,y} ⇔ (x + 2)/2 ≤ p ≤ y + 1. Special case: if p is prime, the exponent of p in core{2p − 2, p − 1} is p − 1. (K-052)
- k even: c(k) − c(k−1) = c(k−1). k odd: c(k) − c(k−1) = C(k−1, (k−1)/2 − 1). The growth of the growth: k even → c(k−2), k odd (k ≥ 5) → C(k−2, (k−5)/2). That is, the growths of the central coefficients, and the growths of their growths, are again numbers of Pascal's triangle. (K-054)
- If the threshold formula breaks at some k ≥ 3, then in the binary form of 1/π, after bit 2k, there comes '01' followed by at least 2k zeros, or '00' followed by at least 2k ones. (Wording in the source: a string of 0s or 1s about 2k bits long, starting at that point, is needed.) (K-070)

## Appendix D. Proof of Theorems 1 and 4

This appendix is Sections 5.4, 5.5 and 5.7 of the published Bow Draw paper (doi:10.5281/zenodo.24451375). The text is as in the paper. The numbers here belong to the paper: the paper's Theorem 1 is the existence and place of the arrow, Theorem 2 is uniqueness and the sign pattern, Theorem 3 is the very bottom, Theorem 4 is squarefree copies (Theorems 1 and 4 of this thesis). (5.1) is the formula of the arrow (Section 4). (3.2) is the digit sum formula: carries_b(x, y) = (s_b(x) + s_b(y) − s_b(x + y))/(b − 1), carries_b(x, y) is the number of carries produced when x and y are added in base b, and s_b(x) is the sum of the digits of x. D_b(n) = E_b(n) − n.

### D.1 Odd bases (Section 5.4 of the paper)

Let b ≥ 3 be odd and r = (b − 1)/2. κ(h) = carries_b(h, h) is the number of carries in the sum h + h. A digit d of h, together with the incoming carry c ∈ {0, 1}, gives a carry exactly when 2d + c ≥ b. This always happens when d > r, never when d < r, and when d = r only if c = 1.

**Lemma 1 (odd rows).** For odd b and h ≥ 0, carries_b(h, h + 1) = κ(h + 1).

*Proof.* Let t(x) be the number of trailing digits of x equal to b − 1. Adding one to x turns these digits into 0 and raises the next digit by one. So s_b(x + 1) = s_b(x) + 1 − (b − 1)·t(x). From (3.2)

```text
carries_b(h, h + 1) − carries_b(h + 1, h + 1)
    = ( s_b(h) − s_b(h + 1) − s_b(2h + 1) + s_b(2h + 2) ) / (b − 1)
    = t(h) − t(2h + 1).
```

It remains to show that t(2h + 1) = t(h). 2h + 1 is computed digit by digit. The added 1 is taken as the carry arriving at position 0. Each of the lowest t(h) digits of h is b − 1 and receives a carry of 1. The result is 2(b − 1) + 1 = 2b − 1. The digit produced is b − 1 and a carry of 1 goes forward. The next digit d of h is not b − 1 and it also receives a carry of 1. The digit produced is 2d + 1 or 2d + 1 − b. The first is odd while b − 1 is even, so the first cannot be b − 1. The second equals b − 1 only if d = b − 1, and this case is excluded. So t(2h + 1) = t(h). ∎

Thus κ_b(2h) = κ(h) and κ_b(2h + 1) = κ(h + 1). Lemma 1 breaks in even bases (Section 6.3).

**Lemma 2.** Let G(m) = Σ_{h=1..m} (κ(h) − 1) and G(0) = 0. Then

```text
E_b(2m) − 2m              = 2·G(m)
E_b(2m + 1) − (2m + 1)    = G(m) + G(m + 1)
```

*Proof.* By Lemma 1, from h = 1 to m, the even rows 2h and the odd rows 2h − 1 each add κ(h). So E_b(2m) = 2(κ(1) + ... + κ(m)). Row 2m + 1 adds κ(m + 1). ∎

So the sign of D_b follows from the sign of G.
**Lemma 3 (block rule).** With 0 ≤ x < b^J and 1 ≤ d ≤ b − 1, let h = d·b^J + x. Then

```text
d < r :   κ(h) = κ(x)
d = r :   κ(h) = κ(x) + 1 if x > (b^J − 1)/2,   otherwise κ(h) = κ(x)
d > r :   κ(h) = κ(x) + 1
```

*Proof.* The lower J digits give the same carries in the sums h + h and x + x. A carry goes out of them exactly when 2x ≥ b^J. The top digit d then gives a carry by the digit rule above. All digits above d are 0, so a carry coming out of d does not create a new carry. ∎

The proof follows G first through the first b³ values of m, then beyond.

**Step 0. For 1 ≤ m ≤ b² − 1, G(m) < 0, G((b² − 1)/2) = −r² − 2r and G(b² − 1) = −r.** For a one-digit h, κ(h) = 1 if h > r, and 0 otherwise. So G goes down by one from h = 1 to r, stays flat up to b − 1, and G(b − 1) = −r. Over a full block of b values, including x = 0, the sum of κ(x) − 1 is −(r + 1). For a two-digit h = d·b + x, Lemma 3 (J = 1) gives three cases. The blocks with d < r repeat this pattern and each lowers G by r + 1. In the block d = r, κ(h) − 1 is −1 for x ≤ r and +1 for x > r. In the blocks with d > r, κ(h) − 1 = κ(x) ≥ 0 and each raises G by r. Up to the middle of the block d = r, G never rises. The middle point is h = r·b + r = (b² − 1)/2, and there

```text
G((b² − 1)/2) = −r − (r − 1)(r + 1) − (r + 1) = −r² − 2r.
```

After that G never goes down, and it ends at the value G(b² − 1) = −r² − r + r·r = −r < 0. So G is negative on the whole range. The sum of κ(x) − 1 over all x from 0 to b² − 1 is G(b² − 1) − 1 = −(r + 1).

**Step 1. For 1 ≤ m ≤ (b³ − 1)/2, G(m) < 0, and the smallest value of G on 1 ≤ m ≤ b³ − 1 is μ = G((b³ − 1)/2) = −2r² − 3r.** Take a three-digit h = d·b² + x. Let B_d = G(d·b² − 1), the value before block d. B_1 = −r, and each block with d < r lowers G by r + 1. So B_d = −r − (d − 1)(r + 1). In such a block G(d·b² + x) = B_d − 1 + G(x). By Step 0 this value is negative and at least B_{r−1} − 1 − r² − 2r = −2r² − 2r + 1 > μ. In the lower half of the block d = r (x ≤ (b² − 1)/2), Lemma 3 again gives κ(h) = κ(x). So G = B_r − 1 + G(x) = −r² − r + G(x), and its smallest value is at x = (b² − 1)/2. Since r·b² + (b² − 1)/2 = (b³ − 1)/2,

```text
μ = G((b³ − 1)/2) = −r² − r − r² − 2r = −2r² − 3r.
```

Steps 2 to 4 show that G stays above μ for the remaining m up to b³ − 1.

**Step 2. On the range (b³ − 1)/2 ≤ m < (r + 1)·b² − 1, G grows by at least 1 at every step.** In the upper half of the block d = r, x > (b² − 1)/2. So x + x gives a carry out of its top digit, κ(x) ≥ 1, and Lemma 3 gives κ(h) = κ(x) + 1 ≥ 2.

**Step 3. G((r + 1)·b² − 1) = r² > 0.** The block d = r adds −(r + 1) + (b² − 1)/2 to the value B_r = −r² − r + 1. With (b² − 1)/2 = 2r² + 2r the total is r².

**Step 4. On the range (r + 1)·b² − 1 ≤ m ≤ b³ − 1, G never goes down, and G(b³ − 1) = r·(b² − 1).** For d > r, κ(h) − 1 = κ(x) ≥ 0. Each of the r blocks adds b² − (r + 1), and r² + r(b² − r − 1) = r(b² − 1).

**Step 5. For m ≥ b³, G(m) ≥ 4r³ + 2r² − 3r − 1 ≥ 2.** Take J ≥ 3 such that b^J ≤ m < b^(J+1), and write m = d·b^J + y with y < b^J. By Lemma 3, for every top digit d', κ(d'·b^J + x) ≥ κ(x). So every full block of length b^J adds at least G(b^J − 1) − 1. The last partial block adds at least G(y) − 1. From this

```text
G(m) ≥ G(b^J − 1) + (d − 1)·(G(b^J − 1) − 1) + G(y) − 1.
```

Induction on J is applied. The assumption is that G(b^J − 1) ≥ r(b² − 1) and G(y) ≥ μ for 1 ≤ y < b^J. For J = 3 this is Steps 1 to 4. In this case the inequality gives G(m) ≥ r(b² − 1) + μ − 1 = 4r³ + 2r² − 3r − 1 > μ. This value is 2 for r = 1 and grows with r. Also G(b^(J+1) − 1) ≥ b·G(b^J − 1) − (b − 1) ≥ r(b² − 1). So the assumption also holds for J + 1. ∎

**Step 6 (existence and place). D_b has a zero, and this zero is n(b) in (5.1).** In the upper half of the block d = r, write the two-digit part as x = (r + 1 + k)·b + y (0 ≤ k ≤ r − 1, 0 ≤ y ≤ 2r). From Lemma 3 with J = 2, G(r·b² + x) = B_r − 1 + G(x) + (x − (b² − 1)/2). By Step 0, G((r + 1)·b − 1) = −r² − r, and each two-digit block with d > r adds r. So G(x) = −r² − r + k·r + max(0, y − r), and

```text
G(r·b² + x) = −2r² − r + 1 + k·(3r + 1) + φ(y),    φ(y) = y + max(0, y − r).
```

For x = r·b + y and y > r the same computation gives G ≤ −2r² − r < 0. So G changes sign at the k and y that satisfy k·(3r + 1) + φ(y) = 2r² + r − 1. Inside a block φ grows by one while y ≤ r, and by two while y > r. From one block to the next G grows by one. With r = 3s + t and t ∈ {0, 1, 2}:

| r | k | y | zero of D_b |
|---|---|---|---|
| 3s (b ≡ 1 mod 6) | 2s | s − 1 | G(m₀) = 0, n = 2m₀ |
| 3s + 1 (b ≡ 3 mod 6) | 2s | 5s + 1 | G(m₁) = −1, G(m₁ + 1) = 1, n = 2m₁ + 1 |
| 3s + 2, s even (b ≡ 5 mod 12) | 2s + 1 | (7s + 4)/2 | G(m₀) = 0, n = 2m₀ |
| 3s + 2, s odd (b ≡ 11 mod 12) | 2s + 1 | (7s + 3)/2 | G(m₁) = −1, G(m₁ + 1) = 1, n = 2m₁ + 1 |

Here m = r·b² + (r + 1 + k)·b + y. In every row n equals (5.1). For example, for b = 6s + 1, 2m₀ = 6s·b² + (10s + 2)·b + 2s − 2 = b³ + (2b² + 2b − 7)/3. In the second and fourth rows φ passes the needed value with a step of 2. So G goes from −1 to 1, and by Lemma 2, D_b(2m₁ + 1) = G(m₁) + G(m₁ + 1) = 0. So for odd b the zero exists and is at n(b). No computer step is needed. I also checked every value of this step numerically for every odd b from 3 to 401 (`tests/check_odd_existence.py`).

**Example.** Three bases show the two kinds of zero.

| b | r, s, t | k, y | m | G around m (counted) | zero of D_b |
|---|---|---|---|---|---|
| 7 | 3, 1, 0 | 2, 0 | m₀ = 3·49 + 6·7 + 0 = 189 | G(188) = −1, G(189) = 0, G(190) = 1 | n = 2·189 = 378 = n(7) |
| 3 | 1, 0, 1 | 0, 1 | m₁ = 1·9 + 2·3 + 1 = 16 | G(16) = −1, G(17) = 1 | n = 2·16 + 1 = 33 = n(3) |
| 11 | 5, 1, 2 | 3, 5 | m₁ = 5·121 + 9·11 + 5 = 709 | G(709) = −1, G(710) = 1 | n = 2·709 + 1 = 1419 = n(11) |

For b = 7 the formula gives G(189) = −2·9 − 3 + 1 + 2·10 + φ(0) = 0. G hits zero exactly, and the arrow falls on an even row. For b = 3 and b = 11, G jumps over zero from −1 to 1, and the arrow falls on the single odd row between the two values. There D_b = G(m₁) + G(m₁ + 1) = 0.

**Conclusion.** G is negative for 1 ≤ m ≤ (b³ − 1)/2. From there it strictly increases up to the positive value r² at (r + 1)·b² − 1, and after that point it is always positive. A strictly increasing sequence takes the value zero at most once and changes sign only once. If G(m₀) = 0, then n = 2m₀ is a zero of D_b. In this case D_b(2m₀ − 1) = G(m₀ − 1) < 0 and D_b(2m₀ + 1) = G(m₀ + 1) > 0. If G changes sign without being zero, that is, if G(m₁) < 0 < G(m₁ + 1), then the only place that can be a zero is n = 2m₁ + 1. At every other n the two terms in Lemma 2 have the same sign. So D_b has at most one zero, D_b is negative before it and positive after it, and by Step 6 this zero exists and is n(b). This proves Theorems 1 and 2 for odd b without a computer step.

For Theorem 3, the values D_b(2m) = 2G(m) and D_b(2m + 1) = G(m) + G(m + 1) are both at least 2μ. Equality holds at 2m = b³ − 1, which is even for odd b. So the smallest value of D_b is 2μ = −(4r² + 6r) = −(b − 1)(b + 2). ∎

### D.2 Base 2 (Section 5.5 of the paper)

Let s(j) be the number of 1s in the binary form of j. By (3.2), carries_2(j, j) = s(j) and carries_2(y, y + 1) = s(y + 1) − 1. Let H(m) = Σ_{j=1..m} (2s(j) − 3). Then

```text
E_2(2m) − 2m              = H(m)
E_2(2m + 1) − (2m + 1)    = H(m) + s(m + 1) − 2
```

The first values are H(1), ..., H(7) = −1, −2, −1, −2, −1, 0, 3. So n = 12 is a zero, and the values at the odd positions D_2(1), D_2(3), ..., D_2(11) are −1, −2, −2, −2, −2, −1. For J ≥ 3 and j = 2^J + x with 0 ≤ x < 2^J, 2s(j) − 3 = 2s(x) − 1. This value is −1 at x = 0 and at least 1 for x ≥ 1. Over a full block H grows by 2^J(J − 1). So H(2^J − 1) ≥ H(7) = 3, and inside the block H stays at least H(2^J − 1) − 1 ≥ 2. Then for m ≥ 7, H(m) ≥ 2, and for m ≥ 6, D_2(2m + 1) ≥ 1. The only zero is n = 12. ∎

### D.3 Squarefree copies (Section 5.7 of the paper)

For a composite m, the natural question uses the exponent of m, not a carry count. Write m = q₁^a₁ ··· q_k^a_k with primes q₁ < ... < q_k. The exponent of m in the product c(1)···c(n), that is, the exponent e of the largest power m^e dividing the product, is

```text
K_m(n) = min_i ⌊ E_{q_i}(n) / a_i ⌋
```

If m is prime, K_m = E_m. If m is composite, K_m and E_m are different functions (Section 6.3).

**Theorem 4 (squarefree m)** (VALID, proof). Let m be squarefree with largest prime factor q_k. Then the equation K_m(n) = n has only one solution: n = n(q_k).

*Proof.* By Theorem 2, for every prime q, E_q(n) − n is negative before n(q) and positive after it. The points n(q) grow with q, because by (5.1), b³ < n(b) < (b + 1)³ for every b ≥ 2. If n < n(q_k), then E_{q_k}(n) < n, hence K_m(n) < n. If n > n(q_k), then n > n(q_i) for every i and all E_{q_i}(n) > n, hence K_m(n) > n. At n = n(q_k), E_{q_k}(n) = n and the other terms are greater than n. ∎

## Appendix E. Proof of Theorem 3

**(⇒)** If b is prime, V_b = E_b and E_b(n(b)) = n(b) (Theorem 1).

**(⇐)** Let b be composite and N = n(b). If I show E_p(N) ≥ a·(N + 1) for every p that divides b exactly p^a times, then V_b(N) ≥ N + 1.

- a = 1: since p < b, N > n(p). By Theorem 1, E_p(N) > N.
- a ≥ 2: since b ≥ p^a, N ≥ n(p^a). The lemma below is enough.

> **Lemma.** If p is prime, a ≥ 2 and N ≥ n(p^a), then E_p(N) ≥ a·(N + 1).

**Step 1: carry share in a block.** Let κ(h) be the number of carries in base p in the sum h + h. For a carry to come out of digit j, the digit must be ≥ (p + 1)/2, or the digit must be (p − 1)/2 with a carry coming from below. Counting all values of the lower L digits, the share of carries is

```
c_j = (p − 1)/(2p) + c_(j−1)/p,   c_(−1) = 0    ⇒    c_j = ½ · (1 − p^(−(j+1)))
```

In a block of p^L consecutive numbers, the sum of the carries in the lower digits is exactly (p^L/2)·(L − (1 − p^(−L))/(p − 1)) ≥ (p^L/2)·(L − 1/(p − 1)).

**Step 2: lower bound.** For odd p, the exponent of p in c(2h) is κ(h), and in c(2h + 1) it is κ(h + 1). So, with M = ⌊N/2⌋ + 1 and B = ⌊M/p^L⌋ full blocks,

```
E_p(N) ≥ 2 · Σ_(h < M) κ(h) ≥ B · p^L · (L − 1/(p − 1)).
```

For p = 2, the exponent of 2 in c(2h) is s_2(h) (the number of binary ones), in c(2h − 1) it is s_2(h) − 1, and E_2(N) ≥ B·L·2^L − ⌊(N + 1)/2⌋.

**Step 3: number of blocks.** Take T = ⌊log_p N⌋ and L = T − j. Since M/p^L ≥ p^j/2, B·p^L ≥ M·r_j. Here r_j = (p^j − 1)/(p^j + 1) for odd p, and r_j = 2^(j−1)/(2^(j−1) + 1) for p = 2.

**Step 4: sufficient condition.** If ½·r_j·(T − j − 1/(p − 1)) ≥ a·(1 + p^(−T)), then E_p(N) ≥ a·(N + 1) (for p = 2 the condition is ½·r_j·(T − j) − ½ ≥ a·(1 + 2^(−T)) + 2^(−T−1)). The left side grows with T and the right side shrinks. Since N ≥ n(p^a) ≥ p^(3a), T ≥ 3a.

**Step 5: p ≥ 11.** For j = 1 and T = 3a the left side is ≥ ½·(10/12)·(3a − 1.1) = 1.25a − 0.458 ≥ a·(1 + 11^(−3a)), for every a ≥ 2. The left side grows with p.

**Step 6: p = 2, 3, 5, 7.** At T = 3a the condition holds from these a onward and grows with a: p = 2: a ≥ 7 (j = 4), p = 3: a ≥ 5 (j = 3), p = 5: a ≥ 3 (j = 2), p = 7: a ≥ 3 (j = 2). In the remaining ten cases the condition holds for T ≥ T0, and the range n(p^a) ≤ N < p^T0 was counted one by one:

| p | a | n(p^a) | T0 | counted N | smallest E_p(N) − a·(N + 1) |
|---|---|---|---|---|---|
| 2 | 2 | 82 | 10 | 942 | 3 |
| 2 | 3 | 582 | 12 | 3 514 | 255 |
| 2 | 4 | 4 366 | 15 | 28 402 | 4 080 |
| 2 | 5 | 33 822 | 17 | 97 250 | 49 073 |
| 2 | 6 | 266 302 | 19 | 257 986 | 523 954 |
| 3 | 2 | 787 | 8 | 5 774 | 143 |
| 3 | 3 | 20 185 | 10 | 38 864 | 11 509 |
| 3 | 4 | 535 867 | 13 | 1 058 456 | 550 371 |
| 5 | 2 | 16 056 | 7 | 62 069 | 4 980 |
| 7 | 2 | 119 280 | 7 | 704 263 | 43 314 |

In all of them the difference is positive. ∎

**The numbers needed for the theorem.** The table above closes the lemma for every N (2 257 520 values in total). For Theorem 3 less is enough: N takes only the values n(b), and the condition of Step 4 is satisfied when ⌊log_p N⌋ ≥ T0. What remains are the bases with n(b) < p^T0 where p^a divides b exactly. There are eleven of them.

| b | p, a | n(b) | E(n(b), p) | a·(n(b) + 1) |
|---|---|---|---|---|
| 4 | 2, 2 | 82 | 169 | 166 |
| 8 | 2, 3 | 582 | 2 005 | 1 749 |
| 16 | 2, 4 | 4 366 | 21 553 | 17 468 |
| 32 | 2, 5 | 33 822 | 218 225 | 169 115 |
| 64 | 2, 6 | 266 302 | 2 121 985 | 1 597 818 |
| 9 | 3, 2 | 787 | 1 719 | 1 576 |
| 18 | 3, 2 | 6 172 | 18 906 | 12 346 |
| 27 | 3, 3 | 20 185 | 72 067 | 60 558 |
| 81 | 3, 4 | 535 867 | 2 693 843 | 2 143 472 |
| 25 | 5, 2 | 16 056 | 37 094 | 32 114 |
| 49 | 7, 2 | 119 280 | 281 876 | 238 562 |

So the part left to the computer in the proof of Theorem 3 is the computation of eleven numbers. Each of them can be computed one by one with the closed sum (Section 4).

## Appendix F. Windows of prime powers: Theorems 12-15

### F.1 Powers of 2

Notation: s(j) is the number of 1s in the binary form of j, S(m) = s(1) + … + s(m). For a ≥ 1, J = 2a + 1 and φ(m) = 2·S(m) − J·m. Δ(n) = E(n, 2) − a·n. Since the number of 2^a in the product of the central coefficients is K(n) = ⌊E(n, 2)/a⌋, we have K(n) < n ⇔ Δ(n) < 0 and K(n) = n ⇔ 0 ≤ Δ(n) ≤ a − 1.

> **Theorem 12 (window of the powers of 2).** Let a ≥ 2.
>
> (i) For 1 ≤ n < 4^(a+1) − 4 the number of 2^a in the product is smaller than n. At n = 4^(a+1) − 4 it is exactly n and E(n, 2) = a·n. The start of the window is α = 4^(a+1) − 4.
>
> (ii) For 0 ≤ n′ ≤ 4^(a+1) − 2, Δ<sub>a</sub>(4^(a+1) + n′) = Δ<sub>a−1</sub>(n′) + 2. That is, the window of 2^a contains a copy of the path of 2^(a−1), shifted by 4^(a+1) rows and raised by 2.

At a = 1 the same formula gives 12: the arrow of 2.

*Proof.*

**Step 1 (half-size counter).** For base 2, E(2m, 2) = 2m + H(m) and E(2m + 1, 2) = 2m + 1 + H(m) + s(m + 1) − 2, with H(m) = 2·S(m) − 3m (Bow Draw paper, Section 5.5). From this

```
Δ(2m) = φ(m),        Δ(2m + 1) = ( φ(m) + φ(m + 1) − 1 ) / 2.
```

For the second: Δ(2m + 1) = φ(m) + s(m + 1) − (J + 1)/2 and φ(m + 1) = φ(m) + 2·s(m + 1) − J.

**Step 2 (symmetry).** For 0 ≤ m ≤ 2^J − 2, φ(m) = φ(2^J − 2 − m). This is because for 0 ≤ j ≤ 2^J − 1, s(j) + s(2^J − 1 − j) = J (in binary the ones and the zeros swap places) and S(2^J − 1) = J·2^(J−1). With m′ = 2^J − 2 − m we get S(m) = J·2^(J−1) − J·(m′ + 1) + S(m′). Substituting gives φ(m) = 2·S(m′) − J·m′.

**Step 3 (half bound).** For 0 ≤ x < 2^k, 2·S(x) ≤ k·(x + 1). Induction on k: at k = 0, S(0) = 0. If x < 2^k the hypothesis is enough. If 2^k ≤ x < 2^(k+1), then S(x) = k·2^(k−1) + (x − 2^k + 1) + S(x − 2^k) ≤ k·2^(k−1) + (1 + k/2)·(x + 1 − 2^k). This is smaller than (k + 1)(x + 1)/2 by 2^k − (x + 1)/2 ≥ 0.

**Step 4 (negative before).** Let 1 ≤ m ≤ 2^(J−1) − 1 and let k be the smallest number with m < 2^k, k ≤ J − 1 and m ≥ 2^(k−1). By Step 3, φ(m) ≤ k·(m + 1) − J·m = k − (J − k)·m. If J − k ≥ 2 then (J − k)·m ≥ 2^k > k. If J − k = 1 then k = J − 1 ≥ 4 and m ≥ 2^(k−1) > k. In both cases φ(m) < 0. For 2^(J−1) − 1 ≤ m ≤ 2^J − 3, Step 2 gives the same result. So for 1 ≤ m ≤ 2^J − 3, φ(m) < 0, and φ(0) = φ(2^J − 2) = 0.

**Step 5 (i).** Even row n = 2m: Δ = φ(m), negative for 1 ≤ m ≤ 2^J − 3. Zero at m = 2^J − 2, that is at n = 2^(J+1) − 4 = 4^(a+1) − 4. Odd row n = 2m + 1 < 4^(a+1) − 4: since m ≤ 2^J − 3, φ(m) ≤ 0 and φ(m + 1) ≤ 0, hence Δ ≤ −½, that is Δ < 0.

**Step 6 (ii).** For 0 ≤ x < 2^J, S(2^J + x) = J·2^(J−1) + (x + 1) + S(x) (the leading digit 1 adds one to every number). From this φ<sub>J</sub>(2^J + x) = 2·S(x) − (J − 2)·x + 2 = φ<sub>J−2</sub>(x) + 2. With the two equalities of Step 1, for even and odd rows we get Δ<sub>a</sub>(2^(J+1) + n′) = Δ<sub>a−1</sub>(n′) + 2. ∎

Consequence: row 4^(a+1) + n′ is a solution of 2^a ⇔ −2 ≤ Δ<sub>a−1</sub>(n′) ≤ a − 3. The end of the window is in F.4 (Theorem 15).

| a | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| α = 4^(a+1) − 4 | 60 | 252 | 1020 | 4092 | 16380 | 65532 | 262140 | 1048572 |
| ω | 75 | 329 | 1339 | 5435 | 21818 | 87353 | 349497 | 1398072 |
| number of solutions | 12 | 11 | 7 | 15 | 21 | 27 | 46 | 56 |

### F.2 Squares of primes

Let p be prime. The number of p² in the product of the central coefficients is K(n) = ⌊E(n, p)/2⌋. With Δ(n) = E(n, p) − 2n, K(n) = n ⇔ Δ(n) ∈ {0, 1}.

> **Theorem 13 (arrow of a prime square).** Let p ≥ 5 be prime and let
>
> α(p) = p⁵ + (2/3)·p⁴ + c₃·p³ + c₂·p² + c₁·p + c₀
>
> where the coefficients are in the table below.
>
> (i) At row α(p) the number of p² in the product equals the row number.
>
> (ii) α(p) is the first row where the number of p² in the product catches up with the row number: for 1 ≤ n < α(p) it falls short.
>
> (iii) There is no other solution. Only when p ≡ 5 (mod 36) is α(p) + 1 also a solution. In all later rows it is in excess.

| p | c₃ | c₂ | c₁ | c₀ | Δ(α − 1), Δ(α), Δ(α + 1), Δ(α + 2) |
|---|---|---|---|---|---|
| p ≡ 1 (mod 6) | 2/3 | 4/3 | 3/2 | −13/6 | −2, 0, 2, 4 |
| p ≡ 5 (mod 36) | 5/6 | 7/9 | 7/6 | −28/9 | −1, 0, 1, 2 |
| p ≡ 17 (mod 36) | 5/6 | 7/9 | 11/9 | −43/18 | −2, 0, 2, 4 |
| p ≡ 29 (mod 36) | 5/6 | 7/9 | 25/18 | −20/9 | −2, 0, 2, 4 |
| p ≡ 11 (mod 60) | 5/6 | 11/15 | 2/3 | −19/10 | −2, 1, 4, 7 |
| p ≡ 23 (mod 60) | 5/6 | 11/15 | 49/60 | −51/20 | −2, 0, 2, 4 |
| p ≡ 47 (mod 60) | 5/6 | 11/15 | 43/60 | −49/20 | −2, 0, 2, 4 |
| p ≡ 59 (mod 60) | 5/6 | 11/15 | 4/5 | −53/30 | −2, 1, 4, 7 |

The classes cover all primes 5 and larger: p ≡ 1 (mod 6). If p ≡ 5 (mod 12), the remainder of p modulo 36 is 5, 17 or 29. If p ≡ 11 (mod 12), the remainder modulo 60 is 11, 23, 47 or 59.

First values: α(5) = 3668, α(7) = 18 710, α(11) = 172 015, α(13) = 392 041, α(17) = 1 479 875, α(19) = 2 568 060.

The proof has two parts: the shape of the path (by hand) and the value of the four rows around the arrow (polynomial certificate).

#### 2.1 Shape of the path

Let b ≥ 5 be odd and r = (b − 1)/2. κ(h) is the number of carries in base b when h is folded onto itself, G(m) = (κ(1) − 1) + … + (κ(m) − 1) is the counter of the Bow Draw paper. Let G₂(m) = (κ(1) − 2) + … + (κ(m) − 2) = G(m) − m. From Lemma 2 of the paper, Δ(2m) = 2·G₂(m) and Δ(2m + 1) = G₂(m) + G₂(m + 1). Abbreviations: σ = (b³ + b² + b + 1)/2, μ = −2r² − 3r (the smallest value of G), m<sub>b</sub> = (b⁵ − 1)/2, m<sub>e</sub> = (r + 1)·b⁴ − 1.

> **Lemma 13.1.** (a) For 1 ≤ m ≤ m<sub>b</sub>, G₂(m) < 0. (b) Between m<sub>b</sub> ≤ m ≤ m<sub>e</sub>, G₂ does not decrease. (c) G₂(m<sub>e</sub>) ≥ 2 and for m > m<sub>e</sub>, G₂(m) ≥ 1.

Said in rows: for 1 ≤ n ≤ b⁵ − 1, Δ(n) < 0. Between b⁵ − 1 ≤ n ≤ 2·m<sub>e</sub>, Δ does not decrease. For n > 2·m<sub>e</sub>, Δ(n) ≥ 2.

*Proof.* What is used: Lemma 3 of the paper (for h = d·b^J + x, κ(h) = κ(x) if d < r, κ(x) + 1 if d > r. If d = r, κ(x) + 1 or κ(x) according to whether x > (b^J − 1)/2 or not) and the sum of the carries in a block of b^J, A_J = J·b^J/2 − (b^J − 1)/(2(b − 1)) (proof of the primality theorem, Step 1). From this the sum of κ − 2 is the same in three-digit and four-digit blocks: −σ. In a three-digit block the sum of κ − 1 is b³ − σ and G(b³ − 1) = b³ − σ + 1 = r(b² − 1).

**Three digits.** For 1 ≤ x < b³, G₂(x) < 0 and G₂(x) ≥ μ − x. By the paper, G(x) ≤ 0 when x ≤ (b³ − 1)/2. When x > (b³ − 1)/2, G does not decrease and G(x) ≤ r(b² − 1) < (b³ − 1)/2 < x.

**Four digits.** Let y = d·b³ + x (0 ≤ x < b³).

- d < r: G₂(y) = −d·σ + G₂(x) ≤ 0.
- d = r: G₂(y) = −r·σ + G(x) − x + max(0, x − (b³ − 1)/2). When x ≤ (b³ − 1)/2 it is negative, and at x = (b³ − 1)/2 it is −r·σ + μ − (b³ − 1)/2. When x > (b³ − 1)/2, −r·σ + G(x) − (b³ − 1)/2 < 0.
- d = r + 1 + k: G₂(y) = −(r + 1)·σ + (b³ − 1)/2 + 1 + k·(b³ − σ) + G(x). Each block adds b³ − σ > 0 and inside a block G(x) ≤ G(b³ − 1). The largest value is at the end: G₂(b⁴ − 1) = 2 − σ < 0.

So for 1 ≤ y < b⁴, G₂(y) < 0, and the smallest value is at y = (b⁴ − 1)/2, namely −r·σ + μ − (b³ − 1)/2.

**Five digits.** Let m = d·b⁴ + y (0 ≤ y < b⁴).

- d < r: G₂(m) = −d·σ + G₂(y) ≤ 0. Negative for m ≥ 1.
- d = r and y ≤ (b⁴ − 1)/2: G₂(m) = −r·σ + G₂(y) < 0. This is (a). The very bottom is at m<sub>b</sub>: M = −2r·σ + μ − (b³ − 1)/2.
- d = r and y > (b⁴ − 1)/2: κ(m) = κ(y) + 1, and since 2y ≥ b⁴, κ(y) ≥ 1. At every step κ(m) − 2 ≥ 0. This is (b). At the end G₂(m<sub>e</sub>) = −(r + 1)·σ + (b⁴ + 3)/2 = Λ, Λ = (b⁵ − 3b⁴ + 7b − 5)/(4(b − 1)), which is 80 at b = 5.
- d > r: κ(m) = κ(y) + 1, hence G₂(d·b⁴ + y) = G₂(d·b⁴ − 1) + G(y) − 1. The block ends increase and G(y) ≥ μ, G₂(m) ≥ Λ + μ − 1.

**Six and more digits.** For J ≥ 5 and m = d·b^J + y, by Lemma 3, κ(m) ≥ κ(y). In every full block of b^J the sum of κ − 2 is at least A_J − 2·b^J ≥ 0. By induction on J, G₂(m) ≥ P + M − 2, where P = G₂(b⁵ − 1) = b⁵/2 − (b⁴ + b³ + b² + b + 1)/2 + 2.

At b = 5, Λ + μ − 1 = 65 and P + M − 2 = 784. Both grow with b. This is (c). ∎

#### 2.2 Four rows

*Polynomial certificate (computer-assisted).* The method is the one the Bow Draw paper uses for even bases. In a class one writes b = M·t + c, N = α(b) is a polynomial in t. For each integer part ⌊x/q⌋ (q = b, b², …) in the closed sum of the carries, a polynomial F(t) is found by interpolation, and the inequality 0 ≤ x − q·F ≤ q − 1 is proved for every t ≥ t₀ by all coefficients being non-negative after t is replaced by t + t₀. When the integer parts are substituted, E(N, b) − 2N becomes a polynomial in t. One sees that it is constant and that its value is the number in the table. The same work is repeated for N − 2, …, N + 2. So that the parity stays fixed, classes are split in two when needed (12t + 1, 12t + 7, 36t + 5, 36t + 17, 36t + 29, 60t + 11, 60t + 59, 120t + 23, 120t + 83, 120t + 47, 120t + 107). Each class has 13 or 17 certificates. Bases smaller than where the certificates start (depending on the class, at most b < 107) were computed directly. There the numbers in the side rows can differ a little from the table (at p = 7, Δ(α − 1) = −1), but Δ(α − 1) < 0 ≤ Δ(α) ≤ 1 and Δ(α + 2) ≥ 2 hold in all of them. Primality is used nowhere: the identities are true as counts of carries for every b in the class. Programs: `kareler_sertifika.py`, `kareler_sertifika_yan.py`.

#### 2.3 Proof of Theorem 13

By Lemma 13.1 the rows with Δ(n) ≥ 0 are all rows after some row n*. After n*, Δ first grows without decreasing, then is always at least 2. By the certificates Δ(α − 1) < 0 ≤ Δ(α) ≤ 1: so n* = α. This is (i) and (ii). Since Δ(α + 2) ≥ 2 and Δ does not decrease, there is no solution after α + 2, α + 1 is a solution only if Δ(α + 1) ≤ 1, that is when p ≡ 5 (mod 36). ∎

Lemma 13.1 is by hand. The part left to the computer is the certificates. The theorem is also true, as a count of carries, for every odd b ≥ 5 in the classes.

### F.3 Powers of 3

In base 3 a digit 2 produces a carry, a 1 passes it on, a 0 extinguishes it. κ(h) is the number of carries in the sum h + h, V(x) = κ(0) + … + κ(x), G<sub>a</sub>(m) = (κ(1) − a) + … + (κ(m) − a) = V(m) − a·m. For Δ(n) = E(n, 3) − a·n, Δ(2m) = 2·G<sub>a</sub>(m) and Δ(2m + 1) = G<sub>a</sub>(m) + G<sub>a</sub>(m + 1). L = 2a.

> **Theorem 14 (window of the powers of 3).** Let a ≥ 1. For 1 ≤ n < 4·9^a − 3 the number of 3^a in the product is smaller than n. At n = 4·9^a − 3 it is exactly n and E(n, 3) = a·n + (a − 1). The start of the window is α = 4·9^a − 3.

At a = 1 the formula gives 33: the arrow of 3.

*Proof.* Let m₀ = 2·3^L − 2, α = 2·m₀ + 1. What has to be shown: for 1 ≤ m ≤ m₀, G<sub>a</sub>(m) < 0, G<sub>a</sub>(m₀) = −1 and G<sub>a</sub>(m₀ + 1) = a. Then Δ < 0 in every row before α and Δ(α) = a − 1.

**Tools.** (1) The sum of the carries in a block of 3^k is A_k = k·3^k/2 − (3^k − 1)/4. In particular A_L − a·3^L = −(3^L − 1)/4 and A<sub>L−1</sub> − a·3^(L−1) = −(3^L − 1)/4. (2) Block rule: for 0 ≤ x < 3^k, κ(3^k + x) = κ(x) + [x > (3^k − 1)/2] and κ(2·3^k + x) = κ(x) + 1. (3) Half bound: for 0 ≤ x < 3^k, V(x) ≤ (k/2)·(x + 1). Induction on k. For leading digit 0, 1 and 2 there are three cases with (2), and in each a gap of at least (x + 1)/2, (3^(k−1) − x′)/2 and 3^(k−1) − (x′ + 1)/2 respectively remains. (4) Complement: if t₁(i) is the number of trailing 1s in the L-digit form of i, then κ(i) + κ(3^L − 1 − i) = L − t₁(i). In the complement 2 and 0 swap places and 1 stays in place. At each digit above the trailing 1s exactly one of the two numbers gives a carry, at the trailing 1s neither does. (5) κ(i) + t₁(i) does not exceed the number of digits of i. (6) Let W(T) = Σ (κ(i) + t₁(i)), i = 0, …, T. For 0 ≤ T < 3^k, W(T) ≤ ((k + 1)/2)·(T + 1). Induction, as in (3).

**Step 1 (numbers with L digits).** For 1 ≤ x < 3^L, G<sub>a</sub>(x) < 0. If x < 3^(L−1), from (3) G<sub>a</sub>(x) ≤ a − ½ − x/2, negative for x ≥ 2a. If x < 2a, all terms κ(h) − a ≤ 0 and the first is −a. If x = 3^(L−1) + x′, G<sub>a</sub>(x) = −(3^L − 1)/4 + G<sub>a</sub>(x′) + max(0, x′ − (3^(L−1) − 1)/2) ≤ −(3^L − 1)/4 + a − ½ < 0. If x = 2·3^(L−1) + x′, G<sub>a</sub>(x) = −3^(L−1) + G<sub>a</sub>(x′) + x′ + 1 ≤ −3^(L−1)/2 + a < 0.

**Step 2 (leading digit 1, lower half).** For 0 ≤ x ≤ (3^L − 1)/2, G<sub>a</sub>(3^L + x) = −(3^L − 1)/4 + G<sub>a</sub>(x) < 0.

**Step 3 (leading digit 1, upper half).** G<sub>a</sub>(2·3^L − 1) = a. For (3^L − 1)/2 < x ≤ 3^L − 2 and T = 3^L − 2 − x, counting backwards from the end with (2) and (4),

```
G<sub>a</sub>(3^L + x) = −1 − (a + 1)·T + W(T).
```

At T = 0, that is at m = m₀, the value is −1. If T < 3^(a+1), by (5) W(T) ≤ (a + 1)·T. If T ≥ 3^(a+1), from (6) W(T) ≤ (a + ½)·(T + 1) ≤ (a + 1)·T. In every case G<sub>a</sub>(3^L + x) ≤ −1. ∎

The end of the window is in F.4 (Theorem 15).

### F.4 The end of the windows

Let q be 2 or 3 and Δ<sub>a</sub>(n) = E(n, q) − a·n, Δ<sub>0</sub>(n) = E(n, q). The solutions are the rows with 0 ≤ Δ<sub>a</sub>(n) ≤ a − 1. The end of the window ω<sub>a</sub> is the last row with Δ<sub>a</sub>(n) ≤ a − 1. The shift length B<sub>a</sub> is 4^(a+1) for q = 2 and 4·9^a for q = 3. For an integer c, L<sub>a</sub>(c) is the last row with Δ<sub>a</sub>(n) ≤ c.

> **Theorem 15 (end of the window).** Let q = 2 or 3 and a ≥ 1.
>
> (i) Nested structure. Δ<sub>a</sub>(B<sub>a</sub> + n′) = Δ<sub>a−1</sub>(n′) + 2. Range: for q = 2, 0 ≤ n′ ≤ 4^(a+1) − 2. For q = 3, 0 ≤ n′ ≤ 2·9^a − 2.
>
> (ii) Tail. For q = 2, Δ<sub>a</sub>(n) ≥ 2·4^a for n ≥ 2·4^(a+1) − 1. For q = 3, Δ<sub>a</sub>(n) ≥ 2a + 2 for n ≥ 6·9^a − 1. Equality is at n = 9^(a+1) − 1.
>
> (iii) Chain. Let a ≥ 2 and c ≤ a, and let Δ<sub>a−1</sub> have a row not exceeding c − 2. Then L<sub>a</sub>(c) = B<sub>a</sub> + L<sub>a−1</sub>(c − 2).
>
> (iv) End. Let b be the smallest i with 4^i ≥ a + 2 for q = 2, and 3·9^i ≥ 2a + 5 for q = 3. Then
>
> ω<sub>a</sub> = B<sub>a</sub> + B<sub>a−1</sub> + … + B<sub>b+1</sub> + L<sub>b</sub>(2b − a − 1).
>
> From this, for q = 2, |ω<sub>a</sub> − 4^(a+2)/3| < (64/3)·(a + 2), and for q = 3, |ω<sub>a</sub> − 9^(a+1)/2| < (27/2)·(2a + 5). In particular ω<sub>a</sub>/4^(a+1) tends to 4/3 (q = 2) and ω<sub>a</sub>/3^(2a+1) tends to 3/2 (q = 3).

The last term is a small count: L<sub>b</sub>(2b − a − 1) is smaller than 2·4^(b+1) for q = 2 and smaller than 6·9^b for q = 3, and 4^b < 4(a + 2), 9^b < 3(2a + 5). The ratio of the length of the window to its start tends to 1/3 for the powers of 2 and to 1/8 for the powers of 3.

#### 4.1 Proof

**(i).** q = 2: this is Theorem 12 (ii). The computation in Step 6 is also valid for a = 1 (φ<sub>1</sub>(m) = 2·S(m) − m = E(2m, 2)). q = 3: let L = 2a. By the block rule in the proof of Theorem 14, for 0 ≤ y < 3^L, κ(2·3^L + y) = κ(y) + 1, and by Step 3, G<sub>a</sub>(2·3^L − 1) = a. Then

```
G_a(2·3^L + y) = a + (κ(0) + 1 − a) + … + (κ(y) + 1 − a) = G_(a−1)(y) + 1.
```

With the equalities Δ(2m) = 2·G(m) and Δ(2m + 1) = G(m) + G(m + 1), for even and odd rows we get Δ<sub>a</sub>(4·9^a + n′) = Δ<sub>a−1</sub>(n′) + 2. In an odd row y + 1 < 3^L is needed, and n′ ≤ 2·9^a − 2 ensures this.

**(ii), q = 2.** Let φ<sub>J</sub>(m) = 2·S(m) − J·m (J any integer). If 2^K ≤ m < 2^(K+1) and m = 2^K + x, then by the computation in Step 6,

```
φ_J(m) = (K − J)·2^K + 2 + φ_(J−2)(x).
```

When J ≤ 1, φ<sub>J</sub>(m) ≥ 2·S(m) − m ≥ m ≥ 0. That φ<sub>J</sub>(m) ≥ −2^J for every m is seen by induction on J: when K ≤ J − 1, since (J − K)·2^K ≤ 2^(J−1), φ<sub>J</sub>(m) ≥ −2^(J−1) + 2 − 2^(J−2). When K ≥ J, φ<sub>J</sub>(m) ≥ 2 − 2^(J−2). Now let J = 2a + 1 and m ≥ 2^(J+1): K ≥ J + 1 and φ<sub>J</sub>(m) ≥ 2^(J+1) + 2 − 2^(J−2) > 2^J. Also φ<sub>J</sub>(2^(J+1) − 1) = 2^(J+1) + J. Hence in the even and odd rows with n ≥ 2^(J+2) − 1 = 2·4^(a+1) − 1, Δ<sub>a</sub>(n) ≥ 2^J = 2·4^a.

**(ii), q = 3.** Let V(x) = κ(0) + … + κ(x) and c<sub>k</sub> = (3^k − 1)/2 (the number written with k ones).

> **Lemma 15.1 (lower bound).** Let k ≥ 1 and 3^(k−1) ≤ x < 3^k. Then 2·V(x) ≥ (k − 2)·x + k + max(0, x − c<sub>k</sub>). Equality holds at x = c<sub>k</sub>.

*Proof.* Induction on k. k = 1: V(1) = 0 and V(2) = 1. Let k ≥ 2 and write x = d·3^(k−1) + x′ (d = 1 or 2, 0 ≤ x′ < 3^(k−1)). If x′ ≥ 1, j is its number of digits and the induction hypothesis gives 2·V(x′) ≥ (j − 2)·x′ + j + max(0, x′ − c<sub>j</sub>), V(0) = 0. For the block sum, 4·A<sub>k−1</sub> = (2k − 3)·3^(k−1) + 1.

When d = 1, V(x) = A<sub>k−1</sub> + V(x′) + max(0, x′ − c<sub>k−1</sub>) and x − c<sub>k</sub> = x′ − c<sub>k−1</sub>. What has to be shown reduces to:

```
c_(k−1) + 1 + 2·V(x′) + max(0, x′ − c_(k−1)) ≥ (k − 2)·x′ + k.
```

When x′ = 0, c<sub>k−1</sub> + 1 ≥ k. When j = k − 1, after substituting the hypothesis, c<sub>k−1</sub> + 2·max(0, x′ − c<sub>k−1</sub>) ≥ x′ remains. It is true. When j = k − 2, 3·c<sub>k−2</sub> + max(0, x′ − c<sub>k−2</sub>) ≥ 2·x′ remains. It is true since x′ ≤ 2·c<sub>k−2</sub>. When j ≤ k − 3, c<sub>k−1</sub> + 1 ≥ (k − j)·(x′ + 1) remains. It is true since x′ + 1 ≤ 3^j and 3^i ≥ 2i + 2 for i = k − 1 − j ≥ 2.

When d = 2, V(x) = (k − 1)·3^(k−1) + V(x′) + x′ + 1 and x − c<sub>k</sub> = c<sub>k−1</sub> + 1 + x′. What has to be shown reduces to:

```
3·(c_(k−1) + 1) + 2·V(x′) ≥ (k − 3)·x′ + k.
```

After substituting the hypothesis, 3·(c<sub>k−1</sub> + 1) ≥ (k − 1 − j)·x′ + (k − j) remains. Since x′ < 3^j the right side is at most (k − 1 − j)·3^j + 1, and the left side is (3/2)·(3^(k−1) + 1).

Equality: for x = c<sub>k</sub>, d = 1 and x′ = c<sub>k−1</sub>. In the case j = k − 1 every step is an equality. ∎

If m ≥ 3^(2a+1), the number of digits of m is k ≥ 2a + 2, and from the lemma G<sub>a</sub>(m) = V(m) − a·m ≥ ((k − 2)/2 − a)·m + k/2 ≥ a + 1. Then in the even and odd rows with n ≥ 6·9^a, Δ<sub>a</sub>(n) ≥ 2a + 2. At n = 6·9^a − 1, Δ<sub>a</sub>(n) = G<sub>a</sub>(3^(L+1) − 1) + G<sub>a</sub>(3^(L+1)). The first term is 3^L − (3^L − 1)/4 + a by (i). Equality is at m = c<sub>2a+2</sub>, that is at n = 9^(a+1) − 1.

**(iii).** Since c ≤ a, by (ii) Δ<sub>a</sub>(n) > c in the rows of the tail. The tail starts where the nested range ends: for q = 2 at B<sub>a</sub> + 4^(a+1) − 1, for q = 3 at B<sub>a</sub> + 2·9^a − 1. In the nested range Δ<sub>a</sub>(B<sub>a</sub> + n′) ≤ c ⇔ Δ<sub>a−1</sub>(n′) ≤ c − 2. If such an n′ exists, the last one is L<sub>a−1</sub>(c − 2), (ii) at level a − 1 says that it lies before the tail of level a − 1, and that tail starts inside the nested range (2·4^a − 1 < 4^(a+1) − 1, 6·9^(a−1) − 1 < 2·9^a − 1). ∎

**(iv).** At a = 1, b = 1 and the statement is ω<sub>1</sub> = L<sub>1</sub>(0). Let a ≥ 2, 1 ≤ b ≤ a − 1. Apply (iii) in turn for i = a − 1, a − 2, …, b: the threshold at level i + 1 is 2(i + 1) − a − 1 and does not exceed i + 1. At level i a row not exceeding 2i − a − 1 is needed. Witness rows:

```
q = 2:  Δ_i(2·(4^i − 1)) = φ_(2i+1)(4^i − 1) = 2i + 1 − 4^i
q = 3:  Δ_i(3^(2i+1) − 1) = 2·G_i(c_(2i+1)) = 2i + 1 − (3^(2i+1) − 1)/2
```

The first does not exceed 2i − a − 1 when 4^i ≥ a + 2, the second when 3·9^i ≥ 2a + 5. Both hold for i ≥ b. The chain stops at level b and the formula follows. L<sub>b</sub>(2b − a − 1) exists, is not negative, and by (ii) is smaller than 2·4^(b+1) for q = 2 and smaller than 6·9^b for q = 3. Sums: 4^(b+2) + … + 4^(a+1) = (4^(a+2) − 4^(b+2))/3 and 4·9^(b+1) + … + 4·9^a = (9^(a+1) − 9^(b+1))/2. So

```
q = 2:  −(16/3)·4^b ≤ ω_a − 4^(a+2)/3 < (8/3)·4^b
q = 3:  −(9/2)·9^b  ≤ ω_a − 9^(a+1)/2 < (3/2)·9^b
```

Since b is the smallest, 4^b < 4(a + 2) and 9^b < 3(2a + 5). ∎

#### 4.2 Values

| a | 2^a: b | threshold | last term | ω | 3^a: b | threshold | last term | ω |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 12 | 12 | 1 | 0 | 33 | 33 |
| 2 | 1 | −1 | 11 | 75 | 1 | −1 | 32 | 356 |
| 3 | 2 | 0 | 73 | 329 | 1 | −2 | 32 | 3272 |
| 4 | 2 | −1 | 59 | 1339 | 1 | −3 | 31 | 29515 |
| 5 | 2 | −2 | 59 | 5435 | 1 | −4 | 30 | 265710 |
| 6 | 2 | −3 | 58 | 21818 | 1 | −5 | 29 | 2391473 |
| 7 | 2 | −4 | 57 | 87353 | 1 | −6 | 28 | 21523348 |
| 8 | 2 | −5 | 57 | 349497 | 1 | −7 | 27 | 193710231 |
| 9 | 2 | −6 | 56 | 1398072 | 1 | −8 | 27 | 1743392187 |
| 10 | 2 | −7 | 55 | 5592375 | 1 | −9 | 26 | 15690529790 |

For a ≤ 10 in base 2 and a ≤ 7 in base 3 these values agree with a direct count. In base 3, a = 8, 9, 10 come from the chain. For large a too the chain gives the end with a small count: the end of the window of 2^60 is a 37-digit number, and its computation is a count of 511 rows at level b = 3. I do not give a closed form for the last term.

### F.5 What remains open, and observations

**Cubes and higher powers of primes 5 and larger.** This was treated after this document in a separate part: Appendix G (a single recursion for every odd base and every power, the place of the window, the formula for cubes). There are 9 solutions for 125 (91 848 … 91 856), 10 solutions for 625, and two solutions for 343 (916 972 and 916 973).

**The last term of the chain.** There is no closed form for L<sub>b</sub>(2b − a − 1). For each a it is a finite count.

## Appendix G. General power: Theorems 16-23

### G.1 Notation

b is an odd base, r = (b − 1)/2. c<sub>J</sub> = (b^J − 1)/2 is the number written in base b with J copies of the digit r. κ(h) is the number of carries in the sum h + h in base b, V(m) = κ(0) + κ(1) + … + κ(m). τ<sub>J</sub> = (b^J − 1)/(2(b − 1)) and A<sub>J</sub> = J·b^J/2 − τ<sub>J</sub>, A<sub>J</sub> is the total of the carries in a block of b^J. t<sub>r</sub>(h) is the number of r digits at the end of h.

Let a be an integer. G<sub>a</sub>(m) = V(m) − a·m and Δ<sub>a</sub>(n) = E(n, b) − a·n. From Lemma 2 of the Bow Draw paper, Δ<sub>a</sub>(2m) = 2·G<sub>a</sub>(m) and Δ<sub>a</sub>(2m + 1) = G<sub>a</sub>(m) + G<sub>a</sub>(m + 1). The number of b^a in the product of the central coefficients is K(n) = ⌊E(n, b)/a⌋. A row n **is a solution** ⇔ K(n) = n ⇔ 0 ≤ Δ<sub>a</sub>(n) ≤ a − 1. The **first catch-up row** n₀ is the first row with Δ<sub>a</sub>(n) ≥ 0: the place where the number first catches up with the row count.

Nothing below uses that b is prime. For every odd base it is true as a statement about the number of carries. If b is prime, K(n) is the number of p^a in the product.

### G.2 A single recursion

> **Theorem 16 (single recursion).** Let b be odd, J ≥ 0, d a digit (0 ≤ d ≤ b − 1) and 0 ≤ y < b^J. Then
>
> V(d·b^J + y) = d·A<sub>J</sub> + [d > r]·(c<sub>J</sub> + (d − r − 1)·b^J) + V(y) + extra,
>
> extra: 0 if d < r, max(0, y − c<sub>J</sub>) if d = r, y + 1 if d > r.

*Proof.* Lemma 3 of the paper: κ(d·b^J + y) is κ(y) if d < r, κ(y) + 1 if d > r. If d = r it is κ(y) + 1 or κ(y) according to whether y > c<sub>J</sub>. On the full blocks with leading digit d′ < d the total is A<sub>J</sub> for d′ < r, A<sub>J</sub> + c<sub>J</sub> for d′ = r (there are c<sub>J</sub> numbers greater than c<sub>J</sub>), and A<sub>J</sub> + b^J for d′ > r. On the last, partial block the total is V(y) + extra. ∎

The power enters this recursion only as −a·m. Writing B<sub>J</sub>(a) = A<sub>J</sub> − a·b^J:

```
d < r:               G_a(d·b^J + y) = d·B_J(a) + G_a(y)
d = r, y ≤ c_J:      G_a(r·b^J + y) = r·B_J(a) + G_a(y)
d = r, y > c_J:      G_a(r·b^J + y) = r·B_J(a) − c_J + G_(a−1)(y)
d > r:               G_a(d·b^J + y) = d·B_J(a) + c_J + (d − r − 1)·b^J + 1 + G_(a−1)(y)
```

How to read it: once the carry of a digit is settled (d > r, or d = r and the upper half), the remaining path is the path of one power lower. The path of b^a is woven from shifted copies of the paths of b^a and b^(a−1). Theorem 12 (ii) and Theorem 15 (i) are the special cases of this for 2 and 3.

### G.3 Two bounds

> **Lemma 16.1 (half bound).** For 0 ≤ x < b^k, 2·V(x) ≤ k·(x + 1).

*Proof.* Induction on k, x = d·P + x′, P = b^(k−1), 0 ≤ x′ < P. Theorem 16 and 2·A<sub>k−1</sub> = (k − 1)·P − 2τ<sub>k−1</sub> are used. The hypothesis is 2·V(x′) ≤ (k − 1)(x′ + 1). d < r: 2·V(x) ≤ (k − 1)(x + 1). d = r: an extra 2·max(0, x′ − c<sub>k−1</sub>) appears. It does not exceed x + 1. d > r: what has to be shown reduces to P·(d − b) + x′ − 2d·τ<sub>k−1</sub> ≤ 0. This is true since d ≤ b − 1 and x′ < P. ∎

> **Lemma 16.2 (lower bound).** Let k ≥ 1 and b^(k−1) ≤ x < b^k. Then 2·V(x) ≥ (k − 2)·x + k + max(0, x − c<sub>k</sub>).

*Proof.* The proof of Lemma 15.1 written for every odd base. k = 1: V(d) = max(0, d − r). k ≥ 2, x = d·P + x′, P = b^(k−1), c = c<sub>k−1</sub>, Q = P − 2τ<sub>k−1</sub>. Three facts are used: Q − 1 = 2(b − 2)·τ<sub>k−1</sub> ≥ c, Q ≥ (P + 1)/2, τ<sub>k−1</sub> = b·τ<sub>k−2</sub> + 1/2. If x′ ≥ 1, j is its number of digits.

For 1 ≤ d ≤ r what has to be shown reduces to this (at d = r one more max(0, x′ − c) is added to the left side):

```
d·Q + 2·V(x′) ≥ (k − 2)·x′ + k.
```

x′ = 0: Q ≥ k. j = k − 1: after putting in the hypothesis, Q − 1 + max(0, x′ − c) ≥ x′ remains (at d = r the max appears twice). It is true from Q − 1 ≥ c. j = k − 2: Q − 2 + max(0, x′ − c<sub>k−2</sub>) ≥ 2·x′ remains. It is true since Q − 2 = 2b(b − 2)·τ<sub>k−2</sub> + b − 3 ≥ 3·c<sub>k−2</sub> and x′ ≤ 2·c<sub>k−2</sub>. j ≤ k − 3: Q ≥ (k − j)(x′ + 1) remains. X′ + 1 ≤ b^j and b^i ≥ 2i + 2 for i = k − 1 − j ≥ 2.

For d > r what has to be shown reduces to this:

```
d·Q + (d − r − 2)·P + 3c + 2 + 2·V(x′) ≥ (k − 3)·x′ + k.
```

d·Q + (d − r − 2)·P ≥ (r + 1)·Q − P ≥ 0. The rest, 3c + 2 + 2·V(x′) ≥ (k − 3)·x′ + k, holds by the hypothesis and x′ < b^j. ∎

### G.4 The place of the window

> **Theorem 17 (place of the window).** Let b be odd and a ≥ 1.
>
> (i) b ≥ 3: for 1 ≤ n ≤ b^(2a+1) − 1, Δ<sub>a</sub>(n) < 0.
>
> (ii) b ≥ 3: for n ≥ 2·b^(2a+1), Δ<sub>a</sub>(n) ≥ 2a + 2. b ≥ 5: for n ≥ (b + 1)·b^(2a), Δ<sub>a</sub>(n) ≥ a.
>
> (iii) Shift. For b^(2a) + 1 ≤ n′ ≤ 2·b^(2a) − 2, Δ<sub>a</sub>((b − 1)·b^(2a) + n′) = Δ<sub>a−1</sub>(n′) − (3/2)·(b^(2a) − 1).
>
> Therefore, for b ≥ 5, all solutions of b^a and its first catch-up row lie in the range b^(2a+1) ≤ n ≤ (b + 1)·b^(2a): the upper half of the block with leading digit r. There the path of b^a is the copy of the path of b^(a−1), shifted by (b − 1)·b^(2a) rows and lowered by (3/2)(b^(2a) − 1).

So the window of b^a is the place where the path of b^(a−1) passes through the height (3/2)(b^(2a) − 1). For b = 3 the window spills over into the next block (Theorems 14 and 15).

*Proof.* (i) First, G<sub>a</sub>(y) < 0 for 1 ≤ y < b^(2a). Let P = b^(2a−1), y = d·P + y′. From Lemma 16.1 (k = 2a − 1), G<sub>a</sub>(y′) ≤ a − 1/2 − y′/2, B<sub>2a−1</sub>(a) = −P/2 − τ<sub>2a−1</sub>. d = 0: negative if y′ ≥ 2a. If 1 ≤ y′ < 2a every term κ(h) − a ≤ 0 and the first is −a. 1 ≤ d < r: at most B<sub>2a−1</sub>(a) + a − 1/2 < 0. d = r: again negative, since max(0, y′ − c<sub>2a−1</sub>) ≤ y′/2. d > r: putting in G<sub>a−1</sub>(y′) = G<sub>a</sub>(y′) + y′ ≤ a − 1 + P/2, the total is at most P·(d/2 − r) − d·τ<sub>2a−1</sub> + a − 1/2 < 0. Now if 1 ≤ m ≤ c<sub>2a+1</sub> and m = d·b^(2a) + y, then d ≤ r, for d = r we have y ≤ c<sub>2a</sub>, and since B<sub>2a</sub>(a) = −τ<sub>2a</sub>, G<sub>a</sub>(m) = −d·τ<sub>2a</sub> + G<sub>a</sub>(y) < 0. Turned into rows, this gives (i).

(ii) If m ≥ b^(2a+1), the number of digits is k ≥ 2a + 2, and from Lemma 16.2, G<sub>a</sub>(m) ≥ ((k − 2)/2 − a)·m + k/2 ≥ a + 1. Let b ≥ 5 and m = d·b^(2a) + y, d ≥ r + 1. From the recursion G<sub>a</sub>(m) = Λ(d) + 1 + G<sub>a−1</sub>(y), Λ(d) = −d·τ<sub>2a</sub> + c<sub>2a</sub> + (d − r − 1)·b^(2a) increases with d and Λ(r + 1) = (b^(2a) − 1)(b − 3)/(4(b − 1)). Lemma 16.2 at level a − 1 gives G<sub>a−1</sub>(y) > −b^(2a−1)/2 for y < b^(2a). The total is at least (b^(2a−1)·(b² − 5b + 2) − b + 3)/(4(b − 1)) + 1. For b ≥ 5 it is greater than a/2.

(iii) The third row of the recursion, J = 2a: r·B<sub>2a</sub>(a) − c<sub>2a</sub> = −(3/4)(b^(2a) − 1). ∎

### G.5 Existence and the jump

> **Theorem 18 (existence).** Let b be odd, a ≥ 1 and n₀ the first catch-up row of b^a.
>
> (i) If a is odd, n₀ is a solution: b^a has at least one solution and the first solution is the row where the number first catches up with the row count.
>
> (ii) If a is even, either n₀ is a solution or the carries jump from a·n − 1 to a·n + a: Δ<sub>a</sub>(n₀ − 1) = −1 and Δ<sub>a</sub>(n₀) = a. The jump happens only at a number that produces a carry in all of its 2a + 1 digits.
>
> (iii) The jump happens: in every base with b ≡ 911 (mod 2520), for a = 4, Δ<sub>4</sub>(n₀ − 1) = −1 and Δ<sub>4</sub>(n₀) = 4. 911 is prime and 911⁴ has no solution at all.

*Proof.* By Theorem 17, b^(2a+1) ≤ n₀ ≤ 2·b^(2a+1). On consecutive rows the difference comes in pairs: Δ(2m + 1) − Δ(2m) = Δ(2m + 2) − Δ(2m + 1) = s, s = κ(m + 1) − a. On the step that climbs to n₀, s > 0, m + 1 = b^(2a+1) is not possible (κ = 0), so m + 1 has at most 2a + 1 digits and s ≤ a + 1. If n₀ = 2m + 1, Δ(2m) is even and negative, at most −2, Δ(n₀) ≤ a − 1. If n₀ = 2m + 2, Δ(2m + 1) ≤ −1 and Δ(n₀) ≤ a, Δ(n₀) is even. If a is odd, Δ(n₀) ≤ a − 1. If a is even, Δ(n₀) = a only when Δ(2m + 1) = −1 and s = a + 1. This is (i) and (ii).

(iii) The first catch-up row in the class, N(b), is a polynomial of degree nine in b. That Δ<sub>4</sub>(N − 1) = −1 and Δ<sub>4</sub>(N) = 4 is proved for every b in the class with a polynomial certificate (computer-assisted; `genel_sertifika.py`). That 911⁴ has no other solution is an exact computation: all rows in the range of Theorem 17 were eliminated by block intervals (`genel.py`), and the neighbourhood of the crossing was counted separately with an independent closed sum. ∎

The bases whose fourth power has no solution are exactly this class (Theorem 23 (iii)). Up to 30 001 there are 12 such bases, and the prime ones are 911, 26 111 and 28 631. The smallest base without a solution in the sixth power is 1031 (prime). Up to 30 001 there are seven bases. The complete list is 30 classes (Theorem 23). For squares (Theorem 13) and for eighth powers up to 30 001 there is no jump.

Every prime has an arrow. Not every prime power has one.

### G.6 Two digits

> **Theorem 19 (two-digit identity).** Let b be odd, h ≥ 0 and 0 ≤ z < b². Then κ(b²·h + z) = κ(z) + κ(h) + [z > c₂]·t<sub>r</sub>(h). From this, with m ≥ 1 and U(m) = t<sub>r</sub>(0) + … + t<sub>r</sub>(m),
>
> G<sub>a</sub>(b²·m + z) = b²·G<sub>a−1</sub>(m − 1) + R,
>
> R = −(a − 1)·b² + c₂·(U(m − 1) − m/(b − 1)) + (z + 1)·κ(m) + G<sub>a</sub>(z) + max(0, z − c₂)·t<sub>r</sub>(m).
>
> For m < b^(2a−1), |R| < (2.5·a + 1)·b².

*Proof.* The lower two digits give κ(z) carries and, if z > c₂, carry one into the third digit. The carried one produces a carry in each of the trailing r digits of the sum h + h + 1 (2r + 1 = b). At the first digit that is not r the situation is the same as in the sum without the carry. This is the digit identity. Summing over blocks gives the path identity. The total of the carries in a block of b² is A₂ = b² − (b + 1)/2, and c₂/(b − 1) = (b + 1)/2. The bound on R: U(m − 1) is the sum, over every j, of the number of values congruent to c<sub>j</sub> modulo b^j, and it differs from m/(b − 1) by less than a + 1/2. The other terms are bounded by κ(m) ≤ 2a − 1 and −a·b² < G<sub>a</sub>(z) < b². ∎

How to read it: when the power goes up by one, the path grows b² times and the rows shift by two digits. If G<sub>a−1</sub>(m − 1) ≥ 2.5·a + 1, G<sub>a</sub> is positive at every number from b²·m to b²·m + b² − 1. If G<sub>a−1</sub>(m − 1) ≤ −(2.5·a + 1), it is negative at all of them. The crossing of b^a is at b² times the place where the path of b^(a−1) is this close to zero.

**Two-digit law (COUNT).** Writing n₀(b^a) = b²·n₀(b^(a−1)) + Q<sub>a</sub>(b), for 1001 ≤ b ≤ 30 001 and 2 ≤ a ≤ 9, 2.2·b² < Q<sub>a</sub>(b) < 2.2·a·b². The top three coefficients are the same for every a:

```
n₀(b^a) = b^(2a+1) + (2/3)·b^(2a) + ((3 + ε)/6)·b^(2a−1) + … ,   ε = b mod 3.
```

**Inheritance.** (Proved for a ≤ 6: Theorem 23 (iv).) The first catch-up row is, according to the class of b, a polynomial of degree 2a + 1. The coefficients of b^(2a+1), …, b³ of this polynomial are the same as the coefficients of b^(2a−1), …, b of the polynomial of the previous power. Each power adds three new coefficients below (b², b, 1) and refines the class. In every power covered by Theorem 23 this is so in all classes.

| a | number of classes (b ≡ ±1 mod 6) | moduli | least common multiple |
|---|---|---|---|
| 1 | 2 | 6 | 6 |
| 2 | 9 | 6, 36, 60 | 180 |
| 3 | 42 | 36, 60, 108, 120, 180, 420, 1260 | 7560 |
| 4 | 188 | 36, 60, 108, …, 5880, 6300 (17 moduli) | 1 587 600 |

The formula is not a number, nor a constant: it is a method that produces two more digits at each power.

### G.7 Cubes

> **Theorem 20 (the arrow of the cube).** Let b ≡ ±1 (mod 6), b ≥ 5, and N(b) = b⁷ + (2/3)·b⁶ + c₅·b⁵ + c₄·b⁴ + c₃·b³ + c₂·b² + c₁·b + c₀, with the coefficients from the table below (42 classes. The class is the remainder of b with respect to the modulus). Then the row N(b) is a solution of b³ and on the previous row the number falls short.

Status: **PROOF**, computer-assisted (in every class Δ<sub>3</sub>(N − 1) < 0 ≤ Δ<sub>3</sub>(N) ≤ 2, 48 polynomial certificates, all passed). That N(b) is the first solution is also **PROOF**, computer-assisted: Theorem 23 (ii), an exact computation for the whole class. Since the path does not increase monotonically for cubes, the route of Lemma 13.1 is not enough here. The proof carries the scan out for the class as a whole.

| remainder | modulus | b⁵ | b⁴ | b³ | b² | b | 1 | Δ before, Δ |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 5/2 | −19/9 | −2, 0 |
| 13 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 41/18 | −26/9 | −1, 0 |
| 25 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 7/3 | −41/18 | −2, 0 |
| 7 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 83/60 | −49/20 | −2, 0 |
| 19 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 22/15 | −43/30 | −1, 2 |
| 31 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 4/3 | −19/10 | −2, 1 |
| 43 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 89/60 | −51/20 | −2, 0 |
| 55 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 7/5 | −13/6 | −3, 0 |
| 5 | 36 | 5/6 | 7/9 | 7/6 | 22/9 | 7/3 | −23/9 | −1, 0 |
| 35 | 60 | 5/6 | 11/15 | 11/15 | 11/15 | 11/15 | −11/6 | −2, 2 |
| 17 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 55/27 | −143/54 | −2, 0 |
| 53 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 37/18 | −98/27 | −1, 0 |
| 89 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 119/54 | −67/27 | −2, 0 |
| 23 | 120 | 5/6 | 11/15 | 49/60 | 6/5 | 2 | −11/4 | −2, 0 |
| 47 | 120 | 5/6 | 11/15 | 43/60 | 11/10 | 31/30 | −151/60 | −3, 0 |
| 83 | 120 | 5/6 | 11/15 | 49/60 | 11/10 | 31/30 | −157/60 | −3, 0 |
| 107 | 120 | 5/6 | 11/15 | 43/60 | 17/15 | 7/4 | −23/6 | −1, 0 |
| 29 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 61/45 | −97/45 | −3, 0 |
| 65 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 58/45 | −20/9 | −3, 0 |
| 101 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 11/9 | −103/45 | −3, 0 |
| 137 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 56/45 | −38/15 | −2, 0 |
| 173 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 121/90 | −79/30 | −2, 0 |
| 11 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 51/70 | −82/35 | −2, 1 |
| 71 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 3/4 | −261/140 | −2, 2 |
| 119 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 79/105 | −53/30 | −2, 2 |
| 131 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 143/210 | −206/105 | −1, 2 |
| 191 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 11/14 | −64/35 | −2, 2 |
| 239 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 43/60 | −757/420 | −2, 2 |
| 251 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 19/28 | −271/140 | −2, 2 |
| 299 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 173/210 | −178/105 | −2, 2 |
| 311 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 163/210 | −286/105 | −3, 0 |
| 371 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 5/7 | −19/10 | −2, 2 |
| 419 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 331/420 | −727/420 | −2, 2 |
| 59 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −682/315 | −2, 1 |
| 179 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −592/315 | −1, 2 |
| 359 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −667/315 | −2, 1 |
| 479 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −577/315 | −1, 2 |
| 599 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −802/315 | −3, 0 |
| 779 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −562/315 | −1, 2 |
| 899 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −787/315 | −3, 0 |
| 1019 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −697/315 | −2, 1 |
| 1199 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −772/315 | −3, 0 |

The last column is Δ<sub>3</sub>(N − 1) and Δ<sub>3</sub>(N). First values: 91 848 for 5³, 916 972 for 7³, 20 814 137 for 11³, 66 255 566 for 13³. The b⁵, b⁴ and b³ columns come from the table of Theorem 13.

For fourth powers there are 188 classes. The table is in the file `programs/proof/genel_kuvvet/sinif_a4.json`. All 207 certificates passed. For 5 ≤ b ≤ 30 001 the formula agrees with the exact computation except for four small bases (5, 7, 17, 19).

### G.8 Leading terms

> **Theorem 21 (leading terms).** Let b ≥ 5 be odd and a ≥ 1. Then |n₀(b^a) − b^(2a+1) − (2/3)·b^(2a)| < 3·b^(2a−1).

The first two coefficients (1 and 2/3) are the same for every power and every base. This part is proved for every a.

*Proof.* For a = 1 from the arrow formula. Let a ≥ 2, P = b^(2a−1), τ = τ<sub>2a−1</sub>, S = (3/2)·P − τ. Let m₀ be the first m with G<sub>a</sub>(m) ≥ 0, n₀ is 2m₀ − 1 or 2m₀. By Theorem 17 (i), m₀ > c<sub>2a+1</sub>. In the upper half of the block with leading digit r, G<sub>a</sub>(r·b^(2a) + y) = G<sub>a−1</sub>(y) − (3/4)(b^(2a) − 1). Write y = d·P + y₁ (0 ≤ y₁ < P). From the recursion

```
d > r:   G_(a−1)(y) = d·S − (b/2)·P + 1/2 + G_(a−2)(y₁)
d = r:   G_(a−1)(y) = r·(P/2 − τ) − (P − 1)/2 + G_(a−2)(y₁)
```

From Lemma 16.1, G<sub>a−2</sub>(y₁) ≤ (3/2)·P + a − 2. From Lemma 16.2, G<sub>a−2</sub>(y₁) > −P/(2b²). Let d⁻ be the first d with d·S + (3/2)·P + a − 2 ≥ (5b/4)·P − 5/4, and d⁺ the first d with d·S − P/(2b²) ≥ (5b/4)·P − 5/4. In the blocks with d < d⁻ and in the block d = r, G<sub>a</sub> is negative. At the first number of the block d⁺ it is not negative. So r·b^(2a) + d⁻·P ≤ m₀ ≤ r·b^(2a) + d⁺·P. Since S lies between (3/2 − 1/(2(b − 1)))·P and (3/2)·P, d⁻ > (5/6)·b − 1.02 and d⁺ < (5/6)·b + 1.4. Since (b − 1)·b^(2a) + (5b/3)·P = b^(2a+1) + (2/3)·b^(2a), the deviation is between −2.04·P − 1 and 2.8·P. For b = 5 and 7 the block d⁺ may not exist. There the upper bound comes from Theorem 17 (ii): n₀ ≤ (b + 1)·b^(2a), the deviation is at most (b/3)·P. ∎

### G.9 Bases that are multiples of 3: a closed form in two variables

> **Theorem 22 (bases that are multiples of 3).** Let b ≡ 3 (mod 6) and a ≥ 1. Then
>
> n₀(b^a) = b^(2a+1) + (2/3)·(b^(2a) + b^(2a−1) + … + b) − 2.
>
> Before this row the number falls short. On this row Δ<sub>a</sub> = a − 1. So n₀ is the first solution.

For b = 3 the formula gives 4·9^a − 3: Theorem 14. In this formula the base and the power are variables together. Here the inheritance is explicit: n₀(b^a) = b²·n₀(b^(a−1)) + (8/3)·b² + (2/3)·b − 2.

The number at the crossing is always written with the same digit: let δ = r + b/3 = (5b − 3)/6 and R = (r, δ, δ, …, δ) (2a copies of δ), n₀ = 2R − 1.

*Proof.* What has to be shown: G<sub>a</sub>(R) = a, G<sub>a</sub>(R − 1) = −1 and G<sub>a</sub>(m) < 0 for 1 ≤ m < R.

**Value.** Let D<sub>j</sub> be the number written with j copies of δ. Since δ > r, the recursion goes down one power at every digit. The level of the j-digit tail is j − a − 1 and B<sub>j</sub>(j − a) = (a − j/2)·b^j − τ<sub>j</sub>. With E = (b^(2a) − 1)/(b − 1),

```
G_(a−1)(D_2a) = Σ_{j=0}^{2a−1} [ δ·B_j(j − a) + c_j + (b/3 − 1)·b^j + 1 ]
              = δ·E/2 + E/2 + (b/3 − 1)·E + a  =  (3/4)·(b − 1)·E + a.
```

(Σ j·b^j = 2a·E − b·E/(b − 1) + 2a/(b − 1) and Σ τ<sub>j</sub> = (E − 2a)/(2(b − 1)) are put in. The last equality uses δ = (5b − 3)/6.) Since (3/4)(b − 1)·E = (3/4)(b^(2a) − 1), G<sub>a</sub>(R) = a. Every one of the 2a + 1 digits of R produces a carry, G<sub>a</sub>(R − 1) = a − (2a + 1 − a) = −1.

**Before.** For m ≤ c<sub>2a+1</sub>, Theorem 17 (i). The remaining numbers are r·b^(2a) + y, c<sub>2a</sub> < y < D<sub>2a</sub>. Let the digit where y first differs from D<sub>2a</sub> be at the j-th power: y = (δ, …, δ, d, y′), d < δ, 0 ≤ y′ < b^j. Z<sub>j</sub> = G<sub>j−a−1</sub>(D<sub>j</sub>) is the contribution of the remaining tail of D<sub>2a</sub>. From Lemma 16.1, for the tail y′, G<sub>j−a−1</sub>(y′) ≤ (a + 1 − j/2)(b^j − 1) + j/2 and G<sub>j−a</sub>(y′) ≤ (a − j/2)(b^j − 1) + j/2. Writing the recursion for D<sub>2a</sub> and for y and subtracting:

```
r < d < δ:   G_(a−1)(D_2a) − a − G_(a−1)(y)  ≥  Z_j − τ_j − j + 1
d ≤ r:       G_(a−1)(D_2a) − a − G_(a−1)(y)  ≥  Z_j − j + 1 + c_j − τ_j
```

Every term of Z<sub>j</sub> is at least 1, and for j ≥ 1 its last term is at least δ·(b^(j−1) − τ<sub>j−1</sub>) ≥ (3/2)·b^(j−1), τ<sub>j</sub> ≤ (3/4)·b^(j−1). So Z<sub>j</sub> > τ<sub>j</sub> + j and both differences are positive. For j = 0, Z₀ = 0 and the difference is 1. So G<sub>a−1</sub>(y) < (3/4)(b^(2a) − 1), and G<sub>a</sub>(r·b^(2a) + y) < 0. ∎

### G.10 An exact computation for the whole class

The exact computation (a scan with block intervals) can be carried out for a whole class instead of a single base: write b = M·t + c and keep t as a symbol. All quantities are polynomials in t. Every comparison is proved "for every t ≥ t₀": the difference polynomial is shifted by t₀ and all its coefficients are seen to have the same sign. A digit is the integer part of a quotient. If the quotient is not a polynomial on the class, the class is split by the required prime. In this way the classes are not searched for. The computation produces them itself. The bases with t < t₀ are checked one by one by exact computation. Program: `programs/proof/simge/simge.py`.

What comes out, for every class: all numbers where G<sub>a</sub> falls near zero. All solution rows. The first catch-up row and the Δ there. All of them as polynomials in b and for every base in the class.

> **Theorem 23 (classes).** The following hold for every odd b ≥ 5, except for the small bases written beside them.
>
> (i) For a = 1, 2, 3, 4, 5, 6 the first catch-up row is, according to the class of b, a polynomial of degree 2a + 1. The numbers of classes and the moduli are in the table.
>
> (ii) For the cube, N(b) of Theorem 20 is the first catch-up row. Since a is odd, it is the first solution. For all bases.
>
> (iii) The bases with no solution at all in the fourth power are exactly those with b ≡ 911 (mod 2520).
>
> (iv) Inheritance: for a = 2, 3, 4, 5, 6 the coefficients of b^(2a+1), …, b³ of every class polynomial are the coefficients of b^(2a−1), …, b of the polynomial of the previous power.

| a | classes (b ≡ ±1 mod 6) | classes (b ≡ 3 mod 6) | moduli | least common multiple | class without solution | small bases that do not fit the formula |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 6 | 6 | none |-|
| 2 | 9 | 1 | 6, 36, 60 | 180 | none |-|
| 3 | 42 | 1 | 6, 36, 60, 108, 120, 180, 420, 1260 | 7 560 | none | 5 |
| 4 | 188 | 1 | 6, 36, …, 6300 (18 moduli) | 1 587 600 | 911 (mod 2520) | 5, 7, 17, 19, 41 |
| 5 | 916 | 1 | 6, 60, …, 138600 (40 moduli) | 2 444 904 000 | none | 5, 7, 11, 13, 17, 19, 23, 41, 43, 49, 77, 103, 125, 479 |
| 6 | 5217 | 1 | 6, 60, …, 1247400 (101 moduli) | 40 047 527 520 000 | 30 classes (mod 180180 and 360360), smallest 1031 | 5, 7, 11, 13, 17, 19, 23, 41, 43, 49, 53, 77, 85, 103, 109, 125, 139, 185, 293, 307, 311, 401, 479, 509, 617, 907, 1507 |

Status: **PROOF**, computer-assisted. For a = 1 the tool produced the arrow formula of the paper by itself, for a = 2 the table of Theorem 13, and for a = 3 the 42 classes of Theorem 20. The bases b ≡ 3 (mod 6) form a single class in every power, and the polynomial that comes out is the formula of Theorem 22.

There is no proof of the inheritance for every a. The obstacle is clear: when the quotient of a digit comes out exact, the digit is decided by the sign of the lower terms, and I cannot show that this sign stays the same in the next power. What is proved for every a: the first two coefficients (Theorem 21) and, for bases that are multiples of 3, all coefficients (Theorem 22).

## Appendix H. The threshold law: Theorem 24

### H.1 Notation

m ≥ 2 is the number of folds, b ≥ 2 the base, a ≥ 1 the threshold. The folding of k into m folds is k = k₀ + k₁ + … + k<sub>m−1</sub>, k<sub>j</sub> = ⌊(k + j)/m⌋. e(k) is the total of the carries produced when these m numbers are added in base b (if b is prime, the number of b in the multinomial central coefficient). E(n) = e(1) + … + e(n) and f(n) = E(n) − a·n. The first catch-up row n₀ is the first n with f(n) ≥ 0.

q and r are the quotient and remainder of 2a by (m − 1): 2a = (m − 1)·q + r. B = b^(q+1), and for n, C = (n + 1)/B.

G(x) = ⌊x⌋(⌊x⌋ − 1)/2 + ⌊x⌋·(x − ⌊x⌋), that is G(x) = ∫₀ˣ ⌊t⌋ dt. Also g(x) = G(x) − (r/2)·x.

> **Theorem 24 (threshold law).** Let m ≥ 2 and a ≥ 1 be fixed. For every sufficiently large b
>
> (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ),
>
> K = 2q·m² + r + 1 (when r ≥ 1), δ = [(r + 2)(m − 1)/(2(b − 1)) + m²/(7b) + (q·m² + 1)/B] / (r/2 + 1).
>
> When r = 0 the lower bound is B: n₀ ≥ B. In particular n₀ / ((r + 1)·b^(q+1)) → 1.

Sufficiently large: b > m, b > K and δ < 1/(2m) (all of these are explicit numbers depending on m and a).

### H.2 Three tools

**Tool 1 (level decomposition).** e(k) = Σ<sub>i≥1</sub> g<sub>i</sub>(k), g<sub>i</sub>(k) = ⌊s/b^i⌋ − max(0, s + m − m·b^i), s = k mod m·b^i. (Lemma 1 in the proof for folding into three. It is the carry passing into the i-th digit.) From this: for k < m·b^i − m, g<sub>i</sub>(k) = ⌊k/b^i⌋. For k < b^i, g<sub>i</sub>(k) = 0.

**Tool 2 (cycle average and remainder).** μ<sub>i</sub> = (m − 1)/2 · (1 − b^(−i)) (Theorem 7: the average over a full cycle). Let H<sub>i</sub>(n) = g<sub>i</sub>(1) + … + g<sub>i</sub>(n) − n·μ<sub>i</sub>. Then

```
−m²·b^i/8 − m²  ≤  H_i(n)  ≤  m²/4.
```

*Proof.* H<sub>i</sub> goes round one cycle in m·b^i and is 0 at the end of the cycle. It is enough to look inside one cycle. Writing P = b^i and x = (s + 1)/P, Σ<sub>t≤s</sub> ⌊t/P⌋ = P·G(x) and P·G(x) = P·(x² − x + {x}(1 − {x}))/2. From this H = (P/2)·(x² − m·x + {x}(1 − {x})) + O(m). The bracket is at most 0 on [0, m]: writing x = J + y it becomes J(J − m) + y(2J − m + 1), and at the ends J(J − m) ≤ 0, (J − m + 1)(J + 1) ≤ 0. It is at least −m²/4 (the minimum of x² − m·x). The max term in the last m steps of the cycle and the O(m) remainders enlarge the bounds to m². ∎

**Tool 3 (the shape of g).** For r ≥ 1: for 0 < x < r + 1, g(x) ≤ −½·min(x, r + 1 − x), g(r + 1) = 0. For x > r + 1, g(x) ≥ (r/2 + 1)·(x − r − 1).

*Proof.* g is piecewise linear. At integers g(j) = j(j − 1 − r)/2. This is 0 at j = 0 and j = r + 1 and negative between them. On [0, 1), g(x) = −r·x/2. The slope on [j, j + 1) is j − r/2: after r + 1 it is at least r/2 + 1 and increasing. ∎

### H.3 The main equality

Let b > m and n < m·B − m. By Tool 1 the levels i ≥ q + 2 give 0 (n < b^(q+2)) and level q + 1 gives exactly ⌊k/B⌋. The other levels are written with Tool 2:

```
E(n) = Σ_{i=1..q} ( n·μ_i + H_i(n) )  +  B·G(C).
```

Since 2a = (m − 1)·q + r, n·q·(m − 1)/2 − a·n = −(r/2)·n. With the deficit D(n) = n·(m − 1)/2 · Σ<sub>i≤q</sub> b^(−i),

```
f(n) = B·G(C) − (r/2)·n − D(n) + Σ_{i≤q} H_i(n)
     = B·g(C) + r/2 − D(n) + Σ_{i≤q} H_i(n).
```

Everything is in this line. The carries give on average q·(m − 1)/2 per row. The r/2 left over to the threshold is completed by level q + 1, B·G(C). G(C) = ∫₀^C ⌊t⌋ dt catches up with (r/2)·C for the first time at C = r + 1: this is the law itself.

### H.4 Proof, r ≥ 1

**First, falling short.** Since D ≥ 0 and H<sub>i</sub> ≤ m²/4, f(n) ≤ B·g(C) + r/2 + q·m²/4. By Tool 3, for 0 < C < r + 1, B·g(C) ≤ −(B/2)·min(C, r + 1 − C) = −½·min(n + 1, (r + 1)·B − n − 1). So f(n) < 0 when K ≤ n + 1 ≤ (r + 1)·B − K. When n + 1 < K, n < b. Then the digit sum of the m folds does not reach b, e(k) = 0 and f(n) = −a·n < 0. So f(n) < 0 for 1 ≤ n ≤ (r + 1)·B − K.

**Then, catching up.** With H<sub>i</sub> ≥ −m²·b^i/8 − m² and D(n) ≤ n·(m − 1)/(2(b − 1)),

```
f(n) ≥ B·g(C) − n·(m − 1)/(2(b − 1)) − m²·b^q/7 − q·m².
```

Let n + 1 = (r + 1)·B·(1 + δ′), δ′ ≤ 1/(2m). From Tool 3, B·g(C) ≥ (r/2 + 1)·(r + 1)·δ′·B ≥ (r/2 + 1)·δ′·B. The negative terms on the right are at most B·[(r + 2)(m − 1)/(2(b − 1)) + m²/(7b) + (q·m² + 1)/B]. At δ′ = δ, f ≥ 0. This n is smaller than m·B − m (r + 1 ≤ m − 1 and δ < 1/(2m)). The main equality holds there. ∎

### H.5 Proof, r = 0

In this case 2a = (m − 1)·q. For m = 2 this is always so. g(C) = G(C) and G is 0 on [0, 1]: the first two terms alone do not give a sign, the decision is in the deficit D.

**C ≤ 1.** With D(n) ≥ n·(m − 1)/(2b) and H<sub>i</sub> ≤ m²/4, f(n) ≤ −n·(m − 1)/(2b) + q·m²/4. This is negative when n > q·m²·b/(2(m − 1)) = N₁.

**n ≤ N₁, q ≥ 2.** The same main equality is written one level lower (q − 1 full levels, the q-th level with B₁ = b^q, n < m·b^q − m). There the amount left over to the threshold is (m − 1)/2 and B₁·G((n + 1)/B₁) ≤ (n + 1)²/(2b^q):

```
f(n) ≤ (n + 1)²/(2b^q) − n·(m − 1)/2 + (q − 1)·m²/4,
```

and this is negative in the range (q − 1)·m²/(m − 1) + 1 < n ≤ (m − 1)·b^q/2 − 1, N₁ is inside this range. Smaller n are smaller than b and f(n) = −a·n.

**n ≤ N₁, q = 1.** Then a = (m − 1)/2, and for n < m·b − m all carries are on the first level: f(n) = (b/2)·(x² − m·x + {x}(1 − {x})) + a, x = (n + 1)/b. For x < 1, f(n) = −(m − 1)·n/2. On [1, m − 1] the bracket is at most −(m − 1). On [m − 1, m) it is (m − 1)({x} − 1), and f is negative for n + 1 < m·b − 1. Since N₁ = m²·b/(2(m − 1)) < m·b − m (m ≥ 3, b large), for n ≥ m·b − 2 the bound C ≤ 1 above applies.

**C > 1.** G(C) = C − 1 and the catch-up computation of section 4 works unchanged: n₀ ≤ B·(1 + δ). On the other hand f(B − 1) < 0 (C = 1). ∎

### H.6 Special cases

| universe | m | 2a = (m − 1)q + r | n₀ ≈ | known exact result |
|---|---|---|---|---|
| folding into two, prime | 2 | q = 2, r = 0 | b³ | Theorem 1: b³ + (2/3)b² + … |
| folding into two, b^a | 2 | q = 2a, r = 0 | b^(2a+1) | Theorems 17, 21 |
| folding into three | 3 | q = a, r = 0 | b^(a+1) | Theorem 8 (a = 1): b² + … |
| four and more folds, a = 1 | ≥ 4 | q = 0, r = 2 | 3b | Theorem 9: 3b − 2 |
| m = 4, a = 2 | 4 | q = 1, r = 1 | 2b² | count: 2b² + 3b + … |
| m = 7, a = 2 | 7 | q = 0, r = 4 | 5b | count: 5b − 2 |

When the threshold goes up by one, 2a goes up by two: either the remainder r goes up by two (the coefficient r + 1 grows), or, when r passes m − 1, q goes up by one and the arrow shifts one digit forward. This is the bond between the universes: all universes are a single cycle and a single row.

## Appendix I. Files

The files published with this thesis (GitHub repository and Zenodo record):

| what | where |
|---|---|
| this thesis | `PRIMES_WHERE_THE_COPIES_LEAVE.pdf`, `.md` (Turkish: `ASALLAR_KOPYALARIN_BIRAKTIGI_YER`) |
| the formula for the next prime, the proof summary, the test results | the `pdf/` and `md/` folders |
| the mini program | `programs/FACTORX_MINI.html` (open it in a browser) |
| the programs behind the computer-assisted proofs | `programs/proof/` |
| the tests, each with its program and raw output | `tests/` (index: `tests/TESTS.md`) |
| the Bow Draw paper | doi:10.5281/zenodo.24451375 |
