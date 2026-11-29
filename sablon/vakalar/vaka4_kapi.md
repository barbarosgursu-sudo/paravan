# Vaka 4 — kapı kaydı

Kapı aracı (`kaynak/arac_kapi.js`) bu dosyayı okur. Vaka başına bir kez yazılır; figür ya da metin değişince güncellenir.
Kurallar ve gerekçeleri `arac_kapi.js`'in başında. Vaka 4 kapıya 23 Kasım 2026'da girdi (elden geçirme, Barbaros).

## yollar

Kapının oynattığı yollar (her şüpheli ve her ipucu yolu en az bir kez): `- <karar> <ipucu yolu> <suçlama>`,
`arac_yeni_tur.js` argümanları (ipucu yolları `vaka4_tur.md`'de).

- 0 soz dogru
- 1 aksam zayif
- 2 ilham tarik
- 3 cozmez4 rana

## eş söz

Anlatıda kişiyi adı yerine anan sözler (adın kendisi kanondan otomatik). Yalnız kesin olanlar; her çekim ayrı yazılır.

- sadik: garson, garsonun, garsonu
- feraye: falcı, falcıya, falcının

## poz

Her figür pozu için: **hedef**, **bakış** (`karşı` / `yan` / `aşağı`), **konuşur**, **görünüş** (biçim `vaka6_kapi.md`).
29 Kasım 2026'da figürlere tek tek bakılarak yazıldı (Claude, Oğuz Bey'in bilgisayarı); sahibi düzeltebilir.

| anahtar | hedef | bakış | konuşur | görünüş |
|---|---|---|---|---|
| cengo.deri.normal | — | karşı | hayır | kahverengi deri ceket, nazar boncuğu, eli cepte |
| cengo.deri.gulen | — | karşı | hayır | kahverengi deri ceket, nazar boncuğu, eli ensede |
| cengo.deri.kas | — | karşı | hayır | kahverengi deri ceket, nazar boncuğu, eller cepte |
| cengo.deri.yumusak | — | karşı | hayır | kahverengi deri ceket, eli boncukta |
| feraye.cokmus | — | aşağı | hayır | mor şal, kolyeler, saç bandı, eller kenetli |
| feraye.dertli | — | karşı | hayır | mor şal, kolyeler, saç bandı, el göğüste |
| feraye.fal | — | aşağı | hayır | mor şal, kolyeler, saç bandı, elde fincan |
| feraye.fincan | — | aşağı | hayır | mor şal, kolyeler, saç bandı, fincan ve tabak |
| feraye.kacamak | — | yan | hayır | mor şal, kolyeler, saç bandı, yüzük çeviriyor |
| feraye.normal | — | karşı | hayır | mor şal, kolyeler, saç bandı, kahkaha (gülüyor, konuşmuyor), eller açık |
| feraye.ofkeli | — | karşı | evet | mor şal, kolyeler, saç bandı, bağırıyor, yumruk |
| gizem.kadife4_isveli | — | karşı | hayır | hardal kadife gömlek, saç tutamı parmakta |
| gizem.kadife4_kahve | — | karşı | hayır | hardal kadife gömlek, elde kahve tepsisi |
| gizem.kirmizi | — | karşı | hayır | kırmızı dar elbise, eller belde |
| gizem.kirmizi_isveli | — | karşı | hayır | kırmızı dar elbise, saçını tutuyor |
| peri.kase.fincan | — | aşağı | hayır | kaşe palto, kırmızı eşarp, elde fincan |
| peri.kase.kamera | — | yan | hayır | kaşe palto, kırmızı eşarp, yukarıyı gösteriyor |
| peri.kase.kas | — | karşı | hayır | kaşe palto, kırmızı eşarp, eller belde |
| peri.kase.merakli | — | karşı | hayır | kaşe palto, kırmızı eşarp, el çenede |
| peri.kase.normal | — | karşı | hayır | kaşe palto, kırmızı eşarp, süet çizme |
| peri.kase.utanmis | — | aşağı | hayır | kaşe palto, kırmızı eşarp, eller önde |
| peri.kase_acik.kas | — | karşı | hayır | siyah triko elbise, kırmızı eşarp |
| peri.kase_acik.merakli | — | karşı | hayır | siyah triko elbise, kırmızı eşarp, el çenede |
| peri.kase_acik.normal | — | karşı | hayır | siyah triko elbise, kırmızı eşarp |
| peri.salli.kas | — | karşı | hayır | şallı, mor şal, telveli, saçta telve |
| peri.salli.kiskanc | — | yan | hayır | şallı, mor şal, telveli, kollar kavuşuk |
| peri.salli.normal | — | karşı | hayır | şallı, mor şal, telveli, saçta telve |
| peri.salli.sasirmis | — | karşı | hayır | şallı, mor şal, telveli, el ağızda |
| peri.telveli.kas | — | karşı | hayır | telveli, saçta telve, palto açık |
| rana.alayci | — | karşı | hayır | yeşil dantel elbise, örgü saç, kâkül |
| rana.kart | — | aşağı | hayır | yeşil dantel elbise, örgü saç, elde kart destesi |
| rana.normal | — | karşı | hayır | yeşil dantel elbise, örgü saç, eller belde |
| sadik.itiraf | — | aşağı | hayır | bordo tişört, siyah önlük, at kuyruğu, eller kenetli |
| sadik.kova | — | yan | hayır | bordo tişört, siyah önlük, at kuyruğu, telve kovası |
| sadik.normal | — | yan | hayır | bordo tişört, siyah önlük, at kuyruğu |
| sadik.tepsi | — | yan | hayır | bordo tişört, siyah önlük, at kuyruğu, kahve tepsisi |
| sebnem.gergin | — | karşı | hayır | aşçı ceketi, kırmızı yaka, kollar kavuşuk |
| sebnem.kasik | — | karşı | hayır | aşçı ceketi, kırmızı yaka, tahta kaşık |
| sebnem.normal | — | karşı | hayır | aşçı ceketi, kırmızı yaka, kollar kavuşuk |
| tarik.normal | — | karşı | hayır | traşlı, siyah gözlük, keten gömlek, el açık |
| tarik.ofkeli | — | karşı | evet | traşlı, siyah gözlük, keten gömlek, bağırıyor, yumruk |
| tarik.telefon | — | aşağı | hayır | traşlı, siyah gözlük, keten gömlek, telefon, smoothie |
| tarik.utanmis | — | aşağı | hayır | traşlı, siyah gözlük, keten gömlek, eller önde |
| zerrin.normal | — | karşı | hayır | bakır kızılı saç, çizgili tişört, kot önlük, eller belde |

