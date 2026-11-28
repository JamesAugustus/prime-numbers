# Yazı-tura karşılaştırmasının modelini açık yazmak. 1000 ≤ x ≤ 10^7. Tek çekirdek.
# A) Kadran kuralının işareti = Möbius μ(n): her asal işareti çevirir, kare çarpanlı n'de 0. Toplam: Mertens M(x).
#    Model: aynı karesiz yerlere eşit olasılıkla ±1 (yazı-tura).
# B) Asal sayımı: π(x) − li(x). Model: Cramér (1936), her n ≥ 3 olasılık 1/ln n ile "asal".
import numpy as np, math
N = 10 ** 7; out = []
def say(s): print(s, flush=True); out.append(s)
e = np.ones(N + 1, bool); e[:2] = False
for i in range(2, math.isqrt(N) + 1):
    if e[i]: e[i*i::i] = False
P = np.nonzero(e)[0]
mu = np.ones(N + 1, np.int8); mu[0] = 0
for p in P.tolist(): np.negative(mu[p::p], out=mu[p::p])
for p in P[P <= math.isqrt(N)].tolist(): mu[p*p::p*p] = 0
x = np.arange(N + 1, dtype=np.float64); kok = np.sqrt(np.maximum(x, 1)); A = 1000
M = np.cumsum(mu.astype(np.int64))
say("A) Mertens M(x) = Σ μ(n), en büyük |M(x)|/√x: %.3f" % (np.abs(M[A:]) / kok[A:]).max())
rng = np.random.default_rng(271126); dolu = mu != 0; r = []
for _ in range(20):
    s = np.zeros(N + 1, np.int8); s[dolu] = rng.choice(np.array([-1, 1], np.int8), int(dolu.sum())); Ms = np.cumsum(s.astype(np.int64)); r.append((np.abs(Ms[A:]) / kok[A:]).max())
say("   yazı-tura (karesiz yerlere eşit olasılıkla ±1), 20 deneme: %.3f … %.3f" % (min(r), max(r)))
# B
def li(v):
    L = np.log(v); s = np.zeros_like(v); t = np.ones_like(v)
    for k in range(1, 120): t = t * L / k; s = s + t / k
    return 0.5772156649015329 + np.log(L) + s
xs = np.arange(A, N + 1, 10, dtype=np.float64); pi = np.cumsum(e.astype(np.int64))
dif = pi[xs.astype(np.int64)] - li(xs)
say("B) π(x) − li(x), en büyük |π − li|/√x (adım 10): %.3f" % (np.abs(dif) / np.sqrt(xs)).max())
r = []
n = np.arange(N + 1, dtype=np.float64); pr = np.zeros(N + 1); pr[3:] = 1 / np.log(n[3:])
for _ in range(10):
    c = np.cumsum(rng.random(N + 1) < pr); c = c + 1         # 2 kesin asal
    d = c[xs.astype(np.int64)] - li(xs); r.append((np.abs(d) / np.sqrt(xs)).max())
say("   Cramér modeli (her n olasılık 1/ln n), 10 deneme: %.3f … %.3f" % (min(r), max(r)))
open("model_sonuc.txt", "w").write("\n".join(out) + "\n")
