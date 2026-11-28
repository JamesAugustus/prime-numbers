# Asal kuvvetlerinin pencereleri: K(n) = ⌊E_q(n)/a⌋, D = K − n. Keşif (küçük kuvvetler, n(q^a)'ya kadar tam tarama).
import numpy as np
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def nb(b):
    if b % 2 == 0: return b**3 + b*b + b - 2
    if b % 6 == 1: return b**3 + (2*b*b + 2*b - 7) // 3
    if b % 6 == 3: return b**3 + (2*b*b + 2*b - 6) // 3
    return b**3 + (4*b*b + 5*b - 11) // 6
def E(N, p):
    k = np.arange(1, N + 1, dtype=np.int64)
    return np.cumsum((ds(k // 2, p) + ds((k + 1) // 2, p) - ds(k, p)) // (p - 1))
for q, a in [(2,2),(2,3),(3,2),(2,4),(5,2),(3,3),(2,5),(7,2),(2,6),(3,4),(11,2),(5,3),(13,2)]:
    b = q**a; N = min(nb(b), 3_000_000)
    D = E(N, q) // a - np.arange(1, N + 1)
    z = np.nonzero(D == 0)[0] + 1; al = int(np.argmax(D >= 0)) + 1; om = int(np.nonzero(D <= 0)[0][-1]) + 1
    ref = q**(2*a + 1) if q > 2 else 2**(2*a + 2)
    print(f"{b:5d} = {q}^{a}: α = {al:8d}  ω = {om:8d}  çözüm {len(z):4d}  ilk {int(z[0]) if len(z) else None}  son {int(z[-1]) if len(z) else None}  q^(2a+1) = {ref:8d}  α/ref = {al/ref:.3f}  ω/ref = {om/ref:.3f}  tarama {N} (n(b) = {nb(b)})  pencerede eksi sayısı {int((D[al-1:om] < 0).sum())}")
