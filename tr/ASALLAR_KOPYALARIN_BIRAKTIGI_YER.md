# Asallar: kopyaların bıraktığı yer

Bow Draw ve FactorX ile asalları doğrudan bulmak

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730)

Kasım 2026 · Tez, sürüm 1.1 · [doi:10.5281/zenodo.24637346](https://doi.org/10.5281/zenodo.24637346)

Bağımsız çalışma. Henüz bağımsız biri tarafından okunmadı.

Sürüm 1.1 (29 Kasım 2026): Teorem 23 ve kalıtım artık her a ≤ 6 kuvveti için kanıtlı (altıncı kuvvette 5 218 sınıf, açıkta kalan yok). Altıncı kuvvette çözümü olmayan sınıflar tam liste olarak verildi (30 sınıf). Sürüm 1.0: 27 Kasım 2026.

| etiket | anlamı |
|---|---|
| **KANIT** | ispatı var. Elle. Bir adımı sonlu bir bilgisayar hesabıysa "bilgisayar destekli" diye yazılır |
| **KLASİK** | bilinen bir sonuç. Burada kendi dilimle, kanıtıyla yazdım |
| **SAYIM** | yalnız belirtilen aralıkta bilgisayarla sayıldı. Kanıt değil |
| **AÇIK** | kanıtı ya da cevabı yok |

## Öz

Bu tez asal sayılara tek bir işlemle bakar: bir sayıyı katlamak ve katlar birleşirken taşan eldeleri saymak. Her asalın bir oku vardır: eldelerin satır sayısına yetiştiği tek yer. Okun yeri kapalı bir formülle bellidir ve oka giden yol her tek asalda aynı ritimdir. Bir sayı asalsa eldeler tam okta durur. Kopyaysa (bileşikse) okun ötesine geçer. Karesiz bir kopyanın oku, en büyük asal çarpanının okudur. Her kopyanın çözümleri asal kuvveti çarpanlarının pencerelerinden okunur. 2'nin ve 3'ün kuvvetlerinde pencerenin başı, asalların karelerinde okun yeri kapalı formülle bellidir. Pencerenin sonu da bir zincirle bulunur. Her tek tabanın her kuvveti için eldelerin yolu tek bir yinelemeyle bellidir. Kuvvet bir artınca her şey iki hane kayar. Her asalın bir oku vardır. Her asal kuvvetinin yoktur: 911⁴'ün çözümü yoktur. 3'ün katı tabanlarda taban ve kuvvetin birlikte değişken olduğu tek bir kapalı formül vardır. Bir sonraki asal, sayma kendine denk geldiğinde kendisi oluşur ve kadranlarla, bölme yapmadan, kesin bulunur. Sayı ikiye değil üçe ya da daha çok kata katlandığında okun nereye düştüğünü de kanıtlıyorum. Okun derine düştüğü evrenler yalnız ikiye ve üçe katlamadır. Bir asal tam kendi satırında, tam 1 ile doğar. Kopya kendinden önce görünür ve bir sonraki asal bu sayaçla tek satırlık bir formülle yazılır. Bütün bu sonuçlar kanıtlıdır: bir kısmı elle, bir kısmı bilgisayar destekli.

Tez Riemann hipotezini kanıtlamaz ve bunu amaçlamaz. Riemann hipotezinin söylediğini ok diline çevirir: ikiye katlamada üs 1/6, üçe katlamada 1/4 olur. Bu çeviri kanıtlı bir denkliktir.

## 1. Giriş

### 1.1 Bakış

Asallar bana hiçbir zaman rastgele görünmedi. Altıncı sınıfta Pascal üçgenine takıldığımdan beri sayılar arasındaki ilişkiyi ritimler olarak görüyorum. Baktığım yerde garip olan asallar değildir. Garip olan öteki tek ve çift sayılardır. Asallar hep vardır. Düzensiz görünen, onların kopyalarının üst üste binmesidir.

Bu sayı düzenini kurmamın nedeni basit bir rahatsızlıktır: aynı görünen şeyler farklı, farklı görünen şeyler aynı olabilir. Bir kilo pamuk ile bir kilo demir terazide eşittir, ama aynı yük değildir. Bir kilo demiri cebine koyup yoluna devam edersin. Bir kilo pamuk büyüktür, taşıması hassas ve zordur. On kilo pamuk, sıkıştırılmadıysa, iki elle tutulması gereken gereksiz bir yüke dönüşür. Sayılarda da böyledir. 2 ile 3 farklı görünür, ama her biri kendi evreninde aynı şeydir: ilk çift. 9 ile 13'ün ikisi de birer çifttir, ama biri kopyadır, öteki değildir. Farklı görünen varlıklar aynı yerde buluştuklarında aynı davranışı gösterir. Bu tezdeki teoremler bu davranışı yazar.

Yöntemim sayıları "50'den sonra 51 gelir" diye dizmek değildir. Her sayıya kendi evreninde bakarım ve tek bir işlem yaparım: katlamak. Katlanan sayının taşmaları bir mantık kapısı gibi çalışır. Asal ile kopyayı bu taşmalar ayırır. Bir sonraki asalı da bu düzen verir: sayma kendine denk geldiğinde yenisi türer. Eklenmesi gereken sayı bellidir. Yalnız hesabı uzun ve teferruatlıdır.

Bu bakışta beni en çok etkileyen üç kişi var. Cristiane de Morais Smith, Betweter Festivali'ndeki konuşmasında bilinci kuantum kuramıyla açıklayıp açıklayamayacağımızı sordu. Kesirli boyutta yaşayan elektronlar üzerine çalışmaları da aynı gözle bakıyor (de Morais Smith 2021, Kempkes ve ark. 2019, Xu ve ark. 2021). Robbert Dijkgraaf, "The Art of Physics" konuşmasında fiziğin bir sanat gibi yapıldığını anlattı (Dijkgraaf 2018, Flexner ve Dijkgraaf 2017). C. P. Willans ise 1964'te asalları sayan bir sayaç kurdu ve n'inci asalı tek bir formülle yazdı (Willans 1964). Benim sonraki asal formülüm de aynı aileden: sayar ve sayma kendine denk gelince yenisi türer.

### 1.2 Sonuçlar

1. **Ok.** Her asalın tek bir oku vardır ve yeri formülle bellidir (Teorem 1).
2. **Ritim.** Oka giden yol her tek tabanda aynı vuruşun tekrarıdır (Teorem 2).
3. **Asallık.** Asalda eldeler tam okta durur. Kopyada ötesine geçer (Teorem 3).
4. **Kopyanın oku.** Karesiz bir kopyanın oku, en büyük asal çarpanının okudur (Teorem 4). Her kopyanın çözümleri, asal kuvveti çarpanlarının pencerelerinden okunur (Teorem 11). 2'nin kuvvetlerinde pencere 4^(a+1) − 4'te (Teorem 12), 3'ün kuvvetlerinde 4·9^a − 3'te başlar (Teorem 14). Asal karesinin oku p'nin beşinci dereceden bir polinomudur, ilk ve tek çözümdür (Teorem 13). 2'nin ve 3'ün kuvvetlerinde pencerenin sonu, içindeki kopyaların zinciriyle bellidir (Teorem 15). Her tek taban ve her kuvvet için yol tek bir yinelemeden çıkar (Teorem 16). Çözümlerin hepsi tek bir bloktadır ve oradaki yol bir alt kuvvetin yolunun kopyasıdır (Teorem 17). Tek kuvvette çözüm hep vardır, çift kuvvette olmayabilir (Teorem 18). Kuvvet bir artınca her şey iki hane kayar (Teorem 19). Küpün oku 42 sınıflı bir formülle bellidir (Teorem 20). İlk iki katsayı her kuvvette aynıdır (Teorem 21), 3'ün katı tabanlarda bütün formül tek satırdır (Teorem 22), altıncı kuvvete kadar bütün sınıflar, taramanın sınıfın bütünü için yürütülmesiyle kanıtlıdır (Teorem 23).
5. **Bir sonraki asal.** Sayma kendine denk gelince yeni asal türer. Kadranlar onu bölmeden verir (Teorem 5 ve 6).
6. **Başka evrenler.** Kat sayısı bir artınca ortalama elde yarım artar (Teorem 7). Üçe katlamada ok p² dolayına (Teorem 8), dört ve daha çok kata katlamada 3p − 2'ye düşer (Teorem 9).
7. **Riemann'ın ok dili.** Riemann hipotezinin söylediği, okların düştüğü yerlerle yazılır (Teorem 10).
8. Pencere yasaları, 2^p − 1 evreninde eldesiz son satır, FactorX çekirdeğinin teoremleri ve ötekiler (Bölüm 11, Ek C).

### 1.3 Riemann hipotezi ve bu tez

Riemann hipotezi asalların hepsinin birlikte ne kadar düzensiz olabileceğini söyler. Levent Alpöge 2026'da bir kanıtını Lean dilinde duyurdu (Alpöge 2026). Levent Alpöge'nin mükemmel bir matematikçi olduğu tartışılamaz. Ben yalnızca fantastik dünyaya ve bilime meraklı, fizik okumuş, yaşayarak, empatiyle ve muhalefetle öğrenmek isteyen bir avareyim. Kâğıda dökmek istediklerim 250 000 sayfa ya da 17 milyon satır kod sürmedi, çünkü cevabı zaten biliyordum. Bu yüzden yaptığım iş, etkileyici cümlelerle yirmi küsur sayfaya sığabildi (ekler hariç ana metin). Riemann hipotezi de bana bu yüzden bir gizem gibi gelmedi. Mersenne asalları ve Pascal üçgeni ise bambaşka bir konuydu. Pascal, Lucas ve Lehmer, her çalışmamda, devre bile kullanmadan benim kurmak istediğim bilgisayarı zaten yapmışlardı. Hayattan kopya çekmekte iyiyimdir. Yazdıklarımı okuduğunuzda bunu anlayacaksınız.

Riemann hipotezini kanıtlamak bu tezin amacı değildir. Ben aynı sayılara başka bir yerden bakıyorum: zeta fonksiyonu kullanmadan, eldeler ve oklarla, asalların neye göre oluştuğuna. Bu bakışın Riemann'ın söylediğine dokunduğu yerler vardır. Onları Bölüm 10'da kanıtlı bir denklik olarak veriyorum.

## 2. Dil

| sözcük | anlamı | bilinen karşılığı |
|---|---|---|
| hiçlik | 0. Bir değer değil, başlangıç noktası | sıfır |
| varlık | tek başına duran birim | 1 |
| eşik | bir evrende hiçlikten varlığa geçmek için dolması gereken sayı | taban. Ama sabit 10 değil, her evrenin kendi tabanı vardır |
| çift | aynı varlığın ikinci kez gelmesi: `11` | taban b'de 11 |
| evren | bir sayının çift olduğu yer, 13, eşiği 12 olan evrenin çiftidir | taban n − 1 |
| kopya | eski bir çiftin katı: 26, 13'ün evreninde `22` | bileşik sayı |
| katlamak | sayıyı eş katlara üst üste getirmek. Katlar birleşince yine aynı sayı | k = ⌊k/2⌋ + ⌈k/2⌉ |
| elde (taşma) | katlar birleşirken bir haneden üst haneye geçen birim | elde |
| satır | Pascal üçgeninin k. satırı. Orta hanesi c(k) | C(k, ⌊k/2⌋) |
| ok | eldelerin satır sayısına yetiştiği yer, n(b) | Bow Draw noktası |
| kadran | bir asalın sayacı. Eşiğine varınca hiçliğe döner | k mod q |

**Eşik.** Her evrenin bir eşiği vardır. 13'ün evreninde eşik 12'dir: sayma 12'ye varınca bir varlık doğar. Ona bir varlık daha gelince çift olur, `11`, yani 13. Soldaki 1 ile sağdaki 1 aynı 1 değildir: soldaki dolmuş bir eşiktir. Bu evren 12'şer büyür. Kopyaları `22`, `33`, … eşik eşik dizilir. Bu yüzden bir evreni "bir fazlası" ile değil, eşiğiyle anlatıyorum.

**Asal.** Her sayı kendi evreninin çiftidir. Bu yüzden çift olmak tek başına asalı ayırmaz.

> Asal, daha önce kurulmuş hiçbir evrende kopya olmayan çifttir.

13 hiçbir eski evrende kopya değildir: asaldır. 9, eşiği 8 olan evrenin çiftidir, ama 3'ün evreninde `33`'tür: kopyadır. Bu, asallığın bilinen tanımının bu dildeki hâlidir (**KLASİK**).

**Bu tezde "doğrudan" ne demek.** Bu tezde "doğrudan" sözcüğü "hızlı" demek değildir. "Kuralla, şanssız" demektir. 16 + 1 = 17 deriz. Bunu 17'yi aradığımız için söylemeyiz. Birer birer büyüyen bir dünyada taşmanın kuralı sabit olduğu için söyleriz: 16 bilinince 17 kesin olarak gelir. Asallar da aynı anlamda bulunur. Bir önceki asal bilinince bir sonraki, sayaçtan kesin olarak gelir: sabit bir kuralla, hiçbir adımda tahmin ve şans olmadan. Hesap, deneme bölmesi kadar uzundur ve bir hız üstünlüğü iddia edilmez. İddia edilen, her adımın kendinden öncekiyle tam olarak belirlendiğidir.

## 3. Katlamak ve elde saymak

Bütün tez tek bir işleme dayanır.

1. k ortasından katlanır. İki ucu üst üste gelir. 6 katlanınca 3 ile 3, 7 katlanınca 3 ile 4 üst üste gelir.
2. Üst üste gelen iki kat b tabanında (eşiği b olan saymada) yazılır ve birleştirilir. Sonuç yine k'nın kendisidir: katlayınca hiçbir şey kaybolmaz.
3. Birleşirken kaç kere elde çıktığı sayılır.

Katlamak ikiye bölmek değildir. Sayı iki ayrı parçaya ayrılmaz. Kendi üstüne katlanır ve yine tek bir sayıdır.

Örnek, 2 tabanında k = 6: katlar 3 ve 3, yani `11` ve `11`. Birleşince `110`: birler hanesi taşar, ikiler hanesi gelen eldeyle yine taşar. 2 elde.

p asalsa bu sayının bir anlamı vardır: elde sayısı, k. satırın orta hanesinde p'nin kaç kere bulunduğudur (Kummer 1852, **KLASİK**). Burada ⌊k/2⌋ + ⌈k/2⌉ = k olduğundan orta hane C(⌊k/2⌋ + ⌈k/2⌉, ⌊k/2⌋)'dir. Kummer teoremi genellikle C(a + b, a) biçiminde yazılır, burada a = ⌊k/2⌋ ve b = ⌈k/2⌉'dir. k = 6 için orta hane 20 = 2·2·5. İçinde iki tane 2 vardır.

Satırlar sırayla dolaşılır ve eldeler biriktirilir. E(n, b), 1'den n'ye bütün satırlarda b tabanında çıkan eldelerin toplamıdır, d(n) = E(n, b) − n, eldelerin satır sayısından farkıdır. 2 için ilk on iki satır:

| satır k | orta hane c(k) | bu satırda elde | toplam elde | satır sayısı |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1 |
| 2 | 2 | 1 | 1 | 2 |
| 3 | 3 | 0 | 1 | 3 |
| 4 | 6 | 1 | 2 | 4 |
| 5 | 10 | 1 | 3 | 5 |
| 6 | 20 | 2 | 5 | 6 |
| 7 | 35 | 0 | 5 | 7 |
| 8 | 70 | 1 | 6 | 8 |
| 9 | 126 | 1 | 7 | 9 |
| 10 | 252 | 2 | 9 | 10 |
| 11 | 462 | 1 | 10 | 11 |
| 12 | 924 | 2 | **12** | **12** |

On birinci satıra kadar toplam elde hep satır sayısının gerisindedir. On ikinci satırda yetişir: 2'nin oku 12'ye düşer.

## 4. Ok

> **Teorem 1 (Bow Draw).** p asal olsun. Eldelerin toplamı satır sayısına tek bir yerde eşit olur: E(n, p) = n yalnız n = n(p)'de. Öncesinde toplam elde hep küçük, sonrasında hep büyüktür. n(2) = 12, n(3) = 33 ve p ≥ 5 için
>
> n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17) / 6,  ε = p'nin 3'e bölümünden kalan.

| p | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| n(p) | 12 | 33 | 144 | 378 | 1419 | 2316 | 5118 | 7110 | 12537 | 24972 | 30450 |

Durum: **KANIT**, elle, bütün asallar için. Kanıt her tek taban (asal ya da kopya) ve taban 2 içindir. Her asal ya tektir ya da 2'dir. Yayımlandı: Bow Draw, sürüm 1.0, doi:10.5281/zenodo.24451375 (Bölüm 5.4 ve 5.5). Kanıtın tamamı Ek D'dedir.

Her taban için okun yeri:

```
b çift:             n(b) = b³ + b² + b − 2
b ≡ 1 (mod 6):      n(b) = b³ + (2b² + 2b − 7) / 3
b ≡ 3 (mod 6):      n(b) = b³ + (2b² + 2b − 6) / 3
b ≡ 5 (mod 6):      n(b) = b³ + (4b² + 5b − 11) / 6
```

Okun öteki özellikleri (hepsi **KANIT**):

- b³ < n(b) < (b + 1)³. Ok tabanın küpünün biraz ötesine düşer. Oklar taban sırasıyla dizilir ve okun yerinin küp kökünün tam kısmı tabanın kendisidir.
- Tek tabanda eldeler satır sayısının en çok (b − 1)(b + 2) gerisine düşer. Bu en dip n = b³ − 1'dedir.
- Eldelerin toplamı satırlar tek tek gezilmeden, kapalı bir toplamla hesaplanır.

Çift tabanların 2 dışındakileri (4, 6, 8, …) asal değildir. Kopyadır. Onlarda eldelerin formüldeki yerde satıra yetiştiği kanıtlıdır (bilgisayar destekli: 54 polinom sertifikası). Başka yerde yetişmediği b < 2000 için sayılmıştır. Bu not asallarla ilgili değildir: asallar için Teorem 1 eksiksizdir.

## 5. Ritim

Ok, d'nin sıfıra ulaştığı yerdir. Oraya giden yol rastgele değildir.

> **Teorem 2 (ritim).** b ≥ 3 tek olsun. 0 ≤ n ≤ b³ − 1 − 2b² için d(n + 2b²) = d(n) − (b + 1).

Her tam vuruş (2b² satır) bir öncekinin aynısıdır. Yalnız b + 1 aşağıdadır. Tek asallarda d'nin yolu bu yüzden hep aynıdır:

- b² satır boyunca iner: satır başına ortalama yarım elde çıkar (yalnız alt hane taşar).
- b² satır boyunca çıkar: satır başına bir buçuk elde (ikinci hane de taşar).
- bunu b yarım vuruş boyunca tekrarlar. Çıkışların bittiği yerlerde d = −(b + 1)·j'dir.
- son vuruş iniştir ve n = b³ − 1'de biter: en dip, −(b − 1)(b + 2).
- sonra satır başına iki buçuk eldeyle çıkar ve yaklaşık (2/3)·b² satır sonra, tam okta, satıra yetişir.

Bu yolun altında tek bir kural vardır: tek tabanda r = (b − 1)/2 olmak üzere bir hane, r'den küçükse gelen eldeyi söndürür, r ise geçirir, r'den büyükse elde üretir. Bu üç iş bir mantık kapısının üç ayarıdır.

![Şekil 1. Solda 7 ve 13, her biri kendi aralığında (n/p³): aynı bant, farklı sayıda vuruş. Sağda 13, 19, 31 ve 41 vuruş ölçeğinde (n/p²): eğriler üst üste.](../figures/sekil_ritim.png)

Aynı eksende asalların eğrileri birbirine benzemez: 7'ninki 378'de, 13'ünkü 2316'da biter ve vuruş sayıları farklıdır. Her biri kendi vuruş ölçüsüyle (b² satır) çizilince aynı eğriyi verir: d(n)/b², n/b² ekseninde, her tek tabanda aynı üçgen dalganın en çok 3/(2b) yakınındadır (Ek A).

| komşu asallar | kendi aralığında (n/p³) eğrilerin en büyük farkı | vuruş ölçeğinde (n/p², ilk altı yarım vuruş) |
|---|---|---|
| 13, 17 | 0,47 | 0,09 |
| 19, 23 | 0,48 | 0,05 |
| 29, 31 | 0,49 | 0,02 |
| 37, 41 | 0,49 | 0,02 |

Asallar farklı görünür, aynı davranır.

Durum: **KANIT**. Teorem 2, yayımlanan Bow Draw kanıtının Adım 0 ve Adım 1'inden çıkar. Tam kanıt Ek A'dadır. Teorem her tek taban içindir. Tek kopyalar da aynı ritmi vurur. Asal ile kopya ritimde değil, okta ayrılır (Bölüm 6). 2 tek çift asaldır ve çift tabanların biçimindedir: en dibi daha erkendedir.

## 6. Asal mı, kopya mı

Okun düştüğü yerde iki sayıya bakılır: satır sayısı n(b) ve orta hanelerin çarpımında b'nin gerçekten kaç kere bulunduğu, V_b(n(b)).

> **Teorem 3 (asallık).** b ≥ 2 için: b asaldır ⇔ V_b(n(b)) = n(b). b bir kopyaysa V_b(n(b)) > n(b).

Çift asalsa taşmalar tam okun düştüğü yerde durur. Kopyaysa okun ötesine geçer.

| b | ok n(b) | çarpımdaki b sayısı | fark | |
|---|---|---|---|---|
| 2 | 12 | 12 | 0 | asal |
| 3 | 33 | 33 | 0 | asal |
| 4 | 82 | 84 | 2 | kopya (2·2) |
| 5 | 144 | 144 | 0 | asal |
| 6 | 256 | 424 | 168 | kopya (2·3) |
| 7 | 378 | 378 | 0 | asal |
| 8 | 582 | 668 | 86 | kopya (2·2·2) |
| 9 | 787 | 859 | 72 | kopya (3·3) |
| 10 | 1 108 | 1 952 | 844 | kopya (2·5) |
| 11 | 1 419 | 1 419 | 0 | asal |
| 12 | 1 882 | 4 074 | 2 192 | kopya (2·2·3) |
| 13 | 2 316 | 2 316 | 0 | asal |

En dar yer 4'tür. 4'ün oku 82'ye düşer. O satıra kadar 2'nin eldeleri 169 tanedir, 4 = 2·2 olduğundan çarpımdaki 4'lerin sayısı 84'tür ve 82'yi geçer.

![Şekil 2. Okun düştüğü yerde çarpımdaki b sayısının satır sayısına oranı, 2 ≤ b ≤ 100. Asallar tam 1 çizgisinde. Kopyaların hepsi çizginin üstünde.](../figures/sekil_asal_kopya.png)

Şekil girişteki bakışı gösterir. Okta asalların hepsi aynı yerde durur: 2'den 100'e 25 asalın hepsinde oran tam 1'dir. Dağınık olan kopyalardır: 74 kopyanın oranı 1,02 (b = 4) ile 3,23 (b = 60) arasında düzensiz dağılır.

Durum: **KANIT**. Sonlu bir kısmı bilgisayarla. Kanıt eldelerin sayılmasına (Kummer), Teorem 1'e ve şu lemmaya dayanır: p asal, a ≥ 2 ve N ≥ n(p^a) ise E(N, p) ≥ a·(N + 1). Lemmanın kanıtında bir blokta elde payı tam hesaplanır (tek p'de ½·(1 − 1/p^(j+1))), p ≥ 11 için ve küçük asalların büyük kuvvetleri için bu yeter. Teorem 3 için geriye yalnız on bir taban kalır: 4, 8, 9, 16, 18, 25, 27, 32, 49, 64 ve 81. Her birinde tek bir sayı hesaplanır ve eşitsizlik tutar (b = 4'te 169'a karşı 166). Tam kanıt ve on bir sayının tablosu Ek E'dedir.

Teorem asallığı tanımlar. Hızlı bir sınama değildir (Wilson teoremi gibi).

## 7. Kopyalar

Kopyalar düzenli şeritlerdir. 2'nin kopyaları her 2 sayıda bir gelir, 3'ünküler her 3 sayıda bir, 5'inkiler her 5 sayıda bir. Her şerit tek başına kusursuz bir desendir. Bütün şeritler sayıların üstüne konup kapattıkları yerler çıkarılınca, geriye kalan yerler asallardır.

![Şekil 3. 2, 3, 5 ve 7'nin kopyaları ve kalanlar, 120'ye kadar. Kalanların hepsi asaldır.](../figures/yokluk_seritler.png)

| | sayılar (2'den 30'a) |
|---|---|
| 2'nin kopyaları | 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30 |
| 3'ün kopyaları (yeni kapananlar) | 9, 15, 21, 27 |
| 5'in kopyaları (yeni kapananlar) | 25 |
| kalan | 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 |

Bu fikrin kendisi Eratosthenes eleğidir (**KLASİK**). Benim eklediğim, kopyayı bölmeden, eldelerle tanımak (Teorem 3) ve kopyanın okunun nereye düştüğünü söylemektir:

> **Teorem 4 (kopyanın oku).** m karesiz bir kopya (asal çarpanları birer kez geçen) ve q en büyük asal çarpanı olsun. Orta hanelerin çarpımında m'nin sayısı satır sayısına yalnız n = n(q)'da eşit olur. Öncesinde küçük, sonrasında büyüktür.

