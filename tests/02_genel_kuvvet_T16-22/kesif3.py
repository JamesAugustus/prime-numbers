from genel import Taban
import time
t0 = time.time()
for a in (3, 4, 5, 6):
    L = []
    for b in range(401, 6000, 2):
        cz, _ = Taban(b).cozumler(a)
        if not cz: L.append(b)
    print(f"a = {a}: çözümü olmayan tek tabanlar (401 ≤ b < 6000): {len(L)}; ilkleri {L[:20]}  ({time.time()-t0:.0f} s)")
    if L:
        b = L[0]; T = Taban(b); out = []; s = [0]
        T.tara("tam", a, 2 * a + 2, 0, 0, -(2 * a + 8), 4 * a, out, s); out.sort()
        ms = [m for m, g in out if m > b ** (2 * a) // 2]
        m0 = ms[0]
        print(f"   b = {b}: mod 6 = {b % 6}; geçiş çevresi Δ:", [T.delta(a, n) for n in range(2 * m0 - 8, 2 * m0 + 14)])
        print("   m0 haneleri:", [ (m0 // b ** j) % b for j in range(2 * a, -1, -1)], " r =", T.r)
