# Test sonuçları

James Augustus · ORCID 0009-0002-7286-7730 · 27 Kasım 2026 Bütün sayımlar ve denetimler. Hiçbiri kanıt yerine geçmez. Hepsi kanıtların yanında yapıldı.

Önce tahmin yazıldı, sonra ölçüldü. Tutmayan tahminler de kayıtlı.

## 1. Asallar ve ok

| | |
|---|---|
| Teorem 1, okun yeri ve teklik | 5 ≤ p < 10¹⁰ arasındaki bütün asallar: 455 052 509 asal. 2 ≤ b ≤ 100'de okun öncesi ve sonrası. Çift tabanlarda teklik b < 2000. |
| Teorem 2, ritim | 3 ≤ b ≤ 151 tek tabanlar, 66 718 575 satır. |
| Teorem 3, asallık | 2 ≤ b < 10⁶. Kanıtın gerektirdiği on bir taban tek tek. |
| Teorem 6, kadranlar | p = 1009'daki 169 kadran, 1 018 081'e kadar 79 661 asal. |
| Kopyaları çıkarmak | 10⁶'ya kadar 168 şerit. Kalan tam 78 498 (π(10⁶)). |
| Teorem 25, sayaç | ilk(b) = b ⇔ b asal: ikiye katlamada b ≤ 20 000 (tek istisna 4), 3, 4, 5, 7 kata b ≤ 3000. Aykırı yok. |
| Sonraki asal | 97 → 101, 1000 → 1009, 7919 → 7927 (programla). |
| Yazı-tura karşılaştırması | 1000 ≤ x ≤ 10⁷. Kadran kuralının işareti μ(n), toplamı Mertens M(x): en büyük \|M(x)\|/√x 0,472. Model: karesiz yerlere eşit olasılıkla ±1. Kırk deneme 1,15 … 3,27, hiçbiri kural kadar sakin değil. Asal sayımı: en büyük \|π(x) − li(x)\|/√x 0,367. Cramér modeli (1/ln n olasılık) on deneme 0,32 … 0,87. Bilinen olgu (Cramér 1936, Granville 1995). Program: tests/08_yazi_tura/model.py |

## 2. Başka evrenler

| | |
|---|---|
| Teorem 7, ortak artış | p = 1009'da m = 2 … 17: 0,4995, 0,9990, …, 7,9921. |
| Teorem 8, üçe katlamak | 5 ≤ p < 76 005 (7484 asal), n ≤ 2p², p < 3000 için n ≤ p³. |
| Teorem 9, dört ve daha çok kat | m = 11, 13, 17'de p < 10⁶ (78 498 asal). |
| Teorem 10, ok dili | y ≈ 10⁹ … 10²⁴, on bir nokta. |
| Teorem 24, eşik yasası | 79 durumda üs hep q + 1 (2 ≤ m ≤ 9, 1 ≤ a ≤ 6, her biri iki tabanda), 35 durumda iki sınır tuttu (b = 31 … 1009). Sapma 1/b ile küçülüyor. |

## 3. Kopyalar ve asal kuvvetleri̇

| | |
|---|---|
| Teorem 11, pencereler | 1000'e kadar 25 asal kuvveti ve 367 kopya. İç içe pencereli tam üç sayı: 72, 360, 544 (makaledeki üç istisna). |
| Teorem 12-15 | 2'nin kuvvetleri a ≤ 10, 3'ün kuvvetleri a ≤ 7: kanıtın her adımı. |
| Teorem 13, asal kareleri | 5 ≤ p ≤ 1600 (249 asal): formül, ilk çözüm, çözüm sayısı. |
| Teorem 16-18, genel kuvvet | 33 tek taban, 6 000 000'a kadar doğrudan sayım, 3 ≤ b ≤ 30 001, a ≤ 9: 135 000 (taban, kuvvet) çifti. 911⁴'ün çözümü yok (bağımsız kapalı toplamla da). Altıncı kuvvette çözümsüz taban 400 001'e kadar 55 tane, hepsi atlama. |
| Teorem 20, küpler | 42 sınıf, 48 sertifika, hepsi geçti, 200 001'e kadar bütün tabanlarda aynı. |
| Teorem 21, baş terimler | 1206 çift, 5 ≤ b ≤ 6001, a ≤ 9'da en büyük oran 1,065. |
| Teorem 22, 3'ün katı tabanlar | 8991 çiftin hepsi. |
| Teorem 23, sınıflar | bütün sınıf için kesin hesap: sınıf sayısı 2, 9, 42, 188, 916 (a = 1 … 5), kanıtlanamayan sınıf yok. Kalıtım her sınıfta tuttu. Altıncı kuvvet: 90 parçanın 84'ü kapandı (sürüyor), kanıtlanamayan yok. |

## 4. Üç bağimsiz yol

| | |
|---|---|
| Ekran kartında doğrudan sayım | 638 (taban, kuvvet) çifti, yaklaşık 1,4·10¹³ satır (RX 9060 XT). |
| Tek taban kesin hesap | 135 000 çift, a = 3 ve 4 için 200 001'e kadar bütün tabanlar. |
| Bütün sınıf için kesin hesap | a = 1 … 5 tamam. |
| Sonuç | Üç yol hiçbir yerde ayrışmadı. Sınıf formüllerine uymayanlar yalnız eşiklerin altındaki bilinen küçük tabanlar. |

Makineler: bu bilgisayar (16 çekirdek + ekran kartı), HP (16 çekirdek), Mac (10 çekirdek).

## 5. Tahmi̇nler

| | |
|---|---|
| Pencerelerin başı | altı tahminden dördü tuttu. |
| Pencerelerin sonu | altısı da tuttu. |
| Genel kuvvet | dokuzdan sekizi tuttu (tutmayan: pencere eni tabanla büyümez sanmıştım). |

Programlar: programs/proof/. Her testin programı ve ham çıktısı: tests/.

Kanıtları henüz bağımsız biri okumadı.

