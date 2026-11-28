# Sınıf ağacı: ilk yetişme satırı n*(b^a), b ≡ c (mod M) sınıfında b'nin polinomu mu? Değilse sınıf küçük asallarla bölünür.
from genel import Taban
from fractions import Fraction as F
import sys, time, json
ALFA = {}
def alfa(b, a):
    if (b, a) not in ALFA:
        cz, _, ilk = Taban(b).cozumler(a, tam=True); ALFA[(b, a)] = (ilk[0], ilk[1], len(cz), (cz[0] if cz else None), (cz[-1] if cz else None))
    return ALFA[(b, a)]
def poly_mu(a, M, c, kac=4, bmin=60, neyi=0):
    D = 2 * a + 1; t0 = max(0, -(-(bmin - c) // M)); ts = list(range(t0, t0 + D + 1 + kac))
    v = [alfa(M * t + c, a)[neyi] for t in ts]
    d = v[:]
    for _ in range(D + 1): d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    if any(d): return None
    # Newton ile t'nin polinomu, sonra b = M t + c'ye çevir
    xs = [F(M * t + c) for t in ts[:D + 1]]; ys = [F(x) for x in v[:D + 1]]
    co = [F(0)] * (D + 1)                      # Lagrange (küçük derece)
    for i in range(D + 1):
        num = [F(1)]; den = F(1)
        for j in range(D + 1):
            if i == j: continue
            num = [F(0)] + num
            for k in range(len(num) - 1): num[k] -= xs[j] * num[k + 1]
            den *= xs[i] - xs[j]
        for k in range(len(num)): co[k] += ys[i] * num[k] / den
    return co                                   # co[k] = b^k katsayısı
CARPAN = list(range(2, 31))
def agac(a, M, c, derinlik, sonuc, Mmax=10 ** 9):
    co = poly_mu(a, M, c)
    if co is not None:
        sonuc.append((M, c, co)); return
    if M > Mmax or derinlik > 7:
        sonuc.append((M, c, None)); return
    en = None
    for q in CARPAN:                                  # en küçük çarpan: bütün alt sınıflar polinom
        kac = sum(poly_mu(a, M * q, c + M * i) is not None for i in range(q))
        if kac == q:
            for i in range(q): sonuc.append((M * q, c + M * i, poly_mu(a, M * q, c + M * i)))
            return
        if kac and (en is None or kac / q > en[0]): en = (kac / q, q)
    q = en[1] if en else 2
    for i in range(q): agac(a, M * q, c + M * i, derinlik + 1, sonuc, Mmax)
def sadelestir(a, sonuc):
    # her sınıfın modülünü, polinom aynı kaldıkça, asal çarpanlarına bölerek küçült; sonra aynı sınıfları birleştir
    def carpanlar(n):
        f = []; d = 2
        while d * d <= n:
            while n % d == 0: f.append(d); n //= d
            d += 1
        if n > 1: f.append(n)
        return sorted(set(f))
    yeni = {}
    for M, c, co in sonuc:
        if co is None: yeni[(M, c)] = None; continue
        degisti = True
        while degisti:
            degisti = False
            for q in carpanlar(M):
                M2 = M // q
                if M2 % 6: continue
                co2 = poly_mu(a, M2, c % M2)
                if co2 is not None and co2 == co:
                    M, c = M2, c % M2; degisti = True; break
        yeni[(M, c)] = co
    return [(M, c, co) for (M, c), co in yeni.items()]
if __name__ == "__main__":
    a = int(sys.argv[1]); t0 = time.time(); sonuc = []
    for c in (1, 5): agac(a, 6, c, 0, sonuc)
    ham = len(sonuc); sonuc = sadelestir(a, sonuc)
    sonuc.sort(key=lambda x: (x[1] % 6, x[0], x[1]))
    mods = sorted(set(m for m, _, _ in sonuc)); ekok = 1
    from math import gcd
    for m in mods: ekok = ekok * m // gcd(ekok, m)
    print(f"a = {a}: {len(sonuc)} sınıf (sadeleşmeden önce {ham}); modüller {mods}; en küçük ortak kat {ekok}; polinom olmayan {sum(co is None for _, _, co in sonuc)}; süre {time.time()-t0:.1f} s; {len(ALFA)} değer")
    for M, c, co in sonuc:
        if co is None: print(f"  b ≡ {c} (mod {M}): polinom değil"); continue
        t1 = max(0, -(-(60 - c) // M)); dl = sorted(set(alfa(M * t + c, a)[1] for t in range(t1, t1 + 6)))
        print(f"  b ≡ {c:7d} (mod {M:7d}):  " + "  ".join(str(x) for x in reversed(co)) + f"     Δ(n*) = {dl}")
    json.dump([(M, c, None if co is None else [str(x) for x in co]) for M, c, co in sonuc], open(f"sinif_a{a}.json", "w"))
