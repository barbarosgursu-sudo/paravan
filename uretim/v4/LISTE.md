# Vaka 4 — resim listesi (Parti 1: temeller)

28 Kasım 2026, Oğuz Bey'in bilgisayarında. Hikâye: `sablon/vakalar/vaka4_diyalog.md` (bugün V6–V8 kurallarıyla denetlendi:
doğrulayıcı PASS, kapı V4 hikâye GEÇTİ). Vaka 4'ün hiç resmi yoktu; hepsi baştan (V5, V8 gibi). İstemler `uret_istem_parti1.py`
ile üretildi (`python -I uret_istem_parti1.py satir_resim.md`), `istem_kontrol.sh` çıkış 0. Benzerlik `arac_benzerlik.js 4` GEÇTİ.

**Sıra (V5'teki gibi):** Parti 1 = temeller (Peri/Cengo/Gizem kıyafet kartları, 6 konuğun temel figürü iki zeminle, 9 mekân).
Oğuz Bey onaylayınca Parti 2 (Peri/Cengo/Gizem temel figürleri karttan; konuk kıyafet kartları), sonra Parti 3 (ifadeler, nesneli
pozlar, hâller `telveli`/`salli`, detaylar D11–D13, kareler K60–K78, kart afişi). Tam liste `sablon/vakalar/vaka4_gorsel.md`'ye aynı numaralarla geçer.

**Görünüş kararları (28 Kas, Oğuz Bey; form §14, §16):** Peri diz üstü kahverengi süet çizme, **çorap yok** (KAR-23 V4 istisnası,
kırmızı stiletto yok); kırmızı eşarp vakanın tek kırmızısı. Gizem `kadife4` (hardal fitilli kadife; SATIR-43), kapanışta `kirmizi`.
Rana siyah tek kalın örgü + koyu yeşil dantel bluz; Tarık uzun yüz, güneşten açılmış kumral topuz. **Büro:** ortak A6/A7/A8 (yeni büro yok).
Formda olmayan ve tam boy kart için seçilen: Gizem `kadife4` beyaz kanvas spor ayakkabı, `kirmizi` siyah ince topuklu ayakkabı.

| # | tür | ne | anahtar | bekler |
|---|---|---|---|---|
| G1 | kıyafet kartı | Peri, deve tüyü kaşe palto (kapalı, kuşaklı) + kırmızı ipek eşarp, diz üstü kahverengi süet çizme, çorap yok (`kase`; `telveli`, `salli` bu karttan) | — | — |
| G2 | kıyafet kartı | Peri, kısa siyah triko elbise, paltosuz; aynı eşarp ve çizme (`kase_acik`) | — | G1 |
| G3 | kıyafet kartı | Cengo, eskimiş kahverengi deri ceket, siyah tişört, kot, nazar boncuğu (`deri`; `salli` bu karttan) | — | — |
| G4 | kıyafet kartı | Gizem, hardal fitilli kadife gömlek, beyaz tişört, kot (`kadife4`) | — | — |
| G5 | kıyafet kartı | Gizem, kırmızı elbise (`kirmizi`; yalnız kapanış) | — | — |
| G6 | figür | Feraye Hanım, normal (temel) — açık bej / gri-mavi | `feraye.normal` | tur |
| G7 | figür | Sadık, normal (temel) — gri-mavi / açık bej | `sadik.normal` | tur |
| G8 | figür | Tarık Bey, normal (temel) — gri-mavi / açık bej | `tarik.normal` | tur |
| G9 | figür | Rana, normal (temel) — açık bej / gri-mavi | `rana.normal` | tur |
| G10 | figür | Zerrin, normal (temel) — açık bej / gri-mavi | `zerrin.normal` | tur |
| G11 | figür | Şebnem Hanım, normal (temel) — gri-mavi / açık bej | `sebnem.normal` | tur |
| G12 | arka plan | Kuytu Kafe içi: bodrum, pencere önünde üç masa, kitap rafı, tezgâha dönük kamera | `A30` | — |
| G13 | arka plan | Kuytu, arka köşe: mor örtülü fal masası, ters fincanlar, mum | `A30b` | G12 |
| G14 | arka plan | Kuytu, tezgâh: kahve öğütücü, fincanlar, arka kapı (sabah) | `A30c` | G12 |
| G15 | arka plan | Kuytu, salı akşamı kapanış: pencere karanlık, sandalyeler masalarda (G12'nin açısı) | `A30d` | G12 |
| G16 | arka plan | Cihangir yokuşu: basamaklarla inilen kafe kapısı (yazısız tabela), sokak kedileri | `A31` | — |
| G17 | arka plan | Rana'nın tarot dükkânı: mum, kadife masa, camdan karşıda kafe kapısı | `A32` | — |
| G18 | arka plan | Dizi stüdyosu mutfak dekoru: ışıklar, bakır tencerede karnıyarık | `A33` | — |
| G19 | arka plan | Kuytu'nun arka avlusu: telve bidonları, taş zemin, saksılar | `A34` | — |
| G20 | arka plan | Cihangir merdivenleri, akşam: tırabzanlı dik taş basamaklar (kapak V4) | `A35` | — |

**Satır dökümü:** `satir_resim.md` (dört kapı yolu: 0 soz dogru, 1 aksam zayif, 2 ilham tarik, 3 cozmez4 rana; OTO 15 · İŞ 0 · SOR 0).

## Parti 2 (28 Kasım 2026): temel figürler karttan, konukların kıyafet kartları

Zeminler `zemin.tsv` (kart ve temellerden `arac_zemin.py`; Peri, Cengo, Gizem açık bej). İstemler `uret_istem_parti2.py`, `istem_kontrol.sh` çıkış 0.
Gizem'in `kadife4` hâlleri (`kadife4_isveli`, `kadife4_kahve`) Parti 3'te kart G4'ten; oyunda düz `gizem.kadife4` satırı yok.
Konuk kartlarının belden aşağısı formda yok, Oğuz Bey'in onayına: Feraye uzun koyu elbise + siyah babet · Sadık siyah pantolon +
siyah ayakkabı · Tarık açık bej keten pantolon + kahverengi loafer · Rana uzun koyu yeşil etek + siyah kısa bot · Zerrin koyu gri
pantolon + siyah spor ayakkabı · Şebnem siyah pantolon + siyah aşçı ayakkabısı.

| # | tür | ne | anahtar | bekler |
|---|---|---|---|---|
| G21 | figür | Peri, deve tüyü kaşe palto + kırmızı eşarp, normal (temel; açık bej) | `peri.kase.normal` | G1 |
| G22 | figür | Peri, kısa siyah triko elbise, paltosuz, normal (temel; açık bej) | `peri.kase_acik.normal` | G2 |
| G23 | figür | Cengo, kahverengi deri ceket + nazar boncuğu, normal (temel; açık bej) | `cengo.deri.normal` | G3 |
| G24 | figür | Gizem, kırmızı elbise (bu kıyafetin temeli; açık bej) | `gizem.kirmizi` | G5 |
| G25 | kıyafet kartı | Feraye Hanım (tam boy) | — | G6 |
| G26 | kıyafet kartı | Sadık (tam boy) | — | G7 |
| G27 | kıyafet kartı | Tarık Bey (tam boy) | — | G8 |
| G28 | kıyafet kartı | Rana (tam boy) | — | G9 |
| G29 | kıyafet kartı | Zerrin (tam boy) | — | G10 |
| G30 | kıyafet kartı | Şebnem Hanım (tam boy) | — | G11 |

## Parti 3 (28 Kasım 2026): 3a ifadeler ve nesneli pozlar G31–G64 (satırların istediği — SATIR-35), 3b detaylar G65–G67, kareler G68–G86, kart afişi G87

İstemler `uret_istem_parti3a.py`, `uret_istem_parti3b.py`; satır dökümü konuk görünüşleri değiştikten sonra yeniden alındı (İŞ 0 · SOR 0).
Referanslar: `referanslar/peri_kase_bas.png` (G21'in baş kırpığı), `buro_a6.png` / `buro_a8.png` (ortak büro), şeritler
`serit_feraye_tarik_rana_zerrin_sadik.jpg`, `serit_feraye_sadik_tarik_rana.jpg`; büro kapısı `../v6/referanslar/buro_koridor.jpg` (KAR-25).
Hâl temelleri: `peri.telveli.kas` G38, `peri.salli.normal` G39. Formdaki Cengo şallı figürü satırlarda yok (yalnız K65, K69 karelerinde).
`istem_kontrol.sh` çıkış 0.

| # | tür | ne | anahtar | bekler |
|---|---|---|---|---|
| G31 | figür | Peri, kase, kaşı kalkık | `peri.kase.kas` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G32 | figür | Peri, kase, meraklı | `peri.kase.merakli` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G33 | figür | Peri, kase, mahcup (zayıf kanıt) | `peri.kase.utanmis` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G34 | figür | Peri, kase, boş fincanın içine bakıyor | `peri.kase.fincan` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G35 | figür | Peri, kase, tavandaki kameraya bakıyor | `peri.kase.kamera` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G36 | figür | Peri, kase_acik, kaşı kalkık | `peri.kase_acik.kas` | G2 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G37 | figür | Peri, kase_acik, meraklı | `peri.kase_acik.merakli` | G2 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G38 | figür | Peri, telveli, telveye bulanmış, kaşı kalkık (bu hâlin temeli) | `peri.telveli.kas` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır) |
| G39 | figür | Peri, salli, telveli, mor şala sarınmış (bu hâlin temeli) | `peri.salli.normal` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır), G38 |
| G40 | figür | Peri, salli, şallı, kaşı kalkık | `peri.salli.kas` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır), G39 |
| G41 | figür | Peri, salli, şallı, kıskanç | `peri.salli.kiskanc` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır), G39 |
| G42 | figür | Peri, salli, şallı, şaşırmış | `peri.salli.sasirmis` | G1 (kart), `referanslar/peri_kase_bas.png` (hazır), G39 |
| G43 | figür | Cengo, deri, gülen | `cengo.deri.gulen` | G23, G3 (onaylı) |
| G44 | figür | Cengo, deri, kaşı kalkık | `cengo.deri.kas` | G23, G3 (onaylı) |
| G45 | figür | Cengo, deri, yumuşak | `cengo.deri.yumusak` | G23, G3 (onaylı) |
| G46 | figür | Gizem, kadife4, işveli | `gizem.kadife4_isveli` | G4 (kart) |
| G47 | figür | Gizem, kadife4, kahve tepsisi | `gizem.kadife4_kahve` | G4 (kart) |
| G48 | figür | Gizem, kırmızı, işveli | `gizem.kirmizi_isveli` | G24 (onaylı temel) |
| G49 | figür | Feraye Hanım, çökmüş (itiraf ediyor) | `feraye.cokmus` | G6 (onaylı temel) |
| G50 | figür | Feraye Hanım, dertli (anlatıyor) | `feraye.dertli` | G6 (onaylı temel) |
| G51 | figür | Feraye Hanım, fincana bakıp fal söylüyor | `feraye.fal` | G6 (onaylı temel) |
| G52 | figür | Feraye Hanım, fincanı tabağına ters çeviriyor | `feraye.fincan` | G6 (onaylı temel) |
| G53 | figür | Feraye Hanım, kaçamak (yüzüklerini çeviriyor) | `feraye.kacamak` | G6 (onaylı temel) |
| G54 | figür | Feraye Hanım, öfkeli | `feraye.ofkeli` | G6 (onaylı temel) |
| G55 | figür | Rana, alaycı | `rana.alayci` | G9 (onaylı temel) |
| G56 | figür | Rana, tarot kartı karıştırıyor | `rana.kart` | G9 (onaylı temel) |
| G57 | figür | Sadık, itiraf (yakalanmış) | `sadik.itiraf` | G7 (onaylı temel) |
| G58 | figür | Sadık, ağzına kadar dolu telve kovası taşıyor | `sadik.kova` | G7 (onaylı temel) |
| G59 | figür | Sadık, elinde tepsi | `sadik.tepsi` | G7 (onaylı temel) |
| G60 | figür | Şebnem Hanım, gergin | `sebnem.gergin` | G11 (onaylı temel) |
| G61 | figür | Şebnem Hanım, elinde tahta kaşık | `sebnem.kasik` | G11 (onaylı temel) |
| G62 | figür | Tarık Bey, öfkeli | `tarik.ofkeli` | G8 (onaylı temel) |
| G63 | figür | Tarık Bey, elinde telefon ve yeşil smoothie | `tarik.telefon` | G8 (onaylı temel) |
| G64 | figür | Tarık Bey, mahcup (itiraf) | `tarik.utanmis` | G8 (onaylı temel) |
| G65 | detay | Detay: Feraye'nin telefonu, ekranda bir mesaj balonu | `D11` | referanslardaki onaylı resimler |
| G66 | detay | Detay: tarot kartı, yıldırım çarpmış kule | `D12` | referanslardaki onaylı resimler |
| G67 | detay | Detay: tezgâhın altında boş alüminyum lokanta kabı | `D13` | referanslardaki onaylı resimler |
| G68 | ara kare | Dördüncü duvar: Cengo doğrudan kameraya bakıyor; arkada Feraye fincanla, Peri eşarbına dokunuyor | `K60` | referanslardaki onaylı resimler |
| G69 | ara kare | Giriş (çekicilik): Peri paltosuz, kısa siyah triko elbise, bacak bacak üstüne; Feraye bakıyor; Cengo | `K61` | referanslardaki onaylı resimler |
| G70 | ara kare | Salı akşamı kafe: Feraye, Tarık, Rana, Zerrin pencere önünde; Sadık tepsiyle; Peri ve Cengo karşılarında | `K62` | referanslardaki onaylı resimler |
| G71 | ara kare | Yüzleşme: Sadık'ın önlük cebi titriyor, tepsideki fincanlar şıngırdıyor (yakın) | `K63` | referanslardaki onaylı resimler |
| G72 | ara kare | Yüzleşme: herkes Sadık'a dönmüş; Sadık tepsiyi bırakıp arka kapıya koşuyor | `K64` | referanslardaki onaylı resimler |
| G73 | ara kare | Kovalamaca 1: Cengo mor şala dolanmış, yere kapaklanmış; şal başında, boncuk alnında | `K65` | referanslardaki onaylı resimler |
| G74 | ara kare | Kovalamaca 2: Peri telve yığınının içinde oturmuş, devrik bidon; Sadık kaçıyor | `K66` | referanslardaki onaylı resimler |
| G75 | ara kare | Kovalamaca 3: Peri tırabzandan kayarak iniyor, telveli; aşağıda Sadık | `K67` | referanslardaki onaylı resimler |
| G76 | ara kare | Kovalamaca 4: Peri'nin çizmesi havada, Sadık'ın kafasına iniyor; telefon basamaklarda | `K68` | referanslardaki onaylı resimler |
| G77 | ara kare | Kovalamaca sonu: şallı Cengo Sadık'ın üstünde oturuyor; Peri tek çizmeyle, çenesi havada | `K69` | referanslardaki onaylı resimler |
| G78 | ara kare | Karar sorusu (seçim karesi): Feraye şalı Peri'nin telveli omuzlarına atıyor, telveye eğilmiş | `K70` | referanslardaki onaylı resimler |
| G79 | ara kare | Kapanış: Gizem kapıda kırmızı elbiseyle; Peri şala sarınmış masada | `K71` | referanslardaki onaylı resimler |
| G80 | ara kare | Kapanış: Cengo sessiz, Gizem'e sonra Peri'nin eşarbına bakıyor | `K72` | referanslardaki onaylı resimler |
| G81 | ara kare | Kapanış (bağ düşük): nazar boncuğu Peri'nin masasında; Cengo kapıda çıkıyor | `K73` | referanslardaki onaylı resimler |
| G82 | ara kare | Kapanış (bağ yüksek): Cengo Peri'nin fincanını tabağına kapatıyor; Peri bakıyor; Gizem arkada | `K74` | referanslardaki onaylı resimler |
| G83 | ara kare | Karar (polise teslim): karakol; masada zarflar ve telefon; Sadık bir polisin yanında; Tarık ve Şebnem ifade veriyor | `K75` | referanslardaki onaylı resimler |
| G84 | ara kare | Karar (uzaklaştır): sabah Cihangir; kapının eşiğinde isimsiz zarf; arkada Sadık sırt çantasıyla merdivenlerden iniyor | `K76` | referanslardaki onaylı resimler |
| G85 | ara kare | Karar (dosyayı sakla): büro; Peri'nin çekmecesi yarı açık, içinde Sadık'ın telefonu; masada zarf | `K77` | referanslardaki onaylı resimler |
| G86 | ara kare | Karar (gerçeği söyle): Şebnem'in kapısında Peri zarfını uzatıyor; Şebnem alıyor, yüzünde rahatlama | `K78` | referanslardaki onaylı resimler |
| G87 | kart afişi | Kart afişi: Falcı | `KART_V4` | referanslardaki onaylı resimler · GOMME-21…27, BILGI-14…16: kadro = Peri, Cengo + müşteri Feraye + üç şüpheli (Sadık, Tarık, Rana); şüpheliler eşit; yöntem nesneleri yasak; Peri'nin dekolteli temeli verilmez (baş kırpığı + kart). |
