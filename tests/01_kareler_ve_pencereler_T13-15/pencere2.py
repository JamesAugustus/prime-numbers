# 2'nin kuvvetlerinin penceresi: kanıt adımlarının denetimi (P1 – P4) ve çözüm kümeleri. Tek çekirdek, hafif.
import numpy as np
out = []
def say(s=""): print(s); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def E2(N):
    k = np.arange(1, N + 1, dtype=np.int64)
    return np.cumsum(ds(k // 2, 2) + ds((k + 1) // 2, 2) - ds(k, 2))
say("2'NİN KUVVETLERİNİN PENCERESİ: KANIT ADIMLARININ DENETİMİ (Kasım 2026). Tahminler TAHMIN.txt P1 – P4")
say()
boz = dict(delta=0, p1=0, p2=0, p3=0, p4=0, alfa=0)
for a in range(1, 10):
    J = 2 * a + 1; M = 2 ** (J + 1) + 2 ** J                       # m aralığı: 0 … 3·2^J
    m = np.arange(0, M + 1, dtype=np.int64); S = np.cumsum(ds(m, 2)); phi = 2 * S - J * m
    E = E2(2 * M + 1); n = np.arange(1, 2 * M + 2, dtype=np.int64); D = E - a * n
    boz["delta"] += int(np.sum(D[1::2] != phi[1:M + 1]))                                   # Δ(2m) = φ(m), m = 1..M
    boz["delta"] += int(np.sum(2 * D[0::2] != phi[:M + 1] + np.append(phi[1:M + 1], 2 * S[M] + 2 * bin(M + 1).count("1") - J * (M + 1)) - 1))   # Δ(2m+1)
    T = 2 ** J - 2
    boz["p1"] += int(np.sum(phi[:T + 1] != phi[T::-1][:T + 1]))
    boz["p3"] += int((phi[1:T] >= 0).sum()) + int(phi[T] != 0)
    if a >= 2:
        x = np.arange(0, 2 ** J, dtype=np.int64); phix = 2 * np.cumsum(ds(x, 2)) - (J - 2) * x
        boz["p4"] += int(np.sum(phi[2 ** J: 2 ** (J + 1)] != phix + 2))
        K = E // a; al = int(n[np.argmax(K >= n)]); boz["alfa"] += int(al != 4 ** (a + 1) - 4 or E[al - 1] != a * al or (K[:al - 1] >= n[:al - 1]).any())
for k in range(0, 15):
    x = np.arange(0, 2 ** k, dtype=np.int64); boz["p2"] += int(np.sum(2 * np.cumsum(ds(x, 2)) > k * (x + 1)))
say(f"Δ(2m) = φ(m) ve Δ(2m + 1) = (φ(m) + φ(m + 1) − 1)/2,  a = 1 … 9, m ≤ 3·2^J      bozan {boz['delta']}")
say(f"P1  φ(m) = φ(2^J − 2 − m)                                                       bozan {boz['p1']}")
say(f"P2  0 ≤ x < 2^k için 2·S(x) ≤ k·(x + 1),  k = 0 … 14                              bozan {boz['p2']}")
say(f"P3  1 ≤ m ≤ 2^J − 3 için φ(m) < 0 ve φ(2^J − 2) = 0                              bozan {boz['p3']}")
say(f"P4  φ_J(2^J + x) = φ_(J−2)(x) + 2,  0 ≤ x < 2^J,  a = 2 … 9                       bozan {boz['p4']}")
say(f"    pencerenin başı α(2^a) = 4^(a+1) − 4, orada E = a·n, öncesi K < n,  a = 2 … 9   bozan {boz['alfa']}")
say()
say("Çözümler (K = n olan satırlar) ve pencere sonu:")
for a in range(2, 8):
    N = 3 * 4 ** (a + 1); E = E2(N); n = np.arange(1, N + 1); K = E // a
    z = [int(v) for v in n[K == n]]; om = int(n[np.nonzero(K <= n)[0][-1]])
    say(f"  2^{a}: α = {z[0]} = 4^{a+1} − 4;  ω = {om};  ω − 4^{a+1} = {om - 4**(a+1)};  çözüm {len(z)}: {z if len(z) <= 21 else z[:10] + ['…'] + z[-6:]}")
say("  4^(a+1) çıkarılınca çözümler (iç içe yapıyı görmek için):")
for a in range(2, 7):
    N = 3 * 4 ** (a + 1); E = E2(N); n = np.arange(1, N + 1); K = E // a
    say(f"  2^{a}: {[int(v) - 4**(a+1) for v in n[K == n]]}")
open("pencere2_sonuc.txt", "w").write("\n".join(out) + "\n")
