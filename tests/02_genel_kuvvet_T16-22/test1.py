# Genel kuvvet, birinci tur: yinelemenin ve genel sınırların doğrudan sayımla karşılaştırılması. Tahminler TAHMIN.txt (G1 – G6).
import numpy as np, time
from genel import Taban
out = []; t0 = time.time()
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def kappa_dizi(b, H):
    h = np.arange(0, H + 1, dtype=np.int64)
    return ((2 * ds(h, b) - ds(2 * h, b)) // (b - 1)).astype(np.int64)

say("GENEL KUVVET, BİRİNCİ TUR (Kasım 2026): program test1.py; tahminler TAHMIN.txt")
say()
say("   b     H (m ≤ H)    G1 yineleme   G2 yarım sınır   G4 alt sınır   en küçük [2V − (k−2)x − k] ve yeri (k haneli)")
SINIR = 6_000_000
tabanlar = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 41, 43, 47, 49, 51, 53, 59, 61, 63, 71, 81, 97, 101, 121, 127]
veri = {}
for b in tabanlar:
    T = Taban(b); J = 1
    while b ** (J + 1) <= SINIR: J += 1
    H = min(SINIR, b ** (J + 1) - 1) if b ** (J + 1) - 1 <= 4 * SINIR else SINIR
    H = b ** J * max(1, min(b, SINIR // b ** J)) - 1
    k = kappa_dizi(b, H); V = np.cumsum(k); x = np.arange(H + 1, dtype=np.int64)
    # G1: yineleme her (J, d, y) için, dizi üstünde
    g1 = True; r = T.r
    for JJ in range(0, 12):
        p = b ** JJ
        if p > H: break
        c = (p - 1) // 2; A = T.A(JJ)
        for d in range(0, b):
            lo = d * p
            if lo > H: break
            hi = min(H, lo + p - 1); y = x[: hi - lo + 1]
            ek = 0 if d < r else (np.maximum(0, y - c) if d == r else y + 1)
            sag = d * A + ((c + (d - r - 1) * p) if d > r else 0) + V[: hi - lo + 1] + ek
            g1 &= bool((V[lo:hi + 1] == sag).all())
    # büyük sayılarda: sınıfın V'si ile dizi
    for m in list(range(0, min(H, 3000))) + [H, H - 1, H // 2, H // 3, (H * 7) // 11]:
        g1 &= (T.V(m) == int(V[m]))
    # G2, G4
    g2 = True; g4 = True; enk = None
    kk = 0
    while b ** kk <= H:
        hi = min(H, b ** (kk + 1) - 1)
        g2 &= bool((2 * V[:hi + 1] <= (kk + 1) * (x[:hi + 1] + 1)).all())          # x < b^(kk+1)
        lo = b ** kk                                                                # (kk+1) haneli
        f = 2 * V[lo:hi + 1] - (kk - 1) * x[lo:hi + 1] - (kk + 1)
        g4 &= bool((f >= 0).all())
        i = int(np.argmin(f)); enk = (int(f[i]), lo + i, kk + 1)
        kk += 1
    say(f"  {b:3d}  {H:10d}        {'✓' if g1 else '✗'}              {'✓' if g2 else '✗'}               {'✓' if g4 else '✗'}            {enk[0]} (x = {enk[1]}, k = {enk[2]})")
    veri[b] = (H, V)
say()
say("G3 (öncesi eksi), G5 (tek blok), G6 (kayma) ve çözümlerin doğrudan sayımla karşılaştırılması:")
say("   b   a   satır sınırı N    G3    kuyruk n ≥ 2b^(2a+1): en küçük Δ    G5    G6    çözüm sayısı   α          ω          tarama = doğrudan   düğüm")
hepsi = True
for b in tabanlar:
    H, V = veri[b]; T = Taban(b); N = 2 * H - 2
    n = np.arange(N + 1, dtype=np.int64)
    E = np.empty(N + 1, np.int64); E[0::2] = 2 * V[: len(E[0::2])]; E[1::2] = V[: len(E[1::2])] + V[1: len(E[1::2]) + 1]
    for a in range(1, 8):
        if (b + 1) * b ** (2 * a) + 2 > N: break
        D = E - a * n
        g3 = bool((D[1:b ** (2 * a + 1)] < 0).all())
        k0 = 2 * b ** (2 * a + 1)
        kuy = int(D[k0:].min()) if k0 <= N else None
        coz = np.nonzero((D[1:] >= 0) & (D[1:] <= a - 1))[0] + 1
        g5 = bool(((coz >= b ** (2 * a + 1) - 1) & (coz < (b + 1) * b ** (2 * a))).all()) if b >= 5 else None
        p2 = b ** (2 * a); n1 = np.arange(p2 + 1, 2 * p2 - 1, dtype=np.int64)
        Dm = E - (a - 1) * n
        g6 = bool((D[(b - 1) * p2 + n1] == Dm[n1] - 3 * (p2 - 1) // 2).all())
        Jtop = 2 * a + 2
        while 2 * b ** Jtop > N + 1 and Jtop > 2 * a + 1: Jtop -= 1
        cz, dugum = T.cozumler(a, Jtop)
        cz = [v for v in cz if v <= N]; dogru = [int(v) for v in coz if v < 2 * b ** Jtop]
        esit = cz == dogru
        ok = g3 and (kuy is None or kuy >= 2 * a + 2) and (g5 is None or g5) and g6 and esit; hepsi &= ok
        say(f"  {b:3d}  {a:2d}  {N:12d}      {'✓' if g3 else '✗'}         {str(kuy):>12s}                 {'–' if g5 is None else ('✓' if g5 else '✗')}     {'✓' if g6 else '✗'}      {len(coz):6d}     {int(coz[0]) if len(coz) else 0:9d}  {int(coz[-1]) if len(coz) else 0:9d}        {'✓' if esit else '✗'}           {dugum}")
    del E, n
say(f"  hepsi: {'tuttu' if hepsi else 'TUTMADI'}")
say(); say(f"süre {time.time()-t0:.0f} s")
open("test1_sonuc.txt", "w").write("\n".join(out) + "\n")
