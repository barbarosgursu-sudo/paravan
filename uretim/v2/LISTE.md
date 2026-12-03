# Vaka 2 — resim listesi (Parti 1: temeller)

3 Aralık 2026, Oğuz Bey'in bilgisayarında. **Vaka 2'nin bütün resimleri baştan** (Oğuz Bey: "V6, 7 ve 8'de geçerli kurallar üzerinden";
V4, V5 gibi). Hikâye `sablon/vakalar/vaka2_diyalog.md` (bugün kapı V2 hikâye GEÇTİ, metinde eksik yok). İstemler `uret_istem_parti1.py`
ile üretildi (`python -I uret_istem_parti1.py satir_resim.md`), `istem_kontrol.sh` çıkış 0. Benzerlik `arac_benzerlik.js 2` GEÇTİ.
Eski Bülent istemleri (G64/G64z) `eski/`'de; yeni Bülent G9.

**Sıra (V4'teki gibi):** Parti 1 = temeller (Peri ve Cengo kıyafet kartları, 8 konuğun temel figürü iki zeminle, 9 mekân).
Oğuz Bey onaylayınca Parti 2 (Peri `tayyor` ve Cengo `takim` temel figürleri karttan; konuk kıyafet kartları), sonra Parti 3
(ifadeler — SATIR-35, nesneli pozlar `defne.bardak`, `lal.kilif`, `cengo.takim.buket`; hâller `kremali`, `ortulu`; nedime; detaylar D6, D7;
kareler K19–K35; kart afişi). Tam liste `sablon/vakalar/vaka2_gorsel.md`'ye aynı numaralarla geçer.

**Görünüş kararları (3 Aralık 2026):** Peri zümrüt yeşili tayyör, ince ten rengi çorap (ISTEM-20), kırmızı stiletto, tek inci küpe, sıkı topuz.
Cengo ödünç lacivert takım, bordo kravat. Gizem V2'de yok. **Benzerlik aracı (SEZON-26) DURDU → dört konuğun görünüşü değişti** (form §4/§16,
diyalog anlatısı, `adaylar.tsv`): Lâl bembeyaz küt saç + koyu mor kalem elbise, gözlüksüz (Nesrin, Zerrin); Tolga ufak tefek, sarı kıvırcık,
turuncu yelek + papyon (Ercan); Gülsüm ince uzun, kır at kuyruğu, zeytin yeşili kazak + kolluk, gözlüksüz (Süheyla, Nesrin); Sarkis tombul,
gür kabarık kır saç (Vedat, İsmet, Tahsin, Yusuf). Elde nesne yalnız tek figürlü konukta ve satır istiyorsa: Gülsüm çay bardağı, Saadet börek
tepsisi, Bülent anahtar demeti, Tolga tablet.

| # | tür | ne | anahtar | bekler |
|---|---|---|---|---|
| G1 | kıyafet kartı | Peri, zümrüt yeşili tayyör, ince ten rengi çorap, kırmızı stiletto, inci küpe, sıkı topuz (`tayyor`; `kremali`, `ortulu` bu karttan) | — | — |
| G2 | kıyafet kartı | Cengo, ödünç lacivert takım (kısa kol/paça), beyaz gömlek, bordo kravat (`takim`; `buket` bu karttan) | — | — |
| G3 | figür | Müjgan Hanım, normal (temel) — gri-mavi / açık bej | `mujgan.normal` | tur |
| G4 | figür | Defne, normal (temel) — gri-mavi / açık bej | `defne.normal` | tur |
| G5 | figür | Lâl Hanım, normal (temel) — açık bej / gri-mavi | `lal.normal` | tur |
| G6 | figür | Gülsüm, çay bardağıyla (tek figür) — açık bej / gri-mavi | `gulsum.normal` | tur |
| G7 | figür | Saadet Hanım, örtülü börek tepsisiyle (tek figür) — açık bej / gri-mavi | `saadet.normal` | tur |
| G8 | figür | Tolga, tabletle (temel) — gri-mavi / açık bej | `tolga.normal` | tur |
| G9 | figür | Bülent (vale), anahtar demetiyle (tek figür) — gri-mavi / açık bej | `bulent.normal` | tur |
| G10 | figür | Sarkis Usta (tek figür) — açık bej / gri-mavi | `sarkis.normal` | tur |
| G11 | arka plan | Lâl'in atölyesi, salon: boy aynası, iki boş manken, kumaş topları | `A15` | — |
| G12 | arka plan | Atölye, prova odası: çıplak manken, örtü sandalyede, arka kapı | `A16` | G11 |
| G13 | arka plan | Atölyenin arka avlusu: tabure, çaydanlık, demir bahçe kapısı | `A17` | G11 |
| G14 | arka plan | Teşvikiye, atölyenin sokağı: vale kürsüsü, anahtar panosu | `A18` | — |
| G15 | arka plan | Ersoy'ların salonu, Nişantaşı: avize, tül perde, orkide | `A19` | — |
| G16 | arka plan | Otel balo salonu: balon kemeri, dans pisti, Boğaz, beş katlı pasta | `A20` | — |
| G17 | arka plan | Balo salonu, ters açı: istifli sandalyeler, örtü yığını, çift kanatlı kapı | `A20b` | G16 |
| G18 | arka plan | Otelin pasta mutfağı: çelik tezgâh, beş katlı pasta, ıslak zemin | `A21` | G16 |
| G19 | arka plan | Sarkis Usta'nın dükkânı: dikiş makinesi, kuyruğu sökülmüş gelinlik | `A22` | — |

