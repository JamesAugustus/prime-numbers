# Asalların oluştuğu yer: kanıtlananlar

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730)

Kasım 2026 · Kanıt dökümü

Özel çalışma. Bağımsız biri tarafından okunmadı. Ayrıntılı kanıtlar "Asallar: kopyaların bıraktığı yer" tezindedir. Burada her sonuç, kanıtının türüyle birlikte bir arada verilir.

## Öz

Bir sayıyı kendi üstüne katlayıp katlar birleşirken taşan eldeleri saymak, asalların nerede oluştuğunu kesin olarak gösterir. Her asalın bir oku vardır. Okun yeri kapalı bir formüldür ve oka giden yol her tek asalda aynı ritimdir. Bir sayı asalsa eldeler tam okta durur. Kopyaysa okun ötesine geçer. Bir sonraki asal, sayma kendine denk geldiğinde ilk kez düşen asal olarak, bölme yapmadan bulunur. Aynı yöntem sayı ikiden çok kata katlandığında ve asalların bütün kuvvetlerinde de işler. Sonuçların bir kısmı elle, bir kısmı bilgisayar destekli (polinom sertifikası ve bütün sınıf için kesin hesap) kanıtlıdır. Hepsi üç bağımsız sayım yoluyla da denetlenmiştir.

## 1. Giriş

Asalların dağılımı düzensiz görünür. Bu çalışmada asallar aranmaz. Kopyalara bakılır. Her asal kendi kopyalarını üretir. Kopyalar çıkarılınca kalan asallardır. Asal bir varlık değildir. Kopyaların bıraktığı yerdir.

Kopyayı asaldan ayıran işlem katlamaktır. n satırının orta hanesi C(n, ⌊n/2⌋)'dir. Onu bölen p asallarının sayısı, ⌊n/2⌋ ile ⌈n/2⌉ p tabanında toplanırken çıkan eldelerin sayısıdır (Kummer). Bu sayıların 1'den n'ye toplamı E(n, p)'dir: p'nin orta haneler çarpımındaki toplam sayısı. Bir asal kendi tabanında tek bir ritim çalar. Bir kopyanın içinde birden çok asalın ritmi üst üste biner. Bütün sonuçlar bu farktan çıkar.

Bu sonuçları okuduğum kaynaklarda bulamadım. Bilinen sonuçlar olabilir. Daha önceki kaynaklar gösterilirse memnun olurum ve sonraki sürümde eklerim. Levent Alpöge 2026'da Riemann hipotezinin bir kanıtını duyurdu. Alpöge'nin mükemmel bir matematikçi olduğu tartışılamaz.

### 1.2 Tanrı zar atmaz

Bu çalışmanın arkasındaki düşünce şudur: Tanrı zar atmaz. Asalların dağılımı rastgele görünür, ama hiçbir asal rastgele değildir. Her asal tek bir ritim çalar ve kendi okunda, kesin bir formülün gösterdiği satırda durur. Rastgele görünen, bu belirli ritimlerin kopyalarda üst üste binmesidir. Hiçlik bir eldeyle, bir borçla başlar. Sayı hiçlikten kaçmak için durmadan değişir ve her değişim bir sonraki adımı kesin olarak belirler.

Bu düşünce ölçüldü. Kadran kuralının her sayıya koyduğu işaret Möbius fonksiyonu μ(n)'dir: her asal işareti bir kez çevirir, kare çarpanlı sayılarda işaret 0'dır. İşaretlerin toplamı Mertens fonksiyonu M(x)'tir. Model: aynı karesiz yerlere eşit olasılıkla +1 ya da −1 koymak (yazı-tura). 1000 ≤ x ≤ 10⁷ aralığında kuralda en büyük |M(x)|/√x 0,472 çıktı. İki ayrı koşuda kırk yazı-tura denemesi 1,15 ile 3,27 arasında kaldı. Hiçbiri kural kadar sakin değil. Asal sayımının kendisinde fark daha küçüktür: en büyük |π(x) − li(x)|/√x 0,367 çıktı. Cramér'in modelinde (her n, 1/ln n olasılıkla asal sayılır) on deneme 0,32 ile 0,87 arasında kaldı, biri gerçeğin altına indi. Yani sakinlik, karesiz yerlere atılan yazı-turaya göre açıktır, Cramér modeline göre yalnız bir eğilimdir. Bu bilinen bir olgudur (Cramér 1936, Granville 1995). Ölçüm onunla uyuşuyor.

