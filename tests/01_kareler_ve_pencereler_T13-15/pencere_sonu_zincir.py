# Teorem 15'in verdiği yol: pencerenin sonu, büyük a için de, küçük bir sayımla. Tek çekirdek, anlık.
out = []
def say(s=""): print(s); out.append(s)
def ds(x, p):
    s = 0
    while x: s += x % p; x //= p
    return s
def E_liste(q, N):
    E = [0]
    for n in range(1, N + 1):
        h = n // 2
        if q == 2: e = ds(h, 2) if n % 2 == 0 else ds(h + 1, 2) - 1
        else:
            g = h if n % 2 == 0 else h + 1
            e = (2 * ds(g, 3) - ds(2 * g, 3)) // 2
        E.append(E[-1] + e)
    return E
say("PENCERENİN SONU, ZİNCİRLE (Teorem 15): program pencere_sonu_zincir.py")
for q in (2, 3):
    B = (lambda i: 4 ** (i + 1)) if q == 2 else (lambda i: 4 * 9 ** i)
    kuy = (lambda i: 2 * 4 ** (i + 1) - 1) if q == 2 else (lambda i: 6 * 9 ** i - 1)
    E = E_liste(q, kuy(4))
    say(); say(f"taban {q}:   a    b   eşik    L_b     ω_a                                    ω_a − ω∞")
    for a in list(range(1, 13)) + [16, 20, 30, 40, 60]:
        b = 0
        while not ((4 ** b >= a + 2) if q == 2 else (3 * 9 ** b >= 2 * a + 5)): b += 1
        b = min(b, a); c = 2 * b - a - 1
        Lb = max(n for n in range(kuy(b)) if E[n] - b * n <= c)
        w = sum(B(i) for i in range(b + 1, a + 1)) + Lb
        sap = (3 * w - 4 ** (a + 2)) / 3 if q == 2 else (2 * w - 9 ** (a + 1)) / 2
        say(f"          {a:3d}  {b:3d}  {c:4d}  {Lb:6d}   {w:<38d} {sap:9.1f}")
open("pencere_sonu_zincir_sonuc.txt", "w").write("\n".join(out) + "\n")
