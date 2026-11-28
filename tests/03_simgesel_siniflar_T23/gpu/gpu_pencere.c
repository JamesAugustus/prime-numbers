// gpu_pencere.c -- genel kuvvet, ekran kartında doğrudan sayım (simgesel hesaptan ve genel.py'den bağımsız üçüncü yol).
// Girdi (stdin): her satırda "b a". Her (b, a) için n = 1 … 2·b^(2a+1) satırları sayılır (Teorem 17 (ii): sonrasında Δ ≥ 2a + 2).
// Çıktı: "b a n0 Δ(n0) çözüm_sayısı ilk_çözüm son_çözüm" ; n0 = Δ ≥ 0 olan ilk satır.
// Derleme: glslc -O --target-env=vulkan1.2 pencere.comp -o pencere.spv && gcc -O2 gpu_pencere.c -lvulkan -o gpu_pencere
#include "vkortak.h"
typedef long long ll;
static int elde(ll n, ll p) { ll a = n / 2, b = n - n / 2; int c = 0, s = 0; while (a || b || c) { ll t = a % p + b % p + c; c = t >= p; s += c; a /= p; b /= p; } return s; }
int main(void) {
    const uint32_t B = 256, CH = 1u << 16;
    vk_baslat();
    Tampon O = vk_tampon((VkDeviceSize)CH * 16, 1); Tampon *bag[1] = { &O };
    Boru K = vk_boru("pencere.spv", 1, bag, 32);
    int32_t *al = malloc((size_t)CH * 16);
    ll b, a; double kart = 0, t0 = simdi();
    while (scanf("%lld %lld", &b, &a) == 2) {
        ll N = 2; for (int k = 0; k < 2 * a + 1; k++) N *= b;
        ll T = (N + B - 1) / B, V = 0, n0 = -1, d0 = 0, say = 0, ilk = -1, son = -1;
        int L = 1; { ll x = N; while (x) { L++; x /= b; } }
        for (ll b0 = 0; b0 < T; b0 += CH) {
            uint32_t nb = (uint32_t)((T - b0) < CH ? (T - b0) : CH); ll nn = b0 * B;
            uint32_t pc[8] = { (uint32_t)b, (uint32_t)(nn & 0xffffffff), (uint32_t)(nn >> 32), B, nb, (uint32_t)(N & 0xffffffff), (uint32_t)(N >> 32), (uint32_t)L | ((uint32_t)a << 16) };
            VkCommandBuffer cb = vk_kb_ac(); vk_damga_sifirla(cb); vk_damga(cb, 0); vk_boru_bagla(cb, &K); vk_itme(cb, &K, pc);
            vk_dagit(cb, (nb + 63) / 64); vk_damga(cb, 1); vk_kb_bitir(cb); vk_kb_gonder(cb); kart += vk_damga_sure(); vk_kb_birak(cb);
            vk_indir(al, &O, (VkDeviceSize)nb * 16);
            for (uint32_t i = 0; i < nb; i++) {
                ll s = al[4 * i], lo = V + al[4 * i + 1], hi = V + al[4 * i + 2], bas = (b0 + i) * B + 1;
                if ((hi >= 0 && lo <= a - 1) || (n0 < 0 && hi >= 0)) {          // çözüm ya da ilk yetişme olabilir: tek tek say
                    ll v = V;
                    for (ll n = bas; n < bas + B && n <= N; n++) {
                        v += elde(n, b) - a;
                        if (n0 < 0 && v >= 0) { n0 = n; d0 = v; }
                        if (v >= 0 && v <= a - 1) { say++; if (ilk < 0) ilk = n; son = n; }
                    }
                }
                V += s;
            }
        }
        printf("%lld %lld %lld %lld %lld %lld %lld\n", b, a, n0, d0, say, ilk, son); fflush(stdout);
    }
    fprintf(stderr, "kart süresi %.1f s, toplam %.1f s\n", kart, simdi() - t0);
    return 0;
}
