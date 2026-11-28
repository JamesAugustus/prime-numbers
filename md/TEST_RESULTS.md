# Test results

James Augustus · ORCID 0009-0002-7286-7730 · 27 November 2026 All counts and checks. None of them replaces a proof. All were made alongside the proofs.

Predictions were written first, then measured. Predictions that failed are recorded too.

## 1. Primes and the arrow

| | |
|---|---|
| Theorem 1, place and uniqueness | every prime 5 ≤ p < 10¹⁰: 455 052 509 primes. Before and after the arrow |
| of the arrow | for 2 ≤ b ≤ 100. Uniqueness in even bases for b < 2000. |
| Theorem 2, rhythm | odd bases 3 ≤ b ≤ 151, 66 718 575 rows. |
| Theorem 3, primality | 2 ≤ b < 10⁶. The eleven bases the proof needs, one by one. |
| Theorem 6, dials | the 169 dials at p = 1009, 79 661 primes up to 1 018 081. |
| Removing the copies | 168 strips up to 10⁶. Exactly 78 498 remain (π(10⁶)). |
| Theorem 25, counter | first(b) = b ⇔ b prime: folding in two for b ≤ 20 000 (only exception 4), 3, 4, 5, 7 folds for b ≤ 3000. No counterexample. |
| Next prime | 97 → 101, 1000 → 1009, 7919 → 7927 (by the program). |
| Coin-toss comparison | 1000 ≤ x ≤ 10⁷. The dial rule's sign is μ(n), its sum the Mertens M(x): largest \|M(x)\|/√x 0.472. Model: ±1 with equal probability on square-free positions. Forty trials 1.15 … 3.27, none as calm. Prime count: largest \|π(x) − li(x)\|/√x 0.367. Cramér's model (probability 1/ln n), ten trials 0.32 … 0.87. A known phenomenon (Cramér 1936, Granville 1995). Program: tests/08_yazi_tura/model.py |

## 2. Other universes

| | |
|---|---|
| Theorem 7, common growth | at p = 1009, m = 2 … 17: 0.4995, 0.9990, …, 7.9921. |
| Theorem 8, folding in three | 5 ≤ p < 76 005 (7484 primes), n ≤ 2p². For p < 3000, n ≤ p³. |
| Theorem 9, four or more folds | m = 11, 13, 17 for p < 10⁶ (78 498 primes). |
| Theorem 10, arrow language | y ≈ 10⁹ … 10²⁴, eleven points. |
| Theorem 24, threshold law | exponent always q + 1 in 79 cases (2 ≤ m ≤ 9, 1 ≤ a ≤ 6, two bases each), both bounds held in 35 cases (b = 31 … 1009). The deviation shrinks like 1/b. |

## 3. Copies and prime powers

| | |
|---|---|
| Theorem 11, windows | 25 prime powers and 367 copies up to 1000. Exactly three numbers with nested windows: 72, 360, 544 (the three exceptions in the paper). |
| Theorems 12-15 | powers of 2 for a ≤ 10, powers of 3 for a ≤ 7: every step of the proof. |
| Theorem 13, prime squares | 5 ≤ p ≤ 1600 (249 primes): formula, first solution, number of solutions. |
| Theorems 16-18, general power | 33 odd bases, direct count up to 6 000 000, 3 ≤ b ≤ 30 001, a ≤ 9: 135 000 (base, power) pairs. 911⁴ has no solution (also by an independent closed sum). Sixth power: 55 bases without solution up to 400 001, all of them jumps. |
| Theorem 20, cubes | 42 classes, 48 certificates, all passed. Same for every base up to 200 001. |
| Theorem 21, leading terms | 1206 pairs. Largest ratio 1.065 for 5 ≤ b ≤ 6001, a ≤ 9. |
| Theorem 22, bases divisible by 3 | all 8991 pairs. |
| Theorem 23, classes | whole-class exact computation: 2, 9, 42, 188, 916 classes (a = 1 … 5), no unproven class. Inheritance held in every class. Sixth power: 84 of 90 parts closed (still running), no unproven class. |

## 4. Three independent routes

| | |
|---|---|
| Direct count on the GPU | 638 (base, power) pairs, about 1.4·10¹³ rows (RX 9060 XT). |
| Exact computation per base | 135 000 pairs. Every base up to 200 001 for a = 3 and 4. |
| Whole-class exact computation | a = 1 … 5 done. |
| Result | The three routes never disagreed. The only bases that do not follow the class formulas are known small bases below the thresholds. |

Machines: this computer (16 cores + GPU), HP (16 cores), Mac (10 cores).

## 5. Predictions

| | |
|---|---|
| Start of the windows | four of six held. |
| End of the windows | all six held. |
| General power | eight of nine held (failed: I thought the window width does not grow with the base). |

Programs: programs/proof/. Every test with its program and raw output: tests/.

The proofs have not yet been read by an independent reader.

