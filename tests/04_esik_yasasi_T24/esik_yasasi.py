# Eşik yasası: 2a = (m − 1)·q + r (0 ≤ r < m − 1) yazılırsa n₀ ≈ (r + 1)·b^(q + 1).
# Ölçümden önce (aynı oturumda us_yasasi_sonuc.txt'ten okunarak) kurulan yasa; burada iki ayrı tabanda ve daha çok (m, a) için sınanır.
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
out = ["EŞİK YASASI: n₀ ≈ (r + 1)·b^(q + 1), 2a = (m − 1)·q + r (program esik_yasasi.py)", " m   a   q  r    b      n₀              n₀ / ((r+1)·b^(q+1))"]
enk, enb = 9, 0
for m in range(2, 10):
    for a in range(1, 7):
        q, r = divmod(2 * a, m - 1)
        if q + 1 > 4: continue
        for b in ((101, 211) if q + 1 <= 2 else ((31, 41) if q + 1 == 3 else (11, 13))):
            x = n0(m, b, a, int(3 * (r + 1) * b ** (q + 1)) + 50)
            o = x / ((r + 1) * b ** (q + 1)); enk = min(enk, o); enb = max(enb, o)
            out.append(f" {m}  {a:2d}   {q}  {r}  {b:4d}   {x:<14}  {o:.4f}")
out.append(f"oran aralığı: {enk:.4f} … {enb:.4f}")
print("\n".join(out[-12:])); open("esik_yasasi_sonuc.txt", "w").write("\n".join(out) + "\n")
