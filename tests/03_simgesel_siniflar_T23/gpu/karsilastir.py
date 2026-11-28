# Kartın doğrudan sayımı (gpu_sonuc.txt) ile iki bağımsız yolun karşılaştırması: genel.py (tek taban kesin hesap) ve simgesel sınıf tabloları.
import sys, os, json
from fractions import Fraction as F
YER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(YER, "..", "..", "genel_kuvvet"))
from genel import Taban
S = {}
for a in range(1, 7):
    f = os.path.join(YER, "..", f"birlesik_a{a}.json")
    if os.path.exists(f): S[a] = [(M, c, [F(x) for x in co], d, k) for M, c, co, d, k, *_ in json.load(open(f))]
def sinif(a, b):
    for M, c, co, d, k in S.get(a, []):
        if b % M == c: return sum(x * b ** i for i, x in enumerate(co)), d, k
    return None
out = []; say = {}; bozan = []; sk = {}
for s in open(os.path.join(YER, sys.argv[1] if len(sys.argv) > 1 else "gpu_sonuc.txt")):
    b, a, n0, d0, k, ilk, son = map(int, s.split())
    cz, _, il = Taban(b).cozumler(a, tam=True)
    g = (n0, d0, k, ilk if k else None, son if k else None) == (il[0], il[1], len(cz), cz[0] if cz else None, cz[-1] if cz else None)
    say[a] = say.get(a, 0) + 1
    if not g: bozan.append((b, a))
    x = sinif(a, b) if b >= 5 else None
    if x is not None:
        t = sk.setdefault(a, [0, 0, []]); t[0] += 1
        if (x[0], x[1]) == (n0, d0): t[1] += 1
        else: t[2].append(b)
out.append("KART (doğrudan sayım) ile iki bağımsız yolun karşılaştırması; program karsilastir.py")
out.append(f"kartın saydığı (b, a) çifti: {sum(say.values())}  ({', '.join(f'a = {a}: {n}' for a, n in sorted(say.items()))})")
out.append(f"genel.py ile n₀, Δ(n₀), çözüm sayısı, ilk ve son çözüm aynı olmayan: {bozan if bozan else 'yok'}")
for a, (t, u, L) in sorted(sk.items()):
    out.append(f"simgesel sınıf tablosu a = {a}: {t} tabanın {u}'ünde n₀ ve Δ(n₀) aynı; uymayan {L}")
print("\n".join(out)); open(os.path.join(YER, (sys.argv[2] if len(sys.argv) > 2 else "karsilastir_sonuc.txt")), "w").write("\n".join(out) + "\n")
