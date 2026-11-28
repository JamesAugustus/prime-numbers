# Pencerelerin sonu: 2'nin ve 3'ün kuvvetleri. Tahminler TAHMIN_SON.txt (S1 – S6). Tek çekirdek.
import numpy as np, time
out = []; t0 = time.time()
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def E_dizi(q, N):                                   # E[n] = E(n, q), n = 0 … N
    H = N // 2 + 2; h = np.arange(0, H + 1, dtype=np.int64)
    if q == 2: k = ds(h, 2); cift = k; tek = k[1:] - 1          # v₂C(2h,h) = s(h); v₂C(2h+1,h) = s(h+1) − 1
    else:      k = (2 * ds(h, 3) - ds(2 * h, 3)) // 2; cift = k; tek = k[1:]   # κ(h); κ(h+1)
    e = np.zeros(N + 1, np.int64)
    e[0::2] = cift[:len(e[0::2])]; e[1::2] = tek[:len(e[1::2])]
    return np.cumsum(e), k
def son(D, c, ust):                                 # D[n] ≤ c olan son n < ust; yoksa None
    w = np.nonzero(D[:ust] <= c)[0]
    return int(w[-1]) if len(w) else None

say("PENCERELERİN SONU (Kasım 2026): program pencere_sonu.py; tahminler TAHMIN_SON.txt")
for q, amax in ((2, 10), (3, 7)):
    B = (lambda a: 4 ** (a + 1)) if q == 2 else (lambda a: 4 * 9 ** a)
    ic = (lambda a: 4 ** (a + 1) - 1) if q == 2 else (lambda a: 2 * 9 ** a - 1)          # iç içe aralık: n′ < ic(a)
    kuy = (lambda a: 2 * 4 ** (a + 1) - 1) if q == 2 else (lambda a: 6 * 9 ** a - 1)     # kuyruğun başı
    N = 4 * B(amax) if q == 2 else 8 * 9 ** amax
    E, kap = E_dizi(q, N); n = np.arange(N + 1, dtype=np.int64)
    D = lambda a: E - a * n
    say(); say(f"TABAN {q}: satırlar n ≤ {N}")
    # S1
    s1 = True
    for a in range(1, amax + 1):
        Da = D(a); Db = D(a - 1); u = ic(a)
        s1 &= bool((Da[B(a):B(a) + u] == Db[:u] + 2).all())
    say(f"  S1 iç içe yapı, a = 1 … {amax}: {'tuttu' if s1 else 'TUTMADI'}")
    # S2
    say("  S2 kuyruk:    a   kuyruğun başı   en küçük Δ (n ≤ N)   yeri          beklenen")
    s2 = True
    for a in range(1, amax + 1):
        Da = D(a); k0 = kuy(a); i = int(np.argmin(Da[k0:])) + k0; mn = int(Da[i])
        if q == 2: ok = mn > a; bek = f"> {a}"
        else: ok = (mn == 2 * a + 2 and i == 9 ** (a + 1) - 1) if 9 ** (a + 1) - 1 <= N else mn >= 2 * a + 2; bek = f"{2*a+2}, n = 9^{a+1} − 1 = {9**(a+1)-1}"
        s2 &= ok
        say(f"              {a:3d}   {k0:12d}   {mn:14d}   {i:12d}     {bek}   {'✓' if ok else '✗'}")
    # S3 / taban 2 alt sınır
    if q == 3:
        V = np.cumsum(kap); x = np.arange(len(V), dtype=np.int64); s3 = True; esit = True; k = 1
        while 3 ** k <= len(V):
            lo, hi = 3 ** (k - 1), 3 ** k; c = (3 ** k - 1) // 2; xx = x[lo:hi]
            s3 &= bool((2 * V[lo:hi] >= (k - 2) * xx + k + np.maximum(0, xx - c)).all())
            esit &= int(2 * V[c]) == (k - 2) * c + k; k += 1
        say(f"  S3 alt sınır 2V(x) ≥ (k − 2)x + k + max(0, x − c_k), k = 1 … {k-1}: {'tuttu' if s3 else 'TUTMADI'}; x = c_k'de eşitlik: {'✓' if esit else '✗'}")
    else:
        s3 = True
        for a in range(0, amax + 1):
            J = 2 * a + 1; mn = int(D(a)[0::2].min()); s3 &= mn >= -2 ** J
        say(f"  (taban 2) bütün çift satırlarda φ_J(m) ≥ −2^J, a = 0 … {amax}: {'tuttu' if s3 else 'TUTMADI'}")
    # S6
    s6 = True
    for i in range(0, amax + 1):
        Di = D(i)
        if q == 2: s6 &= int(Di[2 * (4 ** i - 1)]) == 2 * i + 1 - 4 ** i
        else:      s6 &= int(Di[3 ** (2 * i + 1) - 1]) == -(3 ** (2 * i + 1) - 4 * i - 3) // 2
    say(f"  S6 tanık satırlar, i = 0 … {amax}: {'tuttu' if s6 else 'TUTMADI'}")
    # S4
    s4 = True; den = 0
    for a in range(1, amax + 1):
        Da = D(a); Db = D(a - 1); mnb = int(Db[:kuy(a - 1) + 1].min())
        for c in range(max(mnb + 2, -400), a + 1):
            l1 = son(Da, c, N + 1); l0 = son(Db, c - 2, N + 1); den += 1
            s4 &= (l1 == B(a) + l0)
    say(f"  S4 zincir L_a(c) = B_a + L_(a−1)(c − 2): {den} (a, c) çifti: {'tuttu' if s4 else 'TUTMADI'}")
    # S5
    say("  S5 pencerenin sonu:")
    say("       a    b    eşik c = 2b − a − 1    L_b(c)        ω (zincirden)        ω (doğrudan sayım)     sapma ω − ω∞      sınır        ω / q^(2a+1)")
    s5 = True
    for a in range(1, amax + 1):
        b = 0
        while not ((4 ** b >= a + 2) if q == 2 else (3 * 9 ** b >= 2 * a + 5)): b += 1
        b = min(b, a); c = 2 * b - a - 1
        Lb = son(D(b), c, N + 1)
        zincir = sum(B(i) for i in range(b + 1, a + 1)) + Lb
        dogru = son(D(a), a - 1, N + 1)
        if q == 2: sap = dogru - 4 ** (a + 2) / 3; sinir = 16 / 3 * 4 ** b
        else:      sap = dogru - 9 ** (a + 1) / 2; sinir = 4.5 * 9 ** b
        ok = zincir == dogru and abs(sap) <= sinir; s5 &= ok
        say(f"     {a:3d}  {b:3d}        {c:4d}          {Lb:8d}    {zincir:14d}        {dogru:14d}       {sap:12.1f}    {sinir:9.1f}      {dogru / q ** (2 * a + 1):.6f}   {'✓' if ok else '✗'}")
    say(f"  S5: {'tuttu' if s5 else 'TUTMADI'}")
    del E, n
say(); say(f"süre {time.time()-t0:.0f} s")
open("pencere_sonu_sonuc.txt", "w").write("\n".join(out) + "\n")
