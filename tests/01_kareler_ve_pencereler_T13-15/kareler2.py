# Asal karelerinin penceresi, p ≤ 700: hızlı arama (kapalı toplamla p³ ve p² adımları, sonra 12p² satır ince tarama). Tek çekirdek.
import numpy as np, re, time
from fractions import Fraction as Fr
exec(open("kareler.py").read().split("say(\"ASAL KARELERİNİN PENCERESİ")[0])     # ds, F, E_kapali, ince, asallar
t0 = time.time(); out = []
def say(s=""): print(s, flush=True); out.append(s)
def hizli(p):
    D = lambda n: E_kapali(n, p) - 2 * n
    n = p ** 5
    while D(n + p ** 3) < -3 * p * p: n += p ** 3
    while D(n) < -2 * p * p: n += p * p
    k, d = ince(p, 2, n - 2 * p * p, 12 * p * p)
    assert d[0] < 0 and (d >= 0).any()
    i = int(np.argmax(d >= 0)); son = np.nonzero(d <= 1)[0]
    assert son[-1] < len(d) - 4 * p * p
    return int(k[i]), [int(v) for v in k[(d >= 0) & (d <= 1)]], int(d[i])
eski = {}
for line in open("kareler_sonuc.txt"):
    m = re.match(r"\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\[.*?\])\s+(\d+)", line)
    if m: eski[int(m.group(1))] = (int(m.group(3)), eval(m.group(5)), int(m.group(6)))
V = {p: hizli(p) for p in asallar(700) if p >= 5}
say("ASAL KARELERİNİN PENCERESİ, p ≤ 700 (Kasım 2026)")
say(f"hızlı arama, 6p³ satırlık geniş taramayla (p ≤ 157, {len(eski)} asal) aynı mı: " + ("evet" if all(V[p] == eski[p] for p in eski) else "HAYIR"))
say(f"asal sayısı {len(V)}; çözüm sayısı dağılımı: " + str({c: sum(1 for v in V.values() if len(v[1]) == c) for c in (1, 2, 3)}) + f"; iki çözümlü asallar: {[p for p in V if len(V[p][1]) == 2]}")
say()
def uydur(ps, derece=4):
    us = list(range(derece, -1, -1)); n = len(us)
    M = [[Fr(p)**e for e in us] + [Fr(V[p][0] - p**5)] for p in ps[:n]]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i: M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]
def yaz(k): return " + ".join(f"({c})p^{e}" for c, e in zip(k, (4, 3, 2, 1, 0)))
for mod in (6, 12, 18, 36, 72):
    say(f"p mod {mod} sınıfları (ilk beş asaldan çözülür, kalanlarda sınanır):")
    for c in sorted({p % mod for p in V if p >= 7}):
        ps = [p for p in V if p % mod == c and p >= 7]
        if len(ps) < 7: say(f"   sınıf {c:2d}: asal az ({len(ps)})"); continue
        k = uydur(ps); tutan = sum(1 for p in ps[5:] if sum(co * Fr(p)**e for co, e in zip(k, (4, 3, 2, 1, 0))) == V[p][0] - p**5)
        say(f"   sınıf {c:2d} ({len(ps)} asal): α − p⁵ = {yaz(k) if tutan == len(ps) - 5 else '—'}   kalan {len(ps) - 5} asalın {tutan}'inde tam")
    say()
say(f"süre {time.time()-t0:.0f} s")
open("kareler2_sonuc.txt", "w").write("\n".join(out) + "\n")
import json; json.dump({str(p): V[p] for p in V}, open("kareler2_veri.json", "w"))
