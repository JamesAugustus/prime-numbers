# Asal kareleri, p ≤ 1600: sınıf formülleri. Tek çekirdek.
import numpy as np, json, time
from fractions import Fraction as Fr
exec(open("kareler.py").read().split("say(\"ASAL KARELERİNİN PENCERESİ")[0])
src = open("kareler2.py").read(); exec(src[src.index("def hizli(p):"):src.index("eski = {}")])
t0 = time.time(); out = []
def say(s=""): print(s, flush=True); out.append(s)
V = {int(k): v for k, v in json.load(open("kareler2_veri.json")).items()}
for p in asallar(1600):
    if p >= 5 and p not in V: V[p] = hizli(p)
json.dump({str(p): V[p] for p in V}, open("kareler3_veri.json", "w"))
say(f"ASAL KARELERİ, p ≤ 1600: {len(V)} asal; iki çözümlü {sum(1 for v in V.values() if len(v[1]) == 2)}, tek çözümlü {sum(1 for v in V.values() if len(v[1]) == 1)}; Δ(α) dağılımı {dict((d, sum(1 for v in V.values() if v[2] == d)) for d in (0, 1))}")
def uydur(ps):
    us = [4, 3, 2, 1, 0]; n = 5
    M = [[Fr(p)**e for e in us] + [Fr(V[p][0] - p**5)] for p in ps[:n]]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i: M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]
def yaz(k): return "p⁵ + " + " + ".join(f"({c})p^{e}" if e else f"({c})" for c, e in zip(k, (4, 3, 2, 1, 0)))
bulunan = {}
for mod in (6, 12, 36, 72, 108, 144, 216):
    sat = []
    for c in sorted({p % mod for p in V if p >= 7}):
        ps = [p for p in V if p % mod == c and p >= 7]
        if len(ps) < 7: sat.append((c, len(ps), None, None)); continue
        k = uydur(ps); tutan = sum(1 for p in ps[5:] if sum(co * Fr(p)**e for co, e in zip(k, (4, 3, 2, 1, 0))) == V[p][0] - p**5)
        sat.append((c, len(ps), k if tutan == len(ps) - 5 else None, tutan))
    tam = [s for s in sat if s[2] is not None]; az = [s for s in sat if s[3] is None]; boz = [s for s in sat if s[3] is not None and s[2] is None]
    say(f"mod {mod}: {len(sat)} sınıf; formül tam tutan {len(tam)}, tutmayan {len(boz)} {[s[0] for s in boz][:12]}, asalı az olan {len(az)}")
    if mod in (6, 36, 72):
        gr = {}
        for c, nps, k, tutan in tam: gr.setdefault(tuple(k), []).append((c, nps))
        for k, cs in gr.items(): say(f"     α = {yaz(k)}   sınıflar {[c for c, _ in cs]} (asal sayısı {sum(n for _, n in cs)})")
    bulunan[mod] = sat
say(f"süre {time.time()-t0:.0f} s")
open("kareler3_sonuc.txt", "w").write("\n".join(out) + "\n")