**Satır dökümü:** `satir_resim.md` (kapının dört yolu, 3 Aralık 16:22: 0 ortu dogru, 1 vale zayif, 2 terzi lal, 3 defne tolga; OTO 11 · İŞ 0 · SOR 0).

## Parti 2 (3 Aralık 2026 akşam; Parti 1 19/19 onaylı)

İstemler `uret_istem_parti2.py` ile (`python -I uret_istem_parti2.py satir_resim.md`), `istem_kontrol.sh` çıkış 0. Zeminler `arac_zemin.py`
ile `zemin.tsv`'de: Peri `tayyor`/`kremali`/`ortulu` ve Cengo `takim` açık bej. **Müjgan'da araç iki zemine de riskli dedi**
(bej %6,0, gri-mavi %5,6; sınır %5) — onaylı G3 yapay zekâ kesimiyle temiz kesildi; karar Oğuz Bey'de (Parti 3'ten önce).

| # | tür | ne | anahtar | bekler |
|---|---|---|---|---|
| G20 | figür | Peri, zümrüt yeşili tayyör, normal (temel), açık bej | `peri.tayyor.normal` | G1 |
| G21 | figür | Cengo, ödünç lacivert takım, normal (temel), açık bej | `cengo.takim.normal` | G2 |
| G22 | kıyafet kartı | Müjgan: krem ipek elbise dizin üstünde, altın topuklu ayakkabı | — | G3 |
| G23 | kıyafet kartı | Defne: bej yüksek bel dar pantolon, ten rengi ince topuklu sandalet | — | G4 |
| G24 | kıyafet kartı | Lâl: mor kalem elbise dizin altında, siyah stiletto | — | G5 |
| G25 | kıyafet kartı | Gülsüm: önlük dize, koyu gri pantolon, siyah düz ayakkabı | — | G6 |
| G26 | kıyafet kartı | Saadet: bordo kadife elbise baldır ortası, ten çorap, siyah alçak topuk | — | G7 |
| G27 | kıyafet kartı | Tolga: lacivert dar pantolon, kahverengi bağcıksız ayakkabı | — | G8 |
| G28 | kıyafet kartı | Bülent: siyah pantolon, siyah bağcıklı ayakkabı | — | G9 |
| G29 | kıyafet kartı | Sarkis: koyu gri pileli pantolon, eski kahverengi ayakkabı | — | G10 |

## Parti 3 (3 Aralık 2026 gece; Parti 1 ve 2 onaylı, 29 resim)

İstemler `uret_istem_parti3a.py` (figürler G30–G56) ve `uret_istem_parti3b.py` (detaylar, kareler, kart afişi G57–G76); `istem_kontrol.sh` çıkış 0. Satır dökümü kapının son çalışmasından yenilendi (Lâl ve Tolga anlatısı). Referanslar `referanslar/`: Peri tayyör baş kırpığı (G20'den), büro A5b/A6/A7/A8, şerit Müjgan–Defne–Lâl–Tolga. **Nedime yeni konuk:** `adaylar.tsv`, benzerlik GEÇTİ (önce Gizem/Dilek'e benzedi, değişti); temel G55 + G55z, kart G56. Sıra: G36 (örtülü temel) G37–G40 ve karelerden (G66, G72) önce; G55→G56→nedimeli kareler (G61, G62, G65, G73).

