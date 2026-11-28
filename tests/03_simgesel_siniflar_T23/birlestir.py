# Simgesel sonuçların birleştirilmesi: parçaları (ayrı başlangıç sınıfları) tek listeye getirir, kardeş sınıfları birleştirir,
# kalıtımı (üst katsayılar bir önceki kuvvetten) sınıf sınıf denetler. Kullanım: python3 birlestir.py A [parça_dizini]
import sys, os, json, glob, math
from fractions import Fraction as F
YER = os.path.dirname(os.path.abspath(__file__))
def yukle(a, dizin=None):
    if dizin:
        L = []
        for f in sorted(glob.glob(os.path.join(dizin, f"simge_a{a}_*.json"))): L += json.load(open(f))
        return L
    return json.load(open(os.path.join(YER, f"simge_a{a}.json")))
def asallar(n):
    f = set(); d = 2
    while d * d <= n:
        while n % d == 0: f.add(d); n //= d
        d += 1
    if n > 1: f.add(n)
    return sorted(f)
def birlestir(L):
    D = {}
    for x in L:
        M, c = x[0], x[1]
        D[(M, c)] = (None, x[3]) if x[2] is None else ((tuple(x[2]), x[3], x[4], x[5]), x[6])
    degisti = True
    while degisti:
        degisti = False
        for (M, c) in sorted(D, key=lambda k: -k[0]):
            if (M, c) not in D or D[(M, c)][0] is None: continue
            for q in asallar(M):
                M2 = M // q
                if M2 % 2: continue
                kard = [(M, (c % M2) + M2 * i) for i in range(q)]
                if all(k in D and D[k][0] == D[(M, c)][0] for k in kard):
                    im = D[(M, c)][0]; b0 = max(D[k][1] for k in kard)
                    for k in kard: del D[k]
                    D[(M2, c % M2)] = (im, b0); degisti = True; break
    return D
def bul(D, b):
    for (M, c), v in D.items():
        if b % M == c: return v
    return None
if __name__ == "__main__":
    a = int(sys.argv[1]); dizin = sys.argv[2] if len(sys.argv) > 2 else None
    D = birlestir(yukle(a, dizin)); out = []
    def say(s=""): print(s); out.append(s)
    iyi = {k: v for k, v in D.items() if v[0] is not None}; kotu = {k: v for k, v in D.items() if v[0] is None}
    mods = sorted(set(M for M, c in iyi)); ekok = 1
    for m in mods: ekok = ekok * m // math.gcd(ekok, m)
    pm = {k: v for k, v in iyi.items() if k[1] % 3}; uc = {k: v for k, v in iyi.items() if k[1] % 3 == 0}
    say(f"BİRLEŞİK SONUÇ, a = {a} (program birlestir.py){' — parçalar: ' + dizin if dizin else ''}")
    say(f"sınıf sayısı: {len(iyi)} (b ≡ ±1 mod 6: {len(pm)}; b ≡ 3 mod 6: {len(uc)}); kanıtlanamayan: {len(kotu)} {sorted(kotu.items())[:8]}")
    say(f"modüller ({len(mods)}): {mods if len(mods) <= 45 else str(mods[:45]) + ' …'}")
    def us(n, p):
        e = 0
        while n % p == 0: n //= p; e += 1
        return e
    say(f"en küçük ortak kat: {ekok} = " + " · ".join(f"{p}^{us(ekok, p)}" for p in asallar(ekok)))
    say(f"en büyük geçerlilik eşiği b0: {max(v[1] for v in iyi.values())}")
    atl = sorted(k for k, v in iyi.items() if v[0][1] == a); bos = sorted(k for k, v in iyi.items() if v[0][2] == 0 and not v[0][3])
    say(f"atlama sınıfları (Δ(n₀) = a): {atl}")
    say(f"hiç çözümü olmayan sınıflar: {bos}")
    say(f"düz yol sınıfları: {sorted(k for k, v in iyi.items() if v[0][3])}")
    from collections import Counter
    say(f"çözüm sayısı dağılımı (sınıf sayısı): {sorted(Counter(v[0][2] for v in iyi.values()).items())};  Δ(n₀) dağılımı: {sorted(Counter(v[0][1] for v in iyi.values()).items())}")
    uc_ok = all([F(x) for x in v[0][0]] == [F(-2)] + [F(2, 3)] * (2 * a) + [F(1)] for v in uc.values())
    say(f"b ≡ 3 (mod 6): tek sınıf mı ve n₀ = b^(2a+1) + (2/3)(b^(2a) + … + b) − 2 mi: {len(uc) == 1 and uc_ok}")
    # kalıtım
    try:
        try: Dm = birlestir(yukle(a - 1, os.path.join(YER, f"hp_a{a-1}") if os.path.isdir(os.path.join(YER, f"hp_a{a-1}")) else None))
        except Exception: Dm = birlestir(yukle(a - 1))
        ok = 0; no = []
        for (M, c), v in iyi.items():
            co = [F(x) for x in v[0][0]]; uy = True
            for t in range(3, 43):
                w = bul(Dm, c + M * t)
                if w is None or w[0] is None or [F(x) for x in w[0][0]][1:] != co[3:]: uy = False; break
            if uy: ok += 1
            else: no.append((M, c))
        say(f"kalıtım (b^(2a+1) … b³ katsayıları = bir önceki kuvvetin b^(2a−1) … b katsayıları): {ok} sınıfta aynı, {len(no)} sınıfta değil {no[:10]}")
    except Exception as e: say(f"kalıtım denetlenemedi: {e}")
    open(os.path.join(YER, f"birlesik_a{a}.txt"), "w").write("\n".join(out) + "\n\n" + "\n".join(
        f"b ≡ {c} (mod {M}):  " + "  ".join(reversed(v[0][0])) + f"   Δ(n₀) = {v[0][1]}   çözüm {v[0][2]}   b ≥ {v[1]}" for (M, c), v in sorted(iyi.items(), key=lambda kv: (kv[0][1] % 6, kv[0][0], kv[0][1]))) + "\n")
    json.dump([[M, c, list(v[0][0]), v[0][1], v[0][2], v[0][3], v[1]] for (M, c), v in iyi.items()], open(os.path.join(YER, f"birlesik_a{a}.json"), "w"))
