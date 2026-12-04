# Vaka 2 — kapı kaydı

Kapı aracı (`kaynak/arac_kapi.js`) bu dosyayı okur. Vaka başına bir kez yazılır; figür ya da metin değişince güncellenir.
Kurallar ve gerekçeleri `arac_kapi.js`'in başında. Vaka 2 kapıya 24 Kasım 2026'da girdi (elden geçirme, Barbaros).

## yollar

Kapının oynattığı yollar (her şüpheli ve her ipucu yolu en az bir kez): `- <karar> <ipucu yolu> <suçlama>`,
`arac_yeni_tur.js` argümanları (ipucu yolları `vaka2_tur.md`'de).

- 0 ortu dogru
- 1 vale zayif
- 2 terzi lal
- 3 defne tolga

## eş söz

Anlatıda kişiyi adı yerine anan sözler (adın kendisi kanondan otomatik). Yalnız kesin olanlar; her çekim ayrı yazılır.

- bulent: vale, valesi
- tolga: organizatör, Organizatör, Organizatörüm

## poz

Her figür pozu için: **hedef**, **bakış** (`karşı` / `yan` / `aşağı`), **konuşur**, **görünüş** (biçim `vaka6_kapi.md`).
4 Aralık 2026'da figürlere tek tek bakılarak yazıldı (Claude, Oğuz Bey'in bilgisayarı); sahibi düzeltebilir.

| anahtar | hedef | bakış | konuşur | görünüş |
|---|---|---|---|---|
| bulent.normal | — | karşı | hayır | kasket, anahtar demeti |
| cengo.takim.buket | — | karşı | evet | dar lacivert takım, gelin buketi |
| cengo.takim.gulen | — | karşı | hayır | dar lacivert takım |
| cengo.takim.kas | — | karşı | hayır | dar lacivert takım |
| cengo.takim.normal | — | karşı | hayır | dar lacivert takım |
| cengo.takim.yumusak | — | karşı | hayır | dar lacivert takım |
| defne.bardak | — | karşı | hayır | su bardağı |
| defne.gergin | — | karşı | hayır | kollar kavuşmuş |
| defne.itiraf | — | karşı | evet | — |
| defne.normal | — | karşı | hayır | kollar kavuşmuş |
| defne.panik | — | karşı | hayır | saçı dağınık, gömleği kaymış |
| gulsum.normal | — | karşı | hayır | önlük, mezura, çay bardağı |
| lal.kas | — | karşı | hayır | — |
| lal.kilif | — | karşı | hayır | elbise kılıfı |
| lal.normal | — | karşı | hayır | — |
| lal.sinirli | — | karşı | hayır | — |
| mujgan.kas | — | karşı | hayır | — |
| mujgan.normal | — | karşı | hayır | — |
| mujgan.ofkeli | — | karşı | hayır | — |
| nedime.normal | — | karşı | hayır | pembe saten, buket |
| peri.kremali.sinirli | — | karşı | hayır | kremalı |
| peri.ortulu.kas | — | karşı | hayır | örtülü, kremalı |
| peri.ortulu.normal | — | karşı | hayır | örtülü, kremalı |
| peri.ortulu.sasirmis | — | karşı | hayır | örtülü, kremalı |
| peri.ortulu.sinirli | — | karşı | hayır | örtülü, kremalı |
| peri.ortulu.utanmis | — | aşağı | hayır | örtülü, kremalı |
| peri.tayyor.aci | — | karşı | hayır | — |
| peri.tayyor.kas | — | karşı | hayır | — |
| peri.tayyor.merakli | — | karşı | hayır | — |
| peri.tayyor.normal | — | karşı | hayır | — |
| peri.tayyor.sasirmis | — | karşı | hayır | — |
| peri.tayyor.utanmis | — | aşağı | hayır | — |
| saadet.normal | — | karşı | hayır | örtülü börek tepsisi |
| sarkis.normal | — | karşı | hayır | askı, mezura |
| tolga.normal | — | karşı | hayır | tablet, kulaklık |
| tolga.sinirli | — | karşı | evet | tablet, kulaklık |

## kalsın

