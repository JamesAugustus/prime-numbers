# Karesiz olmayan kopyaların oku: pencereler ve "en uzağa düşen çarpan" kuralı, m ≤ 1000. Tahminler TAHMIN.txt. Tek çekirdek; parça parça tarama.
import numpy as np, time
t0 = time.time(); out = []
def say(s=""): print(s, flush=True); out.append(s)
def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def nb(b):
    if b % 2 == 0: return b**3 + b*b + b - 2
    if b % 6 == 1: return b**3 + (2*b*b + 2*b - 7) // 3
    if b % 6 == 3: return b**3 + (2*b*b + 2*b - 6) // 3
    return b**3 + (4*b*b + 5*b - 11) // 6
def E_parca(p, N, boy=4_000_000):                 # (ilk satır, E dizisi) parçaları
    top = 0
    for a0 in range(1, N + 1, boy):
        k = np.arange(a0, min(N, a0 + boy - 1) + 1, dtype=np.int64)
        e = np.cumsum((ds(k // 2, p) + ds((k + 1) // 2, p) - ds(k, p)) // (p - 1)) + top
        top = int(e[-1]); yield a0, e
def carpan(m):
    r = []; p = 2
    while p * p <= m:
        if m % p == 0:
            a = 0
            while m % p == 0: m //= p; a += 1
            r.append((p, a))
        p += 1
    if m > 1: r.append((m, 1))
    return r
MMAX = 1000
# 1. asal kuvvetlerinin pencereleri
pencere = {}                                       # (q, a) -> (α, ω, çözümler)
kuvvetler = sorted({(q, a) for m in range(2, MMAX + 1) for q, a in carpan(m) if a >= 2})
for q, a in kuvvetler:
    ref = 4**(a + 1) if q == 2 else q**(2 * a + 1); N = min(nb(q**a), 3 * ref)
    al = om = None; coz = []; son_eksi = 0
    for a0, e in E_parca(q, N):
        n = np.arange(a0, a0 + len(e), dtype=np.int64); D = e // a - n
        if al is None and (D >= 0).any(): al = int(n[np.argmax(D >= 0)])
        z = n[D == 0]; coz += [int(x) for x in z]
        w = np.nonzero(D <= 0)[0]
        if len(w): om = int(n[w[-1]])
    assert om < 0.6 * N or N == nb(q**a), (q, a, om, N)   # pencere taramanın çok içinde kapanıyor (ya da n(q^a)'ya kadar tam tarandı; ötesi lemma)
    pencere[(q, a)] = (al, om, coz)
say("KARESİZ OLMAYAN KOPYALARIN OKU: SONUÇLAR (Kasım 2026). Tahminler TAHMIN.txt, program kopya_oku.py")
say()
say(f"1. Asal kuvvetlerinin pencereleri (q^a ≤ {MMAX}, a ≥ 2; tarama 3·q^(2a+1)'e, q = 2'de 3·4^(a+1)'e kadar; pencere hep taramanın ilk yarısında kapanıyor)")
say("     q^a        α (ilk K ≥ n)   ω (son K ≤ n)   çözüm sayısı   α / q^(2a+1)   ω / q^(2a+1)")
for (q, a) in kuvvetler:
    al, om, coz = pencere[(q, a)]; ref = 4**(a + 1) if q == 2 else q**(2*a + 1)
    say(f"   {q:3d}^{a:<2d} = {q**a:4d}   {al:12d}   {om:12d}   {len(coz):8d}        {al/ref:.4f}         {om/ref:.4f}")
say("   2'nin kuvvetleri: α = 4^(a+1) − 4 mü? " + ", ".join(f"a={a}: {'evet' if pencere[(2,a)][0] == 4**(a+1) - 4 else 'HAYIR'}" for (q, a) in kuvvetler if q == 2))
say("   3'ün kuvvetleri: α = 4·9^a − 3 mü? " + ", ".join(f"a={a}: {'evet' if pencere[(3,a)][0] == 4*9**a - 3 else 'HAYIR'}" for (q, a) in kuvvetler if q == 3))
say()
# 2. bileşikler
onbellek = {}
def E_dizi(p, N):
    if p not in onbellek or len(onbellek[p]) < N:
        onbellek[p] = np.concatenate([e for _, e in E_parca(p, N)])
        if len(onbellek) > 6: onbellek.pop(next(iter(onbellek)))
    return onbellek[p]
def win(q, a): return pencere[(q, a)] if a >= 2 else (nb(q), nb(q), [nb(q)])
ayrik = icice = 0; istisna = []; icice_uyan = []; ayrik_boz = 0; ayrik_denet = 0
for m in range(2, MMAX + 1):
    f = carpan(m)
    if len(f) < 2 or all(a == 1 for _, a in f): continue          # asal kuvveti ya da karesiz: Teorem 1, 4
    W = [win(q, a) for q, a in f]
    en_uzak = max(range(len(f)), key=lambda i: W[i][2][0] if W[i][2] else W[i][0])     # yayımlanan kural: ilk çözümü en uzağa düşen çarpan
    i_s = max(range(len(f)), key=lambda i: W[i][0])
    ayri = all(W[i_s][0] > W[j][1] for j in range(len(f)) if j != i_s)
    if ayri:
        ayrik += 1
        if m <= 400:                                                  # teoremin doğrudan denetimi (küçük m)
            ayrik_denet += 1; N = max(w[1] for w in W) + 5
            K = np.min([E_dizi(q, N)[:N] // a for q, a in f], axis=0); n = np.arange(1, N + 1)
            ayrik_boz += int([int(x) for x in n[K == n]] != W[i_s][2])
        continue
    icice += 1; N = max(w[1] for w in W) + 5
    K = np.min([E_dizi(q, N)[:N] // a for q, a in f], axis=0); n = np.arange(1, N + 1)
    coz = [int(x) for x in n[K == n]]
    if coz == W[en_uzak][2]: icice_uyan.append(m)
    else: istisna.append((m, f, [(q**a, w[0], w[1]) for (q, a), w in zip(f, W)], coz, W[en_uzak][2]))
say(f"2. İki ya da daha çok asal çarpanı olan ve karesiz olmayan m ≤ {MMAX}: {ayrik + icice} sayı")
say(f"   pencereleri ayrık: {ayrik}  (çözümler = en sonda başlayan çarpanın çözümleri; m ≤ 400'deki {ayrik_denet} tanesi doğrudan sayıldı, bozan {ayrik_boz})")
say(f"   pencereleri iç içe: {icice}  → kurala uyan {len(icice_uyan)}: {icice_uyan};  uymayan {len(istisna)}: {[x[0] for x in istisna]}")
for m, f, W, coz, kural in istisna:
    say(f"   m = {m} = " + " · ".join(f"{q}^{a}" if a > 1 else str(q) for q, a in f))
    say("      pencereler [α, ω]: " + "; ".join(f"{b}: [{al}, {om}]" for b, al, om in W))
    say(f"      gerçek çözümler ({len(coz)}): {coz[:14]}{' …' if len(coz) > 14 else ''}")
    say(f"      kuralın verdiği ({len(kural)}): {kural[:14]}{' …' if len(kural) > 14 else ''}")
say()
say(f"süre {time.time()-t0:.0f} s")
open("kopya_oku_sonuc.txt", "w").write("\n".join(out) + "\n")
