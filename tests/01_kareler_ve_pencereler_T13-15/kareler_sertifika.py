#!/usr/bin/env python3
# Asal karelerinde okun yeri: polinom sertifikaları (Bow Draw makalesinin check_certificates.py yönteminin a = 2 için uyarlaması).
# Her sınıf b = M·t + c için N(t) = α(b) bir polinomdur. E_b(N)'nin kapalı toplamındaki her ⌊x/q⌋ yerine bir F(t) polinomu konur
# (aradeğerle bulunur) ve 0 ≤ x − qF ≤ q − 1 her t ≥ t0 için kanıtlanır (t → t + t0 kaydırmasından sonra bütün katsayılar ≥ 0).
# Sonra E_b(N) − 2N bir polinomdur; sabit 0 ya da 1 olduğu denetlenir. Asallık hiçbir yerde kullanılmaz.
from fractions import Fraction as Fr
import sys, json
class Poly:
    def __init__(self, c):
        c = [Fr(x) for x in c]
        while c and c[-1] == 0: c.pop()
        self.c = c
    def __add__(self, o):
        o = P(o); n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__
    def __neg__(self): return Poly([-x for x in self.c])
    def __sub__(self, o): return self + (-P(o))
    def __rsub__(self, o): return P(o) - self
    def __mul__(self, o):
        o = P(o); r = [Fr(0)] * (len(self.c) + len(o.c))
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c): r[i + j] += a * b
        return Poly(r)
    __rmul__ = __mul__
    def __pow__(self, k):
        r = Poly([1])
        for _ in range(k): r = r * self
        return r
    def __call__(self, t):
        v = Fr(0)
        for x in reversed(self.c): v = v * t + x
        return v
    def shift(self, t0):
        r = Poly([0])
        for x in reversed(self.c): r = r * Poly([t0, 1]) + x
        return r
    def nonneg(self, t0): return all(x >= 0 for x in self.shift(t0).c)
def P(x): return x if isinstance(x, Poly) else Poly([x])
T = Poly([0, 1])
class CertFail(Exception): pass
def require(cond, what):
    if not cond: raise CertFail(what)
def integer_valued(F, t0):
    d = max(len(F.c) - 1, 0)
    return all(F(t).denominator == 1 for t in range(t0, t0 + d + 1))
def interpolate(xs, ys):
    r = Poly([0])
    for i, xi in enumerate(xs):
        term = Poly([ys[i]])
        for j, xj in enumerate(xs):
            if i != j: term = term * Poly([Fr(-xj, xi - xj), Fr(1, xi - xj)])
        r = r + term
    return r
