# Genel kuvvet: her tek taban b, her a. Tek yineleme (G1) üstünden V(m), blok aralıkları ve bütün çözümler.
# Büyük sayılar Python tam sayılarıyla; dizi yok. Tahminler TAHMIN.txt.
import sys
sys.setrecursionlimit(10000)


class Taban:
    def __init__(self, b):
        assert b % 2 == 1 and b >= 3
        self.b = b; self.r = (b - 1) // 2
        self.P = [1]; self._A = {}; self._ar = {}

    def pw(self, J):
        while len(self.P) <= J: self.P.append(self.P[-1] * self.b)
        return self.P[J]

    def c(self, J): return (self.pw(J) - 1) // 2

    def A(self, J):                              # b^J'lik blokta elde toplamı
        if J not in self._A:
            p = self.pw(J); self._A[J] = (J * p - (p - 1) // (self.b - 1)) // 2
        return self._A[J]

    def kappa(self, h):                          # h + h'deki elde sayısı (doğrudan, hanelerle)
        b = self.b; k = 0; e = 0
        while h:
            h, d = divmod(h, b); e = 1 if 2 * d + e >= b else 0; k += e
        return k

    def V(self, m):                              # κ(0) + … + κ(m), yinelemeyle (G1)
        b, r = self.b, self.r; tot = 0
        if m <= 0: return 0
        J = 0
        while self.pw(J + 1) <= m: J += 1
        while J >= 0:
            p = self.pw(J); d, y = divmod(m, p)
            if d:
                tot += d * self.A(J)
                if d > r: tot += self.c(J) + (d - r - 1) * p + y + 1
                elif d == r and y > self.c(J): tot += y - self.c(J)
            m = y; J -= 1
        return tot

    def G(self, a, m): return self.V(m) - a * m

    def delta(self, a, n):
        m = n // 2
        if n % 2 == 0: return 2 * self.V(m) - a * n
        return self.V(m) + self.V(m + 1) - a * n

    # ---- blok aralıkları: G_a'nın [0, b^J) (tam), [0, c_J] (alt), (c_J, b^J) (üst) üstündeki en küçük ve en büyük değeri
    def _birles(self, L):
        L = [x for x in L if x is not None]
        return (min(x[0] for x in L), max(x[1] for x in L)) if L else None

    def aralik(self, tur, a, J):
        key = (tur, a, J)
        if key in self._ar: return self._ar[key]
        b, r = self.b, self.r
        if J == 0:
            res = None if tur == "ust" else (0, 0)
        else:
            J1 = J - 1; p = self.pw(J1); c = self.c(J1); s = self.A(J1) - a * p; L = []
            if tur in ("tam", "alt"):
                f = self.aralik("tam", a, J1)                       # d < r
                if r >= 1: L.append((f[0] + min(0, (r - 1) * s), f[1] + max(0, (r - 1) * s)))
                g = self.aralik("alt", a, J1); L.append((g[0] + r * s, g[1] + r * s))      # d = r, alt
            if tur in ("tam", "ust"):
                h = self.aralik("ust", a - 1, J1)                   # d = r, üst
                if h is not None: L.append((h[0] + r * s - c, h[1] + r * s - c))
                if r + 1 <= b - 1:                                  # d > r
                    f2 = self.aralik("tam", a - 1, J1); s2 = s + p; k0 = c - (r + 1) * p + 1
                    v1 = (r + 1) * s2 + k0; v2 = (b - 1) * s2 + k0
                    L.append((f2[0] + min(v1, v2), f2[1] + max(v1, v2)))
            res = self._birles(L)
        self._ar[key] = res; return res

    @staticmethod
    def _d_aralik(taban, egim, fmn, fmx, lo, hi, d0, d1):
        # taban + d·egim + [fmn, fmx] ile [lo, hi] kesişen d'ler, d0 ≤ d ≤ d1
        if d0 > d1: return range(0)
        x1 = lo - fmx - taban; x2 = hi - fmn - taban        # gereken: x1 ≤ d·egim ≤ x2
        if egim == 0: return range(d0, d1 + 1) if x1 <= 0 <= x2 else range(0)
        if egim > 0: lo_d = -((-x1) // egim); hi_d = x2 // egim
        else:
            e = -egim; lo_d = -(x2 // e); hi_d = (-x1) // e
        return range(max(d0, lo_d), min(d1, hi_d) + 1)

    def tara(self, tur, a, J, m0, g0, lo, hi, out, sayac):
        # tur aralığındaki y'ler için g0 + G_a(y) ∈ [lo, hi] olanları (m0 + y, değer) olarak toplar
        R = self.aralik(tur, a, J)
        if R is None or g0 + R[1] < lo or g0 + R[0] > hi: return
        sayac[0] += 1
        if J == 0:
            out.append((m0, g0)); return
        b, r = self.b, self.r; J1 = J - 1; p = self.pw(J1); c = self.c(J1); s = self.A(J1) - a * p
        if tur in ("tam", "alt"):
            f = self.aralik("tam", a, J1)
            for d in self._d_aralik(g0, s, f[0], f[1], lo, hi, 0, r - 1):
                self.tara("tam", a, J1, m0 + d * p, g0 + d * s, lo, hi, out, sayac)
            self.tara("alt", a, J1, m0 + r * p, g0 + r * s, lo, hi, out, sayac)
        if tur in ("tam", "ust"):
            self.tara("ust", a - 1, J1, m0 + r * p, g0 + r * s - c, lo, hi, out, sayac)
            f2 = self.aralik("tam", a - 1, J1); s2 = s + p; k0 = c - (r + 1) * p + 1
            for d in self._d_aralik(g0 + k0, s2, f2[0], f2[1], lo, hi, r + 1, b - 1):
                self.tara("tam", a - 1, J1, m0 + d * p, g0 + d * s2 + k0, lo, hi, out, sayac)

    def cozumler(self, a, Jtop=None, tam=False):
        # b^a için bütün çözüm satırları n (0 ≤ Δ_a(n) ≤ a − 1), n < 2·b^Jtop.
        # tam=True ise ayrıca ilk yetişme satırı n* (Δ ≥ 0 olan ilk satır) ve oradaki Δ döner.
        if Jtop is None: Jtop = 2 * a + 2
        out = []; sayac = [0]
        self.tara("tam", a, Jtop, 0, 0, -(Jtop + 2), a, out, sayac)
        out.sort(); coz = []; ilk = None
        for m, g in out:
            if m < 1: continue
            d0 = 2 * g; d1 = 2 * g + self.kappa(m + 1) - a
            if 0 <= d0 <= a - 1: coz.append(2 * m)
            if 0 <= d1 <= a - 1: coz.append(2 * m + 1)
            if ilk is None:
                if d0 >= 0: ilk = (2 * m, d0)
                elif d1 >= 0: ilk = (2 * m + 1, d1)
        coz = sorted(set(coz))
        if tam: return coz, sayac[0], ilk
        return coz, sayac[0]
