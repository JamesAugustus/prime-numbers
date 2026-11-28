# Tests: programs and raw outputs

Each folder holds the test program (`.py`) and the output the program wrote itself (`*_sonuc.txt`, `SONUC.txt`). Summary table: `../pdf/TEST_RESULTS.pdf`. Every program runs alone with `python3`, no internet needed. File names and outputs are in Turkish (sonuc = result).

| folder | what is tested | in the thesis |
|---|---|---|
| `00_tez_dogrulama` | every number in the thesis body, Theorems 1–6 and the rhythm, counted one by one (`tez_dogrula.py`, `kanit_dogrula.py`) | Sections 3–8, Appendix A |
| `01_kareler_ve_pencereler_T13-15` | arrow of prime squares, powers of 3, window ends, polynomial certificates | Theorems 13–15 |
| `02_genel_kuvvet_T16-22` | single recursion, window position, existence (911⁴), two-digit shift, cube classes, leading terms | Theorems 16–22 |
| `03_simgesel_siniflar_T23` | symbolic computation of whole residue classes, a = 1…6; `birlesik_a*.txt` merged result for each power (a = 6: 5 218 classes, none unproved, inheritance in every class; computed with `simge_hizli.py`) | Theorem 23 |
| `04_esik_yasasi_T24` | threshold law 2a = (m − 1)q + r and proof steps | Theorem 24 |
| `05_kopyanin_oku` | the arrow of a copy is the arrow of its largest prime factor | Section 5 |
| `06_kopya_seritleri` | 168 strips up to 10⁶, 78 498 primes remain | Sections 1, 8 |
| `07_evrenler_ortak_artis` | folding into m parts, common increase ½ | Section 7 |
| `08_yazi_tura` | Mertens M(x) and π(x) − li(x) against two random models | Section 1.2 |
