# Okun iki yanı: E_b(α + j) − 2(α + j), j = −2 … +2, her sınıfta polinom sertifikasıyla. Sabit çıkarsa değer yazılır.
from kareler_sertifika import *
out = []
def say(s=""): print(s, flush=True); out.append(s)
SINIF = [(12, 1, (6, 1)), (12, 7, (6, 1)), (36, 5, (36, 5)), (36, 17, (36, 17)), (36, 29, (36, 29)), (60, 11, (60, 11)), (60, 59, (60, 59)),
         (120, 23, (60, 23)), (120, 83, (60, 23)), (120, 47, (60, 47)), (120, 107, (60, 47))]
say("OKUN İKİ YANI: Δ(α + j) = E_b(α + j) − 2(α + j), j = −2 … +2 (polinom sertifikası; çözüm ⇔ Δ ∈ {0, 1})")
say("   sınıf            j = −2   −1    0   +1   +2      geçerli b ≥      çözümler")
hepsi = True
for M, c, anahtar in SINIF:
    b = M * T + c; satir = []; t0max = 0
    for j in range(-2, 3):
        n = alfa(b, FORMUL[anahtar]) + j; even = (int(n(0)) % 2 == 0); D = None
        assert len({int(n(t)) % 2 for t in range(64)}) == 1
        for t0 in range(0, 40):
            try: D = E_poly(n, b, t0, even) - 2 * n; break
            except CertFail: continue
        if D is None or len(D.c) > 1: satir.append(None); hepsi = False; continue
        v = int(D(0)); satir.append(v); t0max = max(t0max, t0)
        assert all(E_num(int(n(t)), int(b(t))) - 2 * int(n(t)) == v for t in range(t0, t0 + 100))
    coz = [f"α{j:+d}" if j else "α" for j, v in zip(range(-2, 3), satir) if v in (0, 1)]
    say(f"   b = {M:3d}t + {c:<3d}   " + " ".join(f"{'?' if v is None else v:4}" for v in satir) + f"      {int(b(t0max)):5d}          {', '.join(coz)}")
say()
say("hepsi sabit çıktı: " + ("evet" if hepsi else "HAYIR"))
open("kareler_sertifika_yan_sonuc.txt", "w").write("\n".join(out) + "\n")