### 1.3 Kanıt türleri

| etiket | anlamı |
|---|---|
| **ELLE** | kâğıt üstünde, her adımı yazılı kanıt. Adımlar ayrıca sayımla denetlendi |
| **SERTİFİKA** | bilgisayar destekli: polinom özdeşlikleri ve eşitsizlikleri, bir sınıftaki her taban için |
| **SINIF HESABI** | bilgisayar destekli: kesin hesabın bütün bir sınıf için (b = M·t + c, t simge) yürütülmesi |
| **DENKLİK** | bilinen bir cümlenin bu dile kanıtlı çevirisi |
| **SAYIM** | ölçüm. Kanıt değil |

## 2. Asalların oluştuğu yer

Bu bölüm çalışmanın özüdür: bir asalın nerede durduğu, asalın kopyadan nasıl ayrıldığı ve bir sonrakinin nasıl oluştuğu.

### 2.1 Okun yeri

> **Teorem 1 (Bow Draw).** p asal olsun. Eldelerin toplamı satır sayısına tek bir yerde eşit olur: E(n, p) = n yalnız n = n(p)'de. Öncesinde toplam elde hep küçük, sonrasında hep büyüktür. n(2) = 12, n(3) = 33 ve p ≥ 5 için
>
> n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17) / 6,  ε = p'nin 3'e bölümünden kalan.

Durum: **ELLE**, bütün asallar için (Bow Draw, doi:10.5281/zenodo.24451375, Bölüm 5.4-5.5). Sayım: 5 ≤ p < 10¹⁰ arasındaki 455 052 509 asalın hepsi.

Okun yeri asalların nerede oluştuğunu gösteren formüldür: her asal, sayı doğrusunda kendi okunda, p³'ün hemen ötesinde kesin bir satırda durur.

### 2.2 Oka giden yol

> **Teorem 2 (ritim).** b ≥ 3 tek olsun. 0 ≤ n ≤ b³ − 1 − 2b² için d(n + 2b²) = d(n) − (b + 1), d(n) = E(n, b) − n.

Her tam vuruş (2b² satır) bir öncekinin aynısıdır. Yalnız b + 1 aşağıdadır. Durum: **ELLE**. Sayım: 3 ≤ b ≤ 151 tek tabanlar, 66 718 575 satır.

### 2.3 Asal mı, kopya mı

> **Teorem 3 (asallık).** b ≥ 2 için: b asaldır ⇔ V<sub>b</sub>(n(b)) = n(b). b bir kopyaysa V<sub>b</sub>(n(b)) > n(b).

Asalda taşmalar tam okun düştüğü yerde durur. Kopyada okun ötesine geçer. Durum: **ELLE**. Sonlu kısım on bir tabanın tek tek değerlendirilmesine iner. Sayım: 2 ≤ b < 10⁶.

### 2.4 Bir sonraki asal

> **Teorem 5 (asal takibi).** k asaldır ⇔ k adımında, daha önce hiçbir adımda düşmemiş bir asal ilk kez düşer. O asal k'nın kendisidir ve düşüşü tam 1'dir.

> **Teorem 6 (kadranlar).** p asal olsun ve her q ≤ p asalının kadranı p'deki yerinde dursun. p < n < p² için: n asaldır ⇔ n'de hiçbir kadran hiçlikte değildir.

Sayma kendine denk geldiğinde yenisi türer: bir sonraki asal, ilk kez düşen asaldır ve kadranlarla, bölme yapmadan, kesin bulunur. Durum: **ELLE**. Sayım: p = 1009'daki 169 kadran, 1 018 081'e kadar 79 661 asal.

### 2.4.1 Asala gelince tam 1: sayaç

