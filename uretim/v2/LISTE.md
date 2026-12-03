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

