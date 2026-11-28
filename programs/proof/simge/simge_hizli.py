#!/usr/bin/env python3
# Simgesel kesin hesap: genel.py'deki blok taramasını tek bir taban için değil, bütün bir sınıf için yürütür.
#   b = M·t + c, t simge. Her karşılaştırma "her t ≥ t0 için" kanıtlanır: kaydırılmış polinomun bütün katsayıları aynı işaretli.
#   Bir tam kısım sınıfta polinom değilse sınıf bölünür (Bol). t < t0 tabanları tek tek kesin hesapla (genel.py) denetlenir.
# Sonuç (her sınıf için, her t ≥ t0): G_a'nın banda düştüğü bütün m'ler; bütün çözüm satırları; ilk yetişme satırı n₀ ve oradaki Δ.
# Kullanım:  python3 simge.py A [M C]        A kuvveti; M, C verilirse yalnız o sınıftan başlar (yoksa 6'ya göre 1, 3, 5)
import sys, os, json, time, math, functools
from gmpy2 import mpq as Fr
YER = os.path.dirname(os.path.abspath(__file__))
for yol in (YER, os.path.join(YER, "..", "pencere_kuvvet"), os.path.join(YER, "..", "genel_kuvvet")):
    sys.path.insert(0, yol)
from kareler_sertifika_hizli import Poly, P, T
from genel import Taban
sys.setrecursionlimit(20000)

class BuyukT(Exception): pass                     # bu t0 ile işaret kanıtlanamadı: t0 büyütülür
class Sinirsiz(Exception): pass                   # dal sayısı tabanla büyüyor
class Bol(Exception):                             # tam kısım sınıfta polinom değil: sınıf q'ya bölünmeli
    def __init__(self, q): self.q = q

SIFIR = Poly([0])
def derece(p): return len(p.c) - 1
def bolme(x, s):                                  # x = s·Q + R, derece R < derece s
    x = list(P(x).c); s = list(P(s).c); n = len(s) - 1; q = [Fr(0)] * max(1, len(x) - n)
    for i in range(len(x) - 1, n - 1, -1):
        k = x[i] / s[n]; q[i - n] = k
        for j in range(n + 1): x[i - n + j] -= k * s[j]
    return Poly(q), Poly(x[:n] if n else [])
def tamdegerli(p, t0):
    return all(p(t).denominator == 1 for t in range(t0, t0 + max(derece(p), 0) + 2))
def en_kucuk_asal(n):
    d = 2
    while d * d <= n:
        if n % d == 0: return d
        d += 1
    return n