COUNT = [0]
def floor_poly(x, q, t0):
    xs = list(range(t0, t0 + 8)); ys = [int(x(t)) // int(q(t)) for t in xs]        # derece ≤ 5; sekiz nokta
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
def E_poly(n, b, t0, even):          # b⁵ ≤ n < b⁶ (beş kuvvet); m ≈ n/2 < b⁵ (dört kuvvet)
    if even:
        m = n * Fr(1, 2); require((b**5 - m - 2).nonneg(t0), "m + 1 < b^5")
        return S_poly(n, b, t0, 5) - (2 * S_poly(m - 1, b, t0, 4) + f_poly(m, b, t0, 4) + 2 * S_poly(m, b, t0, 4))
    m = (n - 1) * Fr(1, 2); require((b**5 - m - 2).nonneg(t0), "m + 1 < b^5")
    return S_poly(n, b, t0, 5) - (4 * S_poly(m, b, t0, 4) + f_poly(m + 1, b, t0, 4))
# sayısal E (bağımsız yazım: tezdeki kapalı toplam)
def Fn(N, m): Q = (N + 1) // m; return m * Q * (Q - 1) // 2 + Q * (N + 1 - m * Q)
def E_num(N, p):
    e = 0; q = p
    while q <= N + 1: e += Fn(N, q) - Fn(N, 2 * q) - Fn(N + 1, 2 * q); q *= p
    return e
def alfa(b, sinif):
    c4, c3, c2, c1, c0 = sinif
    return b**5 + c4 * b**4 + c3 * b**3 + c2 * b * b + c1 * b + c0
A = (Fr(2, 3), Fr(2, 3), Fr(4, 3), Fr(3, 2), Fr(-13, 6))
FORMUL = {  # (modül, kalan): katsayılar (p⁴, p³, p², p, 1)
    (6, 1): A,
    (36, 5): (Fr(2, 3), Fr(5, 6), Fr(7, 9), Fr(7, 6), Fr(-28, 9)), (36, 17): (Fr(2, 3), Fr(5, 6), Fr(7, 9), Fr(11, 9), Fr(-43, 18)), (36, 29): (Fr(2, 3), Fr(5, 6), Fr(7, 9), Fr(25, 18), Fr(-20, 9)),
    (60, 11): (Fr(2, 3), Fr(5, 6), Fr(11, 15), Fr(2, 3), Fr(-19, 10)), (60, 23): (Fr(2, 3), Fr(5, 6), Fr(11, 15), Fr(49, 60), Fr(-51, 20)),
    (60, 47): (Fr(2, 3), Fr(5, 6), Fr(11, 15), Fr(43, 60), Fr(-49, 20)), (60, 59): (Fr(2, 3), Fr(5, 6), Fr(11, 15), Fr(4, 5), Fr(-53, 30)),
}
out = []
def say(s=""): print(s, flush=True); out.append(s)
if __name__ == "__main__":
    say("ASAL KARELERİNDE OKUN YERİ: POLİNOM SERTİFİKALARI (Kasım 2026), program kareler_sertifika.py")
    say("Her satır: b = M·t + c sınıfı; N = α(b) formülü; E_b(N) − 2N'nin t'nin polinomu olarak sabit olduğu (0 ya da 1).")
    say()
    hepsi = True; kuyruk = [(M, c, k, 0) for (M, c), k in FORMUL.items()]
    while kuyruk:
        M, c, k, derin = kuyruk.pop(0)
        b = M * T + c; n = alfa(b, k)
        if not integer_valued(n, 0):
            say(f"b = {M}t + {c}: formül tam sayı değerli değil  FAIL"); hepsi = False; continue
        par = {int(n(t)) % 2 for t in range(0, 64)}
        if len(par) == 2:                                   # eşlik sabit değil: sınıfı ikiye böl
            assert derin < 3; kuyruk += [(2 * M, c, k, derin + 1), (2 * M, c + M, k, derin + 1)]; continue
        even = par == {0}; D = None
        for t0 in range(0, 40):
            COUNT[0] = 0
            try: D = E_poly(n, b, t0, even) - 2 * n; break
            except CertFail: continue
        if D is None:
            say(f"b = {M}t + {c}: sertifika bulunamadı  FAIL"); hepsi = False; continue
        sabit = len(D.c) <= 1; deger = int(D(0)) if sabit else None
        aralik = (n - b**5).nonneg(t0) and (b**6 - n - 1).nonneg(t0)
        kucuk = [int(b(t)) for t in range(0, t0) if int(b(t)) >= 5]
        kucuk_ok = all(E_num(int(alfa(q, k)), q) - 2 * int(alfa(q, k)) == deger for q in kucuk) if sabit else False
        say_ok = all(E_num(int(n(t)), int(b(t))) - 2 * int(n(t)) == deger for t in range(t0, t0 + 200)) if sabit else False
        ok = sabit and deger in (0, 1) and aralik and kucuk_ok and say_ok
        hepsi &= ok
        say(f"b = {M:3d}t + {c:<3d}  N {'çift' if even else 'tek '}  sertifika {COUNT[0]:3d}  E_b(N) − 2N = {deger if sabit else 'sabit değil'}  "
            f"b ≥ {int(b(t0)):4d} için geçerli  küçükler {kucuk} doğrudan: {kucuk_ok}  200 değer: {say_ok}  {'PASS' if ok else 'FAIL'}")
    say()
    say("bütün sınıflar: " + ("PASS" if hepsi else "FAIL"))
    open("kareler_sertifika_sonuc.txt", "w").write("\n".join(out) + "\n")