Sahibinin "kalsın" dediği bulgular (`- K<n> | <satırın başı>`). Bir daha sorulmaz.
- G6 | benzerlik | Gülsüm 3. deneme Şebnem 1,64 (önce Nadide, Nesrin; sarı at kuyruğu, çiçekli önlük, çay bardağı — gözle ayrı). Oğuz Bey, 3 Aralık 2026
- G7 | benzerlik | Saadet Feraye 1,44 şüpheli, yalnız yüzden (koyu kızıl mizanpli, bordo kadife, börek tepsisi — gözle ayrı). Oğuz Bey, 3 Aralık 2026
- G3 | benzerlik | Müjgan 3. deneme Peri 1,66 (puan çoğu duruştan; platin uzun saç, bronz ten, krem elbise — gözle ayrı). Oğuz Bey, 3 Aralık 2026
- K4 | Kapı çalınıyor. Eşikte uzun boylu
- K4 | Müjgan Hanım merdivenden iniyor
- K4 | Peri masanın arkasına çömeliyor
- K4 | Lâl Hanım kapıda dönüyor
- K2 | Defne pencereye dönüyor
- K2 | Peri masanın arkasına çömeliyor
- G10 | benzerlik | Sarkis gözle Tahsin, Yusuf, Nevzat'tan ayrı: simsiyah geriye taranmış saç, askı, mezura (Oğuz Bey, 3 Aralık 2026)
- G41 | tarz | Cengo alaycı; iki üretimde ŞÜPHELİ (+0,009 / +0,005; sınır +0,025); gözle doğru — Oğuz Bey "kalsın" (3 Aralık 2026)
- G36 | tarz | Peri örtülü kremalı (örtülü hâlin temeli); 2. deneme KALDI −0,001, 3. deneme ŞÜPHELİ +0,006 (sınır +0,011); içerik doğru — Oğuz Bey "kalsın" (3 Aralık 2026)
- G38 | tarz | Peri örtülü şaşkın; üç üretimde tarz +0,001 / −0,011 / −0,027 (sınır +0,011); içerik doğru — Oğuz Bey "3. deneme kalsın" (3 Aralık 2026)
- G45 | benzerlik | Müjgan kaş kalkık; Peri 1,89 (temel G3 kalsın'ının devamı; platin saç, bronz ten, krem saten — gözle ayrı). Oğuz Bey "ikisi de kalsın", 3 Aralık 2026
- G46 | benzerlik | Müjgan öfkeli; Peri 1,51 (temel G3 kalsın'ının devamı). Oğuz Bey "ikisi de kalsın", 3 Aralık 2026
- G40 | tarz | Peri örtülü mahcup; üç üretimde tarz +0,005 / +0,021 (yüz 0,696) / +0,000 (sınır +0,011); son deneme yüz 0,737, içerik doğru — Oğuz Bey "kalsın" (3 Aralık 2026)
- G51 | tarz | Lâl kaş kalkık; iki üretimde KALDI (−0,011 / −0,004; konuk sınırı +0,040); gözle doğru — Oğuz Bey "hepsi kalsın" (3 Aralık 2026)
- G52 | tarz | Lâl sinirli; iki üretimde ŞÜPHELİ (+0,005 / +0,010); gözle doğru — Oğuz Bey "hepsi kalsın" (3 Aralık 2026)
- G53 | tarz | Lâl elbise kılıfıyla; iki üretimde KALDI (−0,001 / −0,008); gözle doğru — Oğuz Bey "hepsi kalsın" (3 Aralık 2026)
- G32 | tarz | Peri tayyör şaşkın; üç üretimde tarz −0,002 / +0,013 / +0,015; gözle doğru — Oğuz Bey "kalsın" (3 Aralık 2026)
- K2 | Boğaz'da bir otelin balo salonu. Pembe saten
Resim kapısı, 4 Aralık 2026: K11 (yan yana kol binmesi, temas yok) ve K12 (Cengo buketli, Defne itiraf ederken) — Oğuz Bey "hepsi kalsın"; K2 (balo salonu girişi, nedimeler sonraki karede) — Oğuz Bey "kalsın".
- K11 | Paravan Dedektiflik mi…! Ben Müjgan Erso
- K11 | Siz şey değil misiniz… şampuan reklamınd
- K11 | Şampuan değil, kozmetik. Kendi markamdı.
- K11 | Şampuan işte.
- K11 | Bu tayyör Lâl işi. Dikişinden tanıdım.
- K11 | On yıllık bir tayyör. Hâlâ giyiyorum.
- K11 | Tayyör de, siz de iyi muhafaza edilmişsi
- K11 | Kapı kırılmamış. Atölyenin anahtarı yaln
- K11 | Kızım Defne perişan. Organizatörüm Tolga
- K11 | Gelinlik yok diye bu saatten sonra düğün
- K11 | Olmaz tabii. Buluruz gelinliğinizi. Ücre
- K11 | Gelinlik üç yüz bin, siz elli bin. Makul
- K11 | Anlaştık. İşe gelinliğin kaybolduğu yerd
- K11 | Bu buketler de hep beni bulur!
- K11 | (masanın arkasından doğrularak) Lâl Hanı
- K11 | Canım, cumartesi salon boşalırsa sizin d
- K11 | Hiçbiri canım! Lafın gelişi.
- K11 | Tolga Bey. Gelinliği siz aldınız.
- K11 | Ben mi canım? Ben ayrılırken gelinlik ye
- K11 | Gelin hanım da yanındaydı. Bana öyle bir
- K12 | Tamam! Durun artık! Gelinliği ben aldım.
- K12 | Kerem'le evleniyoruz. Cuma sabahı, iki ş
- K12 | Annemle konuşmaya çalıştım. "Beş yüz kiş
- K12 | Gelinlik olmazsa düğünü erteler, dedim.
- K12 | Gelinlik Kurtuluş'ta, bir terzide. Kuyru
