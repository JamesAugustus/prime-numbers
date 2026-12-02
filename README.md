# Primes: the place the copies leave

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730) · November 2026 · version 1.1 · [doi:10.5281/zenodo.24637346](https://doi.org/10.5281/zenodo.24637346)

Primes found directly by folding numbers and counting the carries that spill over. Every prime has an arrow, the path to it is the same rhythm for every prime, a prime is born at its own row with exactly 1, and one formula connects every universe of folding.

This work builds on my published paper: J. Augustus, "Bow Draw", version 1.0 (2026), doi:10.5281/zenodo.24451375.

The theorems and the formulas alone, with every term explained, are in [prime-theorems](https://github.com/JamesAugustus/prime-theorems). The programs that count primes with gears, with my own method for the n-th prime, are in [prime-counting](https://github.com/JamesAugustus/prime-counting).

Türkçe: [`tr/`](tr/)

## Start here

| file | what |
|---|---|
| [`PRIMES_WHERE_THE_COPIES_LEAVE.pdf`](PRIMES_WHERE_THE_COPIES_LEAVE.pdf) | the thesis |
| [`pdf/NEXT_PRIME_FORMULA.pdf`](pdf/NEXT_PRIME_FORMULA.pdf) | the formula for the next prime |
| [`programs/FACTORX_MINI.html`](programs/FACTORX_MINI.html) | the mini program, open it in a browser |

## Contents

| file or folder | what |
|---|---|
| `PRIMES_WHERE_THE_COPIES_LEAVE.pdf`, `.md` | the thesis |
| `pdf/` | the other documents as PDF: the formula for the next prime, the proof summary, the test results |
| `md/` | the same documents as Markdown, with the manifesto and the single formula |
| `programs/FACTORX_MINI.html` | the mini program (FactorX notation, Bow Draw, general formula, counter, single formula) |
| `programs/hesap.js` | the calculation core of the mini program (runs in a browser and in Node) |
| `programs/proof/` | programs behind the computer-assisted proofs |
| `tests/` | every test program with its raw output (see [`tests/TESTS.md`](tests/TESTS.md)) |
| `figures/` | the figures of the thesis |
| `figures/cards/` | the formula cards, eleven cards in English and in Turkish, and a labelled Bow Draw card for every base |
| `manuscripts/` | handwritten working pages with their notation, and the theorems that came out of them |
| `tr/` | the same repository in Turkish (without the tests) |

## Running the proof programs

Python 3 (numpy for some checks). Each folder can be run on its own:

| program | checks |
|---|---|
| `programs/proof/genel_kuvvet/genel.py` | exact computation for every odd base and every power (used by the others) |
| `programs/proof/simge/simge.py A` | the whole-class exact computation for power A (Theorem 23). `birlestir.py A` merges and checks inheritance |
| `programs/proof/simge/simge_hizli.py A M C` | the same computation, faster (gmpy2) and able to resume from where it stopped; used for a = 6. Checked: at a = 4 all 189 classes are identical to `simge.py` |
| `programs/proof/genel_kuvvet/genel_sertifika.py A` | polynomial certificates for cubes and fourth powers (needs the class table `sinif_aA.json`) |
| `programs/proof/pencere_kuvvet/kareler_sertifika.py` | certificates for the arrow of a prime square (Theorem 13) |
| `programs/proof/genel_formul/kanit_adim.py` | every step of the threshold law (Theorem 24) |
| `programs/proof/gpu/gpu_pencere.c` | direct counting on a GPU (Vulkan): `glslc -O --target-env=vulkan1.2 pencere.comp -o pencere.spv && gcc -O2 gpu_pencere.c -lvulkan -o gpu_pencere` |

Program comments and outputs are in Turkish.

## License

Programs: MIT License (see `LICENSE`). Copyright (c) 2026 James Augustus.

Handwritten pages, theorems and formula cards (`manuscripts/`, `figures/cards/`) are under the Creative Commons Attribution 4.0 International License. Use them, keep the name.

## Status

The whole-class computation is complete for a ≤ 6. In the sixth power there are 5 218 classes, none unproved, and the inheritance holds in every class (version 1.1, 29 November 2026). The proofs have not yet been read by an independent reader. These results were not found in the sources I read. They may be known. If earlier sources are shown to me, I will be glad to add them.
