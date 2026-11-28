# Evrenler arası artış (26 Kasım 2026). Tahminler TAHMIN.txt (X1–X4). Tek çekirdek, hafif.
import numpy as np, time
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

t0 = time.time(); out = []
def say(s=""): print(s); out.append(s)

def vcum(N, p):                      # V[j] = v_p(j!)  (j = 0..N)
    v = np.zeros(N + 1, np.int64); x = p
    while x <= N: v[x::x] += 1; x *= p
    return np.cumsum(v)

def E_dizi(N, p, m):                 # E[n-1] = E_m(n, p), n = 1..N
    V = vcum(N + m, p); k = np.arange(1, N + 1)
    f = V[k].copy()
    for i in range(m): f -= V[(k + i) // m]
    return np.cumsum(f)

def haneler_elde(k, p, m, H):        # m parçayı p tabanında topla; her hanenin çıkan eldesi
    parts = [(k + i) // m for i in range(m)]; car = np.zeros_like(k); el = []
    for _ in range(H):
        t = car.copy()
        for i in range(m): t += parts[i] % p; parts[i] = parts[i] // p
        car = t // p; el.append(car)
    return el

MS = list(range(2, 18))
say("EVRENLER ARASI ARTIŞ: SONUÇLAR (26 Kasım 2026). Tahminler TAHMIN.txt X1–X4, program artis.py")
say()

# X1 hane başına elde
say("X1  e(m) = bir iç hanede ortalama elde; k ∈ [p², p³) eşit aralıklı örnek, hane 0 ve hane 1 (iç haneler)")
say("     m   (m−1)/2    p=101 hane0  hane1     p=1009 hane0  hane1    artış (p=1009, önceki m'den)")
e_olc = {}
for m in MS:
    row = []
    for p in (101, 1009):
        k = np.arange(p * p, p ** 3, max(1, (p ** 3 - p * p) // 2_000_000), dtype=np.int64)
        el = haneler_elde(k, p, m, 3)
        row += [el[0].mean(), el[1].mean()]
    e_olc[m] = (row[2] + row[3]) / 2
    art = e_olc[m] - e_olc[m - 1] if m - 1 in e_olc else float("nan")
    say(f"    {m:2d}   {(m-1)/2:6.2f}     {row[0]:7.4f} {row[1]:7.4f}      {row[2]:7.4f} {row[3]:7.4f}      {art:+.4f}")
ms = np.array(MS, float); es = np.array([e_olc[m] for m in MS])
a, b = np.polyfit(ms, es, 1)
say(f"    doğru uydurma (p = 1009): e(m) = {a:.5f}·m {b:+.5f}   → artış {a:.5f}, taban (m = 0) {b:+.5f}, m = 1'de {a+b:+.5f}")
say()

# X2 satır başına ortalama üs, pencere pencere
say("X2  v̄_j(m) = k ∈ [p^j, p^(j+1)) içinde v_p(c_m(k)) ortalaması, p = 23 (n ≤ 23⁴ = 279 841)")
p = 23; N = p ** 4
say("     m    j=1      j=2      j=3      j(m−1)/2 için j=1,2,3")
v2 = {}
for m in MS:
    E = E_dizi(N, p, m); f = np.diff(np.concatenate(([0], E)))
    vals = [f[p ** j - 1: p ** (j + 1) - 1].mean() for j in (1, 2, 3)]
    v2[m] = vals
    say(f"    {m:2d}   {vals[0]:6.3f}   {vals[1]:6.3f}   {vals[2]:6.3f}      {0.5*(m-1):.1f}  {1.0*(m-1):.1f}  {1.5*(m-1):.1f}")
for j in (1, 2, 3):
    aj, bj = np.polyfit(ms, [v2[m][j - 1] for m in MS], 1)
    say(f"    j = {j}: v̄ = {aj:.4f}·m {bj:+.4f}  (tahmin artış {j/2:.1f})")
say()

# X3 okun yeri, evrenden evrene
say("X3  n_m(p) = ilk E ≥ n yeri; log n / log p = okun üssü")
PS = [11, 13, 17, 19, 23]
say("     m  " + "".join(f"   p={q:<3d} n_m    üs " for q in PS))
uss = {}
for m in MS:
    s = f"    {m:2d}  "
    for q in PS:
        NN = q ** 3 + 2 * q * q if m == 2 else 2 * q * q + 50
        E = E_dizi(NN, q, m); n = np.arange(1, NN + 1)
        idx = np.nonzero(E >= n)[0]; n0 = int(idx[0]) + 1 if len(idx) else -1
        u = np.log(n0) / np.log(q) if n0 > 0 else float("nan"); uss[(m, q)] = (n0, u)
        s += f"   {n0:7d}  {u:5.2f}  "
    say(s)
say("    m ≥ 4 için 3p − 2: " + ", ".join(f"p={q}: {3*q-2}" for q in PS))
say()

# X4 gidişat grafiği ve veri
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"]
GM = [2, 3, 4, 5, 11, 13, 17]
fig, axs = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True)
csv = ["p,m,n,E,E_bolu_n"]
for ax, p in zip(axs, (11, 101)):
    N = p ** 3 + 2 * p * p
    for c, m in zip(CAT, GM):
        E = E_dizi(N, p, m); n = np.arange(1, N + 1)
        sel = np.unique(np.geomspace(1, N, 400).astype(int)) - 1
        r = E[sel] / n[sel]
        ax.plot(n[sel], np.where(r > 0, r, np.nan), color=c, lw=2, label=f"m = {m}")
        ax.annotate(f"m={m}", (n[sel][-1], r[-1]), xytext=(4, 0), textcoords="offset points", fontsize=8, color="#191919", va="center")
        csv += [f"{p},{m},{int(n[i])},{int(E[i])},{E[i]/n[i]:.6f}" for i in sel[::8]]
    ax.axhline(1, color="#666666", lw=1, ls="--")
    for x, lab in ((3 * p, "3p"), (p * p, "p²"), (p ** 3, "p³")):
        ax.axvline(x, color="#cccccc", lw=1); ax.text(x, 0.012, lab, fontsize=8, color="#666666", ha="center")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(0.01, 40)
    ax.set_title(f"p = {p}: E_m(n, p) / n  (1 çizgisini kestiği yer = ok)", fontsize=10, color="#191919")
    ax.set_xlabel("n (satır)", color="#666666"); ax.grid(alpha=0.25)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
axs[0].set_ylabel("eldelerin satıra oranı E / n", color="#666666")
axs[1].legend(frameon=False, fontsize=8, loc="upper left")
fig.suptitle("Evrenler arası gidişat: m parçaya bölünce eldeler satıra ne zaman yetişiyor", fontsize=11, color="#191919")
fig.tight_layout(); fig.savefig("artis_gidisat.png", dpi=130)

fig, ax = plt.subplots(figsize=(7, 4.6))
ax.plot(ms, (ms - 1) / 2, color="#666666", lw=1, ls="--", label="tahmin (m − 1)/2")
ax.plot(ms, es, "o", color="#257de0", ms=7, label="ölçülen e(m), p = 1009")
for m in (2, 3, 11, 13, 17): ax.annotate(f"{e_olc[m]:.3f}", (m, e_olc[m]), xytext=(6, -10), textcoords="offset points", fontsize=8, color="#191919")
ax.set_xlabel("evren m (kaça bölündüğü)", color="#666666"); ax.set_ylabel("bir hanede ortalama elde", color="#666666")
ax.set_title(f"Ortak artış: evrenden evrene +{a:.4f} elde (taban m = 1'de {a+b:+.4f})", fontsize=10, color="#191919")
ax.legend(frameon=False, fontsize=8); ax.grid(alpha=0.25)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig("artis_elde.png", dpi=130)
open("artis_gidisat_veri.csv", "w").write("\n".join(csv) + "\n")

say(f"Grafikler: artis_gidisat.png, artis_elde.png; veri artis_gidisat_veri.csv. süre {time.time()-t0:.0f} s")
open("artis_sonuc.txt", "w").write("\n".join(out) + "\n")
