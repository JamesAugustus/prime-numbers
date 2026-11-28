# Kopyaları çıkar, asallar kalır (27 Kasım 2026). Tahminler TAHMIN.txt (Y1–Y5). Tek çekirdek, hafif.
import numpy as np, math, time
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

t0 = time.time(); out = []
def say(s=""): print(s); out.append(s)
N = 10 ** 6
x = np.arange(N + 1, dtype=np.float64)
alive = np.ones(N + 1, bool); alive[:2] = False
qs = [q for q in range(2, 1001) if all(q % d for d in range(2, int(q ** 0.5) + 1))]
say("KOPYALARI ÇIKAR, ASALLAR KALIR: SONUÇLAR (27 Kasım 2026). Tahminler TAHMIN.txt, program yokluk.py")
say(f"N = {N}, √N = {math.isqrt(N)}, şerit sayısı {len(qs)} (q ≤ 1000)")
say()
say("    k    q     δ_k          kalan R_k(N)   N·δ_k        D_k = en büyük |R_k(x) − x·δ_k|   D_k/√N   2^(k−1)   en büyüğün yeri x")
delta = 1.0; Ds = []; rows = []
for k, q in enumerate(qs, 1):
    alive[2 * q::q] = False
    delta *= 1 - 1 / q
    R = np.cumsum(alive)
    dev = R - x * delta
    i = int(np.argmax(np.abs(dev[2:]))) + 2
    D = abs(dev[i]); Ds.append(D)
    if k <= 12 or k in (15, 20, 25, 30, 40, 50, 75, 100, 125, 150, 168):
        say(f"  {k:3d}  {q:4d}   {delta:.6f}   {int(R[N]):10d}   {N*delta:11.1f}   {D:14.1f}                  {D/1000:7.3f}   {2**(k-1) if k < 40 else float('inf'):>8}   {i}")
    rows.append((k, q, delta, int(R[N]), D, i))
pi_N = int(np.cumsum(alive)[N])
say()
say(f"Son: kalan {pi_N}; π(10⁶) = 78 498 (bilinen). Kalan = asallar (şerit asalları silinmedi, onlar da asal).")
say(f"Y5: kalan / (N·δ_168) = {pi_N/(N*delta):.4f}   (2·e^(−γ) = {2*math.exp(-0.5772156649):.4f})")
def Li(v):  # li(v) = Ei(ln v) = γ + ln L + Σ L^n / (n·n!)
    L = math.log(v); s = 0.0; term = 1.0
    for n in range(1, 200): term *= L / n; s += term / n
    return 0.5772156649015329 + math.log(L) + s
say(f"Doğru eğriyle: π(N) − li(N) = {pi_N - Li(N):.1f}  → (π − li)/√N = {(pi_N - Li(N))/1000:+.3f}")
say()

# Grafik 1: şeritler (gözle)
M = 120
fig, ax = plt.subplots(figsize=(13, 3.6))
cols = {2: "#257de0", 3: "#f47230", 5: "#00b894", 7: "#6a4ce2"}
for r, q in enumerate((2, 3, 5, 7)):
    xs = np.arange(2 * q, M + 1, q)
    ax.scatter(xs, np.full(len(xs), 4 - r), s=26, color=cols[q], zorder=3)
    ax.text(-1, 4 - r, f"{q}'nin kopyaları", ha="right", va="center", fontsize=9, color="#191919")
kal = [n for n in range(2, M + 1) if all(n == q or n % q for q in (2, 3, 5, 7))]
ax.scatter(kal, np.zeros(len(kal)), s=40, marker="s", color="#191919", zorder=3)
ax.text(-1, 0, "kalan = asallar", ha="right", va="center", fontsize=9, color="#191919", fontweight="bold")
for n in kal: ax.axvline(n, color="#dddddd", lw=0.8, zorder=1)
ax.set_xlim(-28, M + 2); ax.set_ylim(-0.8, 4.8); ax.set_yticks([])
ax.set_xticks(range(0, M + 1, 10)); ax.tick_params(colors="#666666")
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.set_title("Kopyaları çıkar, asallar kalır: 2, 3, 5, 7'nin kopyaları silinince 120'ye kadar kalanların hepsi asal (11² = 121'e kadar)", fontsize=10, color="#191919")
fig.tight_layout(); fig.savefig("yokluk_seritler.png", dpi=130)

# Grafik 2: şerit sayısı arttıkça sapma
ks = np.arange(1, len(qs) + 1)
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ks, Ds, "o-", color="#257de0", lw=2, ms=4, label="ölçülen sapma D_k")
kk = ks[ks <= 20]
ax.plot(kk, 2.0 ** (kk - 1), color="#666666", lw=1, ls="--", label="2^(k − 1) (her şerit bir yuvarlama)")
ax.axhline(1000, color="#f47230", lw=1.5, ls=":", label="√N = 1000 (Riemann boyu)")
ax.set_yscale("log"); ax.set_xscale("log")
ax.set_xlabel("üst üste konan şerit sayısı k (2, 3, 5, … q_k)", color="#666666")
ax.set_ylabel("en büyük sapma, x ≤ 10⁶", color="#666666")
ax.set_title("Düzenli şeritler üst üste bindikçe kalanın düzensizliği büyüyor", fontsize=10, color="#191919")
ax.legend(frameon=False, fontsize=8); ax.grid(alpha=0.25)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig("yokluk_sapma.png", dpi=130)
open("yokluk_veri.csv", "w").write("k,q,delta,kalan_N,D_k,yer_x\n" + "\n".join(",".join(map(str, r)) for r in rows) + "\n")
say(f"Grafikler: yokluk_seritler.png, yokluk_sapma.png; veri yokluk_veri.csv. süre {time.time()-t0:.0f} s")
open("yokluk_sonuc.txt", "w").write("\n".join(out) + "\n")