ilk<sub>m</sub>(b), sayı m kata katlanınca b'nin orta haneler çarpımında ilk kez göründüğü satır olsun (her q^e ‖ b için q'nun eldeleri e'ye yetişir).

> **Teorem 25 (sayaç).** m ≥ 2 olsun. b asalsa ilk<sub>m</sub>(b) = b'dir ve b, o satırda 0'dan tam 1'e geçer. b bir kopyaysa ilk<sub>m</sub>(b) < b'dir. İkiye katlamada tek istisna 4'tür (ilk₂(4) = 4).

Asal kısmı: k < p iken k! p içermez, k = p'de p! tek bir p içerir ve m kat p'den küçüktür: tam 1. Durum: **ELLE**. Kopya kısmı: q^e ‖ b ve q + e − 1 ≤ m·(q − 1) iken q'dan sonraki her satır en az bir q verir, ilk(q^e) ≤ q + e − 1 < b. İkiye katlamada bütün kopyalar için **ELLE**: q tekse k = q ve k = (q + 1)·q^i (i = 0, …, e − 2) satırları en az e elde verir, q = 2'de 2, 4, …, 2^(e−1) ve 6. satır (n ≠ 4). m ≥ 3 için **SAYIM** (b ≤ 3000. Aykırı yok). Klasik karşılıkları: asal kısmı p ∤ (p − 1)!, kopya kısmı "n kopya ve n ≠ 4 ise n | (n − 1)!" (Wilson teoreminin yardımcı önermesi), kadranlar Eratosthenes eleği. Hız üstünlüğü iddiası yoktur.

Sayaç S(k), k'ye kadar ilk(b) = b olan b'lerin sayısıdır: grafikte köşegene değen noktalar. Köşegene her değişte tam 1 artar ve S(k) = π(k)'dir. Bir sonraki değiş bir sonraki asaldır. Bu, okun dualidir: aynı E(n), orantılı eşikle (E = a·n) bir asalın sonunu verir (b^(q+1) civarı), sabit eşikle (E = 1) başını verir (tam b). Bir asal kendine değer ve kendine yetişir. İkisi aynı formülün iki eşiğidir.

### 2.5 Kopyanın oku

> **Teorem 4 (kopyanın oku).** Karesiz bir kopyanın oku, en büyük asal çarpanının okudur.

> **Teorem 11 (kopyanın oku, genel).** m bir kopya ve asal kuvveti çarpanları q₁^a₁, …, q<sub>k</sub>^a<sub>k</sub> olsun. n satırında çarpımdaki m sayısı n'ye eşittir ⇔ çarpanlardan birinde K<sub>i</sub>(n) = n'dir ve öteki bütün çarpanlarda K<sub>j</sub>(n) ≥ n'dir.

Durum: **ELLE**. Sayım: 1000'e kadar 367 kopya. Pencereleri iç içe geçen yalnız 72, 360 ve 544 (makalede yayımlanan üç istisna).

## 3. Başka evrenler

Sayı ikiye değil m kata katlanınca:

> **Teorem 7 (ortak artış).** m·p^i ardışık satırda i. seviyeye geçen eldenin ortalaması tam (m − 1)/2 · (1 − 1/p^i)'dir. Kat sayısı bir artınca bu ortalama ½ · (1 − 1/p^i) artar.

> **Teorem 8 (üçe katlamak).** m = 3 ve p ≥ 5 asal olsun. p ≡ 2 (mod 3) ise okun bölgesi p² + p − 2 ≤ n ≤ p² + 2p − 1'dir, p ≡ 1 (mod 3) ise eldeler p² + (3p − 3)/2'de sıfırı atlar.

> **Teorem 9 (dört ve daha çok kat).** m ≥ 4 ve p ≥ 3 asal olsun. Ok 3p − 2'dedir. Tek istisna m = 4, p = 5'tir: orada ayrıca n = 24.

Durum: üçü de **ELLE**. Sayım: m = 2 … 17, m = 11, 13, 17'de p < 10⁶.

