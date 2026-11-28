# 911⁴: bağımsız yoldan (Legendre türü kapalı toplam, makaledeki gibi) doğrulama + ilk yetişme satırı
from genel import Taban
def F(N, m): Q = (N + 1) // m; return m * Q * (Q - 1) // 2 + Q * (N + 1 - m * Q)
def E_kapali(N, p):
    e = 0; q = p
    while q <= N + 1: e += F(N, q) - F(N, 2 * q) - F(N + 1, 2 * q); q *= p
    return e
for b, a in ((911, 4), (1031, 6), (5, 3), (7, 3), (23, 5)):
    T = Taban(b); cz, dg, ilk = T.cozumler(a, tam=True); n0 = ilk[0]
    ayni = all(E_kapali(n, b) - a * n == T.delta(a, n) for n in range(n0 - 40, n0 + 40))
    print(f"b = {b}, a = {a}: ilk yetişme satırı n* = {n0}, orada Δ = {ilk[1]}; çözüm sayısı {len(cz)}; kapalı toplamla aynı (80 satır): {ayni}")
    print("    Δ(n* − 3 … n* + 3), kapalı toplamdan:", [E_kapali(n, b) - a * n for n in range(n0 - 3, n0 + 4)])
# 911⁴ için: n* çevresinde geniş bir aralıkta, kapalı toplamla, 0 ≤ Δ ≤ 3 olan satır var mı?
b, a = 911, 4; T = Taban(b); _, _, ilk = T.cozumler(a, tam=True); n0 = ilk[0]
var = [n for n in range(n0 - 2_000_00, n0 + 2_000_00) if 0 <= E_kapali(n, b) - a * n <= a - 1]
print(f"911⁴: n* ± 200 000 satırda (kapalı toplamla) çözüm: {var}")
