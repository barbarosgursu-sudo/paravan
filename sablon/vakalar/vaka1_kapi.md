# Vaka 1 — kapı kaydı

Kapı aracı (`kaynak/arac_kapi.js`) bu dosyayı okur. Vaka başına bir kez yazılır; figür ya da metin değişince güncellenir.
Kurallar ve gerekçeleri `arac_kapi.js`'in başında. Vaka 1 kapıya 24 Kasım 2026'da girdi (elden geçirme, Barbaros).

## yollar

Kapının oynattığı yollar (her şüpheli ve her ipucu yolu en az bir kez): `- <karar> <ipucu yolu> <suçlama>`,
`arac_yeni_tur.js` argümanları (ipucu yolları `vaka1_tur.md`'de).

- 0 set dogru
- 1 dukkan zayif
- 2 kisa kemal
- 3 bebek tuba

## eş söz

Anlatıda kişiyi adı yerine anan sözler (adın kendisi kanondan otomatik). Yalnız kesin olanlar; her çekim ayrı yazılır.

- asistan: kız

## poz

Her figür pozu için: **hedef**, **bakış** (`karşı` / `yan` / `aşağı`), **konuşur**, **görünüş** (biçim `vaka6_kapi.md`).
6 Aralık 2026 gece figürlere tek tek bakılarak yazıldı (Claude, Oğuz Bey'in bilgisayarı); sahibi düzeltebilir.

| anahtar | hedef | bakış | konuşur | görünüş |
|---|---|---|---|---|
| asistan.normal | — | karşı | hayır | kulaklık, gözlük, yol gösteriyor |
| cayci.normal | muhatap | karşı | hayır | tabaklı çay bardağı |
| cengo.gulen | — | karşı | hayır | cepte bordo kumaş |
| cengo.kas | — | karşı | hayır | kollar kavuşmuş, cepte bordo kumaş |
| cengo.normal | — | karşı | hayır | eller cepte, cepte bordo kumaş |
| cengo.yumusak | — | karşı | hayır | eller cepte, cepte bordo kumaş |
| kemal.normal | — | karşı | hayır | sarı muşamba, lastik önlük, boyalı eller |
| kemal.ofkeli | — | karşı | hayır | sarı muşamba, lastik önlük, boyalı eller, yumruk |
| kemal.sokak | — | karşı | hayır | yeşil kazak, eller belde |
| kemal.sokak_ofkeli | — | karşı | hayır | yeşil kazak, yumruk |
| peri.balikli.istavrit | — | karşı | hayır | ıslak, balık pulu, istavrit, manto açık |
| peri.balikli.sinirli | — | karşı | hayır | ıslak, balık pulu, manto açık |
| peri.manto.aci | — | karşı | hayır | manto açık, kollar kavuşmuş |
| peri.manto.islak | — | karşı | hayır | ıslak, manto açık |
| peri.manto.kas | — | karşı | hayır | kuşak bağlı |
| peri.manto.merakli | — | karşı | hayır | kuşak bağlı |
| peri.manto.normal | — | karşı | hayır | kuşak bağlı |
| peri.manto.sinirli | — | karşı | hayır | kuşak bağlı, eller belde |
| peri.manto.tel | — | karşı | hayır | kuşak bağlı, avucu açık |
| peri.manto.telefon | — | karşı | hayır | kuşak bağlı, telefon |
| peri.manto.utanmis | — | karşı | hayır | kuşak bağlı |
| peri.mantosuz.kas | — | karşı | hayır | krem bluz, kollar kavuşmuş |
| peri.mantosuz.normal | — | karşı | hayır | krem bluz |
| peri.mantosuz.sinirli | muhatap | karşı | evet | krem bluz, parmağıyla gösteriyor |
| riza.dertli | — | karşı | hayır | kasket elinde |
| riza.normal | — | karşı | hayır | kasket |
| riza.ofkeli | muhatap | karşı | evet | kasket, parmağıyla gösteriyor |
| serkan.normal | — | karşı | hayır | eller cepte |
| serkan.panik | — | karşı | hayır | eller önde, bembeyaz |
| tuba.normal | — | karşı | hayır | telefon, yelek |

## kalsın

Sahibinin "kalsın" dediği bulgular (`- K<n> | <satırın başı>`). Bir daha sorulmaz.
- G3 | benzerlik | Serkan Cengo 1,48 şüpheli (G3z 1,58 KALDI, reddedildi) — uzun düz siyah saç, ince bıyık, zayıf; Cengo kısa dalgalı, sakallı, yapılı (gözle ayrı). Oğuz Bey, 6 Aralık 2026
- figur_riza_* | benzerlik | eski Rıza figürü Selim (V5) 1,57 KALDI — kasket + lacivert yelek; Onay 1'de "değişmez". Oğuz Bey, 6 Aralık 2026
- G7 | benzerlik | Serkan kıyafet kartı Cengo 1,54 şüpheli (`--kim serkan` ile) — temeldeki (G3) şüphenin aynısı; Oğuz Bey "Serkan kalsın", 6 Aralık 2026

K6 (Oğuz Bey, 6 Aralık 2026: "kalsın"): eski renk kesimiyle gömülmüş, kaynak PNG'si olmayan eski figürler — açılışla ortak, oyunda görülüp kabul edildi.
- K6 | peri.manto.normal
- K6 | peri.manto.kas
- K6 | peri.manto.sinirli
- K6 | peri.manto.utanmis
- K6 | peri.manto.merakli
- K6 | peri.manto.aci
- K6 | peri.manto.telefon
- K6 | peri.manto.islak
- K6 | peri.manto.tel
- K6 | peri.mantosuz.normal
- K6 | peri.mantosuz.kas
- K6 | peri.mantosuz.sinirli
- K6 | peri.balikli.sinirli
- K6 | peri.balikli.istavrit
- K6 | cengo.normal
- K6 | cengo.kas
- K6 | cengo.gulen
- K6 | cengo.yumusak
- K6 | riza.normal
- K6 | riza.dertli
- K6 | riza.ofkeli
- K6 | tuba.normal

K4, K2, K11 (Oğuz Bey, 6 Aralık 2026: "hepsi kalsın"): yer sözleri anlatı; Peri ile Cengo uzaktan geliyor; figür binmeleri eski Peri–Cengo resimlerinde (Ekim'den beri oyunda) ve yeni Kemal'in elinde.
- K4 | Kapıda yetmişlerinde bir adam
- K4 | Rıza Reis kapıdan çıkarken
- K4 | Aynı akşam. Büro. Pencereden
- K2 | Serkan ikisini kepengin önünde bekliyor
- K11 | Kemal Reis siz misiniz?
- K11 | Benim. Ne olacak? Rıza'nın teknesi
- K11 | Salı gece yarısı neredeydiniz, Kemal Reis?
- K11 | Teknemin başındaydım.
- K11 | Kraliçeler de arkadan giriyormuş
- K11 | Bir kelime daha ederseniz maaşınızı
- K11 | Önce bir maaş ver, sonra kes.
- K11 | (istavriti havada tutarak) Bunu kime
- K11 | Akşam yemeği çıktı.
- K11 | Kapı kimseyi sevmez, Peri.
- K11 | Rıza Reis "oğluma söylemeyin" dedi.
- K11 | Söylemiyoruz, Peri. Yalnız soruyoruz.