> **Teorem 10 (Riemann'ın ok dili).** Riemann hipotezi ⇔ her ε > 0 için Θ<sub>ok</sub>(y) − t(y) = O(y^(1/6 + ε)).

İkiye katlamada üs 1/6, üçe katlamada 1/4'tür. Durum: **DENKLİK**. Riemann hipotezinin kendisi bu çalışmanın konusu değildir.

## 4. Asalların kuvvetleri

Bir asal kuvvetinde (p^a) ok tek bir satıra düşmez. Çözümleri bir pencereye yayılır. n₀, sayının satır sayısına ilk yetiştiği satırdır.

### 4.1 Elle kanıtlananlar

| teorem | ne söyler | durum |
|---|---|---|
| 12 | 2^a'nın penceresi 4^(a+1) − 4'te başlar. İçinde 2^(a−1)'in yolunun kopyası vardır | ELLE |
| 14 | 3^a'nın penceresi 4·9^a − 3'te başlar | ELLE |
| 15 | 2^a ve 3^a'da pencerenin sonu: kopyaların zinciri, ω ≈ 4^(a+2)/3 ve ω ≈ 9^(a+1)/2, sapma a ile orantılı | ELLE |
| 16 | Her tek taban ve her kuvvet için eldelerin yolu tek bir yinelemeden çıkar | ELLE |
| 17 | b ≥ 5'te bütün çözümler b^(2a+1) ile (b + 1)·b^(2a) arasındadır. Orada yol bir alt kuvvetin yolunun kopyasıdır | ELLE |
| 18 | Tek kuvvette çözüm hep vardır. Çift kuvvette olmayabilir, o zaman eldeler a·n − 1'den a·n + a'ya atlar | ELLE |
| 19 | Kuvvet bir artınca yol b² kat büyür ve her şey iki hane kayar | ELLE |
| 21 | n₀'ın ilk iki katsayısı her tabanda ve her kuvvette 1 ve 2/3'tür: \|n₀ − b^(2a+1) − (2/3)b^(2a)\| < 3·b^(2a−1) | ELLE |
| 22 | b ≡ 3 (mod 6): n₀ = b^(2a+1) + (2/3)·(b^(2a) + … + b) − 2, her a için. İlk çözümdür | ELLE |

Teorem 22'de taban ve kuvvet birlikte değişkendir, b = 3'te Teorem 14'ü verir.

### 4.2 Bilgisayar destekli kanıtlananlar

| teorem | ne söyler | durum |
|---|---|---|
| 13 | Asal karesinin oku: α(p) = p⁵ + (2/3)p⁴ + c₃p³ + c₂p² + c₁p + c₀ (sekiz sınıf, p mod 6, 36, 60). İlk ve tek çözüm | ELLE (yolun biçimi) + SERTİFİKA (dört satır) |
| 18 (iii) | b ≡ 911 (mod 2520) olan her tabanda dördüncü kuvvet atlar, 911 asaldır ve 911⁴'ün eşitlik satırı yoktur | SERTİFİKA |
| 20 | Küpün oku: 42 sınıflı 7. dereceden formül | SERTİFİKA (48 sertifika) |
| 23 | a = 1 … 5: n₀ sınıf polinomudur (sınıf sayısı 2, 9, 42, 188, 916). Küp formülü bütün tabanlarda ilk çözümdür. Dördüncü kuvvette çözümsüz tabanlar tam olarak b ≡ 911 (mod 2520). Her sınıf polinomunun üst katsayıları bir önceki kuvvetten gelir | SINIF HESABI |

Bu teoremlerde asallık kullanılmaz: aynı özdeşlik sınıftaki her taban için eldelerin sayısı olarak doğrudur. Desen bir sayı ya da bir sabit değildir. Bir formüldür.

Her asalın bir oku vardır. Her asal kuvvetinin yoktur.

## 5. Genel formül: bütün evrenler bilinmeyen cinsinden

Buraya kadarki bütün sonuçlar tek bir formülün özel durumlarıdır. Bilinmeyenler: m (kat sayısı), b (taban), a (eşik: eldenin satır başına aşması gereken miktar. Asal kuvvetinde kuvvet), n (satır).

### 5.1 Döngü olarak

```
E = 0
k = 1, 2, 3, … için:
    k'yi m kata katla: k = k₀ + k₁ + … + k_(m−1),  k_j = ⌊(k + j)/m⌋
    e = katlar b tabanında toplanırken çıkan elde sayısı
    E = E + e
    E ≥ a·k ise: k, okun (ilk yetişmenin) yeridir
```

e, orta hanenin (k'nın m kata katlanmış çok terimli katsayısının) içindeki b sayısıdır: e = Σ<sub>i≥1</sub> (⌊k/b^i⌋ − Σ<sub>j</sub> ⌊k<sub>j</sub>/b^i⌋). m = 2, a = 1 Bow Draw'dır (Teorem 1), m = 3, m ≥ 4 Teorem 8 ve 9'dur, a ≥ 2 asal kuvvetleridir (Teorem 12-23).

### 5.2 Toplam (integral) olarak

Seviye seviye yazılınca E<sub>m</sub>(n) = Σ<sub>i</sub> Σ<sub>k≤n</sub> g<sub>i</sub>(k), g<sub>i</sub>(k) = ⌊s/b^i⌋ − max(0, s + m − m·b^i), s = k mod m·b^i. Her seviyenin bir tam devir üstündeki ortalaması Teorem 7'dir:

```
(1 / (m·b^i)) · Σ g_i  =  (m − 1)/2 · (1 − b^(−i))
```

Yani E<sub>m</sub>(n) ≈ n · (m − 1)/2 · (L − 1/(b − 1)). L, n'nin b tabanındaki tam devirli seviye sayısıdır. Ok, bu ortalama a'ya yetişince düşer: (m − 1)/2 · L ≈ a.

### 5.3 Eşik yasası

> **Eşik yasası.** 2a = (m − 1)·q + r yazılsın (0 ≤ r < m − 1). İlk yetişme satırı
>
> n₀ ≈ (r + 1) · b^(q + 1).

Bütün evrenler bu tek satırda birbirine bağlıdır: ikiye katlamada (m − 1 = 1) r = 0 ve n₀ ≈ b^(2a+1) (Teorem 1, 17). Üçe katlamada (m − 1 = 2) n₀ ≈ b^(a+1) (Teorem 8), m ≥ 4 ve a = 1'de q = 0, r = 2 ve n₀ ≈ 3b (Teorem 9: tam 3p − 2). Eşik bir artınca ya katsayı bir artar ya da ok bir hane ileri kayar.

Durum: **ELLE**, yeterince büyük her b için (Teorem 24): (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ), B = b^(q+1). Yani n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b)). Kanıtın özü 5.2'deki ortalamadır: eldeler satır başına q·(m − 1)/2 verir. Eşiğe kalan r/2'yi q + 1'inci seviye tamamlar ve ∫₀^C ⌊t⌋ dt, (r/2)·C'ye ilk kez C = r + 1'de yetişir. Kanıt: `KANIT_ESIK_YASASI_271126.md`. Sayım: 79 durumda üs hep q + 1. Büyük tabanlarda sapma 1/b ile orantılı. Küçük ve derin evrenlerde (m = 5, a = 6, b = 11) oran 1,44'e kadar çıkar. Orası kanıtın 'yeterince büyük b' bölgesinin dışıdır.

