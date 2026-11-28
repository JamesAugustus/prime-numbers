# Yeni kanıtların (m'lik evrenler: seviye ayrışımı, 3'ün evreni, m ≥ 4, ortak artış) adım adım denetimi. 27 Kasım 2026. Tek çekirdek, hafif.
# Kanıt metni: KANITLAR_EVRENLER_271126.md. Burada kanıttaki her ara cümle küçük aralıkta tek tek sayılır.
import numpy as np
out = []
def say(s=""): print(s); out.append(s)
def asallar(m):
    s = np.ones(m + 1, bool); s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def v_dogrudan(N, m, p):             # v_p(c_m(k)), k = 1..N: rakam toplamlarıyla (Kummer / Legendre)
    k = np.arange(1, N + 1, dtype=np.int64)
    t = -ds(k, p)
    for i in range(m): t += ds((k + i) // m, p)
    return t // (p - 1)
def g(N, m, p, i):                   # seviye terimi g_i(k), k = 1..N
    k = np.arange(1, N + 1, dtype=np.int64); Q = m * p**i; s = k % Q
    return s // p**i - np.maximum(0, s + m - Q)

say("YENİ KANITLARIN DENETİMİ (27 Kasım 2026), program kanit_dogrula.py; kanıt metni KANITLAR_EVRENLER_271126.md")
say()
# 0. Seviye ayrışımı
boz = 0; say0 = 0
for m in (2, 3, 4, 5, 7, 11, 13, 17):
    for p in (2, 3, 5, 7, 11, 13):
        N = 6000; top = np.zeros(N, np.int64); i = 1
        while p**i <= N + m: top += g(N, m, p, i); i += 1
        boz += int(np.sum(top != v_dogrudan(N, m, p))); say0 += N
        for j in range(1, i): boz += int((g(N, m, p, j) < 0).sum())
say(f"0. Seviye ayrışımı v_p(c_m(k)) = g_1 + g_2 + …, her g_i ≥ 0: m ∈ {{2,3,4,5,7,11,13,17}}, p ∈ {{2,…,13}}, k ≤ 6000 ({say0} değer): bozan {boz}")
# 0b. dönem toplamı ve sıfır kümesi
boz = 0
for m in range(2, 21):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        for i in (1, 2, 3):
            Q = m * p**i
            if Q > 400000: continue
            s = np.arange(Q, dtype=np.int64); gi = s // p**i - np.maximum(0, s + m - Q)
            boz += int(gi.sum() != (p**i - 1) * m * (m - 1) // 2)
            sifir = set(np.nonzero(gi == 0)[0].tolist()); boz += int(sifir != set(range(p**i)) | {Q - 1})
say(f"0b. Bir dönemde (m·p^i satır) Σ g_i = (p^i − 1)·m(m − 1)/2 ve g_i = 0 tam s ∈ [0, p^i − 1] ∪ {{m·p^i − 1}}'de: m = 2 … 20, p ≤ 23, i ≤ 3: bozan {boz}")
say("    ⇒ ortak artış: bir seviyede satır başına ortalama elde tam (m − 1)/2 · (1 − p^(−i))")
say()

# 1. 3'ün evreni
say("1. 3'ün evreni (m = 3), asal 5 ≤ p ≤ 199")
P = [p for p in asallar(199) if p >= 5]; boz = dict(a=0, b=0, c=0, d=0, e=0); enaz = None
for p in P:
    N = min(max(2 * p**3, 6 * p * p), 6_000_000)
    v = v_dogrudan(N, 3, p); k = np.arange(1, N + 1, dtype=np.int64); d = np.cumsum(v - 1)
    K = 3 * p * p - 3
    boz["a"] += int(np.sum(v[:K] != g(K, 3, p, 1) + k[:K] // (p * p)))                       # v = g_1 + ⌊k/p²⌋, k ≤ 3p² − 3
    boz["b"] += int((d[:p * p - 1] >= 0).sum()) + int(d[p * p - 2] != (3 - 2 * p if p % 3 == 2 else 2 - 2 * p))   # n < p²: d < 0; d(p² − 1)
    z = np.nonzero(d == 0)[0] + 1; ilk = int(np.argmax(d > 0)) + 1
    if p % 3 == 2: ok = (len(z) == p + 2 and z[0] == p*p + p - 2 and z[-1] == p*p + 2*p - 1 and ilk == p*p + 2*p)
    else: ok = (len(z) == 0 and ilk == p*p + (3*p - 3)//2 and d[ilk - 2] == -1 and d[ilk - 1] == 1)
    boz["c"] += int(not ok)
    boz["d"] += int((d[ilk - 1:] <= 0).sum()) + int((np.diff(d[p*p - 1:K]) < 0).sum())       # sonrası hep artı; [p², 3p² − 3]'te azalmaz
    n = k[3 * p * p - 1:]; J = n // (3 * p * p); alt = J * (3*p*p - 3*p - 3) + 1 - 4*p
    boz["e"] += int((d[3 * p * p - 1:] < alt).sum())                                         # n ≥ 3p²: d ≥ J(3p² − 3p − 3) + 1 − 4p
    oran = float(((d[3 * p * p - 1:] - alt) ).min()); enaz = oran if enaz is None else min(enaz, oran)
say(f"   {len(P)} asal; her biri n ≤ min(2p³, 6·10⁶) ya da en az 6p²")
say(f"   (a) k ≤ 3p² − 3 için v_p(c3(k)) = g_1(k) + ⌊k/p²⌋                         bozan {boz['a']}")
say(f"   (b) n < p² için d(n) < 0;  d(p² − 1) = 3 − 2p (p ≡ 2), 2 − 2p (p ≡ 1)     bozan {boz['b']}")
say(f"   (c) okun yeri kuralı (iki sınıf)                                          bozan {boz['c']}")
say(f"   (d) ilk artıdan sonra hep artı; [p², 3p² − 3]'te d azalmaz                bozan {boz['d']}")
say(f"   (e) n ≥ 3p² için d(n) ≥ J·(3p² − 3p − 3) + 1 − 4p, J = ⌊n/3p²⌋            bozan {boz['e']} (en dar pay {enaz:.0f})")
say()

# 2. m ≥ 4
say("2. m ≥ 4, asal 3 ≤ p ≤ 101, m = 4 … 20")
boz = dict(a=0, b=0, c=0, d=0); istisna = []; say2 = 0
for m in range(4, 21):
    for p in [q for q in asallar(101) if q >= 3]:
        N = max(8 * m * p, 3 * p * p + 50)
        v = v_dogrudan(N, m, p); d = np.cumsum(v - 1); D1 = np.cumsum(g(N, m, p, 1) - 1); say2 += N
        net = m * ((m - 1) * (p - 1) // 2) - m * p if ((m - 1) * (p - 1)) % 2 == 0 else None
        net = (m * (m - 1) * (p - 1)) // 2 - m * p
        boz["a"] += int((d[:3*p - 3] >= 0).sum()) + int(d[3*p - 3] != 0) + int(d[3*p - 2] != 1)      # öncesi eksi, 3p − 2'de 0, 3p − 1'de 1
        boz["b"] += int((d < D1).sum()) + int(net < 0)                                              # d ≥ D1; net ≥ 0
        boz["c"] += int(D1[3*p - 2:].min() != min(1, net - p + 1)) + int(D1[m*p + p - 2] != net - p + 1)   # D1'in en küçüğü ilk çukurda
        z = [int(x) for x in np.nonzero(d[3*p - 2:] <= 0)[0] + 3*p - 1]
        if z: istisna.append((m, p, z))
        if (m, p) != (4, 5): boz["d"] += len(z)
say(f"   {17 * len([q for q in asallar(101) if q >= 3])} (m, p) çifti, {say2} satır")
say(f"   (a) 1 ≤ n < 3p − 2'de d < 0, d(3p − 2) = 0, d(3p − 1) = 1                 bozan {boz['a']}")
say(f"   (b) d(n) ≥ D1(n) = Σ (g_1 − 1) ve dönem kazancı net = m(m − 1)(p − 1)/2 − mp ≥ 0   bozan {boz['b']}")
say(f"   (c) n ≥ 3p − 1'de D1'in en küçüğü = min(1, net − p + 1), ilk çukurda (n = mp + p − 1)   bozan {boz['c']}")
say(f"   (d) n ≥ 3p − 1'de d(n) > 0                                                bozan {boz['d']};  istisnalar: {istisna}")
say()
# 3. Asallık teoreminin sonlu kısmı: hangi tabanlar gerçekten gerekli?
# Kanıtın Adım 4'ü T = ⌊log_p N⌋ ≥ T0 iken yeter (ASALLIK_TEOREMI_261126.md tablosu). Geriye n(b) < p^T0 olan ve p^a ∥ b olan tabanlar kalır.
def nb(b):
    if b % 2 == 0: return b**3 + b*b + b - 2
    if b % 6 == 1: return b**3 + (2*b*b + 2*b - 7) // 3
    if b % 6 == 3: return b**3 + (2*b*b + 2*b - 6) // 3
    return b**3 + (4*b*b + 5*b - 11) // 6
def E2(N, p):                        # ikiye katlamada toplam elde E(N, p)
    k = np.arange(1, N + 1, dtype=np.int64)
    return int(((ds(k // 2, p) + ds((k + 1) // 2, p) - ds(k, p)) // (p - 1)).sum())
say("3. Asallık teoreminin sonlu kısmı: n(b) < p^T0 olan ve p^a ∥ b olan tabanlar (T0: lemmanın yeter koşulunun başladığı hane sayısı)")
say("     p  a  T0     b      n(b)       E(n(b), p)    a·(n(b) + 1)     fark")
DURUM = [(2,2,10),(2,3,12),(2,4,15),(2,5,17),(2,6,19),(3,2,8),(3,3,10),(3,4,13),(5,2,7),(7,2,7)]
tab = []
for p, a, T0 in DURUM:
    b = p**a
    while nb(b) < p**T0:
        if (b // p**a) % p != 0:                     # p^a ∥ b
            N = nb(b); e = E2(N, p); tab.append(b)
            say(f"    {p:2d} {a:2d} {T0:3d}  {b:4d}  {N:8d}   {e:12d}   {a*(N+1):12d}   {e - a*(N+1):9d}")
            assert e >= a * (N + 1)
        b += p**a
say(f"   gereken taban sayısı {len(tab)}: {sorted(tab)}; hepsinde E ≥ a·(n(b) + 1)")
say()
open("kanit_dogrula_sonuc.txt", "w").write("\n".join(out) + "\n")
