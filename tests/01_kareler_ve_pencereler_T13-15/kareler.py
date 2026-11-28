# Asal karelerinin penceresi: α(p²) = E(n, p) ≥ 2n olan ilk satır. Büyük p'de kapalı toplamla kaba arama + ince tarama. Tek çekirdek.
import numpy as np, sys
from fractions import Fraction as Fr
out = []
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def F(N, m): Q = (N + 1) // m; return m * Q * (Q - 1) // 2 + Q * (N + 1 - m * Q)
def E_kapali(N, p):                       # kapalı toplam (tezde Bölüm 4)
    e = 0; q = p
    while q <= N + 1: e += F(N, q) - F(N, 2 * q) - F(N + 1, 2 * q); q *= p
    return e
def ince(p, a, n0, adet):                 # n0 + 1 … n0 + adet satırlarında Δ = E − a·n
    k = np.arange(n0 + 1, n0 + adet + 1, dtype=np.int64)
    e = np.cumsum((ds(k // 2, p) + ds((k + 1) // 2, p) - ds(k, p)) // (p - 1)) + E_kapali(n0, p)
    return k, e - a * k
def asallar(m):
    s = np.ones(m + 1, bool); s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]
def pencere(p, a=2):
    adim = p ** (2 * a - 1); n = p ** (2 * a + 1)        # kaba adım p³ (a = 2), başlangıç p⁵
    while E_kapali(n, p) - a * n < 0: n += adim
    bas = n - 3 * adim
    k, D = ince(p, a, bas, 6 * adim)
    assert D[0] < 0 and (D >= 0).any()
    i = int(np.argmax(D >= 0)); al = int(k[i]); coz = [int(v) for v in k[(D >= 0) & (D <= a - 1)]]
    son = np.nonzero(D <= a - 1)[0]; om = int(k[son[-1]])
    assert son[-1] < len(D) - adim                        # pencere ince taramanın içinde kapanıyor
    return al, om, coz, int(D[i])
say("ASAL KARELERİNİN PENCERESİ (Kasım 2026). Tahmin TAHMIN.txt P6. α = E(n, p) ≥ 2n olan ilk satır (p⁵'ten sonra arandı)")
say("     p   p mod 12        α(p²)           ω         çözümler            Δ(α)    (α − p⁵ − (2/3)p⁴)/p³")
V = {}
for p in [q for q in asallar(int(sys.argv[1]) if len(sys.argv) > 1 else 160) if q >= 5]:
    al, om, coz, d = pencere(p); V[p] = al
    say(f"   {p:3d}   {p%12:3d}   {al:16d} {om:16d}   {str(coz) if len(coz) <= 3 else str(len(coz)) + ' çözüm':22s} {d:3d}     {float(Fr(al - p**5) - Fr(2, 3) * p**4) / p**3:.5f}")
# bilinen tam taramalarla karşılaştırma
bil = {5: 3668, 7: 18710, 11: 172015, 13: 392041, 17: 1479875, 19: 2568060, 23: 6633447, 29: 21003686, 31: 29266018}
say("   tam taramayla (p ≤ 31) aynı mı: " + ("evet, 9 / 9" if all(V[p] == v for p, v in bil.items()) else "HAYIR " + str([(p, V[p], v) for p, v in bil.items() if V[p] != v])))
say()
# polinom uydurma: sınıf başına α = p⁵ + (c4 p⁴ + c3 p³ + c2 p² + c1 p + c0); beş bilinmeyen
import itertools
def uydur(ps):
    A = [[Fr(p)**e for e in (4, 3, 2, 1, 0)] for p in ps[:5]]; y = [Fr(V[p] - p**5) for p in ps[:5]]
    n = 5; M = [r + [v] for r, v in zip(A, y)]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i: M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]
for mod in (6, 12, 24):
    say(f"p mod {mod} sınıflarına göre beşinci dereceden polinom (ilk beş asaldan çözülür, kalanlarda sınanır):")
    for c in sorted({p % mod for p in V if p >= 7}):
        ps = [p for p in V if p % mod == c and p >= 7]
        if len(ps) < 6: say(f"   sınıf {c}: yeterli asal yok ({len(ps)})"); continue
        k = uydur(ps); tutan = sum(1 for p in ps[5:] if sum(co * Fr(p)**e for co, e in zip(k, (4, 3, 2, 1, 0))) == V[p] - p**5)
        say(f"   sınıf {c:2d}: α − p⁵ = ({k[0]})p⁴ + ({k[1]})p³ + ({k[2]})p² + ({k[3]})p + ({k[4]});  kalan {len(ps) - 5} asalın {tutan}'inde tam tuttu")
open("kareler_sonuc.txt", "w").write("\n".join(out) + "\n")
