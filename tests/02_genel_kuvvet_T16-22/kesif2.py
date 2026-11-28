from genel import Taban
bos = {}
for a in range(1, 9):
    L = []
    for b in range(3, 400, 2):
        cz, _ = Taban(b).cozumler(a)
        if not cz: L.append(b)
    bos[a] = L
    print(f"a = {a}: çözümü olmayan tek tabanlar (3 ≤ b < 400): {len(L)} tane; ilkleri {L[:25]}")
# ilk boş örnekte geçişe bak
for a in range(1, 9):
    if not bos[a]: continue
    b = bos[a][0]; T = Taban(b); out = []; s = [0]
    T.tara("tam", a, 2 * a + 2, 0, 0, -(2 * a + 6), 3 * a, out, s); out.sort()
    ms = [m for m, g in out if m > b ** (2 * a) // 2]
    m0 = ms[0] if ms else None
    print(f"a = {a}, b = {b}: geçiş çevresi (n, Δ):", [(n, T.delta(a, n)) for n in range(2 * m0 - 6, 2 * m0 + 12)] if m0 else None)
    break
