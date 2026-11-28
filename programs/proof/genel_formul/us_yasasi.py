# Bütün evrenler tek formülde: m kat, b asal taban, a eşik (kuvvet).
# E_m(n) = Σ_{k≤n} v_b( k! / Π_j ⌊(k+j)/m⌋! ). İlk yetişme satırı n₀: E_m(n) ≥ a·n olan ilk n. Üs yasası: log_b n₀ ≈ 1 + 2a/(m−1).
import math
def v(n, b):
    s = 0; q = b
    while q <= n: s += n // q; q *= b
    return s
def n0(m, b, a, ust):
    E = 0
    for k in range(1, ust):
        E += v(k, b) - sum(v((k + j) // m, b) for j in range(m))
        if E >= a * k: return k
    return None
out = ["ÜS YASASI: log_b n₀ ile 1 + 2a/(m − 1) (program us_yasasi.py)", " m  a   b     n₀          log_b n₀   1 + 2a/(m−1)"]
for m in range(2, 8):
    for a in range(1, 5):
        u = 1 + 2 * a / (m - 1)
        if u > 5.2: continue
        b = 101 if u <= 3.1 else (31 if u <= 4.1 else 11)
        x = n0(m, b, a, int(4 * b ** u) + 50)
        out.append(f" {m}  {a}  {b:4d}  {x:<12}  {math.log(x, b) if x else float('nan'):7.3f}    {u:.3f}")
print("\n".join(out)); open("us_yasasi_sonuc.txt", "w").write("\n".join(out) + "\n")
