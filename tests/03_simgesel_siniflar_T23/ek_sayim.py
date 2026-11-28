# Ek sayımlar: H7 baş terimler sınırı; 3'ün katı tabanlarda kapalı biçim. Hafif; tek çekirdek.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "genel_kuvvet"))
from genel import Taban
from fractions import Fraction as F
out = []
def say(s=""): print(s, flush=True); out.append(s)
say("EK SAYIMLAR: program ek_sayim.py")
enb = {}; yer = {}
ucun = True; ucun_say = 0; ucun_bozan = []
for b in range(5, 6002, 2):
    T = Taban(b)
    for a in range(1, 10):
        _, _, ilk = T.cozumler(a, tam=True); n0 = ilk[0]
        v = abs(F(n0) - b ** (2 * a + 1) - F(2, 3) * b ** (2 * a)) / b ** (2 * a - 1)
        if v > enb.get(a, 0): enb[a] = v; yer[a] = b
        if b % 3 == 0:
            kapali = b ** (2 * a + 1) + F(2, 3) * b * (b ** (2 * a) - 1) / (b - 1) - 2
            ucun_say += 1
            if kapali != n0: ucun = False; ucun_bozan.append((b, a))
say("H7  en büyük |n₀ − b^(2a+1) − (2/3)b^(2a)| / b^(2a−1), tek 5 ≤ b ≤ 6001:")
for a in range(1, 10): say(f"      a = {a}: {float(enb[a]):.4f}  (b = {yer[a]})")
say(f"3'ün katı tek tabanlar (b ≡ 3 mod 6), 9 ≤ b ≤ 6001, a = 1 … 9: n₀ = b^(2a+1) + (2/3)·b·(b^(2a) − 1)/(b − 1) − 2 mi: {ucun_say} çiftin {ucun_say - len(ucun_bozan)} tanesinde evet; bozanlar {ucun_bozan[:12]}")
# b = 3: Teorem 14 ile aynı mı
T = Taban(3); say("b = 3: " + ", ".join(f"a = {a}: {T.cozumler(a, tam=True)[2][0]} (4·9^a − 3 = {4 * 9 ** a - 3})" for a in range(1, 7)))
open("ek_sayim_sonuc.txt", "w").write("\n".join(out) + "\n")