## 6. Sayısal doğrulama

Sonuçlar birbirinden bağımsız üç yolla sayıldı:

| yol | ne yapar | kapsam |
|---|---|---|
| ekran kartında doğrudan sayım | her satırın eldesi hane hane. Yineleme kullanılmaz | 638 (taban, kuvvet) çifti, ~1,4·10¹³ satır |
| tek taban kesin hesap | blok aralıklarıyla tarama | 3 ≤ b ≤ 30 001, a ≤ 9: 135 000 çift, 200 001'e kadar a = 3, 4 |
| bütün sınıf için kesin hesap | t simge, karşılaştırmalar her t ≥ t₀ için kanıtlı | a = 1 … 5 tamam (a = 5: 917 sınıf, modüllerin en küçük ortak katı 2 444 904 000), a = 6 sürüyor |

Üç yol hiçbir yerde ayrışmadı. Sınıf formüllerine uymayan tabanlar yalnız eşiklerin altındaki bilinen küçük tabanlardır (5, 7, 17, 19, 41).

Ek sayımlar:

| ne | aralık | sonuç |
|---|---|---|
| kopyaları çıkarmak | 10⁶'ya kadar 168 şerit | kalan tam 78 498 (π(10⁶)). Düzensizlik şerit sayısıyla büyür |
| altıncı kuvvette çözümsüz tabanlar | tek b ≤ 400 001 | 55 taban, hepsi atlama. Hepsi b ≡ 2 (mod 3), b ≡ 3 (mod 4), b ≡ ±1 (mod 5) (SAYIM) |
| iki hane yasası | 5 ≤ b ≤ 30 001, a ≤ 9 | n₀(b^a) = b²·n₀(b^(a−1)) + Q, 2,2·b² < Q < 2,2·a·b² (SAYIM) |

