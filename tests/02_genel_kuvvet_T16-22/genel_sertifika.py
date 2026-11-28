#!/usr/bin/env python3
# Genel kuvvet: sınıf polinomlarının sertifikası (kareler_sertifika.py'nin her a için genellemesi).
# Kullanım: python3 genel_sertifika.py 3      (sinif_a3.json'daki sınıflar)
# Her sınıf b = M·t + c için N(t) = n*(b) polinomu. Kapalı toplamdaki her ⌊x/q⌋ yerine bir F(t) polinomu konur ve
# 0 ≤ x − qF ≤ q − 1 her t ≥ t0 için kanıtlanır. Sonra Δ(N) = E_b(N) − a·N ve Δ(N − 1), t'nin polinomudur; sabit oldukları görülür.
# Kanıtlanan: sınıftaki her b ≥ b0 için N(b) satırında Δ sabittir (0 … a − 1 ise çözümdür) ve bir önceki satırda eksidir.
# Kanıtlanmayan: N(b)'den önce başka çözüm olmadığı (onu kesin hesap tek tek tabanlarda gösterir; test2.py).
import sys, json, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pencere_kuvvet"))
from kareler_sertifika import Poly, P, T, Fr, CertFail, require, integer_valued, interpolate, E_num
COUNT = [0]
def floor_poly(x, q, t0):
    npt = max(len(x.c), len(q.c)) + 3
    xs = list(range(t0, t0 + npt)); ys = [int(x(t)) // int(q(t)) for t in xs]
    F = interpolate(xs, ys); R = x - q * F
    require(integer_valued(x, t0) and integer_valued(F, t0), "x ve F tam sayı değerli")
    require(R.nonneg(t0) and (q - R - 1).nonneg(t0), "0 <= x - qF <= q - 1")
    COUNT[0] += 1
    return F
def f_poly(m, b, t0, powers):
    s, q = Poly([0]), b
    for _ in range(powers): s = s + floor_poly(m, q, t0); q = q * b
    return s
def S_poly(x, b, t0, powers):
    s, q = Poly([0]), b
    for _ in range(powers):
        a = floor_poly(x, q, t0); s = s + q * a * (a - 1) * Fr(1, 2) + a * (x - q * a + 1); q = q * b
    return s
def E_poly(n, b, t0, even, a):       # b^(2a+1) ≤ n < b^(2a+2): n için 2a + 1 kuvvet; m ≈ n/2 < b^(2a+1): 2a kuvvet
    pn, pm = 2 * a + 1, 2 * a
    require((n - b ** (2 * a + 1)).nonneg(t0) and (b ** (2 * a + 2) - n - 1).nonneg(t0), "b^(2a+1) <= n < b^(2a+2)")
    if even:
        m = n * Fr(1, 2); require((b ** (2 * a + 1) - m - 2).nonneg(t0) and (m - 1 - b ** (2 * a)).nonneg(t0), "b^(2a) <= m - 1, m + 1 < b^(2a+1)")
        return S_poly(n, b, t0, pn) - (2 * S_poly(m - 1, b, t0, pm) + f_poly(m, b, t0, pm) + 2 * S_poly(m, b, t0, pm))
    m = (n - 1) * Fr(1, 2); require((b ** (2 * a + 1) - m - 2).nonneg(t0) and (m - b ** (2 * a)).nonneg(t0), "b^(2a) <= m, m + 1 < b^(2a+1)")
    return S_poly(n, b, t0, pn) - (4 * S_poly(m, b, t0, pm) + f_poly(m + 1, b, t0, pm))
def delta_poly(n, b, a, tmax=120):
    par = {int(n(t)) % 2 for t in range(0, 64)}
    if len(par) == 2: return "eslik"
    even = par == {0}
    for t0 in range(0, tmax):
        COUNT[0] = 0
        try: return E_poly(n, b, t0, even, a) - a * n, t0, COUNT[0]
        except CertFail: continue
    return None
out = []
def say(s=""): print(s, flush=True); out.append(s)
if __name__ == "__main__":
    a = int(sys.argv[1]); t_bas = time.time()
    S = json.load(open(f"sinif_a{a}.json"))
    say(f"GENEL KUVVET: SINIF POLİNOMLARININ SERTİFİKASI, a = {a} (Kasım 2026), program genel_sertifika.py")
    say(f"Her satır: b = M·t + c; N = n*(b) polinomu; Δ(N) = E_b(N) − {a}·N ve Δ(N − 1), t'nin polinomu olarak sabit mi.")
    say()
    hepsi = True; kuyruk = [(M, c, [Fr(x) for x in co], 0) for M, c, co in S if co is not None]; sayi = 0; dag = {}
    while kuyruk:
        M, c, co, derin = kuyruk.pop(0)
        b = M * T + c; n = Poly([0])
        for k, x in enumerate(co): n = n + x * b ** k
        if not integer_valued(n, 0):
            say(f"b = {M}t + {c}: formül tam sayı değerli değil  FAIL"); hepsi = False; continue
        r0 = delta_poly(n, b, a)
        if r0 == "eslik":
            assert derin < 4; kuyruk += [(2 * M, c, co, derin + 1), (2 * M, c + M, co, derin + 1)]; continue
        r1 = delta_poly(n - 1, b, a)
        if r0 is None or r1 is None or r1 == "eslik":
            say(f"b = {M}t + {c}: sertifika bulunamadı  FAIL"); hepsi = False; continue
        D0, t0, k0 = r0; D1, t1, k1 = r1; tt = max(t0, t1)
        sabit = len(D0.c) <= 1 and len(D1.c) <= 1
        d0 = int(D0(0)) if len(D0.c) <= 1 else None; d1 = int(D1(0)) if len(D1.c) <= 1 else None
        kucuk = [int(b(t)) for t in range(0, tt) if int(b(t)) >= 5]
        kucuk_uy = [q for q in kucuk if (E_num(int(n(Fr(q - c, M))), q) - a * int(n(Fr(q - c, M))), E_num(int(n(Fr(q - c, M))) - 1, q) - a * (int(n(Fr(q - c, M))) - 1)) != (d0, d1)]
        say_ok = sabit and all(E_num(int(n(t)), int(b(t))) - a * int(n(t)) == d0 and E_num(int(n(t)) - 1, int(b(t))) - a * (int(n(t)) - 1) == d1 for t in range(tt, tt + 60))
        ok = sabit and d0 >= 0 and d1 < 0 and say_ok
        hepsi &= ok; sayi += 1; dag[(d1, d0)] = dag.get((d1, d0), 0) + 1
        say(f"b = {M:6d}t + {c:<6d}  sertifika {k0 + k1:3d}  Δ(N − 1) = {d1}, Δ(N) = {d0}  {'çözüm' if (d0 is not None and 0 <= d0 <= a - 1) else 'atlama'}  "
            f"b ≥ {int(b(tt)):6d} için  küçüklerden uymayan {kucuk_uy}  60 değer: {say_ok}  {'PASS' if ok else 'FAIL'}")
    say()
    say(f"{sayi} sınıf (eşlik bölünmesinden sonra); (Δ(N − 1), Δ(N)) dağılımı: {sorted(dag.items())}")
    say("bütün sınıflar: " + ("PASS" if hepsi else "FAIL") + f"   süre {time.time()-t_bas:.0f} s")
    open(f"genel_sertifika_a{a}_sonuc.txt", "w").write("\n".join(out) + "\n")
