# Teorem 21 (baş terimler) ve Teorem 22 (3'ün katı tabanlar) kanıt adımlarının sayımı. Hafif.
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "genel_kuvvet"))
from genel import Taban
from fractions import Fraction as F
import numpy as np
out = []
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
say("KANIT ADIMLARI: program kanit_adim.py")
say()
say("Teorem 22: b ≡ 3 (mod 6); δ = (5b − 3)/6; R_a = (r, δ, δ, …, δ) (2a tane δ)")
say("    b   a        R_a        G_a(R_a) = a   G_a(R_a − 1) = −1   1 ≤ m < R_a için G_a < 0 (doğrudan)   Z_j ≥ τ_j + j   n₀ = 2R_a − 1 = kapalı biçim")
tum = True
for b in (3, 9, 15, 21, 27, 33, 39, 45, 51, 99):
    T = Taban(b); r = T.r; dl = (5 * b - 3) // 6
    for a in range(1, 6):
        E = (b ** (2 * a) - 1) // (b - 1); R = r * b ** (2 * a) + dl * E
        g1 = T.G(a, R) == a; g2 = T.G(a, R - 1) == -1
        dog = None
        if R <= 12_000_000:
            h = np.arange(0, R, dtype=np.int64); k = (2 * ds(h, b) - ds(2 * h, b)) // (b - 1)
            G = np.cumsum(k - a) + a; dog = bool((G[1:] < 0).all())
        zok = True
        for j in range(1, 2 * a):
            Z = sum(dl * ((a - F(i, 2)) * b ** i - F(b ** i - 1, 2 * (b - 1))) + F(b ** i - 1, 2) + (F(b, 3) - 1) * b ** i + 1 for i in range(j))
            zok &= Z >= F(b ** j - 1, 2 * (b - 1)) + j
            zok &= Z == T.G(j - a - 1, dl * (b ** j - 1) // (b - 1))
        n0 = T.cozumler(a, tam=True)[2][0]; kap = b ** (2 * a + 1) + F(2 * b, 3) * E - 2
        ok = g1 and g2 and (dog is not False) and zok and n0 == 2 * R - 1 == kap; tum &= ok
        say(f"  {b:3d}  {a:2d}  {R:<22d}  {'✓' if g1 else '✗'}              {'✓' if g2 else '✗'}                 {'–' if dog is None else ('✓' if dog else '✗')}                              {'✓' if zok else '✗'}            {'✓' if n0 == 2 * R - 1 == kap else '✗'}")
say(f"  hepsi: {'tuttu' if tum else 'TUTMADI'}")
say()
say("Teorem 21: m₀ = G_a(m) ≥ 0 olan ilk m; n₀ ∈ {2m₀ − 1, 2m₀}; r·b^(2a) + d⁻·P ≤ m₀ ≤ r·b^(2a) + min(d⁺, b)·P; |n₀ − b^(2a+1) − (2/3)b^(2a)| < 3·P")
t21 = True; kac = 0; enb = 0
for b in list(range(5, 400, 2)) + [911, 2521, 30001]:
    T = Taban(b); r = T.r
    for a in range(2, 8):
        P = b ** (2 * a - 1); S = F(3, 2) * P - F(P - 1, 2 * (b - 1))
        dm = math.ceil((F(5 * b, 4) * P - F(5, 4) - F(3, 2) * P - a + 2) / S)
        dp = math.ceil((F(5 * b, 4) * P - F(5, 4) + F(P, 2 * b * b)) / S)
        n0 = T.cozumler(a, tam=True)[2][0]; m0 = (n0 + 1) // 2
        ok = T.G(a, m0) >= 0 and T.G(a, m0 - 1) < 0 and r * b ** (2 * a) + dm * P <= m0 <= r * b ** (2 * a) + min(dp, b) * P
        v = abs(F(n0) - b ** (2 * a + 1) - F(2, 3) * b ** (2 * a)) / P; enb = max(enb, v)
        ok &= v < 3 and dm >= F(5 * b, 6) - F(102, 100) and (b < 9 or dp <= b - 1)
        t21 &= ok; kac += 1
say(f"   {kac} (b, a) çifti: {'tuttu' if t21 else 'TUTMADI'}; en büyük oran {float(enb):.4f}")
open("kanit_adim_sonuc.txt", "w").write("\n".join(out) + "\n")