6 → 33 (3'ün oku), 15 → 144 (5'in oku), 77 → 1419 (11'in oku). Karesiz bir kopyanın kendine ait yeni bir oku yoktur. Eski bir okun yerine düşer. Bir sonuç: o yerin küp kökünün tam kısmı, kopyanın en büyük asal çarpanıdır. Çarpanları önceden bilmek gerekmez.

Durum: **KANIT** (Bow Draw makalesi, Bölüm 5.7. Ek D).

**Karesiz olmayan kopyalar.** Bir asal kuvvetinde (4, 8, 9, 25, …) ok tek bir satıra düşmez. Çözümleri bir pencereye yayılır. q^a için K(n), orta hanelerin çarpımında q^a'nın sayısı olsun (q'nun eldelerinin a'ya bölümünün tam kısmı). Pencerenin başı α, K(n) ≥ n olan ilk satırdır. Sonu ω, K(n) ≤ n olan son satırdır. Asalda pencere tek satırdır: okun kendisi. Bir kuvvetin penceresinde hiç çözüm bulunmayabilir (Teorem 18).

> **Teorem 11 (kopyanın oku, genel).** m bir kopya ve asal kuvveti çarpanları q₁^a₁, …, q_k^a_k olsun.
>
> (i) n satırında çarpımdaki m sayısı n'ye eşittir ⇔ çarpanlardan birinde K_i(n) = n'dir ve öteki bütün çarpanlarda K_j(n) ≥ n'dir.
>
> (ii) Bir çarpanın penceresi ötekilerin hepsinin penceresinden sonra başlıyorsa, m'nin çözümleri tam o çarpanın çözümleridir.

*Kanıt.* Çarpımdaki m sayısı, çarpanların sayılarının en küçüğüdür: K_m(n) = en küçük K_i(n). (i) En küçüğün n olması, birinin n olması ve hiçbirinin n'den küçük olmamasıdır. (ii) Pencereler sonludur: asalda Teorem 1'e, a ≥ 2'de Teorem 3'ün lemmasına göre K_j(n), n(q_j^a_j)'den sonra hep n'den büyüktür. i çarpanının penceresi ötekilerden sonra başlasın: α<sub>i</sub> > ω<sub>j</sub>. n, i'nin bir çözümüyse n ≥ α<sub>i</sub> > ω<sub>j</sub> olduğundan öteki çarpanlarda K_j(n) > n'dir, (i)'ye göre n, m'nin çözümüdür. Tersine n, m'nin bir çözümüyse K_i(n) ≥ n'dir, yani n ≥ α<sub>i</sub> > ω<sub>j</sub>. Öteki çarpanlarda K_j(n) > n olduğundan eşitlik i'dedir. ∎

Karesiz kopyada pencereler tek satırdır ve sıralıdır, (ii) Teorem 4'ü verir. Genel kopyada yayımladığım gözlem "çözümler, en uzağa düşen çarpanın çözümleridir" idi ve 1000'e kadar üç istisnası vardı. Teorem 11 istisnaları açıklar: kural, pencereler ayrıkken doğrudur. İstisnalar pencereleri iç içe geçen sayılardır.

| asal kuvveti | pencere [α, ω] | çözüm sayısı |
|---|---|---|
| 4 | [60, 75] | 12 |
| 8 | [252, 329] | 11 |
| 9 | [321, 356] | 7 |
| 16 | [1020, 1339] | 7 |
| 25 | [3668, 3669] | 2 |
| 27 | [2913, 3272] | 21 |
| 32 | [4092, 5435] | 15 |
| 49 | [18710, 18710] | 1 |

**SAYIM.** 1000'e kadar, karesiz olmayan ve en az iki asal çarpanı olan 367 kopya vardır. 364'ünde pencereler ayrıktır. Pencereleri iç içe geçen üç sayı tam yayımlanan üç istisnadır: 72 = 8·9 (pencereler [252, 329] ve [321, 356]), 360 = 8·9·5 ve 544 = 32·17 (17'nin oku 5118, 32'nin penceresinin içinde). Çözümleri (i)'den çıkar: 72 ve 360 için 321, 323, 324, 325, 326, 327, 328, 340, 356, 544 için 5118'den 5435'e on üç satır.

Pencerelerin yeri iki ailede kapalı formülle bellidir.

> **Teorem 12 (2'nin kuvvetlerinin penceresi).** a ≥ 2 olsun. 1 ≤ n < 4^(a+1) − 4 için çarpımdaki 2^a sayısı n'den küçüktür, n = 4^(a+1) − 4'te tam n'dir. Pencerenin içinde, 2^(a−1)'in yolunun 4^(a+1) satır kaydırılmış ve 2 yükseltilmiş bir kopyası vardır.

a = 1'de aynı formül 12'yi, 2'nin okunu verir: oklar ve pencereler tek bir ailedir. Durum: **KANIT**, elle (Ek F).

> **Teorem 13 (asal karesinin oku).** p ≥ 5 asal olsun. α(p) = p⁵ + (2/3)·p⁴ + c₃·p³ + c₂·p² + c₁·p + c₀ satırı, çarpımdaki p² sayısının satır sayısına yetiştiği ilk satırdır ve orada tam eşittir. Başka çözüm yoktur. Yalnız p ≡ 5 (mod 36) iken α(p) + 1 de çözümdür. Katsayılar p'nin 6'ya, 36'ya ve 60'a göre kalanına bağlıdır (Ek F'deki tablo), p ≡ 1 (mod 6) için α(p) = p⁵ + (4p⁴ + 4p³ + 8p² + 9p − 13)/6.

α(5) = 3668, α(7) = 18 710, α(11) = 172 015, α(13) = 392 041. Durum: **KANIT**. Yolun biçimi elle kanıtlıdır: eldeler p⁵'ten önce hep eksiktir, sonra hiç azalmadan büyür ve bir daha geri düşmez (Lemma 13.1). Okun çevresindeki dört satırın değeri polinom sertifikasıyla kanıtlıdır (bilgisayar destekli. Her sınıfta 13 ya da 17 sertifika). Sayım: 1600'e kadarki 249 asalın hepsinde formül tamdır.

> **Teorem 14 (3'ün kuvvetlerinin penceresi).** a ≥ 1 olsun. 1 ≤ n < 4·9^a − 3 için çarpımdaki 3^a sayısı n'den küçüktür, n = 4·9^a − 3'te tam n'dir.

a = 1'de formül 33'ü, 3'ün okunu verir. Durum: **KANIT**, elle (Ek F).

> **Teorem 15 (pencerenin sonu).** 2'nin ve 3'ün kuvvetlerinde pencerenin içinde bir önceki kuvvetin yolunun kaydırılmış ve 2 yükseltilmiş bir kopyası vardır. Kaydırma boyu 2^a için 4^(a+1), 3^a için 4·9^a'dır. Pencerenin sonu ω bu kopyaların zinciriyle bulunur ve 2^a için |ω − 4^(a+2)/3| < (64/3)·(a + 2), 3^a için |ω − 9^(a+1)/2| < (27/2)·(2a + 5). Pencerenin boyunun başına oranı 2'nin kuvvetlerinde 1/3'e, 3'ün kuvvetlerinde 1/8'e gider.

Zincirin son terimi küçük bir sayımdır. Onun için kapalı biçim vermiyorum. 2^60'ın penceresinin sonu 37 basamaklı bir sayıdır ve b = 3 düzeyinde 511 satır sayılarak bulunur. Durum: **KANIT**, elle (Ek F).

**Genel kuvvet.** Küpler ve daha yüksek kuvvetler ayrı ayrı ele alınmaz. Taban, kuvvet, hane ve hanenin yeri aynı anda değişken tutulur. b tek bir taban, r = (b − 1)/2, c<sub>J</sub> = (b^J − 1)/2 olsun, κ(h), h'nin katlanmasındaki elde sayısı ve V(m) = κ(0) + … + κ(m). b^J'lik bir blokta eldelerin toplamı A<sub>J</sub> = J·b^J/2 − (b^J − 1)/(2(b − 1))'dir.

> **Teorem 16 (tek yineleme).** d bir hane ve 0 ≤ y < b^J olsun. O zaman V(d·b^J + y) = d·A<sub>J</sub> + [d > r]·(c<sub>J</sub> + (d − r − 1)·b^J) + V(y) + ek. Ek, d < r ise 0, d = r ise max(0, y − c<sub>J</sub>), d > r ise y + 1'dir.

Kuvvet bu yinelemeye yalnız bir çıkarma olarak girer: b^a için bakılan sayı 2·V(m) − 2a·m'dir. Bir hanenin eldesi kesinleşince kalan yol bir alt kuvvetin yoludur, b^a'nın yolu, b^a ve b^(a−1) yollarının kaydırılmış kopyalarından örülür. Durum: **KANIT**, elle (Ek G).

> **Teorem 17 (pencerenin yeri).** b ≥ 5 tek ve a ≥ 1 olsun. 1 ≤ n ≤ b^(2a+1) − 1 için çarpımdaki b^a sayısı n'den küçüktür, n ≥ (b + 1)·b^(2a) için n'den büyüktür. Arada, b^(2a) + 1 ≤ n′ ≤ 2·b^(2a) − 2 için Δ<sub>a</sub>((b − 1)·b^(2a) + n′) = Δ<sub>a−1</sub>(n′) − (3/2)·(b^(2a) − 1).

Yani b^a'nın bütün çözümleri tek bir bloktadır ve pencere, b^(a−1)'in yolunun (3/2)(b^(2a) − 1) yüksekliğinden geçtiği yerdir. Durum: **KANIT**, elle (Ek G).

> **Teorem 18 (varlık).** a tekse b^a'nın en az bir çözümü vardır: sayının satır sayısına ilk yetiştiği satır çözümdür. a çiftse çözüm olmayabilir, o zaman eldeler a·n − 1'den a·n + a'ya atlar. b ≡ 911 (mod 2520) olan her tabanda dördüncü kuvvet böyle atlar, 911 asaldır ve 911⁴'ün hiç çözümü yoktur.

Her asalın bir oku vardır. Her asal kuvvetinin yoktur. Durum: ilk iki cümle **KANIT**, elle. Sınıftaki atlama **KANIT**, bilgisayar destekli (polinom sertifikası), 911⁴'te başka çözüm olmadığı kesin hesap. Dördüncü kuvveti çözümsüz tabanlar tam bu sınıftır (Teorem 23), 30 001'e kadarki asalları 911, 26 111 ve 28 631'dir. Altıncı kuvvette ilki 1031'dir.

> **Teorem 19 (iki hane).** 0 ≤ z < b² için κ(b²·h + z) = κ(z) + κ(h) + [z > c₂]·t<sub>r</sub>(h), t<sub>r</sub>(h), h'nin sonundaki r hanelerinin sayısıdır. Buradan G<sub>a</sub>(b²·m + z) = b²·G<sub>a−1</sub>(m − 1) + R ve |R| < (2,5·a + 1)·b².

Kuvvet bir artınca yol b² kat büyür ve her şey iki hane kayar. Durum: **KANIT**, elle (Ek G). Bunun ölçülen sonucu (**SAYIM**, 5 ≤ b ≤ 30 001, a ≤ 9): ilk yetişme satırı n₀(b^a) = b²·n₀(b^(a−1)) + Q ve Q, b²'nin küçük bir katıdır (b ≥ 1001'de 2,2·b² ile 2,2·a·b² arasında). Üst üç katsayı her kuvvette aynıdır: n₀(b^a) = b^(2a+1) + (2/3)·b^(2a) + k·b^(2a−1) + …. K, b ≡ 5 (mod 6) iken 5/6, öteki tek tabanlarda 2/3'tür. Sınıf polinomunun üst katsayıları bir önceki kuvvetin polinomundan olduğu gibi gelir. Her kuvvet altına üç yeni katsayı ekler ve sınıfı inceltir. Bu kalıtım a = 2, 3, 4, 5, 6 için bütün sınıflarda kanıtlıdır (Teorem 23). Her a için kanıtı yok.

> **Teorem 20 (küpün oku).** b ≡ ±1 (mod 6), b ≥ 5 olsun. N(b) = b⁷ + (2/3)·b⁶ + ((3 + ε)/6)·b⁵ + … satırı b³'ün bir çözümüdür ve bir önceki satırda sayı eksiktir. Katsayılar b'nin 36, 60, 108, 120, 180, 420 ya da 1260'a göre kalanına bağlıdır (42 sınıf, Ek G'deki tablo).

Durum: **KANIT**, bilgisayar destekli (48 polinom sertifikası). N(b) ilk çözümdür: Teorem 23. 5³ için 91 848, 7³ için 916 972, 11³ için 20 814 137.

> **Teorem 21 (baş terimler).** b ≥ 5 tek ve a ≥ 1 olsun. O zaman |n₀(b^a) − b^(2a+1) − (2/3)·b^(2a)| < 3·b^(2a−1).

İlk iki katsayı her tabanda ve her kuvvette 1 ve 2/3'tür. Durum: **KANIT**, elle (Ek G).

> **Teorem 22 (3'ün katı tabanlar).** b ≡ 3 (mod 6) ve a ≥ 1 olsun. O zaman n₀(b^a) = b^(2a+1) + (2/3)·(b^(2a) + b^(2a−1) + … + b) − 2. Bu satır ilk çözümdür ve orada eldeler a·n + (a − 1)'dir.

Taban ve kuvvet bu formülde birlikte değişkendir. b = 3'te 4·9^a − 3'ü, yani Teorem 14'ü verir. Geçişteki sayı hep aynı haneyle yazılır: baş hane r, sonraki 2a hanenin hepsi (5b − 3)/6. Durum: **KANIT**, elle (Ek G).

> **Teorem 23 (sınıflar).** a = 1, 2, 3, 4, 5, 6 için ilk yetişme satırı, her tek b ≥ 5'te, b'nin sınıfına göre 2a + 1'inci dereceden bir polinomdur. Sınıf sayısı (b ≡ ±1 mod 6) 2, 9, 42, 188, 916, 5217 ve modüllerin en küçük ortak katı 6, 180, 7 560, 1 587 600, 2 444 904 000, 40 047 527 520 000'dür. Küpte Teorem 20'nin N(b)'si bütün tabanlarda ilk çözümdür. Dördüncü kuvvette hiç çözümü olmayan tabanlar tam olarak b ≡ 911 (mod 2520) olanlardır. Altıncı kuvvette bunlar tam olarak 30 sınıftır, modül 180 180 ve 360 360. En küçük taban 1031'dir. Her sınıf polinomunun üst katsayıları bir önceki kuvvetin polinomundan gelir.

Kanıt, kesin hesabın tek bir taban yerine bütün bir sınıf için yürütülmesidir: b = M·t + c yazılır, t simge olarak tutulur ve her karşılaştırma her t ≥ t₀ için kanıtlanır. Bir hane sınıfta polinom değilse sınıf bölünür. Sınıflar aranmaz. Hesap onları kendisi üretir. Eşiğin altındaki tabanlar tek tek hesaplanır. Formüle uymayan birkaç küçük taban Ek G'deki tablodadır. Durum: **KANIT**, bilgisayar destekli. Aynı araç a = 1'de makaledeki ok formülünü ve a = 2'de Teorem 13'ün tablosunu kendisi üretir.

Bu teoremlerde asallık kullanılmaz: aynı özdeşlik, sınıftaki her taban için eldelerin sayısı olarak doğrudur. Sayımların tutmasının nedeni budur. Desen bir sayı ya da bir sabit değildir. Bir formüldür, bir yöntemdir: her kuvvette iki hane daha üretir.

Durum: Teorem 11 **KANIT**. Pencerelerin sonlu olduğu Teorem 1'e ve Teorem 3'ün lemmasına dayanır. Tablodaki pencereler sayımdır (her kuvvet 3·q^(2a+1)'e kadar tarandı), 2'nin ve 3'ün kuvvetlerinde baş ve son, asal karelerinde okun yeri Teorem 12-15'le kanıtlıdır.

Asal bir varlık değildir. Asal, kopyaların bıraktığı yerdir.

## 8. Bir sonraki asal

FactorX'in çekirdeği şu kuralla işler: sayı kendine denk gelince yenisi türer. Çekirdekte orta hanelerin büyük bir çarpımı asal üsleriyle yazılır, k birer birer sayılırken her adımda bir satır çarpımdan çıkar ve bazı asalların üssü düşer.

> **Teorem 5 (asal takibi).** k asaldır ⇔ k adımında, daha önce hiçbir adımda düşmemiş bir asal ilk kez düşer. O asal k'nın kendisidir ve düşüşü tam 1'dir.

*Kanıt.* Bir satırın orta hanesini bölen asallar satır numarasını geçmez. Bu yüzden p, k < p iken hiç düşmez. k = p'de orta hanenin payında tek bir p vardır, paydasında yoktur: p tam 1 düşer. k bir kopyaysa k. satırın orta hanesini bölen her q asalı k'den küçüktür ve kendi adımında zaten düşmüştür. ∎

Her asal, sayma tam kendisine geldiğinde ilk kez kıpırdar. Ondan önce donuktur. Liste asalları sırayla, eksiksiz ve yanlışsız işaretler.

Bunu ileriye doğru okumak için kadran kullanılır. Her q asalının bir kadranı vardır. Sayarken her adımda bir ilerler ve eşiğine (q'ya) varınca hiçliğe döner. Kadranın hiçliğe döndüğü sayılar q'nun kopyalarıdır.

> **Teorem 6 (kadranlar).** p asal olsun ve her q ≤ p asalının kadranı p'deki yerinde dursun. p < n < p² için: n asaldır ⇔ n'de hiçbir kadran hiçlikte değildir.

*Kanıt.* n bir kopyaysa en küçük asal çarpanı q ≤ √n < p'dir ve q'nun kadranı n'de hiçliktedir. n asalsa hiçbir q ≤ p onu bölmez. ∎

p'ye kadar kurulmuş kadranlar, p²'ye kadarki bütün asalları bölme yapmadan, yalnız sayarak verir. Bir sonraki asal bellidir: kadranların hiçbirinin hiçliğe dönmediği ilk sayıdır. Her yeni asal kendi kadranını açar ve sayma sürer.

Örnek, p = 23 (kadranlar 2, 3 ve 5, 7'nin karesi 49 daha ileride):

| eklenen | sayı | kadranlar |
|---|---|---|
| 1 | 24 | 2'nin kadranı hiçlikte: kopya |
| 2 | 25 | 5'in kadranı hiçlikte: kopya |
| 3 | 26 | 2'nin kadranı hiçlikte: kopya |
| 4 | 27 | 3'ün kadranı hiçlikte: kopya |
| 5 | 28 | 2'nin kadranı hiçlikte: kopya |
| 6 | 29 | hiçbir kadran hiçlikte değil: **asal** |

Eklenmesi gereken sayı kadranların o andaki durumundan çıkar: 23'ten sonra 6, 89'dan sonra 8, 113'ten sonra 14, 1327'den sonra 34, 31 397'den sonra 72. Sayı bellidir. Kısa bir formülü yoktur, hesabı uzundur.

Durum: Teorem 5 **KANIT** (yukarıda, elle). Teorem 6 **KANIT** (yukarıda. Fikir Eratosthenes eleğidir, kadran dili benim). Hız iddiam yok: kadranlar bir elektir.


Aynı şey, sayacın gözüyle. Çekirdek{n, 0}, 0'dan n'ye kadar orta hanelerin çarpımıdır. Sayarken her adımda çekirdeğe bir satır eklenir.

> **Teorem 25 (sayaç: asala gelince tam 1).** ilk(b), b'nin çekirdekte ilk kez göründüğü satır olsun (her q^e ‖ b için q'nun eldeleri e'ye yetişir). b asalsa ilk(b) = b'dir ve b orada 0'dan tam 1'e geçer. b bir kopyaysa ilk(b) < b'dir. Tek istisna 4'tür.

*Kanıt.* Asal kısmı: k < p iken k! p içermez, k = p'de p! tek bir p içerir ve iki kat p'den küçüktür: tam 1. Kopya kısmı (Kummer'e göre q'nun sayısı, ⌊k/2⌋ + ⌈k/2⌉ toplamının q tabanındaki eldeleridir): n bir kopya, n ≠ 4 ve q^e ‖ n olsun, n ≥ 2q. q tekse k = q satırı 1 elde verir, i = 0, …, e − 2 için k = (q + 1)·q^i satırında yarımın i'nci hanesi (q + 1)/2'dir ve ikiyle toplanınca q'yu aşar. Bu satırlar farklıdır ve en büyüğü q^e'den küçüktür: en az e elde. q = 2 ise 2, 4, …, 2^(e−1) satırları birer elde, 6. satır 2 elde verir (n ≥ 8): en az e + 1. n = 4'te yalnız 2. satır elde verir: 1 elde var, 2 gerekir. ∎

Sayaç S(k), k'ye kadar ilk(b) = b olan sayıların sayısıdır. Her asalda tam 1 artar, başka hiçbir yerde artmaz: sonsuza kadar dönen bir vites. Bir sonraki asal, sayacın bir sonraki arttığı yerdir. Tek satırda, χ(n) = 1 eğer n çekirdek{n − 1, 0}'ı bölmüyorsa, yoksa 0 olmak üzere (x ≥ 4):

```
sonraki(x) = x + 1 + Σ_{j = x+1}^{2x−1}  Π_{n = x+1}^{j} (1 − χ(n))
```

Çarpım, x'ten sonraki ilk asala kadar 1, sonra 0'dır. Toplam aradaki kopyaların sayısıdır. Üst sınır Bertrand varsayımındandır (Bertrand 1845, kanıtı Chebyshev 1852). Asalları sayarak bulan klasik formül Willans'ındır (Willans 1964). O, Wilson teoremiyle bir asallık işareti kurar ve n'inci asala kadar sayar. Bizim formül işareti çekirdekten, eldelerle alır ve bir öncekinden sonrakine gider. Bir öncekinden sonrakini veren bir başka bilinen formül Gandhi'nindir (Gandhi 1971). Örnek: sonraki(97) = 97 + 1 + 3 = 101, 98, 99 ve 100 çekirdekte zaten vardır (ilk kez 8., 11. ve 6. satırda görünürler). Sayıldı: 4 ≤ x ≤ 5000.

Klasik karşılıkları: asal kısmı p'nin (p − 1)!'i bölmemesinin, kopya kısmı "n kopya ve n ≠ 4 ise n, (n − 1)!'i böler" sonucunun bu çarpımdaki karşılığıdır. İkisi Wilson teoreminin (Waring 1770, kanıtı Lagrange 1771) dayandığı ayrımdır. Bizim formül aynı ayrımı (n − 1)! yerine çekirdek{n − 1, 0} üzerinden, eldelerle yapar. Bir sonraki asalı bir öncekinden okumak, sayının kendisi kadar doğaldır: 16 + 5 = 21 demek için 16'yı bilmek gerekir, 0'a 1 eklenince 1 olduğunu kabul ettiğimiz için 5'e 3 eklenince 8 olur. Durum: Teorem 25 **KANIT**, elle (üçe ve daha çok kata katlamada kopya kısmı sayıldı, b ≤ 3000).

## 9. Başka evrenler: üçe ve daha çoğa katlamak

Satır ikiye değil m eş kata katlanabilir: katlar ⌊k/m⌋, ⌊(k + 1)/m⌋, …, ⌊(k + m − 1)/m⌋ olur ve toplamları yine k'dır. Katların orta hanesi c_m(k) = k! / (katların faktöriyellerinin çarpımı), eldeler yine katlar birleşirken sayılır.

> **Teorem 7 (ortak artış).** m·p^i ardışık satırda i. seviyeye geçen eldenin ortalaması tam (m − 1)/2 · (1 − 1/p^i)'dir. Kat sayısı bir artınca bu ortalama ½ · (1 − 1/p^i) artar.

Yani hiç katlamayınca (m = 1) elde yoktur ve evrenden evrene artış yarımdır: ikiye katlamada ½, üçe katlamada 1, on bire katlamada 5.

> **Teorem 8 (üçe katlamak).** m = 3 ve p ≥ 5 asal olsun.
>
> p ≡ 2 (mod 3) ise: 1 ≤ n ≤ p² + p − 3 için d(n) < 0, p² + p − 2 ≤ n ≤ p² + 2p − 1 için d(n) = 0 (p + 2 satır), n ≥ p² + 2p için d(n) > 0.
>
> p ≡ 1 (mod 3) ise: 1 ≤ n ≤ p² + (3p − 5)/2 için d(n) < 0, n ≥ p² + (3p − 3)/2 için d(n) > 0. d hiç 0 olmaz, −1'den +1'e atlar.

| p | 5 | 7 | 11 | 13 | 17 | 19 |
|---|---|---|---|---|---|---|
| eşitlik | 28 … 34 | yok | 130 … 142 | yok | 304 … 322 | yok |
| ilk artı | 35 | 58 | 143 | 187 | 323 | 388 |

> **Teorem 9 (dört ve daha çok kat).** m ≥ 4 ve p ≥ 3 asal olsun. 1 ≤ n ≤ 3p − 3 için d(n) < 0, d(3p − 2) = 0, n ≥ 3p − 1 için d(n) > 0. Tek istisna m = 4, p = 5'tir: orada ayrıca d(24) = 0 olur.

Dört ve daha çok kata katlamada ok kat sayısından bağımsızdır: 11, 13 ve 17 kat aynı yeri verir.

Bütün evrenler tek bir satırda birleşir. Kat sayısı m, taban b ve eşik a (satır başına aşılması gereken elde. Asal kuvvetinde kuvvet) bilinmeyen olsun, n₀, eldelerin satır başına a'ya ilk yetiştiği satır.

> **Teorem 24 (eşik yasası).** 2a = (m − 1)·q + r yazılsın (0 ≤ r < m − 1) ve B = b^(q+1). Yeterince büyük her b için (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ), K ve δ, m ile a'ya bağlı açık sayılardır ve δ, m²/b gibi küçülür. r = 0 iken n₀ ≥ B. Yani n₀ = (r + 1)·b^(q+1)·(1 + O(m²/b)).

Alttaki q seviye satır başına ortalama q·(m − 1)/2 elde verir (Teorem 7). Eşiğe kalan r/2'yi q + 1'inci seviye tamamlar. O seviyenin toplamı ∫₀^C ⌊t⌋ dt'dir ve (r/2)·C'ye ilk kez C = r + 1'de yetişir. Ok bu yüzden (r + 1)·b^(q+1)'dedir. Bow Draw (m = 2, a = 1: b³), üçe katlama (b^(a+1)), dört ve daha çok kat (3b. Tam değeri 3b − 2) ve asal kuvvetleri (b^(2a+1)) bu satırın özel durumlarıdır. Eşik bir artınca ya katsayı büyür ya da ok bir hane ileri kayar. Durum: **KANIT**, elle (Ek H). Küçük tabanlarda yalnız sayıldı: 79 durumda üs hep q + 1.

**Neden yalnız iki ve üç.** Eldelerin satıra yetişmesi için satır başına ortalama 1 elde gerekir. Teorem 7'ye göre ikiye katlamada bir seviye yarım verir. İki seviye gerekir ve ok p³'e düşer. Üçe katlamada bir seviye 1 − 1/p verir: eldeler satıra ancak ikinci seviye başlayınca yetişir ve ok p²'nin hemen ötesine düşer. Dört ve fazlasında ilk seviye tek başına yeter. Okun derine düştüğü evrenler bu yüzden yalnız ikiye ve üçe katlamadır.

![Şekil 4. Eldelerin satıra oranı, p = 11 ve p = 101, m = 2, 3, 4, 5, 11, 13, 17. Eğrinin 1 çizgisini kestiği yer oktur.](../figures/artis_gidisat.png)

Durum: Teorem 7, 8 ve 9 **KANIT**, elle. Kanıtlar Ek B'dedir. Tek araç Legendre'nin formülüdür. Okuduğum kaynaklarda aramadım. Bilinen sonuçlar olabilir.

Asal ile kopyayı okta ayıran, ikiye katlamadır. Üçe ve daha çoğa katlamada kopyaların çoğu da okta tam eşitlik verir (**SAYIM**): Teorem 3'ün karşılığı o evrenlerde yoktur.

## 10. Yarım ve Riemann'ın ok dili

"Yarım" bu çalışmada üç ayrı yerde çıkar. Üçü aynı şey değildir.

| yarım | ne söylüyor | durum |
|---|---|---|
| elde yarımı | iki eş kat birleşirken bir hanede elde çıkma payı: p = 2'de tam ½, tek p'de ½·(1 − 1/p^(j+1)) | **KANIT** |
| evren artışı | kat sayısı bir artınca ortalama elde yarım artar (Teorem 7) | **KANIT** |
| sapma yarımı | asal sayımının düzgün eğriden sapması en çok x^(½ + ε) boyundadır | Riemann hipotezi |

İlk ikisi ortalamadır: eldelerin ne kadarının düştüğünü söyler. Üçüncüsü bir sınırdır: sayımın ortalamadan en çok ne kadar uzaklaşabileceğini söyler. Yarım, ikiye bölmek değildir. Katlamaktır. Çift de 2 demek değildir: her evrenin çifti kendi asalıdır.

Sapma yarımı ok dilinde yer değiştirir. Θ<sub>ok</sub>(y), okları y'ye kadar düşen asalların ln p toplamı, t(y), t³ + (2/3)·t² = y'nin kökü olsun.

> **Teorem 10 (Riemann'ın ok dili).** Riemann hipotezi ⇔ her ε > 0 için Θ<sub>ok</sub>(y) − t(y) = O(y^(1/6 + ε)).

*Kanıt.* f(t) = t³ + (2/3)·t² olsun, t(y), f(t) = y'nin köküdür. p ≥ 5 için Teorem 1'in formülü f(p) < n(p) < f(p) + p verir. Demek ki n(p) ≤ y ise p < t(y)'dir. Tersine t(y) − p ≥ 1/(3p) ise f(t(y)) − f(p) ≥ 3p²·(t(y) − p) ≥ p, yani n(p) < y'dir. Arada kalan asallar boyu 1'den küçük bir aralıktadır: en çok bir tane. Bu yüzden Θ<sub>ok</sub>(y) ile θ(t(y)) (t(y)'ye kadar asalların ln p toplamı) arasındaki fark O(ln y)'dir. Riemann hipotezi, her ε > 0 için θ(x) − x = O(x^(1/2 + ε)) olmasına denktir (**KLASİK**. Von Koch 1901). t(y) her değeri alır ve y^(1/3) boyundadır, x = t(y) konunca iki yönde de y^(1/6 + ε) çıkar. Açıkça: t(y) ≍ y^(1/3) olduğundan t(y)^(1/2 + ε) = O(y^(1/6 + ε/3)), tersine y^(1/6 + ε) = O(t(y)^(1/2 + 3ε)). Yani üssün ½'den 1/6'ya düşmesi, okların satırı y'nin, asalın kendisinin yaklaşık küpü olmasındandır. ∎

Üçe katlamada, Teorem 8'in verdiği oklarla aynı cümle √y ve y^(1/4 + ε) ile yazılır (Ek B). Dört ve daha çok kata katlamada ok 3p − 2'de olduğundan üs ½ olarak kalır.

Durum: denklik **KANIT**. Bu, Riemann hipotezinin kanıtı değildir. Onun ok dilindeki tam karşılığıdır. Riemann hipotezi doğruysa sağ yanlar da doğrudur. Denklik buna bağlı değildir. Ölçüm (**SAYIM**):

| y | düşen ok | Θ<sub>ok</sub>(y) − t(y) | y^(1/6)'ya oranı |
|---|---|---|---|
| ≈ 10⁹ | 168 | −40,8 | −1,29 |
| ≈ 10¹² | 1 229 | −77,0 | −0,77 |
| ≈ 10¹⁸ | 78 498 | −1 498,8 | −1,50 |
| ≈ 10²¹ | 664 579 | −4 811,7 | −1,52 |
| ≈ 10²⁴ | 5 761 455 | −12 259,0 | −1,23 |

**İki bakış.** Bu tez her sayıya tek tek bakar: kopya mı, değil mi. Riemann bütün asallara birden bakar: sayımları düzgün eğriden ne kadar sapıyor. İkisi aynı asalları anlatır, ayrı soruları cevaplar. Düzensizlik tek tek sayılarda görünmez. Şeritlerin üst üste binmesinden çıkar. Yalnız 2'nin şeridi varken kalanların sapması yarım sayıyı geçmez. Şeritler üst üste bindikçe büyür.

![Şekil 5. 10⁶'ya kadar, üst üste konan şerit sayısına göre kalanın düz çizgiden en büyük sapması.](../figures/yokluk_sapma.png)

168 şerit (2'den 997'ye) çıkınca kalan tam 78 498 sayıdır: 10⁶'ya kadarki asallar. Doğru eğriyle (li) farkları −129,5, yani −0,13·√N'dir (**SAYIM**).

## 11. Öteki kanıtlı sonuçlar

Bu bölüm çalışmanın öteki kanıtlı sonuçlarını konu konu özetler. Her birinin tam cümlesi ve kanıtının yeri Ek C'dedir.

**Pencere yasaları.** core{x, y} = c(y + 1)·…·c(x), ardışık orta hanelerin çarpımıdır. Elde yasası: tek p'de pencerenin üssü, yarım boydaki katlamaların eldelerinin iki katıdır ve pencerenin başına bağlı değildir. Geniş kaydırma yasası: pencere 2·a·p^J kadar kaydırılınca üs, a'nın hanelerinden okunan belli bir miktar artar. A'nın bütün haneleri r'den küçükse hiç değişmez. Şekil tablosu: bir asalın pencerede tam (üs = pencere boyu) olduğu aralıklar kesin uçlarıyla bellidir. Satır çarpımının üssü kapalı bir toplamla yazılır.

**2^p − 1 evreninde eldesiz son satır, N(p).** N(p), 2^p − 1 tabanında eldesiz yazılan son Pascal satırıdır. Satırı eldesiz okumak için tabanı orta katsayıdan büyük seçme fikri Islam ve arkadaşlarının çalışmasında vardır (Islam ve ark. 2022). Onlar satırı sabit tutup tabanı büyütür. Burada taban 2^p − 1'de sabittir ve sorulan, eldesiz kalan en büyük satırdır. Satırdaki orta katsayılar OEIS A001405 dizisidir. Keyfi tabanlarda binom özdeşlikleri üzerine ilgili bir çalışma Jiu ve Vignat'nındır (2016). Her p ≥ 7 için N(p) ≥ p + 2 (Teorem A). N(p) − p'nin kaç olduğu bir eşik dizisiyle tam belirlenir (Teorem B1). Eşiklerin sınırları, hata bandı ve ardışık eşiklerin oranının 4'e gitmesi kanıtlıdır (Teorem B2-B4, C). Eşik formülü p_k = 2·⌈4^k/π − 1/4⌉ − k − 1, 2 ≤ k ≤ 60 000 için kanıtlıdır (bilgisayar destekli). Bütün k için **AÇIK**.

**FactorX çekirdeği.** n < p² için eldelerin kapalı formu, p ≥ 5 için E(n, p) = p ⇔ n = 3p. Asal takibi (Teorem 5). Bir asalın üssünün tükendiği satır. Pencerede fark = üs. Ve taban korelasyonu: eşiği p − 1 olan evrende `aa` satırının eldesi iki haneyle yazılır (`33` → `11`).

**Evren dili.** Her sayı bir evrenin çiftidir. Kopya eski bir çiftin katıdır. Asal hiçbir eski evrende hiçliğe düşmez. Bu teoremlerin çoğu bilinen sonuçların (Fermat, Wilson, Lucas, Kummer. Brezilya sayıları) bu dille yazımıdır. Pascal satırının bozulma yeri benim kanıtımdır: d asalsa satır d'ye göre bütün boyunca +1, −1 diye gider, d kopyaysa kalıp tam en küçük asal çarpanın sütununda bozulur.

**Satır zinciri.** Elde sayısından satıra, satırdan faktöriyele (yarılama), oradan asalların puan toplamına (ψ) giden zincir kanıtlıdır. Son halka, ψ(x)'i doğrudan satırlardan kadran işaretleriyle veren formüldür. Aynı satırdan logaritmik integral de okunur (**KLASİK** formüller, okuma benim): L = ln x olmak üzere li(x) = γ + ln L + lim Σ C(n, k)·(L/n)^k / k ve R(x) = 1 + Σ L^k / (k·k!·ζ(k + 1)) (Gram 1884).

**Karekök ve ters-p.** Bir p'nin rakamları tersten yazılıp bir karekökün virgülünden hemen sonrasına konur, o karekökü veren pencere ve kare satırı (1 2 1) kanıtlıdır. Pencerede asal bulunduğu sayımdır (52 Mersenne üssünün 52'si).

## 12. Sayımlar

Kanıtların yanında yapılan sayımlar. Hiçbiri kanıt yerine geçmez. Hepsinde aykırı değer yoktur.

| ne | aralık |
|---|---|
| Teorem 1: okun yeri ve teklik | bütün asallar 5 ≤ p < 10¹⁰ (455 052 509 asal), 2 ≤ b ≤ 100'de öncesi ve sonrası. Çift tabanlarda teklik b < 2000 |
| Teorem 2: ritim ve vuruşun biçimi | 3 ≤ b ≤ 151 tek tabanlar, 66 718 575 satır |
| Teorem 3: asallık | 2 ≤ b < 10⁶. Kanıtın gerektirdiği on bir taban (Ek E) |
| Teorem 6: kadranlar | p = 1009'daki 169 kadran, 1 018 081'e kadar 79 661 asal |
| Teorem 25: sayaç | ilk(b) = b ⇔ b asal: ikiye katlamada b ≤ 20 000 (tek istisna 4), 3, 4, 5, 7 kata b ≤ 3000. Tek satır formül 4 ≤ x ≤ 5000 |
| kopyaları çıkarmak | 10⁶'ya kadar 168 şerit. Kalan 78 498 |
| Teorem 11: pencereler | 1000'e kadar 25 asal kuvveti ve 367 kopya, 136'sında çözümler doğrudan sayıldı |
| Teorem 12: 2'nin kuvvetleri | a = 1 … 9, kanıtın her adımı |
| Teorem 13: asal kareleri | 5 ≤ p ≤ 1600 (249 asal): formül, ilk çözüm ve çözüm sayısı, p ≤ 157 için pencerenin tamamı. Lemma 13.1'in her adımı tek b = 5 … 29 |
| Teorem 14: 3'ün kuvvetleri | a = 1 … 6, kanıtın her adımı |
| Teorem 15: pencerenin sonu | 2^a için a ≤ 10, 3^a için a ≤ 7: kanıtın her adımı. Zincirin verdiği son doğrudan sayımla aynı |
| Teorem 16-17: genel kuvvet | 33 tek taban (3 … 127), 6 000 000'a kadar doğrudan sayım, 3 ≤ b ≤ 30 001, a ≤ 9 kesin hesap (135 000 çift) |
| Teorem 18: varlık | aynı 135 000 çift: tek kuvvette çözümsüz taban yok, 911⁴ bağımsız kapalı toplamla |
| Teorem 19: iki hane | 11 taban, 4400 örnek. İki hane yasası 5 ≤ b ≤ 30 001, a ≤ 9 |
| Teorem 20: küpler | 42 sınıf, 48 sertifika, 10 000 tabanda kesin hesapla aynı. Dördüncü kuvvet: 188 sınıf, 207 sertifika |
| Teorem 21: baş terimler | 1206 (b, a) çifti, kanıtın her adımı, 5 ≤ b ≤ 6001, a ≤ 9'da en büyük oran 1,065 |
| Teorem 22: 3'ün katı tabanlar | 9 ≤ b ≤ 6001, a ≤ 9: 8991 çiftin hepsi. Kanıtın her adımı 10 taban, a ≤ 5 |
| Teorem 24: eşik yasası | kanıtın her adımı, 35 durumda iki sınır (b = 31 … 1009), 79 durumda üs |
| Teorem 23: sınıflar | eşiğin altındaki bütün tabanlar tek tek. Sayımla bulunan sınıf tablolarıyla aynı |
| Teorem 8: üçe katlamak | 5 ≤ p < 76 005 (7484 asal), n ≤ 2p², p < 3000 için n ≤ p³. Kanıtın her adımı 5 ≤ p ≤ 199 |
| Teorem 9: dört ve daha çok kat | m = 11, 13, 17'de p < 10⁶ (78 498 asal). Kanıtın her adımı m = 4 … 20, 3 ≤ p ≤ 101 |
| Teorem 7: ortak artış | p = 1009'da m = 2 … 17: 0,4995, 0,9990, …, 7,9921 |
| Teorem 10: ok dili | y ≈ 10⁹ … 10²⁴, on bir nokta |
| lemmanın kapalı biçimleri (2^a ve 3^a) | a ≤ 400. Kanıtı yazılmadı |

## 13. Sonuç

Asallar tek tek ve doğrudan bulunur. Her asalın bir oku vardır. Oka giden yol her tek asalda aynı ritimdir. Okta asal durur, kopya geçer. Kopyanın çözümleri asal kuvveti çarpanlarının pencerelerinden okunur. Bir sonraki asal, sayma kendine denk gelince kendisi oluşur. Katlama sayısı değişince ne olduğu da bellidir: ortalama elde yarım yarım artar ve ok yalnız ikiye ve üçe katlamada derine düşer. Bunların hepsi kanıtlıdır.

Girişte söylediğim iki şey teoremlerde karşılığını bulur. Asallar farklı görünür, aynı davranır: aynı ritmi vururlar ve okta hepsi aynı yerde durur. Garip olan asallar değil, kopyalardır: okta dağınık olan onlardır ve asal sayımındaki düzensizlik kopya şeritlerinin üst üste binmesinden çıkar.

Bu tez yalnız asalların karakteristiğini anlatır: her asal kendi okunda durur, kendi satırında tam 1 ile doğar ve hepsi aynı davranışı gösterir. Bununla yalnız bir sonraki asalın değeri değil, verilen bir sayının asal olup olmadığı da doğrudan bulunur (Teorem 3, 5, 6). Yeni sayı teorim, yani sayıyı asalı bir artmış olarak yazmak, bu tezin konusu değildir. Ayrı bir çalışmadır.

Açık kalanlar:

1. Katsayıların bir önceki kuvvetten gelişinin her kuvvet için kanıtı (b ≡ ±1 mod 6). Sekizinci ve daha yüksek çift kuvvetlerde çözümsüz sınıfların tam listesi (altıncı kuvvet tamam: 30 sınıf, Teorem 23). Sınıf modüllerinin büyüme kuralı.
2. 2^p − 1 evrenindeki eşik formülünün bütün k için kanıtı.
3. Çift kopya tabanlarda (4, 6, 8, …) okun tekliğinin elle kanıtı.
4. Elde yarımından sapma yarımına bu dilde bir yol olup olmadığı.

Kanıtları bağımsız biri okumadı. Bow Draw dizisini (12, 33, 144, 378, 1419, …) ve E(n, p) = n eşitliğini OEIS'te ve okuduğum makalelerde aradım, bulamadım. Öteki sonuçlar için ayrı bir literatür taraması yapmadım. Bilinen sonuçlar olabilir. Daha önceki kaynaklar gösterilirse memnun olurum ve sonraki sürümde eklerim.

## Teşekkür

Yapay zekâya teşekkür ediyorum, çünkü plan programımı, uyku düzenimi ve dikkatimin dağılmamasını hizada tutabildi.

<div style="break-before: page"></div>

## Kaynaklar

1. C. de Morais Smith, "Kunnen we met quantumtheorie ons bewustzijn verklaren?" (Can we explain consciousness with quantum theory?), konuşma, Betweter Festival, Utrecht (2021), <https://www.betweterfestival.nl/video/2021/can-we-explain-consciousness-quantum-theory>.
2. S. N. Kempkes, M. R. Slot, S. E. Freeney, S. J. M. Zevenhuizen, D. Vanmaekelbergh, I. Swart, C. Morais Smith, "Design and characterization of electrons in a fractal geometry", Nature Physics 15 (2019), 127-131.
3. X.-Y. Xu, X.-W. Wang, D.-Y. Chen, C. Morais Smith, X.-M. Jin, "Quantum transport in fractal networks", Nature Photonics 15 (2021), 703-710.
4. R. Dijkgraaf, "The Art of Physics", konuşma, Feynman 100, Caltech, Pasadena (11 Mayıs 2018).
5. A. Flexner, R. Dijkgraaf, *The Usefulness of Useless Knowledge*, Princeton University Press (2017).
6. C. P. Willans, "On formulae for the nth prime number", The Mathematical Gazette 48 (1964), 413-415.
7. A.-M. Legendre, Essai sur la théorie des nombres, 2. baskı (1808).
8. E. Kummer, "Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen", J. reine angew. Math. 44 (1852), 93-146.
9. J. Augustus, "Bow Draw", sürüm 1.0 (2026), doi:10.5281/zenodo.24451375.
10. B. Riemann, "Über die Anzahl der Primzahlen unter einer gegebenen Grösse", Monatsberichte der Berliner Akademie (1859).
11. L. Alpöge, Riemann hipotezinin Lean kanıtı (Kasım 2026). Lean FRO ve Mathlib Initiative onayı. Duyuru 20 Kasım 2026, bkz. Scientific American, "Anthropic mathematician claims to prove Riemann hypothesis" (Kasım 2026), <https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/>. İnsan okunur kanıt metni bu tez yazılırken yayımlanmamıştı.
12. J. P. Gram, "Undersøgelser angaaende Mængden af Primtal under en given Grænse", K. Danske Vidensk. Selsk. Skr. (1884).
13. H. Robbins, "A remark on Stirling's formula", Amer. Math. Monthly 62 (1955), 26-29.
14. B. Schott, "Les nombres brésiliens", Quadrature 76 (2010).
15. H. von Koch, "Sur la distribution des nombres premiers", Acta Math. 24 (1901), 159-182.
16. Eratosthenes'in eleği: Nicomachus, *Introductio Arithmetica* I.13 (MS 100 dolayı) aktarır.
17. B. Pascal, *Traité du triangle arithmétique* (1665).
18. É. Lucas, "Théorie des fonctions numériques simplement périodiques", Amer. J. Math. 1 (1878), 184-240, 289-321.
19. D. H. Lehmer, "An extended theory of Lucas' functions", Ann. of Math. 31 (1930), 419-448.
20. E. Waring, *Meditationes Algebraicae* (1770). J.-L. Lagrange, "Démonstration d'un théorème nouveau concernant les nombres premiers", Nouv. Mém. Acad. Berlin (1771): Wilson teoremi.
21. J. Bertrand, J. École Polytechnique 18 (1845), 123-140. P. L. Chebyshev, "Mémoire sur les nombres premiers", J. Math. Pures Appl. 17 (1852), 366-390: Bertrand varsayımı.
22. M. S. Islam, M. R. Islam, M. S. Hossan, M. H. Kibria, "Generating binomial coefficients in a row of Pascal's triangle from extensions of powers of eleven", Heliyon 8 (2022), no. 11, e11651, doi:10.1016/j.heliyon.2022.e11651.
23. L. Jiu, C. Vignat, "On binomial identities in arbitrary bases", J. Integer Sequences 19 (2016), Article 16.5.5.
24. OEIS A001405, orta katsayılar C(n, ⌊n/2⌋), <https://oeis.org/A001405>.
25. J. M. Gandhi, "Formulae for the nth prime", Proc. Washington State Univ. Conference on Number Theory (1971), 96-106.

<div style="break-before: page"></div>

## Ek A. Ritim teoreminin kanıtı

b ≥ 3 tek ve r = (b − 1)/2 olsun. κ(h), h'nin kendi üstüne katlanmasında (h + h) b tabanında çıkan elde sayısıdır. G(m) = (κ(1) − 1) + … + (κ(m) − 1) ve G(0) = 0. Bow Draw makalesinin Lemma 2'sine göre d(2m) = 2·G(m) ve d(2m + 1) = G(m) + G(m + 1).

**Hane kuralı** (makale, Bölüm 5.4). Bir d hanesi, gelen eldeyle birlikte, d < r ise eldeyi söndürür (elde vermez), d = r ise geçirir (yalnız elde gelmişse verir), d > r ise üretir (her zaman verir).

**Adım A1.** 0 ≤ h ≤ (b³ − 1)/2 ve h = d₂·b² + d₁·b + d₀ olsun. O zaman

```
κ(h) = [d₀ > r] + [d₁ > r] + [d₁ = r ve d₀ > r]
```

([koşul], koşul doğruysa 1, değilse 0.) *Kanıt.* Alt hane, d₀ > r ise elde verir. Ona elde gelmez. İkinci hane d₁ > r ise her zaman, d₁ = r ise yalnız alttan elde gelmişse verir. Üçüncü hane: h ≤ (b³ − 1)/2 = r·b² + r·b + r olduğundan d₂ ≤ r'dir. d₂ < r ise söndürür. d₂ = r ise yalnız ikinci haneden elde gelmişse verir. Ama o zaman h'nin sınırı ya d₁ < r ya da (d₁ = r ve d₀ ≤ r) der, iki durumda da ikinci haneden elde çıkmaz. Daha üst haneler 0'dır. ∎

Demek ki bu aralıkta κ(h) yalnız alt iki haneye bağlıdır: κ(h + b²) = κ(h).

**Adım A2.** Bu aralıkta, b² ardışık h üzerinden κ(h) − 1 toplamı −(r + 1)'dir. *Kanıt.* b² ardışık h, alt iki hanenin her değerini birer kez alır. [d₀ > r] bunların r·b'sinde, [d₁ > r] r·b'sinde, [d₁ = r ve d₀ > r] r'sinde sağlanır. Toplam 2rb + r − b² = (b − 1)·b + r − b² = −(r + 1). ∎

**Teorem 2'nin kanıtı.** 0 ≤ m ≤ (b³ − 1)/2 − b² için G(m + b²) − G(m), m + 1'den m + b²'ye b² ardışık h üzerinden κ(h) − 1 toplamıdır. Adım A2'ye göre −(r + 1)'dir. n = 2m ise d(n + 2b²) = 2·G(m + b²) = 2·G(m) − 2(r + 1) = d(n) − (b + 1). n = 2m + 1 ise d(n + 2b²) = G(m + b²) + G(m + 1 + b²) = G(m) + G(m + 1) − 2(r + 1) = d(n) − (b + 1). Burada gereken m + 1 + b² ≤ (b³ − 1)/2 koşulu, n + 2b² tek ve b³ − 1 çift olduğundan n + 2b² ≤ b³ − 2'den çıkar. ∎

**Bir vuruşun biçimi.** 0 ≤ x < b² ve x = d₁·b + d₀ için

```
d₁ < r :   G(x) = −(r + 1)·d₁ − min(d₀, r)                     (iniş)
d₁ = r :   G(x) = −r(r + 1) − min(d₀, r) + max(0, d₀ − r)       (dönüş)
d₁ > r :   G(x) = r·d₁ − 2r(r + 1) + max(0, d₀ − r)             (çıkış)
```

En dip x = r·b + r'dedir: G = −r² − 2r. Vuruşun sonunda G(b² − 1) = −r'dir.

*Kanıt.* Adım A1'e göre κ(x) − 1: d₁ < r iken d₀ ≤ r için −1, d₀ > r için 0, d₁ = r iken d₀ ≤ r için −1, d₀ > r için +1, d₁ > r iken d₀ ≤ r için 0, d₀ > r için +1. Bunlar x = 1'den başlayarak toplanır. ∎ (Makalenin Adım 0'ı.)

**Sonuçlar.**

1. *Vuruş sayısı.* d₂ = 0, …, r − 1 için r tam vuruş ve d₂ = r'de bir yarım vuruş (iniş) vardır: toplam 2r + 1 = b yarım vuruş, her biri b² satır.
2. *Uçlar.* j = 0, …, r için d(2j·b²) = −(b + 1)·j.
3. *En dip.* G((b³ − 1)/2) = −r(r + 1) − r² − 2r = −2r² − 3r, yani d(b³ − 1) = −(b − 1)(b + 2) (makalenin Teorem 3'ü).
4. *Aynı biçim.* T, T(0) = 0'dan başlayan, eğimi sırayla −½ ve +½ olan, dönemi 2 olan üçgen dalga olsun. 0 ≤ n ≤ b³ − 1 ve j = ⌊n/(2b²)⌋ için

```
| d(n) + (b + 1)·j − b²·T(n/b²) |  ≤  3r + 1  <  3b/2
```

*Kanıt (4).* Teorem 2 ile j = 0'a inilir. n = 2x için biçim formüllerinden 2·G(x) − b²·T(2x/b²) hesaplanır: d₁ < r iken −d₁ − d₀ ya da −d₁ + d₀ − 2r, d₁ = r iken −r − d₀ ya da −3r + 1 + d₀, d₁ > r iken −d₁ + 1 − d₀ ya da −d₁ + 1 + d₀ − 2r (her çiftte ilki d₀ ≤ r, ikincisi d₀ > r içindir). Hepsi −(3r − 1) ile 0 arasındadır. Tek n için d(2x + 1) = 2·G(x) + κ(x + 1) − 1 olduğundan fark en çok 1 değişir. Üçgen bir satırda b² biriminde ½ değişir. ∎

Sonuç 4'e göre d(n)/b², n/b² ekseninde, her tek tabanda aynı üçgen dalganın en çok 3/(2b) yakınındadır (vuruş başına (b + 1)/b² kayma ayrıca). İki ayrı tek asalın eğrileri bu yüzden vuruş ölçeğinde üst üste gelir.

Denetim: `tests/00_tez_dogrulama/tez_dogrula.py` bölüm 5, 3 ≤ b ≤ 151 tek tabanlarda Adım A1, Teorem 2, vuruşun biçimi ve Sonuç 4 her h ve her n için tek tek sayıldı, aykırı değer yok.

## Ek B. Üçe ve daha çoğa katlamanın kanıtları

m ≥ 2 kat sayısı ve p asal olsun. v(k), c_m(k)'da p'nin üssüdür: m kat p tabanında birleşirken çıkan elde sayısı. E(n) = v(1) + … + v(n) ve d(n) = E(n) − n.

### B.1 Seviye ayrışımı

**Lemma 1.** Her k ≥ 1 için v(k) = g₁(k) + g₂(k) + …. Burada s = k mod m·p^i olmak üzere

```
g_i(k) = ⌊s / p^i⌋ − max(0, s + m − m·p^i)
```

ve her g_i(k) ≥ 0'dır.

*Kanıt.* Legendre'ye göre x!'de p'nin üssü ⌊x/p⌋ + ⌊x/p²⌋ + …'dır. i. terimi almak yeter. Katlar için ⌊⌊(k + t)/m⌋/p^i⌋ = ⌊(k + t)/(m·p^i)⌋. Q = m·p^i ve k = q·Q + s yazılırsa ⌊(k + t)/Q⌋, s + t < Q iken q, değilse q + 1'dir, t = 0, …, m − 1 arasında s + t ≥ Q olanların sayısı max(0, s + m − Q)'dur. Öte yandan ⌊k/p^i⌋ = q·m + ⌊s/p^i⌋. Fark g_i(k)'dır. Eksi olmadığı: s ≤ Q − m ise ikinci terim 0'dır. s = Q − 1 − j (0 ≤ j ≤ m − 2) ise ⌊s/p^i⌋ = m − 1 − ⌊j/p^i⌋ ve ikinci terim m − 1 − j'dir, g_i = j − ⌊j/p^i⌋ ≥ 0. ∎

g_i(k), katlar birleştirilirken i. haneye geçen eldedir. Lemma 1 bilinen bir sonucun (Legendre, Kummer) bu yazımıdır.

**Lemma 2.** (i) g_i(k) = 0 olması için gerek ve yeter koşul s ≤ p^i − 1 ya da s = m·p^i − 1 olmasıdır. (ii) m·p^i ardışık satırda g_i toplamı (p^i − 1)·m(m − 1)/2'dir.

*Kanıt.* (i) s ≤ Q − m iken g_i = ⌊s/p^i⌋, yalnız s < p^i için 0'dır. s = Q − 1 − j iken g_i = j − ⌊j/p^i⌋, yalnız j = 0 için 0'dır. (ii) ⌊s/p^i⌋ toplamı p^i·(0 + 1 + … + (m − 1)), ikinci terimin toplamı 1 + 2 + … + (m − 1)'dir. ∎

Yani her seviyede elde vermeyen satırlar, dönemin sınırındaki p^i + 1 ardışık satırdır.

### B.2 Ortak artış

> **Teorem 7.** m·p^i ardışık satırda i. seviyeye geçen eldenin ortalaması (m − 1)/2 · (1 − p^(−i))'dir. Kat sayısı bir artınca bu ortalama ½ · (1 − p^(−i)) artar.

*Kanıt.* Lemma 2 (ii)'deki toplam m·p^i'ye bölünür. ∎

m = 2'de değer ½ · (1 − p^(−i))'dir (asallık teoreminin kanıtındaki elde payı). Ölçüm: p = 1009'da ilk seviyede m = 2, 3, …, 17 için 0,4995, 0,9990, …, 7,9921. Hepsi (m − 1)/2 · (1 − 1/1009).

### B.3 Üçe katlamak

> **Teorem 8.** m = 3 ve p ≥ 5 asal olsun.
>
> p ≡ 2 (mod 3) ise: 1 ≤ n ≤ p² + p − 3 için d(n) < 0, p² + p − 2 ≤ n ≤ p² + 2p − 1 için d(n) = 0 (p + 2 satır), n ≥ p² + 2p için d(n) > 0.
>
> p ≡ 1 (mod 3) ise: 1 ≤ n ≤ p² + (3p − 5)/2 için d(n) < 0, n ≥ p² + (3p − 3)/2 için d(n) > 0. d hiç 0 olmaz. Geçişte −1'den +1'e atlar.

*Kanıt.* m = 3 ve p ≥ 5 için s = k mod 3p olmak üzere Lemma 1'den g₁ = ⌊s/p⌋ (s ≤ 3p − 3), g₁ = 1 (s = 3p − 2), g₁ = 0 (s = 3p − 1).

**Adım 1 (iki seviye).** k ≤ 3p² − 3 için v(k) = g₁(k) + ⌊k/p²⌋. Çünkü bu aralıkta k mod 3p² = k ve k + 3 ≤ 3p² olduğundan g₂(k) = ⌊k/p²⌋, i ≥ 3 için ⌊k/p^i⌋ = 0.

**Adım 2 (p²'den önce).** k < p² için v = g₁. Bir dönemde (s = 0, …, 3p − 1) g₁ − 1 sırayla p satır −1, p satır 0, p − 2 satır +1, bir satır 0, bir satır −1'dir. Dönemin toplamı −3'tür. P(s), dönemin başından s'ye kadar toplam olsun: P(s) = −(s + 1) (s ≤ p − 1), −p (p ≤ s ≤ 2p − 1), s − 3p + 1 (2p ≤ s ≤ 3p − 3), −2 (s = 3p − 2), −3 (s = 3p − 1). k = 0 terimi −1 olduğundan n = 3p·j + s için

```
d(n) = 1 − 3j + P(s).
```

P(s) ≤ −1'dir ve s ≥ 1 için P(s) ≤ −2'dir. Demek ki 1 ≤ n < p² için d(n) < 0. Uçta: p ≡ 2 (mod 3) ise p² − 1 = 3p·(p − 2)/3 + (2p − 1) ve d(p² − 1) = 3 − 2p, p ≡ 1 (mod 3) ise p² − 1 = 3p·(p − 1)/3 + (p − 1) ve d(p² − 1) = 2 − 2p.

**Adım 3 (p² ile 3p² − 3 arası).** Adım 1'e göre burada v − 1 = g₁ + ⌊k/p²⌋ − 1 ≥ g₁ ≥ 0: d azalmaz. p² ≤ k < 2p² iken v − 1 = g₁'dir, 2p² ≤ k ≤ 3p² − 3 iken v − 1 ≥ 1'dir.

**Adım 4 (okun yeri).** k = p² + i yazılır.

p ≡ 2 (mod 3): s = (2p + i) mod 3p. i = 0, …, p − 3 için g₁ = 2: d her satırda 2 artar, d(p² + p − 3) = 3 − 2p + 2(p − 2) = −1. i = p − 2'de g₁ = 1: d(p² + p − 2) = 0. i = p − 1'de g₁ = 0 ve i = p, …, 2p − 1'de (s = 0, …, p − 1) g₁ = 0: d, n = p² + 2p − 1'e kadar 0'da kalır. i = 2p'de g₁ = 1: d(p² + 2p) = 1.

p ≡ 1 (mod 3): s = (p + i) mod 3p. i = 0, …, p − 1 için g₁ = 1: d(p² + p − 1) = 2 − 2p + p = 2 − p. i = p, …, 2p − 3 için g₁ = 2: d(p² + p − 1 + j) = 2 − p + 2j (1 ≤ j ≤ p − 2). p tek olduğundan 2 − p tektir, d sıfıra uğramaz, j = (p − 3)/2'de −1, j = (p − 1)/2'de +1 olur. Bu n = p² + (3p − 3)/2'dir.

**Adım 5 (sonrası).** Adım 3'e göre d ilk artı değerinden n = 3p² − 3'e kadar artıdır ve d(3p² − 3) ≥ 1 + (p² − 2) = p² − 1. Sonraki iki satırda v ≥ 0 olduğundan d en çok 2 düşer. Artı kalır. n ≥ 3p² için: J = ⌊n/(3p²)⌋ ≥ 1 olsun. Lemma 1'e göre v ≥ g₁ + g₂. İlk seviye: Adım 2'deki hesap her n için geçerlidir, Σ (g₁ − 1) = 1 − 3j + P(s) ≥ 1 − 3j − p, j ≤ n/(3p) < p(J + 1) olduğundan bu toplam 1 − 4p − 3pJ'den büyüktür. İkinci seviye: Lemma 2'ye göre her tam dönem 3p² − 3 verir, Σ g₂ ≥ J·(3p² − 3). Toplanınca

```
d(n) > J·(3p² − 3p − 3) + 1 − 4p ≥ 3p² − 7p − 2 > 0.
```

∎

İlk oklar: p = 5: sıfırlar 28 … 34, ilk artı 35. p = 7: sıfır yok, ilk artı 58. p = 11: 130 … 142, ilk artı 143. p = 13: sıfır yok, ilk artı 187.

**Sonuç (üçe katlamada Riemann'ın ok dili).** n₃(p), d'nin eksiden çıktığı ilk satır olsun: p² + p − 2 ya da p² + (3p − 3)/2. n₃(p) = p² + O(p)'dir ve p ile kesin artar. Θ₃(y), n₃(p) ≤ y olan asalların ln p toplamı ise Θ₃(y) = θ(√y) + O(ln y)'dir ve

```
Riemann hipotezi  ⇔  her ε > 0 için Θ₃(y) − √y = O(y^(1/4 + ε)).
```

Bu bir denkliktir. Riemann hipotezinin kanıtı değildir. Riemann hipotezi doğruysa sağ yan da doğrudur. Denkliğin kendisi buna bağlı değildir. İkiye katlamada aynı cümle y^(1/6) ile yazılır.

### B.4 Dört ve daha çok kata katlamak

> **Teorem 9.** m ≥ 4 ve p ≥ 3 asal olsun. 1 ≤ n ≤ 3p − 3 için d(n) < 0, d(3p − 2) = 0, n ≥ 3p − 1 için d(n) > 0. Tek istisna (m, p) = (4, 5)'tir: orada ayrıca d(24) = 0 olur, başka sıfır yoktur.

*Kanıt.*

**Adım 1 (okun yeri).** k < p² için v = g₁'dir (üst seviyeler 0). k ≤ m·p − m için g₁(k) = ⌊k/p⌋'dir ve m ≥ 4, p ≥ 3 iken 3p − 1 ≤ m·p − m ve 3p − 1 < p². Bu yüzden n ≤ 3p − 1 için d(n), ⌊k/p⌋ − 1'lerin toplamıdır: n < p iken −n, p ≤ n ≤ 2p − 1 iken −(p − 1), 2p ≤ n ≤ 3p − 1 iken n − 3p + 2. Yani oktan önce eksi, n = 3p − 2'de 0, n = 3p − 1'de 1.

**Adım 2 (alt sınır).** D₁(n), g₁(k) − 1'lerin k = 1'den n'ye toplamı olsun. Öteki seviyeler eksi olmadığından d(n) ≥ D₁(n). Lemma 2'ye göre g₁ − 1 yalnız m·p'nin her katının çevresindeki p + 1 ardışık satırda (k ≡ −1, 0, 1, …, p − 1) −1'dir, başka her yerde 0 ya da artıdır. Bir dönemin (m·p satır) toplamı

```
K = (p − 1)·m(m − 1)/2 − m·p ≥ 0.
```

**Adım 3 (çukurlar).** 3p − 1 ≤ n ≤ m·p − 2 arasında D₁ azalmaz: D₁(n) ≥ 1. D₁(m·p − 2) = K + 2'dir. İlk çukur p + 1 satır sürer ve D₁(m·p + p − 1) = K − p + 1'de biter. Sonraki her çukurun dibi bir öncekinden K yukarıdadır. Demek ki n ≥ 3p − 1 için D₁(n) ≥ min(1, K − p + 1).

**Adım 4.** K − p + 1 = (p − 1)·m(m − 1)/2 − (m + 1)·p + 1. m = 4'te p − 5, m = 5'te 4p − 9'dur ve m ile artar. m ≥ 5 (p ≥ 3) ya da m = 4 ve p ≥ 7 ise K − p + 1 ≥ 1, dolayısıyla d(n) ≥ 1.

**Adım 5 (m = 4, p = 5).** K = 4. D₁, n = 14 … 23'te en az 1'dir. İlk çukurun dibi n = 24'te 0'dır ve k ≤ 24 < p² için v = g₁ olduğundan d(24) = 0. k = 25'te ikinci seviye başlar (g₂(25) = 1), n ≥ 25 için d(n) ≥ D₁(n) + 1 ≥ 1.

**Adım 6 (m = 4, p = 3).** K = 0 ve n ≥ 8 için D₁(n) ≥ −2, 8 ≤ n ≤ 11 arasında D₁(n) ≥ 1. k = 9, 10, 11, 12'de g₂ = 1 olduğundan n ≥ 12 için d(n) ≥ −2 + 4 = 2. ∎

Yani dört ve daha çok kata katlamada ok kat sayısından bağımsızdır: 11, 13 ve 17 kat aynı yeri verir. Ok p'nin üç katında olduğundan, bu evrenlerde Riemann'ın ok dilindeki üs ½ olarak kalır.

## Ek C. Kanıtlanan sonuçların dökümü

Çalışmanın kanıtlı sonuçları, konu konu. Her maddede önce ad ve kimlik, sonra durum ve cümle gelir. Kanıtı Bow Draw makalesinde olanlarda bölüm numarası verilir. Sayımları ve programları tests/ klasöründedir. "KLASİK, kendi dilimle" bilinen bir teoremin bu dille, kanıtıyla yazımıdır. Kimlikler çalışma kataloğundaki numaralardır. Teorem 2 ve Teorem 7-9 bu tezde kanıtlandığı için burada yinelenmez.

### C.1 Ok (Bow Draw)

**Bow Draw teoremi: okun varlığı ve yeri, tek tabanlar ve taban 2** (K-003 + K-005). *KANIT.* b ≥ 3 tek ya da b = 2 ise E_b(n(b)) = n(b). κ_b(k) = elde_b(⌊k/2⌋, ⌈k/2⌉), E_b(n) = κ_b(1) + … + κ_b(n). n(2) = 12, b ≡ 1 (mod 6): n(b) = b³ + (2b² + 2b − 7)/3, b ≡ 3 (mod 6): n(b) = b³ + (2b² + 2b − 6)/3, b ≡ 5 (mod 6): n(b) = b³ + (4b² + 5b − 11)/6. p asalsa E_p(n) = v_p(c(1)·c(2)·…·c(n)), c(k) = C(k, ⌊k/2⌋). *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4.

**Bow Draw teoremi: okun varlığı, çift tabanlar** (K-003 + K-005). *KANIT, bilgisayar destekli.* Her çift b ≥ 4 için E_b(b³ + b² + b − 2) = b³ + b² + b − 2. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 4.4, 5.3.

**Teklik ve işaret düzeni** (K-004). *KANIT.* b tek ya da b = 2 ve D_b(n) = E_b(n) − n olsun. n ≥ 1 için E_b(n) = n ⇔ n = n(b). 1 ≤ n < n(b) için D_b(n) < 0, n > n(b) için D_b(n) > 0. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4, 5.5.

**Asal için tek satır ve değerler** (K-006). *KANIT.* p ≥ 5 asal, ε = p mod 3: n(p) = p³ + (4p² + (3 + ε)·p + 3ε − 17)/6, n(2) = 12, n(3) = 33. Her p asalı ve n ≥ 1 için v_p(c(1)·…·c(n)) = n ⇔ n = n(p). *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.1, 3.3, 5.4.

**Büyüklük ve sıra** (K-007). *KANIT.* Her b ≥ 2 için b³ < n(b) < (b + 1)³. Dolayısıyla n(b) < n(b + 1) ve ⌊∛n(b)⌋ = b. b tek: n(b) = b³ + (2/3)·b² + O(b), b çift: n(b) = b³ + b² + O(b). *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.2, 5.7.

**En dip, tek tabanlar** (K-009). *KANIT.* b tek ise min_{n ≥ 1} (E_b(n) − n) = −(b − 1)(b + 2) ve bu değer n = b³ − 1'de alınır. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4.

**Kapalı toplam** (K-011). *KANIT.* f(m) = Σ_{i ≥ 1} ⌊m/b^i⌋, g(n, q) = Σ_{k=1..n} ⌊k/q⌋ = q·a(a − 1)/2 + a(r + 1), n = a·q + r, 0 ≤ r < q, S(n) = f(1) + … + f(n) = Σ_{i ≥ 1} g(n, b^i), E_b(n) = S(n) − T(n), T(2m) = 4·S(m) − f(m), T(2m + 1) = T(2m) + f(m) + f(m + 1). *Kanıtın yeri:* Bow Draw makalesi, Bölüm 4.2.

**Kapalı toplam E_p(N)** (K-012). *KANIT.* E_p(N) = Σ_{i ≥ 1} [ F(N, pⁱ) − F(N, 2pⁱ) − F(N + 1, 2pⁱ) ], F(N, m) = Σ_{k ≤ N} ⌊k/m⌋ = m·Q(Q − 1)/2 + Q·(N + 1 − mQ), Q = ⌊(N + 1)/m⌋. Köprü satırları: ⌊⌊k/2⌋/q⌋ = ⌊k/(2q)⌋ ve ⌊⌈k/2⌉/q⌋ = ⌊(k + 1)/(2q)⌋, dolayısıyla iki katın toplamları F(N, 2q) ve F(N + 1, 2q)'dur. F'nin kapalı hâli k = 0, …, N sayımından çıkar. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 4.2.

**Teklik ispatının formülleri (tek b)** (K-013). *KANIT.* κ(h) = elde_b(h, h), G(m) = Σ_{h=1..m} (κ(h) − 1). Lemma 1: elde_b(h, h + 1) = κ(h + 1) (t(2h + 1) = t(h)). Lemma 2: E(2m) − 2m = 2·G(m), E(2m + 1) − (2m + 1) = G(m) + G(m + 1). Lemma 3, h = d·b^J + x, 0 ≤ x < b^J: d < r → κ(h) = κ(x), d = r → x > (b^J − 1)/2 ise κ(x) + 1, değilse κ(x), d > r → κ(h) = κ(x) + 1. G((b² − 1)/2) = −r² − 2r, G(b² − 1) = −r, G((b³ − 1)/2) = −2r² − 3r (en küçük değer), G((r + 1)·b² − 1) = r², G(b³ − 1) = r·(b² − 1), m ≥ b³ için G(m) ≥ r(b² − 1) − 2r² − 3r − 1 = 4r³ + 2r² − 3r − 1. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4.

**Taban 2 için sayaç** (K-014). *KANIT.* s(j) = j'nin ikili yazımındaki 1 sayısı, H(m) = Σ_{j=1..m} (2·s(j) − 3). E_2(2m) − 2m = H(m), E_2(2m + 1) − (2m + 1) = H(m) + s(m + 1) − 2. H(1 … 7) = −1, −2, −1, −2, −1, 0, 3, m ≥ 7 için H(m) ≥ 2, m ≥ 6 için D_2(2m + 1) ≥ 1. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.5.

**Bileşiğin oku (karesiz m)** (K-015). *KANIT.* m = q₁·q₂·…·q_k karesiz, q_k en büyük asal çarpan, K_m(n) = min_i E_{q_i}(n) (c(1)·…·c(n) çarpımında m'nin üssü). K_m(n) = n ⇔ n = n(q_k), n < n(q_k) için K_m(n) < n, n > n(q_k) için K_m(n) > n. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.7.

**Çarpanları bilmeden en büyük asal çarpan (karesiz m)** (K-018). *KANIT.* m karesiz ve q_k en büyük asal çarpanı ise, c(1)·…·c(n) çarpımını bölen en büyük m kuvvetinin üssünün n'ye eşit olduğu tek n, n(q_k)'dır ve q_k = ⌊∛n⌋. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.7.

### C.2 Asallık teoremi ve lemması

**Asallık teoremi** (K-023). *KANIT, bilgisayar destekli.* b ≥ 2 için: b asaldır ⇔ V_b(n(b)) = n(b). Bileşik b için V_b(n(b)) > n(b). Burada c(k) = C(k, ⌊k/2⌋), E_p(N) = c(1)·c(2)·…·c(N) çarpımında p asalının üssü, V_b(N) = min_{p^a ∥ b} ⌊E_p(N)/a⌋ (aynı çarpımda b'nin üssü), n(b): b çift → b³ + b² + b − 2, b ≡ 1 (mod 6) → b³ + (2b² + 2b − 7)/3, b ≡ 3 (mod 6) → b³ + (2b² + 2b − 6)/3, b ≡ 5 (mod 6) → b³ + (4b² + 5b − 11)/6. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4, 5.5.

**Lemma L\*** (K-024). *KANIT, bilgisayar destekli.* p asal, a ≥ 2, N ≥ n(p^a) ise E_p(N) ≥ a·(N + 1).

**Blokta elde payı** (K-025). *KANIT.* p tek asal, κ(h), h'nin kendi üstüne katlanmasında p tabanında çıkan elde sayısı. j. haneden elde çıkar ⇔ hane ≥ (p + 1)/2, ya da hane = (p − 1)/2 ve alttan elde geldi. Elde çıkma payı c_j = ½·(1 − 1/p^(j+1)).

**Blokta toplam elde** (K-026). *KANIT.* p^L ardışık sayıdan oluşan bir blokta alt L hanedeki eldelerin toplamı tam (p^L/2)·(L − (1 − p^(−L))/(p − 1)) ≥ (p^L/2)·(L − 1/(p − 1)).

**Blok alt sınırı** (K-027). *KANIT.* E_p(N) ≥ (N/2)·r_j·(T − j − 1/(p − 1)), T = ⌊log_p N⌋, r_j = (p^j − 1)/(p^j + 1). p = 2: E_2(N) ≥ (N/2)·r_j·(T − j) − (N + 1)/2, r_j = 2^(j−1)/(2^(j−1) + 1).

**D(p) kapalı biçimi: p ≥ 5, a = 2** (K-030). *KANIT, bilgisayar destekli.* p ≥ 5, a = 2: D(p) = E_p(n(p²)) − 2·(n(p²) + 1) = p⁶/2 − p⁵ + (2/3)p⁴ − p³ + c·p² − (4/3)p − 5/6, c = 1 (p ≡ 1 mod 3), c = 1/3 (p ≡ 2 mod 3). *Kanıtın yeri:* genel formül programı. Sertifika programı.

### C.3 Başka evrenlerin satırları

**Başka evrende şerit kuralı** (K-035). *KANIT.* S_p(n) = (p·n)!/(n!)^p. q asal ve q² > p·n ise v_q(S_p(n)) = ⌊p·n/q⌋ mod p (= ⌊p·r/q⌋, r = n mod q). Şeritlerde üs 1, 2, …, p − 1, 0, 1, 2, … diye döner: p − 1 şerit var, p. şerit yok.

**Başka evrende de satır toplamında dalga yok** (K-036). *KANIT.* ln S_p(n) = Σ_{j ≥ 1} c_j·ψ(p·n/j), c_j = 1 (p ∤ j), c_j = 1 − p (p | j). S_p(n) = (p·n)!/(n!)^p.

### C.4 Pencere yasaları

**Elde yasası (pencere başa bağlı değil)** (K-047). *KANIT.* p tek asal, 0 ≤ k ≤ m: v_p( core{2m, 2k} ) = 2·( κ(k+1) + κ(k+2) + … + κ(m) ). core{x,y} = c(y+1)·c(y+2)·…·c(x), c(n) = C(n, ⌊n/2⌋), κ(h) = h + h toplamı p tabanında yapılırken çıkan elde sayısı. *Kanıtın yeri:* Bow Draw makalesi, Bölüm 5.4.

**Geniş kaydırma yasası (ileri ve geri)** (K-048). *KANIT.* t = 2·a·p^J, 0 ≤ y ≤ x ≤ 2p^J − 2, r = (p − 1)/2. (i) p tek, a'nın p tabanındaki hanelerinde r yok: v_p(core{x+t, y+t}) = v_p(core{x,y}) + (x − y)·#{a'nın r'den büyük haneleri}. (ii) p tek, a = r: ek = #{ k ∈ (y, x] : ⌈k/2⌉ > (p^J − 1)/2 }. (iii) p = 2: ek = (x − y)·(a'nın ikili yazımındaki 1 sayısı). Özel hâl (D27): a'nın bütün haneleri r'den küçükse üs aynıdır. (iii)'ün kanıtı: v₂(c(k)) = s₂(⌈k/2⌉) − [k tek]. Kaydırma çift olduğundan eşlik korunur ve ikili yazımdaki birler toplanır. *Kanıtın yeri:* Bow Draw makalesi.

**Bant kuralı (var, yok, var, yok)** (K-049). *KLASİK, kendi dilimle.* p tek asal, p² > k + 1: p | c(k) ⇔ e mod 2p > p, e = k (k çift), e = k + 1 (k tek). Bu bölgede v_p(c(k)) ∈ {0, 1}.

**Şekil tablosu: tam aileler (aynı aritmetik, farklı ölçek)** (K-050). *KANIT.* m ≥ 1, j ≥ 1, p tek asal ve p² > (j+1)m + 1 iken: v_p(core{(j+1)m, jm}) = m ⇔ tek sayı olan bir q (1 ≤ q ≤ j) için ⌈((j+1)m + 2)/(q+1)⌉ ≤ p ≤ ⌊(jm + 1)/q⌋. core{3m, 2m} için: (3m + 2)/2 ≤ p ≤ 2m + 1 olan her asal tamdır.

**Vektör dili: konum, hız, ivme** (K-053). *KLASİK, kendi dilimle.* P(k) = core{k,0}, V(k) = c(k), A(k) = c(k)/c(k−1) (asal üs vektörü olarak V(k) − V(k−1)). k çift: c(k) = 2·c(k−1), A(k) = vek(2). k tek: c(k)/c(k−1) = k / ((k+1)/2), A(k) = vek(k) − vek((k+1)/2).

**Orta sayı eleği** (K-056). *KLASİK, kendi dilimle.* N = 2^q − 1, p₁ = N'nin en küçük asal böleni: k < p₁ için obeb(N, c(k)) = 1 ve obeb(N, c(p₁)) > 1. (Kanıt her N > 1 için aynıdır.)

**Satır çarpımı out{}: kapalı form** (K-057). *KANIT.* R_n = Π_{j=0..n} C(n, j): v_p(R_n) = Σ_{i≥1} ⌊n/pⁱ⌋ · (pⁱ − 1 − (n mod pⁱ)). n < p², n = q₀·p + s₀ için v_p(R_n) = q₀·(p − 1 − s₀). Özel: n = a·p (a < p) için v_p(R_n) = a·(p − 1).

**Tekrar yerlerinin sayısı**. *KANIT.* p tek, r = (p − 1)/2, t = 2·a·p^J, 0 ≤ a < p^L. p^L kaydırma yerinden: r^L tanesinde (a'nın bütün haneleri r'den küçük) v_p(core{x+t, y+t}) = v_p(core{x,y}), (p − 1)^L tanesinde (hanelerde r yok) fark pencerenin içinden bağımsız (x − y)·#{r'den büyük haneler} kadardır. Kalan p^L − (p − 1)^L yerde a'da r hanesi vardır.

### C.5 2^p − 1 evreninde eldesiz son satır, N(p)

**N(p) ≥ p + 2** (K-060). *KANIT.* Her p ≥ 7 tam sayısı için C(p + 2, ⌊(p + 2)/2⌋) < M_p = 2^p − 1. Dolayısıyla N(p) ≥ p + 2 ve 2^(p(p+2)) = (M_p + 1)^(p+2), M_p tabanında Pascal'ın p + 2. satırı olarak yazılır.

**Orta hane ve Katalan** (K-061). *KLASİK, kendi dilimle.* Tek p ≥ 7, x = (p + 1)/2: C(2x + 1, x) = (2x + 1)·Cat_x, Cat_x = C(2x, x)/(x + 1). Yani 2^(p(p+2))'nin M_p tabanındaki orta hanesi (p + 2)·Cat_((p+1)/2)'dir. Sonuç 4: (p + 3)/2 < q ≤ p + 2 olan her q asalı orta haneyi tam bir kez böler, (p + 3)/2 asalsa orta haneyi bölmez.

**Teorem B1 (karakterizasyon: eşik dizisi p_k)** (K-062). *KANIT.* c(n) = C(n, ⌊n/2⌋), N(p) = max{ n : c(n) < 2^p − 1 }, m_k = min{ m : 2^k·C(2m, m) < 4^m }, p_k = 2·m_k − k − 1. Her p ≥ 7 ve k ≥ 2 için: N(p) − p ≥ k ⇔ p ≥ p_k. Dolayısıyla N(p) − p = max{ k : p_k ≤ p }, p<sub>k+1</sub> > p_k, N(p) − p azalmaz ve her p_k'da tam 1 artar. p_2 … p_12 = 7, 38, 159, 646, 2601, 10422, 41713, 166876, 667533, 2670166, 10680695.

**Teorem B2 (eşik sınırları)** (K-063). *KANIT.* Her k ≥ 2: 4^k/π − 1/4 − 0,07/m_k < m_k < 4^k/π + 3/4 + 1/(36(m_k − 1)). p_k = (2/π)·4^k − k − 3/2 + 2φ_k, −0,07/m_k < φ_k < 1 + 1/(36(m_k − 1)). Özellikle 2·4^k/π − k − 1,53 < p_k < 2·4^k/π.

**Eşik formülü: k ≤ 60 000 için kesin (bütün k için AÇIK)** (K-064). *KANIT, bilgisayar destekli.* 2 ≤ k ≤ 60 000 için m_k = ⌈4^k/π − 1/4⌉ ve p_k = 2·⌈4^k/π − 1/4⌉ − k − 1. (k = 1: m_1 = 2, p_1 = 2. Formül de 2 verir.) Teorem B1 ile: 7 ≤ p < p_60001 için N(p) − p = max{ k ≤ 60 000 : 2·⌈4^k/π − 1/4⌉ − k − 1 ≤ p }. Bütün k için AÇIK.

**Teorem B3 (hata bandı)** (K-065). *KANIT.* h(p) = ½·log₂(πp/2). Her p ≥ 7: h(p) − 1 < N(p) − p ≤ h(p) + E_max, E_max = 2 − h(7) = 0,270574474235… < 0,270575. Eşitlik yalnız p = 7'de. N(p) − p = k ≥ 3 ise N(p) − p − h(p) < e(k) = −½·log₂(1 − (π/2)(k + 1,53)/4^k), e(3) < 0,0851, e(4) < 0,0250. Tam sayı biçimi: bir k için p_k ≤ p < 2·4^k/π ise N(p) − p = ⌊h(p)⌋ + 1, değilse ⌊h(p)⌋. Bu pencerede k ile k + 2 arasında tam sayı vardır.

**Teorem B4 (ardışık eşiklerin oranı)** (K-066). *KANIT.* Her k ≥ 2: 3k − 5 < p<sub>k+1</sub> − 4·p_k < 3k + 6. Dolayısıyla p<sub>k+1</sub>/p_k > 4 ve p<sub>k+1</sub>/p_k → 4. (Yaklaşık: p<sub>k+1</sub>/p_k − 4 ≈ 3πk/(2·4^k).)

**Teorem C (eşik satırları tektir ve tabanı neredeyse doldurur)** (K-067). *KANIT.* k ≥ 3, p = p_k, N = N(p): N = 2·m_k − 1 (tek) ve 1 − 1/(N + 1) ≤ c(N)/2^p < c(N)/M_p < 1.

**Lemma 1 (monotonluk) ve Lemma 2 (orta hane 2^q − 1 olmaz)** (K-068). *KANIT.* Lemma 1: c(0) = c(1) = 1, n ≥ 1 için c(n + 1) > c(n). Her n için c(n + 1) ≤ 2·c(n), eşitlik tam n tek iken. Lemma 2: c(n) = 2^q − 1 yalnız n = 0, 1 (c = 1) ve n = 3 (c = 3) için tutar. Dolayısıyla n ≥ 4'te c(n) < 2^p − 1 ⇔ c(n) < 2^p. Ara sonuç: c(n) tek ⇔ n = 2^M − 1, M ≥ 3 için c(2^M − 1) ≡ 3 (mod 8).

**Lemma 3 (eşlik) ve Lemma W (w(m)² sınırları)** (K-069). *KLASİK, kendi dilimle.* w(m) = 4^m / C(2m, m). Lemma 3: her n ≥ 1 için 2^n/c(n) = w(⌈n/2⌉), w(m + 1)/w(m) = 2(m + 1)/(2m + 1) > 1. Lemma W: her m ≥ 1 için π(m + 1/4 − 1/(36m + 3)) < w(m)² < π(m + 1/4 + 0,07/m).

### C.6 FactorX çekirdeği

**Satır kuralı (r < p²)**. *KLASİK, kendi dilimle.* p tek asal, 0 ≤ r < p², r = q·p + s (0 ≤ s < p): v_p(c(r)) = 1 eğer q tek ve s ≠ p − 1, = 0 aksi hâlde.

**Kapalı form (n < p²)**. *KANIT.* p tek asal, n < p², n = q₀·p + s₀: E(n,p) = v_p(c(0)·c(1)·…·c(n)) = ⌊q₀/2⌋·(p − 1) + [q₀ tek]·min(s₀ + 1, p − 1).

**p^p olayı: E(n,p) = p ⇔ n = 3p**. *KANIT.* p ≥ 5 asal. Her n ≥ 0 için E(n,p) = p ⇔ n = 3p. (p = 3 hiçbir n'de 3 değerini almaz: E(8,3) = 2, E(9,3) = 4, p = 2 yalnız n = 4'te 2 olur.)

**Donma ve ilk düşüş**. *KLASİK, kendi dilimle.* p ≤ T asal. k < p için e_k(p) = E(T,p) (donuk), k = p'de e_p(p) = E(T,p) − 1. (e_k(p) = v_p(c(k + 1)·…·c(T)). Yani r < p için v_p(c(r)) = 0 ve v_p(c(p)) = 1.)

**Asal takibi (kendine denk gelince yenisi türer)**. *KANIT.* 2 ≤ k ≤ T. k asaldır ⇔ k adımında düşen asallar (c(k)'yı bölenler) arasında, daha önceki hiçbir adımda düşmemiş bir asal vardır. Bu asal k'nın kendisidir ve düşüşü tam 1'dir.

**Düşüş ritmi**. *KLASİK, kendi dilimle.* p tek asal, T < p². p ≤ k ≤ T için δ_k(p) = v_p(c(k)) = 1 eğer ⌊k/p⌋ tek ve k mod p ≠ p − 1, = 0 aksi hâlde, e_k(p) = E(T,p) − E(k,p).

**Tükenme**. *KANIT.* p tek asal, p ≤ T < p², T = q₀·p + s₀. p'nin c(r)'yi böldüğü son satır: r\* = T (q₀ tek, s₀ ≠ p − 1), r\* = T − 1 (q₀ tek, s₀ = p − 1), r\* = q₀·p − 2 (q₀ çift). e_k(p) = 0 ⇔ k ≥ r\*.

**Fark = üs**. *KANIT.* (T + 2)/2 ≤ p ≤ k + 1 (p asal) ise e_k(p) = T − k.

**Taban korelasyonu: aa satırları (33 → 11)**. *KANIT.* p ≥ 5, b = p − 1, 1 ≤ a < p − 1. n = a·p = aa_b için E(aa_b, p) = ⌊a/2⌋·(p − 1) + (a mod 2), yani b tabanında iki hane: (⌊a/2⌋, a mod 2).

**Taban korelasyonu: genel ac satırları**. *KANIT.* n = ac_b = a·b + c, b = p − 1. a tek, c ≥ a: E = ((a − 1)/2)·b + (c − a + 1). a çift, c ≥ a: (a/2)·b. a tek, c < a: ((a − 1)/2)·b. a çift, a − 2 ≤ c < a: (a/2)·b. a çift, c < a − 2: (a/2)·b − (a − 2 − c), yani haneler (a/2 − 1, b − (a − 2 − c)).

### C.7 Evren dili

**Varlık dili: 2'den sonraki her asal bir xx_(h+h)** (K-072). *KLASİK, kendi dilimle.* 2'den büyük her tek sayı, çift bir tabanın üstüne bir varlık gelmesidir: 2h + 1 = xx<sub>h+h</sub> = (h + h) + x. 2'den büyük her çift sayı çiftliğe bölünebilir ve asal olamaz. Dolayısıyla 2'den sonraki her asal bir xx<sub>h+h</sub>'dir.

**Teorem 1 (her sayı bir ilk çifttir)** (K-073). *KLASİK, kendi dilimle.* 1 ≤ a ≤ b − 1 için aa_b = a·(b + 1). Özel olarak her n ≥ 2, tabanı n − 1 olan evrenin ilk çiftidir (11<sub>n−1</sub> = n, 10_b = b) ve d'nin evreninin çiftleri taban d − 1'de 11, 22, 33, … yazılır.

**Teorem 6 (taban, varlık sayısının bir katından bir fazlaysa)** (K-076). *KLASİK, kendi dilimle.* p asal, b ≥ 2, R_p(b) = 1 + b + … + b^(p−1): R_p(b) ≡ 0 (mod p) eğer p | b − 1, R_p(b) ≡ 1 (mod p) aksi hâlde.

**Ana teorem (hep-x'in bölen yapısı)** (K-079). *KLASİK, kendi dilimle.* b ≥ 2, p asal. R_p(b)'nin asal bölenleri tam olarak şunlardır: p'nin kendisi (p | b − 1 ise) ve ord_q(b) = p olan q asalları. Bunlar q = m·p + 1 biçimindedir (tabanı p'nin katı olan evrenlerin ilk çiftleri). Özel olarak R_L(b) asalsa: (1) L = p asaldır, (2) p ∤ b − 1, (3) p ile senkron olan tek asal R_p(b)'nin kendisidir. Ek olarak: p = R_L(b) asal ⇒ L asal, b | p − 1, L | p − 1.

**Teorem 10 (Pascal satırının bozulma yeri)** (K-081). *KANIT.* d = b + 1. d asalsa C(d − 1, j) ≡ (−1)^j (mod d), her 0 ≤ j ≤ d − 1. d bileşikse ve r, d'nin en küçük asal böleniyse, C(d − 1, j) ≡ (−1)^j (mod d) j < r için tutar ve tam j = r'de bozulur. Dolayısıyla: d asal ⇔ kalıp bütün satırda tutar.

**Teorem 11 (merkez hücre)** (K-082). *KLASİK, kendi dilimle.* p tek asal: c(p − 1) = C(p − 1, (p − 1)/2) ≡ 1 (mod p) p ≡ 1 (mod 4) ise, ≡ p − 1 (mod p) p ≡ 3 (mod 4) ise. Tersi yanlış.

**Teorem 14 (taşma) ve Sonuç 14.1** (K-084). *KLASİK, kendi dilimle.* Taban T ikili yazılsın. T çiftse yazılışı 0 ile biter ve 11_T = T + 1 o son 0'ın 1 olmasıdır: taşma yok, sonuç tek. T tekse son hane 1'dir. Gelen varlık onunla paketlenir, taşma olur ve sonuç çifttir. Sonuç 14.1: 2'den büyük bir asal için taban tek olamaz.

**Teorem 16 (kule gruplaması), Sonuç 16.1, 16.2** (K-086). *KLASİK, kendi dilimle.* n'nin kulesi bir d tabanına kadar insin. D'den n'ye n − d tane 11 adımı vardır. Bu adımlar tam d'li gruplara ayrılıyorsa (d | n − d, yani d | n) n, d'nin ölçeğidir ve asal değildir. Hiçbir 2 ≤ d < n için ayrılmıyorsa n asaldır. Sonuç 16.1: yalnız 2 ≤ d ≤ √n'ye bakmak yeter. Sonuç 16.2: yalnız o ana kadar bulunmuş asal tabanlara ve √n'ye kadar bakmak yeter.

**Teorem 17 (sınır)** (K-087). *KLASİK, kendi dilimle.* Her n ≥ 4'ün en az üç 0/1 yazılışı vardır: taban 2'de, 11_(n−1) ve 10_n. Her sayı iki evrenin sınırında durur: bir öncekinin çiftidir (11), kendisinin eşiğidir (10).

**Teorem 18 (asal hiçbir eski evrende sıfıra düşmez. Taban böler)** (K-088). *KLASİK, kendi dilimle.* p asal olsun. p'nin 10_p dışındaki her 0/1 yazılışı 1 ile biter ve o yazılışın tabanı p − 1'i böler: p = Σ b^(eᵢ) (yalnız 0 ve 1, son hane 1) ⇒ b | p − 1.

**Teorem 19 (bileşik, eski bir 11'in kopyalarıdır)** (K-089). *KLASİK, kendi dilimle.* n ≥ 4 için: n bileşiktir ⇔ bir b < n − 1 tabanında n = aa_b (a ≥ 2) ya da bir b < n tabanında n'nin 0 ile biten bir 0/1 yazılışı vardır. İstisna kenarlar asalın karesi (100_p) ve 6'dır (110_2).

**Teorem 20 (Threeverse)** (K-090). *KLASİK, kendi dilimle.* 11, 101, 111 (3, 5, 7) arka arkaya gelen üç tekliktir ve üçü de asaldır. n > 3 için n, n + 2, n + 4 tekliklerinden biri her zaman 3'ün evreninde kattır.

**Teorem 21 (şekil)** (K-091). *KLASİK, kendi dilimle.* n'nin ikili yazılışı k ≥ 2 tane eş A bloğundan oluşuyorsa ve A tek bir x değilse n kattır: n = a·(1 + 2^L + 2^(2L) + … + 2^((k−1)L)) (L = A'nın boyu, a = değeri). A tek bir x ise n = 2^k − 1. D66 eki: A [j yokluk] A = A·(2^(L+j) + 1), A ≥ 2 ise o da kattır.

**Üst evren kuralı** (K-092). *KLASİK, kendi dilimle.* L haneli hep-1 (R_L(b)) eş paketlere ayrılıyorsa (L bileşik. Üst evrende 11, 111, … çıkar) kopyadır: t | L ise R_L(b) = R_t(b)·R<sub>L/t</sub>(b^t). Asal bir hep-1'de L asaldır, L ≥ 5 için tek paketleme [h][1][h] → 101'dir.

**Hep-1 asalında taban ve varlık sayısı** (K-093). *KLASİK, kendi dilimle.* p = R_L(b) = 1 + b + … + b^(L−1) asal ⇒ L asal, b | p − 1 ve L | p − 1.

**Hane okuması ve eşit mesafe** (K-094). *KLASİK, kısmen.* [1][0][0][1] = [1][1] × [1][−1][1] her evrende (b³ + 1 = (b + 1)(b² − b + 1)). k varlık eşit mesafe d ile dizilirse sayı R_k(b^d)'dir. Yeni olabilmesi için: k asal ve d, k'nın kuvveti. Değilse sayı aynı türden daha kısa bir dizilişin katıdır. Kanıtlı kısım: özdeşlik, eşit mesafenin R_k(b^d) oluşu ve k'nın asal olması gereği. "d, k'nın kuvveti olmalı" kısmı sayımdır.

**[A][0][A] ve [A][1][A]** (K-095). *kısmen KANIT.* [A][0][A] = A·(b^(L+1) + 1), [A][1][A] = A·(b^(L+1) + 1) + b^L (L = A'nın hane sayısı). [A][0][A] hep kopya (A ≥ 2), [A][1][A] aynı boydaki tek sayılardan 1,45 kat sık asal (taban 2). Kanıtlı kısım: iki formül ve [A][0][A]'nın A ≥ 2 için kopya oluşu. 1,45 kat sıklık sayımdır (taban 2, 131 072 kelime).

**xx_(L+L) ve senkron** (K-096). *KLASİK, kendi dilimle.* L tek asal ve xx<sub>L+L</sub> = 2L + 1 asal olsun. 2L + 1, 2^L − 1'i böler (L tane x ile senkron) ⇔ yarım h = (L − 1)/2 tektir, yani L ≡ 3 (mod 4). Tez Sonuç 8.1: p > 3 asal, 2p + 1 asal: 2p + 1 | 2^p − 1 ⇔ p ≡ 3 (mod 4). Bu durumda 2^p − 1 bileşiktir.

**Sayaçlı elek (bölmesiz kanallar, kadranlar)** (K-097). *KLASİK, kendi dilimle.* kanal: r_p ← N mod p. Bir adım: r_p ← r_p + 1, r_p = p ise r_p ← 0. ADIM'lık adım: r_p ← r_p + (ADIM mod p), r_p ≥ p ise r_p ← r_p − p. Kat: r_p = 0 ⇔ p | n. Sıradaki kat: K + (p − (K mod p)). Kesinlik: kanallar p ≤ K ⇒ n < K² için 'hiçbir kanal 0 değil' ⇔ n asal.

### C.8 Satır zinciri ve Riemann'ın ok dili

**Karekök: satırı yarıla (çiftin 2n. kuvvetinin kökü n. kuvvetidir)** (K-100). *KLASİK, kendi dilimle.* b > c(2n) olsun. N'nin b tabanındaki haneleri Pascal'ın 2n. satırıysa (N = Σ_j C(2n, j)·b^j = (b + 1)^(2n)), √N = (b + 1)^n'dir ve b tabanındaki haneleri Pascal'ın n. satırıdır. Kanıtın tek satırı: (b + 1)^(2n) = ((b + 1)^n)².

**Satırlardan faktöriyele: yarılama** (K-105). *KLASİK, kendi dilimle.* B(k) = k! / ((k // 2)!)² olsun. k çiftse B(k) = c(k), k tekse B(k) = c(k)·(k + 1)/2. Ve k! = B(k) · B(k // 2)² · B(k // 4)⁴ · B(k // 8)⁸ · … (çarpım k // 2^i ≤ 1 olunca biter).

**Satırdan tek şeride doğrudan** (K-111). *KANIT.* B(y) = ln ( y! / ((y // 2)!)² ) olsun. Her x ≥ 1 için ψ(x) = Σ_{N ≤ x} a_N · B(x // N), N tekse a_N = işaret(N), N = 2^k·m (m tek, k ≥ 1) ise a_N = 2^(k−1)·işaret(m). (işaret = kadran kuralı = Möbius işareti.)

**Riemann'ın ok dili: okların düştüğü yerlerle denk cümle** (K-114). *KANIT.* Θ_ok(y) = Σ_{p asal, n(p) ≤ y} ln p, t(y), t³ + (2/3)·t² = y denkleminin pozitif kökü. Riemann hipotezi ⇔ her ε > 0 için Θ_ok(y) − t(y) = O(y^(1/6 + ε)). *Kanıtın yeri:* Bow Draw makalesi.

**Basamak oranı tabandan bağımsız** (K-148). *KLASİK, kendi dilimle.* Her b > 1 için log_b|fark(x)| / log_b x = ln|fark(x)| / ln x. (Ölçülen değerler taban 2, 10, 12, 28'de aynı: 0,4106, 0,4754; 0,4444.)

**M_p sekizlikte: baş 1 ya da 3, gerisi 7** (K-160). *KLASİK, kendi dilimle.* p = 3q + r (0 ≤ r ≤ 2) olsun. 2^p − 1 = (2^r − 1)·8^q + (8^q − 1). Yani M_p sekizlikte: r = 1 ise baş hane 1, r = 2 ise baş hane 3, ardından q tane 7, r = 0 ise yalnız q tane 7 (p = 3: 7).

### C.9 Karekök ve ters-p

**Karekök-ters-p formülü ve kare satırı** (K-150). *kısmen KANIT.* t = p'nin rakamları tersten (k hane), T = 10^k, n = T'den başlar, m = n·T + t. Pencere ⌈m²/T²⌉ … ⌊((m + 1)² − 1)/T²⌋. Penceredeki ilk asal q, yoksa n bir artar. Kare satırı: n = T + j için pencerenin başı n² + 2t + ⌈2·j·t/T + t²/T²⌉, q = n² + 2t + c ve √q = n,t…. Kanıtlı kısım: kare satırı ve pencere (her rakam dizisi için √q = n,t…). Pencerede asal bulunduğu sayımdır (52 Mersenne üssünün 52'si).

### C.10 Kanıtlı cümlelerden doğrudan çıkanlar

- b ≥ 2 için: b asal ⇔ her n ≤ n(b)'de E_b(n) = V_b(n) (Şart Ş2). Bileşik b'de Ş2 en geç n = n(b)'de bozulur. (K-032)
- 2 ≤ a ≤ 12 ve p ≥ 5 için D = E_p(n(p^a)) − a(n(p^a) + 1)'in baş katsayısı (a − 1)/2·p^(3a)'dır. Dolayısıyla E_p(n(p^a))/(a·n(p^a)) → (3a − 1)/(2a) (p → ∞). Her a ≥ 2 için alt yarı: oran ≥ ((p − 1)/(p + 1))·(3a − 1 − 1/(p − 1))/(2a). (K-031)
- p^L'lik blokta alt L haneden tam k elde veren sayıların adedi: 2'nin evreninde C(L, k). Tek p'de iki durumlu kuralla kurulan ağırlıklı üçgen: a<sub>L+1</sub>(k) = ((p + 1)/2)·a_L(k) + ((p − 1)/2)·b_L(k), b<sub>L+1</sub>(k + 1) = ((p − 1)/2)·a_L(k) + ((p + 1)/2)·b_L(k) (a: üstten elde çıkmayan, b: çıkan). Satır = a_L + b_L. Ortalaması Σ c_j. (K-033)
- m ≥ 4'te Θ_m(y) = Σ_{n_m(p) ≤ y} ln p = θ(⌊(y + 2)/3⌋). Ok dilinde Riemann'ın ½'si y^(1/2) olarak kalır. (K-041)
- Okun üssü: m = 2'de 3 (n(p) = p³ + O(p²)), m ≥ 4'te 1 (n_m(p) = 3p − 2). (K-045)
- Formül her rakam dizisi t için aynı biçimde çalışır: penceredeki her q için √q = n,t…. Hiçbir adımı t'nin bir Mersenne üssünden gelmesini kullanmaz. (K-154)
- A ≤ B < 2A − 1 (A ≥ 2) ise: p asal ve p > A − 1 iken v_p( core{2A − 2, B − 1} ) = 2A − 1 − B (pencere boyu) ⇔ A ≤ p ≤ B. Yani [A, B] arasındaki bütün asallar, pencerenin üst yarısındaki tam ailedir. Eşdeğer yazım (D48 'birinci bant'): p > x/2 için p, core{x,y}'de tamdır ⇔ (x + 2)/2 ≤ p ≤ y + 1. Özel hâl: p asal ise core{2p − 2, p − 1}'de p'nin üssü p − 1'dir. (K-052)
- k çift: c(k) − c(k−1) = c(k−1). k tek: c(k) − c(k−1) = C(k−1, (k−1)/2 − 1). Artışın artışı: k çift → c(k−2), k tek (k ≥ 5) → C(k−2, (k−5)/2). Yani orta hanelerin artışları da artışlarının artışları da yine Pascal üçgeninin sayılarıdır. (K-054)
- Eşik formülü bir k ≥ 3'te bozuluyorsa, 1/π'nin ikili yazımında 2k. bitten sonra '01' ve ardından en az 2k tane 0, ya da '00' ve ardından en az 2k tane 1 gelir. (Kaynaktaki söyleyiş: o noktadan başlayan yaklaşık 2k bit uzunluğunda bir 0 ya da 1 dizisi gerekir.) (K-070)

## Ek D. Teorem 1 ve 4'ün kanıtı

Bu ek, yayımlanan Bow Draw makalesinin (doi:10.5281/zenodo.24451375) Bölüm 5.4, 5.5 ve 5.7'sidir. Metin makaledeki gibidir. Buradaki numaralar makaleye aittir: makalenin Teorem 1'i okun varlığı ve yeri, Teorem 2'si teklik ve işaret düzeni, Teorem 3'ü en dip, Teorem 4'ü karesiz kopyalardır (bu tezin Teorem 1 ve 4'ü). (5.1) okun formülüdür (Bölüm 4). (3.2) rakam toplamı formülüdür: carries_b(x, y) = (s_b(x) + s_b(y) − s_b(x + y))/(b − 1), carries_b(x, y), x ile y b tabanında toplanırken çıkan elde sayısı, s_b(x) x'in hanelerinin toplamıdır. D_b(n) = E_b(n) − n.

### D.1 Tek tabanlar (makalenin Bölüm 5.4'ü)

b ≥ 3 tek ve r = (b − 1)/2 olsun. κ(h) = carries_b(h, h), h + h toplamındaki elde sayısıdır. h'nin bir d hanesi, gelen c ∈ {0, 1} eldesiyle birlikte tam olarak 2d + c ≥ b olduğunda elde verir. Bu d > r iken her zaman, d < r iken hiçbir zaman, d = r iken yalnız c = 1 ise olur.

**Lemma 1 (tek satırlar).** Tek b ve h ≥ 0 için carries_b(h, h + 1) = κ(h + 1).

*Kanıt.* t(x), x'in b − 1'e eşit sondaki hanelerinin sayısı olsun. x'e bir eklemek bu haneleri 0 yapar ve sonraki haneyi bir artırır. Bu yüzden s_b(x + 1) = s_b(x) + 1 − (b − 1)·t(x)'tir. (3.2)'den

```text
carries_b(h, h + 1) − carries_b(h + 1, h + 1)
    = ( s_b(h) − s_b(h + 1) − s_b(2h + 1) + s_b(2h + 2) ) / (b − 1)
    = t(h) − t(2h + 1).
```

Geriye t(2h + 1) = t(h) olduğunu göstermek kalır. 2h + 1 hane hane hesaplanır. Eklenen 1, 0. konuma gelen elde olarak alınır. h'nin en alttaki t(h) hanesinin her biri b − 1'dir ve 1 elde alır. Sonuç 2(b − 1) + 1 = 2b − 1'dir. Çıkan hane b − 1 olur ve 1 elde ileri gider. h'nin sonraki d hanesi b − 1 değildir ve o da 1 elde alır. Çıkan hane 2d + 1 veya 2d + 1 − b'dir. İlki tektir, b − 1 ise çifttir, dolayısıyla ilki b − 1 olamaz. İkincisi ancak d = b − 1 ise b − 1'e eşittir ve bu durum dışlanmıştır. O hâlde t(2h + 1) = t(h). ∎

Böylece κ_b(2h) = κ(h) ve κ_b(2h + 1) = κ(h + 1) olur. Lemma 1 çift tabanlarda bozulur (Bölüm 6.3).

**Lemma 2.** G(m) = Σ_{h=1..m} (κ(h) − 1) ve G(0) = 0 olsun. O zaman

```text
E_b(2m) − 2m              = 2·G(m)
E_b(2m + 1) − (2m + 1)    = G(m) + G(m + 1)
```

*Kanıt.* Lemma 1'e göre h = 1'den m'ye 2h çift satırları ve 2h − 1 tek satırları ayrı ayrı κ(h) katar. Bu yüzden E_b(2m) = 2(κ(1) + ... + κ(m)). 2m + 1 satırı κ(m + 1) ekler. ∎

Demek ki D_b'nin işareti G'nin işaretinden çıkar.

**Lemma 3 (blok kuralı).** 0 ≤ x < b^J ve 1 ≤ d ≤ b − 1 olmak üzere h = d·b^J + x olsun. O zaman

```text
d < r :   κ(h) = κ(x)
d = r :   x > (b^J − 1)/2 ise κ(h) = κ(x) + 1,   aksi hâlde κ(h) = κ(x)
d > r :   κ(h) = κ(x) + 1
```

*Kanıt.* Alttaki J hane, h + h ve x + x toplamlarında aynı eldeleri verir. Bunlardan tam olarak 2x ≥ b^J olduğunda dışarı elde çıkar. Üst d hanesi bundan sonra yukarıdaki hane kuralına göre elde verir. d'nin üstündeki bütün haneler 0'dır, bu yüzden d'den çıkan bir elde yeni bir elde doğurmaz. ∎

Kanıt G'yi önce m'nin ilk b³ değeri boyunca, sonra ötesinde izler.

**Adım 0. 1 ≤ m ≤ b² − 1 için G(m) < 0, G((b² − 1)/2) = −r² − 2r ve G(b² − 1) = −r.** Tek haneli h için h > r ise κ(h) = 1, değilse 0'dır. Bu yüzden G, h = 1'den r'ye birer iner, b − 1'e kadar düz kalır ve G(b − 1) = −r olur. x = 0 dahil, b değerlik tam bir blokta κ(x) − 1 toplamı −(r + 1)'dir. İki haneli h = d·b + x için Lemma 3 (J = 1) üç durum verir. d < r blokları bu deseni yineler ve her biri G'yi r + 1 düşürür. d = r bloğunda κ(h) − 1, x ≤ r için −1, x > r için +1'dir. d > r bloklarında κ(h) − 1 = κ(x) ≥ 0'dır ve her biri G'yi r artırır. d = r bloğunun ortasına kadar G hiç yükselmez. Orta nokta h = r·b + r = (b² − 1)/2'dir ve orada

```text
G((b² − 1)/2) = −r − (r − 1)(r + 1) − (r + 1) = −r² − 2r.
```

Sonrasında G hiç inmez ve G(b² − 1) = −r² − r + r·r = −r < 0 değerinde biter. Yani G bütün aralıkta eksidir. 0'dan b² − 1'e bütün x'ler üzerinden κ(x) − 1 toplamı G(b² − 1) − 1 = −(r + 1)'dir.

**Adım 1. 1 ≤ m ≤ (b³ − 1)/2 için G(m) < 0 ve G'nin 1 ≤ m ≤ b³ − 1 üzerindeki en küçük değeri μ = G((b³ − 1)/2) = −2r² − 3r'dir.** Üç haneli h = d·b² + x alınır. B_d = G(d·b² − 1), d bloğundan önceki değer olsun. B_1 = −r'dir ve d < r olan her blok G'yi r + 1 düşürür. Bu yüzden B_d = −r − (d − 1)(r + 1). Böyle bir blokta G(d·b² + x) = B_d − 1 + G(x)'tir. Adım 0'a göre bu değer eksidir ve en az B_{r−1} − 1 − r² − 2r = −2r² − 2r + 1 > μ'dür. d = r bloğunun alt yarısında (x ≤ (b² − 1)/2) Lemma 3 yine κ(h) = κ(x) verir. Bu yüzden G = B_r − 1 + G(x) = −r² − r + G(x) olur ve en küçük değeri x = (b² − 1)/2'dedir. r·b² + (b² − 1)/2 = (b³ − 1)/2 olduğundan

```text
μ = G((b³ − 1)/2) = −r² − r − r² − 2r = −2r² − 3r.
```

Adım 2 ile 4, G'nin b³ − 1'e kadar kalan m'lerde μ'nün üstünde kaldığını gösterir.

**Adım 2. (b³ − 1)/2 ≤ m < (r + 1)·b² − 1 aralığında G her adımda en az 1 artar.** d = r bloğunun üst yarısında x > (b² − 1)/2'dir. Bu yüzden x + x en üst hanesinden dışarı elde verir, κ(x) ≥ 1 olur ve Lemma 3, κ(h) = κ(x) + 1 ≥ 2 verir.

**Adım 3. G((r + 1)·b² − 1) = r² > 0.** d = r bloğu B_r = −r² − r + 1 değerine −(r + 1) + (b² − 1)/2 ekler. (b² − 1)/2 = 2r² + 2r ile toplam r²'dir.

**Adım 4. (r + 1)·b² − 1 ≤ m ≤ b³ − 1 aralığında G hiç inmez ve G(b³ − 1) = r·(b² − 1).** d > r için κ(h) − 1 = κ(x) ≥ 0'dır. r bloğun her biri b² − (r + 1) ekler ve r² + r(b² − r − 1) = r(b² − 1)'dir.

**Adım 5. m ≥ b³ için G(m) ≥ 4r³ + 2r² − 3r − 1 ≥ 2.** b^J ≤ m < b^(J+1) olacak biçimde J ≥ 3 alınır ve y < b^J ile m = d·b^J + y yazılır. Lemma 3'e göre her d' üst hanesi için κ(d'·b^J + x) ≥ κ(x)'tir. Bu yüzden b^J uzunluğundaki her tam blok en az G(b^J − 1) − 1 ekler. Son yarım blok en az G(y) − 1 ekler. Buradan

```text
G(m) ≥ G(b^J − 1) + (d − 1)·(G(b^J − 1) − 1) + G(y) − 1.
```

J üzerinden tümevarım uygulanır. Varsayım, G(b^J − 1) ≥ r(b² − 1) ve 1 ≤ y < b^J için G(y) ≥ μ olmasıdır. J = 3 için bu Adım 1 ile 4'tür. Eşitsizlik bu durumda G(m) ≥ r(b² − 1) + μ − 1 = 4r³ + 2r² − 3r − 1 > μ verir. Bu değer r = 1 için 2'dir ve r ile artar. Ayrıca G(b^(J+1) − 1) ≥ b·G(b^J − 1) − (b − 1) ≥ r(b² − 1) olur. Yani varsayım J + 1 için de geçerlidir. ∎

**Adım 6 (varlık ve yer). D_b'nin bir sıfırı vardır ve bu sıfır (5.1)'deki n(b)'dir.** d = r bloğunun üst yarısında iki haneli kısmı x = (r + 1 + k)·b + y biçiminde yazalım (0 ≤ k ≤ r − 1, 0 ≤ y ≤ 2r). J = 2 ile Lemma 3'ten G(r·b² + x) = B_r − 1 + G(x) + (x − (b² − 1)/2) çıkar. Adım 0'a göre G((r + 1)·b − 1) = −r² − r'dir ve d > r olan her iki haneli blok r ekler. Bu yüzden G(x) = −r² − r + k·r + max(0, y − r)'dir ve

```text
G(r·b² + x) = −2r² − r + 1 + k·(3r + 1) + φ(y),    φ(y) = y + max(0, y − r).
```

x = r·b + y ve y > r için aynı hesap G ≤ −2r² − r < 0 verir. Demek ki G, k·(3r + 1) + φ(y) = 2r² + r − 1 eşitliğini sağlayan k ve y'de işaret değiştirir. Bir blok içinde φ, y ≤ r iken birer, y > r iken ikişer artar. Bir bloktan ötekine G bir artar. r = 3s + t ve t ∈ {0, 1, 2} ile:

| r | k | y | D_b'nin sıfırı |
|---|---|---|---|
| 3s (b ≡ 1 mod 6) | 2s | s − 1 | G(m₀) = 0, n = 2m₀ |
| 3s + 1 (b ≡ 3 mod 6) | 2s | 5s + 1 | G(m₁) = −1, G(m₁ + 1) = 1, n = 2m₁ + 1 |
| 3s + 2, s çift (b ≡ 5 mod 12) | 2s + 1 | (7s + 4)/2 | G(m₀) = 0, n = 2m₀ |
| 3s + 2, s tek (b ≡ 11 mod 12) | 2s + 1 | (7s + 3)/2 | G(m₁) = −1, G(m₁ + 1) = 1, n = 2m₁ + 1 |

Burada m = r·b² + (r + 1 + k)·b + y'dir. Her satırda n, (5.1)'e eşittir. Örneğin b = 6s + 1 için 2m₀ = 6s·b² + (10s + 2)·b + 2s − 2 = b³ + (2b² + 2b − 7)/3'tür. İkinci ve dördüncü satırlarda φ gereken değeri 2'lik bir adımla geçer. Bu yüzden G, −1'den 1'e geçer ve Lemma 2'ye göre D_b(2m₁ + 1) = G(m₁) + G(m₁ + 1) = 0 olur. Yani tek b için sıfır vardır ve n(b)'dedir. Bilgisayar adımına gerek yoktur. Bu adımın her değerini 3'ten 401'e kadar her tek b için sayısal olarak da denetledim (`tests/check_odd_existence.py`).

**Örnek.** İki tür sıfırı üç taban gösterir.

| b | r, s, t | k, y | m | m çevresinde G (sayıldı) | D_b'nin sıfırı |
|---|---|---|---|---|---|
| 7 | 3, 1, 0 | 2, 0 | m₀ = 3·49 + 6·7 + 0 = 189 | G(188) = −1, G(189) = 0, G(190) = 1 | n = 2·189 = 378 = n(7) |
| 3 | 1, 0, 1 | 0, 1 | m₁ = 1·9 + 2·3 + 1 = 16 | G(16) = −1, G(17) = 1 | n = 2·16 + 1 = 33 = n(3) |
| 11 | 5, 1, 2 | 3, 5 | m₁ = 5·121 + 9·11 + 5 = 709 | G(709) = −1, G(710) = 1 | n = 2·709 + 1 = 1419 = n(11) |

b = 7 için formül G(189) = −2·9 − 3 + 1 + 2·10 + φ(0) = 0 verir. G sıfırı tam vurur ve ok çift bir satıra düşer. b = 3 ve b = 11'de G sıfırın üstünden −1'den 1'e atlar ve ok iki değerin arasındaki tek satıra düşer. Orada D_b = G(m₁) + G(m₁ + 1) = 0'dır.

**Sonuç.** G, 1 ≤ m ≤ (b³ − 1)/2 için eksidir. Oradan (r + 1)·b² − 1'deki r² artı değerine kadar kesin artar ve o noktadan sonra hep artıdır. Kesin artan bir dizi sıfır değerini en çok bir kez alır ve işaretini yalnız bir kez değiştirir. G(m₀) = 0 ise n = 2m₀, D_b'nin bir sıfırıdır. Bu durumda D_b(2m₀ − 1) = G(m₀ − 1) < 0 ve D_b(2m₀ + 1) = G(m₀ + 1) > 0'dır. G sıfır olmadan işaret değiştiriyorsa, yani G(m₁) < 0 < G(m₁ + 1) ise, sıfır olabilecek tek yer n = 2m₁ + 1'dir. Öteki her n'de Lemma 2'deki iki terim aynı işaretlidir. Demek ki D_b'nin en çok bir sıfırı vardır, D_b ondan önce eksi, sonra artıdır ve Adım 6'ya göre bu sıfır vardır ve n(b)'dir. Bu, Teorem 1 ile 2'yi tek b için bilgisayar adımı olmadan kanıtlar.

Teorem 3 için, D_b(2m) = 2G(m) ve D_b(2m + 1) = G(m) + G(m + 1) değerlerinin ikisi de en az 2μ'dür. Eşitlik, tek b için çift olan 2m = b³ − 1'de sağlanır. Bu yüzden D_b'nin en küçük değeri 2μ = −(4r² + 6r) = −(b − 1)(b + 2)'dir. ∎

### D.2 Taban 2 (makalenin Bölüm 5.5'i)

s(j), j'nin ikili yazımındaki 1'lerin sayısı olsun. (3.2)'ye göre carries_2(j, j) = s(j) ve carries_2(y, y + 1) = s(y + 1) − 1'dir. H(m) = Σ_{j=1..m} (2s(j) − 3) olsun. O zaman

```text
E_2(2m) − 2m              = H(m)
E_2(2m + 1) − (2m + 1)    = H(m) + s(m + 1) − 2
```

İlk değerler H(1), ..., H(7) = −1, −2, −1, −2, −1, 0, 3'tür. Yani n = 12 bir sıfırdır ve tek konumlardaki D_2(1), D_2(3), ..., D_2(11) değerleri −1, −2, −2, −2, −2, −1'dir. J ≥ 3 ve 0 ≤ x < 2^J ile j = 2^J + x için 2s(j) − 3 = 2s(x) − 1'dir. Bu değer x = 0'da −1, x ≥ 1'de en az 1'dir. Tam bir blok boyunca H, 2^J(J − 1) artar. Bu yüzden H(2^J − 1) ≥ H(7) = 3'tür ve blok içinde H en az H(2^J − 1) − 1 ≥ 2 kalır. O hâlde m ≥ 7 için H(m) ≥ 2 ve m ≥ 6 için D_2(2m + 1) ≥ 1'dir. Tek sıfır n = 12'dir. ∎

### D.3 Karesiz kopyalar (makalenin Bölüm 5.7'si)

Bileşik bir m için doğal soru bir elde sayısını değil m'nin üssünü kullanır. q₁ < ... < q_k asallarıyla m = q₁^a₁ ··· q_k^a_k yazılır. c(1)···c(n) çarpımında m'nin üssü, yani çarpımı bölen en büyük m^e kuvvetinin e üssü,

```text
K_m(n) = min_i ⌊ E_{q_i}(n) / a_i ⌋
```

olur. m asalsa K_m = E_m'dir. m bileşikse K_m ile E_m farklı fonksiyonlardır (Bölüm 6.3).

**Teorem 4 (karesiz m)** (GEÇERLİ, kanıt). m karesiz ve en büyük asal çarpanı q_k olsun. O zaman K_m(n) = n denkleminin yalnız bir çözümü vardır: n = n(q_k).

*Kanıt.* Teorem 2'ye göre her q asalı için E_q(n) − n, n(q)'dan önce eksi, sonra artıdır. n(q) noktaları q ile artar, çünkü (5.1)'e göre her b ≥ 2 için b³ < n(b) < (b + 1)³'tür. n < n(q_k) ise E_{q_k}(n) < n olur, dolayısıyla K_m(n) < n'dir. n > n(q_k) ise her i için n > n(q_i)'dir ve bütün E_{q_i}(n) > n olur, dolayısıyla K_m(n) > n'dir. n = n(q_k)'da E_{q_k}(n) = n'dir ve öteki terimler n'den büyüktür. ∎

## Ek E. Teorem 3'ün kanıtı

**(⇒)** b asalsa V_b = E_b ve E_b(n(b)) = n(b) (Teorem 1).

**(⇐)** b bileşik ve N = n(b) olsun. b'yi tam p^a kez bölen her p için E_p(N) ≥ a·(N + 1) gösterilirse V_b(N) ≥ N + 1 olur.

- a = 1: p < b olduğundan N > n(p). Teorem 1'e göre E_p(N) > N.
- a ≥ 2: b ≥ p^a olduğundan N ≥ n(p^a). Aşağıdaki lemma yeter.

> **Lemma.** p asal, a ≥ 2 ve N ≥ n(p^a) ise E_p(N) ≥ a·(N + 1).

**Adım 1: bir blokta elde payı.** κ(h), h + h toplamında p tabanındaki elde sayısı olsun. j. haneden elde çıkması için hane ≥ (p + 1)/2 olmalı, ya da hane = (p − 1)/2 olup alttan elde gelmeli. Alt L hanenin bütün değerleri sayılınca elde çıkma payı

```
c_j = (p − 1)/(2p) + c_(j−1)/p,   c_(−1) = 0    ⇒    c_j = ½ · (1 − p^(−(j+1)))
```

olur. p^L ardışık sayıdan oluşan bir blokta alt hanelerdeki eldelerin toplamı tam (p^L/2)·(L − (1 − p^(−L))/(p − 1)) ≥ (p^L/2)·(L − 1/(p − 1)) dir.

**Adım 2: alt sınır.** Tek p için c(2h)'de p'nin üssü κ(h), c(2h + 1)'de κ(h + 1)'dir. Dolayısıyla, M = ⌊N/2⌋ + 1 ve B = ⌊M/p^L⌋ tam blok için

```
E_p(N) ≥ 2 · Σ_(h < M) κ(h) ≥ B · p^L · (L − 1/(p − 1)).
```

p = 2 için c(2h)'de 2'nin üssü s_2(h) (ikilik birler sayısı), c(2h − 1)'de s_2(h) − 1'dir ve E_2(N) ≥ B·L·2^L − ⌊(N + 1)/2⌋.

**Adım 3: blok sayısı.** T = ⌊log_p N⌋ ve L = T − j alınsın. M/p^L ≥ p^j/2 olduğundan B·p^L ≥ M·r_j. Burada tek p için r_j = (p^j − 1)/(p^j + 1), p = 2 için r_j = 2^(j−1)/(2^(j−1) + 1).

**Adım 4: yeter koşul.** ½·r_j·(T − j − 1/(p − 1)) ≥ a·(1 + p^(−T)) ise E_p(N) ≥ a·(N + 1) (p = 2 için koşul ½·r_j·(T − j) − ½ ≥ a·(1 + 2^(−T)) + 2^(−T−1)). Sol taraf T ile artar, sağ taraf azalır, N ≥ n(p^a) ≥ p^(3a) olduğundan T ≥ 3a.

**Adım 5: p ≥ 11.** j = 1 ve T = 3a için sol taraf ≥ ½·(10/12)·(3a − 1,1) = 1,25a − 0,458 ≥ a·(1 + 11^(−3a)), her a ≥ 2'de. Sol taraf p ile artar.

**Adım 6: p = 2, 3, 5, 7.** Koşul T = 3a'da şu a'lardan itibaren tutar ve a ile artar: p = 2: a ≥ 7 (j = 4), p = 3: a ≥ 5 (j = 3), p = 5: a ≥ 3 (j = 2), p = 7: a ≥ 3 (j = 2). Geri kalan on durumda koşul T ≥ T0 için tutar ve n(p^a) ≤ N < p^T0 aralığı tek tek sayıldı:

| p | a | n(p^a) | T0 | sayılan N | en küçük E_p(N) − a·(N + 1) |
|---|---|---|---|---|---|
| 2 | 2 | 82 | 10 | 942 | 3 |
| 2 | 3 | 582 | 12 | 3 514 | 255 |
| 2 | 4 | 4 366 | 15 | 28 402 | 4 080 |
| 2 | 5 | 33 822 | 17 | 97 250 | 49 073 |
| 2 | 6 | 266 302 | 19 | 257 986 | 523 954 |
| 3 | 2 | 787 | 8 | 5 774 | 143 |
| 3 | 3 | 20 185 | 10 | 38 864 | 11 509 |
| 3 | 4 | 535 867 | 13 | 1 058 456 | 550 371 |
| 5 | 2 | 16 056 | 7 | 62 069 | 4 980 |
| 7 | 2 | 119 280 | 7 | 704 263 | 43 314 |

Hepsinde fark pozitiftir. ∎

**Teorem için gereken sayılar.** Yukarıdaki tablo lemmayı her N için kapatır (toplam 2 257 520 değer). Teorem 3 için daha azı yeter: N yalnız n(b) değerlerini alır ve Adım 4'ün koşulu ⌊log_p N⌋ ≥ T0 iken sağlanır. Geriye n(b) < p^T0 olan ve p^a'nın b'yi tam böldüğü tabanlar kalır. Bunlar on bir tanedir.

| b | p, a | n(b) | E(n(b), p) | a·(n(b) + 1) |
|---|---|---|---|---|
| 4 | 2, 2 | 82 | 169 | 166 |
| 8 | 2, 3 | 582 | 2 005 | 1 749 |
| 16 | 2, 4 | 4 366 | 21 553 | 17 468 |
| 32 | 2, 5 | 33 822 | 218 225 | 169 115 |
| 64 | 2, 6 | 266 302 | 2 121 985 | 1 597 818 |
| 9 | 3, 2 | 787 | 1 719 | 1 576 |
| 18 | 3, 2 | 6 172 | 18 906 | 12 346 |
| 27 | 3, 3 | 20 185 | 72 067 | 60 558 |
| 81 | 3, 4 | 535 867 | 2 693 843 | 2 143 472 |
| 25 | 5, 2 | 16 056 | 37 094 | 32 114 |
| 49 | 7, 2 | 119 280 | 281 876 | 238 562 |

Yani Teorem 3'ün kanıtında bilgisayara bırakılan kısım on bir sayının hesabıdır. Her biri kapalı toplamla (Bölüm 4) tek tek hesaplanabilir.

## Ek F. Asal kuvvetlerinin pencereleri: Teorem 12-15

### F.1 2'nin kuvvetleri

Yazım: s(j), j'nin ikili yazımındaki 1'lerin sayısı, S(m) = s(1) + … + s(m). a ≥ 1 için J = 2a + 1 ve φ(m) = 2·S(m) − J·m. Δ(n) = E(n, 2) − a·n. Orta hanelerin çarpımında 2^a'nın sayısı K(n) = ⌊E(n, 2)/a⌋ olduğundan K(n) < n ⇔ Δ(n) < 0 ve K(n) = n ⇔ 0 ≤ Δ(n) ≤ a − 1.

> **Teorem 12 (2'nin kuvvetlerinin penceresi).** a ≥ 2 olsun.
>
> (i) 1 ≤ n < 4^(a+1) − 4 için çarpımdaki 2^a sayısı n'den küçüktür, n = 4^(a+1) − 4'te tam n'dir ve E(n, 2) = a·n. Pencerenin başı α = 4^(a+1) − 4'tür.
>
> (ii) 0 ≤ n′ ≤ 4^(a+1) − 2 için Δ<sub>a</sub>(4^(a+1) + n′) = Δ<sub>a−1</sub>(n′) + 2. Yani 2^a'nın penceresi, 2^(a−1)'in yolunun 4^(a+1) satır kaydırılmış ve 2 yükseltilmiş kopyasını içerir.

a = 1'de aynı formül 12 verir: 2'nin oku.

*Kanıt.*

**Adım 1 (yarım boy sayaç).** Taban 2 için E(2m, 2) = 2m + H(m) ve E(2m + 1, 2) = 2m + 1 + H(m) + s(m + 1) − 2, H(m) = 2·S(m) − 3m (Bow Draw makalesi, Bölüm 5.5). Buradan

```
Δ(2m) = φ(m),        Δ(2m + 1) = ( φ(m) + φ(m + 1) − 1 ) / 2.
```

İkincisi için: Δ(2m + 1) = φ(m) + s(m + 1) − (J + 1)/2 ve φ(m + 1) = φ(m) + 2·s(m + 1) − J.

**Adım 2 (bakışım).** 0 ≤ m ≤ 2^J − 2 için φ(m) = φ(2^J − 2 − m). Çünkü 0 ≤ j ≤ 2^J − 1 için s(j) + s(2^J − 1 − j) = J'dir (ikili yazımda birler ile sıfırlar yer değiştirir) ve S(2^J − 1) = J·2^(J−1). m′ = 2^J − 2 − m ile S(m) = J·2^(J−1) − J·(m′ + 1) + S(m′) olur. Yerine konunca φ(m) = 2·S(m′) − J·m′ çıkar.

**Adım 3 (yarım sınır).** 0 ≤ x < 2^k için 2·S(x) ≤ k·(x + 1). k üzerinden tümevarım: k = 0'da S(0) = 0. x < 2^k ise varsayım yeter. 2^k ≤ x < 2^(k+1) ise S(x) = k·2^(k−1) + (x − 2^k + 1) + S(x − 2^k) ≤ k·2^(k−1) + (1 + k/2)·(x + 1 − 2^k). Bu, (k + 1)(x + 1)/2'den 2^k − (x + 1)/2 ≥ 0 kadar küçüktür.

**Adım 4 (öncesi eksi).** 1 ≤ m ≤ 2^(J−1) − 1 olsun ve k, m < 2^k olan en küçük sayı olsun, k ≤ J − 1 ve m ≥ 2^(k−1). Adım 3'e göre φ(m) ≤ k·(m + 1) − J·m = k − (J − k)·m. J − k ≥ 2 ise (J − k)·m ≥ 2^k > k. J − k = 1 ise k = J − 1 ≥ 4 ve m ≥ 2^(k−1) > k. İki durumda da φ(m) < 0. 2^(J−1) − 1 ≤ m ≤ 2^J − 3 için Adım 2 aynı sonucu verir. Demek ki 1 ≤ m ≤ 2^J − 3 için φ(m) < 0 ve φ(0) = φ(2^J − 2) = 0.

**Adım 5 (i).** Çift satır n = 2m: Δ = φ(m), 1 ≤ m ≤ 2^J − 3 için eksi, m = 2^J − 2'de, yani n = 2^(J+1) − 4 = 4^(a+1) − 4'te sıfır. Tek satır n = 2m + 1 < 4^(a+1) − 4: m ≤ 2^J − 3 olduğundan φ(m) ≤ 0 ve φ(m + 1) ≤ 0, dolayısıyla Δ ≤ −½, yani Δ < 0.

**Adım 6 (ii).** 0 ≤ x < 2^J için S(2^J + x) = J·2^(J−1) + (x + 1) + S(x) (baştaki 1 hanesi her sayıya bir ekler). Buradan φ<sub>J</sub>(2^J + x) = 2·S(x) − (J − 2)·x + 2 = φ<sub>J−2</sub>(x) + 2. Adım 1'deki iki eşitlikle çift ve tek satırlar için Δ<sub>a</sub>(2^(J+1) + n′) = Δ<sub>a−1</sub>(n′) + 2 çıkar. ∎

Sonuç: 4^(a+1) + n′ satırı 2^a'nın bir çözümüdür ⇔ −2 ≤ Δ<sub>a−1</sub>(n′) ≤ a − 3. Pencerenin sonu F.4'tedir (Teorem 15).

| a | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| α = 4^(a+1) − 4 | 60 | 252 | 1020 | 4092 | 16380 | 65532 | 262140 | 1048572 |
| ω | 75 | 329 | 1339 | 5435 | 21818 | 87353 | 349497 | 1398072 |
| çözüm sayısı | 12 | 11 | 7 | 15 | 21 | 27 | 46 | 56 |

### F.2 Asalların kareleri

p asal olsun. Orta hanelerin çarpımında p²'nin sayısı K(n) = ⌊E(n, p)/2⌋'dir, Δ(n) = E(n, p) − 2n ile K(n) = n ⇔ Δ(n) ∈ {0, 1}.

> **Teorem 13 (asal karesinin oku).** p ≥ 5 asal olsun ve
>
> α(p) = p⁵ + (2/3)·p⁴ + c₃·p³ + c₂·p² + c₁·p + c₀
>
> olsun. Katsayılar aşağıdaki tablodadır.
>
> (i) α(p) satırında çarpımdaki p² sayısı satır sayısına eşittir.
>
> (ii) α(p), çarpımdaki p² sayısının satır sayısına yetiştiği ilk satırdır: 1 ≤ n < α(p) için eksiktir.
>
> (iii) Başka çözüm yoktur. Yalnız p ≡ 5 (mod 36) iken α(p) + 1 de çözümdür. Sonraki bütün satırlarda fazladır.

| p | c₃ | c₂ | c₁ | c₀ | Δ(α − 1), Δ(α), Δ(α + 1), Δ(α + 2) |
|---|---|---|---|---|---|
| p ≡ 1 (mod 6) | 2/3 | 4/3 | 3/2 | −13/6 | −2, 0, 2, 4 |
| p ≡ 5 (mod 36) | 5/6 | 7/9 | 7/6 | −28/9 | −1, 0, 1, 2 |
| p ≡ 17 (mod 36) | 5/6 | 7/9 | 11/9 | −43/18 | −2, 0, 2, 4 |
| p ≡ 29 (mod 36) | 5/6 | 7/9 | 25/18 | −20/9 | −2, 0, 2, 4 |
| p ≡ 11 (mod 60) | 5/6 | 11/15 | 2/3 | −19/10 | −2, 1, 4, 7 |
| p ≡ 23 (mod 60) | 5/6 | 11/15 | 49/60 | −51/20 | −2, 0, 2, 4 |
| p ≡ 47 (mod 60) | 5/6 | 11/15 | 43/60 | −49/20 | −2, 0, 2, 4 |
| p ≡ 59 (mod 60) | 5/6 | 11/15 | 4/5 | −53/30 | −2, 1, 4, 7 |

Sınıflar 5 ve daha büyük bütün asalları kapsar: p ≡ 1 (mod 6), p ≡ 5 (mod 12) ise p'nin 36'ya göre kalanı 5, 17 ya da 29'dur, p ≡ 11 (mod 12) ise 60'a göre kalanı 11, 23, 47 ya da 59'dur.

İlk değerler: α(5) = 3668, α(7) = 18 710, α(11) = 172 015, α(13) = 392 041, α(17) = 1 479 875, α(19) = 2 568 060.

Kanıt iki parçadır: yolun biçimi (elle) ve okun çevresindeki dört satırın değeri (polinom sertifikası).

#### 2.1 Yolun biçimi

b ≥ 5 tek ve r = (b − 1)/2 olsun. κ(h), h'nin kendi üstüne katlanmasında b tabanında çıkan elde sayısı, G(m) = (κ(1) − 1) + … + (κ(m) − 1), Bow Draw makalesinin sayacıdır. G₂(m) = (κ(1) − 2) + … + (κ(m) − 2) = G(m) − m olsun. Makalenin Lemma 2'sinden Δ(2m) = 2·G₂(m) ve Δ(2m + 1) = G₂(m) + G₂(m + 1). Kısaltmalar: σ = (b³ + b² + b + 1)/2, μ = −2r² − 3r (G'nin en küçük değeri), m<sub>b</sub> = (b⁵ − 1)/2, m<sub>e</sub> = (r + 1)·b⁴ − 1.

> **Lemma 13.1.** (a) 1 ≤ m ≤ m<sub>b</sub> için G₂(m) < 0. (b) m<sub>b</sub> ≤ m ≤ m<sub>e</sub> arasında G₂ azalmaz. (c) G₂(m<sub>e</sub>) ≥ 2 ve m > m<sub>e</sub> için G₂(m) ≥ 1.

Satırlarla söylenirse: 1 ≤ n ≤ b⁵ − 1 için Δ(n) < 0, b⁵ − 1 ≤ n ≤ 2·m<sub>e</sub> arasında Δ azalmaz, n > 2·m<sub>e</sub> için Δ(n) ≥ 2.

*Kanıt.* Kullanılanlar: makalenin Lemma 3'ü (h = d·b^J + x için κ(h) = κ(x), d < r, κ(x) + 1, d > r, d = r ise κ(x) + 1 ya da κ(x), x > (b^J − 1)/2 olup olmadığına göre) ve b^J'lik bir blokta eldelerin toplamı A_J = J·b^J/2 − (b^J − 1)/(2(b − 1)) (asallık teoreminin kanıtı, Adım 1). Buradan üç haneli ve dört haneli bloklarda κ − 2 toplamı aynıdır: −σ. Üç haneli blokta κ − 1 toplamı b³ − σ'dır ve G(b³ − 1) = b³ − σ + 1 = r(b² − 1).

**Üç hane.** 1 ≤ x < b³ için G₂(x) < 0 ve G₂(x) ≥ μ − x. Makaleye göre x ≤ (b³ − 1)/2 iken G(x) ≤ 0, x > (b³ − 1)/2 iken G azalmaz ve G(x) ≤ r(b² − 1) < (b³ − 1)/2 < x.

**Dört hane.** y = d·b³ + x olsun (0 ≤ x < b³).

- d < r: G₂(y) = −d·σ + G₂(x) ≤ 0.
- d = r: G₂(y) = −r·σ + G(x) − x + max(0, x − (b³ − 1)/2). x ≤ (b³ − 1)/2 iken eksidir ve x = (b³ − 1)/2'de −r·σ + μ − (b³ − 1)/2 olur, x > (b³ − 1)/2 iken −r·σ + G(x) − (b³ − 1)/2 < 0.
- d = r + 1 + k: G₂(y) = −(r + 1)·σ + (b³ − 1)/2 + 1 + k·(b³ − σ) + G(x). Her blok b³ − σ > 0 ekler ve blok içinde G(x) ≤ G(b³ − 1). En büyük değer sondadır: G₂(b⁴ − 1) = 2 − σ < 0.

Demek ki 1 ≤ y < b⁴ için G₂(y) < 0 ve en küçük değer y = (b⁴ − 1)/2'de, −r·σ + μ − (b³ − 1)/2'dir.

**Beş hane.** m = d·b⁴ + y olsun (0 ≤ y < b⁴).

- d < r: G₂(m) = −d·σ + G₂(y) ≤ 0, m ≥ 1 için eksi.
- d = r ve y ≤ (b⁴ − 1)/2: G₂(m) = −r·σ + G₂(y) < 0. Bu, (a)'dır. En dip m<sub>b</sub>'dedir: M = −2r·σ + μ − (b³ − 1)/2.
- d = r ve y > (b⁴ − 1)/2: κ(m) = κ(y) + 1 ve 2y ≥ b⁴ olduğundan κ(y) ≥ 1. Her adımda κ(m) − 2 ≥ 0. Bu, (b)'dir. Sonda G₂(m<sub>e</sub>) = −(r + 1)·σ + (b⁴ + 3)/2 = Λ, Λ = (b⁵ − 3b⁴ + 7b − 5)/(4(b − 1)), b = 5'te 80.
- d > r: κ(m) = κ(y) + 1, dolayısıyla G₂(d·b⁴ + y) = G₂(d·b⁴ − 1) + G(y) − 1. Blok sonları artar ve G(y) ≥ μ, G₂(m) ≥ Λ + μ − 1.

**Altı ve daha çok hane.** J ≥ 5 ve m = d·b^J + y için Lemma 3'e göre κ(m) ≥ κ(y), b^J'lik her tam blokta κ − 2 toplamı en az A_J − 2·b^J ≥ 0'dır. J üzerinden tümevarımla G₂(m) ≥ P + M − 2. Burada P = G₂(b⁵ − 1) = b⁵/2 − (b⁴ + b³ + b² + b + 1)/2 + 2.

b = 5'te Λ + μ − 1 = 65 ve P + M − 2 = 784'tür. İkisi de b ile artar. Bu, (c)'dir. ∎

#### 2.2 Dört satır

*Polinom sertifikası (bilgisayar destekli).* Yöntem, Bow Draw makalesinin çift tabanlar için kullandığı yöntemdir. Bir sınıfta b = M·t + c yazılır, N = α(b), t'nin bir polinomudur. Eldelerin kapalı toplamındaki her tam kısım ⌊x/q⌋ (q = b, b², …) için bir F(t) polinomu aradeğerle bulunur ve 0 ≤ x − q·F ≤ q − 1 eşitsizliği, t yerine t + t₀ konduktan sonra bütün katsayıların eksi olmamasıyla, her t ≥ t₀ için kanıtlanır. Tam kısımlar yerine konunca E(N, b) − 2N, t'nin bir polinomu olur. Sabit olduğu ve değerinin tablodaki sayı olduğu görülür. Aynı iş N − 2, …, N + 2 için yinelenir. Eşlik sabit kalsın diye sınıflar gerekince ikiye bölünür (12t + 1, 12t + 7, 36t + 5, 36t + 17, 36t + 29, 60t + 11, 60t + 59, 120t + 23, 120t + 83, 120t + 47, 120t + 107). Her sınıfta 13 ya da 17 sertifika vardır. Sertifikaların başladığı yerden küçük tabanlar (sınıfa göre en çok b < 107) doğrudan hesaplandı. Yan satırlardaki sayılar orada tablodakinden biraz farklı olabilir (p = 7'de Δ(α − 1) = −1), ama Δ(α − 1) < 0 ≤ Δ(α) ≤ 1 ve Δ(α + 2) ≥ 2 hepsinde tutar. Asallık hiçbir yerde kullanılmaz: özdeşlikler sınıftaki her b için eldelerin sayısı olarak doğrudur. Program: `kareler_sertifika.py`, `kareler_sertifika_yan.py`.

#### 2.3 Teorem 13'ün kanıtı

Lemma 13.1'e göre Δ(n) ≥ 0 olan satırlar bir n* satırından sonraki bütün satırlardır. Δ, n*'dan sonra önce azalmadan büyür, sonra hep en az 2'dir. Sertifikalara göre Δ(α − 1) < 0 ≤ Δ(α) ≤ 1: demek ki n* = α. Bu (i) ve (ii)'dir. Δ(α + 2) ≥ 2 ve Δ azalmadığından α + 2'den sonra çözüm yoktur, α + 1 yalnız Δ(α + 1) ≤ 1 ise, yani p ≡ 5 (mod 36) iken çözümdür. ∎

Lemma 13.1 elledir. Bilgisayara bırakılan kısım sertifikalardır. Teorem, sınıflardaki her tek b ≥ 5 için eldelerin sayısı olarak da doğrudur.

### F.3 3'ün kuvvetleri

Taban 3'te bir hane 2 ise elde üretir, 1 ise geçirir, 0 ise söndürür. κ(h), h + h toplamındaki elde sayısı, V(x) = κ(0) + … + κ(x), G<sub>a</sub>(m) = (κ(1) − a) + … + (κ(m) − a) = V(m) − a·m. Δ(n) = E(n, 3) − a·n için Δ(2m) = 2·G<sub>a</sub>(m) ve Δ(2m + 1) = G<sub>a</sub>(m) + G<sub>a</sub>(m + 1). L = 2a.

> **Teorem 14 (3'ün kuvvetlerinin penceresi).** a ≥ 1 olsun. 1 ≤ n < 4·9^a − 3 için çarpımdaki 3^a sayısı n'den küçüktür. n = 4·9^a − 3'te tam n'dir ve E(n, 3) = a·n + (a − 1). Pencerenin başı α = 4·9^a − 3'tür.

a = 1'de formül 33'ü verir: 3'ün oku.

*Kanıt.* m₀ = 2·3^L − 2 olsun, α = 2·m₀ + 1. Gösterilecek olan: 1 ≤ m ≤ m₀ için G<sub>a</sub>(m) < 0, G<sub>a</sub>(m₀) = −1 ve G<sub>a</sub>(m₀ + 1) = a. O zaman α'dan önceki her satırda Δ < 0 ve Δ(α) = a − 1 olur.

**Araçlar.** (1) 3^k'lık blokta eldelerin toplamı A_k = k·3^k/2 − (3^k − 1)/4. Özellikle A_L − a·3^L = −(3^L − 1)/4 ve A<sub>L−1</sub> − a·3^(L−1) = −(3^L − 1)/4. (2) Blok kuralı: 0 ≤ x < 3^k için κ(3^k + x) = κ(x) + [x > (3^k − 1)/2] ve κ(2·3^k + x) = κ(x) + 1. (3) Yarım sınır: 0 ≤ x < 3^k için V(x) ≤ (k/2)·(x + 1). k üzerinden tümevarım. Baş hane 0, 1 ve 2 için (2) ile üç durum, her birinde sırasıyla en az (x + 1)/2, (3^(k−1) − x′)/2 ve 3^(k−1) − (x′ + 1)/2 kadar boşluk kalır. (4) Tümleyen: t₁(i), i'nin L haneli yazımında sondaki 1'lerin sayısı ise κ(i) + κ(3^L − 1 − i) = L − t₁(i). Tümleyende 2 ile 0 yer değiştirir, 1 yerinde kalır. Sondaki 1'lerin üstündeki her hanede iki sayıdan tam biri elde verir, sondaki 1'lerde hiçbiri vermez. (5) κ(i) + t₁(i), i'nin hane sayısını geçmez. (6) W(T) = Σ (κ(i) + t₁(i)), i = 0, …, T olsun, 0 ≤ T < 3^k için W(T) ≤ ((k + 1)/2)·(T + 1). Tümevarım, (3) gibi.

**Adım 1 (L haneli sayılar).** 1 ≤ x < 3^L için G<sub>a</sub>(x) < 0. x < 3^(L−1) ise (3)'ten G<sub>a</sub>(x) ≤ a − ½ − x/2, x ≥ 2a için eksi, x < 2a ise bütün terimler κ(h) − a ≤ 0 ve ilki −a'dır. x = 3^(L−1) + x′ ise G<sub>a</sub>(x) = −(3^L − 1)/4 + G<sub>a</sub>(x′) + max(0, x′ − (3^(L−1) − 1)/2) ≤ −(3^L − 1)/4 + a − ½ < 0. x = 2·3^(L−1) + x′ ise G<sub>a</sub>(x) = −3^(L−1) + G<sub>a</sub>(x′) + x′ + 1 ≤ −3^(L−1)/2 + a < 0.

**Adım 2 (baş hane 1, alt yarı).** 0 ≤ x ≤ (3^L − 1)/2 için G<sub>a</sub>(3^L + x) = −(3^L − 1)/4 + G<sub>a</sub>(x) < 0.

**Adım 3 (baş hane 1, üst yarı).** G<sub>a</sub>(2·3^L − 1) = a'dır. (3^L − 1)/2 < x ≤ 3^L − 2 ve T = 3^L − 2 − x için, (2) ve (4) ile sondan geriye sayınca

```
G<sub>a</sub>(3^L + x) = −1 − (a + 1)·T + W(T).
```

T = 0'da, yani m = m₀'da değer −1'dir. T < 3^(a+1) ise (5)'e göre W(T) ≤ (a + 1)·T. T ≥ 3^(a+1) ise (6)'dan W(T) ≤ (a + ½)·(T + 1) ≤ (a + 1)·T. Her durumda G<sub>a</sub>(3^L + x) ≤ −1. ∎

Pencerenin sonu F.4'tedir (Teorem 15).

### F.4 Pencerelerin sonu

q, 2 ya da 3 olsun ve Δ<sub>a</sub>(n) = E(n, q) − a·n, Δ<sub>0</sub>(n) = E(n, q). Çözümler 0 ≤ Δ<sub>a</sub>(n) ≤ a − 1 olan satırlardır. Pencerenin sonu ω<sub>a</sub>, Δ<sub>a</sub>(n) ≤ a − 1 olan son satırdır. Kaydırma boyu B<sub>a</sub>, q = 2 için 4^(a+1), q = 3 için 4·9^a'dır. Bir c tam sayısı için L<sub>a</sub>(c), Δ<sub>a</sub>(n) ≤ c olan son satırdır.

> **Teorem 15 (pencerenin sonu).** q = 2 ya da 3 ve a ≥ 1 olsun.
>
> (i) İç içe yapı. Δ<sub>a</sub>(B<sub>a</sub> + n′) = Δ<sub>a−1</sub>(n′) + 2. Aralık: q = 2'de 0 ≤ n′ ≤ 4^(a+1) − 2, q = 3'te 0 ≤ n′ ≤ 2·9^a − 2.
>
> (ii) Kuyruk. q = 2'de n ≥ 2·4^(a+1) − 1 için Δ<sub>a</sub>(n) ≥ 2·4^a. q = 3'te n ≥ 6·9^a − 1 için Δ<sub>a</sub>(n) ≥ 2a + 2. Eşitlik n = 9^(a+1) − 1'dedir.
>
> (iii) Zincir. a ≥ 2 ve c ≤ a olsun, Δ<sub>a−1</sub>'in c − 2'yi geçmeyen bir satırı bulunsun. O zaman L<sub>a</sub>(c) = B<sub>a</sub> + L<sub>a−1</sub>(c − 2).
>
> (iv) Son. b, q = 2'de 4^i ≥ a + 2, q = 3'te 3·9^i ≥ 2a + 5 olan en küçük i olsun. O zaman
>
> ω<sub>a</sub> = B<sub>a</sub> + B<sub>a−1</sub> + … + B<sub>b+1</sub> + L<sub>b</sub>(2b − a − 1).
>
> Buradan q = 2'de |ω<sub>a</sub> − 4^(a+2)/3| < (64/3)·(a + 2) ve q = 3'te |ω<sub>a</sub> − 9^(a+1)/2| < (27/2)·(2a + 5). Özellikle ω<sub>a</sub>/4^(a+1), 4/3'e (q = 2) ve ω<sub>a</sub>/3^(2a+1), 3/2'ye (q = 3) gider.

Son terim küçük bir sayımdır: L<sub>b</sub>(2b − a − 1), q = 2'de 2·4^(b+1)'den, q = 3'te 6·9^b'den küçüktür ve 4^b < 4(a + 2), 9^b < 3(2a + 5). Pencerenin boyunun başına oranı 2'nin kuvvetlerinde 1/3'e, 3'ün kuvvetlerinde 1/8'e gider.

#### 4.1 Kanıt

**(i).** q = 2: Teorem 12 (ii)'dir. Adım 6'daki hesap a = 1 için de geçerlidir (φ<sub>1</sub>(m) = 2·S(m) − m = E(2m, 2)). q = 3: L = 2a olsun. Teorem 14'ün kanıtındaki blok kuralına göre 0 ≤ y < 3^L için κ(2·3^L + y) = κ(y) + 1'dir ve Adım 3'e göre G<sub>a</sub>(2·3^L − 1) = a. O hâlde

```
G_a(2·3^L + y) = a + (κ(0) + 1 − a) + … + (κ(y) + 1 − a) = G_(a−1)(y) + 1.
```

Δ(2m) = 2·G(m) ve Δ(2m + 1) = G(m) + G(m + 1) eşitlikleriyle çift ve tek satırlar için Δ<sub>a</sub>(4·9^a + n′) = Δ<sub>a−1</sub>(n′) + 2 çıkar. Tek satırda y + 1 < 3^L gerekir, n′ ≤ 2·9^a − 2 bunu sağlar.

**(ii), q = 2.** φ<sub>J</sub>(m) = 2·S(m) − J·m olsun (J herhangi bir tam sayı). 2^K ≤ m < 2^(K+1) ve m = 2^K + x ise, Adım 6'daki hesapla,

```
φ_J(m) = (K − J)·2^K + 2 + φ_(J−2)(x).
```

J ≤ 1 iken φ<sub>J</sub>(m) ≥ 2·S(m) − m ≥ m ≥ 0. Her m için φ<sub>J</sub>(m) ≥ −2^J olduğu J üzerinden tümevarımla görülür: K ≤ J − 1 iken (J − K)·2^K ≤ 2^(J−1) olduğundan φ<sub>J</sub>(m) ≥ −2^(J−1) + 2 − 2^(J−2), K ≥ J iken φ<sub>J</sub>(m) ≥ 2 − 2^(J−2). Şimdi J = 2a + 1 ve m ≥ 2^(J+1) olsun: K ≥ J + 1 ve φ<sub>J</sub>(m) ≥ 2^(J+1) + 2 − 2^(J−2) > 2^J. Ayrıca φ<sub>J</sub>(2^(J+1) − 1) = 2^(J+1) + J. Dolayısıyla n ≥ 2^(J+2) − 1 = 2·4^(a+1) − 1 olan çift ve tek satırlarda Δ<sub>a</sub>(n) ≥ 2^J = 2·4^a.

**(ii), q = 3.** V(x) = κ(0) + … + κ(x) ve c<sub>k</sub> = (3^k − 1)/2 (k tane 1'le yazılan sayı) olsun.

> **Lemma 15.1 (alt sınır).** k ≥ 1 ve 3^(k−1) ≤ x < 3^k olsun. O zaman 2·V(x) ≥ (k − 2)·x + k + max(0, x − c<sub>k</sub>). x = c<sub>k</sub>'de eşitlik vardır.

*Kanıt.* k üzerinden tümevarım. k = 1: V(1) = 0 ve V(2) = 1. k ≥ 2 olsun ve x = d·3^(k−1) + x′ yazılsın (d = 1 ya da 2, 0 ≤ x′ < 3^(k−1)). x′ ≥ 1 ise j onun hane sayısıdır ve tümevarım varsayımı 2·V(x′) ≥ (j − 2)·x′ + j + max(0, x′ − c<sub>j</sub>) verir, V(0) = 0. Blok toplamı için 4·A<sub>k−1</sub> = (2k − 3)·3^(k−1) + 1.

d = 1 iken V(x) = A<sub>k−1</sub> + V(x′) + max(0, x′ − c<sub>k−1</sub>) ve x − c<sub>k</sub> = x′ − c<sub>k−1</sub>. Gösterilecek olan şuna iner:

```
c_(k−1) + 1 + 2·V(x′) + max(0, x′ − c_(k−1)) ≥ (k − 2)·x′ + k.
```

x′ = 0 iken c<sub>k−1</sub> + 1 ≥ k'dir. j = k − 1 iken varsayım konunca c<sub>k−1</sub> + 2·max(0, x′ − c<sub>k−1</sub>) ≥ x′ kalır. Doğrudur. j = k − 2 iken 3·c<sub>k−2</sub> + max(0, x′ − c<sub>k−2</sub>) ≥ 2·x′ kalır. X′ ≤ 2·c<sub>k−2</sub> olduğundan doğrudur. j ≤ k − 3 iken c<sub>k−1</sub> + 1 ≥ (k − j)·(x′ + 1) kalır. X′ + 1 ≤ 3^j ve i = k − 1 − j ≥ 2 için 3^i ≥ 2i + 2 olduğundan doğrudur.

d = 2 iken V(x) = (k − 1)·3^(k−1) + V(x′) + x′ + 1 ve x − c<sub>k</sub> = c<sub>k−1</sub> + 1 + x′. Gösterilecek olan şuna iner:

```
3·(c_(k−1) + 1) + 2·V(x′) ≥ (k − 3)·x′ + k.
```

Varsayım konunca 3·(c<sub>k−1</sub> + 1) ≥ (k − 1 − j)·x′ + (k − j) kalır. X′ < 3^j olduğundan sağ taraf en çok (k − 1 − j)·3^j + 1'dir ve sol taraf (3/2)·(3^(k−1) + 1)'dir.

Eşitlik: x = c<sub>k</sub> için d = 1 ve x′ = c<sub>k−1</sub>, j = k − 1 durumunda her adım eşitliktir. ∎

m ≥ 3^(2a+1) ise m'nin hane sayısı k ≥ 2a + 2'dir ve lemmadan G<sub>a</sub>(m) = V(m) − a·m ≥ ((k − 2)/2 − a)·m + k/2 ≥ a + 1. O hâlde n ≥ 6·9^a olan çift ve tek satırlarda Δ<sub>a</sub>(n) ≥ 2a + 2. n = 6·9^a − 1'de Δ<sub>a</sub>(n) = G<sub>a</sub>(3^(L+1) − 1) + G<sub>a</sub>(3^(L+1)). İlk terim (i)'den 3^L − (3^L − 1)/4 + a'dır. Eşitlik m = c<sub>2a+2</sub>'de, yani n = 9^(a+1) − 1'dedir.

**(iii).** c ≤ a olduğundan (ii)'ye göre kuyruktaki satırlarda Δ<sub>a</sub>(n) > c. Kuyruk, iç içe aralığın bittiği yerde başlar: q = 2'de B<sub>a</sub> + 4^(a+1) − 1, q = 3'te B<sub>a</sub> + 2·9^a − 1. İç içe aralıkta Δ<sub>a</sub>(B<sub>a</sub> + n′) ≤ c ⇔ Δ<sub>a−1</sub>(n′) ≤ c − 2. Böyle bir n′ varsa sonuncusu L<sub>a−1</sub>(c − 2)'dir, (ii), a − 1 düzeyinde, onun a − 1 düzeyinin kuyruğundan önce olduğunu söyler ve o kuyruk iç içe aralığın içinde başlar (2·4^a − 1 < 4^(a+1) − 1, 6·9^(a−1) − 1 < 2·9^a − 1). ∎

**(iv).** a = 1'de b = 1'dir ve söylenen ω<sub>1</sub> = L<sub>1</sub>(0)'dır. a ≥ 2 olsun, 1 ≤ b ≤ a − 1. i = a − 1, a − 2, …, b için sırayla (iii) uygulanır: i + 1 düzeyindeki eşik 2(i + 1) − a − 1'dir ve i + 1'i geçmez, i düzeyinde 2i − a − 1'i geçmeyen bir satır gerekir. Tanık satırlar:

```
q = 2:  Δ_i(2·(4^i − 1)) = φ_(2i+1)(4^i − 1) = 2i + 1 − 4^i
q = 3:  Δ_i(3^(2i+1) − 1) = 2·G_i(c_(2i+1)) = 2i + 1 − (3^(2i+1) − 1)/2
```

İlki 4^i ≥ a + 2 iken, ikincisi 3·9^i ≥ 2a + 5 iken 2i − a − 1'i geçmez. İkisi de i ≥ b için sağlanır. Zincir b düzeyinde durur ve formül çıkar. L<sub>b</sub>(2b − a − 1) vardır, eksi değildir ve (ii)'ye göre q = 2'de 2·4^(b+1)'den, q = 3'te 6·9^b'den küçüktür. Toplamlar: 4^(b+2) + … + 4^(a+1) = (4^(a+2) − 4^(b+2))/3 ve 4·9^(b+1) + … + 4·9^a = (9^(a+1) − 9^(b+1))/2. Demek ki

```
q = 2:  −(16/3)·4^b ≤ ω_a − 4^(a+2)/3 < (8/3)·4^b
q = 3:  −(9/2)·9^b  ≤ ω_a − 9^(a+1)/2 < (3/2)·9^b
```

b'nin en küçük oluşundan 4^b < 4(a + 2) ve 9^b < 3(2a + 5). ∎

#### 4.2 Değerler

| a | 2^a: b | eşik | son terim | ω | 3^a: b | eşik | son terim | ω |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 12 | 12 | 1 | 0 | 33 | 33 |
| 2 | 1 | −1 | 11 | 75 | 1 | −1 | 32 | 356 |
| 3 | 2 | 0 | 73 | 329 | 1 | −2 | 32 | 3272 |
| 4 | 2 | −1 | 59 | 1339 | 1 | −3 | 31 | 29515 |
| 5 | 2 | −2 | 59 | 5435 | 1 | −4 | 30 | 265710 |
| 6 | 2 | −3 | 58 | 21818 | 1 | −5 | 29 | 2391473 |
| 7 | 2 | −4 | 57 | 87353 | 1 | −6 | 28 | 21523348 |
| 8 | 2 | −5 | 57 | 349497 | 1 | −7 | 27 | 193710231 |
| 9 | 2 | −6 | 56 | 1398072 | 1 | −8 | 27 | 1743392187 |
| 10 | 2 | −7 | 55 | 5592375 | 1 | −9 | 26 | 15690529790 |

2'de a ≤ 10 ve 3'te a ≤ 7 için bu değerler doğrudan sayımla aynıdır, 3'te a = 8, 9, 10 zincirden gelir. Zincir büyük a için de sonu küçük bir sayımla verir: 2^60'ın penceresinin sonu 37 basamaklı bir sayıdır ve hesabı b = 3 düzeyinde 511 satırlık bir sayımdır. Son terim için kapalı bir biçim vermiyorum.

### F.5 Açık kalanlar ve gözlemler

**5 ve daha büyük asalların küpleri ve üstü.** Bu belgeden sonra ayrı bir bölümde ele alındı: Ek G (her tek taban ve her kuvvet için tek yineleme, pencerenin yeri, küplerin formülü). 125 için 9 çözüm (91 848 … 91 856), 625 için 10 çözüm, 343 için iki çözüm (916 972 ve 916 973) vardır.

**Zincirin son terimi.** L<sub>b</sub>(2b − a − 1) için kapalı biçim yok. Her a için sonlu bir sayımdır.

## Ek G. Genel kuvvet: Teorem 16-23

### G.1 Yazım

b tek bir taban, r = (b − 1)/2. c<sub>J</sub> = (b^J − 1)/2, b tabanında J tane r ile yazılan sayıdır. κ(h), h + h toplamında b tabanında çıkan elde sayısı, V(m) = κ(0) + κ(1) + … + κ(m). τ<sub>J</sub> = (b^J − 1)/(2(b − 1)) ve A<sub>J</sub> = J·b^J/2 − τ<sub>J</sub>, A<sub>J</sub>, b^J'lik bir blokta eldelerin toplamıdır. t<sub>r</sub>(h), h'nin sonundaki r hanelerinin sayısıdır.

a bir tam sayı olsun. G<sub>a</sub>(m) = V(m) − a·m ve Δ<sub>a</sub>(n) = E(n, b) − a·n. Bow Draw makalesinin Lemma 2'sinden Δ<sub>a</sub>(2m) = 2·G<sub>a</sub>(m) ve Δ<sub>a</sub>(2m + 1) = G<sub>a</sub>(m) + G<sub>a</sub>(m + 1). Orta hanelerin çarpımında b^a'nın sayısı K(n) = ⌊E(n, b)/a⌋'dir. Bir n satırı **çözümdür** ⇔ K(n) = n ⇔ 0 ≤ Δ<sub>a</sub>(n) ≤ a − 1. **İlk yetişme satırı** n₀, Δ<sub>a</sub>(n) ≥ 0 olan ilk satırdır: sayının satır sayısına ilk yetiştiği yer.

Aşağıdaki her şey b'nin asal olmasını kullanmaz. Her tek taban için eldelerin sayısı olarak doğrudur. b asalsa K(n), çarpımdaki p^a sayısıdır.

### G.2 Tek yineleme

> **Teorem 16 (tek yineleme).** b tek, J ≥ 0, d bir hane (0 ≤ d ≤ b − 1) ve 0 ≤ y < b^J olsun. O zaman
>
> V(d·b^J + y) = d·A<sub>J</sub> + [d > r]·(c<sub>J</sub> + (d − r − 1)·b^J) + V(y) + ek,
>
> ek: d < r ise 0, d = r ise max(0, y − c<sub>J</sub>), d > r ise y + 1.

*Kanıt.* Makalenin Lemma 3'ü: κ(d·b^J + y), d < r ise κ(y), d > r ise κ(y) + 1, d = r ise y > c<sub>J</sub> olup olmadığına göre κ(y) + 1 ya da κ(y). Baş hanesi d′ < d olan tam bloklarda toplam, d′ < r için A<sub>J</sub>, d′ = r için A<sub>J</sub> + c<sub>J</sub> (c<sub>J</sub>'den büyük c<sub>J</sub> sayı vardır), d′ > r için A<sub>J</sub> + b^J'dir. Son, yarım blokta toplam V(y) + ek'tir. ∎

Kuvvet bu yinelemeye yalnız −a·m olarak girer. B<sub>J</sub>(a) = A<sub>J</sub> − a·b^J yazılırsa:

```
d < r:               G_a(d·b^J + y) = d·B_J(a) + G_a(y)
d = r, y ≤ c_J:      G_a(r·b^J + y) = r·B_J(a) + G_a(y)
d = r, y > c_J:      G_a(r·b^J + y) = r·B_J(a) − c_J + G_(a−1)(y)
d > r:               G_a(d·b^J + y) = d·B_J(a) + c_J + (d − r − 1)·b^J + 1 + G_(a−1)(y)
```

Okunuşu: bir hanenin eldesi kesinleşince (d > r, ya da d = r ve üst yarı) kalan yol bir alt kuvvetin yoludur. b^a'nın yolu, b^a ve b^(a−1) yollarının kaydırılmış kopyalarından örülür. Teorem 12 (ii) ve Teorem 15 (i) bunun 2 ve 3 için özel durumlarıdır.

### G.3 İki sınır

> **Lemma 16.1 (yarım sınır).** 0 ≤ x < b^k için 2·V(x) ≤ k·(x + 1).

*Kanıt.* k üzerinden tümevarım, x = d·P + x′, P = b^(k−1), 0 ≤ x′ < P. Teorem 16 ve 2·A<sub>k−1</sub> = (k − 1)·P − 2τ<sub>k−1</sub> kullanılır. Varsayım 2·V(x′) ≤ (k − 1)(x′ + 1). d < r: 2·V(x) ≤ (k − 1)(x + 1). d = r: fazladan 2·max(0, x′ − c<sub>k−1</sub>) gelir, x + 1'i geçmez. d > r: gösterilecek olan P·(d − b) + x′ − 2d·τ<sub>k−1</sub> ≤ 0'a iner, d ≤ b − 1 ve x′ < P olduğundan doğrudur. ∎

> **Lemma 16.2 (alt sınır).** k ≥ 1 ve b^(k−1) ≤ x < b^k olsun. O zaman 2·V(x) ≥ (k − 2)·x + k + max(0, x − c<sub>k</sub>).

*Kanıt.* Lemma 15.1'in kanıtının her tek tabana yazılışı. k = 1: V(d) = max(0, d − r). k ≥ 2, x = d·P + x′, P = b^(k−1), c = c<sub>k−1</sub>, Q = P − 2τ<sub>k−1</sub>. Kullanılan üç olgu: Q − 1 = 2(b − 2)·τ<sub>k−1</sub> ≥ c, Q ≥ (P + 1)/2, τ<sub>k−1</sub> = b·τ<sub>k−2</sub> + 1/2. x′ ≥ 1 ise j onun hane sayısıdır.

1 ≤ d ≤ r iken gösterilecek olan şuna iner (d = r'de sol tarafa bir max(0, x′ − c) daha eklenir):

```
d·Q + 2·V(x′) ≥ (k − 2)·x′ + k.
```

x′ = 0: Q ≥ k. j = k − 1: varsayım konunca Q − 1 + max(0, x′ − c) ≥ x′ kalır (d = r'de max iki kez), Q − 1 ≥ c'den doğrudur. j = k − 2: Q − 2 + max(0, x′ − c<sub>k−2</sub>) ≥ 2·x′ kalır, Q − 2 = 2b(b − 2)·τ<sub>k−2</sub> + b − 3 ≥ 3·c<sub>k−2</sub> ve x′ ≤ 2·c<sub>k−2</sub> olduğundan doğrudur. j ≤ k − 3: Q ≥ (k − j)(x′ + 1) kalır. X′ + 1 ≤ b^j ve i = k − 1 − j ≥ 2 için b^i ≥ 2i + 2.

d > r iken gösterilecek olan şuna iner:

```
d·Q + (d − r − 2)·P + 3c + 2 + 2·V(x′) ≥ (k − 3)·x′ + k.
```

d·Q + (d − r − 2)·P ≥ (r + 1)·Q − P ≥ 0'dır. Kalan 3c + 2 + 2·V(x′) ≥ (k − 3)·x′ + k, varsayımla ve x′ < b^j ile sağlanır. ∎

### G.4 Pencerenin yeri

> **Teorem 17 (pencerenin yeri).** b tek ve a ≥ 1 olsun.
>
> (i) b ≥ 3: 1 ≤ n ≤ b^(2a+1) − 1 için Δ<sub>a</sub>(n) < 0.
>
> (ii) b ≥ 3: n ≥ 2·b^(2a+1) için Δ<sub>a</sub>(n) ≥ 2a + 2. b ≥ 5: n ≥ (b + 1)·b^(2a) için Δ<sub>a</sub>(n) ≥ a.
>
> (iii) Kayma. b^(2a) + 1 ≤ n′ ≤ 2·b^(2a) − 2 için Δ<sub>a</sub>((b − 1)·b^(2a) + n′) = Δ<sub>a−1</sub>(n′) − (3/2)·(b^(2a) − 1).
>
> Dolayısıyla b ≥ 5 iken b^a'nın bütün çözümleri ve ilk yetişme satırı b^(2a+1) ≤ n ≤ (b + 1)·b^(2a) aralığındadır: baş hanesi r olan bloğun üst yarısı. Orada b^a'nın yolu, b^(a−1)'in yolunun (b − 1)·b^(2a) satır kaydırılmış ve (3/2)(b^(2a) − 1) indirilmiş kopyasıdır.

Yani b^a'nın penceresi, b^(a−1)'in yolunun (3/2)(b^(2a) − 1) yüksekliğinden geçtiği yerdir. b = 3'te pencere bir sonraki bloğa taşar (Teorem 14 ve 15).

*Kanıt.* (i) Önce 1 ≤ y < b^(2a) için G<sub>a</sub>(y) < 0. P = b^(2a−1), y = d·P + y′ olsun. Lemma 16.1'den (k = 2a − 1) G<sub>a</sub>(y′) ≤ a − 1/2 − y′/2, B<sub>2a−1</sub>(a) = −P/2 − τ<sub>2a−1</sub>. d = 0: y′ ≥ 2a ise eksi, 1 ≤ y′ < 2a ise her terim κ(h) − a ≤ 0 ve ilki −a. 1 ≤ d < r: en çok B<sub>2a−1</sub>(a) + a − 1/2 < 0. d = r: max(0, y′ − c<sub>2a−1</sub>) ≤ y′/2 olduğundan yine eksi. d > r: G<sub>a−1</sub>(y′) = G<sub>a</sub>(y′) + y′ ≤ a − 1 + P/2 konunca toplam en çok P·(d/2 − r) − d·τ<sub>2a−1</sub> + a − 1/2 < 0. Şimdi 1 ≤ m ≤ c<sub>2a+1</sub> ve m = d·b^(2a) + y ise d ≤ r'dir, d = r iken y ≤ c<sub>2a</sub>'dır ve B<sub>2a</sub>(a) = −τ<sub>2a</sub> olduğundan G<sub>a</sub>(m) = −d·τ<sub>2a</sub> + G<sub>a</sub>(y) < 0. Satırlara çevrilince (i) çıkar.

(ii) m ≥ b^(2a+1) ise hane sayısı k ≥ 2a + 2'dir ve Lemma 16.2'den G<sub>a</sub>(m) ≥ ((k − 2)/2 − a)·m + k/2 ≥ a + 1. b ≥ 5 ve m = d·b^(2a) + y, d ≥ r + 1 olsun. Yinelemeden G<sub>a</sub>(m) = Λ(d) + 1 + G<sub>a−1</sub>(y), Λ(d) = −d·τ<sub>2a</sub> + c<sub>2a</sub> + (d − r − 1)·b^(2a), d ile artar ve Λ(r + 1) = (b^(2a) − 1)(b − 3)/(4(b − 1)). Lemma 16.2, a − 1 düzeyinde, y < b^(2a) için G<sub>a−1</sub>(y) > −b^(2a−1)/2 verir. Toplam en az (b^(2a−1)·(b² − 5b + 2) − b + 3)/(4(b − 1)) + 1'dir, b ≥ 5 için a/2'den büyüktür.

(iii) Yinelemenin üçüncü satırı, J = 2a: r·B<sub>2a</sub>(a) − c<sub>2a</sub> = −(3/4)(b^(2a) − 1). ∎

### G.5 Varlık ve atlama

> **Teorem 18 (varlık).** b tek, a ≥ 1 ve n₀, b^a'nın ilk yetişme satırı olsun.
>
> (i) a tekse n₀ bir çözümdür: b^a'nın en az bir çözümü vardır ve ilk çözüm, sayının satır sayısına ilk yetiştiği satırdır.
>
> (ii) a çiftse ya n₀ bir çözümdür ya da eldeler a·n − 1'den a·n + a'ya atlar: Δ<sub>a</sub>(n₀ − 1) = −1 ve Δ<sub>a</sub>(n₀) = a. Atlama yalnız 2a + 1 hanenin hepsinde elde çıkan bir sayıda olur.
>
> (iii) Atlama olur: b ≡ 911 (mod 2520) olan her tabanda a = 4 için Δ<sub>4</sub>(n₀ − 1) = −1 ve Δ<sub>4</sub>(n₀) = 4. 911 asaldır ve 911⁴'ün hiç çözümü yoktur.

*Kanıt.* Teorem 17'ye göre b^(2a+1) ≤ n₀ ≤ 2·b^(2a+1). Ardışık satırlarda fark çift çift gelir: Δ(2m + 1) − Δ(2m) = Δ(2m + 2) − Δ(2m + 1) = s, s = κ(m + 1) − a. n₀'a çıkan adımda s > 0'dır, m + 1 = b^(2a+1) olamaz (κ = 0), demek ki m + 1'in en çok 2a + 1 hanesi vardır ve s ≤ a + 1. n₀ = 2m + 1 ise Δ(2m) çifttir ve eksidir, en çok −2, Δ(n₀) ≤ a − 1. n₀ = 2m + 2 ise Δ(2m + 1) ≤ −1 ve Δ(n₀) ≤ a, Δ(n₀) çifttir. a tekse Δ(n₀) ≤ a − 1. a çiftse Δ(n₀) = a ancak Δ(2m + 1) = −1 ve s = a + 1 iken olur. Bu (i) ve (ii)'dir.

(iii) Sınıftaki ilk yetişme satırı N(b), b'nin dokuzuncu dereceden bir polinomudur, Δ<sub>4</sub>(N − 1) = −1 ve Δ<sub>4</sub>(N) = 4 olduğu polinom sertifikasıyla, sınıftaki her b için kanıtlıdır (bilgisayar destekli; `genel_sertifika.py`). 911⁴'ün başka çözümü olmadığı kesin hesapladır: Teorem 17'nin aralığındaki bütün satırlar blok aralıklarıyla elendi (`genel.py`) ve geçişin çevresi bağımsız bir kapalı toplamla ayrıca sayıldı. ∎

Dördüncü kuvveti çözümsüz olan tabanlar tam bu sınıftır (Teorem 23 (iii)), 30 001'e kadar 12 taban vardır, asal olanları 911, 26 111 ve 28 631'dir. Altıncı kuvvette çözümsüz en küçük taban 1031'dir (asal), 30 001'e kadar yedi taban. Tam liste 30 sınıftır (Teorem 23). Karelerde (Teorem 13) ve 30 001'e kadar sekizinci kuvvetlerde atlama yoktur.

Her asalın bir oku vardır. Her asal kuvvetinin yoktur.

### G.6 İki hane

> **Teorem 19 (iki hane özdeşliği).** b tek, h ≥ 0 ve 0 ≤ z < b² olsun. O zaman κ(b²·h + z) = κ(z) + κ(h) + [z > c₂]·t<sub>r</sub>(h). Buradan, m ≥ 1 ve U(m) = t<sub>r</sub>(0) + … + t<sub>r</sub>(m) ile,
>
> G<sub>a</sub>(b²·m + z) = b²·G<sub>a−1</sub>(m − 1) + R,
>
> R = −(a − 1)·b² + c₂·(U(m − 1) − m/(b − 1)) + (z + 1)·κ(m) + G<sub>a</sub>(z) + max(0, z − c₂)·t<sub>r</sub>(m).
>
> m < b^(2a−1) iken |R| < (2,5·a + 1)·b².

*Kanıt.* Alttaki iki hane κ(z) elde verir ve üçüncü haneye, z > c₂ ise, bir elde taşır. Taşınan elde h + h + 1 toplamında sondaki r hanelerinin her birinde bir elde çıkarır (2r + 1 = b), r olmayan ilk hanede durum eldesiz toplamdakiyle aynıdır. Bu, hane özdeşliğidir. Bloklar üstünden toplanınca yol özdeşliği çıkar, b²'lik bir blokta eldelerin toplamı A₂ = b² − (b + 1)/2'dir ve c₂/(b − 1) = (b + 1)/2. R'nin sınırı: U(m − 1), her j için c<sub>j</sub>'ye b^j'ye göre denk sayıların sayısının toplamıdır ve m/(b − 1)'den farkı a + 1/2'den küçüktür. Öteki terimler κ(m) ≤ 2a − 1 ve −a·b² < G<sub>a</sub>(z) < b² ile sınırlanır. ∎

Okunuşu: kuvvet bir artınca yol b² kat büyür ve satırlar iki hane kayar. G<sub>a−1</sub>(m − 1) ≥ 2,5·a + 1 ise b²·m'den b²·m + b² − 1'e bütün sayılarda G<sub>a</sub> artıdır, G<sub>a−1</sub>(m − 1) ≤ −(2,5·a + 1) ise hepsinde eksidir. b^a'nın geçişi, b^(a−1)'in yolunun sıfıra bu kadar yakın olduğu yerin b² katındadır.

**İki hane yasası (SAYIM).** n₀(b^a) = b²·n₀(b^(a−1)) + Q<sub>a</sub>(b) yazılırsa, 1001 ≤ b ≤ 30 001 ve 2 ≤ a ≤ 9 için 2,2·b² < Q<sub>a</sub>(b) < 2,2·a·b². Üst üç katsayı her a'da aynıdır:

```
n₀(b^a) = b^(2a+1) + (2/3)·b^(2a) + ((3 + ε)/6)·b^(2a−1) + … ,   ε = b mod 3.
```

**Kalıtım.** (a ≤ 6 için kanıtlı: Teorem 23 (iv).) İlk yetişme satırı, b'nin sınıfına göre, 2a + 1'inci dereceden bir polinomdur. Bu polinomun b^(2a+1), …, b³ katsayıları, bir önceki kuvvetin polinomunun b^(2a−1), …, b katsayılarının aynısıdır. Her kuvvet altına üç yeni katsayı (b², b, 1) ekler ve sınıfı inceltir. Teorem 23'ün kapsadığı her kuvvette bütün sınıflarda böyledir.

| a | sınıf sayısı (b ≡ ±1 mod 6) | modüller | en küçük ortak kat |
|---|---|---|---|
| 1 | 2 | 6 | 6 |
| 2 | 9 | 6, 36, 60 | 180 |
| 3 | 42 | 36, 60, 108, 120, 180, 420, 1260 | 7560 |
| 4 | 188 | 36, 60, 108, …, 5880, 6300 (17 modül) | 1 587 600 |

Formül bir sayı değildir, bir sabit de değildir: her kuvvette iki hane daha üreten bir yöntemdir.

### G.7 Küpler

> **Teorem 20 (küpün oku).** b ≡ ±1 (mod 6), b ≥ 5 olsun ve N(b) = b⁷ + (2/3)·b⁶ + c₅·b⁵ + c₄·b⁴ + c₃·b³ + c₂·b² + c₁·b + c₀, katsayılar aşağıdaki tablodan (42 sınıf. Sınıf, b'nin modüle göre kalanıdır). O zaman N(b) satırı b³'ün bir çözümüdür ve bir önceki satırda sayı eksiktir.

Durum: **KANIT**, bilgisayar destekli (her sınıfta Δ<sub>3</sub>(N − 1) < 0 ≤ Δ<sub>3</sub>(N) ≤ 2, 48 polinom sertifikası, hepsi geçti). N(b)'nin ilk çözüm olduğu da **KANIT**, bilgisayar destekli: Teorem 23 (ii), bütün sınıf için kesin hesap. Küplerde yol tekdüze artmadığından Lemma 13.1'in yolu burada yetmiyor. Kanıt taramayı sınıfın bütünü için yürütür.

| kalan | modül | b⁵ | b⁴ | b³ | b² | b | 1 | Δ önce, Δ |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 5/2 | −19/9 | −2, 0 |
| 13 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 41/18 | −26/9 | −1, 0 |
| 25 | 36 | 2/3 | 4/3 | 3/2 | 13/9 | 7/3 | −41/18 | −2, 0 |
| 7 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 83/60 | −49/20 | −2, 0 |
| 19 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 22/15 | −43/30 | −1, 2 |
| 31 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 4/3 | −19/10 | −2, 1 |
| 43 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 89/60 | −51/20 | −2, 0 |
| 55 | 60 | 2/3 | 4/3 | 3/2 | 7/5 | 7/5 | −13/6 | −3, 0 |
| 5 | 36 | 5/6 | 7/9 | 7/6 | 22/9 | 7/3 | −23/9 | −1, 0 |
| 35 | 60 | 5/6 | 11/15 | 11/15 | 11/15 | 11/15 | −11/6 | −2, 2 |
| 17 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 55/27 | −143/54 | −2, 0 |
| 53 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 37/18 | −98/27 | −1, 0 |
| 89 | 108 | 5/6 | 7/9 | 11/9 | 35/27 | 119/54 | −67/27 | −2, 0 |
| 23 | 120 | 5/6 | 11/15 | 49/60 | 6/5 | 2 | −11/4 | −2, 0 |
| 47 | 120 | 5/6 | 11/15 | 43/60 | 11/10 | 31/30 | −151/60 | −3, 0 |
| 83 | 120 | 5/6 | 11/15 | 49/60 | 11/10 | 31/30 | −157/60 | −3, 0 |
| 107 | 120 | 5/6 | 11/15 | 43/60 | 17/15 | 7/4 | −23/6 | −1, 0 |
| 29 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 61/45 | −97/45 | −3, 0 |
| 65 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 58/45 | −20/9 | −3, 0 |
| 101 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 11/9 | −103/45 | −3, 0 |
| 137 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 56/45 | −38/15 | −2, 0 |
| 173 | 180 | 5/6 | 7/9 | 25/18 | 58/45 | 121/90 | −79/30 | −2, 0 |
| 11 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 51/70 | −82/35 | −2, 1 |
| 71 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 3/4 | −261/140 | −2, 2 |
| 119 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 79/105 | −53/30 | −2, 2 |
| 131 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 143/210 | −206/105 | −1, 2 |
| 191 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 11/14 | −64/35 | −2, 2 |
| 239 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 43/60 | −757/420 | −2, 2 |
| 251 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 19/28 | −271/140 | −2, 2 |
| 299 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 173/210 | −178/105 | −2, 2 |
| 311 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 163/210 | −286/105 | −3, 0 |
| 371 | 420 | 5/6 | 11/15 | 2/3 | 5/7 | 5/7 | −19/10 | −2, 2 |
| 419 | 420 | 5/6 | 11/15 | 4/5 | 79/105 | 331/420 | −727/420 | −2, 2 |
| 59 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −682/315 | −2, 1 |
| 179 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −592/315 | −1, 2 |
| 359 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −667/315 | −2, 1 |
| 479 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −577/315 | −1, 2 |
| 599 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −802/315 | −3, 0 |
| 779 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −562/315 | −1, 2 |
| 899 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 463/630 | −787/315 | −3, 0 |
| 1019 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 493/630 | −697/315 | −2, 1 |
| 1199 | 1260 | 5/6 | 11/15 | 4/5 | 79/105 | 433/630 | −772/315 | −3, 0 |

Son sütun Δ<sub>3</sub>(N − 1) ve Δ<sub>3</sub>(N)'dir. İlk değerler: 5³ için 91 848, 7³ için 916 972, 11³ için 20 814 137, 13³ için 66 255 566. b⁵ ve b⁴, b³ sütunları Teorem 13'ün tablosundan gelir.

Dördüncü kuvvetlerde 188 sınıf vardır. Tablo `programs/proof/genel_kuvvet/sinif_a4.json` dosyasındadır. 207 sertifikanın hepsi geçti. Formül 5 ≤ b ≤ 30 001 arasında dört küçük taban dışında (5, 7, 17, 19) kesin hesapla aynıdır.

### G.8 Baş terimler

> **Teorem 21 (baş terimler).** b ≥ 5 tek ve a ≥ 1 olsun. O zaman |n₀(b^a) − b^(2a+1) − (2/3)·b^(2a)| < 3·b^(2a−1).

İlk iki katsayı (1 ve 2/3) her kuvvette ve her tabanda aynıdır. Bu kısım her a için kanıtlıdır.

*Kanıt.* a = 1 için ok formülünden. a ≥ 2 olsun, P = b^(2a−1), τ = τ<sub>2a−1</sub>, S = (3/2)·P − τ. m₀, G<sub>a</sub>(m) ≥ 0 olan ilk m olsun, n₀, 2m₀ − 1 ya da 2m₀'dır. Teorem 17 (i)'e göre m₀ > c<sub>2a+1</sub>. Baş hanesi r olan bloğun üst yarısında G<sub>a</sub>(r·b^(2a) + y) = G<sub>a−1</sub>(y) − (3/4)(b^(2a) − 1). y = d·P + y₁ (0 ≤ y₁ < P) yazılsın. Yinelemeden

```
d > r:   G_(a−1)(y) = d·S − (b/2)·P + 1/2 + G_(a−2)(y₁)
d = r:   G_(a−1)(y) = r·(P/2 − τ) − (P − 1)/2 + G_(a−2)(y₁)
```

Lemma 16.1'den G<sub>a−2</sub>(y₁) ≤ (3/2)·P + a − 2. Lemma 16.2'den G<sub>a−2</sub>(y₁) > −P/(2b²). d⁻, d·S + (3/2)·P + a − 2 ≥ (5b/4)·P − 5/4 olan ilk d. D⁺, d·S − P/(2b²) ≥ (5b/4)·P − 5/4 olan ilk d olsun. d < d⁻ olan bloklarda ve d = r bloğunda G<sub>a</sub> eksidir. D⁺ bloğunun ilk sayısında eksi değildir. Demek ki r·b^(2a) + d⁻·P ≤ m₀ ≤ r·b^(2a) + d⁺·P. S, (3/2 − 1/(2(b − 1)))·P ile (3/2)·P arasında olduğundan d⁻ > (5/6)·b − 1,02 ve d⁺ < (5/6)·b + 1,4. (b − 1)·b^(2a) + (5b/3)·P = b^(2a+1) + (2/3)·b^(2a) olduğundan sapma −2,04·P − 1 ile 2,8·P arasındadır. b = 5 ve 7'de d⁺ bloğu bulunmayabilir. Orada üst sınır Teorem 17 (ii)'den gelir: n₀ ≤ (b + 1)·b^(2a), sapma en çok (b/3)·P. ∎

### G.9 3'ün katı tabanlar: iki değişkenli kapalı biçim

> **Teorem 22 (3'ün katı tabanlar).** b ≡ 3 (mod 6) ve a ≥ 1 olsun. O zaman
>
> n₀(b^a) = b^(2a+1) + (2/3)·(b^(2a) + b^(2a−1) + … + b) − 2.
>
> Bu satırdan önce sayı eksiktir. Bu satırda Δ<sub>a</sub> = a − 1'dir. Yani n₀ ilk çözümdür.

b = 3'te formül 4·9^a − 3 verir: Teorem 14. Taban ve kuvvet bu formülde birlikte değişkendir. Kalıtım burada açıktır: n₀(b^a) = b²·n₀(b^(a−1)) + (8/3)·b² + (2/3)·b − 2.

Geçişteki sayı hep aynı haneyle yazılır: δ = r + b/3 = (5b − 3)/6 ve R = (r, δ, δ, …, δ) (2a tane δ) olsun, n₀ = 2R − 1.

*Kanıt.* Gösterilecek olan: G<sub>a</sub>(R) = a, G<sub>a</sub>(R − 1) = −1 ve 1 ≤ m < R için G<sub>a</sub>(m) < 0.

**Değer.** D<sub>j</sub>, j tane δ ile yazılan sayı olsun. δ > r olduğundan yineleme her hanede bir alt kuvvete iner, j haneli kuyruğun düzeyi j − a − 1'dir ve B<sub>j</sub>(j − a) = (a − j/2)·b^j − τ<sub>j</sub>. E = (b^(2a) − 1)/(b − 1) ile

```
G_(a−1)(D_2a) = Σ_{j=0}^{2a−1} [ δ·B_j(j − a) + c_j + (b/3 − 1)·b^j + 1 ]
              = δ·E/2 + E/2 + (b/3 − 1)·E + a  =  (3/4)·(b − 1)·E + a.
```

(Σ j·b^j = 2a·E − b·E/(b − 1) + 2a/(b − 1) ve Σ τ<sub>j</sub> = (E − 2a)/(2(b − 1)) konur. Son eşitlik δ = (5b − 3)/6 iledir.) (3/4)(b − 1)·E = (3/4)(b^(2a) − 1) olduğundan G<sub>a</sub>(R) = a. R'nin 2a + 1 hanesinin hepsinde elde çıkar, G<sub>a</sub>(R − 1) = a − (2a + 1 − a) = −1.

**Öncesi.** m ≤ c<sub>2a+1</sub> için Teorem 17 (i). Kalan sayılar r·b^(2a) + y, c<sub>2a</sub> < y < D<sub>2a</sub>'dır. Y'nin D<sub>2a</sub>'dan ilk ayrıldığı hane j'inci kuvvette olsun: y = (δ, …, δ, d, y′), d < δ, 0 ≤ y′ < b^j. Z<sub>j</sub> = G<sub>j−a−1</sub>(D<sub>j</sub>), D<sub>2a</sub>'nın kalan kuyruğunun katkısıdır. Lemma 16.1'den kuyruk y′ için G<sub>j−a−1</sub>(y′) ≤ (a + 1 − j/2)(b^j − 1) + j/2 ve G<sub>j−a</sub>(y′) ≤ (a − j/2)(b^j − 1) + j/2. Yineleme D<sub>2a</sub> ile y için yazılıp çıkarılınca:

```
r < d < δ:   G_(a−1)(D_2a) − a − G_(a−1)(y)  ≥  Z_j − τ_j − j + 1
d ≤ r:       G_(a−1)(D_2a) − a − G_(a−1)(y)  ≥  Z_j − j + 1 + c_j − τ_j
```

Z<sub>j</sub>'nin her terimi en az 1'dir ve j ≥ 1 iken son terimi en az δ·(b^(j−1) − τ<sub>j−1</sub>) ≥ (3/2)·b^(j−1)'dir, τ<sub>j</sub> ≤ (3/4)·b^(j−1). Demek ki Z<sub>j</sub> > τ<sub>j</sub> + j ve iki fark da artıdır, j = 0'da Z₀ = 0 ve fark 1'dir. Yani G<sub>a−1</sub>(y) < (3/4)(b^(2a) − 1), G<sub>a</sub>(r·b^(2a) + y) < 0. ∎

### G.10 Bütün sınıf için kesin hesap

Kesin hesap (blok aralıklarıyla tarama) tek bir taban yerine bütün bir sınıf için yürütülebilir: b = M·t + c yazılır ve t simge olarak tutulur. Bütün büyüklükler t'nin polinomudur. Her karşılaştırma "her t ≥ t₀ için" kanıtlanır: fark polinomu t₀ kadar kaydırılır ve katsayılarının hepsinin aynı işaretli olduğu görülür. Bir hane bir bölümün tam kısmıdır. Bölüm sınıfta polinom değilse sınıf, gereken asal sayıyla bölünür. Böylece sınıflar aranmaz. Hesap onları kendisi üretir. t < t₀ tabanları tek tek kesin hesapla denetlenir. Program: `programs/proof/simge/simge.py`.

Çıkan, her sınıf için: G<sub>a</sub>'nın sıfırın yakınına düştüğü bütün sayılar. Bütün çözüm satırları. İlk yetişme satırı ve oradaki Δ. Hepsi b'nin polinomu olarak ve sınıftaki her taban için.

> **Teorem 23 (sınıflar).** Aşağıdakiler her tek b ≥ 5 için doğrudur. Yanında yazılan küçük tabanlar dışında.
>
> (i) a = 1, 2, 3, 4, 5, 6'da ilk yetişme satırı, b'nin sınıfına göre, 2a + 1'inci dereceden bir polinomdur. Sınıf sayıları ve modüller tablodadır.
>
> (ii) Küpte Teorem 20'nin N(b)'si ilk yetişme satırıdır, a tek olduğundan ilk çözümdür. Bütün tabanlar için.
>
> (iii) Dördüncü kuvvette hiç çözümü olmayan tabanlar tam olarak b ≡ 911 (mod 2520) olanlardır.
>
> (iv) Kalıtım: a = 2, 3, 4, 5, 6'da her sınıf polinomunun b^(2a+1), …, b³ katsayıları, bir önceki kuvvetin polinomunun b^(2a−1), …, b katsayılarıdır.

| a | sınıf (b ≡ ±1 mod 6) | sınıf (b ≡ 3 mod 6) | modüller | en küçük ortak kat | çözümsüz sınıf | formüle uymayan küçük tabanlar |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 6 | 6 | yok | - |
| 2 | 9 | 1 | 6, 36, 60 | 180 | yok | - |
| 3 | 42 | 1 | 6, 36, 60, 108, 120, 180, 420, 1260 | 7 560 | yok | 5 |
| 4 | 188 | 1 | 6, 36, …, 6300 (18 modül) | 1 587 600 | 911 (mod 2520) | 5, 7, 17, 19, 41 |
| 5 | 916 | 1 | 6, 60, …, 138600 (40 modül) | 2 444 904 000 | yok | 5, 7, 11, 13, 17, 19, 23, 41, 43, 49, 77, 103, 125, 479 |
| 6 | 5217 | 1 | 6, 60, …, 1247400 (101 modül) | 40 047 527 520 000 | 1031 (mod 180180), 6179 (mod 180180), 18779 (mod 180180), 29699 (mod 180180), 31271 (mod 180180), 36419 (mod 180180), 49859 (mod 180180), 65291 (mod 180180), 67811 (mod 180180), 86399 (mod 180180), 88919 (mod 180180), 89231 (mod 180180), 94379 (mod 180180), 140999 (mod 180180), 145619 (mod 180180), 10151 (mod 360360), 12671 (mod 360360), 27119 (mod 360360), 32159 (mod 360360), 57359 (mod 360360), 100871 (mod 360360), 111959 (mod 360360), 118511 (mod 360360), 185879 (mod 360360), 253079 (mod 360360), 254591 (mod 360360), 263999 (mod 360360), 311039 (mod 360360), 326159 (mod 360360), 356399 (mod 360360) | 5, 7, 11, 13, 17, 19, 23, 41, 43, 49, 53, 77, 85, 103, 109, 125, 139, 185, 293, 307, 311, 401, 479, 509, 617, 907, 1507 |

Durum: **KANIT**, bilgisayar destekli. a = 1'de araç makaledeki ok formülünü, a = 2'de Teorem 13'ün tablosunu, a = 3'te Teorem 20'nin 42 sınıfını kendisi üretti. b ≡ 3 (mod 6) tabanları her kuvvette tek sınıftır ve çıkan polinom Teorem 22'nin formülüdür.

Kalıtımın her a için kanıtı yok. Engel belli: bir hanenin bölümü tam çıktığında haneyi alt terimlerin işareti belirler ve bu işaretin bir sonraki kuvvette aynı kalacağını gösteremiyorum. Her a için kanıtlı olanlar: ilk iki katsayı (Teorem 21) ve 3'ün katı tabanlarda bütün katsayılar (Teorem 22).

## Ek H. Eşik yasası: Teorem 24

### H.1 Yazım

m ≥ 2 kat sayısı, b ≥ 2 taban, a ≥ 1 eşik. k'nin m kata katlanışı k = k₀ + k₁ + … + k<sub>m−1</sub>, k<sub>j</sub> = ⌊(k + j)/m⌋. e(k), bu m sayı b tabanında toplanırken çıkan eldelerin toplamıdır (b asalsa çok terimli orta katsayıdaki b sayısı). E(n) = e(1) + … + e(n) ve f(n) = E(n) − a·n. İlk yetişme satırı n₀, f(n) ≥ 0 olan ilk n'dir.

q ve r, 2a'nın (m − 1)'e bölümü ve kalanıdır: 2a = (m − 1)·q + r. B = b^(q+1), ve n için C = (n + 1)/B.

G(x) = ⌊x⌋(⌊x⌋ − 1)/2 + ⌊x⌋·(x − ⌊x⌋), yani G(x) = ∫₀ˣ ⌊t⌋ dt. Ayrıca g(x) = G(x) − (r/2)·x.

> **Teorem 24 (eşik yasası).** m ≥ 2 ve a ≥ 1 sabit olsun. Yeterince büyük her b için
>
> (r + 1)·B − K ≤ n₀ ≤ (r + 1)·B·(1 + δ),
>
> K = 2q·m² + r + 1 (r ≥ 1 iken), δ = [(r + 2)(m − 1)/(2(b − 1)) + m²/(7b) + (q·m² + 1)/B] / (r/2 + 1).
>
> r = 0 iken alt sınır B'dir: n₀ ≥ B. Özellikle n₀ / ((r + 1)·b^(q+1)) → 1.

Yeterince büyük: b > m, b > K ve δ < 1/(2m) (hepsi m ve a'ya bağlı açık sayılardır).

### H.2 Üç araç

**Araç 1 (seviye ayrışımı).** e(k) = Σ<sub>i≥1</sub> g<sub>i</sub>(k), g<sub>i</sub>(k) = ⌊s/b^i⌋ − max(0, s + m − m·b^i), s = k mod m·b^i. (Üçe katlama kanıtındaki Lemma 1. İ'inci haneye geçen eldedir.) Buradan: k < m·b^i − m iken g<sub>i</sub>(k) = ⌊k/b^i⌋, k < b^i iken g<sub>i</sub>(k) = 0.

**Araç 2 (devir ortalaması ve artığı).** μ<sub>i</sub> = (m − 1)/2 · (1 − b^(−i)) (Teorem 7: bir tam devrin ortalaması). H<sub>i</sub>(n) = g<sub>i</sub>(1) + … + g<sub>i</sub>(n) − n·μ<sub>i</sub> olsun. O zaman

```
−m²·b^i/8 − m²  ≤  H_i(n)  ≤  m²/4.
```

*Kanıt.* H<sub>i</sub>, m·b^i'de bir devir döner ve devir sonunda 0'dır. Bir devrin içine bakmak yeter. P = b^i ve x = (s + 1)/P yazılırsa Σ<sub>t≤s</sub> ⌊t/P⌋ = P·G(x) ve P·G(x) = P·(x² − x + {x}(1 − {x}))/2. Buradan H = (P/2)·(x² − m·x + {x}(1 − {x})) + O(m). Köşeli parantez [0, m]'de en çok 0'dır: x = J + y yazılırsa J(J − m) + y(2J − m + 1) olur ve uçlarda J(J − m) ≤ 0, (J − m + 1)(J + 1) ≤ 0. En az −m²/4'tür (x² − m·x'in en küçüğü). Devrin son m adımındaki max terimi ve O(m) artıklar sınırları m²'ye büyütür. ∎

**Araç 3 (g'nin biçimi).** r ≥ 1 için: 0 < x < r + 1 iken g(x) ≤ −½·min(x, r + 1 − x), g(r + 1) = 0, x > r + 1 iken g(x) ≥ (r/2 + 1)·(x − r − 1).

*Kanıt.* g parça parça doğrusaldır. Tam sayılarda g(j) = j(j − 1 − r)/2. Bu j = 0 ve j = r + 1'de 0, aralarında eksidir, [0, 1)'de g(x) = −r·x/2. Eğim [j, j + 1)'de j − r/2'dir: r + 1'den sonra en az r/2 + 1 ve artan. ∎

### H.3 Ana eşitlik

b > m ve n < m·B − m olsun. Araç 1'e göre i ≥ q + 2 seviyeleri 0 verir (n < b^(q+2)) ve q + 1'inci seviye tam olarak ⌊k/B⌋ verir. Öteki seviyeler Araç 2 ile yazılır:

```
E(n) = Σ_{i=1..q} ( n·μ_i + H_i(n) )  +  B·G(C).
```

2a = (m − 1)·q + r olduğundan n·q·(m − 1)/2 − a·n = −(r/2)·n. Deficit D(n) = n·(m − 1)/2 · Σ<sub>i≤q</sub> b^(−i) ile

```
f(n) = B·G(C) − (r/2)·n − D(n) + Σ_{i≤q} H_i(n)
     = B·g(C) + r/2 − D(n) + Σ_{i≤q} H_i(n).
```

Her şey bu satırdadır. Eldeler satır başına ortalama q·(m − 1)/2 verir. Eşiğe kalan r/2'yi q + 1'inci seviye, B·G(C) ile tamamlar. G(C) = ∫₀^C ⌊t⌋ dt, (r/2)·C'ye ilk kez C = r + 1'de yetişir: bu yasanın kendisidir.

### H.4 Kanıt, r ≥ 1

**Önce eksik.** D ≥ 0 ve H<sub>i</sub> ≤ m²/4 olduğundan f(n) ≤ B·g(C) + r/2 + q·m²/4. Araç 3'e göre 0 < C < r + 1 iken B·g(C) ≤ −(B/2)·min(C, r + 1 − C) = −½·min(n + 1, (r + 1)·B − n − 1). Demek ki K ≤ n + 1 ≤ (r + 1)·B − K iken f(n) < 0. n + 1 < K iken n < b'dir, o zaman m katın hane toplamı b'yi bulmaz, e(k) = 0 ve f(n) = −a·n < 0. Yani 1 ≤ n ≤ (r + 1)·B − K için f(n) < 0.

**Sonra yetişme.** H<sub>i</sub> ≥ −m²·b^i/8 − m² ve D(n) ≤ n·(m − 1)/(2(b − 1)) ile

```
f(n) ≥ B·g(C) − n·(m − 1)/(2(b − 1)) − m²·b^q/7 − q·m².
```

n + 1 = (r + 1)·B·(1 + δ′) olsun, δ′ ≤ 1/(2m). Araç 3'ten B·g(C) ≥ (r/2 + 1)·(r + 1)·δ′·B ≥ (r/2 + 1)·δ′·B. Sağdaki eksiler en çok B·[(r + 2)(m − 1)/(2(b − 1)) + m²/(7b) + (q·m² + 1)/B]'dir. δ′ = δ'da f ≥ 0. Bu n, m·B − m'den küçüktür (r + 1 ≤ m − 1 ve δ < 1/(2m)). Ana eşitlik orada geçerlidir. ∎

### H.5 Kanıt, r = 0

Bu durumda 2a = (m − 1)·q, m = 2'de her zaman böyledir. g(C) = G(C) ve G, [0, 1]'de 0'dır: ilk iki terim tek başına işaret vermez, karar deficit D'dedir.

**C ≤ 1.** D(n) ≥ n·(m − 1)/(2b) ve H<sub>i</sub> ≤ m²/4 ile f(n) ≤ −n·(m − 1)/(2b) + q·m²/4. Bu, n > q·m²·b/(2(m − 1)) = N₁ iken eksidir.

**n ≤ N₁, q ≥ 2.** Aynı ana eşitlik bir seviye aşağıda (q − 1 tam seviye, q'uncu seviye B₁ = b^q ile, n < m·b^q − m) yazılır. Orada eşiğe kalan (m − 1)/2'dir ve B₁·G((n + 1)/B₁) ≤ (n + 1)²/(2b^q):

```
f(n) ≤ (n + 1)²/(2b^q) − n·(m − 1)/2 + (q − 1)·m²/4,
```

bu da (q − 1)·m²/(m − 1) + 1 < n ≤ (m − 1)·b^q/2 − 1 aralığında eksidir, N₁ bu aralığın içindedir. Daha küçük n'ler b'den küçüktür ve f(n) = −a·n.

**n ≤ N₁, q = 1.** O zaman a = (m − 1)/2 ve n < m·b − m iken eldelerin hepsi birinci seviyededir: f(n) = (b/2)·(x² − m·x + {x}(1 − {x})) + a, x = (n + 1)/b. x < 1 iken f(n) = −(m − 1)·n/2, [1, m − 1]'de köşeli parantez en çok −(m − 1)'dir, [m − 1, m)'de (m − 1)({x} − 1)'dir ve f, n + 1 < m·b − 1 iken eksidir. N₁ = m²·b/(2(m − 1)) < m·b − m olduğundan (m ≥ 3, b büyük) n ≥ m·b − 2 için üstteki C ≤ 1 sınırı geçerlidir.

**C > 1.** G(C) = C − 1 ve bölüm 4'teki yetişme hesabı aynen işler: n₀ ≤ B·(1 + δ). Öte yandan f(B − 1) < 0 (C = 1). ∎

### H.6 Özel durumlar

| evren | m | 2a = (m − 1)q + r | n₀ ≈ | bilinen tam sonuç |
|---|---|---|---|---|
| ikiye katlamak, asal | 2 | q = 2, r = 0 | b³ | Teorem 1: b³ + (2/3)b² + … |
| ikiye katlamak, b^a | 2 | q = 2a, r = 0 | b^(2a+1) | Teorem 17, 21 |
| üçe katlamak | 3 | q = a, r = 0 | b^(a+1) | Teorem 8 (a = 1): b² + … |
| dört ve daha çok kat, a = 1 | ≥ 4 | q = 0, r = 2 | 3b | Teorem 9: 3b − 2 |
| m = 4, a = 2 | 4 | q = 1, r = 1 | 2b² | sayım: 2b² + 3b + … |
| m = 7, a = 2 | 7 | q = 0, r = 4 | 5b | sayım: 5b − 2 |

Eşik bir artınca 2a iki artar: ya kalan r iki artar (katsayı r + 1 büyür) ya da r, m − 1'i aşınca q bir artar ve ok bir hane ileri kayar. Evrenlerin birbirine bağı budur: bütün evrenler tek bir döngü ve tek bir satırdır.

## Ek I. Dosyalar

Bu tezle birlikte yayımlanan dosyalar (GitHub deposu ve Zenodo kaydı):

| ne | nerede |
|---|---|
| bu tez | `ASALLAR_KOPYALARIN_BIRAKTIGI_YER.pdf`, `.md` (İngilizcesi `PRIMES_WHERE_THE_COPIES_LEAVE`) |
| sonraki asalın formülü, kanıt dökümü, test sonuçları | `pdf/` ve `md/` klasörleri |
| mini program | `programs/FACTORX_MINI.html` (tarayıcıda açılır) |
| bilgisayar destekli kanıtların programları | `programs/proof/` |
| testler, her biri programı ve ham çıktısıyla | `tests/` (dizin: `tests/0_TESTLER.txt`) |
| Bow Draw makalesi | doi:10.5281/zenodo.24451375 |
