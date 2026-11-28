#!/usr/bin/env python3
# Mac'in ayrı koşusu (ek testler): simgesel sonuçların, ondan bağımsız kesin hesapla (genel.py) geniş aralıkta karşılaştırılması.
#   C: a = 3, 4: tek 5 ≤ b ≤ 200 001 için n₀, Δ(n₀) ve çözüm sayısı, sınıf tablosuyla (birlesik_a3/4.json) aynı mı
#   D: a = 6: tek 5 ≤ b ≤ 400 001 için atlayan (Δ(n₀) = 6) ve çözümsüz tabanlar; simgesel a = 6 sonucu gelince onunla karşılaştırılacak
import sys, os, json, time, math
from fractions import Fraction as F
YER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(YER, "..", "genel_kuvvet"))
from genel import Taban
out = []; t0 = time.time()
def say(s=""): print(s, flush=True); out.append(s)
say("EK TESTLER (Mac): simgesel sonuçların bağımsız kesin hesapla karşılaştırılması; program ek_test.py")
for a in (3, 4):
    S = [(M, c, [F(x) for x in co], d, k, duz, b0) for M, c, co, d, k, duz, b0 in json.load(open(os.path.join(YER, f"birlesik_a{a}.json")))]
    kova = {}
    for x in S: kova.setdefault(x[0], {})[x[1]] = x
    mods = sorted(kova); uy = 0; n0_uymayan = []; coz_uymayan = []; yok = []
    for b in range(5, 200002, 2):
        x = None
        for M in mods:
            x = kova[M].get(b % M)
            if x: break
        if x is None: yok.append(b); continue
        cz, _, ilk = Taban(b).cozumler(a, tam=True)
        bek = sum(k * b ** i for i, k in enumerate(x[2]))
        if ilk[0] != bek or ilk[1] != x[3]: n0_uymayan.append(b)
        elif len(cz) != x[4]: coz_uymayan.append(b)
        else: uy += 1
        if b % 40000 == 1: print(f"   a = {a}: b = {b} …", flush=True)
    say(f"C  a = {a}: {uy} tabanda n₀, Δ(n₀) ve çözüm sayısı sınıf tablosuyla aynı; n₀ uymayan {n0_uymayan[:20]}; yalnız çözüm sayısı uymayan {coz_uymayan[:20]}; sınıfı bulunmayan {len(yok)}   ({time.time()-t0:.0f} s)")
atl = []; bos = []
for b in range(5, 400002, 2):
    cz, _, ilk = Taban(b).cozumler(6, tam=True)
    if ilk[1] == 6: atl.append(b)
    if not cz: bos.append(b)
    if b % 50000 == 1: print(f"   a = 6: b = {b} … atlayan {len(atl)}", flush=True)
def ekob(L):
    g = 0
    for i in range(1, len(L)): g = math.gcd(g, L[i] - L[0])
    return g
say(f"D  a = 6, tek 5 ≤ b ≤ 400 001: atlayan taban {len(atl)}; çözümsüz taban {len(bos)}; çözümsüzlerin hepsi atlayan mı: {set(bos) <= set(atl)}")
say(f"   ilk yirmisi: {bos[:20]}")
for M in (2520, 5040, 27720, 55440, 138600, 277200, 360360):
    K = sorted(set(b % M for b in bos)); say(f"   {M}'e göre kalan sayısı: {len(K)}{'  ' + str(K) if len(K) <= 14 else ''}")
say(f"   farkların en büyük ortak böleni: {ekob(bos) if len(bos) > 1 else '–'};  süre {time.time()-t0:.0f} s")
open(os.path.join(YER, "ek_test_sonuc.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
json.dump({"atlayan": atl, "cozumsuz": bos}, open(os.path.join(YER, "ek_test_a6_atlama.json"), "w"))