class Simge:
    def __init__(self, a, M, c, t0):
        self.a, self.M, self.c0, self.t0 = a, M, c, t0
        self.b = M * T + c; self.r = (self.b - 1) * Fr(1, 2)
        self._P = [Poly([1])]; self._A = {}; self._ar = {}; self.dugum = 0; self.duz = []
        self.Jtop = 2 * a + 2; self.lo = -((a + 2) // 2); self.hi = a          # bant: −⌈(a+1)/2⌉ ≤ G ≤ a
    # ---- kanıtlı işaret
    def sgn(self, p):
        p = P(p)
        if not p.c: return 0
        s = p.shift(self.t0).c
        if s[0] > 0 and all(x >= 0 for x in s): return 1
        if s[0] < 0 and all(x <= 0 for x in s): return -1
        raise BuyukT()
    def cmp(self, p, q): return self.sgn(P(p) - P(q))
    def enk(self, L):
        L = list(L); m = L[0]
        for x in L[1:]:
            if self.cmp(x, m) < 0: m = x
        return m
    def enb(self, L):
        L = list(L); m = L[0]
        for x in L[1:]:
            if self.cmp(x, m) > 0: m = x
        return m
    def nn(self, p):                               # kanıtlı p ≥ 0 (her t ≥ t0)
        return all(x >= 0 for x in P(p).shift(self.t0).c)
    def poz(self, p):
        s = P(p).shift(self.t0).c
        return bool(s) and s[0] > 0 and all(x >= 0 for x in s)
    # ---- taban büyüklükleri
    def pw(self, J):
        while len(self._P) <= J: self._P.append(self._P[-1] * self.b)
        return self._P[J]
    def cJ(self, J): return (self.pw(J) - 1) * Fr(1, 2)
    def A(self, J):
        if J not in self._A:
            geo = SIFIR
            for i in range(J): geo = geo + self.pw(i)
            self._A[J] = (J * self.pw(J) - geo) * Fr(1, 2)
        return self._A[J]
    # ---- tam kısım ⌊x/s⌋, s > 0
    def kat(self, x, s):
        x = P(x); s = P(s)
        Q, _ = bolme(x, s)
        v = Q(self.t0); f = v - math.floor(v); Q2 = Q - f
        if not tamdegerli(Q2, self.t0):
            q = 1
            for k in Q.c[1:]: q = q * k.denominator // math.gcd(q, k.denominator)
            if q == 1: q = 2
            raise Bol(q)
        for k in (0, -1, 1):
            F = Q2 + k; R = x - s * F
            if self.nn(R) and self.poz(s - R): return F
        raise BuyukT()
    # ---- blok aralıkları (genel.py'deki aralik'in simgesel hâli)
    def aralik(self, tur, a, J):
        key = (tur, a, J)
        if key in self._ar: return self._ar[key]
        b, r = self.b, self.r
        if J == 0: res = None if tur == "ust" else (SIFIR, SIFIR)
        else:
            J1 = J - 1; p = self.pw(J1); c = self.cJ(J1); s = self.A(J1) - a * p; L = []
            if tur in ("tam", "alt"):
                f = self.aralik("tam", a, J1); e = (r - 1) * s; sg = self.sgn(s)
                L.append((f[0] + (e if sg < 0 else 0), f[1] + (e if sg > 0 else 0)))
                g = self.aralik("alt", a, J1); L.append((g[0] + r * s, g[1] + r * s))
            if tur in ("tam", "ust"):
                h = self.aralik("ust", a - 1, J1)
                if h is not None: L.append((h[0] + r * s - c, h[1] + r * s - c))
                f2 = self.aralik("tam", a - 1, J1); s2 = s + p; k0 = c - (r + 1) * p + 1
                v1 = (r + 1) * s2 + k0; v2 = (b - 1) * s2 + k0
                lo_, hi_ = (v1, v2) if self.sgn(s2) >= 0 else (v2, v1)
                L.append((f2[0] + lo_, f2[1] + hi_))
            res = (self.enk(x[0] for x in L), self.enb(x[1] for x in L))
        self._ar[key] = res; return res
    # ---- hane aralığı: taban + d·egim + [fmn, fmx] ile [lo, hi] kesişen d'ler, d0 ≤ d ≤ d1
    def d_aralik(self, taban, egim, fmn, fmx, d0, d1):
        x1 = self.lo - fmx - taban; x2 = self.hi - fmn - taban                 # gereken: x1 ≤ d·egim ≤ x2
        sg = self.sgn(egim); d0 = P(d0); d1 = P(d1)
        if sg == 0:
            if self.sgn(x1) > 0 or self.sgn(x2) < 0: return [], False
            lo_d, hi_d = d0, d1
        elif sg > 0: lo_d = -self.kat(-x1, egim); hi_d = self.kat(x2, egim)
        else:        lo_d = -self.kat(x2, -egim); hi_d = self.kat(-x1, -egim)
        lo_d = self.enb([lo_d, d0]); hi_d = self.enk([hi_d, d1]); n = hi_d - lo_d + 1
        if derece(n) <= 0:
            K = int(n(0)) if n.c else 0
            return [lo_d + k for k in range(max(K, 0))], False
        if self.sgn(n) <= 0: return [], False
        if sg != 0: raise Sinirsiz()
        return [lo_d, hi_d], True                                              # düz yol: yalnız iki uç tutulur
    def tara(self, tur, a, J, m0, g0, hane, out):
        R = self.aralik(tur, a, J)
        if R is None: return
        if self.sgn(g0 + R[1] - self.lo) < 0 or self.sgn(g0 + R[0] - self.hi) > 0: return
        self.dugum += 1
        if self.dugum > 20000: raise Sinirsiz()
        if J == 0:
            assert derece(g0) <= 0; out.append((m0, int(g0(0)) if g0.c else 0, hane)); return
        b, r = self.b, self.r; J1 = J - 1; p = self.pw(J1); c = self.cJ(J1); s = self.A(J1) - a * p
        if tur in ("tam", "alt"):
            f = self.aralik("tam", a, J1)
            ds, duz = self.d_aralik(g0, s, f[0], f[1], 0, r - 1)
            if duz: self.duz.append((m0 + ds[0] * p, m0 + ds[1] * p, g0))
            for d in ds: self.tara("tam", a, J1, m0 + d * p, g0 + d * s, hane + [d], out)
            self.tara("alt", a, J1, m0 + r * p, g0 + r * s, hane + [r], out)
        if tur in ("tam", "ust"):
            self.tara("ust", a - 1, J1, m0 + r * p, g0 + r * s - c, hane + [r], out)
            f2 = self.aralik("tam", a - 1, J1); s2 = s + p; k0 = c - (r + 1) * p + 1
            ds, duz = self.d_aralik(g0 + k0, s2, f2[0], f2[1], r + 1, b - 1)
            if duz: self.duz.append((m0 + ds[0] * p, m0 + ds[1] * p, g0 + k0 + ds[0] * s2))
            for d in ds: self.tara("tam", a - 1, J1, m0 + d * p, g0 + d * s2 + k0, hane + [d], out)
    def kappa_art(self, hane):                     # κ(m + 1); m'nin haneleri (büyükten küçüğe) hane
        h = list(hane); i = len(h) - 1
        while True:
            if self.sgn(h[i] - (self.b - 1)) < 0: h[i] = h[i] + 1; break
            h[i] = SIFIR; i -= 1; assert i >= 0
        e = 0; k = 0
        for d in reversed(h):
            sg = self.sgn(P(d) - self.r); e = 1 if (sg > 0 or (sg == 0 and e == 1)) else 0; k += e
        return k
    def calis(self):
        a = self.a; out = []
        self.tara("tam", a, self.Jtop, SIFIR, SIFIR, [], out)
        out.sort(key=functools.cmp_to_key(lambda x, y: self.cmp(x[0], y[0])))
        coz = []; ilk = None
        for m0, g, hane in out:
            if not m0.c: continue
            d0 = 2 * g; d1 = 2 * g + self.kappa_art(hane) - a
            if 0 <= d0 <= a - 1: coz.append((2 * m0, d0))
            if 0 <= d1 <= a - 1: coz.append((2 * m0 + 1, d1))
            if ilk is None:
                if d0 >= 0: ilk = (2 * m0, d0)
                elif d1 >= 0: ilk = (2 * m0 + 1, d1)
        return dict(ilk=ilk, coz=coz, duz=list(self.duz), aday=len(out), dugum=self.dugum, t0=self.t0)

def b_cinsinden(pol, M, c):                        # t'nin polinomunu b'nin polinomuna çevir (t = (b − c)/M)
    res = SIFIR; x = (T - c) * Fr(1, M)
    for k in reversed(P(pol).c): res = res * x + k
    return res
def yaz(pol): return [str(k) for k in P(pol).c]

def sinif_coz(a, M, c, t0=2, tmax=200000):
    while True:
        try: return Simge(a, M, c, t0).calis()
        except BuyukT:
            t0 = 4 * t0 + 4
            if t0 > tmax: raise

def kucukler(a, M, c, r):                          # t < t0 tabanlarını tek tek kesin hesapla karşılaştır
    uymayan = []
    for t in range(0, r["t0"]):
        b = M * t + c
        if b < 5: continue
        cz, _, ilk = Taban(b).cozumler(a, tam=True)
        bek = (int(r["ilk"][0](t)), r["ilk"][1]); bcz = sorted(int(p(t)) for p, _ in r["coz"])
        if ilk != bek or (not r["duz"] and cz != bcz): uymayan.append(b)
    return uymayan

import pickle
ARA = {"yol": None, "kayit": {}, "f": None}
def ara_ac(yol):
    ARA["yol"] = yol
    if os.path.exists(yol):
        with open(yol, "rb") as f:
            while True:
                try: k, v = pickle.load(f); ARA["kayit"][k] = v
                except Exception: break                     # yarım kalan son kayıt atlanır
    ARA["f"] = open(yol, "ab")
    print(f"ara kayıt: {len(ARA['kayit'])} düğüm hazır ({os.path.basename(yol)})", flush=True)
def ara_yaz(k, v):
    if ARA["f"] is None: return
    pickle.dump((k, v), ARA["f"]); ARA["f"].flush()
UYM = {}
def agac(a, M, c, sonuc, say, derin=0, Mmax=10 ** 13):
    eski = ARA["kayit"].get((M, c))
    if eski is not None and eski[0] == "Y":
        sonuc.append((M, c, eski[1])); say[0] += 1; UYM[(M, c)] = eski[2]; return
    if eski is not None and eski[0] == "B":
        say[1] += 1; q = eski[1]
        if M * q > Mmax: sonuc.append((M, c, "modul siniri")); return
        for i in range(q): agac(a, M * q, c + M * i, sonuc, say, derin + 1, Mmax)
        return
    try:
        r = sinif_coz(a, M, c)
        u = kucukler(a, M, c, r) if not isinstance(r, str) else []
        sonuc.append((M, c, r)); say[0] += 1; UYM[(M, c)] = u; ara_yaz((M, c), ("Y", r, u))
    except Bol as e:
        say[1] += 1
        q = en_kucuk_asal(e.q); ara_yaz((M, c), ("B", q))
        if M * q > Mmax: sonuc.append((M, c, "modul siniri")); return
        for i in range(q): agac(a, M * q, c + M * i, sonuc, say, derin + 1, Mmax)
    except Sinirsiz: sonuc.append((M, c, "sinirsiz"))
    except BuyukT: sonuc.append((M, c, "t0 siniri"))

def imza(M, c, r):                                 # sınıfın b cinsinden kimliği: n₀ polinomu, Δ(n₀), çözüm polinomları
    if isinstance(r, str): return ("!", r, M, c)
    return (tuple(yaz(b_cinsinden(r["ilk"][0], M, c))), r["ilk"][1], tuple(sorted((tuple(yaz(b_cinsinden(p, M, c))), d) for p, d in r["coz"])), len(r["duz"]) > 0)

def sadelestir(sonuc):                             # aynı kimlikli kardeş sınıfları birleştir
    D = {(M, c): (imza(M, c, r), r) for M, c, r in sonuc}
    degisti = True
    while degisti:
        degisti = False
        for (M, c) in sorted(D, key=lambda x: -x[0]):
            if (M, c) not in D or D[(M, c)][0][0] == "!": continue
            for q in sorted({p for p in range(2, 60) if M % p == 0 and all(p % k for k in range(2, p))}):
                M2 = M // q
                if M2 % 2: continue
                kard = [(M, (c % M2) + M2 * i) for i in range(q)]
                if all(k in D and D[k][0] == D[(M, c)][0] for k in kard):
                    im, r = D[(M, c)]; t0b = max(D[k][1]["t0"] * M + k[1] for k in kard)
                    for k in kard: del D[k]
                    r2 = dict(r); r2["b0"] = t0b; D[(M2, c % M2)] = (im, r2); degisti = True; break
    return D

if __name__ == "__main__":
    a = int(sys.argv[1]); t_bas = time.time()
    bas = [(int(sys.argv[2]), int(sys.argv[3]))] if len(sys.argv) >= 4 else [(6, 1), (6, 3), (6, 5)]
    etiket = f"a{a}" + (f"_{bas[0][0]}_{bas[0][1]}" if len(sys.argv) >= 4 else "")
    if os.path.exists(os.path.join(YER, f"simge_{etiket}.json")) and len(sys.argv) >= 4:      # başka makinede bitmiş parça: yeniden koşma
        print("zaten var:", etiket); sys.exit(0)
    if len(sys.argv) >= 4:                                   # her parça tek makinenin: sahiplik işareti; ince parça, kaba parçası bitmişse koşmaz
        import socket
        ben = socket.gethostname(); M0, c0 = bas[0]
        import glob
        for f in glob.glob(os.path.join(YER, f"simge_a{a}_*_*.json")):          # bu sınıfı içeren daha kaba bir parça bitmişse koşma
            try: M1, c1 = map(int, os.path.basename(f)[:-5].split("_")[2:4])
            except Exception: continue
            if M1 < M0 and M0 % M1 == 0 and c0 % M1 == c1: print("kaba parça bitmiş:", etiket); sys.exit(0)
        sahip = os.path.join(YER, f"sahip_{etiket}")
        if os.path.exists(sahip):
            kim = open(sahip).read().strip()
            if kim and kim != ben: print("başka makinede:", etiket, kim); sys.exit(0)
        open(sahip, "w").write(ben)
    sonuc = []; say = [0, 0]
    ara_ac(os.path.join(YER, f"ara_{etiket}.pkl"))
    for M, c in bas: agac(a, M, c, sonuc, say)
    ham = len(sonuc); kotu = [(M, c, r) for M, c, r in sonuc if isinstance(r, str)]
    uym = {k: u for k, u in UYM.items() if u}
    D = sadelestir(sonuc)
    satirlar = []; kayit = []
    for (M, c) in sorted(D, key=lambda x: (x[1] % 6, x[0], x[1])):
        im, r = D[(M, c)]
        if im[0] == "!": satirlar.append(f"  b ≡ {c} (mod {M}): {im[1]}"); kayit.append([M, c, None, im[1]]); continue
        b0 = r.get("b0", r["t0"] * M + c)
        satirlar.append(f"  b ≡ {c:9d} (mod {M:9d}):  n₀ = " + "  ".join(reversed(im[0])) + f"   Δ(n₀) = {im[1]}   çözüm {len(im[2])}{' + düz yol' if im[3] else ''}   {'ATLAMA' if im[1] == a else ''}   b ≥ {b0}")
        kayit.append([M, c, list(im[0]), im[1], len(im[2]), im[3], b0])
    mods = sorted(set(M for (M, c) in D)); ekok = 1
    for m in mods: ekok = ekok * m // math.gcd(ekok, m)
    atl = [(M, c) for (M, c) in D if D[(M, c)][0][0] != "!" and D[(M, c)][0][1] == a]
    cozumsuz = [(M, c) for (M, c) in D if D[(M, c)][0][0] != "!" and not D[(M, c)][0][2] and not D[(M, c)][0][3]]
    bas_s = [f"SİMGESEL KESİN HESAP, a = {a} (program simge.py). Başlangıç sınıfları {bas}.",
             f"sınıf: {len(D)} (birleştirmeden önce {ham}); bölünme {say[1]}; kanıtlanamayan {len(kotu)}; süre {time.time()-t_bas:.0f} s",
             f"modüller: {mods if len(mods) <= 40 else str(mods[:40]) + ' …'}; en küçük ortak kat {ekok}",
             f"atlama sınıfları (Δ(n₀) = a): {sorted(atl, key=lambda x: (x[0], x[1]))}",
             f"hiç çözümü olmayan sınıflar: {sorted(cozumsuz, key=lambda x: (x[0], x[1]))}",
             f"düz yol sınıfı: {sum(1 for k in D if D[k][0][0] != '!' and D[k][0][3])}",
             f"t < t0 tabanlarından kesin hesaba uymayan: {sorted(set(b for u in uym.values() for b in u))[:60]}",
             f"kanıtlanamayanlar: {[(M, c, r) for M, c, r in kotu][:20]}", ""]
    print("\n".join(bas_s)); print("\n".join(satirlar[:60]))
    for uz, icerik in ((".txt", "\n".join(bas_s + satirlar) + "\n"), (".json", json.dumps(kayit, default=lambda o: int(o) if type(o).__name__ == "mpz" else str(o)))):      # önce geçici ada, sonra yerine: yarım dosya görünmez
        yol = os.path.join(YER, f"simge_{etiket}{uz}")
        with open(yol + ".gecici", "w", encoding="utf-8") as f: f.write(icerik)
        os.replace(yol + ".gecici", yol)
