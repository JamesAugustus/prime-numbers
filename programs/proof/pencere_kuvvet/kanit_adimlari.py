# Kanıt adımlarının denetimi: (S) asal kareleri – ilk ve tek çözüm; (T) 3'ün kuvvetleri – pencerenin başı. Tek çekirdek; her taban ayrı.
import numpy as np, time
out = []; t0 = time.time()
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def kappa(H, b):                       # κ(h), h = 0..H: h + h toplamında b tabanındaki elde
    h = np.arange(0, H + 1, dtype=np.int64)
    return ((2 * ds(h, b) - ds(2 * h, b)) // (b - 1)).astype(np.int32)

say("KANIT ADIMLARININ DENETİMİ (Kasım 2026): program kanit_adimlari.py")
say()
say("S. Tek taban b ≥ 5, a = 2:  G₂(m) = Σ_{h=1..m} (κ(h) − 2);  Δ(2m) = 2G₂(m), Δ(2m+1) = G₂(m) + G₂(m+1)")
say("     b     tarama        S1   S2   S3   S4   S5   S6   S7     en küçük G₂ (U'dan sonra)   alt sınır")
tum = True
for b in (5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29):
    r = (b - 1) // 2; H = min(3 * b**5, 45_000_000) if b <= 23 else 2 * b**5 + b**4
    k = kappa(H, b); G2 = np.cumsum(k.astype(np.int64) - 2) + 2              # G2[m] = Σ_{h=1..m}(κ − 2); G2[0] = 0
    sig = (b**3 + b*b + b + 1) // 2; mu = -2*r*r - 3*r
    mb = (b**5 - 1) // 2; me = (r + 1) * b**4 - 1
    S1 = int(k[:b**3].astype(np.int64).sum() - 2 * b**3) == -sig and int(k[:b**4].astype(np.int64).sum() - 2 * b**4) == -sig     # üç ve dört haneli blok toplamı −σ
    S2 = bool((G2[1:mb + 1] < 0).all())                                                                                         # H1: b⁵'ten önce eksi
    M5 = -2 * r * sig + mu - (b**3 - 1) // 2
    S3 = int(G2[mb]) == M5 and int(G2[:b**5].min()) == M5                                                                        # en dip (b⁵ − 1)/2'de, değeri M5
    S4 = bool((np.diff(G2[mb:me + 1]) >= 0).all())                                                                               # H2: U'da azalmaz
    Lam = -(r + 1) * sig + (b**4 + 3) // 2
    S5 = int(G2[me]) == Lam
    P = b**5 // 2 + 1 - (b**4 + b**3 + b*b + b + 1) // 2 + 2 if False else int(k[:b**5].astype(np.int64).sum() - 2 * b**5) + 2   # G2(b⁵ − 1)
    alt = min(Lam + mu - 1, P + M5 - 2)
    son = int(G2[me + 1:].min())
    S6 = son >= alt and alt >= 1                                                                                                # H3: U'dan sonra G₂ ≥ alt ≥ 1
    # zincir: satırlar
    N = 2 * H; m = np.arange(0, H, dtype=np.int64)
    De = 2 * G2[:H]; Do = G2[:H] + G2[1:H + 1]                                                                                  # Δ(2m), Δ(2m+1)
    D = np.empty(2 * H, np.int64); D[0::2] = De; D[1::2] = Do                                                                   # D[n] = Δ(n), n = 0 .. 2H−1
    S7 = bool((D[1:b**5] < 0).all()) and bool((np.diff(D[b**5 - 1:2 * me + 1]) >= 0).all()) and bool((D[2 * me + 1:] >= 2).all())
    ok = S1 and S2 and S3 and S4 and S5 and S6 and S7; tum &= ok
    say(f"   {b:3d}  {H:11d}       " + "    ".join("✓" if v else "✗" for v in (S1, S2, S3, S4, S5, S6, S7)) + f"        {son:12d}            {alt:10d}")
    del k, G2, D, De, Do
say("   S1 blok toplamı −σ (üç ve dört hane); S2 b⁵'ten önce G₂ < 0; S3 en dip (b⁵ − 1)/2'de ve M5 = −2rσ + μ − (b³ − 1)/2;")
say("   S4 U'da (üst yarı blok) G₂ azalmaz; S5 G₂(blok sonu) = Λ; S6 U'dan sonra G₂ ≥ min(Λ + μ − 1, P + M5 − 2) ≥ 1;")
say("   S7 satırlarda: n < b⁵ için Δ < 0, b⁵ − 1 ≤ n ≤ 2(r+1)b⁴ − 2 arasında Δ azalmaz, sonrasında Δ ≥ 2")
say(f"   hepsi: {'tuttu' if tum else 'TUTMADI'}")
say()

say("T. Taban 3, a ≥ 2, L = 2a:  G_a(m) = Σ_{h=1..m} (κ(h) − a);  m₀ = 2·9^a − 2;  α = 2m₀ + 1 = 4·9^a − 3")
K = kappa(3**13, 3).astype(np.int64); h = np.arange(0, 3**13 + 1, dtype=np.int64)
V = np.cumsum(K)                                                   # V[x] = Σ_{h=0..x} κ
def t1(x):                                                         # sondaki 1 hanelerinin sayısı
    t = np.zeros_like(x); y = x.copy(); can = np.ones(len(x), bool)
    while True:
        can = can & (y % 3 == 1)
        if not can.any(): break
        t += can; y //= 3
    return t
T1 = t1(h); W = np.cumsum(K + T1)
basamak = np.zeros_like(h); y = h.copy()
while y.any(): basamak += (y > 0); y //= 3
T_ok = dict(yarim=True, W=True, basamak=True, tumleyen=True)
for kk in range(0, 14):
    x = h[:3**kk]
    T_ok["yarim"] &= bool((2 * V[:3**kk] <= kk * (x + 1)).all())            # V(x) ≤ (k/2)(x + 1)
    T_ok["W"] &= bool((2 * W[:3**kk] <= (kk + 1) * (x + 1)).all())          # W(T) ≤ ((k + 1)/2)(T + 1)
T_ok["basamak"] = bool((K + T1 <= basamak).all())
for L in range(1, 12):
    x = h[:3**L]; T_ok["tumleyen"] &= bool((K[:3**L] + K[:3**L][::-1] == L - T1[:3**L]).all())   # κ(h) + κ(3^L − 1 − h) = L − t₁(h)
say(f"   yarım sınır V(x) ≤ (k/2)(x + 1), k ≤ 13: {'✓' if T_ok['yarim'] else '✗'};  W(T) ≤ ((k + 1)/2)(T + 1), k ≤ 13: {'✓' if T_ok['W'] else '✗'};  "
    f"κ(i) + t₁(i) ≤ hane sayısı: {'✓' if T_ok['basamak'] else '✗'};  tümleyen κ(h) + κ(3^L − 1 − h) = L − t₁(h), L ≤ 11: {'✓' if T_ok['tumleyen'] else '✗'}")
say("     a      m₀        G_a < 0 (1 … m₀)   G_a(m₀)   G_a(m₀+1)   yansıma formülü   satırlar: n < α için Δ < 0, Δ(α) = a − 1")
for a in range(1, 7):
    L = 2 * a; m0 = 2 * 3**L - 2; H = m0 + 3
    Ga = np.cumsum(K[:H + 1] - a) + a                                # Ga[m] = Σ_{h=1..m}(κ − a)
    n1 = bool((Ga[1:m0 + 1] < 0).all())
    x = np.arange((3**L + 1) // 2, 3**L - 1, dtype=np.int64); Tt = 3**L - 2 - x
    yans = bool((Ga[3**L + x] == -1 - (a + 1) * Tt + W[Tt]).all())
    De = 2 * Ga[:H]; Do = Ga[:H] + Ga[1:H + 1]; D = np.empty(2 * H, np.int64); D[0::2] = De; D[1::2] = Do
    al = 4 * 9**a - 3
    sat = bool((D[1:al] < 0).all()) and int(D[al]) == a - 1
    say(f"    {a:2d}  {m0:9d}          {'✓' if n1 else '✗'}              {int(Ga[m0]):3d}       {int(Ga[m0 + 1]):3d}            {'✓' if yans else '✗'}                 {'✓' if sat else '✗'}")
say()
say(f"süre {time.time()-t0:.0f} s")
open("kanit_adimlari_sonuc.txt", "w").write("\n".join(out) + "\n")
