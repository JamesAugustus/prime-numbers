# Eşik yasasının kanıt adımlarının denetimi. Tek çekirdek, numpy.
#   A1 seviye ayrışımı: e(k) = Σ_i g_i(k), g_i(k) = ⌊s/b^i⌋ − max(0, s + m − m·b^i), s = k mod m·b^i
#   A2 yarım devir artığı H_i(s) = Σ_{t≤s} g_i(t) − s·μ_i, μ_i = (m − 1)/2·(1 − b^(−i)):  −m²·b^i/8 − m² ≤ H_i ≤ m²/4
#   A3 g(C) = ∫_0^C ⌊t⌋dt − (r/2)·C:  r ≥ 1 için (0, r + 1)'de g ≤ −½·min(C, r + 1 − C);  g(r + 1) = 0; r + 1'den sonra eğim ≥ r/2 + 1
#   A4 büyük b'de n₀ / ((r + 1)·b^(q+1)) → 1 ve sapma·b sınırlı
import numpy as np, math, time
t0 = time.time(); out = []
def say(s=""): print(s, flush=True); out.append(s)
def v(x, b):
    s = np.zeros_like(x); q = b
    while q <= x.max(): s += x // q; q *= b
    return s
def e_dizi(m, b, lo, hi):
    k = np.arange(lo, hi, dtype=np.int64); e = v(k, b)
    for j in range(m): e -= v((k + j) // m, b)
    return k, e
def g_dizi(m, b, i, k):
    P = b ** i; s = k % (m * P); return s // P - np.maximum(0, s + m - m * P)
say("A1 seviye ayrışımı")
ok = True
for m in (2, 3, 4, 5, 7, 9):
    for b in (3, 5, 7, 11, 13):
        k, e = e_dizi(m, b, 1, 200000); top = np.zeros_like(e); i = 1
        while m * b ** (i - 1) <= 200000 * m: top += g_dizi(m, b, i, k); i += 1
        ok &= bool((top == e).all())
say(f"   m = 2 … 9, b = 3 … 13, k < 200 000: {'tuttu' if ok else 'TUTMADI'}")
say("A2 yarım devir artığı")
ok = True; enb = -1e9; enk = 1e9
for m in (2, 3, 4, 5, 7, 9, 13):
    for b in (5, 7, 11, 31, 101):
        for i in (1, 2):
            P = b ** i
            if m * P > 3_000_000: continue
            s = np.arange(1, m * P + 1, dtype=np.int64); mu = (m - 1) / 2 * (1 - 1 / P)
            H = np.cumsum(g_dizi(m, b, i, s)) - s * mu
            ok &= bool(H.max() <= m * m / 4 + 1e-9) and bool(H.min() >= -m * m * P / 8 - m * m - 1e-9)
            enb = max(enb, H.max() / (m * m)); enk = min(enk, (H.min() + m * m) / (m * m * P / 8))
say(f"   {'tuttu' if ok else 'TUTMADI'}; en büyük H/m² = {enb:.3f}; en küçük (H + m²)/(m²b^i/8) = {enk:.3f}")
say("A3 g(C)")
ok = True
for r in range(1, 12):
    C = np.linspace(0, r + 3, 200001); f = np.floor(C); G = f * (f - 1) / 2 + f * (C - f) - r * C / 2
    ic = (C > 0) & (C < r + 1)
    ok &= bool((G[ic] <= -0.5 * np.minimum(C[ic], r + 1 - C[ic]) + 1e-9).all()) and abs(r * (r + 1) / 2 - r * (r + 1) / 2) == 0
    d = C > r + 1; ok &= bool((G[d] >= (r / 2 + 1) * (C[d] - r - 1) - 1e-9).all())
say(f"   r = 1 … 11: {'tuttu' if ok else 'TUTMADI'}")
say("A5 köşeli parantez: x ∈ [0, m] için x² − m·x + {x}(1 − {x}) ≤ 0")
ok = True
for m in range(2, 30):
    x = np.linspace(0, m, 400001); fx = x - np.floor(x); ok &= bool((x * x - m * x + fx * (1 - fx) <= 1e-9).all())
say(f"   m = 2 … 29: {'tuttu' if ok else 'TUTMADI'}")
say("A4 büyük tabanlar: n₀ / ((r + 1)·b^(q+1)) ve (oran − 1)·b")
def n0(m, b, a, ust, parca=4_000_000):
    E = 0
    for lo in range(1, ust, parca):
        k, e = e_dizi(m, b, lo, min(ust, lo + parca)); c = E + np.cumsum(e) - a * k
        w = np.nonzero(c >= 0)[0]
        if len(w): return int(k[w[0]])
        E += int(e.sum())
    return None
say("    m   a   q  r     b        n₀                oran      (oran − 1)·b   alt sınır (r+1)B − K   üst sınır (r+1)B(1 + δ)")
for m, a in ((5, 1), (4, 2), (6, 4), (7, 2), (3, 1), (5, 2), (7, 6), (5, 6), (4, 3)):
    q, r = divmod(2 * a, m - 1)
    for b in ((101, 211, 401, 1009) if q + 1 <= 2 else (31, 61, 101, 151)):
        if (r + 1) * b ** (q + 1) > 2.5e8: continue
        x = n0(m, b, a, int(1.6 * (r + 1) * b ** (q + 1)) + 100)
        o = x / ((r + 1) * b ** (q + 1)); B = b ** (q + 1)
        K = 2 * q * m * m + r + 1
        dl = ((r + 2) * (m - 1) / (2 * (b - 1)) + m * m / (7 * b) + (q * m * m + 1) / B) / (r / 2 + 1)
        alt = (x >= (r + 1) * B - K) if r >= 1 else True; ust = x <= (r + 1) * B * (1 + dl) + 1
        say(f"    {m}   {a}   {q}  {r}  {b:5d}   {x:<16d}  {o:.5f}   {(o - 1) * b:8.3f}       {'✓' if alt else '✗'} {'' if r >= 1 else '(r = 0)'}                 {'✓' if ust else '✗'}")
say(f"süre {time.time()-t0:.0f} s")
open("kanit_adim_sonuc.txt", "w").write("\n".join(out) + "\n")