## kalsın

Sahibinin "kalsın" dediği bulgular (`- K<n> | <satırın başı>`). Bir daha sorulmaz.
- K2 | Akşam. Büro. Peri Feraye'nin mor şalına
- G11 | benzerlik | Şebnem G11z: dokuz denemenin en iyisi, ŞÜPHELİ 1,48 (Ayla; kalma 1,55), gözle ayrı (Oğuz Bey, 28 Kasım 2026)
- G22 | tarz | Peri kase_acik temel: üç denemede tarz yükseldi (−0,006 → +0,015), ŞÜPHELİ; yüz 0,87 geçti, gözle boyalı (Oğuz Bey, 28 Kasım 2026)
- G30 | benzerlik | Şebnem kıyafet kartı: ŞÜPHELİ 1,55 (Ayla), temel G11'deki kalsın'ın aynısı (Oğuz Bey, 28 Kasım 2026)
- G36 | tarz | Peri kase_acik kaşı kalkık: iki denemede ŞÜPHELİ (+0,005/+0,001), G22 gibi (Oğuz Bey, 29 Kasım 2026)
- G37 | tarz | Peri kase_acik meraklı: iki denemede ŞÜPHELİ (+0,009/+0,011), G22 gibi (Oğuz Bey, 29 Kasım 2026)
- G54 | benzerlik | Feraye öfkeli: ŞÜPHELİ Bahar 1,46–1,47 (gövde/kıyafet) (Oğuz Bey, 29 Kasım 2026)
- G55 | benzerlik | Rana alaycı: ŞÜPHELİ Peri 1,40–1,48 (yüz; gözle ayrı) (Oğuz Bey, 29 Kasım 2026)
- G60 | benzerlik | Şebnem gergin: ŞÜPHELİ Ayla 1,52, G11/G30 gibi (Oğuz Bey, 29 Kasım 2026)
- G61 | benzerlik | Şebnem kaşıklı: ŞÜPHELİ Müzeyyen 1,54, G11/G30 gibi (Oğuz Bey, 29 Kasım 2026)
- G77 | tarz | Kovalamaca sonu (ayak düzeltmesinden sonra): tarz ŞÜPHELİ +0,008, çapa en düşük −0,010'un üstünde (Oğuz Bey, 29 Kasım 2026)
- G54 | tarz | Feraye öfkeli, ikinci deneme tarz ŞÜPHELİ +0,014 (aynı resim, Oğuz Bey "hepsi kalsın", 29 Kasım 2026)
<!-- K11: yan yana binme, kimse dokunmuyor — Oğuz Bey "kalsın" (29 Kasım 2026) -->
- K11 | Sabah. Büro. Peri masada, kaşe paltosu v
- K11 | Feraye Abla, hoş geldin! Geleceğini habe
- K11 | Aferin oğlum. Çıkarma, kötü gözden korur
- K11 | Dedektif hanım siz misiniz? Ben Feraye.
- K11 | Buyurun, oturun Feraye Hanım. Derdinizi
- K11 | Bu benim sözüm! Kırk yıldır her fala böy
- K11 | Mesaj, müşterim olan yaşam koçu Tarık Be
- K11 | Cuma sokakta bana "şantajcı" diye bağırd
- K11 | Peki siz o sırları nereden biliyorsunuz,
- K11 | Fincandan, kızım. Kuytu Kafe'de sorun: s
- K11 | Fala inanmam.
- K11 | Gelelim işe. Ücretimiz kırk bin lira; şa
- K11 | Kırk bin, tamam. Üstüne bir fal da bende
- K11 | Anlaştık. Ama benim fincanıma bakmayın,
- K11 | Feraye Abla'yı tanırım. Yalan söyleyecek
- K11 | Boynunuzda nazar boncuğuyla fala inanmad
- K11 | Boncuğa inanırım, fincana inanmam. Boncu
- K11 | Plan şu: önce kafeye gideriz, o kitap ra
- K11 | Rana'yı tanırım. Bir kere bana kart açtı
- K11 | Kafenin sahibi Zerrin'le de konuşalım. F
- K11 | Tarık Bey'i bulmak kolay. Her gün kafeni
- K11 | Hani fala inanmıyordun?
- K11 | İnanmam. Ama kuş.
- K11 | Zerrin Hanım? Feraye Hanım'ın işi için g
- K11 | Feraye anlattı. Sorun bakalım, öğütücü b
- K11 | Tarık Bey'i anlat. Her gün buradaymış.
- K11 | Burada ama parası yok. Üç aydır veresiye
- K11 | Rana bu tarafa hiç geçmiyor mu?
- K11 | Geçemez. İki yıl önce burada Feraye'nin
- K11 | Kahveniz güzel kokuyor.
- K11 | Telvesi daha güzel kokar. Komşulara, sak
- K11 | Sadık, telveyi avludaki bidona boşalt. K
- K11 | Kahvenin artığını mı satıyorsunuz?
- K11 | Bedava veriyoruz. Telve iyi gübredir.
- K11 | Burada uzun bir yol görüyorum…
- K11 | Sadık'ı ne yapacaksın, kızım? Bu iş duyu
- K11 | Mahalle grubu kaynıyor, Peri. Tarık Bey'
- K11 | Akşam. Büro. Peri Feraye'nin mor şalına
- K11 | Her kadının çantasında bir kırmızı elbis
- K11 | Bu sende dursun. Bana bir işe yaramadı.
- K11 | Duydun mu, Peri? Sadık Moda'da bir kafed
- K11 | Şebnem Hanım'ın sırrı salı akşamı sekiz
- K11 | Bir hafta önce bu köşede sıra beklenirdi
- K11 | Feraye Hanım. O sırları nereden biliyors
- K11 | Fincandan, kızım. Söyledim ya.
- K11 | Feraye yüzüklerini parmağında çeviriyor;
- K11 | Yalan söylerken yüzüklerinizi çeviriyors
- K11 | …Bu kafede bir kulağım var. Her gün bura
- K11 | Fala oturmadan önce bana bir not bırakır
- K11 | Bakın, bu fincanda bir kuş var. Haber ge
- K11 | İnanmıyorum. Ama balık.
- K11 | O telefonu çekmecede tutma, Peri. Bir gü
- K11 | Fincan bilmedi, Peri. Ama bu boncuğu yin
- K11 | Biliyorum.
<!-- K11: tepsili Sadık, yan yana binme — Oğuz Bey "kalsın" (29 Kasım 2026) -->
- K11 | Sadık. Şantajcı sensin. Nasıl yaptığını
- K11 | (tepsiyi tutup gülümseyerek) Ben kahve
- K11 | Elimde iki kanıt var. İkisi de seni gö
- K11 | Şantajcı bu odadaysa, telefonu da üstün
- K11 | Sadık. Şantajcı sensin.
- K11 | İki yıldır burada çalışıyorum, efendim.
