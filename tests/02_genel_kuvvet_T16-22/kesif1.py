from genel import Taban
from fractions import Fraction as F
import time
t0 = time.time()
def al(b, a):
    T = Taban(b); cz, dg = T.cozumler(a); return cz
print("  b   a   α                         en   sayı   (α − b^(2a+1) − (2/3)b^(2a)) / b^(2a−1)    α(b^a) − b²·α(b^(a−1))   [÷ b^2 .. b^0 hane]")
for b in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73):
    onceki = None
    for a in range(1, 7):
        cz = al(b, a); al_ = cz[0]; om = cz[-1]
        k = F(al_ - b ** (2 * a + 1), 1) - F(2, 3) * b ** (2 * a)
        fark = (al_ - b * b * onceki) if onceki is not None else None
        print(f" {b:3d}  {a:2d}  {al_:<24d} {om-al_:4d}  {len(cz):4d}     {float(k / b ** (2 * a - 1)):.5f}                 {fark}")
        onceki = al_
print(f"süre {time.time()-t0:.1f} s")
