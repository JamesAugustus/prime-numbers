// FactorX mini: hesap çekirdeği (tarayıcıda ve node'da aynı). Bağımlılık yok.
function hsum(x, b) { let s = 0; while (x > 0) { s += x % b; x = Math.floor(x / b); } return s; }
// e(k): k'yi m kata katlayıp (k_j = ⌊(k + j)/m⌋) b tabanında toplarken çıkan elde (çoklu elde sayılır)
function elde(k, m, b) { let s = 0; for (let j = 0; j < m; j++) s += hsum(Math.floor((k + j) / m), b); return (s - hsum(k, b)) / (b - 1); }
// d(n) = E(n) − a·n dizisi, n = 0 … N
function yol(N, m, b, a) { const d = new Float64Array(N + 1); let E = 0; for (let k = 1; k <= N; k++) { E += elde(k, m, b); d[k] = E - a * k; } return d; }
// ilk yetişme satırı n₀ ve bütün eşitlik satırları (0 ≤ d ≤ a − 1)
function ok(m, b, a, N) { const d = yol(N, m, b, a); let n0 = -1; const coz = []; for (let k = 1; k <= N; k++) { if (n0 < 0 && d[k] >= 0) n0 = k; if (d[k] >= 0 && d[k] <= a - 1) coz.push(k); } return { n0, coz, d }; }
// Bow Draw formülü (Teorem 1 ve makale): ikiye katlama, a = 1
function bowdraw(b) {
  if (b === 2) return 12; if (b === 3) return 33;
  if (b % 2 === 0) return b ** 3 + b * b + b - 2;
  if (b % 6 === 1) return b ** 3 + (2 * b * b + 2 * b - 7) / 3;
  if (b % 6 === 3) return b ** 3 + (2 * b * b + 2 * b - 6) / 3;
  return b ** 3 + (4 * b * b + 5 * b - 11) / 6;
}
// Teorem 3: b asal ⇔ okun formül yerinde eldeler tam satır sayısına eşit
// V_b(N): orta haneler çarpımında b'nin kaç kere bulunduğu = en küçük ⌊E(N, q)/e⌋, q^e ‖ b (Kummer: E(N, q) = elde toplamı q tabanında)
function carpanlar(b) { const f = []; let x = b; for (let q = 2; q * q <= x; q++) { let e = 0; while (x % q === 0) { x /= q; e++; } if (e) f.push([q, e]); } if (x > 1) f.push([x, 1]); return f; }
function V(N, b) { return Math.min(...carpanlar(b).map(([q, e]) => { let E = 0; for (let k = 1; k <= N; k++) E += elde(k, 2, q); return Math.floor(E / e); })); }
function asallik(b) { const n = bowdraw(b); const v = V(n, b); return { n, V: v, asal: v === n }; }
// eşik yasası (Teorem 24): 2a = (m − 1)q + r ⇒ n₀ ≈ (r + 1)·b^(q+1)
function esik(m, b, a) { const q = Math.floor(2 * a / (m - 1)), r = 2 * a - (m - 1) * q; return { q, r, tahmin: (r + 1) * b ** (q + 1) }; }
// asal üssü (Legendre) ve FactorX çekirdeği core{n,0} = C(0,0)·C(1,0)·…·C(n,⌊n/2⌋): p'nin üssü = E(n, p)
function asallar(N) { const s = new Uint8Array(N + 1); const P = []; for (let i = 2; i <= N; i++) { if (!s[i]) { P.push(i); for (let j = i * i; j <= N; j += i) s[j] = 1; } } return P; }
function cekirdek(n, y) { y = y || 0; return asallar(Math.max(2, n)).map(p => { let E = 0; for (let k = Math.max(1, y, p); k <= n; k++) E += elde(k, 2, p); return [p, E]; }).filter(x => x[1] > 0); }
// Teorem 5 (asal takibi): k. adımda daha önce düşmemiş bir asal ilk kez düşer ⇔ k asal
function takip(N) { const gor = new Set(), L = []; for (let k = 2; k <= N; k++) { const yeni = asallar(k).filter(p => !gor.has(p) && elde(k, 2, p) > 0 && p === k); yeni.forEach(p => gor.add(p)); L.push([k, yeni.length ? yeni[0] : null]); } return L; }
// Teorem 6 (kadranlar): p'den sonraki asallar, p < n < p², bölme yapmadan: her q ≤ p için kadran (n mod q) adım adım ilerler
function kadran(p, adet) { const Q = asallar(p); const kad = Q.map(q => (p + 1) % q); const bulunan = []; for (let n = p + 1; n < p * p && bulunan.length < adet; n++) { let hic = false; for (let i = 0; i < Q.length; i++) { if (kad[i] === 0) hic = true; kad[i] = kad[i] + 1 === Q[i] ? 0 : kad[i] + 1; } if (!hic) bulunan.push(n); } return bulunan; }
if (typeof module !== "undefined") module.exports = { V, carpanlar, hsum, elde, yol, ok, bowdraw, asallik, esik, cekirdek, takip, kadran, asallar };
// Sayaç (Teorem 5'in duali): b'nin orta haneler çarpımında ilk kez göründüğü satır.
//   ilk(b) = en küçük n öyle ki her q^e ‖ b için E_m(n, q) ≥ e.  b asal ⇔ ilk(b) = b ve orada tam 1 düşer.
function ilkler(N, m) {
  const P = asallar(N), ilkq = new Map();
  for (const q of P) { const L = []; const ust = Math.ceil(Math.log(N + 1) / Math.log(q)) + 1; for (let n = q; n <= N && L.length < ust; n++) { const e = elde(n, m, q); for (let t = 0; t < e; t++) L.push(n); } ilkq.set(q, L); }
  const sonuc = new Int32Array(N + 1);
  for (let b = 2; b <= N; b++) { let enb = 0; for (const [q, e] of carpanlar(b)) { const L = ilkq.get(q); enb = Math.max(enb, L.length >= e ? L[e - 1] : Infinity); } sonuc[b] = enb; }
  return sonuc;
}
if (typeof module !== "undefined") Object.assign(module.exports, { ilkler });
// Çekirdeğin üsleri, satırları dolaşmadan (kapalı toplam, BigInt): v_p(çekirdek{N,0}) = Σ_{q=p^i ≤ N+1} [F(N,q) − F(N,2q) − F(N+1,2q)]
function Fk(N, m) { const Q = (N + 1n) / m; return m * Q * (Q - 1n) / 2n + Q * (N + 1n - m * Q); }
function Ek(N, p) { N = BigInt(N); p = BigInt(p); if (N < 0n) return 0n; let e = 0n, q = p; while (q <= N + 1n) { e += Fk(N, q) - Fk(N, 2n * q) - Fk(N + 1n, 2n * q); q *= p; } return e; }
// çekirdek{x,y} = çekirdek{x,0} / çekirdek{y−1,0}: üsler çıkarılır (aradaki fark)
function cekirdekK(x, y) { y = y || 0; return asallar(Math.max(2, x)).map(p => [p, Ek(x, p) - Ek(y - 1, p)]).filter(z => z[1] > 0n); }
if (typeof module !== "undefined") Object.assign(module.exports, { Ek, cekirdekK });