| # | tür | ne | anahtar |
|---|---|---|---|
| G30 | figür | Peri, tayyor, kaşı kalkık | `peri.tayyor.kas` |
| G31 | figür | Peri, tayyor, meraklı, soruyor | `peri.tayyor.merakli` |
| G32 | figür | Peri, tayyor, şaşırmış (kapı çalınıyor) | `peri.tayyor.sasirmis` |
| G33 | figür | Peri, tayyor, mahcup (zayıf kanıt) | `peri.tayyor.utanmis` |
| G34 | figür | Peri, tayyor, içi acıyor, ciddi | `peri.tayyor.aci` |
| G35 | figür | Peri, kremali, kremalı, sinirli (pastadan sonra) | `peri.kremali.sinirli` |
| G36 | figür | Peri, ortulu, masa örtüsüne sarılı (bu hâlin temeli) | `peri.ortulu.normal` |
| G37 | figür | Peri, ortulu, örtülü, kaşı kalkık | `peri.ortulu.kas` |
| G38 | figür | Peri, ortulu, örtülü, şaşırmış | `peri.ortulu.sasirmis` |
| G39 | figür | Peri, ortulu, örtülü, sinirli | `peri.ortulu.sinirli` |
| G40 | figür | Peri, ortulu, örtülü, mahcup | `peri.ortulu.utanmis` |
| G41 | figür | Cengo, takım, kaşı kalkık | `cengo.takim.kas` |
| G42 | figür | Cengo, takım, gülen | `cengo.takim.gulen` |
| G43 | figür | Cengo, takım, yumuşak | `cengo.takim.yumusak` |
| G44 | figür | Cengo, takım, elinde gelin buketi | `cengo.takim.buket` |
| G45 | figür | Müjgan Hanım, süzüyor, kaşı kalkık | `mujgan.kas` |
| G46 | figür | Müjgan Hanım, öfkeli, telaşlı | `mujgan.ofkeli` |
| G47 | figür | Defne, gergin | `defne.gergin` |
| G48 | figür | Defne, itiraf (patlıyor) | `defne.itiraf` |
| G49 | figür | Defne, panik, yalınayak | `defne.panik` |
| G50 | figür | Defne, elinde su bardağı (sıkıyor) | `defne.bardak` |
| G51 | figür | Lâl Hanım, kaşı kalkık (kim olduğunu kestiremiyor) | `lal.kas` |
| G52 | figür | Lâl Hanım, sinirli (hırsız yaptılar) | `lal.sinirli` |
| G53 | figür | Lâl Hanım, elinde siyah elbise kılıfı | `lal.kilif` |
| G54 | figür | Tolga, sinirli, savunmada | `tolga.sinirli` |
| G55 | figür | Nedime, normal (temel) | `nedime.normal` |
| G56 | kıyafet kartı | Nedime (kıyafet kartı) | — |
| G57 | detay | Detay: el örtüyü kaldırıyor, manken boş | `D6` |
| G58 | detay | Detay: kuyruğu yarı sökülmüş gelinlik | `D7` |
| G59 | ara kare | Giriş: Peri masanın kenarında bacak bacak üstüne; Müjgan süzüyor; Cengo kravatına bakıyor | `K19` |
| G60 | ara kare | Konuşma: kapıda tepsili Saadet ve Cengo; Peri masanın altında saklanmış | `K20` |
| G61 | ara kare | İpucu prova: Cengo kolunda nedimeyle balon kemerinin altında; Peri kapıda kollarını kavuşturmuş | `K21` |
| G62 | ara kare | Kovalamaca 1: Defne nedimelerin arasından fırlıyor; Cengo balon kemerine dolanmış, balonlar patlıyor | `K22` |
| G63 | ara kare | Kovalamaca 2: Peri beş katlı pastanın içine oturmuş | `K23` |
| G64 | ara kare | Kovalamaca 3: kremalı Peri pistte buz pateni gibi kayıyor, bir bacağı havada | `K24` |
| G65 | ara kare | Kovalamaca 4: Defne pirinçte kaymış, örtü yığınına düşmüş; Cengo buketle yetişiyor | `K25` |
| G66 | ara kare | Kovalamaca sonu: Peri masa örtüsüne sarınmış; Cengo parmağındaki kremayı tadıyor | `K26` |
| G67 | ara kare | Karar (anneye anlat): cumartesi düğün; Defne uzun kuyruklu gelinlikle, Müjgan gururlu | `K27` |
| G68 | ara kare | Karar (nikâhtan sonra): terzide Defne kuyruğu kesilmiş kısa gelinlikle; Peri ve Sarkis Usta | `K28` |
| G69 | ara kare | Karar (yüz yüze): boş balo salonunda Müjgan ve Defne bir masada konuşuyor | `K29` |
| G70 | ara kare | Karar (Defne'nin parası): Lâl Hanım atölyesinde yalnız, iki boş mankenin arasında | `K30` |
| G71 | ara kare | Kapanış (bağ yüksek): Cengo kravatı gevşek, merdivende gülümseyerek dönüp bakıyor | `K31` |
| G72 | ara kare | Kapanış (bağ düşük): akşam büro; masada çözülmüş bordo kravat ve börek tepsisi; Peri örtüye sarılı, tek başına | `K32` |
| G73 | ara kare | Yüzleşme açılışı: son prova; Defne sıranın başında, dört nedime, Tolga, Lâl | `K33` |
| G74 | ara kare | Yüzleşme, kaçıştan önce: herkes Defne'ye dönüyor; Defne sandaletlerini çıkarıp koşuyor | `K34` |
| G75 | ara kare | Atölyeye geliş: atölyenin kapısında faturayla bekleyen kumaşçının adamı | `K35` |
| G76 | kart afişi | Kart afişi: Gelinlik | `KART_V2` |
