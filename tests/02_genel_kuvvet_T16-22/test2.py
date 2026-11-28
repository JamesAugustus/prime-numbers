# Genel kuvvet, ikinci tur: büyük tabanlarda kesin hesapla (genel.py) genel yasaların denetimi. Tahminler TAHMIN.txt (G5, G7 – G9).
import json, time, random
from fractions import Fraction as F
from genel import Taban
import numpy as np
out = []; t0 = time.time()
def say(s=""): print(s, flush=True); out.append(s)
def asal_mi(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

BMAX = 30001; AMAX = 9
say("GENEL KUVVET, İKİNCİ TUR (Kasım 2026): program test2.py; kesin hesap genel.py; tahminler TAHMIN.txt")
say(f"Tabanlar: tek b, 3 ≤ b ≤ {BMAX}; kuvvetler a = 1 … {AMAX}")
say()

# ---- bütün (b, a) için: n*, Δ(n*), çözümler
VERI = {}
for b in range(3, BMAX + 1, 2):
    T = Taban(b)
    for a in range(1, AMAX + 1):
        cz, dg, ilk = T.cozumler(a, tam=True)
        VERI[(b, a)] = (ilk[0], ilk[1], len(cz), cz[0] if cz else None, cz[-1] if cz else None)
say(f"kesin hesap bitti: {len(VERI)} (b, a) çifti, {time.time()-t0:.0f} s")
say()

# ---- V7 / G5: çözümler ve n* tek blokta
say("V7 (G5) çözümler ve ilk yetişme satırı b^(2a+1) ≤ n < (b + 1)·b^(2a) aralığında mı (b ≥ 5):")
v7 = True
for (b, a), (n0, d0, k, al, om) in VERI.items():
    if b < 5: continue
    lo = b ** (2 * a + 1); hi = (b + 1) * b ** (2 * a)
    v7 &= lo <= n0 < hi and (al is None or (lo <= al and om < hi))
say(f"   {'tuttu' if v7 else 'TUTMADI'}")
say()

# ---- V3: varlık
say("V3 (varlık) çözümü olmayan tabanlar; atlama = ilk yetişme satırında Δ = a:")
say("    a   çözümsüz taban sayısı   hepsi atlama mı   çözümsüz en küçük taban   çözümsüz en küçük asal   ilk beş çözümsüz taban")
for a in range(1, AMAX + 1):
    bos = [b for b in range(3, BMAX + 1, 2) if VERI[(b, a)][2] == 0]
    atl = [b for b in range(3, BMAX + 1, 2) if VERI[(b, a)][1] == a]
    ust = max(VERI[(b, a)][1] for b in range(3, BMAX + 1, 2))
    pa = next((b for b in bos if asal_mi(b)), None)
    say(f"   {a:2d}   {len(bos):8d}                {'evet' if set(bos) <= set(atl) else 'HAYIR'} ({len(atl)} atlama)     {str(bos[0]) if bos else '–':>8s}                 {str(pa) if pa else '–':>8s}           {bos[:5]}      en büyük Δ(n*) = {ust}")
bos4 = [b for b in range(5, BMAX + 1, 2) if VERI[(b, 4)][2] == 0]
say(f"   a = 4: çözümsüz tabanların hepsi b ≡ 911 (mod 2520) mi: {all(b % 2520 == 911 for b in bos4)}; bu sınıftaki bütün tabanlar çözümsüz mü: {all(VERI[(b, 4)][2] == 0 for b in range(911, BMAX + 1, 2520))}")
for a in (6, 8):
    bos = [b for b in range(5, BMAX + 1, 2) if VERI[(b, a)][2] == 0]
    say(f"   a = {a}: çözümsüz tabanların 2520'ye göre kalanları: {sorted(set(b % 2520 for b in bos))[:12]}{' …' if len(set(b % 2520 for b in bos)) > 12 else ''}; farkların en büyük ortak böleni: {np.gcd.reduce(np.diff(bos)) if len(bos) > 1 else '–'}")
say()

# ---- V4: pencere eni
say("V4 (G9) pencere: çözüm sayısı ve en (ω − α), b ≥ 5:")
say("    a   en büyük çözüm sayısı (b)      en büyük en (b)          ortalama çözüm sayısı    tek çözümlü taban oranı")
for a in range(1, AMAX + 1):
    L = [(VERI[(b, a)][2], b) for b in range(5, BMAX + 1, 2)]
    E = [(VERI[(b, a)][4] - VERI[(b, a)][3], b) for b in range(5, BMAX + 1, 2) if VERI[(b, a)][2]]
    mk = max(L); me = max(E)
    say(f"   {a:2d}      {mk[0]:6d}  (b = {mk[1]:5d})        {me[0]:12d}  (b = {me[1]:5d})        {sum(x for x, _ in L)/len(L):8.3f}               {sum(1 for x, _ in L if x == 1)/len(L):.3f}")
say("   en, b'ye göre (a = 5): " + ", ".join(f"b ≤ {B}: {max(VERI[(b, 5)][4] - VERI[(b, 5)][3] for b in range(5, B + 1, 2) if VERI[(b, 5)][2])}" for B in (101, 1001, 10001, 30001)))
say()

# ---- V2: iki hane kayması
say("V2 (G7) iki hane kayması: Q_a(b) = n*(b^a) − b²·n*(b^(a−1)); |Q_a| / b², b ≥ 5:")
say("    a    en küçük Q/b²    en büyük Q/b²     (b ≥ 1001'de)  en küçük    en büyük")
for a in range(2, AMAX + 1):
    q = [(F(VERI[(b, a)][0] - b * b * VERI[(b, a - 1)][0], b * b), b) for b in range(5, BMAX + 1, 2)]
    q2 = [x for x in q if x[1] >= 1001]
    say(f"   {a:2d}     {float(min(q)[0]):10.4f}      {float(max(q)[0]):10.4f}                     {float(min(q2)[0]):8.4f}    {float(max(q2)[0]):8.4f}")
say("   baş katsayılar: (n* − b^(2a+1) − (2/3)b^(2a) − ((3 + ε)/6)·b^(2a−1)) / b^(2a−2), b ≥ 1001, a = 2 … 9: en küçük ve en büyük")
mn = None; mx = None
for a in range(2, AMAX + 1):
    for b in range(1001, BMAX + 1, 2):
        if b % 3 == 0: continue
        eps = b % 3
        v = (F(VERI[(b, a)][0]) - b ** (2 * a + 1) - F(2, 3) * b ** (2 * a) - F(3 + eps, 6) * b ** (2 * a - 1)) / b ** (2 * a - 2)
        mn = v if mn is None or v < mn else mn; mx = v if mx is None or v > mx else mx
say(f"      {float(mn):.4f} … {float(mx):.4f}   (sınırlı kalıyorsa üst üç katsayı her a'da 1, 2/3, (3 + ε)/6)")
say()

# ---- V1: sınıf polinomları
say("V1 (G8) sınıf polinomları (sinif.py'nin bulduğu) ile kesin hesap, b ≡ ±1 (mod 6), 5 ≤ b ≤ BMAX:")
SINIF = {}
for a in (1, 2, 3, 4):
    try: S = json.load(open(f"sinif_a{a}.json"))
    except Exception: continue
    S = [(M, c, [F(x) for x in co]) for M, c, co in S if co is not None]; SINIF[a] = S
    say_mod = sorted(set(M for M, _, _ in S)); ekok = int(np.lcm.reduce(np.array(say_mod, dtype=object)))
    uy = 0; uymayan = []; yok = 0
    for b in range(5, BMAX + 1, 2):
        if b % 3 == 0: continue
        hit = [co for M, c, co in S if b % M == c]
        if len(hit) != 1: yok += 1; continue
        v = sum(co * b ** k for k, co in enumerate(hit[0]))
        if v == VERI[(b, a)][0]: uy += 1
        else: uymayan.append(b)
    say(f"   a = {a}: {len(S)} sınıf; modüller {say_mod}; en küçük ortak kat {ekok}")
    say(f"          uyan taban {uy}; uymayan {len(uymayan)} {uymayan[:12]}; sınıfı bulunmayan {yok}")
say()
say("   kalıtım: a kuvvetindeki sınıf polinomunun b^(2a+1) … b³ katsayıları, o sınıfı içeren a − 1 sınıfının b^(2a−1) … b katsayılarıyla aynı mı:")
for a in sorted(SINIF):
    if a - 1 not in SINIF: continue
    ok = 0; no = 0
    for M, c, co in SINIF[a]:
        ust = [co2 for M2, c2, co2 in SINIF[a - 1] if M % M2 == 0 and c % M2 == c2]
        if len(ust) != 1:
            b0 = c if c >= 5 else c + M                      # sınıf daha kaba olabilir: bir üyesi üstünden bul
            ust = [co2 for M2, c2, co2 in SINIF[a - 1] if all((c + M * t) % M2 == c2 for t in range(0, 40))]
        if len(ust) == 1 and co[3:] == ust[0][1:]: ok += 1
        else: no += 1
    say(f"   a = {a}: {ok} sınıfta aynı, {no} sınıfta değil")
say()

# ---- V5: iki hane özdeşliği
say("V5 iki hane özdeşliği: κ(b²h + z) = κ(z) + κ(h) + [z > c₂]·t_r(h)  ve")
say("   G_a(b²m + z) = b²·G_(a−1)(m − 1) − (a − 1)b² + c₂·U(m − 1) − ((b + 1)/2)·m + (z + 1)κ(m) + G_a(z) + max(0, z − c₂)·t_r(m)")
random.seed(271126); v5a = True; v5b = True; kac = 0
for b in (3, 5, 7, 9, 11, 13, 23, 37, 101, 911, 2521):
    T = Taban(b); r = T.r; c2 = (b * b - 1) // 2
    def tr(h):
        t = 0
        while h and h % b == r: t += 1; h //= b
        return t
    def U(m):                                   # t_r(0) + … + t_r(m)
        s = 0; j = 1
        while (b ** j - 1) // 2 <= m: s += (m - (b ** j - 1) // 2) // b ** j + 1; j += 1
        return s
    for _ in range(400):
        h = random.randrange(0, b ** random.randrange(1, 9)); z = random.randrange(0, b * b)
        v5a &= T.kappa(b * b * h + z) == T.kappa(z) + T.kappa(h) + (tr(h) if z > c2 else 0)
        m = random.randrange(1, b ** random.randrange(1, 9)); a = random.randrange(1, 7)
        sol = T.G(a, b * b * m + z)
        sag = b * b * T.G(a - 1, m - 1) - (a - 1) * b * b + c2 * U(m - 1) - (b + 1) // 2 * m + (z + 1) * T.kappa(m) + T.G(a, z) + max(0, z - c2) * tr(m)
        v5b &= sol == sag; kac += 1
    if b <= 13:                                 # U'nun kendisi, küçük m'de doğrudan
        s = 0
        for m in range(0, 4000):
            s += tr(m); v5b &= (U(m) == s)
say(f"   {kac} rastgele örnek, 11 taban: hane özdeşliği {'tuttu' if v5a else 'TUTMADI'}; yol özdeşliği {'tuttu' if v5b else 'TUTMADI'}")
say()

# ---- V6: Lemma G (max terimli)
say("V6 genel alt sınır (max terimli): k haneli x için 2V(x) ≥ (k − 2)x + k + max(0, x − c_k)")
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
v6 = True
for b in (3, 5, 7, 9, 11, 13, 15, 17, 19, 25, 31, 49, 81, 101, 127, 255, 911):
    H = 3_000_000; h = np.arange(0, H + 1, dtype=np.int64)
    V = np.cumsum((2 * ds(h, b) - ds(2 * h, b)) // (b - 1)); k = 1
    while b ** (k - 1) <= H:
        lo = b ** (k - 1); hi = min(H, b ** k - 1); x = h[lo:hi + 1]; c = (b ** k - 1) // 2
        v6 &= bool((2 * V[lo:hi + 1] >= (k - 2) * x + k + np.maximum(0, x - c)).all()); k += 1
say(f"   17 taban, x ≤ 3 000 000: {'tuttu' if v6 else 'TUTMADI'}")
say()
say(f"süre {time.time()-t0:.0f} s")
open("test2_sonuc.txt", "w").write("\n".join(out) + "\n")
json.dump({f"{b},{a}": list(v) for (b, a), v in VERI.items() if b <= 2001}, open("test2_veri_b2001.json", "w"))