## 7. Sonuç

Asallar tek tek ve doğrudan bulunur. Her asalın bir oku vardır ve yeri kapalı bir formüldür. Oka giden yol her tek asalda aynı ritimdir. Okta asal durur, kopya geçer. Bir sonraki asal sayma kendine denk gelince oluşur. Dağınıklık asallarda değildir. Kopya şeritlerinin üst üste binmesindedir. Tanrı zar atmaz.

Aynı yöntem bütün katlama sayılarında ve asalların bütün kuvvetlerinde işler. Bütün evrenler tek bir döngü ve tek bir eşik yasasıyla birbirine bağlıdır. Kuvvet bir artınca her şey iki hane kayar, 3'ün katı tabanlarda bütün formül tek satırdır.

Bu dilde Riemann hipotezi basit bir biçim alır: sapma üssü ½, 1/6 olur (Teorem 10). Bu bir çeviridir, kanıt değildir. Denklik, hipotezin doğru olup olmamasına bağlı değildir. Riemann hipotezini kanıtlamak amacım değil. Bu dilde bana doğal görünüyor, 1859'da Riemann'a da çok olası görünmüştü. Levent Alpöge 2026'da bir kanıtını Lean dilinde duyurdu, çalışmasına atıf yapıyorum. Yarım bir sayı değildir. Artış kadar artış biriktiğinde oluşan dualliktir. Duali katlayıp ilk artış sayısına gelme işlemine katlama diyoruz.

Ayrı evrenlerde ele alınacaklar:

1. Çift kopya tabanlar (4, 6, 8, …): iç içe evren olarak, kendi evrenlerinde.
2. 2^p − 1: ikili düzende tek bir evrendir (işaret bitinin tersi). Mersenne sayılarında üs bir azaltılıp tabandaki sayı artırıldıkça, −1'e yaklaşıldıkça değer bozulmaz.

İnceltme işleri:

1. Kalıtım (katsayıların bir kuvvetten ötekine geçişi): düzenek kanıtlı. Haneler arasına giren taşma, tek yinelemeyle (Teorem 16) ve iki hane özdeşliğiyle (Teorem 19) çözüldü. Beşinci kuvvete kadar sınıf sınıf kanıtlı. Düzenekten her kuvvet için katsayı eşitliğine giden son adım yazılacak.
2. Eşik yasasında küçük tabanlar ve bir sonraki katsayı.
3. Kanıtların Lean ile satır satır denetlenmesi. İlk hedef Teorem 1.

## Kaynaklar

1. J. Augustus, "Bow Draw", sürüm 1.0 (2026), doi:10.5281/zenodo.24451375.
2. J. Augustus, "Asallar: kopyaların bıraktığı yer", tez (2026), doi:10.5281/zenodo.24597090.
3. E. Kummer, "Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen", J. reine angew. Math. 44 (1852), 93-146.
4. A.-M. Legendre, *Essai sur la théorie des nombres*, 2. baskı (1808).
5. J. Wilson ve E. Waring (1770), J.-L. Lagrange (1771): Wilson teoremi, (p − 1)! ≡ −1 (mod p).
