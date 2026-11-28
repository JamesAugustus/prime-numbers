# Tezdeki örnek sayıların doğrulanması ve iki şekil (27 Kasım 2026). Tek çekirdek, hafif.
import numpy as np, math
from math import comb
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = []
def say(s=""): print(s); out.append(s)

def ds(x, p):
    s = np.zeros_like(x); x = x.copy()
    while x.any(): s += x % p; x //= p
    return s
def nb(b):
    if b % 2 == 0: return b**3 + b*b + b - 2
    if b % 6 == 1: return b**3 + (2*b*b + 2*b - 7) // 3
    if b % 6 == 3: return b**3 + (2*b*b + 2*b - 6) // 3
    return b**3 + (4*b*b + 5*b - 11) // 6
def elde(N, b):                       # her satırda ⌊k/2⌋ + ⌈k/2⌉ toplamında b tabanındaki elde sayısı, k = 1..N
    k = np.arange(1, N + 1, dtype=np.int64)
    return (ds(k // 2, b) + ds((k + 1) // 2, b) - ds(k, b)) // (b - 1)
def carpan(b):
    r = []; p = 2
    while p * p <= b:
        if b % p == 0:
            a = 0
            while b % p == 0: b //= p; a += 1
            r.append((p, a))
        p += 1
    if b > 1: r.append((b, 1))
    return r

say("TEZ SAYILARININ DOĞRULANMASI (27 Kasım 2026), program tez_dogrula.py")
say()
say("1. 2'nin oku, satır satır (c(k) = C(k, k//2); üs = c(k)'da 2'nin üssü = elde sayısı)")
say("   k   c(k)   elde   toplam elde   satır sayısı")
e2 = elde(12, 2); t = 0
for k in range(1, 13):
    c = comb(k, k // 2); v = 0; x = c
    while x % 2 == 0: x //= 2; v += 1
    assert v == e2[k - 1]; t += v
    say(f"  {k:2d}  {c:5d}   {v:3d}   {t:6d}        {k:3d}   {'← eşit: ok burada düşüyor' if t == k else ''}")
say()

say("2. Her b için: ok n(b); b tabanında elde toplamı n(b)'de satıra eşit mi, öncesi hep küçük mü; çarpımda b'nin gerçek üssü V_b")
say("    b   n(b)      elde toplamı   öncesi <   sonrası >   V_b(n(b))    V_b − n(b)   ")
rows = []; hata = 0
for b in range(2, 101):
    N = nb(b); M = N + 2000
    cum = np.cumsum(elde(M, b)); k = np.arange(1, M + 1)
    d = cum - k
    esit = int(cum[N - 1]) == N; once = bool((d[:N - 1] < 0).all()); sonra = bool((d[N:] > 0).all())
    V = min(int(np.sum(elde(N, p))) // a for p, a in carpan(b))
    asal = len(carpan(b)) == 1 and carpan(b)[0][1] == 1
    if not (esit and once and sonra) or (asal != (V == N)) or V < N: hata += 1
    rows.append((b, N, V, asal))
    if b <= 30:
        say(f"  {b:3d}  {N:7d}   {int(cum[N-1]):9d}      {'evet' if once else 'HAYIR'}       {'evet' if sonra else 'HAYIR'}     {V:9d}   {V-N:9d}   {'asal' if asal else 'kopya: ' + '·'.join(f'{p}^{a}' if a > 1 else str(p) for p, a in carpan(b))}")
say(f"   2 ≤ b ≤ 100: tutmayan {hata} (ok formülü, öncesi küçük, sonrası [n(b) + 2000'e kadar] büyük, asal ⇔ V_b = n(b), kopyada V_b > n(b))")
say()
ko = [(V / N, b) for b, N, V, asal in rows if not asal]; ao = [V / N for b, N, V, asal in rows if asal]
say(f"   okta oran V_b/n(b): {len(ao)} asalın hepsinde tam 1; {len(ko)} kopyada en küçük {min(ko)[0]:.4f} (b = {min(ko)[1]}), en büyük {max(ko)[0]:.4f} (b = {max(ko)[1]})")
say()
E2_82 = int(np.sum(elde(82, 2)))
say(f"3. 4'ün evreni: n(4) = 82; 2'nin elde toplamı E_2(82) = {E2_82}; 4 = 2·2 olduğundan çarpımdaki 4'lerin sayısı {E2_82}//2 = {E2_82//2} > 82")
say()

# Şekil: asallar çizgide, kopyalar yukarıda
bs = np.array([r[0] for r in rows]); oran = np.array([r[2] / r[1] for r in rows]); asal = np.array([r[3] for r in rows])
fig, ax = plt.subplots(figsize=(12, 4.6))
ax.axhline(1, color="#666666", lw=1, ls="--")
ax.scatter(bs[~asal], oran[~asal], s=30, color="#f47230", label="kopya (bileşik): taşmalar okun ötesine geçiyor", zorder=3)
ax.scatter(bs[asal], oran[asal], s=42, marker="s", color="#257de0", label="asal: taşmalar tam okta duruyor (oran 1)", zorder=4)
for b in (2, 3, 5, 7, 11, 13, 97): ax.annotate(str(b), (b, 1), xytext=(0, -13), textcoords="offset points", ha="center", fontsize=8, color="#191919")
for b in (4, 6, 12, 30, 60, 64, 96): ax.annotate(str(b), (b, oran[b - 2]), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=8, color="#191919")
ax.set_xlabel("b (sayı)", color="#666666"); ax.set_ylabel("V_b(n(b)) / n(b)", color="#666666")
ax.set_title("Okun düştüğü yerde: çarpımdaki b'lerin sayısı bölü satır sayısı (2 ≤ b ≤ 100)", fontsize=10, color="#191919")
ax.legend(frameon=False, fontsize=8, loc="upper left"); ax.grid(alpha=0.25)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig("sekil_asal_kopya.png", dpi=130)
# 4. Ritim: d_p(n) = E(n, p) − n, vuruş ölçeğinde (tahminler TAHMIN_AYNI_DAVRANIS.txt)
def dizi(b):
    N = nb(b); return np.cumsum(elde(N, b)) - np.arange(1, N + 1)
say("4. Ritim: d(n) = toplam elde − satır sayısı; yarım vuruş = p² satır")
say("    p    yarım vuruş uçları d/p² (ilk 6)                    son uç (n = p³)   en dip        yeri       çıkış eğimi   (ok − p³)/p²")
PS = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41]; cur3 = {}; cur2 = {}
g3 = np.linspace(0.02, 1.0, 400); g2 = np.linspace(0.05, 6.0, 1200)
for b in [3, 5] + PS:
    dd = dizi(b); n = np.arange(1, len(dd) + 1)
    cur3[b] = np.interp(g3, n / b**3, dd / b**2); cur2[b] = np.interp(g2, n / b**2, dd / b**2)
    uc = [dd[j * b * b - 1] / b**2 for j in range(1, b + 1)]
    egim = (dd[-1] - dd[b**3 - 2]) / (len(dd) - (b**3 - 1))
    assert dd.min() == -(b - 1) * (b + 2) and int(np.argmin(dd)) + 1 == b**3 - 1
    if b in PS: say(f"   {b:2d}   " + " ".join(f"{u:+.3f}" for u in uc[:6]) + f"      {uc[-1]:+.3f}        {int(dd.min()):6d}   {int(np.argmin(dd))+1:7d}      {egim:.3f}        {(len(dd)-b**3)/b**2:.3f}")
say("   en dip her p'de −(p − 1)(p + 2), n = p³ − 1'de (3 ≤ p ≤ 41 asallarında doğrulandı)")
say("   komşu asalların eğrileri arasındaki en büyük fark:")
say("     p, q      kendi aralığında (x = n/p³, 0 … 1)     vuruş ölçeğinde (x′ = n/p², 0 … 6)")
for a, c in zip(PS, PS[1:]): say(f"    {a:2d}, {c:2d}            {np.abs(cur3[a]-cur3[c]).max():.3f}                              {np.abs(cur2[a]-cur2[c]).max():.3f}")
uyan = 0
for b in PS:                                   # her tam vuruşta uçlar p + 1 alçalıyor mu (son yarım vuruş hariç)
    dd = dizi(b); uc = [int(dd[j * b * b - 1]) for j in range(1, b)]
    uyan += all(uc[j + 2] - uc[j] == -(b + 1) for j in range(len(uc) - 2))
say(f"   her tam vuruşta uçların p + 1 alçalması: {uyan} / {len(PS)} asalda tam (7 ≤ p ≤ 41)")
b = 13; dd = dizi(b)
say(f"   p = 13: iniş uçları {[int(dd[j*b*b-1]) for j in range(1, b+1, 2)]}; çıkış uçları {[int(dd[j*b*b-1]) for j in range(2, b+1, 2)]} (her tam vuruşta p + 1 = 14 alçalıyor)")
say()
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600"]
fig, axs = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)
ax = axs[0]
for c, b in zip(CAT, (7, 13)):
    dd = dizi(b); n = np.arange(1, len(dd) + 1)
    ax.plot(n / b**3, dd / b**2, color=c, lw=1.6, label=f"p = {b}: {b} yarım vuruş, ok {nb(b)}'de")
ax.axhline(0, color="#666666", lw=1, ls="--"); ax.axvline(1, color="#cccccc", lw=1)
ax.text(1, 0.06, "p³", ha="center", fontsize=8, color="#666666")
ax.set_xlabel("n / p³ (kendi aralığında)", color="#666666"); ax.set_ylabel("d / p²  (d = toplam elde − satır)", color="#666666")
ax.set_title("Kendi aralığında: aynı bant, farklı sayıda vuruş", fontsize=10, color="#191919"); ax.legend(frameon=False, fontsize=8, loc="lower left")
ax = axs[1]
for c, b in zip(CAT, (13, 19, 31, 41)):
    dd = dizi(b); n = np.arange(1, len(dd) + 1); s = n <= 6 * b * b
    ax.plot(n[s] / b**2, dd[s] / b**2, color=c, lw=1.6, label=f"p = {b}")
ax.axhline(0, color="#666666", lw=1, ls="--")
ax.set_xlabel("n / p² (vuruş ölçeği: her birim bir yarım vuruş)", color="#666666")
ax.set_title("Vuruş ölçeğinde: p² satır iniş, p² satır çıkış; eğriler üst üste", fontsize=10, color="#191919"); ax.legend(frameon=False, fontsize=8, loc="lower left")
for ax in axs:
    ax.grid(alpha=0.25)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig("sekil_ritim.png", dpi=130)
# 5. Ritim teoreminin (Teorem 4, Ek A) denetimi: her tek b, 3 ≤ b ≤ 151, bütün h ≤ (b³ − 1)/2 ve bütün n ≤ b³ − 1
say("5. Ritim teoreminin denetimi (kanıt Ek A'da; burada her değer tek tek sayılıyor)")
bozan = {"kappa": 0, "kayma_G": 0, "vurus": 0, "lemma2": 0, "kayma_D": 0}; enb = 0.0; enb_b = 0; sayilan = 0
for b in range(3, 152, 2):
    r = (b - 1) // 2; H = (b**3 - 1) // 2
    h = np.arange(0, H + 1, dtype=np.int64)
    kap = (2 * ds(h, b) - ds(2 * h, b)) // (b - 1)
    d0 = h % b; d1 = (h // b) % b
    bozan["kappa"] += int(np.sum(kap != (d0 > r).astype(np.int64) + (d1 > r) + ((d1 == r) & (d0 > r))))
    G = np.cumsum(kap - 1) + 1                                   # G[h] = Σ_{j=1..h} (κ(j) − 1), G[0] = 0
    bozan["kayma_G"] += int(np.sum(G[b*b:] != G[:H + 1 - b*b] - (r + 1)))
    x = h[:b*b]; e0 = x % b; e1 = x // b
    g = np.where(e1 < r, -(r + 1) * e1 - np.minimum(e0, r),
        np.where(e1 == r, -r * (r + 1) - np.minimum(e0, r) + np.maximum(0, e0 - r), r * e1 - 2 * r * (r + 1) + np.maximum(0, e0 - r)))
    bozan["vurus"] += int(np.sum(G[:b*b] != g))
    N = b**3 - 1; n = np.arange(0, N + 1, dtype=np.int64); m = n // 2
    D = np.where(n % 2 == 0, 2 * G[m], G[m] + G[np.minimum(m + 1, H)])
    if b <= 41: bozan["lemma2"] += int(np.sum(D[1:] != np.cumsum(elde(N, b)) - n[1:]))
    bozan["kayma_D"] += int(np.sum(D[2*b*b:] != D[:N + 1 - 2*b*b] - (b + 1)))
    w = n % (2 * b * b); kalan = D + (b + 1) * (n // (2 * b * b)) + np.minimum(w, 2 * b * b - w) / 2
    assert np.abs(kalan).max() <= 3 * r + 1
    if np.abs(kalan).max() / b > enb: enb = np.abs(kalan).max() / b; enb_b = b
    sayilan += N + 1
say(f"   tek b = 3 … 151 (75 taban), sayılan satır {sayilan}")
say(f"   κ(h) = [d0 > r] + [d1 > r] + [d1 = r][d0 > r]            bozan {bozan['kappa']}")
say(f"   G(m + b²) = G(m) − (r + 1)                               bozan {bozan['kayma_G']}")
say(f"   bir vuruşun biçimi (üç parça formül)                     bozan {bozan['vurus']}")
say(f"   D = G'den (Lemma 2), doğrudan elde sayımıyla (b ≤ 41)     bozan {bozan['lemma2']}")
say(f"   D(n + 2b²) = D(n) − (b + 1)                              bozan {bozan['kayma_D']}")
say(f"   üçgen dalgadan sapma |D + (b+1)·j + b²·üçgen| en çok 3r + 1: tuttu; en büyük sapma/b = {enb:.3f} (b = {enb_b})")
say()

# 6. Bir sonraki asal: kadranları ileri say (beklenen: 0 hata)
say("6. Kadranlar: p'de duran kadranlar (p mod q, q ≤ p asal) ileri sayılır; hiçbir kadranın 0'a gelmediği sayı asaldır (p²'ye kadar kesin)")
def asallar(m):
    s = np.ones(m + 1, bool); s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return s
p0 = 1009; ust = p0 * p0
gercek = asallar(ust)
kadran = [(int(q), p0 % int(q)) for q in np.nonzero(asallar(p0))[0]]            # p0'daki durum
bos = np.ones(ust - p0, bool)                                                    # p0 + 1 … p0²
for q, kalan_q in kadran: bos[(q - kalan_q) % q - 1 if (q - kalan_q) % q else q - 1::q] = False
bulunan = np.nonzero(bos)[0] + p0 + 1; beklenen = np.nonzero(gercek[p0 + 1:])[0] + p0 + 1
say(f"   p = {p0}, kadran sayısı {len(kadran)}; {p0 + 1} … {ust} arasında kadranların verdiği {len(bulunan)} asal, elekle bulunan {len(beklenen)}; hata {int(len(bulunan) != len(beklenen) or (bulunan != beklenen).any())}")
say("   örnek, p = 23 (kadranlar 2, 3, 5; 7'nin karesi 49 daha ileride):")
for g in range(1, 7):
    nn = 23 + g; vuran = [q for q in (2, 3, 5) if nn % q == 0]
    say(f"     +{g} → {nn}: " + (f"{vuran[0]}'nin kadranı 0'a geldi (kopya)" if vuran else "hiçbir kadran 0'da değil → asal"))
say("   eklenecek sayı (bir sonraki asala): " + ", ".join(f"{a} → +{int(b_ - a)}" for a, b_ in [(23, 29), (89, 97), (113, 127), (1327, 1361), (31397, 31469)]))
assert all(gercek[a] and gercek[b_] and not gercek[a + 1:b_].any() for a, b_ in [(23, 29), (89, 97), (113, 127), (1327, 1361), (31397, 31469)])
say()
say("Şekiller: sekil_asal_kopya.png, sekil_ritim.png")
open("tez_dogrula_sonuc.txt", "w").write("\n".join(out) + "\n")
