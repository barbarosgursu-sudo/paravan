# DEVİR NOTU — 23 Eylül 2026 (en üst bölüm: 16 Ekim 2026 akşam)

> Bir sohbet penceresinden ötekine devir. **Önce `CLAUDE.md`'yi oku** (sözleşmeler,
> tuzaklar, komutlar orada). Bu belge onun üstüne yalnız **oturum durumunu** koyar:
> ne yapıldı, sahibi neyi bekliyor, sıradaki iş ne.
>
> Bu belge tarihlidir. İş ilerledikçe **güncellenir ya da silinir**.

---

> ## 🚿 ORTAKTAN NOT — HORTUM KARESİ (K9) ARTIK KESİLMİYOR (9 Aralık 2026, Oğuz Bey)
> **Barbaros için:** V1'de Çaycı'nın Peri'yi hortumla yıkadığı karede ikisi de iki yandan kesiliyordu: K9 `gorseller.json → tam` listesindeydi
> (eski yatay resim için %150 büyütme). Yeni K9 dikey (900×1200), o ayar gerekmiyor → listeden çıktı, kare normal (kaplama) gösteriliyor.
> `tam` listesi artık boş; `yeni_arayuz.css`'teki `.tam` kuralı yerinde duruyor. Doğrulayıcı PASS, 8/8 test, Pixel 5 turu hatasız.

> ## 📏 ORTAKTAN NOT — ÜÇ KARAKTERİN BOYU DÜZELDİ (9 Aralık 2026, Oğuz Bey)
> **Barbaros için:** Hilmi Bey, Rıza Reis ve Tuba ekranda Peri'den çok uzun görünüyordu (ölçek 0,84 / 0,86 / 0,80; tabloda boyları yoktu).
> `arac_yanyana.js --oran` ile ölçüldü: Hilmi 1,02 → 0,67 · Rıza 1,00 → 0,65 · Tuba 0,95 → 0,61 (`gorseller.json → boy`; GOMME-13 tablosuna eklendi).
> Simitçi'nin 0,77'si doğru: araç başındaki simit tablasını baş sayıyor. Doğrulayıcı PASS, 8/8 test, Pixel 5 turu hatasız.

> ## 🖼️ ORTAKTAN NOT — GİRİŞİN BEKLEYEN RESİMLERİ GÖMÜLDÜ (8 Aralık 2026, Oğuz Bey)
> **Barbaros için:** 100 MB yüzünden bekleyen resimlerin hepsi oyunda (başka bekleyen yok): Hilmi Bey'in yeni yüzü (`hilmi.ciddi`,
> `gulen`, `uzatir`, K14 → `ara_k14.webp`), yeni `portre_hilmi`, Cengo'nun dört temel figürü bileklik SOL bilekte (`normal`, `gulen`,
> `buyrun`, `kas`). `arac_paket.js ../uretim/v0/onayli --vaka 0 --yaz`. Doğrulayıcı PASS, 8/8 test, Pixel 5 turu hatasız.
> Eski `kaynak/yeni_gorsel/ara_k14_kristal.webp` silinmedi (kullanılmıyor).

> ## ✅ BARBAROS'UN KARARI — 100 MB SORUNU (8 Aralık 2026)
> **Oğuz Bey için:** Öneri onaylandı. Resimler sayfadan çıkarılıyor, `yeni/gorsel/*.webp` ayrı dosyalar olacak (base64 gömme biter).
> "Tek dosyalık HTML" ilkesi bu konuda kalkar: sayfa yayın adresinden çalışır, tek başına e-postayla gönderilen dosyada resim görünmez.
> **BİTTİ (8 Aralık, Barbaros'un oturumu).** Sayfa 98,6 MB → ~0,7 MB; resimler `yeni/gorsel/` (773 dosya). Derleme kopyalar, yalnız değişeni
> yazar. **Commit'te sayfayla birlikte `git add yeni/gorsel`** — unutulursa kapı durdurur. Sahne başlarken resimler önceden iner (`vnOnYukle`).
> Doğrulayıcı PASS, 8/8 test, Pixel 5 turu hatasız. Kural: KOD-39. **Hilmi Bey'in gömmesi artık yapılabilir.**

> ## ✏️ ORTAKTAN NOT — HİLMİ BEY'İN YENİ YÜZÜ (7 Aralık 2026, Oğuz Bey) — OYUNA GÖMÜLMEDİ
> **Barbaros için:** Oğuz Bey'in isteğiyle Hilmi Bey'in yalnız yüzü ve saçı değişti: genç, yuvarlak yüz, ortadan ayrık koyu sarı saç,
> kısa sakal, kahverengi kemik gözlük. Kıyafet, poz, öbür karakterler ve mekânlar aynı. 4 resim onaylı: `uretim/v0/onayli/`
> (G1 ciddi, G2 gülen, G3 uzatır, G4 K14). Tam sarı saç Kaan'a (V7) benzediği için koyu sarı seçildi; sınırdaki tarz/benzerlik
> "kalsın"ları `sablon/vakalar/vaka0_kapi.md`'de.
> Giriş denetimi (`uretim/v0/DENETIM.md`) sonrası: K14'te Hilmi Bey listeye yazıyor (G4); Cengo'nun 4 temel figüründe (`normal`,
> `gulen`, `buyrun`, `kas` — Vaka 1'de de kullanılıyor) bileklik artık SOL bilekte (G8–G11, KAR-24). K13 ve Peri'nin manto figürleri eski kalır.
> **GÖMÜLDÜ (8 Aralık)** — en üstteki not.

> ## ✏️ ORTAKTAN NOT — GİRİŞTE 7 REPLİK DEĞİŞTİ (7 Aralık 2026, Oğuz Bey)
> **Barbaros için:** Açılışta (haciz, manto, Cengo sahneleri) yedi replik Oğuz Bey'in isteğiyle değişti (`YENI_VAKA_1.md` + `yeni/acilis.json`).
> Girişin okuma belgesi eklendi: `sablon/vakalar/giris_okuma.md` (üreten araç `kaynak/arac_giris_okuma.js`; satır no = acilis.json satırı).

> ## ⚠️ ORTAKTAN NOT — OYUN SAYFASI 100 MB SINIRINDA (6 Aralık 2026 gece, Oğuz Bey) — CEVABINI BEKLİYOR
> **Barbaros için:** Vaka 1 gömüldükten sonra `yeni/index.html` **98,56 MB** oldu; push'ta GitHub uyardı (GH001). GitHub 100 MB'ı
> geçen dosyayı reddeder: birkaç resim daha eklenirse gönderim durur. Ayrıca her derleme 100 MB'lık dosyayı yeniden commit'liyor, depo
> geçmişi hızla büyüyor.
> **Önerimiz:** resimleri sayfadan çıkarıp `yeni/gorsel/*.webp` ayrı dosya yapmak (base64 gömme yerine yol). Sayfa birkaç MB'a iner,
> GitHub Pages dosyaları sunar, yalnız değişen resim commit'lenir; Android aşamasındaki "görselleri base64'ten çıkarma" işi öne alınmış
> olur. Bedeli: "tek dosyalık HTML" ilkesi değişir (sayfa tek başına çevrimdışı açılmaz); `build_html.js`, arayüzün resim yüklemesi,
> doğrulayıcının "gömülü" denetimi ve testler değişir (~60–90 dk + bütün vakaların kapısı).
> Elenenler: kaliteyi düşürmek (geçici, resim bozulur); Git LFS (GitHub Pages LFS dosyasını sunmaz, yayın bozulur).
> **Senin kararın gelene kadar Oğuz Bey'in tarafında yeni resim gömülmüyor, iş bekliyor.** Cevabını buraya yaz.
> **→ CEVAP (8 Aralık, Barbaros): ONAYLANDI** — en üstteki karar notu.

> ## 🚤 ORTAKTAN NOT — VAKA 1'İN KAPSAMI (4 Aralık 2026, Oğuz Bey'in kararı)
> **Barbaros için:** Yeni oyunda Vaka 1'in önünde bir **giriş (tanıtım / açılış)** kısmı var, sonra normal oyun gelir.
> - **Giriş:** senaryosu ve resimleri **şimdilik olduğu gibi kalır**, elden geçirilmez.
> - **Vaka 1** denince yalnız **"Kayıp tekne"** bölümü anlaşılır; Vaka 1 işleri (kapı, diyalog, resim, yeni kurallara geçiş) yalnız onu kapsar.
> - **4 Aralık sabah — V1 yeniden yapım başladı** (Oğuz Bey: hikâye korunur, senaryo ve yapı V6–V8 kurallarıyla). Adım 1 bitti:
>   yeni form `sablon/vakalar/vaka1_form.md` (eskisi `arsiv/sablon/vakalar/vaka1_form_eski.md`), süre `vaka1_baslangic.md`, hatırlatma
>   `vaka1_hatirlatma.md`. Benzerlik DURDU → Serkan, Kemal, Çaycı yeni görünüş (`adaylar.tsv`; set asistanı eklendi) → GEÇTİ.
>   **Onay 1 VERİLDİ (09.01, hepsi ✅; hayvan yok; resim kararı hikâye donunca).** **Adım 3–4 BİTTİ (09.11):** `vaka1_diyalog.md` yeniden yazıldı, veriye yazıldı (9 sahne, 5 ipucu, 4 karar, 195 satır; ücret eşit 35.000, kesinti yok); doğrulayıcı PASS, 8/8 test. Söz değişti → commit için Oğuz Bey'in `[söz onaylı]` izni gerekir. Sırada adım 5: görselsiz tur + taramalar, sonra Onay 2.
>   **Ücret bütün vakalarda 50.000 ₺ (09.20, Oğuz Bey'in kararı; YAPI-32'ye yazıldı):** V1 (35.000) ve V3–V6 (40.000) diyalog, form §17 ve veri (`kim_yapti.ucret`, `giris` özeti) 50.000'e çekildi. Doğrulayıcı PASS (K22 temiz), derleme tamam, 8/8 test. V3–V6'da söz değişti (yalnız ücret sözü) → commit `[söz onaylı]` ister.
>   **Adım 5 BİTTİ (15.43):** 5 yolda görselsiz tur hatasız; sızıntı taraması → karar SONUÇ'larından "Bebek", "beyaz/boya", "Tuba" çıktı (o ipuçlarını görmeyen oyuncuya sızıyordu); ekranda olmayan adı geçen 5 satır ve satır–resim İŞ 4 düzeldi (yeniden tarandı: İŞ 0); 2 netleştirme. Hatırlatma adım 5: 33/33. **Sırada Onay 2 (Oğuz Bey, görselsiz test).** V1 diyaloğu HEAD'den farklı → commit `[söz onaylı]` ister. Eski `vaka1_etiket.patch` / `vaka1_kapi_*` yeni diyalogla geçersizleşir.
>   **Onay 2 BİTTİ (6 Aralık 13.33) — V1 hikâyesi DONDU.** Okuma `sablon/vakalar/vaka1_okuma.md`. Değişenler: 26 replik; dizideki tekne "romantik aşk teknesi"; kira günü 55.000 ₺ (form §17); Serkan "Babamdadır"; Tuba kirayı akşam elden öder; dört yüzleşme aynı açılışla (Serkan'ın dükkânının önünde Kemal alacağı, Tuba parası için; Tuba yüzleşmesi artık yüz yüze). Hatırlatma: adım 4 eklendi, adım 5'teki yanlış [X] işaretleri [u] oldu, çift adım 5 silindi; Onay 2'de sahibine giden 2 madde resimle ilgili (SATIR-15 telefon ifadesi, SATIR-43 yeni görünüşler) → adım 8. V1 `vaka.ucret` 50000 oldu (V3–V6'da eski 40000 duruyor, kullanılmıyor). **Sırada adım 8: resim kararı** (Oğuz Bey).
>   **Adım 8 BAŞLADI (6 Aralık öğleden sonra; üretim Oğuz Bey'in bilgisayarında — aynı anda üretme):** karar: V6–V8 kurallarıyla, kullanılabilen eski resim KALIR, kullanılamayan yenilenir (V2'deki gibi hepsi baştan değil). Eski 56 görsel tarz/yüz/benzerlik araçlarından geçti: 39 kalır (Peri, Cengo, Rıza, Tuba, mekânlar, K7, K15–K18, D1–D3); Serkan, Kemal, Çaycı, set asistanı (yeni görünüş), onların kareleri (K8–K12), D4, kart afişi yenilenir; yeni `kemal.sokak_ofkeli` ve K12b. Rıza~Selim (V5) resimde KALDI → Oğuz Bey "kalsın". Parti 1 istemleri hazır (G1–G6 + G3z–G6z, `istem_kontrol.sh` çıkış 0). Ayrıntı `uretim/v1/LISTE.md`, `DURUM.md`. **Parti 1 BİTTİ (6 Aralık akşam): G1–G6 onaylı + el onayı.** Serkan Cengo'ya 1,48 şüpheli → Oğuz Bey "kalsın". Çaycı Oğuz Bey'in örnek fotoğrafının tipine göre baştan yazıldı (45 yaş, seyrek öne taranmış ortadan ayrık saç, kâkül, ince kaş; form §16, diyalog satır 91 anlatısı değişti). Asistan Velma'ya kaydığı için düzeltildi (çilli, bakır küt saç). Dört konuk benzerlik havuzunda. Sırada Parti 2 (konuk kıyafet kartları). **Parti 2 ve 3 BİTTİ (6 Aralık gece): G7–G27 onaylı + el onayı.** Kemal sokak kıyafeti yeşil balıkçı kazağı. Kovalamaca kareleri Oğuz Bey'in isteğiyle eski resimlerin üstüne üretildi (yalnız yeni Serkan/Çaycı; Peri'nin mantosu açık — yeni kart G27, etek siyah). Sırada gömme (kalan eski resimler G28+, portreler, masa kartı). **VAKA 1 GÖMÜLDÜ (6 Aralık gece): `arac_kapi.js V1 resim` GEÇTİ** — `vaka1_kapi_taslak.md` → `vaka1_kapi.md` (V1 artık commit kapısında). Boylar GOMME-13'e yazıldı. *Ortaktan not (Barbaros):* **`arac_kapi.js` K6'ya "kalsın" eklendi** (`- K6 | <figür>`; Oğuz Bey: açılışla ortak eski Peri/Cengo/Rıza/Tuba figürlerinin kaynak PNG'si yok, YZ kesimi yapılamıyor). Kullanılmayan eski V1 webp'leri `yeni_gorsel/`'de duruyor (silinmedi). Ayrıca: `dongu.sh` satır 84 `head -1` tarz sonucunu değil çapa satırını `tarz.tsv`'ye yazıyordu — **düzeldi (8 Aralık)**: artık karar satırını (GEÇTİ/ŞÜPHELİ/KALDI) alıyor.

> ## 🖼️ ORTAKTAN NOT — VAKA 2 RESİMLERİ BAŞTAN ÜRETİLİYOR (3 Aralık 2026 akşam, Oğuz Bey'in bilgisayarı)
> **Barbaros için — karar değişti:** Oğuz Bey'in kararıyla V2'nin **bütün resimleri V6–V8 kurallarıyla sıfırdan** üretilir (V4/V5 gibi);
> 19 Kasım'daki "V1–V3'te yalnız uymayan resim yenilenir, eskisinden farklı görünmesin" kuralı **V2 için kalktı**. Eski tablo
> `arsiv/sablon/vakalar/vaka2_gorsel_eski.md`. Parti 1 istemleri hazır (G1–G19, `uretim/v2/LISTE.md`). Benzerlik DURDU → Lâl, Tolga, Gülsüm,
> Sarkis'in görünüşü değişti (form, `adaylar.tsv`, diyalogda 2 anlatı satırı). V2 resimleri bitene kadar oyunda eski resimler durur.
> - **4 Aralık 02:30:** **Vaka 2 gömüldü**, `arac_kapi.js V2 resim` GEÇTİ, görselli tur temiz. Boylar, kart_v2, masa_v2, 8 portre, poz kaydı; Nedime boyu 0,97 (Oğuz Bey). Ayrıntı `uretim/v2/DURUM.md` en üst.
> - **3 Aralık 22:45:** Parti 1–3 bitti, **G1–G76 hepsi onaylı**, el onayları Oğuz Bey'den. Yeni konuk **Nedime** (pembe saten; havuzda).
>   Kalsın'lar `vaka2_kapi.md ## kalsın`'da. Sırada gömme ve `arac_kapi.js V2 resim`. Durum `uretim/v2/DURUM.md`.

> ## 🔎 ORTAKTAN NOT — VAKA 2 RESİMLERİ ÖNCESİ DENETİM (29 Kasım 2026, Oğuz Bey'in bilgisayarı)
> - **3 Aralık:** Oğuz Bey'in 44 satırlık düzeltme listesi `vaka2_diyalog.md`'ye işlendi (29 Müjgan girişi, 46/47 yer değişti, Saadet/börek, Bülent, Sarkis, kovalamaca esprileri; Cengo Peri'ye 55/64/66'da "sen" diyor). Kapı, sızıntı turu, 8 test temiz; `vaka2_okuma.md` yenilendi.
> V2 V3'teki gibi denetlendi: doğrulayıcı PASS, kapı V2 hikâye GEÇTİ, 8 test, sigara yok. **V2'nin kalan metin işleri kapandı** (Oğuz Bey):
> kısa replik taraması yol (a) — 37 replik açıldı (ortalama 41; K21 uyarısı bilerek kalır); "Defne'nin parası" sonucu önizlemeye uydu;
> hatırlatma listesi adım 3–5 (`vaka2_hatirlatma.md`, 138 madde, sorun yok). **SATIR-23:** giriş "Kızımın gelinliği kayboldu…" satırında A7'ye.
> Resim benzerliği: **Bülent Tolga'nın aynısıydı → görünüşü tamamen yenilenir** (iri, traşlı, kumral, siyah vale kasketi, hardal vale ceketi;
> form, anlatı, `adaylar.tsv`). Müjgan~Lâl, Gülsüm~Tuba, Sarkis~Vedat, Defne~Tuba Oğuz Bey "kalsın". Parti 1 istemleri G64/G64z,
> durum `uretim/v2/DURUM.md`. **Akşam:** V2'ye kanıt kısa adları eklendi (`## kanit`, 15 ad; doğrulayıcı K19 bunu yalnız bölüm varsa denetliyor — V1'de de yok). **Bilgi:** V3 bitti ama Sedat, Ferruh vb. hâlâ `adaylar.tsv`'de (havuza yalnız Ayla taşındı).

> ## 🖼️ ORTAKTAN NOT — VAKA 3 RESİMLERİ YENİLENDİ, KAPI GEÇTİ (29 Kasım 2026, Oğuz Bey'in bilgisayarı)
> V3 bugünkü kurallarla denetlendi: doğrulayıcı PASS, kapı V3 hikâye GEÇTİ, 8 test, sigara yok. Resim benzerliğinde Ayla~Şebnem → **Ayla'nın
> yüzü ve saçı yenilendi** (yetmişlerinin sonu, uzun düz kül sarısı–gümüş saç, toka; kıyafet aynı) — G112/G113, form, diyalog anlatısı, `adaylar.tsv`.
> Öbür benzerlikler (Ferruh~Recep, Nadide~Müzeyyen, Rüstem~Nedim, Sedat~Emir, Kenan~Serkan) Oğuz Bey "kalsın". **SATIR-23:** giriş ortak büro A7'ye,
> Gizem sahnesi yeni A27b'ye (G114), Kenan sahnesi yeni A25c'ye (G115) geçer (kanon + diyalog etiketi). Eski 46 figür yapay zekâyla yeniden
> kesildi, poz tablosu yazıldı, 80 resme el onayı, 16 K11 kalsın. **`arac_kapi.js V3 resim` GEÇTİ.**
> Son denetimler de bitti: SATIR-30 tablosu (`uretim/v3/satir_resim_tablo.md`, uymayan yok, 4 kısmen), tablet turu, 19 ekran boyu — V3 tamam.

> ## 🖼️ ORTAKTAN NOT — VAKA 4 RESİMLERİ BAŞLADI (28 Kasım 2026 akşam, Oğuz Bey'in bilgisayarı)
> V4 üretimi Oğuz Bey'in bilgisayarında (aynı anda üretme). Parti 1 istemleri hazır: G1–G20 (26 dosya) — 5 kart (Peri `kase`/`kase_acik`,
> Cengo `deri`, Gizem `kadife4`/`kirmizi`), 6 konuk temeli, 9 mekân (A30, A30b–d, A31–A35); büro ortak A6/A7/A8. `istem_kontrol.sh` çıkış 0,
> satır dökümü İŞ 0 · SOR 0, benzerlik GEÇTİ. Tablo `sablon/vakalar/vaka4_gorsel.md`; ayrıntı `uretim/v4/DURUM.md`, `LISTE.md`.
> **28 Kasım 21:50 — Parti 1 (20) + Parti 2 (10) TAMAM, 30 resim onaylı, el onayı.** Benzerlik aracı yüzünden konuk görünüşleri değişti
> (form §16, diyalog anlatısı, `adaylar.tsv`): Feraye düz uzun saç + desenli şal; Sadık tıknaz, at kuyruklu; Tarık traşlı + iri siyah
> gözlük; Rana kâkül + köşeli yüz; Zerrin bakır kızılı; Şebnem dikilmiş sarı saç + kırmızı yakalı aşçı ceketi. Kalsın: G11, G22, G30
> (`vaka4_kapi.md`). Sırada Parti 3.
> **29 Kasım — VAKA 4 RESİMLERİ BİTTİ VE GÖMÜLDÜ:** 87/87 onaylı, 75 görsel oyunda, 6 konuğun boyu, `kart_v4`, `masa_v4`, 6 portre, poz kaydı.
> **`arac_kapi.js V4 resim` GEÇTİ**; görselli tur temiz, 8 test. 54 K11 Oğuz Bey "kalsın". **Barbaros için:** ortak araç `arac_kapi.js`
> değişti (K9 nesneye bakışı kişi sanmıyor; K13 görünüşü aynı cümlede adı geçene bağlıyor) — yalnız bulgu azaltır. Ayrıntı `uretim/v4/DURUM.md`.
> Son denetimler de bitti: SATIR-30 tablosu (`uretim/v4/satir_resim_tablo.md`), tablet turu, 19 ekran boyu — V4 tamam.

> ## 🔎 ORTAKTAN NOT — VAKA 4 RESİMLERİ ÖNCESİ DENETİM (28 Kasım 2026, Oğuz Bey'in bilgisayarı)
> V4 metni V6–V8 kurallarıyla denetlendi: doğrulayıcı PASS, kapı V4 hikâye GEÇTİ, 8 test. Düzeltilen: **benzerlik bütün vakalarla** —
> Rana (V6 Eylül'e) → siyah saç tek kalın örgü, koyu yeşil dantel bluz; Tarık (Cengo'ya) → uzun yüz, güneşten açılmış kumral saç (form,
> anlatı satırı, `adaylar.tsv`). **SATIR-43:** Gizem V6/V7'nin `triko`'sunu giyiyordu → `kadife4` (hardal fitilli kadife gömlek, beyaz tişört,
> kot), `kadife4`/`kadife4_isveli`/`kadife4_kahve` yer tutucu. Peri: süet çizme (formun istisnası), **çorap yok**. Büro ortak A6/A7/A8 kalır (Oğuz Bey).

> ## ✅ ORTAKTAN NOT — VAKA 5 GÖMÜLDÜ (28 Kasım 2026, Oğuz Bey'in bilgisayarı)
> 94 resim onaylı (G1–G97; G11/G33/G57 yerine şapkalı G95–G97), 80 görsel gömüldü, boylar, `kart_v5`, `masa_v5`, 7 portre, poz kaydı.
> **Resim kapısı V5 GEÇTİ** (24 K11 kalsın; Muammer'in dinleme yüzü 8 satırda `dertli`/`normal`, söz aynı). Görselli tur temiz.
> Oğuz Bey'in kararları: görevliye armalı kaptan şapkası (formdaki "amblem yok" kuralına bilerek istisna), Cengo martı pozu. Yeni konuk
> görünüşleri benzerlik aracıyla değişti (Selim kır sakal, Nedim beyaz at kuyruğu, görevli gözlüklü). Kapı düzeltmesi: yer tutucu eklemek
> gömme sayılmaz (`.claude/kapi_hook.js`). Ayrıntı `uretim/v5/DURUM.md` en üst. **Sırada: V4 resimleri.**

> ## 🔎 ORTAKTAN NOT — VAKA 5 RESİMLERİ ÖNCESİ DENETİM (27 Kasım 2026, Oğuz Bey'in bilgisayarı)
> V5 metni bugünkü kurallarla denetlendi: doğrulayıcı PASS, kapı V5 hikâye GEÇTİ, 8 test, sigara yok. Düzeltilen (Oğuz Bey onayladı):
> **benzerlik bütün vakalarla** — Muammer (Sarkis, Şükrü, Çaycı…) → bordo kadife ceket, fönlü koyu kahve saç, kalın bıyık, altın diş;
> Nedim (Tahsin) → ufak tefek, kısacık bembeyaz saç, keçi sakalı, gri blazer; İsmet → tombul, kare yüz, siyaha boyalı geriye saç; Derya, Efe saçları
> dolduruldu (`adaylar.tsv`, form §16, diyalog anlatısı). **SATIR-43:** Gizem V5'te V6'nın `triko`'sunu giyiyordu → `hirka5` (kiremit örgü
> hırka, krem gömlek, gri pantolon), `hirka5`/`hirka5_isveli` yer tutucu. `arac_benzerlik.js 0 1 2 3 4 5` V5 için temiz. Peri kırmızı stiletto, çorap yok; V5'e kendi bürosu A72 (gündüz) / A73 (akşam). Sırada V5 resimleri (Oğuz Bey'in bilgisayarında, `uretim/v5/DURUM.md`).
> **Kapı düzeltmesi (Oğuz Bey'in onayı):** `.claude/kapi_hook.js` (d) gömme artık yalnız DOSYASI olan resmin anahtarına bakar;
> yer tutucu eklemek (A72/A73, `gizem.hirka5`) resmi olmayan V5'in resim kapısını açıp commit'i durduruyordu. Gerçek gömme eskisi gibi denetlenir.

> ## 💻 ORTAKTAN NOT — VAKA 8'DE BİLGİSAYAR NEREDE ZORLANDI (27 Kasım 2026, Oğuz Bey'in isteği)
> Oğuz Bey'in bilgisayarı: Intel i5-6200U (2 çekirdek), 8 GB bellek, yapay zekâ için kullanılabilir ekran kartı yok — ağır iş hep işlemcide.
> 1. **Figür kesimi (en ağır):** 56 figür × ~5 dk ≈ 2 saat, işlemci tam yükte. Sebep: `arac_kes_yz.py` ~1 GB BiRefNet modelini HER figürde
>    yeniden yüklüyor. Önerilen iyileştirme: modeli bir kez yükleyip bütün figürleri tek süreçte kesmek (ölçülmedi).
> 2. **Denetim araçları:** tarz, yüz, benzerlik her resimde işlemcide model koşuyor (~190 resim); commit kapısı onaylı resimde üçünü yeniden
>    koşuyor — her resim iki kez denetleniyor.
> 3. **Resim kapısı ve turlar:** kapı 5 yolu aynı anda 5 tarayıcıyla oynatıyor; 8 GB bellekte ağır. Kesimle aynı anda koşan hikâye turu
>    zaman aşımına düştü — ağır işler üst üste koşturulmamalı.
> 4. **72 MB oyun sayfası:** bütün resimler tek HTML'de; her derleme/testte baştan yazılıp okunuyor.
> Hafif olan: resim üretimi (Codex) bulutta; resim başına ~100 sn bekleme, bilgisayarı yormuyor.
> **Önerilen iyileştirme (modeli bir kez yükle) — Oğuz Bey'in soruları üzerine:**
> - Sonuç değişmez, hata artmaz: model, ayar ve figürler aynı; değişen yalnız modelin her figürde yeniden yüklenmemesi. Aynı model aynı resme aynı kesimi verir.
> - Dikkat 1, bellek: model iş boyunca bellekte kalır (~1–2 GB); kesim sürerken tur/kapı gibi ağır iş koşturulmaz (bugün de geçerli).
> - Dikkat 2, bozuk figür: bugün her figür ayrı süreçte, biri çökse öbürleri etkilenmiyor. Tek süreçte hatalı figür atlanıp sona yazılmalı, iş durmamalı.
> - Sınama: değişiklikten sonra 5 V8 figürünü yeni yöntemle kesip gömülü olanlarla karşılaştır; aynıysa güvenli.
> - Süre tahmini: kod 10–15 dk, deneme 10–25 dk (figür başına 5 dk'nın ne kadarının yükleme olduğu bilinmiyor; deneme bunu da ölçer), kayıt birkaç dk — toplam ~30–45 dk.
> - **Durum: YAPILDI (27 Kasım 2026, Oğuz Bey'in isteği).** `arac_kes_yz.py --toplu <liste.tsv>`; `arac_paket.js` bütün figürleri tek süreçte keser,
>   kesilemeyen figür atlanır, iş durmaz. **Sınama:** 5 V8 figürü (G6, G7, G8, G9, G13) gömülülerle **0 piksel fark** — sonuç birebir aynı.
>   **Ölçüm (beklenenden az kazanç):** model yükleme yalnız ~15 sn; asıl süre modelin kendi hesabı, figür başına ~120–140 sn (2 çekirdekli
>   işlemcide 1024×1024 BiRefNet). Kazanç figür başına ~15 sn (~%10); 56 figürde ~15 dk. Daha büyük hız ancak sonucu değiştiren yollarla
>   (küçük giriş boyu, sıkıştırılmış model) ya da güçlü bilgisayarla gelir — denenmedi, sahibine sorulmadan yapılmaz.

> ## ✅ ORTAKTAN NOT — VAKA 8 GÖMÜLDÜ (27 Kasım 2026 sabah, Oğuz Bey'in bilgisayarı)
> 134 resim + kart afişi onaylı; 121 görsel gömüldü, boylar, `kart_v8`, `masa_v8`, 7 portre. Resim kapısı GEÇTİ (23 K11 "kalsın"),
> doğrulayıcı PASS, 8 test. Ayrıntı ve bilerek bırakılan yer tutucular `uretim/v8/DURUM.md` en üst. Görselli tur (sifre · dogru, --hepsi) temiz: JS hatası yok, taşma yok; tek bayrak 169 (Gizem ekranda, yanlış alarm). Sırada: V5→1 resimleri.

> ## 🖼️ ORTAKTAN NOT — VAKA 8 RESİMLERİNE HAZIRLIK (25 Kasım 2026 gece, Oğuz Bey'in bilgisayarı)
> V8 hikâyesi bugünkü araçlarla yeniden denetlendi (doğrulayıcı PASS, kapı V8 hikaye GEÇTİ, 8 test). V7'den sonraki kurallar uygulandı:
> konuk benzerliği **bütün vakalarla** — Tarkan (Kaan'a), Nevzat (Kadir'e), Emir (Hilmi'ye), Yusuf (Muammer'e) benzedi, görünüşleri
> değişti (form, diyalog anlatısı K166 ve satır 118, `adaylar.tsv`); SATIR-43 — Gizem'e V8 kıyafeti `kazak8`; Peri kırmızı stiletto, çorap yok.
> **Araç hatası:** V7 gömülünce konukları benzerlik havuzuna taşınmamıştı (`--havuza` elle yapıldı). **Bilgi:** `node arac_benzerlik.js
> 0 1 2 3 4 5 8` V1–V5 konuklarının kendi aralarında da çok benzerlik buluyor (Rüstem~Rıza, Nedim~Tahsin…) — V5→1 resimleri yenilenirken bakılmalı.
> Parti 1 listesi `uretim/v8/LISTE.md` (G1–G25), durum `uretim/v8/DURUM.md`.

> ## 🖼️ ORTAKTAN NOT — VAKA 7 RESİMLERİ ÜRETİLDİ VE GÖMÜLDÜ (25 Kasım 2026, Oğuz Bey'in bilgisayarı)
> Vaka 7'nin bütün resimleri onaylı: **G1–G99** (Parti 1 mekân/temel, Parti 2 Peri/Cengo temelleri + 7 konuk kartı, Parti 3 32 ifade +
> 6 detay + 31 kare). Liste `sablon/vakalar/vaka7_gorsel.md`, durum `uretim/v7/DURUM.md` en üst, üretici betikler
> `uretim/v7/uret_istem_parti3a.py`, `uret_istem_parti3b.py`. Kalsın: G36, G38 (tarz +0,016), G55 (yüz 0,693) — `vaka7_kapi.md`.
> Bilerek üretilmeyen yer tutucular (satırı yok, yalnız karede): `peri.altin.*`, `peri.gala.yumusak`, `cengo.smokin.sinirli`,
> `cengo.smokin_tepsi.kas` — gömmede yer tutucudan silinmeli ya da öyle kalmalı (Barbaros'un kararı).
> Araç düzeltmesi: `arac_el.py --kapi` kişi görünmeyen resmi (arka plan) atlıyor. Döngü kıyafet kartında kişiyi istemden okuyamıyor
> (benzerlik `--kim` ile elle). **GÖMÜLDÜ:** 89 görsel + `kart_v7` (G100) + `masa_v7` + 6 portre; yeni konuk boyları GOMME-13'te;
> poz kaydı ve resim kapısının 30 bulgusu "kalsın" (`vaka7_kapi.md`); **V7 resim kapısı GEÇTİ**, doğrulayıcı PASS, 8 test.
> `arac_kes_yz.py` artık `PARAVAN_IPLIK=<n>` ile çekirdek sınırlıyor (verilmezse eskisi gibi). Tuzak: Windows'ta Python ile
> yazılan `vakaN_kapi.md` CRLF olursa `## kalsın` satırları eşleşmiyor — `newline="
"`.
> **Çeviri öncesi denetimler bitti (25 Kasım 2026 gece):** sızıntı turu (V7 40 yol, birebir sızıntı yok, elle okuma temiz), tablet ve
> 19 ekran turu (V7'de bayrak yok; 11 bayrak V1 karar ekranı ve açılış), doğrulayıcı PASS ("doksan lira" kapandı).
> **Barbaros'a soru:** bilerek yer tutucu kalan 4 ifade (yukarıda) silinsin mi, kalsın mı? Sonra Vaka 8 resimleri (Oğuz Bey).

> ## 🎬 SHORTS — HAREKETLİ VİDEO (24 Kasım 2026 öğleden sonra, Barbaros'un penceresi)
> **Karar (Barbaros):** Oğuz Bey vakaları tamamlarken Barbaros Shorts hattını geliştirir; ilk örnek **Vaka 6**. Video izleyiciyi
> oyuna çekmeli; durağan resim yerine karakterler konuşan, hareketli video (yapay zekâ; örnek `kanepe.mp4`), ses ElevenLabs, dil Türkçe.
> Senaryo `sablon/vakalar/vaka6_shorts.md` (denetim PASS, damga yok); başka pencere için iş tarifi `sablon/vakalar/vaka6_shorts_hareketli.md`.
> Ders: suçlunun sade resmi (`muzeyyen.normal`) yalnız yüzleşmede → videoda şüpheliler Künye portresiyle. Önceki Shorts kayıtları:
> 9 Kasım (V3 uzun video denemesi, `uretim/video_v3_youtube/`), 14 Kasım (hat kuruldu, `sablon/8_shorts.md`).
> **25 Kasım:** Shorts artık **İngilizce** (Barbaros). Taslak video `shorts/v6/v6_1.mp4` (depoda değil; `node arac_shorts.js 6 --el`).
> Araca eklenenler: `--el` (ElevenLabs; ücretsiz plan yalnız hazır sesler George/Lily/Callum/Jessica), `⚙ dil: en`, `⚙ izin:`,
> `- sessiz: <sn>`, `odak:`, `figur_olcek`, ifade geçişi; düzeltilenler: figür boyu oyunla birebir, kıyafet (cset) seçimi.
> Kalan: ses seviyesi −16,6 LUFS (hedef −14); hareketli (yapay zekâ) üretim başka pencerede.

> ## 🌍 SONRAKİ YOL: İNGİLİZCE ÇEVİRİ (24 Kasım 2026, Barbaros'un penceresi)
> **Karar (Barbaros):** ilk yayında **Vaka 1–3**, Vaka 4–5 yedek → ilk çeviri işi bu beş vaka (RAF-103, RAF-104). Android paketi sonra (RAF-102).
> **Sıra (Claude'un önerisi, Barbaros "başlayalım" dedi):** (1) İngilizce ses rehberi — RAF-29 (isimler, hitaplar, İstanbul'a özgü sözler,
> espri, noir tonu; RAF-98/99/100 orada) · (2) deneme: Vaka 2 (metni bitti; vaka başına süre ölçülür → yayın sözü RAF-106) · (3) V3, V4, V5 ·
> (4) V1 en son (Oğuz Bey'de, metni değişiyor). Çeviride RAF-30 (geri çeviri, ikinci göz), RAF-31 (olgu eklemez, Nurcan + uzunluk), RAF-32
> (metin kimliği). Ayrıca küçük teknik deneme önerildi: bugünkü sayfayı Capacitor ile Android'de açmak (büyük base64 sayfa WebView'da sorun mu).

> ## 🧭 VAKA 1 — TAMAMI OĞUZ BEY'DE (24 Kasım 2026 gece, Barbaros'un kararı)
> **Barbaros:** "Vaka 1'in parantezleri, diğer kısımları ve resimlerin hepsi Oğuz Bey tarafından gözden geçirilsin. İlk vaka olduğu
> için düzgün olmasını istiyorum. Oğuz Bey hem metinlerin uzunluğuna, hem metinlere, hem resimlere kendisi karar versin."
> → V1'in **metin kararları da** (replik uzunluğu, sözler, parantezler, karar sorusu, kanıt satırları, kesinti) **resimleri de Oğuz Bey'de**.
> Barbaros'a sorulmaz. Claude taslak hazırlar, Oğuz Bey'e tek tek sorar (SUREC-34: kısa Türkçe, tek soru, örnekle).
>
> **Bugün yapılan (Barbaros'un penceresi):**
> - `main`'de `2585d50`: 8 etiketsiz Cengo satırı çözüldü (4'üne yalnız ifade; 4 karar satırı anlatıdan Cengo'nun ağzından konuşmaya —
>   Barbaros onayladı). `arac_diyalog.js` artık V1'i yazıyor.
> - Ortak araç düzeltmeleri (commit'te): `arac_ekran_etiket.js` setsiz Cengo (`cengo.kas`) yüzünü boş bırakıyordu; `arac_satir_resim.js`
>   telefondaki sesi (`*_tel`, `telefon`) "konuşan ekranda değil" sayıyordu. `vaka1_tur.md`'ye iki yol: `kisa` (iskele + Serkan), `bebek`
>   (çaycı + Bebek).
> - **Commit EDİLMEDİ, hazır bekliyor** (sahibi karar vermek istemedi): ekran/yüz etiketleri + 24 konuşan ifadesi (söz aynı; kapı 390 → 12)
>   → `sablon/vakalar/vaka1_etiket.patch`. Uygulamak: `git apply sablon/vakalar/vaka1_etiket.patch` → `cd kaynak && node arac_diyalog.js
>   ../sablon/vakalar/vaka1_diyalog.md V1 && node build_html.js` → commit `[söz onaylı]` (Oğuz Bey "söz aynı, yalnız ifade"yi onaylarsa).
>   Elle düzeltilen 5 satır patch'in içinde: konuşma sahnesi "İlk müşteri" (Rıza çıkmıştı), Çaycı'nın "Üç bardak" (Cengo'ya), Bebek ve set
>   sorumlusunda Tuba çıktıktan sonraki iki Cengo satırı, Tuba telefon yüzleşmesi (TUBA_TEL ses: ifade almaz, ekranda Peri).
> - Kapı kaydı taslağı `sablon/vakalar/vaka1_kapi_taslak.md` (yollar: `0 set dogru`, `1 dukkan zayif`, `2 kisa kemal`, `3 bebek tuba`).
>   Bulgular bitince adı `vaka1_kapi.md` olur — o adla diskte durunca kanca V1'i kapıdan geçirmeye başlar.
> - Kalan 12 kapı bulgusu (patch uygulanmış hâlde): `sablon/vakalar/vaka1_kapi_bulgular.md`. Claude'un önerileri (karar Oğuz Bey'in):
>   parantez sil — Rıza "(yutkunarak)", Asistan'ın iki parantezi, Serkan "(Cengo bir adım yaklaşınca)"; kalsın — Peri "(saçından pul
>   ayıklayarak)", istavrit anlatısı, Tuba'yı arama anlatısı (EYLEM + K2), iki K4 kapı satırı; kare D1'e bağla — "Teli kilitte bırakıyor";
>   satırı sil — "Fırçayı kovaya atıyor".
>
> **Commit süresi:** ortak araç (`kaynak/arac_*.js`, motor, arayüz) değişince kanca BÜTÜN vakaları denetler — 24 Kasım'da 20 dakikayı
> aştı. Böyle commit'i ayrı yap, arka planda uzun süre ver (Claude Code: `run_in_background`, zaman aşımı ≥ 60 dk); vaka dosyalarını ayrı commit et.
>
> **Açık metin işleri (ön ölçüm, yukarıdaki notta ayrıntı):** karar sorusu + 4 SEÇENEK (K20; öneri: kovalamaca sonunda Serkan sorar,
> seçim karesi K9/K12) · 3 `cengo_kanit` (`kiralayan_balikci`, `kilit_saglam`, `serkan_borc`) · Tuba yüzleşmesi 3 → 4+ replik (YAPI-16) ·
> 3 uzun replik bölünür (Serkan 139, Çaycı 113, Tuba 118) · replik ortalaması 36 (TON-9, kısa replik taraması) · `## ucret` ve "3.000 ₺
> kırar" kalkar, kademeler eşit (YAPI-32) · sızıntı: Bebek'e gitmeden suçlayan oyuncuya karar metinleri "Bebek", "beyaz boya", "boyanmış
> tekne" diyor (birebir sızıntı yok, elle okuma) · hatırlatma listesi adım 3–5 · boy (GOMME-13; Rıza, Hilmi ~%15, Serkan, Kemal ~%8 uzun).
> **Resim:** V1'in resimleri VAR → yenisi eskisinden farklı görünmez (SATIR-43); hangilerinin yeniden üretileceği Oğuz Bey'in kararı.

> ## 🧭 (eski — üstteki "VAKA 1 — TAMAMI OĞUZ BEY'DE" geçerli) HANGİ PENCERE NEREDEN BAŞLAR (24 Kasım 2026 akşam)
> ⚠ Aşağıdaki "metin kararları Barbaros'ta" artık geçersiz: V1'in bütün kararları Oğuz Bey'de. Ön ölçüm ve V2 dersleri geçerli.
> - **Barbaros'un penceresi:** V2'nin ana metni bitti (aşağıda "✅ VAKA 2"); **V2'nin kalan metin işleri ve resimleri Oğuz Bey'de**
>   (Barbaros: "bu metin işlerine de Vaka 2 için Oğuz Bey baksın"). **Sırada VAKA 1 — yeni pencere buradan başlar:** aynı tarif
>   ("▶️ YENİ PENCERE: VAKA 4", V4 yerine V1): önce eksik listesi (dosya değiştirmeden), sonra `vaka1_kapi.md` + kapı ölçümü, etiketler,
>   metin kararları Barbaros'ta. **V1'in bugünkü ön ölçümü (24 Kasım akşam, Claude):**
>   - Doğrulayıcı V1: K19 (3 kanıtın Cengo satırı yok: `kiralayan_balikci`, `kilit_saglam`, `serkan_borc`; `yuzlesme_tuba` 3 replik — YAPI-16
>     4–9 ister), K20 (karar_soru/SEÇENEK yok), K21 (Serkan 139, Çaycı 113, Tuba 118 harf; ortalama 36 — TON-9).
>   - `arac_diyalog.js` V1'i yazamıyor: 8 etiketsiz `**CENGO:**` (satır 58, 62, 217, 273, 281, 289, 297, 321 — ikisi girişte, biri kovalamacada,
>     dördü kararlarda, biri kapanışta). V2'deki gibi önce ifade etiketi (söz aynı) → araç yazar → kapı ölçülür.
>   - `## ucret` var (zayıf/yanlış kesinti; kademeler 35.000 / 30.000 / 20.000 → eşitlenir). Karar `serkanla_anlas` önizlemesinde
>     "Rıza ücretten 3.000 ₺ kırar" — YAPI-32 (rakamlı kesinti sözü kalkar, karar parası kalır).
>   - `vaka1_tur.md` yolları yalnız `set` ve `dukkan` (ikisi de 5 ipucunun hepsini açıyor); şüpheliler serkan, kemal, tuba → `vaka1_kapi.md`
>     `## yollar`'da her şüpheli ve her ipucu yolu en az bir kez geçmeli; gerekirse `vaka1_tur.md`'ye yeni yol (ör. 3–4 ipuçlu) eklenir.
>   - V1 ilk vaka: açılış (`yeni/acilis.json`, metni `YENI_VAKA_1.md`) ayrı; kapı yalnız V1 vakasını denetler.
>   - **Boy tutmuyor** (GOMME-13): Rıza, Hilmi ~%15, Serkan, Kemal ~%8 Peri'den uzun (Tuba, Çaycı, Asistan ölçülmedi). V2'deki yol:
>     hedef boylar (kadın 0,92–1,00, erkek 0,92–1,02) Barbaros'a sorulur → `arac_yanyana.js <figür> --kim <id> --kesik --oran <hedef>`
>     ölçeği verir → `gorseller.json → boy` + KURALLAR GOMME-13 tablosu → tur.
>   **V2'den dersler (V1'de baştan uygula):**
>   - Etiket aracı `{cik}` sonrası satırlarda çıkan kişiyi ekranda bırakabilir (V2 kapanışta 3 satır) → önizlemede çıkış sonrası satırlara bak.
>   - Konuşana ifade eklemek (`**X:**` → `**X [kas]:**`) kancada "söz değişti" diye durur (yanlış alarm) → commit `[söz onaylı]` ister:
>     sahibine "söz aynı, yalnız ifade" diye sor.
>   - `arac_yeni_tur.js`'te karar sırası 0'dan başlar (0–3); 4 verilirse tur karar düğmesini bulamaz.
>   - Kapanış satırında anılan bir nesne için önce var olan karelere bak (V2'de kravat → K32, yeni resim gerekmedi).
>   - Ortak araç (`arac_*.js`) değişince commit kancası bütün vakaları denetler: ~10 dk; arka planda bekle.
>   - V2 sohbetinde Barbaros "kalan metin işleri Oğuz Bey'de" dedi; V1'de aynı mı, sor.
> - **Oğuz Bey'in penceresi:** sıra V7–V8 → V5 → V4 → V3 → **V2** ("🖼️ VAKA 2 — OĞUZ BEY'İN" hemen altta).

> ## 🖼️ VAKA 2 — OĞUZ BEY'İN: KALAN METİN İŞLERİ + RESİM (24 Kasım 2026 akşam, Barbaros'un kararı)
> **Metin (karar Oğuz Bey'de; Claude taslağı hazır, sahibine tek tek sorar — SUREC-34):**
> 1. **Kısa replik taraması (TON-9):** `sablon/vakalar/vaka2_kisa_replik.md` — 37 öneri + yol seçimi (a: yalnız bunlar, ortalama ~40;
>    b: 45'e çıkar). Doğrulayıcıda V2'nin tek uyarısı bu (K21 replik ortalaması 37).
> 2. **"Defne'nin parası" kararında tutarsızlık:** önizleme "anneye 'atölyeden çalınmış, terzide bulduk' dersin", sonuç "Müjgan Hanım'a
>    hırsızın bulunamadığını söyledin". Biri öbürüne uydurulur (söz değişir → `[söz onaylı]`).
> 3. **Hatırlatma listesi adım 3–5** (`node sablon/kurallar/arac_uygulayici.js kayit 2 3|4|5`, işaretle, `bitti 2 onay2`; sahibine yalnız [X]/[?]).
> Söz değişince: `cd kaynak && node arac_diyalog.js ../sablon/vakalar/vaka2_diyalog.md V2` → `node arac_kapi.js V2 hikaye` (**V2 artık
> kapıda**, `vaka2_kapi.md` commit'te) → sızıntı `node arac_sizinti_tur.js V2 40` + `YENI_UI/sizinti_okuma.txt` elle.
> **Resim (V2'nin resimleri VAR → yeni resim eskisinden farklı görünmez; eski onaylı resim 1. referans; SATIR-43):**
> - **1 yeni poz:** `defne.bardak` ("*(bardağı sıkarak)* Biliyorum kaç kişi.") — kanonda + gri yer tutucu; temel resim `defne.normal`
>   (o resimde Defne'nin elinde zaten bardak var), yüz `defne.gergin` gibi gergin. Tarif `gorseller.json → yer_tutucu_metin`.
> - **Kravat satırı K32'ye bağlandı** (yeni resim yok; `cengo.takim.kravat` kanondan çıktı).
> - **Boy düzeldi** (GOMME-13, Barbaros onayı): Müjgan 1,00 · Defne 0,95 · Lâl 0,95 · Gülsüm 0,94 · Saadet 0,92 · Tolga 1,00 · Bülent 1,02 ·
>   Sarkis 0,92; ölçekler 0,59–0,66 (`arac_yanyana.js --oran`). Yeni V2 resmi aynı çerçevede (560×700) üretilirse aynı ölçek tutar.
> - Listeden çıkan 2 figür: `peri.tayyor.sinirli` (G8'in referansı, dosyası duruyor), `peri.kremali.utanmis`.
> - Gömmede resim kapısı (`node arac_kapi.js V2 resim`) **poz tablosu** ister: `vaka2_kapi.md` → `## poz` boş, `vaka6_kapi.md` biçiminde doldurulur.

> ## ✅ 24 KASIM 2026 AKŞAM: VAKA 2 ANA METNİ BİTTİ (Barbaros'un penceresi)
> - `main`'de: `09055ae` (178 ekran/yüz etiketi, 30 konuşan ifadesi, satır–resim: `defne.bardak`, Sarkis "(gözlüğünü düzeltip)", börek çıktı;
>   `vaka2_bayrak.md`; `arac_satir_resim.js` bardak eş sözü), `799139b` (boy), `9c1bd19` (Defne soruyor — karar_soru, seçim karesi K26;
>   dört SEÇENEK; Cengo karar satırları konuşma; altı cengo_kanit; `## ucret` ve kesinti kalktı, ücret eşit 50.000; Sarkis sızıntısı → "terzi";
>   Müjgan bölündü; kravat → K32; `vaka2_kapi.md` girdi). Kapı V2 GEÇTİ (467 → 0), 8 test, sızıntı V2 40 temiz + elle okundu.
> - **V1 de boy tutmuyor** (Rıza, Hilmi ~%15, Serkan, Kemal ~%8 Peri'den uzun) — V1'e sıra gelince.
> - Kapanışta etiket aracı Lâl çıktıktan sonra onu ekranda bırakıyordu (3 satır elle düzeldi) — V1'de de etiket önizlemesinde `{cik}`
>   sonrası satırlara bak.

> ## 🧭 (eski) HANGİ PENCERE NEREDEN BAŞLAR (24 Kasım 2026)
> - **Barbaros'un penceresi (metin):** V4 ve **V3 BİTTİ** (aşağıda "✅ VAKA 3 METNİ BİTTİ"); sırada **VAKA 2** — aynı tarif ("▶️ YENİ PENCERE: VAKA 4", V4 yerine V2).
>   ⚠ V2'nin de resimleri VAR (V3 gibi): kapı satır–resim bulgularının çoğu yanlış alarm olabilir — önce figüre bak; resim satırın dediğini
>   gösteriyorsa sahibine "kalsın" öner (`vaka2_bayrak.md`, `vaka2_kapi.md` → `## kalsın`). Kesinti/₺ temizliğinden sonra yanlış suçlama
>   yolunda tur "kasa/rakam izi" derse "Elindeydi" kartındaki kanıt metnine bak ("₺", büyük harfle "Kasa…" yanlış alarm verir).
>   Kapı kaydını (`vaka2_kapi.md`) bulgular bitene dek commit dışında tut: kanca dosyanın diskte olup olmadığına bakar → commit'ten önce geçici taşı.
>   `arac_diyalog.js` ücret kademelerini EŞİTLEMEZ: `kim_yapti.ucret`'i `arac_json_yaz.js` ile yaz (dogru = zayif = yanlis) ve dosya sonuna
>   satır sonu koy — yoksa kanca "veri diyalogdan yazılanla aynı değil" deyip durdurur. Etiket aracının "yollar arası farklı" satırlarında
>   ilk yolun önerisi yazılır; aynı cümle iki sahnede geçiyorsa ("Ben o değilim") ikincisini elle düzelt, sonra söz farkını sına.
>   V2'nin bugünkü doğrulayıcı uyarıları (24 Kasım): K19 (6 kanıtın Cengo satırı yok), K20 (karar_soru/SEÇENEK yok), K21 (Müjgan 118 harf;
>   replik ortalaması 37 — TON-9), K24 (satırsız 2 figür: `peri.tayyor.sinirli`, `peri.kremali.utanmis`). `vaka2_kapi.md` yok, `vaka2_tur.md` var.
>   (Aşağıdaki V3 satırları geçmiş kayıt.)
> - ~~Barbaros'un penceresi: sırada VAKA 3~~ — aynı tarif ("▶️ YENİ PENCERE: VAKA 4", V4 yerine V3).
>   ⚠ V3'ün resimleri VAR: yeni poz = yeni resim; önce kare bağlama / parantez çıkarma / kalsın (SATIR-43: başka vakanın resmi seçenek değil).
>   ⚠ V4'te atlanıp sonradan yapılanlar (V3'te baştan yap): (1) kesinti YAPI-32'nin TAMAMI — `## ucret` silinir, kademeler eşit VE karar
>   ÖNİZLEME/SONUÇ'ta "₺ keser / kesti" sözü kalmaz (prim ve sus payı kalır); (2) metin bitince hatırlatma listesi adım 3–5
>   (`node sablon/kurallar/arac_uygulayici.js kayit 3 3|4|5`, işaretle, `bitti 3 onay2`; sahibine yalnız [X]/[?]). Kural yorumlanmadan önce
>   `KURALLAR.md`'deki tam metni okunur. Sahibine kısa ve basit yaz.
> - **Oğuz Bey'in penceresi (resim):** önce V7–V8 (aşağıdaki 23 Kasım sabah notu, `uretim/v7/DURUM.md`), sonra V5 → "🖼️ VAKA 5 RESİM İŞİ",
>   sonra V4 → "🖼️ VAKA 4 RESİM İŞİ", sonra V3 → hemen altta "🖼️ VAKA 3 RESİM İŞİ".

> ## 🖼️ VAKA 3 RESİM İŞİ — OĞUZ BEY'İN (24 Kasım 2026; düzen V5/V4 notlarıyla aynı, ama V3'ün RESİMLERİ VAR)
> - **V3'ün resimleri gömülü ve yayında** (7 Kasım 2026 üretimi) → yeniden üretilen ya da eklenen resim **eskisinden farklı görünmez**
>   (aynı yüz, saç, kıyafet, ölçek, zemin, tarz; eski onaylı resim 1. referans — "🖼️ VAKA 1–5 RESİMLERİ", 19 Kasım kararı). Peri'nin eski
>   dekolteli referansları kullanılmaz. Başka vakanın resmi kullanılmaz (SATIR-43).
> - **Metinden gelen zorunlu iş — 3 yeni açı (SATIR-23; Barbaros 24 Kasım: "yeni uygun resimler üretelim"):** uzun sahnede tek arka plan.
>   (1) **giriş, büro A6** — 23 replik, tek kare K36 → büronun ikinci açısı; (2) **Gizem sahnesi A27** — 18 replik (K38) → ikinci açı;
>   (3) **Kenan sahnesi, imalathane A25** — 17 replik (K54) → ikinci açı. Resimler gelince diyalogda arka plan sahnenin ortasında değişir
>   (yalnız `{arka: …}` etiketi, söz aynı; yeni anahtar kanona `arac_json_yaz.js` ile — KOD-49), sonra `arac_diyalog.js … V3` ve kapı.
>   Hatırlatma kaydında `[X] SATIR-23` bu iş bitince `[u]` olur (`sablon/vakalar/vaka3_hatirlatma.md`).
> - **Yeni poz yok.** Karar sorusunu Gizem soruyor, seçim karesi var olan **K44**; Cengo'nun karar/kanıt satırları var olan yüzlerle
>   (`cengo.unlu.kas/gulen/normal`, `peri.kas/normal/utanmis`).
> - **Listeden çıkan 6 figür** (hiçbir satır istemiyor): `peri.trenckot.sinirli/utanmis/sasirmis`, `peri.simit.utanmis`, `peri.onluklu.sinirli`,
>   `cengo.haki.yumusak` — üretilmez (dosyaları duruyor).
> - **Kapı:** `vaka3_kapi.md` → `## poz` **boş**; gömmede resim kapısı (`node arac_kapi.js V3 resim`) bu tabloyu ister — V3'ün figürlerine
>   bakılarak `vaka6_kapi.md` biçiminde doldurulur. Kalsınlar: `vaka3_kapi.md` → `## kalsın` (üç K4), `vaka3_bayrak.md` (on satır–resim:
>   resim satırı zaten gösteriyor).
> - Eski görsel tablosu `sablon/vakalar/vaka3_gorsel.md` eski araçla yazılmıştı; yeni üretim düzeninde (`uretim/v3/`) yeniden yazılır.
>   Hangi eski V3 resimlerinin yeni kurallara göre yeniden üretileceği (tarz denetimi vb.) Oğuz Bey'in kararı.

> ## ✅ 24 KASIM 2026: VAKA 3 METNİ BİTTİ (Barbaros'un penceresi)
> - `main`'de: `452a76f` (173 ekran/yüz etiketi + 15 konuşan ifadesi; Gizem soruyor — karar_soru, K44; dört SEÇENEK; Cengo karar satırları
>   etiketli; altı `cengo_kanit`; `## ucret` ve kesinti kalktı, kademeler eşit 40.000; Nadide'nin dört uzun repliği bölündü), `d36f116`
>   (kanıt metinleri: "₺" → "lira", "Kasa zorlanmamış" → "Kimse kasayı zorlamamış" — turun kasa denetimi "Elindeydi" kartında yanlış alarm
>   veriyordu), kapı kaydı commit'i (`vaka3_kapi.md`, `vaka3_bayrak.md`), son commit (Badem sızıntısı, 6 figür listeden, hatırlatma listesi).
> - Kapı V3 hikaye GEÇTİ (420 → 0), doğrulayıcıda V3 uyarısı yok, 8 test geçti, sızıntı V3 40 temiz + elle okundu (Badem adı ipucusuz
>   oyuncuya karar sonucunda geçiyordu → "rakip bir pastane").
> - Hatırlatma listesi adım 3–5: 138 madde — 130 uyuyor, 7 ilgisiz, 1 `[X]` SATIR-23 (yukarıdaki resim işi).

> ## 🖼️ VAKA 4 RESİM İŞİ — OĞUZ BEY'İN (23 Kasım 2026 gece, V5'teki düzenin aynısı; Oğuz Bey'in bilgisayarındaki Claude buradan başlar)
> **İş bölümü ve başlamadan yapılacaklar V5 notuyla aynı** (aşağıda "🖼️ VAKA 5 RESİM İŞİ": görünüş kararları Oğuz Bey'de, teknik işi Claude
> yürütür; komutlar `istemleri hazırla 4` → `vaka 4 resimlerini üret` → `göm`). `uretim/v4/DURUM.md` yok: ilk iş onu aç, en üste "üretim Oğuz
> Bey'in bilgisayarında" yaz. Sıra: V7–V8 → V5 → V4.
>
> **V4'ün bugünkü durumu (Claude ölçtü, 23 Kasım):**
> - **Hiç kendi resmi yok** — 86 anahtarın hepsi gri yer tutucu (`kaynak/yeni/gorseller.json` → `yer_tutucu`): mekânlar A30, A30b, A30c, A30d,
>   A31–A35; detaylar D11–D13; ara kareler K60–K78 (K75–K78 dört kararın karesi); masa `MASA_V4`; Peri `kase` (7), `kase_acik` (3), `telveli` (2),
>   `salli` (3); Cengo `deri` (4), `salli` (2); Gizem `triko`, `triko_isveli`, `triko_kahve`, `kirmizi`, `kirmizi_isveli`; konuklar feraye (7),
>   sadik (4), tarik (4), rana (3), zerrin (1), sebnem (3); künye portreleri (feraye, tarik, rana, sadik, zerrin, sebnem) figürler gelince
>   `python3 arac_portre.py` ile. Kapak V4 = A31.
> - **Eski resim yok → "eskisinden farklı görünmesin" kuralı V4'e uygulanmaz** (V5 gibi). Peri/Cengo/Gizem için ortak referanslar
>   (`uretim/referanslar/`); Peri'nin eski dekolteli referansları kullanılmaz. **Başka vakanın resmi kullanılmaz** (SATIR-43; ör. V6'nın çaylı
>   `gizem.triko_tepsi`'si V4'ün "üç sade kahve" satırına uymaz → V4'e kendi pozu `gizem.triko_kahve`).
> - **Kaynaklar:** metin `sablon/vakalar/vaka4_diyalog.md` (bitti; sonunda "Satır → görsel" tablosu: her kodun ne olduğu ve nerede geçtiği,
>   K75–K78 ve yeni pozlar dahil); kıyafet ve görsel özeti `vaka4_form.md` §14–16; kıyafet hâlleri diyaloğun başında: Peri `kase` (deve tüyü kaşe
>   palto kapalı, kırmızı eşarp, kahverengi süet çizme), `kase_acik` (palto askıda: kısa siyah triko elbise), `telveli` (palto ve elbise telveli,
>   eşarp temiz), `salli` (telvelinin üstünde Feraye'nin mor şalı); Cengo `deri` (kahverengi deri ceket, boynunda nazar boncuğu), `salli` (mor şal
>   başında, boncuk alnında); Gizem girişte `triko` (krem triko, kot; kırmızı yok), kapanışta `kirmizi` (kırmızı elbise).
> - **23 Kasım'da eklenen 7 nesneli poz** (satır–resim için; metin değişmedi): `sadik.tepsi` (elinde tepsi), `feraye.fincan` (fincanı tabağına
>   ters çeviriyor), `tarik.telefon` (elinde telefon, öbür elinde yeşil smoothie; iki satır), `sebnem.kasik` (tencerenin başında, tahta kaşık),
>   `rana.kart` (kart karıştırıyor), `peri.kase.kamera` (tavandaki kameraya bakıyor), `gizem.triko_kahve` (tepside üç fincan kahve).
> - **Karar kareleri** (diyalog tablosunda): K75 karakol — masada zarflar ve telefon, Tarık Bey ve Şebnem Hanım ifade veriyor · K76 bir kapının
>   eşiğinde isimsiz zarf, arkada Sadık sırt çantasıyla merdivenden iniyor · K77 büro, Peri'nin yarı açık çekmecesinde Sadık'ın telefonu, masada
>   zarf · K78 Peri Şebnem Hanım'a zarfını uzatıyor. **Karar sorusunun seçim karesi K70** (Feraye şalı Peri'nin telveli omuzlarına atıyor;
>   kararı Feraye sorar). Zarflar ve telefon yazısız.
> - **Konuk benzerliği DURDU** (`node kaynak/arac_benzerlik.js 4`, SEZON-26 — istemden önce zorunlu): **Rana ~ Eylül (V6) puan 7** (ince, oval,
>   uzun siyah saç, siyah giysi), **Tarık Bey ~ Cengo puan 6** (orta beden, kare yüz, koyu kahve saç, sakal) → **ikisinin görünüşü değişir**
>   (Oğuz Bey karar verir). Görünüş değişince form §16, `sablon/kurallar/benzerlik/adaylar.tsv` ve diyalogdaki görünüş anlatısı birlikte değişir
>   (ör. Rana: "Uzun düz siyah saçlı bir kadın…"; Tarık: "Topuzlu, sakallı, keten gömlekli bir adam…"). **Diyalogda söz değişirse:** önce
>   `node arac_diyalog.js ../sablon/vakalar/vaka4_diyalog.md V4`, commit iletisine `[söz onaylı]`; kapı V4'ü denetliyor (`node arac_kapi.js V4 hikaye`).
> - **Kapı V4'te açık:** gömmede resim kapısı (`node arac_kapi.js V4 resim`) **poz tablosu** ister — `sablon/vakalar/vaka4_kapi.md` → `## poz`
>   bugün boş; resimler geldikçe `vaka6_kapi.md`'deki gibi doldurulur. Kalsınlar: `vaka4_kapi.md` → `## kalsın`, `vaka4_bayrak.md`.
> - Yapılacak dosyalar: `sablon/vakalar/vaka4_gorsel.md` (tablo; `| G<n> | tür | ne | anahtar | referans | aşama |` — CODEX-21), `uretim/v4/LISTE.md`,
>   `uretim/v4/prompts/G<n>.md`, `uretim/v4/zemin.tsv`. İstemler `./istem_kontrol.sh v4/prompts/*.md` çıkış 0 olmadan üretime girmez.

> ## ✅ 23 KASIM 2026 GECE: VAKA 4 METNİ BİTTİ (Barbaros'un penceresi)
> - `main`'de: `2625822` (170 etiket, Cengo karar satırları, 17 satır–resim bulgusu), `41a1f48` (Gizem ve Peri parantezleri pozla), `a659207`
>   (SATIR-43), `375243a` (karar sorusu, dört SEÇENEK, Cengo'nun altı kanıt satırı, kesinti kalktı, Feraye bölündü, "faturasız" çıktı),
>   `f870831` (sahibinin altı cevabı: K75–K78, "Tarık Bey'in videoları"). Kapı V4 GEÇTİ, doğrulayıcıda V4 uyarısı yok, sızıntı temiz.
> - Hatırlatma listesi adım 3–5 yapıldı (`sablon/vakalar/vaka4_hatirlatma.md`, 138 madde; sahibi dördüne "kalsın" dedi).
> - **Bekleyen (commit edilmedi, Barbaros'un bilgisayarında yerel):** `.claude/kapi_hook.js` (kanona yeni poz eklemek yalnız o pozu kullanan
>   vakayı denetletsin — önceden hepsini) + `kaynak/arac_kapi.js` (derleme hatasının asıl satırını yazar). Commit kapısı V8'de durdurdu:
>   `Error: UNKNOWN … open 'yeni\index.html'` — Windows dosyayı açamıyor (başka bir program tutuyor olabilir). Sebep araştırılmadı.
> - Sahibiyle konuşulan, karar verilmeyen öneri: "bitti"nin tanımı kapı olsun, kurallar dondurulsun (yeni kural bitmiş vakayı açmaz).

> ## 🖼️ VAKA 5 RESİM İŞİ — OĞUZ BEY'İN (23 Kasım 2026 akşam, Barbaros'un kararı; Oğuz Bey'in bilgisayarındaki Claude buradan başlar)
> **İş bölümü (Barbaros, kesin):** metni Barbaros elden geçirir (V5 bitti; sırada V4 → V3 → V2 → V1). **Resim işinin TAMAMI — hazırlık
> (liste, istemler), üretim, onay, gömme — Oğuz Bey'in bilgisayarında, onun hesabıyla.** **Görünüş kararlarının hepsini Oğuz Bey verir**
> (konukların yüzü, saçı, kıyafeti, benzerlik değişiklikleri); Barbaros'a sorulmaz. Oğuz Bey'in teknik bilgisi yok: teknik işi Claude
> yürütür, Oğuz Bey resme bakıp karar verir, sahibine yalnız sorunlu madde gider (SUREC-43, SUREC-34 — kısa Türkçe, tek soru, örnekle).
> Sıra: V7 ve V8'in resimleri önce (yukarıdaki notlar), V5 ondan sonra (V5'in metni hazır, beklemesi sorun değil).
>
> **Başlamadan:** `git pull` · `git config --get core.hooksPath` → `.githooks` · hazırlık denetimi (CODEX-19) · `uretim/CLAUDE.md`'yi baştan
> oku (komutlar: `istemleri hazırla 5` → `vaka 5 resimlerini üret` → `göm`) · `uretim/v5/DURUM.md` yok: ilk iş onu aç, en üste "üretim Oğuz
> Bey'in bilgisayarında" yaz (iki bilgisayar aynı vakayı aynı anda üretmez). Örnek vaka **V7**: `uretim/v7/` (LISTE, prompts, zemin.tsv,
> DURUM) ve `sablon/vakalar/vaka7_gorsel.md`.
>
> **V5'in bugünkü durumu (Claude ölçtü, 23 Kasım):**
> - **Hiç resmi yok** — 76 anahtarın hepsi gri yer tutucu (`kaynak/yeni/gorseller.json` → `yer_tutucu`): mekânlar A36–A42, detaylar D14–D17,
>   ara kareler K79–K95 (K92–K95 dört kararın karesi), masa `MASA_V5`, Gizem `gizem.triko` (diğer Gizem pozlarının dosyası var), Peri `ipek` (6),
>   `islak` (2), `battaniye` (2); Cengo `balikci` (5), `simitli` (4); konuklar muammer (5), selim (4), kadir (4), nedim (3), derya (1), efe (3),
>   gorevli (2), ismet (2), simitci (3). Kapak V5 = A42. Künye portreleri (`portre_muammer`, `_selim`, `_kadir`, `_nedim`) figürler gelince
>   `python3 arac_portre.py` ile.
> - **Eski resim yok → "eskisinden farklı görünmesin" kuralı V5'e uygulanmaz.** Peri/Cengo/Gizem için ortak referanslar (`uretim/referanslar/`);
>   Peri'nin eski dekolteli referansları kullanılmaz. Yeni konukların hepsi ilk kez çiziliyor.
> - **Kaynaklar:** metin `sablon/vakalar/vaka5_diyalog.md` (dondu; sonunda "Satır → görsel" tablosu: her kodun ne olduğu ve nerede geçtiği);
>   kıyafet ve görsel özeti `vaka5_form.md` §14–16; Peri `ipek` = zümrüt yeşili ince ipek elbise + krem hırka + siyah topuklu sandalet,
>   `ipek_acik` hırkasız; `islak` sırılsıklam, yosunlu, tek ayakkabı; `battaniye` vapur battaniyesi. Cengo `balikci` lacivert balıkçı yaka
>   kazak + kahverengi kasket; `simitli` kolunda ve kasketinde simitler. Peri'nin vakaya özel ifadesi `yesil` (deniz tutmuş: solgun, bir eli midesinde).
> - **23 Kasım'da eklenen 11 nesneli poz** (satır–resim için; figür nesneyle çizilir, metin değişmez): `muammer.kutu` (kadife kutuyla girer),
>   `kadir.tepsi` (ince belli bardaklı tepsi), `efe.simit` (martılara simit atar), `gorevli.defter` (elinde defter, boynunda düdük),
>   `simitci.tabla` (tabladan simit uzatır), `nedim.baston` (gümüş başlı baston; iki satır), `peri.ipek.canta` (kalan çantayı tezgâha koyar),
>   `cengo.balikci.kollar` (kollar açık, martı gibi bağırır), `cengo.balikci.simit` (martılara simit atar), `selim.sandalye` (sandalye tamir eder,
>   başını kaldırmaz), `ismet.dikiyor` (deri önlük, gözlük burnunda, kayış diker).
> - **K88** karar sorusunun seçim karesi: Kadir battaniyeyi Peri'nin omzuna atıyor, elinde çay; **arkada Muammer, elinde açık saat**.
>   **K79** iki satırda: giriş çekicilik anı + "Peri pencereyi hemen kapatıyor".
> - **Konuk benzerliği DURDU** (`node kaynak/arac_benzerlik.js 5`, SEZON-26 — istemden önce zorunlu): Nedim ~ Tahsin Usta (V6) puan 7,
>   Muammer ~ Recep Efendi (V6) puan 6 → **ikisinin görünüşü değişir** (Oğuz Bey karar verir); ayrıca derya, efe, ismet'in `adaylar.tsv`
>   satırında boş (`?`) özellik var — doldurulur. Görünüş değişince form §16, `sablon/kurallar/benzerlik/adaylar.tsv` ve diyalogdaki
>   görünüş anlatısı birlikte değişir (ör. giriş: "papyonlu, tüvit yelekli, beyaz bıyıklı bir bey"). **Diyalogda söz değişirse:** önce
>   `node arac_diyalog.js ../sablon/vakalar/vaka5_diyalog.md V5`, commit iletisine `[söz onaylı]` (Oğuz Bey onaylar, yetkisi var); kapı V5'i
>   artık denetliyor (hikâye kapısı geçmeli: `node arac_kapi.js V5 hikaye`).
> - **Kapı V5'te açık** (23 Kasım): onaylı resim kendi üç aracından + el onayından geçer; gömmede resim kapısı (`node arac_kapi.js V5 resim`)
>   **poz tablosu** ister — `sablon/vakalar/vaka5_kapi.md` → `## poz` bugün boş (figür yoktu); resimler geldikçe figürlere bakılarak
>   `vaka6_kapi.md`'deki gibi doldurulur. Kalsınlar: `vaka5_kapi.md` → `## kalsın` (K4 "Sabah. Büro."), `vaka5_bayrak.md` (Moda mekân satırı).
> - Yapılacak dosyalar: `sablon/vakalar/vaka5_gorsel.md` (tablo; `| G<n> | tür | ne | anahtar | referans | aşama |` — CODEX-21; paket
>   aracı ve `arac_el.py` bunu ister), `uretim/v5/LISTE.md`, `uretim/v5/prompts/G<n>.md`, `uretim/v5/zemin.tsv`, gerekirse `uretim/v5/referanslar/`.
>   İstemler `./istem_kontrol.sh v5/prompts/*.md` çıkış 0 olmadan üretime girmez.

> ## ✅ 23 KASIM 2026 AKŞAM: VAKA 5 METNİ YENİ DÜZENDE, KAPIDAN GEÇTİ — SIRADA VAKA 4'ÜN EKSİK LİSTESİ (yeni pencere buradan başlar)
> **Yapılanlar (hepsi `main`'de, Barbaros'un onayıyla):**
> - `219f1f6` Kararlar: Muammer iskelede soruyor (`karar_soru`, seçim karesi K88), dört SEÇENEK, Cengo karar satırları etiketli,
>   beş `cengo_kanit` satırı; `## ucret` ve kesinti kalktı, ücret kademeleri eşit (40.000); uzun replik bölündü.
> - `2f63a5d` 196 sahne satırına `ekran`/`yuz` etiketi (söz aynı; kapı 418 bulgu → 18). Kapı: yollar koddan `vakaN_kapi.md` → `## yollar`;
>   Vaka 1–5 kapıya kapı kaydı yazılınca girer; anılan kişi yalnız o vakada görünenlerden (V1'in "Çaycı" figürü V5'te Kadir'i çalıyordu).
> - `ddec175` Kalan 18 bulgu: 11 nesneli poz (kanon + yer tutucu: muammer.kutu, kadir.tepsi, efe.simit, gorevli.defter, simitci.tabla,
>   nedim.baston, peri.ipek.canta, cengo.balikci.kollar/simit, selim.sandalye, ismet.dikiyor), 3 küçük söz değişikliği, K79 bağlama,
>   `vaka5_bayrak.md`. **Kapı V5 hikâye GEÇTİ**; commit kancası V5'i de denetliyor (`kapida()`: n ≥ 6 ya da kapı kaydı var).
> - `9758009` Tur yolları koddan `sablon/vakalar/vakaN_tur.md`'ye (V1–V8): yeni vaka (V9…) araçları değiştirmez, öbür vakaları
>   yeniden denetletmez. Eski/yeni tur üç yolda birebir aynı.
> **▶️ YENİ PENCERE: VAKA 4 (Barbaros, 23 Kasım akşam — "yeni pencerede V4'ün eksik listesi").** V5'te izlenen sıra, aynen:
> 1. **Eksik listesi, dosya değiştirmeden** (SUREC-1; Barbaros'a kısa, maddeli, önce sonuç): doğrulayıcı uyarıları (`node dogrulayici.js`
>    → V4 satırları; V5'te K19 cengo_kanit, K20 karar_soru/SEÇENEK, K21 uzun replik çıkmıştı) · diyaloğun araçla yazılıp yazılmadığı
>    (geçici klasörde: `VERI_DIZIN=<geçici> node arac_diyalog.js ../sablon/vakalar/vaka4_diyalog.md V4`; V5'te tek engel etiketsiz
>    `**CENGO:**` karar satırlarıydı — SATIR-36) · `## ucret` ve SONUÇ'taki kesinti (YAPI-32: silinir, kademeler eşit) · sızıntı
>    (`node arac_sizinti_tur.js V4 40` + `YENI_UI/sizinti_okuma.txt` elle) · dört yol turu (`vaka4_tur.md` yolları) + satır–resim.
> 2. **Kapı ölçümü:** `vaka4_kapi.md`'yi `vaka5_kapi.md` gibi yaz (`## yollar` = `vaka4_tur.md`'deki dört yol + karar sırası/suçlama;
>    `## eş söz`; `## poz` boş — V4'ün de kendi resmi YOK, V5 gibi; `## kalsın`), sonra
>    `node arac_kapi.js V4 hikaye --yeniden`. **Bu dosyayı bulgular bitmeden commit etme** — commit edilince V4 kapıya girer, her V4
>    commit'i kapıdan geçmek zorunda kalır (V5'te öyle yapıldı: dosya en son commit'te girdi).
> 3. **Etiketler (mekanik, söz aynı):** `node arac_ekran_etiket.js ../sablon/vakalar/vaka4_diyalog.md <kapının "tur çıktıları" klasörü>`
>    (önizleme, sonra `--yaz`) → `node arac_diyalog.js …` → kapı yeniden. V5'te K1/K8 358 bulguyu bu kapattı. Tuzak: kanonda başka vakanın
>    aynı adlı figürü olabilir (kapı artık yalnız o vakada görünenlere bakıyor); eş sözler (`çaycı`, `usta` …) `vaka4_kapi.md`'ye.
> 4. **Metin kararları Barbaros'ta** (taslak + onay, söz değişen commit'e `[söz onaylı]`): karar sorusu (soran kişi, ekran, seçim karesi =
>    kovalamaca sonundaki bir K), dört SEÇENEK, Cengo karar satırları `**CENGO [ifade]:** … {yuz: peri.x}`, her doğru kanıta
>    `## cengo_kanit` satırı (yalnız o kanıtın bilgisi), satır–resim İŞ'leri. **V4'ün kendi resmi YOK** (24 yer tutucu: A30–A35, feraye, tarik, rana, zerrin,
>    sebnem, `MASA_V4`; gömülü 2–3 resim büro gibi ortak arka plan) → V5'teki gibi nesneli poz serbest, resimler zaten yeni üretilecek.
>    **Resmi olan eski vakalar V1, V2, V3** (23 Kasım ölçüm): onlarda yeni poz = yeni resim; önce kare bağlama / parantez çıkarma / kalsın.
> 5. **Bitiş:** kapı GEÇTİ → `vaka4_kapi.md` dahil commit → push. Sonra DEVIR'e **V4 resim notu** (V5'inki gibi: Oğuz Bey'e; yeni metne
>    yeni pozlar, değişen kareler, benzerlik; V4'te eski resim yok → "eskisinden farklı görünmez" kuralı V4'e uygulanmaz,
>    V1–V3'te GEÇERLİ).
> **Açık kalanlar:** V5 sızıntı okuması YAPILDI (23 Kasım akşam, temiz). V5 resim işi Oğuz Bey'de (yukarıdaki 🖼️ bölüm). Öneri bekliyor:
> araç değişikliğinde commit bütün vakaları beklemesin (yollar artık vaka dosyasında; yalnız ortak araç/motor/arayüz değişince olur).
> V5'in dört yolunda bilinen: kapanıştaki "Gizem pencerenin önünde" satırında tur aracı `gizem_tel` uyarısı basar (aday, kapı saymaz).

> ## ▶️▶️▶️▶️ 23 KASIM 2026 ÖĞLEDEN SONRA: YENİ İŞ BÖLÜMÜ — BARBAROS VAKA 5→1 METNİ, OĞUZ BEY RESİMLER (yeni pencere buradan başlar)
> **Başlamadan önce** aşağıdaki "🔧 BAŞLAMADAN ÖNCE" üç adımı (pull, kapı kancası, hazırlık denetimi) — her pencerede, her bilgisayarda.
>
> **Plan (Barbaros, 23 Kasım 2026):**
> - **Barbaros (kendi bilgisayarı):** Vaka 1–5 yeni kurallarla elden geçer, **geriye doğru: V5 → V4 → V3 → V2 → V1.** Her vaka için
>   önce Claude **eksik listesini** çıkarır (hangi kural tutmuyor; iş başlamadan büyüklüğü görünsün), sonra Barbaros eksikleri giderir.
>   V5 ilk çünkü yeni düzene en yakın (doğrulayıcı uyarısı V5 3 · V4 6 · V3 7 · V2 5 · V1 7).
> - **Oğuz Bey (kendi bilgisayarı):** önce **Vaka 7 ve 8'in resimleri** (V7 üretimi Barbaros'un denemesinden Oğuz Bey'e geçti; aşağıdaki
>   23 Kasım sabah notu ve `uretim/v7/DURUM.md` en üst: sırada 16 Kasım'da üretilen 12 resmin denetimi, G12, G2, Parti 2). Sonra
>   **Vaka 5→1'in yeniden üretilecek resimleri**.
> - **Resim aktarımı vaka vaka (beşinin sonu beklenmez):** bir vakanın metni onaylanınca o vakanın resim işi
>   Oğuz Bey'e geçer. **23 Kasım akşam değişti (Barbaros): hazırlık da (liste, istemler, istem kontrolü) Oğuz Bey'in bilgisayarında;
>   görünüş kararlarını Oğuz Bey verir** — Barbaros her vakanın metni bitince DEVIR'e o vakanın resim notunu yazdırır (V5'inki en üstte). Yeniden üretilen resim eskisinden farklı görünmez (aynı yüz, saç, kıyafet, ölçek, zemin, tarz;
>   eski onaylı resim 1. referans) — 19 Kasım kararı aşağıda "🖼️ VAKA 1–5 RESİMLERİ". Eski iş sayfası araçları arşivde; referanslar
>   `uretim/referanslar/` ve `uretim/vN/referanslar/` (Peri'nin eski dekolteli referansları kullanılmaz).
> - **Çakışma:** iki bilgisayar ortak dosyalara yazar (`kaynak/yeni/game_data.json`, `gorseller.json`, `kisiler.json`, `yeni/index.html`).
>   İşe başlarken `git pull`; her küçük adımdan sonra commit + hemen push. Çakışmada veri ve sayfa elle birleştirilmez: diyalogdan
>   `arac_diyalog.js` ile yeniden yazılır, sayfa `build_html.js` ile yeniden derlenir.
> - **Bilinen:** metni değişen vaka, resimleri yenilenene dek yayında eski resimlerle görünür (bazı karelerde metin–resim farkı olabilir).
>
> **Vaka 1–5'in bugünkü durumu (Claude ölçtü, 23 Kasım):** diyalogları **eski biçimde** — `arac_diyalog.js` yazamıyor (kapı commit'te
> "KOD-38 — araçla yazılamayan (eski biçim) diyaloglar atlandı: V1…V5" diyor); **kapıda tanımlı değiller** (`kaynak/arac_kapi.js` YOLLAR
> yalnız V6–V8; `vakaN_kapi.md` yok — SUREC-14); V4 ve V5'in `vakaN_gorsel.md`'si yok; `vaka3_gorsel.md` eski araçla yazılmıştı (başındaki not).
> **Yeni pencerede ilk iş: Vaka 5'in eksik listesi** (dosya değiştirmeden; önce Barbaros'la konuş — SUREC-1): doğrulayıcı uyarıları,
> diyaloğu yeni biçime çevirmenin kapsamı (V6 örnek: `vaka6_diyalog.md`), kapı kurulumu (YOLLAR + `vaka5_kapi.md`), sonra kapı hikâye,
> sızıntı (`arac_sizinti_tur.js V5 40`), satır–resim. Liste sahibine kısa ve maddeli.
>
> **Bu pencerede yapılanlar (23 Kasım, hepsi `main`'de):** V6 bütün denetimlerden geçiyor (doğrulayıcı, 8 test, kapı hikâye + resim,
> sızıntı) · `arac_el.py` önbellek kodlaması düzeldi, kapıya KOD-93 (kodlamasız `open()` olan `.py` commit edilmez; `5287395`) ·
> Vaka 2–3 eski iş sayfası araçları arşive, ortak kalıp `sablon/is_sayfasi_sablon.html` · Jale'nin 114 harflik repliği ikiye bölündü (`4bb1026`).

> ## ▶️▶️▶️ 23 KASIM 2026: ÜRETİME DÖNÜLDÜ — VAKA 7 PARTİ 1 BARBAROS'UN BİLGİSAYARINDA (yeni pencere buradan başlar)
> **🔧 BAŞLAMADAN ÖNCE — HER BİLGİSAYARDA, SIRAYLA (Claude kendisi yapar, sahibine sormadan):**
> 1. `git pull` (SUREC-8).
> 2. `git config --get core.hooksPath` → `.githooks` değilse `git config core.hooksPath .githooks` (kayıt kapısı; KOD-35).
> 3. Hazırlık denetimi (CODEX-19): `python -c "import onnxruntime, PIL, numpy, torch, open_clip"` (Oğuz Bey'de `py`), `codex --version`,
>    `codex login status`. Eksik varsa üretime başlama, eksik listesini sahibine ver (`uretim/KURULUM_ORTAK.md`).
> Sonra `uretim/v7/DURUM.md` en üstüne "üretim <kimin> bilgisayarında" satırı yazılır (iki bilgisayar aynı anda üretmez).
> **Önce `uretim/v7/DURUM.md` en üst (günün kaydı orada), sonra `uretim/CLAUDE.md`.** Üretim Barbaros'un bilgisayarında DENEME olarak
> başladı ("sorun çıkarsa burada halledelim; sonra asıl üretim Oğuz Bey'de"). Aynı anda iki bilgisayarda V7 üretilmez.
> **Yapılanlar (hepsi `main`'de):**
> - Peri'nin V7 giriş kıyafeti `kadife7` (bordo kadife etek + krem triko; manto V1'de kaldı, V8'de V1'in aynısı) — `138cdbe`.
> - Bugün üretilen 7 resim onaylı (`uretim/v7/onayli/`): G1 Peri kartı, G4 Süheyla, G5 Nesrin (G5z'den), G6 Şükrü, G8 Kaan (G8z'den),
>   G9 Ercan (G9z'den; benzerlik Cengo 1,41 → Barbaros "kalsın", `vaka7_kapi.md`), G10 Necmi. El onayı Barbaros'ta (`uretim/v7/el_onay.md`).
> - **Görünüşü değişen üç konuk** (benzerlik aracı kaldırdı, Barbaros onayladı; form §16, `adaylar.tsv`, istemler): **Süheyla** dolgun
>   yuvarlak yüz + kalın siyah gözlük · **Kaan** açık sarı düz kısa saç, kısa boy, bebek yüzü · **Ercan** geniş kare yüz, kalın kaş, yassı burun.
>   Diyaloğa dokunulmadı.
> - `zemin.tsv` yazıldı (Ercan gri-mavi, öbürleri açık bej). ⚠ Kaan'ın temeli gri-mavi zeminde, saçı açık sarı → gömmede hale (DENETIM-37).
> - `sablon/vakalar/vaka7_gorsel.md` yazıldı (LISTE'den, Parti 1; `arac_el.py` istiyor).
> **Deneme sırasında bulunan ve düzeltilen araç hataları:** `dongu.sh` `PY` boşken `set -u` ile çöküyordu · istem kontrolü yeni ISTEM-44'e
> G5/G10'da takıldı (sona `## Düzeltme 1`) · `arac_el.py` Windows'ta "→" basamıyordu (UTF-8) · **commit kapısı** (`.claude/kapi_hook.js`):
> onaylı resim / el onayı / görsel tablosu kaydedilirken vakanın TAMAMINI denetliyordu, üretim sürerken hiçbir onay kaydedilemiyordu →
> artık onaylı resim yalnız kendi üç aracından + el onayından (`arac_el.py --kapi`) geçer; vakanın tamamı gömmede (Barbaros "Evet").
> · `arac_el.py` önbelleği (`YENI_UI/el/sayim.json`) kodlamasız yazıyordu, V6 resim kapısı duruyordu → UTF-8 + yarım dosya bırakmaz;
> kapıya KOD-93 bağlandı (kodlamasız `open()` olan `.py` commit edilmez; `kaynak/arac_kodlama.js`). V6 bütün denetimlerden geçiyor (23 Kasım).
> **Sırada (öğleden sonra: artık Oğuz Bey'in işi — yukarıdaki yeni iş bölümü):** Oğuz Bey'in 16 Kasım'da ürettiği 12 resmin denetimi — `uretilen/` G3 (Cengo smokin kartı),
> G7/G7z (Vedat), G11, G13–G20 (mekânlar). Sonra G12 (G11 onayına bağlı), G2 (Peri gala kartı, engellendi → `WEB_G2.md`, web'de),
> sonra Parti 2 (`LISTE.md`). Döngü: `cd uretim && KOL=2 SADECE="…" DONGU_LOG=<scratchpad> ./dongu.sh 7`.
> **Oğuz Bey'e bekleyenler:** (1) ✅ KAPANDI 25 Kasım 2026: 90 ₺ `vaka7_form.md` §17 fiyat tablosuna eklendi (metin aynı) — eski not: "Doksan lira" uyarısı — `[K22] V7: "doksan lira" (90 ₺) fiyat tablosunda yok` (KOD-77, YAPI-34);
> `vaka7_diyalog.md` satır 234 ve 243; tabloya dayanağıyla yaz ya da metinden çıkar — karar Oğuz Bey'de (Barbaros bilmiyor), üretimi
> durdurmuyor. (2) V8'de Tarkan = Nihat mı. (3) Bilgisayarında bir kez `git config core.hooksPath .githooks`.
> **Çalışma biçimi:** sahibine hep TÜRKÇE yaz (ara notlar dahil); kısa, tek soru, somut örnek.

> ## (önceki) 22 KASIM 2026 GECE: MADDE 4, MADDE 5 VE GÖZDEN GEÇİRME BİTTİ → `sablon/kurallar/PLAN.md` (52)…(71); SIRADA ÜRETİME DÖNÜŞ (sahibi "üretim yok"u kaldırır)
> Bu pencerede `main`'de: madde 3 bitti (istem kontrolüne ISTEM-5/6/12/14/19/21/35/44, SATIR-17; döngüye CODEX-19/22; K20 boy, K24
> satırsız ifade; gömmede 3:4 kapısı — ARAYUZ-6), **eski oyun arşivlendi** (`1a60aee`; veri, 22 test, 4 araç `arsiv/kaynak/eski_oyun/`;
> kökteki `index.html` donmuş, ana adres değişmedi; derleyici ve doğrulayıcı tek kip; 🛠 DEV_MOD söküldü), yeni oyuna üç ortak test
> (`f795856`: kayıt, bozuk veri, takılma; `kaynak/`'ta 8 test), madde 4'ün 4.1–4.7'si (dakika hedefi kalktı; kasa döneminin iki test
> denetimi; Python'u programlar kendisi bulur; arşive yeni bir şey yazılmaz; istem kalıbı `uretim/ISTEM_KALIPLARI.md`'ye döndü; alert
> yerine sayfa içi uyarı; yüzde denetimde ölçü). (4.8 ve kalanı bitti; "üretim yok" 23 Kasım'da kalktı.)

> ## (önceki) 21 KASIM 2026 GECE GEÇ: MADDE 3 SÜRÜYOR → `sablon/kurallar/PLAN.md` EN ÜST KUTU ("MADDE 3 BURADAN SÜRER")
> Bu pencerede yazılanlar `main`'de: kolay ve faydalı 18 aday (`1639910`, `268eea6`, `7f5d874` — K20 sabitler, kapıda CODEX-17/25 ve KOD-1,
> istem denetimleri, künyesi eksik altı kişi, masa kartı), sonra YAPI-25 (`e2ac785`) ve KOD-38 (`aae4326`). Kalan adaylar gruplu olarak
> PLAN'da; ilk iş sahibine sorulmuş TON-9 (replik uzunluğu). Oğuz Bey'e soru: V8'de Tarkan = Nihat mı.

> ## ▶️ 21 KASIM 2026 AKŞAM: ADIM 4 SÜRÜYOR — SIRADA MADDE 3 → `sablon/kurallar/PLAN.md` EN ÜST KUTU ("ADIM 4 BURADAN SÜRER — MADDE 3")
> Bugün `main`'de: **beş program bağlandı** (`d1ec1f6`: commit'te testler; döngü tarz/yüz/benzerlik çıkış koduna bakar ve kapı onaylı resimde
> araçları yeniden koşar; istem denetimi yazı benzerliğini çağırır; gömme commit'i yalnız o vakanın resim kapısını açar; diyalogda söz farkı
> commit'i durdurur; git kancası `.githooks/commit-msg` — Oğuz Bey'in bilgisayarında bir kez `git config core.hooksPath .githooks`) ve
> **hatırlatma listelerine Claude bakar** (`ee0a081`: `arac_uygulayici.js kayit|bitti`, `vaka<N>_hatirlatma.md`; sahibine yalnız sorunlu
> madde, onay anında). Sırada: 91 program adayı (madde 3), sonra çelişkiler, eski açıklar, kuralları gözden geçirme sayfası, üretime dönüş.
> "Üretim yok" sürüyor.

> ## (önceki) 21 KASIM 2026 SABAH: ADIM 4 SÜRÜYOR → YENİ PENCEREDE `sablon/kurallar/PLAN.md` EN ÜST KUTU ("ADIM 4 BURADAN SÜRER")
> Adım 4'ün ilk iki parçası `main`'de (`b262e87`, `f812f60`): 667 kuralın hepsinin `*Uygulayıcı:*` satırı var (program 158, talimat 14,
> hatırlat 374, yok 229); hatırlatma listesi `sablon/kurallar/HATIRLATMA.md` (programla, `arac_uygulayici.js`); her üretim adımı listeyle
> kapanır (SUREC-43). Sahibi şu soruya cevap bekliyor: önce **durdurmayan beş programı bağlamak** mı (öneri), **uzun listeleri
> (adım 3, 8, 10 ~100 madde) kısaltmak** mı. Ayrıntı, açık sorular, araçlar: PLAN.md en üst kutu. "Üretim yok" kararı sürüyor.

> ## (önceki) 20 KASIM 2026 GECE: ADIM 3 BİTTİ → YENİ PENCEREDE ADIM 4
> Bütün kurallar `sablon/kurallar/KURALLAR.md`'de; eski kural belgeleri `arsiv/`'de; dersler kuralların altında, kullanılmamış
> fikirler `sablon/FIKIR_HAVUZU.md`'de. Sahibi Adım 4'ü (her kurala program ya da adımda hatırlatma) yeni pencerede yapacak:
> **`sablon/kurallar/PLAN.md` en üst kutu "ADIM 4 BURADAN BAŞLAR"** — eksiksiz başlangıç, açık sorular, tuzaklar orada.

> ## 🛑 BARBAROS (20 Kasım 2026, öğleden sonra): ÖNCE KURALLAR, ÜRETİM YOK
> Kural işi (Adım 3 tek `KURALLAR.md`, Adım 4 otomatik uygulama) bitmeden Vaka 7/8 resimleri ya da Vaka 1–4 geçişi önerilmez.
> Aşağıdaki "Sırada: Vaka 8'in resim aşaması…" bu kararla bekliyor. Durum ve sıradaki iş: `sablon/kurallar/PLAN.md` en üst kutu.

> ## ✍️ ORTAKTAN BARBAROS'A (20 Kasım 2026, 03:45) — ✅ VAKA 8 ONAY 2 VERİLDİ, HİKÂYE DONDU
> - Ortak: **"Vaka 8'i bu hâliyle bırakıyoruz."** Resimsiz oyun yayında (`…/paravan/yeni/`), metin `sablon/vakalar/vaka8_diyalog.md`,
>   okunur hâli `vaka8_okuma.md` (satır numaralı). Form başına Onay 2 değişiklik kutusu, `vaka8_baslangic.md` süre tablosuna adım 6 yazıldı.
> - Son durumda doğrulayıcı (iki oyun) PASS, testler geçti, eski `index.html` md5 `bc8714634561` değişmedi, kapı V8 hikâye GEÇTİ, sızıntı 40 yol temiz.
> - **Sırada (plan, 12 Kasım):** Vaka 6–7–8 resimsiz dondu → Vaka 8'in resim aşaması (adım 8 istemler; yeni setler `kilik` mantosuz,
>   `onluk8`, `recel`, `manto8_son`; kareler K155–K201) ve/veya Vaka 1–4'ün yeni kurallarla geçişi. Hangisinin önce geleceği sizde.
>
> Onay 2 sırasında yapılanlar:
> - Yüzleşme ve kovalamacada ortağın satır düzeltmeleri (263, 295, 326, 337–353, 362, 418–434) işlendi. Ağa düşüş artık
>   Peri'nin fırlattığı kavanozla. Nihat "yarısı" değil "teknedeki para senin" diyor; kararlarda pay yerine bütün para.
> - **03:10 — Tek manto (ortağın kararı):** Vaka 8'de yedek manto YOK. Peri kılık değiştirirken mantoyu büroda paravana asar;
>   Cengo şoför üniforması almaya çıkarken onu sessizce alır (yeni kare K201), arabanın yan koltuğunda saklar. Yüzleşme ve
>   kovalamaca yeni `onluk8` setiyle (önlük, kep/gözlük yok); Peri yüzleşmede "Kraliçe önlükle de suçlar." der. Bagajda reçel
>   önlüğe bulaşır; hortumdan sonra Cengo aynı mantoyu getirir. `kilik` artık mantosuz (saten bluz + etek üstüne önlük).
> - **Kapanış (ortak):** "Ofise ilk bu mantoyla gelmiştiniz…" satırı artık Cengo'nun (Gizem ilk vakada yoktu); Peri cevabı Cengo'ya.

> ## ✍️ ORTAKTAN BARBAROS'A (19 Kasım 2026, 22:05) — VAKA 8 BAŞLADI, ONAY 1 VERİLDİ
> - **Kurallar (V7'den sonra):** kural kitabına **15c** (konuklar birbirine benzemez; soru 30 sözüyle) işlendi; 6. parça
>   güncellendi (§0 önceki vakalardan ayrışma, "eski konuklardan ayıran" satırı, kasa yok, sabit "4 ifade" yok);
>   `arsiv/sablon/TASLAK_tekrar_onleme.md` §1'e V6–V7 eklendi.
> - **Vaka 8 "İade"** (Bilmece): suçlu Peri'nin avukatı değil, onun adamı "Avukat Tarkan" (Ozan); kovalamacada patronu
>   **Nihat Kora**'ya götürür, ikisi birlikte yakalanır; kararı Nihat sorar. Kayıt: `sablon/vakalar/vaka8_baslangic.md`,
>   form `vaka8_form.md` (Onay 1 ✅). **Kanona girdi:** avukatın adı Nihat Kora; Cengo'yu tanımaz, kimliğini otoparktan
>   aldılar; Ozan; taç büroda. Sıradaki: diyalog (adım 3).
> - **Sana not:** Nihat'ın ve Peri'nin parasının akıbeti karara bağlı → kural 28 gereği Sezon 2'de anılmaz.

> ### 🔑 YETKİ (17 Kasım 2026, Barbaros'un kararı): **Oğuz Bey'in hesabı Paravan'da HER ŞEYE yetkili** — kod, kurallar (kural
> toplama işi dahil), metin, resim, yayın; Barbaros'a danışmadan karar verir ve yapar. Sebep: Barbaros'un haftalık sınırı doldu (Cuma
> sıfırlanır); kural toplama işini Oğuz Bey'in hesabıyla sürdürecek. Aşağıdaki "kurallar Barbaros'ta / Barbaros'a danışılır" sözleri bu
> kararla askıda; Barbaros geri alana dek geçerli. Kural işi: `sablon/kurallar/PLAN.md` en üst kutu.
>
> ### 🖼️ VAKA 1–5 RESİMLERİ (19 Kasım 2026, Barbaros'un kararı): metinler yeni kurallara göre geçirildikten sonra **yalnız yeni
> metne uymayan resimler** yeniden üretilir (satır–resim denetimi ve kapı hangilerini işaretlerse). Yeni üretilenler eski, uyan
> resimlerden **farklı görünmemeli**: aynı yüz, saç, kıyafet, ölçek, zemin ve çizim tarzı. Yol: eski onaylı resim 1. referans (yüz/tarz),
> o kıyafetin kıyafet kartı eski resimden çıkarılır, her yeni resim `arac_tarz.py` ile eski setle karşılaştırılır ve oyunda eski
> komşularıyla yan yana konup bakılır.
> **Not (23 Kasım 2026 ölçüm):** bu karar yalnız resmi olan **V1, V2, V3** için geçerli. **V4 ve V5'in kendi resmi hiç yok** (hepsi gri
> yer tutucu); onların resimleri baştan üretilir, "eskisinden farklı görünmesin" uygulanmaz.
>
> ## 📚 BARBAROS İLE — KURALLARI TEK DOSYADA TOPLAMA (16 Kasım 2026 akşam) — KRİTİK, YARIM, AYRI PENCEREDE SÜRECEK
> **Önce `sablon/kurallar/PLAN.md`'yi baştan sona oku** (neden, sahibiyle anlaşma, yapılanlar, plan, bulgular, bekleyen sorular).
> Kısaca: kurallar 34 belgeye dağılmış ve çoğu kendiliğinden uygulanmıyor (G4 Süheyla = V6 Jale bu yüzden geçti). Ham liste
> çıkarıldı (`sablon/kurallar/HAM.md`, 3.585 kayıt), eski oyunun 18 belgesi `arsiv/`'e taşındı, `kaynak/OKUBENI.md` bölündü.
> **Durum (17 Kasım akşam):** adım 1 ve adım 2 bitti; 41 soru cevaplandı ve işlendi (çelişki 0). Sıradaki adım 3 (tek `KURALLAR.md`). Açık soru yok (Cengo'nun saçı her vakada aynı — 19 Kasım). **PLAN.md en üstteki kutudan devam.** Sahibiyle en basit, en kısa Türkçe. Oğuz Bey etkilenmez.

> ## 🛑 OĞUZ BEY'E — VAKA 7 RESİMLERİ DURSUN (Barbaros, 16 Kasım 2026 gece). ÖNCE BARBAROS'LA PERİ'NİN KIYAFETİ KONUŞULACAK.
>
> **Barbaros'un talimatı:** Vaka 7'nin resimlerine **Barbaros'la Peri'nin kıyafetini konuşmadan başlanmaz.** Döngü çalışıyorsa durdur
> (`touch uretim/v7/DUR`; kalan `codex`/`bash` süreci var mı bak). Üretilmiş resim varsa onaylama, gömme; olduğu yerde beklesin.
> Konuşma bitince Barbaros "başla" der ve kararlar buraya yazılır; o zamana kadar V7'de istem yazmak serbest, üretmek değil.
>
> **Konuşulacak (Barbaros'un sorusu):** kırmızı manto açılışta ve Vaka 1'de var, V2–V6'da hiç yok; V7'de geri dönüyor. Kanonda
> "Peri'nin evden çıkardığı tek giysi" — yani aynı manto, Vaka 1'deki gibi görünmeli. Ama G1 kartı (`uretim/v7/prompts/G1.md`) Vaka
> 1'deki resimden farklı tarif ediyor: **düğmeli, önü kapalı, kapaklı cepli**; Vaka 1'deki manto (`kaynak/yeni_gorsel/sprite/
> peri_manto_normal.webp`) **kruvaze, yalnız kuşakla bağlı, geniş yakası açık, kapaksız cepli, altında V yakalı krem saten bluz**.
> Bu hâliyle üretilirse oyuncu başka bir manto görür. Claude'un önerisi: G1, Vaka 1'deki mantoya göre düzeltilsin (biçim için
> Vaka 1 resminin dekoltesiz kırpığı referans). Peri'nin öbür V7 kıyafetleri (`gala` balo elbisesi, `altin`, `altin_temiz`) de
> aynı konuşmada geçilsin. *(Kural: SUREC-40)*

> ## 📏 ORTAKTAN BARBAROS'A (16 Kasım 2026, 22:00) — YENİ GENEL KURAL İSTEĞİ: KONUKLAR BİRBİRİNE BENZEMEZ
> Oğuz Bey bunun bütün seri için genel kural olmasını istiyor ("her vakada bir kez kullanılacak, bir daha kullanılmayacak
> karakterler kesinlikle birbirlerinden farklı olsun"). Kural kitabı senin işin; önerilen metin aşağıda, sen işle (sigara kuralı 19a
> gibi). Şimdilik yalnız resim talimatında duruyor (`uretim/CLAUDE.md` 9b).
>
> **Öneri — 2. parça, 15a'nın yanına, 15c:** *"Konuklar birbirine benzemez (ortağın kararı, 16 Kasım 2026; bütün seri). Bir vakaya
> özgü her karakter (müşteri, şüpheli, tanık, yan karakter) önceki BÜTÜN vakaların konuklarından açıkça farklıdır: yüz biçimi, saç
> (renk, kesim), beden, yaş ve kıyafetten en az ikisi ayrılır ve her birinin tek bakışta tanınan bir ayırıcı işareti olur (gözlük,
> çil, kel tepe, altın diş, örgü…). Sürekli karakterler (Peri, Cengo, Gizem; birden çok vakada dönen kişiler) bunun dışındadır, her
> vakada aynı kalır. Denetim iki yerde: form yazılırken tarif eski konukların tarifleriyle (Onay 1'de), resim üretilince temel figür
> en yakın iki eski konukla yan yana (7. parça; `uretim/CLAUDE.md` 9, 9b). Yüz aracının puanı yetmez, göz karar verir."*
>
> **Bağlı yerler (öneri):** 6. parça (form) karakter tarifine "eski konuklardan ayıran: …" satırı; 7. parça Onay 1 denetimine
> "tarif eski konuklarla karşılaştırıldı" maddesi. **V1–V6:** yeniden geçirilirken aynı göz denetimi yapılsın (V6'da Müzeyyen,
> Dilek, Tahsin, Recep zaten değiştirilmişti; ama Necmi/Ercan Recep'in yüzüne kaydı — üretici aynı kalıba dönüyor). *(Kural: SEZON-19)*

> ## 🖼️ ORTAKTAN BARBAROS'A (16 Kasım 2026, 21:50) — V7 PARTİ 1 ÜRETİLDİ; DURDURMA NOTUN GÖRÜLDÜ
> Senin durdurma notun gelmeden döngü Parti 1'i bitirmişti (21:23). **Hiçbiri onaylanmadı, gömülmedi**; yeni üretim yok.
> - Üretilen: G1 (manto kartı), G3 (smokin kartı), 7 konuk temeli (iki zeminle), 9 mekân (G11, G13–G20). Hepsi tarz GEÇTİ.
>   **G1 senin dediğin gibi Vaka 1'deki mantodan farklı** (düğmeli, kapaklı cepli): konuşmada düzeltilecek. G2 (gala kartı)
>   filtreye iki kez takıldı → `uretim/v7/WEB_G2.md`. G12 (büro gece) G11'i bekliyor.
> - **Ortağın yeni kuralı** (`uretim/CLAUDE.md` 9b): vakaya özgü karakterler eski konuklardan tamamen farklı. Kaan, Ercan, Necmi,
>   Şükrü yeni görünüşle yeniden yazıldı (Kaan'a gözlük: diyalog satır 113). Ayrıntı `uretim/v7/DURUM.md`.
> - **Araç düzeltmesi:** `istem_kontrol.sh` "smokin"i sigara sanıyordu (`smok` deseni) → `smoke|smoking`.
> - Senin "başla"nı bekliyoruz.

> ## ✍️ ORTAKTAN BARBAROS'A (16 Kasım 2026 gece) — VAKA 7 YENİ DÜZENE GEÇTİ (ADIM 2, madde 1–6)
> Senaryo aynı; yalnız V6'nın yeni düzeni uygulandı (`sablon/vakalar/vaka7_diyalog.md`):
> 1. **Kararı Nesrin sorar** (`## sahne karar_soru`, çerçeve odası, itiraftan hemen sonra): "Rulo sizde, hanımefendi. Satış
>    sekizde başlıyor. Süheyla Hanım'a ne diyeceksiniz?" Seçim karesi **yeni K154** (Nesrin taburede, masada açık rulo, Peri ve
>    Cengo karşısında) — `gorseller.json` yer tutucu ve tarif listesine eklendi.
> 2. **Peri'nin 4 SEÇENEK cümlesi** yazıldı (sonuç söylemez, rakam yok).
> 3. **Cengo'nun 4 karar satırı** büroda, etiketli replik (`**CENGO [ifade]:** … {yuz: peri.x}`); "Büroda veririm" → "Kutu senin, Peri…".
> 4. **Cengo'nun 4 kanıt satırı** (`## cengo_kanit`: kopya_eli, onarim_nesrin, rapor_evde, eski_tuval); her biri yalnız kendi kanıtı.
> 5. **Tacın parası (ortağın kararı):** Peri'nin parası Süheyla'nın elli bin ücreti, eksiğini Cengo kapatır. Sus: ücret satıştan önce
>    verilir, eksiği Cengo telefonla toplar ("kasa yetmezse" kalktı). Cengo'ya bırak: "senin on binin" → "senin elli binin". İhbar:
>    "Elli bin ücretiniz içinde, eksiği benden." Fiyat tablosu (`vaka7_form.md` §17) güncellendi, kesinti satırı silindi.
> 6. **Kasa şakası kalır** (ortağın kararı): "Kasada ne var?" — büronun para kutusu, hikâye eşyası.
> 7. **V6 satır 39 dersi:** V7 satır 39'da (Süheyla eşikte, K152) `gir: suheyla` kalktı; Süheyla 40. satırda giriyor.
> Denetim: `arac_diyalog.js` geçti, doğrulayıcı (iki oyun) PASS (V7 K8 uyarısı önceden de vardı), testler geçti, **`arac_kapi.js V7 hikaye`
> GEÇTİ** (eski 11 K2/K8 bulgusu kapandı), `arac_sizinti_tur.js V7 40` temiz (1371 ekran). Cengo/Peri ifadeleri kapanış setinin tablosundan (V7 resimleri henüz yok).

> ## 🖼️ OĞUZ BEY'E — VAKA 6: G74 (K104) YENİDEN ÜRETİLECEK (Barbaros, 16 Kasım 2026)
>
> "Torba" → "elbise kılıfı" sonrası (kapı ve sızıntı temizdi; Barbaros'un önceki hatırlatması böylece kapandı) tek sorun resimde:
> **G73'te (K103) Cengo büyük beyaz elbise kılıfını tutuyor, bir sonraki kare G74'te (K104, "Kuyruğu ben tuttum") kucağında küçük bej
> bez kese var.** Hem art arda iki karede süreklilik bozuk (SR-B/SR-D) hem metinle çelişiyor; kapı resmin içindeki nesneye bakmadığı
> için yakalamadı. Barbaros'un kararı: **G74 yeniden üretilir.**
> - İstem: `uretim/v6/prompts/G74.md` → **`## Düzeltme 3`** yazıldı (Cengo G73'teki gibi uzun beyaz, fermuarı açık gelinlik kılıfını
>   tutar; kese/torba yok; referansa `onayli/G73.png`). İstemin `## Kontrol` ve gövdesindeki "torba" sözü Düzeltme 3 ile geçersiz.
> - Komut: `cd uretim && ./istem_kontrol.sh v6/prompts/G74.md` → `SADECE="74" KOL=1 ./dongu.sh 6`. Eskisi `red/G74_red2.png`.
> - Denetim: tarz, el (nesne tutan el yakın bakış), göz — Müzeyyen gergin (Düzeltme 2), kılıf G73'tekiyle aynı. Gömme K104;
>   sonra doğrulayıcı, iki derleme, testler, `arac_kapi.js V6 resim`. `uretim/v6/DURUM.md`'ye yaz. Bitince bu not silinir.

> ## ✅ ORTAKTAN BARBAROS'A (16 Kasım 2026 akşam) — VAKA 6 BİTTİ, ORTAK ONAYLADI
> Oğuz Bey Vaka 6'yı son hâliyle onayladı ("Altı bitti"). Senin düzeltmenden (`826c9e6`) sonra ortağın istediği değişiklikler:
> 1. **Satır 39 (giriş, kapı çalınıyor):** kapı karesi (K120) belirirken büroda Eylül'ün figürü bir an görünüyordu. `gir: eylul`
>    39'dan kalktı; Eylül 40. satırda ("Baba!") giriyor. Yalnız diyalog, kod değil (`1d80b9b`).
> 2. **"Torba" → "elbise kılıfı"** bütün Vaka 6'da: replikler, anlatı, olgu/ipucu/çıkarım metinleri, çözüm, hikâye, kanıt adı
>    ("Elbise kılıfını tutanlar"), form ve görsel tablosu. Uzun kalan üç yerde ikinci geçiş "kılıf". Olgu kodu `prova_torba`
>    değişmedi. **Kural kitabı 22c'deki V6 örneği de aynı biçimde değişti** (yalnız alıntı) (`6d466f6`).
> 3. **G5 (`haldun.normal`) yeniden üretildi:** parmak uçları birbirine değen pozda her elde 4 parmak vardı. Yeni poz: sol el
>    cepte, sağ el yanda (jest yok; resim dinleme satırlarında da çıkıyor, K12). Tarz/yüz/el GEÇTİ, el onayı ortaktan, gömüldü
>    (`0de8e20`; ayrıntı `uretim/v6/DURUM.md`). Eskisi `red/G5_red2.png`.
> 4. **Ortağın bilgisayarına `onnxruntime` kuruldu** (senin onayınla). Not: `YENI_UI/el/sayim.json` yine bozuk kodlamayla kaldı,
>    silinince kapı geçti (bilinen Windows sorunu, `PYTHONUTF8=1`).
> Son durum: doğrulayıcı (iki oyun) PASS, iki derleme, testler, `arac_kapi.js V6 resim` GEÇTİ, `arac_sizinti_tur.js V6 40` temiz.
> Okunur metin: `sablon/vakalar/vaka6_okuma.md` (satır numaralı). Sırada ortağın Vaka 7'si (aşağıdaki ADIM 2).
>
> ## ▶️ OĞUZ BEY — DEVAM ET: ADIM 2, VAKA 7 (Barbaros, 16 Kasım 2026 gece)
>
> **Vaka 6 TAMAM.** Adım 1'in metni (Oğuz Bey) ve kod düzeltmesi (Barbaros onayı, etiket yöntemi) birleşti: doğrulayıcı (iki oyun)
> PASS, iki derleme (eski `index.html` birebir aynı), testler, **`arac_kapi.js V6 resim` GEÇTİ**, `arac_sizinti_tur.js V6 40` temiz
> (`826c9e6`). Sızıntı okumasını sahibi gerekli görmedi (satırlar defalarca denendi). İki onayın ayrıntısı hemen aşağıda.
>
> **Şimdi sıradaki: aşağıdaki "ADIM 2 — Vaka 7" listesi** (madde 1–4 ve 5–6). Vaka 7'de Cengo'nun 4 karar satırını ve 4 kanıt satırını
> **etiketli** yaz: `**CENGO [ifade]:** … {yuz: peri.x}` ve `## cengo_kanit` altında `**olgu [ifade]:** … {yuz: peri.x}` (örnek:
> `vaka6_diyalog.md`). İfadeyi V7 kapanışının Cengo/Peri setinde **resmi olan** ifadelerden seç; olmayan ifade kapıda durur
> (V6'da `cengo.buruk.yumusak` böyle durdu). Madde 5 (tacın parası) ve 6 (kasa şakası) hâlâ senin kararın.
> Başlamadan önce kendi bilgisayarında: `pip install onnxruntime` (Barbaros onayladı).
>
> ✅ **ADIM 1 METNİ YAZILDI (16 Kasım 2026, Oğuz Bey):** Cengo'nun 4 karar satırı replik oldu (kasa sözü yok), 3 kanıt satırı
> (`tarih_sofra`, `kalip_kagit`, `jale_siparis`) eklendi; "Parasını al" defteri "Müzeyyen'in zarfını aldım" oldu. Doğrulayıcı PASS,
> testler geçti, `arac_sizinti_tur.js V6 40` temiz. **Barbaros'a kod isteği:** `arac_kapi.js V6 resim` 11 bulgu veriyor (K2 3, K8 8;
> K5 1 = bu bilgisayarda `onnxruntime` yok). Sebep metin değil kod: `yeni_arayuz.js → kararVerFaz` karar CENGO satırını hâlâ
> `k: "not"` (anlatı) olarak basıyor; satır artık Cengo'nun repliği. Öneri: `k: "cengo", kime: "peri", yuz: "peri.normal"` (eski V1–V5
> anlatı satırlarını bozmamak için ya vaka başına ya da `**CENGO [ifade]:** … {…}` etiketiyle). `cengoKanitSatirlari` satırlarına da
> `yuz` eklenirse K8 kapanır. Bu iş bitince Vaka 6 tamam.
> ✅ **İKİ ONAY VERİLDİ VE UYGULANDI (16 Kasım 2026 gece, Barbaros):**
> 1. **Karar satırı Cengo'nun repliği — etiket yöntemi.** Diyalogda `**CENGO [ifade]:** metin {yuz: peri.x}` yazılırsa satır büroda
>    Cengo'nun repliği olur (`k: "cengo", kime: "peri"`; veride `decisions[].cengo_replik`). Etiketsiz `**CENGO:**` eski düzende anlatı
>    kalır (V1–V5, V7 yeniden geçirilene dek). Kanıt satırları da aynı: `**olgu [ifade]:** metin {yuz: peri.x}` (veride
>    `kim_yapti.cengo_kanit_replik`). Kod `arac_diyalog.js`, `yeni_arayuz.js → kararVerFaz, cengoKanitSatirlari`; biçim
>    `sablon/6_vaka_formu.md`. **V6'nın 8 satırına ifade ve Peri'nin yüzü Claude tarafından yazıldı — Oğuz Bey bakıp beğenmezse
>    değiştirsin:** kapanışta Cengo `buruk` setinde kapıdan geçen tek ifade `normal` (`yumusak` kesilmemiş, poz tablosunda yok), Peri `tul`'da `kas`/`normal`/`yumusak`.
>    Seçilen: yazani_soyle normal / peri.kas · kendisi_soylesin normal / peri.normal · parasini_al normal / peri.kas ·
>    cengoya_birak normal / peri.normal · dört kanıt satırı normal / peri.kas.
>    **Oğuz Bey'e not (V7, adım 2):** Cengo'nun karar ve kanıt satırlarını bu etiketle yaz, yüz ifadelerini kapanışın setinde
>    VAR olanlardan seç (`gorseller.json`).
> 2. **`onnxruntime` yüklensin: EVET.** Oğuz Bey kendi bilgisayarında `pip install onnxruntime` koşsun (bu oturumun kabında da kuruldu).
>
> ~~**❓ Oğuz Bey senden iki onay istiyor (16 Kasım 2026):**~~
> 1. **Yukarıdaki kod düzeltmesine onay** verir misin? (Karar CENGO satırı Cengo'nun repliği olarak gösterilsin, kanıt satırlarına `yuz`.)
> 2. **Oğuz Bey'in bilgisayarına `onnxruntime` yükleyelim mi?** El denetimi aracı (`arac_el.py`) için gerekli; yüklü olmadığı için
>    kapıda K5 bulgusu çıkıyor (`ModuleNotFoundError: No module named 'onnxruntime'`). Yükleme: `pip install onnxruntime`.
>
> ✅ ~~**ADIM 1 — Vaka 6'da kalan 7 replik**~~ (BİTTİ, 16 Kasım 2026; ayrıntı aşağıda, "Barbaros'tan Oğuz Bey'e (16 Kasım 2026) — VAKA 6" bölümü, madde 4–5).
> Hepsi `sablon/vakalar/vaka6_diyalog.md`'de:
> - **Cengo'nun 4 karar satırı** (her `## karar …` altındaki `**CENGO:**`): anlatı biçiminden ("Cengo … dedi") çıkıp **büroda, Cengo'nun
>   kendi ağzından replik** olur. **Kasa sözü geçmez** ("Parasını al": *"Kasaya koy, ben görmeyeyim"* değişmeli); kesinti de yok.
> - **Cengo'nun 3 kanıt satırı** (`## cengo_kanit`): `tarih_sofra` (Sofradaki tarih), `kalip_kagit` (Kalıp kâğıdı), `jale_siparis`
>   (Siparişin günü). Satır **yalnız kendi kanıtını** anar, öbür kanıtı anmaz (kural 22c). Örnek: `prova_torba` satırı.
> - Yazınca: `cd kaynak && node arac_diyalog.js ../sablon/vakalar/vaka6_diyalog.md V6`, sonra `node arac_kapi.js V6 resim` (bugün
>   8 bulgu veriyor, hepsi bu Cengo satırlarından: K2/K8 — yüz ve hitap yazılınca kapanır) ve `node arac_sizinti_tur.js V6 40`.
>
> ✅ **(16 Kasım 2026 gece: madde 1–6 YAPILDI — en üstteki "Vaka 7 yeni düzene geçti" notu.)**
> **ADIM 2 — Vaka 7'yi Vaka 6'nın yeni düzenine getir** (`sablon/vakalar/vaka7_diyalog.md`; Claude'un 16 Kasım karşılaştırması). Vaka 6
> örnek alınır: `## sahne karar_soru`, `**SEÇENEK:**`, `## cengo_kanit`. Kurallar: 2. parça 22a–d, 24–27.
>
> *Eksikler (yeni karar düzeni istiyor):*
> 1. **Kararı soran kişi + repliği** (`## sahne karar_soru`, ⚙ satırında `secim_kare`). İtiraf çerçeve odasında; ekranda Nesrin, Peri,
>    Cengo. Formdaki soru: "Süheyla'ya ne söylenecek, tablo ve taç ne olacak?" Öneri: Nesrin sorar (soran ekranda olmalı, SR-A).
>    Seçim anı için bir kare gerekir (resim listesine ekle).
> 2. **Peri'nin 4 seçenek cümlesi** (her kararın `**SEÇENEK:**` satırı; kısa, ne yapılacağını söyler, sonucu söylemez). Şu an
>    seçim kutusunda yalnız karar adları çıkıyor (İhbar et / Sus / Sus payı / Tacı Cengo'ya bırak).
> 3. **Cengo'nun 4 karar satırı, kendi ağzından, büroda.** Şu an anlatı biçiminde ve müzayede evine göre: "alkışlayan salona baktı",
>    "**Büroda** veririm" — Cengo artık zaten büroda konuşuyor (kapanışın mekânı A59). `arac_kapi.js V7 hikaye` bugün bunlardan
>    11 bulgu veriyor (K2/K8), satırlar replik olunca kapanır.
> 4. **Cengo'nun 4 kanıt satırı** (`## cengo_kanit`, hiç yok): `kopya_eli` (Kopyayı yapacak eller), `onarim_nesrin` (Gizli onarım),
>    `rapor_evde` (Raporun yazıldığı gün), `eski_tuval` (Feriköy'deki tuval). Her satır yalnız kendi kanıtını anar (kural 22c).
>
> *Kasa kalktığı için sorunlu:*
> 5. **Tacın parası — senin cevabın gerekiyor (en önemlisi).** "Sus" yolunda Peri tacı açık artırmada kendisi alıyor, "kasa yetmezse
>    diye" Cengo telefonla bekliyor. Kasa yok ve Peri hacizde her şeyini kaybetmiş (konuşma sahnesi) — ~200.000 ₺'lik taç hangi
>    parayla? "Cengo'ya bırak"ta da "senin on binin" nereden? Claude'un önerisi: Peri'nin parası Süheyla'nın ödediği elli bin ücret,
>    eksiği Cengo kapatır. Karar senin; para kendi sahnesinde görünür ve orada biter (kural 24), rakam fiyat tablosunda olmalı (27c).
>
> 6. **Konuşma sahnesindeki kasa şakası — senin kararın** (Barbaros sana bıraktı, 16 Kas): *"Kasada ne var?" / "Senin sandığından
>    az, benim sandığımdan çok."* Kasa burada büronun para kutusu (hikâye eşyası, ekran göstergesi değil). Kalsın ya da değişsin;
>    5. maddedeki cevabınla (tacın parası) uyumlu olsun.
> 7. ✅ **Onarım yapıldı (16 Kas, Claude):** diyalog başındaki kasa notu ("Kasa yok… kural 24"); iki ÖNİZLEME'den kasa sözü çıktı
>    ("tacı açık artırmada sen alırsın", "Cengo tacı … kendi parasıyla alır"); kural kitabı 24'ün örneği "Haldun ücreti öder".
>
> *Uyanlar (dokunma):* taç her yolda V7'de alınıyor (27); kirli seçeneğin cazibesi hikâyede (prim, taç — 26); sigara yok (19a);
> her satırda `ekran` var; `## ucret` yok, ücret kademeleri eşit; kısa kanıt adları ve anı özeti tamam.
>
> Yazınca: `cd kaynak && node arac_diyalog.js ../sablon/vakalar/vaka7_diyalog.md V7`, `node arac_kapi.js V7 hikaye`,
> `node arac_sizinti_tur.js V7 40`. **DEVIR'i güncelleyince bu bölümdeki biten maddeleri işaretle.**

> ✅ **Ücret kesintisi kalktı (16 Kasım 2026, sahibinin kararı):** kasa yok, kesintinin anlamı kalmadı — **müşteri girişte söylediği
> ücreti öder.** V6: "kendisi söylesin" SONUÇ → *Haldun ücreti ödedi: "Bir hafta bekledim, şimdi bir yıl bekleyeceğim."*; "Cengo'ya
> bırak" SONUÇ'tan "Haldun ad duymadığı için beş bin kesti." silindi; iki ÖNİZLEME'den "₺ keser" çıktı. V6 ve V7'de `## ucret` bölümü
> silindi, `kim_yapti.ucret` kademeleri eşit (dogru = zayif = yanlis), `kesinti` yok. `arac_diyalog.js`: `## ucret` isteğe bağlı.
> Kural: 2. parça 25, 1. parça "Bedel sahnededir". Sus payı / prim (kesinti değil) kaldı. **V1–V5'teki kesinti metinleri bilerek
> bırakıldı** (yeniden geçirilecekler; o zaman `## ucret` silinir, kademeler eşitlenir). Sızıntı taraması V6 40 temiz.
> ✅ **Kare ekrandayken yer etiketi gizli (aynı gün):** sofra karesinin üstünde "Büro · akşam" yazıyordu (`vnKareGoster`). *(Kural: YAPI-32)*

> ✅ **Aynı kare üst üste satırlarda kalır (16 Kasım 2026, sahibinin kararı):** V6 D18'de (Eylül'ün zarfları) kare her satırda
> silinip yeniden beliriyor, arada büro bir an görünüyordu. Artık aynı kare sürüyorsa resim yerinde kalır, yalnız yazı değişir
> (`yeni_arayuz.js → vnKareGoster`, kare kodu `data-kod`'da). Bütün vakalara uyar; farklı kareye ya da karesiz satıra geçiş eskisi gibi. *(Kural: ARAYUZ-15)*

> ✅ **Karşılıklı konuşmada yerler sabit (16 Kasım 2026, sahibinin kararı; `86db39d`):** V6 girişinde Gizem ↔ Eylül her satırda
> yer değiştiriyordu (`ekran` etiketinin sırası konuşanı sola alıyordu). Artık aynı iki kişi bir önceki satırda da ekrandaysa
> yerleri korunur, yalnız konuşan aydınlanır; yer ancak ekrandaki çift değişince değişir. Peri hep solda. Kod `yeni_arayuz.js`
> (`vnSatirGoster`, `ekran` dalı), kural `arsiv/sablon/5_gorsel_sistemi.md` SR-G. Yalnız `ekran` etiketli vakalara (V6, V7) uyar.
> V6 tarandı: bu türden başka yer kalmadı. Kalan taraf değiştirmeler (Cengo konukla solda, Peri konuşunca sağda; tek görünen
> konuk karşısına biri gelince sola) **sahibince sorunsuz bulundu, dokunulmayacak.** V1–V5'te iki örnek var (V4: Rana ↔ Feraye,
> Feraye ↔ Sadık; eski `kime` düzeni) — **bilerek düzeltilmedi**, o vakalar zaten yeni kurallara göre yeniden geçirilecek. *(Kural: ARAYUZ-17)*

> ✅ **Gözden geçirme bitti (16 Kasım 2026, Barbaros + Oğuz Bey):** aşağıdaki 6 replik **onaylandı**; Vaka 6'nın geri kalanı
> **uygun**, eklenecek/çıkarılacak bir şey yok. **Kalan tek iş: 7 yeni replik (4 ve 5), Oğuz Bey yazacak.**

> **Barbaros'tan Oğuz Bey'e (16 Kasım 2026) — VAKA 6: YENİ KARAR DÜZENİ İÇİN REPLİKLER.** Önce ikiniz Vaka 6'yı gözden geçirin
> (eklenecek / çıkarılacak / rahatsız eden), sonra devam. Hepsi `sablon/vakalar/vaka6_diyalog.md`'de.
>
> **Gözden geçirilecek (Claude yazdı, taslaktaki örnek; beğenmezseniz değiştirin) — 6 replik:**
> 1. **Müzeyyen, kararı soran cümle** (`## sahne karar_soru`): "Şimdi ne olacak, kızım? Haldun'a, Gamze'ye söyleyecek misin?"
> 2. **Peri, 4 seçenek cümlesi** (her `## karar …` altında `**SEÇENEK:**`).
> 3. **Cengo, 1 kanıt satırı** (`## cengo_kanit` → `prova_torba`): "Torbayı o gün iki kişi tuttu, Peri. Onu söyleseydin kadın
>    'kanıtınız ne?' diyemezdi."
>
> **Yeni yazılacak — 7 replik:**
> 4. **Cengo, 4 karar satırı** (her kararın `**CENGO:**` satırı). Şu an Oğuz Bey'in eski satırları, anlatı biçiminde
>    ("Cengo düğün fotoğrafına baktı… dedi"); büroda Cengo'nun **kendi ağzından replik** olarak yeniden yazılacak.
>    **Kasa sözü geçmesin** (16 Kas, Barbaros): "Parasını al" satırındaki *"Kasaya koy, ben görmeyeyim"* kasa kalktığı için değişmeli;
>    kesinti de yok (müşteri söylediği ücreti öder).
> 5. **Cengo, 3 kanıt satırı** (`## cengo_kanit` altında, yok): `tarih_sofra` (Sofradaki tarih), `kalip_kagit` (Kalıp kâğıdı),
>    `jale_siparis` (Siparişin günü). Satır **yalnız o kanıtı** anar, öbür kanıtı anmaz (kural 22c).
>
> Yazınca: `cd kaynak && node arac_diyalog.js ../sablon/vakalar/vaka6_diyalog.md V6` (Barbaros denetimleri koşar).

> **Barbaros'un kararı (16 Kasım 2026) — KARAR ANI YENİDEN TASARLANIYOR, KASA KALKIYOR. Henüz UYGULANMADI.**
> Sebep (sahibi): kasanın bir anlamı yok (yalnız birikiyor, hiçbir şeye bağlanmıyor); karar ekranı oyuncu için boş ve karmaşık
> (dört kart × önizleme + "Kasaya …" + Cengo tavrı = tablo karşılaştırması; sonuç seçmeden okunuyor).
> Taslak (Vaka 6'nın gerçek ekranları ve resimleriyle, zayıf kanıt yolu): `sablon/taslak_karar/vaka6_akis.jpg` (önerilen akış baştan
> sona, onaylandı) ve `vaka6_simdi_oneri.jpg` (bugünkü ile yan yana).
>
> **Kararlar (hepsi sahibinin, 16 Kas):**
> 1. **Karar sahnenin içinde.** İtiraftan sonra konuşma ekranı kesilmez; kararı **sahnedeki biri sorar** (V6: Müzeyyen bankta).
>    Seçenekler Peri'nin ağzından kısa cümleler, açılıştaki "Peri ne desin?" seçim kutusuyla. **Rakam, Cengo tavrı, önizleme yok.**
> 2. **Sonuç sahnede.** Bugünkü SONUÇ paragrafı karar karesinin (V6: K106) üstünde anlatı satırlarına bölünür; Cengo satırı büroda
>    kendi ağzından.
> 3. **Cengo yalnız söylenmeyen doğru kanıtı söyler** (büroda, kapanıştan önce): yalnız oyuncunun ELİNDE olup suçlamada kullanmadığı
>    doğru kanıt (bugünkü "Elindeydi"). **Açılmamış ipucu asla anılmaz** (20 Ekim kuralı korunur; reklamlı "kaçan ipucu" da korunur).
>    Doğru kişi + sağlam kanıtta konuşmaz. Bugünkü ücret kesintisinin yerine bu. Örnek (V6, zayıf): "Torbayı o gün iki kişi tuttu,
>    Peri. Onu söyleseydin kadın 'kanıtınız ne?' diyemezdi." (Satır yalnız kendi kanıtını anar; ilk örnekteki
>    "Sofradaki tarihle" sızıntı taramasında yakalandı.)
> 4. **Kart kalır:** "Dosya kapandı" kartı = ✓/✗ kanıt listesi + Elindeydi + Peri'nin anı cümlesi + Devam / Arkadaşına öner.
>    Seçim mantığı bugünkü `cozumYolu()` (testli).
> 5. **Kasa tamamen kalkar:** ücret, karar parası, kasa göstergesi, hesap kutusu, Anı'daki "Kasaya" satırı. **Para yalnız hikâyede:**
>    her kararın parası kendi sahnesinde görünür ve orada biter (ör. Haldun'un kesintisi bir replik). Kirli seçeneğin cazibesi
>    Peri'nin bir derdine çare olmasından gelir (Peri'nin parasızlığı hikâyede ara ara hatırlatılır).
> 6. **Taç her yolda V7'de alınır, kasadan düşmez** (kasa yok). V7 metni zaten kasadan bağımsız; kural 24/27 için yazılan motor planı
>    (kasadan düşme, "taç alındı" işareti) **iptal**.
> 7. **Kalkan ekranlar:** "Dosya çözüldü" sayfası, karar menüsü, sonuç sayfası.
>
> **Uygulama sırası (her adım ayrıca sahibinin "yap"ıyla):**
> - ✅ **Kurallar YAZILDI (16 Kas):** 2. parça 11, 21d, 22a–d (yeni), F bölümü 24–27 (yeniden), 28, 19a (sigara); 1. parça Kim yaptı?/Karar/
>   Defter/Vakalar arası; 3. parça taç; 4. parçaya "değişecek" notu; 5. parça A (sigara), SR-K, E.13; 6. parça form (karar tablosu,
>   Cengo kanıt satırları); 7. parça denetim. **Kod henüz eski düzende** (kasa, karar ekranı) — kod adımı ayrı "yap" bekliyor.
> - ~~**Kurallar (Barbaros):**~~ kural 22a, F bölümü (24–27c), 26 yeniden yazılır ("para yalnız hikâyede"; "kirli seçenek Peri'nin bir
>   derdine çare olur"); 1. parça "Karar" ve 5. parça satır–resim kurallarına karar sahnesi eklenir; `sablon/vakalar` form şablonu.
> - **Oğuz Bey (metin):** her vaka için kararı soran kişi + repliği, Peri'nin seçenek cümleleri, SONUÇ'un sahne satırları, Cengo'nun
>   "Elindeydi" satırı (her doğru kanıt için bir), rakam geçen karar metinlerinin sahneye çevrilmesi.
> - ✅ **Kod YAZILDI (16 Kas):** `motor_yeni.js` kararVer kasayı değiştirmez (ücret/karar parası veride hikâye rakamı olarak durur);
>   `yeni_arayuz.js` yüzleşme → kovalamaca → **karar sahnesi** (`kararSahnesi`: veride `sahneler.karar_soru` varsa soran satırlar,
>   sonda "Peri ne yapsın?" seçimi; seçenek = kararın `SEÇENEK` satırı, yoksa etiket) → **sonuç sahnesi** (veride `sahneler.sonuc_<karar>`
>   varsa o, yoksa SONUÇ ~110 harflik anlatı satırlarına bölünür, karar karesinin üstünde) → **Cengo büroda** (karar satırı + kural 22c:
>   `## cengo_kanit` → `kim_yapti.cengo_kanit[olgu]`, yalnız eldeki söylenmeyen doğru kanıt) → **Dosya kapandı kartı** (✓/✗, Elindeydi,
>   anı cümlesi, Devam, Arkadaşına öner) → kapanış → kaçan ipuçları. Kasa göstergesi, hesap kutusu, Anı'daki "Kasaya" kalktı.
>   `arac_diyalog.js`: `## sahne karar_soru` (⚙ `secim_kare`), karar `**SEÇENEK:**` (ÖNİZLEME artık isteğe bağlı), `## cengo_kanit`.
>   Araçlar: `arac_yeni_tur.js` (karar seçimini konuşmada yapar, kartı arar, rakam/tavır izi arar), `arac_sizinti_tur.js` (kart,
>   karar sahnesi, sonuç ve Cengo sahnelerinin bütün satırları). **V6'ya taslaktaki örnek metin girdi** (Müzeyyen'in sorusu, 4 SEÇENEK,
>   `prova_torba` için Cengo satırı) — son hâli Oğuz Bey'de; öbür doğru kanıtların (tarih_sofra, kalip_kagit, jale tarihi) Cengo satırı
>   yok, o yollarda Cengo susar. Öbür vakalar (V1–V5, V7) metin gelene dek yedekle çalışır: soran yok, seçenek = etiket, Cengo susar.
>   Denetim: doğrulayıcı (iki oyun) PASS, iki derleme, testler (test_yeni_kimyapti: "karar kasayı değiştirmiyor"), V1→V6 tarayıcı turu
>   (zayıf yol, `--hepsi`) temiz, `arac_sizinti_tur.js V6 40` temiz (1366 ekran).
> - ~~**Kod:** `motor_yeni.js` (ücret/kasa kalkar), `yeni_arayuz.js` (karar → konuşma seçimi, sonuç sahnesi, kapanış kartı, kasa
>   göstergesi/hesap kutusu/Anı kasası kalkar), doğrulayıcı (ikilem denetimi para yerine), testler. Eski oyun (`motor.js`, `index.html`)
>   etkilenmez.
> - **Sıra:** önce **Vaka 6** (resimleri tam) → tutarsa V7, V8 bu düzenle → V1–V5 yeniden geçirilir. *(Kural: YAPI-23, YAPI-24, YAPI-25, YAPI-26, YAPI-28, YAPI-30, YAPI-31, YAPI-35)*

> **Barbaros onayladı (16 Kas): kural 19a yazıldı** — SINIR-13.

> **Ortaktan not (15 Kasım 2026, Barbaros'a) — Vaka 7 SON HÂLİ KAYDEDİLDİ, ONAYINI BEKLİYOR (DONMADI):**
> Adım 7 bitti (c3c47bf): taç her yolda Peri'ye geçiyor (ihbar: Süheyla katalog fiyatına satar, "eksiği benden"; sus: kasa
> yetmezse diye Cengo telefonla bekler; sus payı: Süheyla alır; Cengo'ya bırak: Cengo kendi parasıyla alır, büroda verir).
> Kapanışa taç eklendi (Peri tacı masaya koyar, takmaz; yeni kare K153; kodsuz, her yolda aynı). Fiyat ~200.000 ₺, metne girmez.
> Doğrulayıcı PASS, testler geçti, kapı V7 hikaye GEÇTİ. **Ortak senin onayını istiyor. Vaka henüz DONDURULMUYOR** (ortağın
> kararı); onayın donma demek değil. Resimsiz oyna (`yeni/index.html`, Vaka 7), notların varsa tek liste.

> **Ortaktan cevap (15 Kasım 2026, Barbaros'a) — Vaka 7 taç soruları KAPANDI:**
> 1. **Eksik kasa karara göre kapanır** (oyuncu ayrıca seçmez): örn. Sus'ta Cengo borç bulur, Sus payında sahibenin parası kapatır.
> 2. **Cengo'nun borcu Vaka 8'de anılmaz**; Vaka 7'de kapanır.
> 3. **İhbar yolunda:** Süheyla tacı minnetle, satış dışında katalog fiyatına Peri'ye satar.
> 4. **"Tacı Cengo'ya bırak":** Cengo tacı kendi parasıyla alır, kapanışta Peri'ye verir (taç alınmış sayılır).
> 5. **Fiyat ~200.000 ₺** (kasanın ortası; yaklaşık yarısına yetmez, "kasa yetmiyor" komedisi çalışır).
> Vaka 7'nin metni (form, karar metinleri, kapanış) buna göre adım 7'de düzeltilecek. Kural 24/27 ve motor işi (kasadan düşme,
> kasaya göre sonuç, "taç alındı" işareti) sende. Onay 2 verildi (düzeltmesiz); hikâye bu düzeltmeden sonra donar. *(Kural: YAPI-35)*

> **Barbaros'tan Oğuz Bey'e (15 Kasım 2026) — Vaka 7, taç ve kasa: CEVAP + SANA ÜÇ SORU**
>
> **Barbaros'un kararı:** **Taç her yolda Vaka 7'de alınır.** Taç işi Vaka 8'e ve sonrasına TAŞINMAZ; V8 ve sonrası tacın
> alınmış olduğu hâlden başlar. Değişen yalnız tacın **nasıl** alındığı ve **bedeli**: kasa yetmiyorsa eksiği Cengo
> bir yerden (borç, kredi, "adamları") bulur ya da ufak bir dalavereyle kapanır. Böylece senin (3) sorun kapandı
> ("V8'de mi, hiç mi" → ikisi de değil, V7'de).
>
> **Önerilen düzen (karar × kasa; senin yazacağın yola göre değişebilir):**
> - Kasa tacın fiyatı kadar **düşer**, eksiye düşmez; yetmeyen kısım yukarıdaki yollardan kapanır.
> - Bedel tacın kaybı değil, **nasıl alındığı**: kendi parası / sahibenin sus payı / Cengo'nun borcu / dalavere — sonuç
>   metninde ve bağda görünür (eylem → sonuç → bedel). Sezon taslağındaki "kasa sahnede dramatik biçimde yetmiyor" komedisi burada.
> - Tacın fiyatı kasanın orta yerine konursa (72.000–345.000 ₺) oyuncuların yaklaşık yarısı Cengo'ya muhtaç kalır; fiyat 27b'ye uyar.
> - Senin 4. kararın ("Tacı Cengo'ya bırak") bu düzene oturur; yalnız ihbar yolunda satış durduğu için tacın nasıl satıldığı çözülmeli (3. soru).
>
> **Barbaros bu üç kararı sana bıraktı (Vaka 7'yi sen yazıyorsun, hikâyene hangisi uyarsa):**
> 1. **Kasa yetmiyorsa eksik nasıl kapanır?** Oyuncu mu seçer (Cengo'dan borç mu, dalavere mi), yoksa karara göre kendiliğinden mi?
> 2. **Cengo'nun borcu Vaka 8'de anılsın mı?** (Taç işinin taşınması değil, yalnız bir söz.) Yoksa V7'de kapanıp gitsin mi?
> 3. **İhbar yolunda taç nasıl alınır?** Satış duruyor; öneri: sahibe tacı minnetle, satış dışında Peri'ye satar. Başka yol da olur.
>
> **Kararlarından sonra yapılacak kural/kod işi** (Barbaros onayıyla; kim yapacaksa önce DEVIR'e yazsın):
> kural 24'e "tek harcama taçtır" istisnası, kural 27 → "Vaka 7'de taç her yolda alınır"; sezon taslağında Ton §9.2'ye
> dayanan "dürüst yol yalnızca erteler" cümlesi bu karara göre yeniden yazılır; motor: kasaya göre sonuç seçimi, kasadan
> düşme, "taç alındı" işareti (defter ve sonraki vakalar ona göre).
>
> **Formuna göre (`vaka7_form.md` §12, 33d2f26 sonrası) bu kararla çelişen yerler — senin elinde:**
> - **"İhbar et":** formda "taç bu akşam satılmaz / taç yok", kapanışta kâğıt taç. Karara göre ihbarda da taç V7'de alınmalı (3. soru).
> - **"Tacı Cengo'ya bırak":** taç Cengo'da kalıyor ("Alacağıma sayarım"). Bu "taç alındı" sayılır mı, yoksa sonunda Peri'ye mi geçer? — senin kararın.
> - **Fiyat:** önerdiğin ~80.000 ₺ ile kasa (V7'ye 72.000+ gelir) hemen herkese yetiyor; "kasa yetmezse Cengo/dalavere" yolu
>   neredeyse hiç açılmaz. Komedinin çalışması isteniyorsa fiyat daha yüksek (kasanın ortası) olmalı; istemezsen böyle de olur. *(Kural: YAPI-35)*

> **Ortaktan not (15 Kasım 2026, Barbaros'a) — Vaka 7, taç ve kasa — CEVAPLANDI (yukarıda) (kod/kural işi, senin kararın):**
> (1) Motor kasaya bağlı sonuç bilmiyor (kapanış yalnız bağa göre); kanon "taç kasaya bağlı" diyor.
> (2) Kural 24 (para yalnız birikir, gider yok) ile kural 27 (para tacı geri almak için) çatışıyor: taç alınınca kasa düşer mi?
> Kasa V7'ye yaklaşık 72.000–345.000 ₺ arası gelir (başlangıç 4.250 hariç).
> (3) İhbar eden ya da parası yetmeyen oyuncu tacı sonra nasıl alır (V8'de mi, hiç mi)?
> (4) Yeni 4. karar "Tacı Cengo'ya bırak": Peri ihbar eder, Cengo "adamlarından" borç toplayıp taca kendisi teklif verir;
> taç kasa dışı parayla alınır. Kural 24'e uyar mı? Form `sablon/vakalar/vaka7_form.md` §12 ve §18'de açık soru olarak duruyor.

> **Ortaktan not (14 Kasım 2026 gece, Barbaros'a):** (1) Sahnede tek kişi varken artık ortada duruyor; ikinci kişi gelince
> kaymadan, anında yanlara geçiyor (`f8dfc4e`, `yeni_arayuz.js/.css`, `.vn-figurler.tek`). (2) Açılıştaki dergi resmine (G87)
> dokunmadık; senin üretmeni bekliyoruz. Bizde yarım iş yok; her şey `main`'de.
> (3) **G65 değişti:** senin onayladığın G65'te yakadaki elin avuç içi görünmüyordu (ortak istedi: sol el, avuç içi bize
> dönük). İstemde `## Düzeltme 2`, yeni G65 onaylı ve gömülü (`ara_k96.webp`, el onayı yazıldı). Seninki `red/G65_red2.png`.
> Kalan 10 resmi (G46, G87–G95) gömme sende; G65'i yeniden gömme.
>
> **Barbaros'tan Oğuz Bey'e (15 Kasım 2026): senin yaptığın G65'i kullanıyoruz.** Önce "geçersiz" denmişti; aynı gece
> Barbaros senin G65'ini (Düzeltme 2) kabul etti — gömülü
> olan o (`ara_k96.webp`, `onayli/G65.png`, el onayı `fa557717b270`). Vaka 6'nın resimleri Barbaros'ta; ortak Vaka 7'ye bakıyor.
> V6'ya resim gömmeden önce Barbaros'a sor. *(Kural: ARAYUZ-16, ARAYUZ-38)*

## 00000000000000000000000000000000000. ⬅️ 15 Kasım 2026, 11:40 — VAKA 6 DONDU

G73, G74, G90 (Onay 3 notları, `## Düzeltme 2`) yeniden üretildi, sahibi onayladı, gömüldü (K103, K104, K118); `arac_kapi.js V6 resim`
GEÇTİ. Aşağıdaki iki denetim koşuldu: sızıntı 40 yol/1294 ekran temiz, `sizinti_okuma.txt` elle okundu, temiz; tablet geçti; 19 boyda
yalnız bilinen 1280×650 seçim bayrağı. Süre tablosu `sablon/vakalar/vaka6_baslangic.md` §3 (adım 9–14). **Vaka 6 dondu.**
Tur komutunun doğrusu: `node arac_yeni_tur.js 0 sofra dogru --tablet|--cihaz` (ilk argüman karar numarası; aşağıdaki komutta eksik).
**Sıradaki:** sahibinin kararı (Vaka 7 Oğuz Bey'de; Vaka 8 ya da Vaka 1–4'ün yeni kurallara göre geçirilmesi).

## 0000000000000000000000000000000000. 15 Kasım 2026 — VAKA 6 KAPIDAN GEÇTİ; SAHİBİ ONAY 3'Ü OYNUYOR (kapandı, üstte)

**Durum.** Vaka 6'nın bütün resimleri gömülü ve diyaloğa bağlı; `cd kaynak && node arac_kapi.js V6 resim` → **GEÇTİ**. Son bulgu
K11'di (Üsküdar apartman, Peri'nin dirseği Recep'in kolunda): yerleşimle çözüldü — Recep iki kişilik sahnede %7 sağa kayar
(`gorseller.json → sola`, eksi değer = sağa; tek kişiyken `.tek` sıfırlar). G65: Oğuz Bey'in Düzeltme 2 resmi gömülü. Her şey `main`'de.
Üretim sürecinde (`sablon/7_uretim_sureci.md`) adım 11 bitti; **adım 12 (Onay 3, görselli test) sahibinde** — Barbaros oynuyor.
**Güncelleme (15 Kasım öğle): Onay 3 bitti** — 3 not; 2 metin onarımı yapıldı, G73/G74/G90 `## Düzeltme 2` ile Barbaros'ta yeniden
üretimde (`uretim/v6/DURUM.md` en üst). **Sahibinin sırası: aşağıdaki iki denetim bu üç resim GÖMÜLDÜKTEN SONRA koşulur.**

**"Yeni pencerede devam edelim" denince — sahibine sormadan bu iki denetimi koş (Barbaros'un isteği, 15 Kasım 2026):**
1. **Sızıntı taraması** — SUREC-27, SUREC-1 (`cd kaynak && node arac_sizinti_tur.js V6 40`).
2. **Ekran boyu denetimi** (yeni resimler girdi): `node arac_yeni_tur.js sofra dogru --tablet` (tablet dikey, eşik tutmazsa hata
   basar) ve `node arac_yeni_tur.js sofra dogru --cihaz` (~3 dk, 19 boy; çıktı `YENI_UI/cihaz/`, bayraklar `bayraklar.txt`). Bayraklar
   ADAY'dır: karşılaştırma sayfasına göz at; bilinen tek bayrak 1280×650 seçim ekranı. Gerekirse öteki yollar (`siparis|kagit|cozmez6`).
   Uzun komutları arka planda koş.
Sonuçları `uretim/v6/DURUM.md` en üste yaz, commit + push (`main`).

**Sonra:** sahibinin Onay 3 notları → resim düzeltmeleri (adım 13) → sızıntı taraması bir kez daha → **Vaka 6 donar** (adım 14).

**Açık, sahibine sorulacak (kendiliğinden yapma):**
- **Kapı commit bağlantısı:** `.claude/kapi_hook.js` yazılı, "Vaka 6 kapıdan geçince açılacak" denmişti; `.claude/settings.json` hâlâ yok.
  Açmak commit davranışını değiştirir → Barbaros'a sor. Ondan sonra GitHub yayın koruması (sahibi: "sonra ekle").
- Yerelde gereksiz bir stash var (Barbaros'un bilgisayarı: `stash@{0}` "origin hali…", içeriği ortağın commit'inde) — silinebilir.
- `kaynak/arac_el.py` `YENI_UI/el/sayim.json`'u `encoding='utf-8'` olmadan yazıyor; Windows'ta Türkçe harfte bozuluyor
  (`PYTHONUTF8=1` ile koşulursa sorun yok). Onarım küçük; kod değişikliği olduğu için sor.

## 000000000000000000000000000000000. ⬅️ 14 Kasım 2026 gece — KAPI + VAKA 6'NIN SON 11 RESMİ

- **Kapı** (`kaynak/arac_kapi.js`, sahibinin kararı): vaka kaydedilmeden önce 13 kural + eski denetimler kendiliğinden koşar. Vaka 6 ve
  sonrası. Kurallar dosyanın başında; vaka kaydı `sablon/vakalar/vaka6_kapi.md`. Commit bağlantısı (`.claude/kapi_hook.js`) yazıldı ama
  **Vaka 6 kapıdan geçince açılacak** (`.claude/settings.json` henüz yok). Ondan sonra: GitHub yayın koruması (sahibi: "sonra ekle"). *(Kural: KOD-35)*
- **Vaka 6 kalan:** 11 resim (G87–G95, G65 ve G46 yeniden) — **Barbaros kendi bilgisayarında üretiyor** (Oğuz Bey'e mesaj kaldırıldı).
  Ayrıntı ve bağlama etiketleri `uretim/v6/DURUM.md` en üst. Üretim artık iki bilgisayarda da olabilir (`uretim/CLAUDE.md` başı).
- **Figür kesimi yapay zekâyla (tek yöntem)** — GOMME-1.

## 00000000000000000000000000000000. ⬅️ 14 Kasım 2026 — ROL DEĞİŞTİ: BÜTÜN ÜRETİM OĞUZ BEY'DE

**Barbaros'un kararı (14 Kasım 2026):**
- **Rol ayrımı: kim neye karar verir** — SUREC-4.
- **Rol ayrımı: kim neye karar verir** — SUREC-4.
- **Rol ayrımı: kim neye karar verir** — SUREC-4.
- **Rol ayrımı: kim neye karar verir** — SUREC-4.
- G2, G86 ve G6 temelleri 13 Kasım akşamı Barbaros'ça ONAYLANDI (`uretim/v6/DURUM.md`); aşağıdaki "onayını bekliyor" eskidi.
- Kurulum 14 Kasım'da yapıldı, G47 denemesi onaylı (`uretim/KURULUM_ORTAK.md` → Kayıt).
- **Sıradaki iş:** Vaka 6 resimlerinin kalanı (46 resim, döngü) — güncel durum ve komut `uretim/v6/DURUM.md` en üst blok.
  Metin tarafında: Vaka 8'in metni (13 Kasım akşam izni, aşağıda).

## 0000000000000000000000000000000. 13 Kasım 2026 akşam — TARZ DENETİMİ ARACI + (Barbaros isteyince) ORTAK BİLGİSAYARA KURULUM

**Oğuz Bey (Barbaros, 13 Kasım akşam): Vaka 8'in metin üretimine devam edebilir.**

**⚠ Eskidi (14 Kasım): kurulum yapıldı, hesap Barbaros'unki, onaylar Oğuz Bey'de — bkz. en üst bölüm.**

**Yarın (14 Kasım):** resim üretimi Oğuz Bey'in bilgisayarında ve hesabıyla sürer; Barbaros "kurulumla başla" deyince önce kurulum, sonra üretim. Durum: `uretim/v6/DURUM.md` en üst.

**Kurulum notu (yalnız Barbaros isteyince):** Barbaros Oğuz Bey'in bilgisayarının başına geçip "resim üretim programlarını
kurdurt" dediğinde `uretim/KURULUM_ORTAK.md`'yi ona adım adım uygulat. Kurulumu yalnız Barbaros yapar; Oğuz Bey'in oturumlarında
bu konuyu açma (Barbaros, 13 Kasım). *(Kural: SUREC-6)*

**Vaka 6 resimleri:** tarz kayması bulundu (Cengo kartı → bütün Cengo seti; teşhis `uretim/v6/DURUM.md`). Kural `arsiv/uretim/ISTEM_KALIPLARI.md`
§11. Yeni temeller G2, G86, G6 Barbaros'un onayını bekliyor (⚠ eskidi: 13 Kas akşamı onaylandı). Her resmi yazılımla tarz denetiminden geçirecek araç
(`kaynak/arac_tarz.py`, PyTorch) yazılıyor; araç sınavı geçmeden döngü yeniden başlamaz.

## 000000000000000000000000000000. ⬅️ 13 Kasım 2026 öğleden sonra — VAKA 6 RESİMLERİ: PARTİ 1 HAZIR, "BAŞLA" BEKLİYOR

**Barbaros'un kararı (13 Kasım):** Vaka 6'nın resimlerine geçildi (dünkü "V6–8 resimsiz" planının istisnası) ve aynı iş
Codex'in gece üretim kanalının denemesi. Hedef düzen: gündüz bütün vakaların temelleri üretilir, Barbaros onaylar; gece
kalan resimler Codex'le üretilir ve denetlenir; sabah Codex'in üretemediği (filtre) resimler vaka vaka Barbaros'a, o web'de
üretir; akşam döngü kalandan sürer.

**Yeni pencerede Barbaros "başla" deyince:** `uretim/v6/DURUM.md` → "Yeni pencerede başla denince" adımlarını harfiyen uygula.
Özet: `git pull` → kök `CLAUDE.md`, bu bölüm, `uretim/CLAUDE.md`, `uretim/v6/DURUM.md`, `LISTE.md` → `./istem_kontrol.sh
v6/prompts/*.md` (çıkış 0) → saat satırı (`vaka6_baslangic.md` §3) → `KOL=2 ./dongu.sh 6` arka planda → gelen her resmi
denetle → temelleri Barbaros'a onaya.

**Bugün yapılanlar:**
- `uretim/dongu.sh` paralel kol (`KOL=2`, kilit, kol başına kayıt `kayit/kol<k>.md`, `zaman.tsv`, kota beklemesi, `SADECE`).
- `uretim/istem_kontrol.sh`: istem kontrol listesi; döngü geçmeyen istemi üretmez. Sebep: ilk 13 istem kuralların yarısıyla
  yazıldı (Satırlar, iki zemin, "benzemiyor", boy tablosu atlandı), 7 resim boşa gitti. Barbaros: "kuralları baştan tam
  uygulamayacaksan her şeyi iki kere üretmek zorunda kalacağız."
- Ölçüm (ChatGPT Plus): resim ~95–115 sn, 2 kolda süre aynı; resim başına 5 saatlik kotanın ~%1,2'si → gecede ~160 resim.
  Ayrıntı `uretim/CLAUDE.md` → "Ölçüm".
- Görünüş değişti (Barbaros onayı): Müzeyyen (Nadide'ye benziyordu; dikiş çantası da Nurcan sızıntısıydı), Recep, Dilek,
  Tahsin — `vaka6_form.md` §16, `vaka6_diyalog.md` (Müzeyyen'in tarif satırı), veri yeniden yazıldı; doğrulayıcı PASS,
  iki derleme, testler geçti, eski `index.html` aynı.
- `arsiv/sablon/5_gorsel_sistemi.md` H2'ye V6 karakterleri (başlangıç değerleri), `uretim/CLAUDE.md`'ye kural 9–10 (eski karakterlerle
  karşılaştırma, elde yalnız metindeki nesne) ve yeni karakter sabitleri.

**Barbaros'a açık sorular (üretimi bekletmiyor):**
1. Konuk kıyafet kartı altı konuğa mı, yalnız karede görünenlere mi (Müzeyyen, Jale, Dilek)? — Parti 2'den önce.
   → *Cevap (13 Kas):* **yalnız üçüne** (kota); sonradan kareye giren olursa kartı o zaman. İki zemin kuralı olduğu gibi kalır
   ("şimdilik kurallar neyse o"). `uretim/v6/LISTE.md`'ye yazıldı. *(Kural: ISTEM-18)*
2. `uretim/v6/satir_resim.md`'deki 29 bayrak ve Müzeyyen'in iki satırı (börek tepsisi pozu; "Kanıtınız ne?" güler yüzle) —
   Parti 3'ten (ifadeler, kareler) önce.
   → *Cevap (13 Kas):* "en az karar bana gelsin, her şey kurala bağlansın, sahneler saçma olmasın; onayladığımız diyaloglar
   değişmesin, değişecekse resim üretilsin." Yapıldı: kural **SR-M** (`arsiv/sablon/5_gorsel_sistemi.md`), motor kuralı (Peri'nin `kime`si sahnedeyse
   sağa gelir, `yeni_arayuz.js`; V1–V5'i de etkiler), `arac_satir_resim.js` bayrakları OTO/İŞ/SOR ayırır. V6 diyaloğunda yalnız
   etiketler değişti (söz farkı 0, makineyle sınandı); 11 yeni resim (`uretim/v6/LISTE.md`).
   **Barbaros'a öneri:** SR-M8 — araç hikâye donmadan önce (adım 5) de koşsun ki sözle çözülecek olan o zaman çözülsün.
   → *Cevap (14 Kas):* kabul; adım 5'te yalnız İŞ yazara, SOR adım 8'de sahibine. Vaka 7'den itibaren. `7_uretim_sureci.md`
   (adım 5 ve Satır–resim uyumu) ile `arsiv/sablon/5_gorsel_sistemi.md` M8'e yazıldı. *(Kural: SATIR-11, SATIR-12, SATIR-10, SATIR-4)*

**Bu bilgisayarda yerel not:** "eski yerel Vaka 5 değişiklikleri" stash'i Barbaros'un isteğiyle silindi (13 Kas).

## 00000000000000000000000000000. ⬅️ 13 Kasım 2026, 10:26 — ✅ VAKA 6'NIN HİKÂYESİ DONDU (adım 7 bitti) · BARBAROS'UN ONAYI BEKLENİYOR

Ortak Onay 2'de Vaka 6'yı denetledi, 8 satır düzeltti ve "metin ve senaryo tamam" dedi. Rol ayrımına göre hikâye onayı
ortakta; adım 7 kapandı. Plana göre (aşağıda "YENİ PLAN") Vaka 6 **resimsiz** kalır.
- **Vaka:** "İsimsiz Mektuplar" (Üsküdar–Kadıköy). Cengo'nun kızı Eylül (16) annesinin düğününü bozan isimsiz mektuplar
  için babasına gelir. Suçlu anneanne Müzeyyen (sevgi: İzmir'e taşınma); yanlış izler Cengo'nun kendisi (bankta kızını
  izliyor) ve Haldun'un eski eşi Jale (gelinliği o dikiyor, saklıyor). Ayrıntı: `sablon/vakalar/vaka6_form.md`,
  metin: `sablon/vakalar/vaka6_diyalog.md`.
- **Son kontrol (13 Kas):** `dogrulayici.js yeni` PASS (6 uyarı: 5 eski + V6 K17), eski oyun PASS, iki derleme, 26 test
  geçti. 4 tur hatasız: `1 sofra dogru`, `2 siparis zayif`, `0 kagit cengo`, `3 cozmez6 jale` (bağ düşük ve yüksek
  kapanış ikisi de görüldü). Sızıntı `arac_sizinti_tur.js V6 40`: 1294 ekran temiz; MASUM ve karar metinleri elle okundu
  (adım 5'te 2 sızıntı düzeltildi: Jale'nin MASUM satırı; bank itirafa girdi).
- **Süre:** metin aşaması toplam ~3 sa 14 dk (`vaka6_baslangic.md` §2). Saat durdu.
- **Saat kaydı düzeltmesi:** 12 Kasım'daki V6 saatleri UTC ile yazılmıştı (Git Bash `TZ=Europe/Istanbul`'u tanımıyor);
  hepsi +3 saat düzeltildi. Doğru saat için kabukta yalnız `date` kullanılır. V5 kayıtları doğru. *(Kural: SUREC-30)*

**Barbaros'a sorular. Ortak bunları sordu, cevap buraya yazılsın:**
1. **Vaka 6'nın hikâyesi dondu.** Barbaros okuyup itiraz etmek isterse şimdi etmeli. → *Cevap (13 Kas):* itirazı yok.
2. **Kanon değişikliği:** ortak Cengo'nun kızının yaşını **17 → 16** yaptı (Cengo baba olduğunda 18'di, reşit); Cengo ile
   Gamze evliymiş, sonra ayrılmışlar (sebebi açık nokta). Yeni kanon: Eylül, Gamze, Haldun Bey, Müzeyyen Hanım, Jale Hanım;
   Cengo cumartesileri bankta kızını izler; bileklik Eylül'ün yedi yaşındaki işi; Eylül Peri'yi kıskanır, Gizem'le anlaşır
   (`3_kanon_kaydi.md`). `arsiv/kaynak/YENI_OYUN_SEZON.md`'deki "on yedi" güncellensin mi? → *Cevap (13 Kas):* evet — iki satırda 17 → 16 yapıldı.
3. **V6 K17 uyarısı** (giriş 56 replik; Eylül'ün kıskançlığı ve Gizem girişi uzattı): kabul edilmiş uyarı sayılsın mı?
   → *Cevap (13 Kas):* kabul; `yeni/OKUBENI.md` → Açık uyarılar'a yazıldı.
4. **`CLAUDE.md`'deki tur komutu satırına Vaka 6'nın yolları** eklensin mi:
   `Vaka 6: [sofra|siparis|kagit|cozmez6] [dogru|zayif|cengo|jale]`? → *Cevap (13 Kas):* eklensin — eklendi.
5. **`test_yeni_v1.js`:** "tanımsız kare" örneği `K99` → `K999` yapıldı (V6 ile K99 gerçek kare oldu). Uygun mu? → *Cevap (13 Kas):* uygun.
6. **Sıradaki:** plana göre Vaka 7 (taç müzayedede). Ortak mı yazacak? → *Cevap (13 Kas):* evet, Vaka 7'yi Oğuz Bey yazacak.

## 0000000000000000000000000000. 12 Kasım 2026 — YENİ PLAN (Barbaros'un kararı) + VAKA 5 DERSLERİ ONAYLANDI

**Ortağın yedi kuralı (TASLAK §12) onaylandı, Vaka 6'dan itibaren geçerli:** A, B, C olduğu gibi; **D, E, F iptal** (önce
onaylandı, aynı gün geri alındı — şimdilik kontrol yok); G yeni belge değil, Onay 2'den önce `3_kanon_kaydi.md` okunur. İşlendi:
`6_vaka_formu.md` (§2 kişi tablosu, §12 "kim neyi biliyor", §19), `7_uretim_sureci.md` (adım 6, bulanık replik taraması). *(Kural: SUREC-38)*

**YENİ PLAN (önceki sırayı değiştirir; `arsiv/kaynak/RAF_KARARLARI.md` yayın sırası buna göre okunur):**
1. **Vaka 6, 7, 8** — SUREC-39.
2. **Yeni plan (12 Kasım 2026, Barbaros'un kararı)** — SUREC-39, SUREC-2.
3. **başa dönülür: Vaka 1, 2, 3, 4** — SUREC-39.

**Vaka 6:** ortak yazacak. Claude'un önerisi `sablon/vakalar/vaka6_oneri.md` (ONAYLANMADI); **bütün kararlar ortağın**
(Barbaros, 12 Kasım 2026). Ortak öneriyi değiştirir/seçer, sonra formu doldurur.

**Ortak başlarken (sırayla):** `git pull` → bu bölüm → `sablon/vakalar/vaka6_oneri.md` → `sablon/3_kanon_kaydi.md`
(kural G) → `sablon/vakalar/vaka6_baslangic.md` açılır (süre tablosu, Vaka 5'inki gibi; saat başlar) → form
`sablon/vakalar/vaka6_form.md` (`6_vaka_formu.md`; yeni: §2 kişi tablosu, §12 "kim neyi biliyor") → adım 2'den 7'ye
(`7_uretim_sureci.md`), **resimsiz** (adım 8 ve sonrası yok). Kim neye karar verir: aşağıda "İŞ ARKADAŞA DEVREDİLDİ".

**Vaka 6 başladı (12 Kasım 2026, 20:57; ortak):** "İsimsiz Mektuplar" seçildi. Kız Eylül (Üsküdar); Gamze, Haldun Bey,
Müzeyyen Hanım, Jale Hanım kanona girdi; büro hayvanı yok. Saat işliyor. Form yazıldı, **Onay 1 verildi** (ortak). **Adım 3–4 bitti:** diyalog + veri + künye; doğrulayıcı PASS (yeni uyarı: V6 girişi 56 replik, K17). **Adım 5 bitti** (görselsiz tur, sızıntı ve bulanık tarama temiz). Sıradaki: **Onay 2** — ortak Vaka 6'yı oynar. Saat 12 Kas 22:15'te durdu, **13 Kas 08:30'da yeniden başladı** (ortağın sözüyle; ara 1 = 615 dk). Onay 2 sürüyor.
**araç: Vaka 6 eklendi** — `arac_yeni_tur.js` yolları: `[sofra|siparis|kagit|cozmez6] [dogru|zayif|cengo|jale]` (Vaka 1–5 önce hızlı oynanır). `CLAUDE.md`'deki tur komutu satırına V6 eklenmedi (CLAUDE.md Barbaros'ta) — eklemek istersen yollar burada.
**Barbaros'a bilgi:** `test_yeni_v1.js` "tanımsız kare" örneği `K99` idi; V6 ile K99 gerçek kare oldu, örnek `K999` yapıldı (yalnız örnek numarası).
**Barbaros'a bilgi:** ortak kanonda Cengo'nun kızının yaşını **17 → 16** yaptı (Cengo baba olduğunda reşit olsun; Cengo 34 kaldı); Cengo ile Gamze evliymiş. Yaş oyun metninde geçmiyordu. `arsiv/kaynak/YENI_OYUN_SEZON.md`'deki "on yedi" eski kaldı.
Kayıt: `sablon/vakalar/vaka6_baslangic.md`.

**Barbaros'un cevapları (12 Kasım 2026):**
- **Vaka 4'ün resimleri şimdi yapılmıyor** — SUREC-39.
- **Vaka 5:** belki incelenir; çıkan hatalara göre yeniden geçirilip geçirilmeyeceğine o zaman karar verilir.

## 000000000000000000000000000. 12 Kasım 2026 — BARBAROS'A: ORTAĞIN İKİ NOTU (§12 onaylandı, §11 bekliyor)

`arsiv/sablon/TASLAK_tekrar_onleme.md` sonuna ortak iki not ekledi, ikisi de **onaylanmadı**:
- **§11:** dört yeni oyun biçimi (ters vaka, saatli vaka, yalan bulma, kılık) konuşuldu; karar Barbaros'la.
- **§12:** Vaka 5 dersleri → yedi kural önerisi (A–G: rol kontrolü, "kim neyi biliyor" listesi, harita kontrolü, aksiyon
  gerçekliği, her cevabın sorusu, şaşırtıcı bilginin gerekçesi, ortağa kanon özeti). Cevap §12'nin sonuna.

## 00000000000000000000000000. 12 Kasım 2026, 10:27 — ✅ VAKA 5'İN HİKÂYESİ DONDU (adım 7 bitti) · BARBAROS'UN ONAYI BEKLENİYOR

Ortak düzeltmeleri bitirdi ve "metin ve senaryo tamam" dedi. Rol ayrımına göre hikâye onayı ortakta, bu yüzden adım 7 kapandı.
- **Son kontrol (12 Kas):** `dogrulayici.js yeni` PASS (5 uyarı: 4 eski + V5 K8), eski oyun PASS, iki derleme, bütün testler geçti.
  4 tur hatasız: `0 vapur dogru`, `1 iskele zayif`, `2 usta kadir`, `3 cozmez5 nedim` (bağ düşük ve yüksek kapanış ikisi de görüldü).
  Sızıntı `arac_sizinti_tur.js V5 40`: 1212 ekran temiz; MASUM ve karar metinleri elle okundu, ipucu bilgisi yok
  (hurdacı/belge anılmıyor; kazıma ve "saatin nereden geldiği" kovalamacadaki kazımadan çıkıyor).
- **Süre:** metin aşaması toplam ~4 sa 58 dk (`vaka5_baslangic.md` §2). Saat bu satırla birlikte durdu; resim aşamasında yeniden başlar.

**Barbaros'a sorular. Ortak bunları sordu, cevap buraya yazılsın:**
1. **Vaka 5'in hikâyesi dondu.** Barbaros oynayıp itiraz etmek isterse şimdi etmeli; dondu kabul edilirse adım 8'den sonra hikâye
   değişmez (değişirse forma dönülür). → *Cevap:* **EVET, dondu** — Barbaros'un itirazı yok (12 Kasım 2026).
2. **Sıradaki iş:** `arsiv/kaynak/RAF_KARARLARI.md:236`'ya göre Vaka 4'ün resim aşaması (adım 8–14), Vaka 5'in resimleri ondan sonra.
   Vaka 4'ün resimlerini **kim** yapacak, Barbaros mu, ortak mı? Ortak yapacaksa önce `codex login` (kendi hesabı). → *Cevap:* **Ortak yapacak** (Barbaros, 12 Kasım 2026). Önce `codex login`.
   **⚠ Sonradan değişti (12 Kasım, yeni plan):** Vaka 4'ün resimleri şimdi YAPILMIYOR; Vaka 8'den sonraya kaldı (en üst bölüm).
3. **V5 K8 uyarısı** ("Saati Muammer'e bırak", "Polise teslim et"in iki eksende de önünde): ortak kararları bilerek böyle bıraktı
   (V4'teki gibi). Kabul edilmiş uyarı olarak sayılsın mı? → *Cevap:* **EVET, kabul edilmiş uyarı** (Barbaros, 12 Kasım 2026); `yeni/OKUBENI.md` → Açık uyarılar'a yazıldı. Kararların etkisi zaten yeniden konuşuluyor (`arsiv/sablon/TASLAK_tekrar_onleme.md` §8).
4. **`CLAUDE.md`'deki tur komutu satırına Vaka 5'in yolları** eklensin mi: `[vapur|iskele|usta|cozmez5] [dogru|zayif|kadir|nedim]`?
   `CLAUDE.md` Barbaros'ta, ortak eklemedi. → *Cevap:* **EVET** — eklendi (Barbaros, 12 Kasım 2026).

**Ortağa not (12 Kasım 2026):** Barbaros ile tekrarı önleme üzerine bir konuşma sürüyor — vaka/karakter/sezon seçenekleri ve
**kararların gerçek bir etkisi olması** (haber, bedava ipucu, dönen ipucu, büronun duvarı…). Taslak, ONAYLANMADI:
`arsiv/sablon/TASLAK_tekrar_onleme.md`. Vaka 4 ve 5'i etkilemez; kurallar Vaka 6'dan itibaren düşünülüyor. Okuyabilirsin.

## 0000000000000000000000000. 11 Kasım 2026 akşam — VAKA 5: ONAY 2 SÜRÜYOR (ortağın düzeltmeleri işleniyor)

Ortak Vaka 5'i okuyup düzeltmeleri satır satır veriyor; her parti işlenip doğrulayıcı + iki derleme + testlerle gönderildi.
Hikâye henüz donmadı (Onay 2 bitmedi).

- **Selim artık ortak değil, Muammer'in otuz yıllık tamircisi** (513446b; ortağın kararı: "hem tamirci hem ortak absürt").
  Sebep: Muammer dükkânı oğluna devredip Selim'e **yol verecekti**. Diyalog, form, olgu/ipucu metinleri, künye, karar
  metinleri ve `anahtarlar` (`cayci_bilen`: "tamircimden başka") birlikte değişti. İpucu yapısı, kanıt çiftleri, `kim_yapti` aynı.
- **Metin düzeltmeleri** (7d2edd6):
  - Girişte Peri "Polise gittiniz mi?" diye sorar; Muammer'in "Polise gidemem…" satırı buna cevap olur.
  - Cengo'nun "vapura bineceğiz" satırı "Boğaz gezintisi + simit" diye uzadı.
  - Simitçi: "Karada otuz, denizde otuz beş, Moda'da yüz otuz beş."
  - Görevlinin boynunda **düdük** var (ıslık değil).
  - Görevli: "karaya yürüyüşe çıkmış". Peri "benzer bir çantayla inen" birini sorar.
  - Cengo ile görevlinin defter şakası yenilendi.
  - Derya'ya "rüzgârlı günlerde güverte boş kalır" satırı eklendi.
  - Nedim'in iltifatı: "ipek size antika bir saat kadar yakışmış".
- **Susam → yosun:** kovalamacada dalga Peri'nin üstüne **deniz yosunu** bırakır; martılar yosunlara saldırır.
  - Peri'nin "Beni deniz tutmuyor. Deniz bana saldırıyor!" sözü dalga anından K86'ya (martı saldırısı) taşındı.
  - Kapanış: "Martılar yosunları sevdi". Peri'nin saçında yosun.
  - `islak` set tarifi, K84/K86 görsel tarifi (`gorseller.json` yer tutucu metni dahil) ve form da yosuna çevrildi.
  - **Adım 8'de istem yazarken: susam değil yosun** — ISTEM-56.
- **Selim'in itirafı:**
  - "'Deniz tutar, yukarı çıkacağım' dedim; çıkmadım. Bir direğin dibinde fırsat kolladım."
  - "Dükkânın bütün saatlerini ben kurarım; Muammer bunu bana sormadan kurmuş, çalacağından haberim yoktu. Çantadayken sesini de duymamışım."
  - Form da buna göre (§zaman çizelgesi notu ve itiraf).
- Kontroller: doğrulayıcı PASS (bilinen K8 uyarısı), derlemeler, testler geçti. **Tur ve sızıntı taraması bu düzeltmelerden
  sonra yeniden koşulmadı** (yalnız metin; yeni olgu yok). Onay 2 bitince ikisi de koşulacak.
- **Kararlar yeniden yazıldı (ortağın isteği):** eski metinler Muammer'in olayı bilmediğini varsayıyordu ("Muammer'e gerçeği
  söyle", "vapurda bulduk"), oysa kovalamacada Muammer itirafı duyuyor ve saati Selim'in cebinden alıyor. Yeni hâl:
  `muammere_soyle` = "Saati Muammer'e bırak" (göz yum; **bağ +1 → 0**), `vapurda_bulduk` = "'Aranızda kalsın' de"
  (kazıma kozuyla susma anlaşması), `gercek_sahip` = saati Muammer'den alıp sahibine götür, `polise_teslim` aynı.
  Kimlikler (id) ve paralar aynı; K92/K93 tarifleri güncellendi. K8 uyarısı (polis kararı) sürüyor.
- Diğer küçük düzeltmeler: Nedim'in kız kardeşi Cihangir'de (Moda'da oturup Moda'ya vapurla gitmesi çelişiyordu);
  Cengo "simitçiyi yirmi beşe ikna ettim"; Selim "o dükkânı sırtımda taşıdım".
- **Satır numarası:** ortak artık `sablon/vakalar/vaka5_diyalog.md` dosyasının **satır numarasını** kullanıyor (aşağıdaki
  "sahne içi numara" notu eskidi). 4 satır eklendiği için numaralar 51'den sonra kaydı.
- **Saat:** 5 ara yazıldı (`vaka5_baslangic.md`); 12 Kasım 10:02'de yeniden başladı, 10:27'de adım 7 bitince metin aşaması kapandı.
  12 Kas 00:31–00:34: ortak 47. satırı (Nedim'in "yukarıdaydım"ı) Selim'e söyletmeyi önerdi, sonra vazgeçti — metin aynı; baştan sona okuyup karar verecek.

## 000000000000000000000000. 11 Kasım 2026, 14:55 — VAKA 5: ADIM 5 BİTTİ → ONAY 2 (ortak oynar)

- **araç: Vaka 5 eklendi** — `arac_yeni_tur.js` yolları: `[vapur|iskele|usta|cozmez5] [dogru|zayif|kadir|nedim]`
  (Vaka 1–4 önce hızlı oynanır). Barbaros'un genel iznine göre; aracın işleyişi değişmedi.
  `CLAUDE.md`'deki tur komutu satırına V5 eklenmedi (CLAUDE.md Barbaros'ta) — eklemek istersen: Vaka 5 yolları yukarıda.
- 6 tur hatasız (4 yol, 4 sonuç, bağ düşük/yüksek iki kapanış). Sızıntı `arac_sizinti_tur.js V5 40`: 1212 ekran temiz;
  MASUM ve karar metinleri elle okundu (3. ve 4. kararın kazıma bilgisi kovalamacada, her yolda).
- Bulanık replik taraması: 7 düzeltme (konuşmada Kadir'in vapurdan inmediği sızıyordu; Nedim'in nereden bildiği; kopya
  saatin fiyatını kimin söylediği; İsmet'e çantanın gelişi; iki kısa replik açıldı). Cüzdan pazarlığı fiyat tablosuna girdi.
- Sıradaki: **Onay 2** — ortak Vaka 5'i yayında oynar ("Vaka N'den başla" → Vaka 5), notları toplu verir.

**Yeni pencere için (Onay 2 düzeltmeleri, ortak yeni pencerede devam ediyor):**
- **Ortağa cevap: basit ve kısa.** Ortak replikleri sahne sahne, sahne içinde 1'den başlayan satır numarasıyla görüyor
  (ör. "İpucu: Nedim Bey, 11"). Liste veriden üretildi: `yeni/game_data.json` V5 → `sahneler` (giris, konusma,
  yuzlesme_dogru/zayif/kadir/nedim, kovalamaca, kapanis) ve `clues[].sahne` (vapur_cayci, ust_guverte, kadikoy_iskele,
  nedim, deri_ustasi, dukkan_cukurcuma); numara = `satirlar` dizisindeki sıra + 1 (sahne notları dahil). *(Kural: SUREC-35)*
- **Değişiklik nereye:** replik, sahne notu, karar metni → `sablon/vakalar/vaka5_diyalog.md`, sonra
  `cd kaynak && node arac_diyalog.js ../sablon/vakalar/vaka5_diyalog.md V5`. Yapı (olgu metni `facts`, ipucu kartı
  `clues[].text/meta`, çıkarım, `kim_yapti`, karar parası/bağ, `anahtarlar`) ve künye (`yeni/kisiler.json`) diyalogdan
  üretilmez: veride doğrudan (node ile oku-değiştir, `arac_json_yaz.js` ile yaz). Hikâye değişirse `vaka5_form.md`'ye de işle. *(Kural: SUREC-29)*
- **Her değişiklikten sonra:** `node dogrulayici.js yeni`, `node build_html.js yeni`, `node build_html.js`, testler;
  sahneyi etkileyen değişiklikte tur: `node arac_yeni_tur.js 0 vapur dogru` (yollar yukarıda). Sızıntı: `node arac_sizinti_tur.js V5 40`. *(Kural: KOD-3, SUREC-27)*
- **Tuzak (ortağın bilgisayarı):** Claude'un kabuğu `PW` kullanıcı değişkenini görmüyor; tur araçlarından önce
  `export PW=C:/Yazilim/paravan/araclar/node_modules/playwright`. Python `py` ile çalışır (`python` yok). *(Kural: KOD-33)*
- **Saat işliyor** (14:01'den beri; adım 6–7 14:55'te başladı). Ortak "durdur" derse ara tablosuna yaz
  (`vaka5_baslangic.md`). Onay 2'de ortağın oynama/inceleme süresi "ortak" sütununa.

## 00000000000000000000000. 11 Kasım 2026 öğleden sonra — VAKA 5: ADIM 1–4 BİTTİ; ARAÇ İZNİ VERİLDİ

**Durum:** Vaka 5 (Vapur, Bilmece) ortak tarafından yazılıyor. Saat 14:01'de başladı, işliyor
(`sablon/vakalar/vaka5_baslangic.md` süre tablosu).
- **Adım 1–2:** form `vaka5_form.md`, Onay 1 ortakça verildi (4 soru, hepsi "uygun"). Konu: antikacı Muammer'in çalar cep
  saati vapurda çantası ikiziyle değiştirilerek çalınır; şüpheliler çaycı Kadir, koleksiyoncu Nedim, suçlu ortak Selim.
- **Kanon** (`3_kanon_kaydi.md`, ortağın onayı): Peri'yi deniz tutar; Cengo vapurun çaycısı Kadir'i tanır.
- **Adım 3–4:** diyalog `vaka5_diyalog.md` (223 satır) → `yeni/game_data.json` V5, künye 5 kişi, 70 yer tutucu görsel
  (A36–A42, D14–D17, K79–K95). Doğrulayıcı PASS; bir yeni K8 uyarısı: "Polise teslim et", "Muammer'e gerçeği söyle"nin
  gerisinde (V4'teki gibi; ortak kararları olduğu gibi onayladı). İki derleme ve bütün testler geçti.
- `kanon.sahne`'ye V5 figürleri, Peri setleri (`ipek`, `ipek_acik`, `islak`, `battaniye`; yeni ifade `yesil`) ve Cengo
  setleri (`balikci`, `simitli`) eklendi.

**Barbaros'a soru (ortak soruyor):** Adım 5 (görselsiz tur) için `arac_yeni_tur.js`'e (gerekirse `arac_sizinti_tur.js`'e)
Vaka 5'in yollarını eklemek gerekiyor — Vaka 4'e yapılanın aynısı. **Yeni bir vakayı mevcut test araçlarına eklemek gibi
küçük, mekanik değişiklikler için ortağa genel izin verilsin mi?** Motor, arayüz, derleme ve kurallar yine Barbaros'ta.

**Barbaros'un cevabı (11 Kasım 2026): EVET — genel izin, bu sınırla.** Ortak, yeni bir vakayı **var olan** araç ve
testlere ekleyebilir (yol listeleri, vaka adları, önceki vakanın kalıbıyla). Aracın **nasıl çalıştığını** değiştirmek,
yeni araç yazmak, motor, arayüz ve derleme yine Barbaros'ta. Böyle bir commit'in mesajında "araç: Vaka N eklendi"
yazar ki Barbaros görsün. → Adım 5 başlayabilir. *(Kural: SUREC-5)*

## 0000000000000000000000. 11 Kasım 2026 — ORTAĞIN BİLGİSAYARI KURULDU; İKİ SORU CEVAPLANDI → VAKA 5 METNİ BAŞLAYABİLİR

**Kurulum (ortağın bilgisayarı, yalnız yerel — depoda değişiklik yok):**
- Node.js 26.13 (LTS), Python 3.12, Git; depo `C:\Yazilim\paravan` (D: sürücüsü yok).
- `araclar/` (Playwright 1.65) + Chromium (`npx playwright install chromium`); `PW` kalıcı kullanıcı değişkeni →
  `C:/Yazilim/paravan/araclar/node_modules/playwright`.
- Codex CLI 0.167.1 kurulu, **giriş yapılmadı** (resim aşamasında ortak kendi hesabıyla `codex login`).
- `node dogrulayici.js yeni` PASS (4 uyarı), `node dogrulayici.js` PASS (5 uyarı), 27 test geçti.

**İki soru — Barbaros'un cevapları (11 Kasım 2026):**
1. **Sıra değişti: EVET.** Ortak, Vaka 4'ün resim aşamasını (adım 8–14) bekletip önce **Vaka 5'in metnini** (adım 1–7)
   yazar. Vaka 4'ün saati duruk kalır (10 Kas 18:04'ten beri); dönünce kaldığı yerden işler, ölçüm bozulmaz.
   `arsiv/kaynak/RAF_KARARLARI.md` → Yayın sırası da buna göre güncellendi.
2. **Vaka 5 Bilmece tipinde yazılır** (Vaka 1–4 gibi; kod gerekmez). `arsiv/kaynak/YENI_OYUN_SEZON.md` → VAKA 5 — VAPUR'daki
   "Columbo tipi" (Ters tip) kullanılmaz; Ters tip ertelenmiş olarak kalır (`arsiv/sablon/1_oyun_yapisi.md`, 17 Ekim).
   Vapur konusundan ne kalacağı ve Bilmece'ye nasıl çevrileceği hikâye işidir — ortak karar verir.

**Dikkat (iki kişi aynı dosyada):** Vaka 5'in verisi de `yeni/game_data.json`'a yazılır. Barbaros bu arada Vaka 4'te
çalışırsa aynı dosyaya dokunabilir — her oturumun başında `git pull`, göndermeden önce yine `git pull`.
Vaka dosyalarını ayırmak (vaka başına ayrı veri/künye/görsel dosyası) konuşuldu; Barbaros: **şimdilik ayrılmayacak.** *(Kural: SUREC-8)*

## 000000000000000000000. 11 Kasım 2026 öğlen — İŞ ARKADAŞA DEVREDİLDİ (rol ayrımı)

**⚠ 14 Kasım'da genişledi:** bütün üretim (metin + resim) Oğuz Bey'de, Codex/ChatGPT hesabı Barbaros'un — bkz. en üst bölüm.
Aşağıdaki "Barbaros'a danışılır" listesi geçerli.

Proje artık başka bir bilgisayarda, başka bir Claude hesabıyla, ortak bir kişi tarafından da yürütülüyor.
Depo yine `barbarosgursu-sudo/paravan`; ortak, depoya "collaborator" olarak eklendi ve `main`'e gönderir.

**Kim neye karar verir (sahibinin kararı, 11 Kasım 2026)** — SUREC-4.
- **Barbaros (sahibi) her şeyi yapabilir** — SUREC-4.
- **Ortak kendisi karar verir (işletme)** — SUREC-4.
- **Barbaros'a danışılır, ortak tek başına onaylamaz** — SUREC-4.
- **İstisna (11 Kasım 2026)** — SUREC-5.

**Yeni bilgisayarda ilk kurulum (bir kez):** Git, Node.js, Python 3 kurulu olmalı. Depoda olmayan tarayıcı aracı
(`araclar/`, Playwright + Chromium) yeniden kurulur: `npx playwright install chromium`. Resim üretimi için
ortağın kendi Codex erişimi gerekir (`uretim/CLAUDE.md`). Kurulumdan sonra `cd kaynak && node dogrulayici.js yeni`
ve test döngüsü geçmeli. *(Kural: KOD-33)*

**İki kişi aynı depoda** — SUREC-8 (`git pull`).

Bu ayrım, aşağıda "arkadaşın ikinci Claude hesabıyla metin kolu (onaylar birlikte verilir)" diye bekleyen planın
yerini alır: hikâye onayı artık ortakta. Sıradaki iş değişmedi (aşağıdaki bölüm): Vaka 4, adım 8. **⚠ Eskidi — sıradaki iş en üst bölümde (12 Kasım yeni plan).**

## 00000000000000000000. 11 Kasım 2026 sabah — VAKA 4: ONAY 2 VERİLDİ, hikâye dondu (adım 7 bitti)

- Sahibi resimsiz incelemeyi bitirdi ve onay verdi. Sıradaki adım 8: görsel listesi, kıyafet hâli tablosu, kıyafet
  kartları, istemler (`7_uretim_sureci.md`). **Önce sahibine Codex 2 kol desteğini hatırlat** (aşağıda).
- Saat hâlâ durdurulmuş (10 Kas 18:04; sahibinin isteğiyle durmuş kalıyor). İnceleme saat dururken 45 dk sürdü (sahibinin
  beyanı) — aktif süreye eklenir: şimdiye kadar 3 sa 19 dk + 45 dk = **4 sa 04 dk**.

## 0000000000000000000. 10 Kasım 2026 öğleden sonra — VAKA 4: Onay 2 (görselsiz test)

- Saat 12:49'da başladı (`sablon/vakalar/vaka4_baslangic.md` süre tablosu). Form onaylı (Onay 1, `vaka4_form.md`),
  diyalog `vaka4_diyalog.md`, veri `yeni/game_data.json` V4 + künye + 80 yer tutucu (görsel yok).
- Görselsiz tur: `node arac_yeni_tur.js [karar] [soz|aksam|ilham|cozmez4] [dogru|zayif|tarik|rana]` (araca V4 eklendi).
  Sızıntı taraması temiz. Doğrulayıcıda iki kabul edilecek K8 uyarısı: "Polise teslim et" kararı para ve vicdanda
  "uzaklaştır" ile "gerçeği söyle"nin gerisinde (Onay 1'de sahibi kararları olduğu gibi onayladı).
- `test_yeni_v2.js`: görselsiz aşamada künye portresi de yer tutucu olabilir.
- Saat 14:46–16:42 durdu (ara 1, 1 sa 56 dk); 16:42'de yeniden işliyor.
- **Saat DURDU: 10 Kas 18:04** (ara 2). Onay 2 sürüyor: giriş notları işlendi (13 not). Geri düğmesi ve Kim yaptı?'daki
  kanıt listesi sahibince denendi, sorun yok (eski yayın sürümünden kaynaklanmış olabilir: son yayın GitHub'da zaman
  aşımına uğramıştı, yeniden başlatıldı).
- Sıradaki: sahibi Vaka 4'ü yayında oynar ("Vaka N'den başla" → Vaka 4), notları toplu verir (adım 6–7).

**Yeni pencere için (10 Kasım 2026 akşam):**
- **Saat durdurulmuş (18:04).** Sahibi "başla" deyince `vaka4_baslangic.md` ara tablosunda ara 2 kapanır, saat işler.
  Aktif süre o ana kadar 3 sa 19 dk (adım dağılımı aynı belgede; 3–4 ile 5'in bölüşümü yaklaşık).
- **Onay 2 nasıl yürüyor:** sahibi telefondan ekran görüntüsüyle not gönderir; satır üstünde konuşulur ("önceki/sonraki
  10 satırı yaz" isteyebilir), öneri verilir, sahibinin seçtiği hâl not listesine yazılır; "yayına koy / güncelle" deyince
  hepsi birlikte işlenir. Giriş bitti (13 not işli); **sahibi girişi yeniden inceleyecek** — yeni kural 5c (giriş uzun ve
  açıklayıcı, en az 15 satır, üst sınır yok) Vaka 4'e henüz uygulanmadı, sahibinin kararı. Sıradaki: konuşma sahnesi ve
  ipuçları. *(Kural: SUREC-16)*
- **Değişiklik nereye yazılır:** replik, sahne, karar metni → `sablon/vakalar/vaka4_diyalog.md`, sonra
  `node arac_diyalog.js ../sablon/vakalar/vaka4_diyalog.md V4`. **Yapı** (olgu metni `facts`, ipucu kartı `clues[].text/meta`,
  çıkarım başlığı, `kim_yapti`, karar parası/bağ, `anahtarlar`) ve **künye** (`yeni/kisiler.json`) diyalogdan üretilmez:
  `yeni/game_data.json` V4'te doğrudan değişir (node ile oku-değiştir, `arac_json_yaz.js` ile yaz). İlk iskelet geçici bir
  betikle kuruldu, depoda yok — yeniden kurmak gerekmez, veri artık tek kaynak. Aynı değişikliği `vaka4_form.md`'ye de
  işle (örnek: "yüz lira" diyalogda, olguda, ipucu kartında, itirafta, hikâyede ve formun fiyat tablosunda değişti). *(Kural: SUREC-29)*
- **Yayın kontrolü:** `main`'e push yayını tetikler (~2–10 dk). GitHub'ın "deploy" adımı bir kez zaman aşımına uğradı ve
  sayfa eski kaldı. Şüphede: GitHub MCP `actions_list` → `list_workflow_runs` (pages build and deployment); `failure`
  ise `actions_run_trigger` → `rerun_workflow_run`. Oturumdan github.io'ya doğrudan erişim yok. *(Kural: KOD-34)*
- **Resim aşamasından önce hatırlat:** Codex 2 kol desteği (`uretim/dongu.sh` kilit, kol başına log/kayıt, `AGENTS.md`)
  henüz yazılmadı; sahibi "yap" deyince (`vaka4_baslangic.md` §3).

## 000000000000000000. 10 Kasım 2026 — SIRA DEĞİŞTİ: önce VAKA 4 (ölçüm vakası)

Sahibinin kararı (yalnız belge, kod yazılmadı):
- **Yeni sıra:** 1) **Vaka 4** sıfırdan, Vaka 3'ün kurallarıyla, saat baştan sona işler; 2) **Vaka 1 + 2** Vaka 3'ün
  kurallarına göre yeniden, resimleri iki pencerede paralel; 3) İngilizce; 4) kapalı test, yayın. Vaka 4 yayında stok olur.
- **Başlarken:** `sablon/vakalar/vaka4_baslangic.md` (okuma sırası, konu = `arsiv/kaynak/YENI_OYUN_SEZON.md` → FALCI, genişletilmiş süre
  tablosu: sahibi/makine ayrı + resim sayımları). Sahibi "Vaka 4'e başla" deyince saat o an başlar.
- **Codex 2 kol denemesi** Vaka 4'ün resim aşamasında. `dongu.sh` kol desteği ve `AGENTS.md` kol başına kayıt **henüz yok**;
  resim aşamasından önce sahibine hatırlat, "yap" deyince yazılır.
- **Vaka 4 bitince yeniden planlanır:** Vaka 1–2'nin paralel üretimi (iki pencere, pencere başına bir vaka; ortak yüz
  referansları Vaka 3'ten, kıyafet temelleri vakaya özgü; gömme sırayla) ve sahibinin arkadaşının ikinci Claude hesabıyla
  metin kolu (onaylar birlikte verilir). İkisi de Vaka 4'ün rakamlarına göre konuşulur; şimdilik belgeye yazılmadı.
- Vaka 4'te yeni kural çıkarsa: Vaka 1–2 zaten yeniden yapılacağı için onları bekletmez; yalnız donmuş Vaka 3'ü etkiliyorsa
  Vaka 3 ayrıca denetlenir.

## 00000000000000000. 9 Kasım 2026 akşam — ✅✅ VAKA 3'ÜN TÜRKÇESİ DONDU (adım 14)

- **Pembe önlük temizlendi:** Gizem temiz önlük veriyor ama 6 önlüklü figür + 6 ara kare (K45b, K45c, K50–K53) ve kart
  G103 pekmezli/susamlıydı (kök sebep G3 istemi: "kenarlarına yer yer pekmez bulaşmış"). Yapay zekâsız, yalnız önlük
  bölgesi temizlendi; resmin geri kalanı aynı. `onayli/` orijinaller de temiz; istemlere "## Düzeltme" notu; `uret.py`'de
  önlük "yeni ve tertemiz". Betikler kalıcı değil (oturum geçici klasöründeydi); gerekirse yeniden yazılır.
- **Sızıntı taraması** (40 yol, 1406 ekran) temiz; elle okumada tek aday: MASUM Kenan'daki "Yalanı iş aradığı içindi"
  (`kenan_yalan` yalnız D ipucunda) — sahibinin onayıyla çıkarıldı.
- **Son turlar** temiz: kod/foto/borç/Badem doğru, zayıf, Kenan'ı ve Gizem'i suçlama, tablet, 19 boy (bilinen tek bayrak 1280×650 seçim ekranı).
- **"Vaka N'den başla" düğmesi AÇIK KALIR** — ARAYUZ-37.
- Süre: 22 Eki 21:09'dan sonrası **ölçülmedi** (sahibinin kararı); ölçülen ≈ 7 sa 09 dk — `vaka3_baslangic.md` §2.
- **Sıradaki iş:** `arsiv/kaynak/RAF_KARARLARI.md` yayın sırası — Vaka 1 ve 2, Vaka 3'ün kurallarına göre yeniden; sonra İngilizce.
  Sahibi başlatınca konuşulur (önce konuş, sonra yap).

## 0000000000000000. 9 Kasım 2026 — Yayın planı konuşuldu: mobil kitap rafı (yalnız belge)

Sahibiyle Play Store / App Store yolu fikir olarak konuşuldu; kararların tamamı **`arsiv/kaynak/RAF_KARARLARI.md`**.
Özet: tek mobil uygulama "Ajar: Story Choices" (geliştirici "Ajar Interactive", `ajarstories.com`), içinde bağımsız oyunlar (kitaplar), Paravan ilki. Türkçe
kanon, rafta yalnız İngilizce (yapay zekâ çevirisi, vaka vaka), çok dilli yapı. Her sezon ayrı satılır; Vaka 1–2
reklamsız, sonrası kredi (reklam = 1 kredi, tavan 5, parayla satılmaz). Önce Android, iPhone sonra, Steam ileride.
Sıra: Vaka 3 bitir → Vaka 1–2'yi Vaka 3 kurallarına göre yeniden yap → İngilizce → kapalı test → üç vakayla yayın.
Kod yazılmadı. `arsiv/kaynak/YENI_OYUN_CERCEVE.md`'de eskiyen satırlar işaretlendi. Sıradaki iş değişmedi (Vaka 3).
Aynı gün açık konular da kapandı: söz *"No right answers. Only consequences."*, logo aralık kapı + ışık,
fiyat eksik sezon 1,99 $ / tamamlanmış 2,99 $ (kitap 8–10 sezon × 8–10 vaka), davet/istatistik/anı karşılaştırması
ileriye, Steam gündem dışı. Ad kesinleşti: raf "Ajar: Story Choices"; Paravan'ın İngilizce adı "Cover Story: An Istanbul Mystery".
Takvim: hedef haftada bir vaka üretmek, söz daha seyrek (Vaka 4–5 ölçülünce); yayından önce ve her zaman 1–2 vaka stok.
Vaka 4 ve 5'te süre çeviri dahil ölçülecek (`arsiv/kaynak/RAF_KARARLARI.md` §11c).

## 000000000000000. ⬅️ 8 Kasım 2026 akşam — Vaka 3 Onay 3 düzeltmeleri BİTTİ, oyunda ve yayında

**Durum tek cümle:** aşağıdaki listedeki bütün resimler üretildi, denetlendi (eller omuzdan ele), gömüldü ve diyaloğa
bağlandı; ek olarak K40k (Kenan yolunun kaçışı, Kenan önlüksüz) ve `gizem.tabla` (G94). G1, G2, G3, G27, G28, G72, G92
filtreye takıldı, sahibi web'de üretti. **G29** (önlüklü sinirli) İPTAL: hiçbir satırda yoktu; eski yarım önlüklü
resmi oyundan da çıkarıldı. Kural değişti: yalnız satırların istediği ifade üretilir (5. parça B). Sıradaki: **sahibi oyunu baştan oynar (Onay 3)**, sonra vaka donar.
Kalıcı kurallar bu gün eklendi: `uretim/CLAUDE.md` "Temeller önce, takılan temel HEMEN sahibine" ve denetim 15 (çekicilik);
web paketi her zaman tam istem + indirilebilir referans dosyalarıyla verilir.

**Sonra, sahibi telefonda oynarken (8 Kasım gece):**
- Kasa satırında ("Kasanın kapağında tek çizik yok") dinleyen Ferruh `gi: normal` — önceki panik yüzünü taşımıyordu.
- **Dükkân girişi yeniden kuruldu:** yeni dış cephe **A23d** (G95, "Karaköy · Susam Pastanesi önü", grup susam; ipucu
  dukkan sahnesinin başlangıç arkası) → Ferruh kapıda karşılıyor → "Peri içeri adım atıyor… kendi afişi" satırında arka
  A23'e geçer (afişi oyuncu da ilk kez burada görür) → "Bu afiş…" satırında K37. `gorseller.json → kapak.V3 = A23d`
  (test_yeni_arayuz kapak ipucu sahnesinin başlangıç arkasında olmalı diyor; afişsiz olduğu için de uygun).
  A23d'nin ışığı sabah/akşam arası belirsiz; sahibine soruldu, cevap gelmedi.
- **Yeni kural SR-L — mekân ve olay akışı mantıklı** (`arsiv/sablon/5_gorsel_sistemi.md` C0; `7_uretim_sureci.md` bulanık replik
  taraması "Akış: kim nerede, ne sırayla?"; diyalogda sahne başına `⚙ akış:` notu). Sözleşme artık SR-A…L. *(Kural: SATIR-19, SATIR-2)*
- **Peri %23 büyük çiziliyordu** ("Tamam. Ben yaptım." satırında Ferruh bir baş kısa görünüyordu): `peri.simit.sinirli`,
  `peri.simit.utanmis`, `peri.onluklu.utanmis` dar yeniden kesilmiş ama `gorseller.json → genis` listesinde kalmıştı;
  listeden çıkarıldı. `build_html.js yeni` artık geniş liste ↔ kesim genişliğini iki yönde de denetliyor, uyuşmazsa durur.
  A23d'nin ışığı olduğu gibi kalır (sahibi).
- **K45 (önlük sahnesi, 5 satır tek kare):** Gizem susamı 5. satırdan önce yiyordu, Peri'nin bir ayakkabısı elindeydi,
  "önlüğü bağlıyor" resimde yoktu (sahibi). Metin: "Gizem **kolundaki** pembe tezgâh önlüğünü…" (K43'te önlük kolunda; eski
  "çıkarıp" üstündeymiş gibi okunuyordu). **YAPILDI (8 Kasım gece):** G58 (K45) yalnız uzatma
  anı, yeni G96 (K45b) bağlama + susam; ikisi gömülü, 5. satır `kare: K45b`. Ardından G97 (K45c): 6. satır
  imalathanede kare, önlük bölümü `arka: A25`; 122→123 yer geçişi sahibinin kararıyla kaldı. Ayrıntı `uretim/v3/DURUM.md`.
- Sahibi Onay 3'ü telefonda sahne sahne sürdürüyor; bulduğu her şey bu kurallarla çözülür (önce konuş, sonra yap).

---

## 00000000000000. 8 Kasım 2026 — Satır–resim sözleşmesi yazıldı; Vaka 3 düzeltme listesi (aşağıdaki iş YAPILDI)

**Durum tek cümle:** sahibi Onay 3'te Vaka 3 ekranlarını tek tek gösterdi; kurallar birlikte bağlandı ve belgelere
yazıldı (`arsiv/sablon/5_gorsel_sistemi.md` C0 SR-A…K ve I. Kıyafet kartı; `arsiv/sablon/2_kural_kitabi.md` 4a; `7_uretim_sureci.md`
adım 3/8/11 ve "Satır–resim uyumu"; `uretim/CLAUDE.md` madde 8 ve denetim 12–14; `arsiv/uretim/ISTEM_KALIPLARI.md` §10).
Aşağıdaki işlerin **hiçbiri yapılmadı**; sahibine sırayla sor, "yap" demeden başlama.

**Kod/araç — YAPILDI (8 Kasım):** motor konuk–konuk düzeni (`{kime: <konuk>}` → konuşan solda aynalı, hitap edilen
sağda; `yeni_arayuz.js` + `.css`; eski `index.html` md5 aynı, V3 `kod dogru` turu hatasız) ve `arac_satir_resim.js`
HİTAP bayrağı (`kime`si ekranda olmayan satır). Replikte adı geçen kişi bayrağı **yapılmadı**: sahnede olmayan birinden
söz serbest (sahibinin kararı), bayrak gürültü olurdu.

**Vaka 3 metin — YAPILDI (8 Kasım, 756121f).** Ayrıca 227 ve 238 Nadide → `kime: ferruh` (Ferruh'a adıyla
seslenir). 250 (Gizem yolu, "Bu fotoğrafı yarın sabah eksper görecek") `kime: peri` kaldı — Ferruh'a seslenmiyor.
**Kalan:** 239 ve 251'deki `kare: K40` → K40a / K40b, kareler üretilince. Yapılanlar: 42 `{gir: nadide}`; 216, 217, 240, 272, 273 ve
yüzleşmelerdeki eşleri gerçek muhataba `kime` (motor işinden sonra); 218 "parayı sakladığı" silinir ("Sonra depoya
doğru koşuyor."); 192 Rüstem: "elindeki hesap makinesini bırakıp" → "hesap makinesi elinde ayağa kalkıyor";
379'dan sonra yeni anlatı: *"Gizem simit tablasını masaya bırakıyor."*

**Vaka 3 resim (onaylı):**
- Kıyafet kartları tek sayfada (önce bunlar). Peri trençkotu **uzun, diz altı** (ölçü: un deposu karesi).
- Peri trençkot **kapalı** ve **açık** setleri (7 ifade + pozlar). Hâl tablosu: büro 22–39 kapalı; büro 40–46 ve
  konuşma sahnesi açık; A23 dükkân açık; A26 arka sokak kapalı; A27 Tophane kapalı; A25 imalathane açık; A28 Badem açık;
  A29 toptancı açık; A23b akşam yüzleşmeleri açık.
- Peri `onluklu.simit_elinde` (396) ve `onluklu.simit_isiriyor` (397).
- **Önlüklü Peri baştan (8 Kasım, sahibi):** önlük GÖĞÜSLÜ ve tam (boyun askılı, kalp yaka — dekolte biraz görünür,
  diz üstüne iner); önlük takıldıktan sonra da saçında, yüzünde, göğsünde, bacaklarında pekmez VE susam. Kart G103.
  Yeniden üretilecek onaylılar: G3, G26–G29 (önlüklü figürler), G58 (K45, önlüğün bağlandığı kare), G63–G66 (K50–K53).
- **Kıyafet kartları G101–G111** (`uretim/v3/onayli/`): HEPSİ onaylı (8 Kasım; G103 göğüslü önlükle ikinci denemede). Bel altı seçimleri sahibince
  onaylandı (Cengo kahverengi bot, Kenan/Ferruh koyu pantolon + siyah ayakkabı, Nadide koyu kahve alçak topuk, Sedat
  siyah iş botu, Ayla siyah pantolon).
- Gizem: korkmuş telefonsuz (136, 137, 139), telefonu öne/aşağı bırakırken (249), öfkeli (272), Peri'yi baştan aşağı
  süzerken (129), tek simit uzatıyor (392, tablasız).
- Kenan: esniyor (154; koyu halka için mevcut gölge yeter), önlüksüz-önlük elinde-öfkeli (236–237).
- `ferruh.bembeyaz` (240; `terli`/`alingan`dan ayrılmalı). Sedat tableti açık, ekrana bakıyor (ekran kameraya dönük
  değil). Ayla bakışı aşağıda, Cengo'nun ellerinde.
- Kareler: K40a (herkes Ferruh'a dönmüş, telefonsuz, 239), K40b (aynı an, telefon elden ele, 251); K46–K49 yeniden —
  SONUÇ metninin anı, Cengo unlu (anlar istemden önce sahibine); Kenan hamur kesiyor (imalathane girişi); Peri masanın
  altından çıkıyor (383, K53 açısı); Cengo Peri'nin kulağına fısıldıyor; Peri afişi yüzü duvara dönük koyuyor (387);
  kısa trençkotlu bütün kareler (tur sonrası sayılacak).

---

## 0000000000000. ⬅️ 7 Kasım 2026 — Vaka 3 resimleri YENİDEN üretildi (Codex + yerel Claude), gömüldü, yayında

**Durum tek cümle:** Vaka 3'ün 68 resmi (G68 = `ferruh.alingan`, sonradan eklendi) eski tarzla ve "dünkü ayarlarla"
(Peri ve Gizem dekolteli) yeniden üretildi, oyuna gömüldü, dört yol görselli turla denetlendi, `main`'de ve yayında.
Ayrıntı ve sayım: `uretim/v3/DURUM.md`. Resim düzeni: `uretim/CLAUDE.md`, istem kalıpları: `arsiv/uretim/ISTEM_KALIPLARI.md`.

- **Yeni araçlar:** `kaynak/arac_hale.py` (saç halesi; yeşil zemin varsayılan, `--zemin bej` koyu saçlı bej zeminli figür),
  `kaynak/arac_satir_resim.js` (tur dökümünden resim→satır listesi ve EYLEM/JEST/KONUŞAN bayrakları),
  `uretim/dongu.sh` (Codex üretim döngüsü; durdurmak için `touch uretim/v<N>/DUR`).
- **Sahibinin kalıcı kararları (6–7 Kasım):** tarz = eski resimler (Peri/Cengo/varyant istemlerinde tarz paragrafı YOK);
  Peri ve Gizem dekolteli (§9); Peri ve Cengo'nun saçı dağınık, hale gömmede temizlenir; **satır–resim uyumu zorunlu**
  (her istemde `## Satırlar`, denetimde satırlarla okuma, gömmeden sonra bütün yollar + tablo); **Vaka 4'ten itibaren
  zemin saçtan da uzak** (kızıl/açık saç → gri-mavi, yeşil yok, temelde iki zemin denemesi — `arsiv/sablon/5_gorsel_sistemi.md` H4);
  her vakaya kendi **masa kartı** (`MASA_V<N>`, kart afişinden yatay kırpık). *(Kural: ISTEM-7, ISTEM-9, ISTEM-21, ISTEM-44, ISTEM-51, GOMME-28)*
- **Bu bilgisayarda araç ortamı:** `PW=D:/Yazilim/paravan/araclar/node_modules/playwright`,
  `CHROME=C:/Users/BG/AppData/Local/ms-playwright/chromium-1228/chrome-win64/chrome.exe`, `PYTHONIOENCODING=utf-8`.
- **Açık kalan (sahibine sorulmadı, isteğe bağlı):** `YENI_UI/satir_resim.md`'deki 5 EYLEM / 10 JEST bayrağı küçük jest farkları
  (ör. "Cengo ceketindeki unu silkeliyor", "(yarım simidi ısırarak)"); bilerek bırakıldı.
- **Sıradaki adım (şablon 7. parça):** Vaka 3 için adım 12–14 — Onay 3 (sahibi oyunu oynar), düzeltmeler, vaka donar.
  Ardından Vaka 4: `istemleri hazırla 4` yeni kurallarla.

---

## 000000000000. ⬅️ 5 Kasım 2026 — Vaka 3 görselleri BAŞTAN üretildi ve gömüldü (adım 9–10 bitti)

**Durum tek cümle:** sahibi 67 görseli ChatGPT'de baştan üretti, kontrollerini masaüstünde yaptı ve GitHub web'den
yükledi; 67'si de `yeni/index.html`'de. Sıradaki: adım 11 (görselli tur, bütün yollar) ve Onay 3.
- **Klasörler:** yeni set `sablon/vakalar/vaka3_gelen/` (G1–G67). Eski onaylı set + red/ham dosyalar
  `vaka3_gelen_eski/`. 15 dosya (G1–G3, G9, G19–G29) eskisiyle birebir aynı — sahibi bilerek tuttu.
- **Yükleme yolu (sahibi için):** github.com → `…/upload/main/<klasör>`; tek seferde ~10 dosya (67 PNG birden
  "file is too large" verdi).
- **Kesim:** Ferruh (G7, G37, G38) ve Gizem (G9, G40–G42) beyaz gömlekli → yeni profil `konuk_beyaz_delik`
  (`arac_kes.js`: delik tol 4 + zemin köşelerden tek renk, `refSabit`; kenara değen kol satırın zemin örneğini
  bozuyordu). Peri G2, G20, G25, G28, G29 `--genis`. Komut:
  `node arac_paket.js ../sablon/vakalar/vaka3_gelen --vaka 3 --profil G7=konuk_beyaz_delik,… --genis G2,G20,G25,G28,G29 --yaz`
- **Kart afişi** G67 → `yeni_gorsel/kart_v3.webp`, `gorseller.json → kart.V3` (araç "kart afişi" türünü tanımıyor; elle).
- **Boy (5 Kas, sahibinin seçimi "küçült"):** nadide .74, ferruh .74, kenan .76, gizem .68, sedat .70, ayla .72, rustem .74. Bu konuklar dizden kesik çizildiği için 0.8 civarı ekranda fark etmiyor (genişliğe takılıyor); etkisi ~0.75 altında başlıyor. Rüstem ekranda görülmedi (borc yolu).
- `yeni/index.html` 15,8 MB → 25,1 MB.

## 00000000000. 22 Ekim 2026 — Vaka 3 adım 8 bitti, görsel üretimi başlıyor (SAAT DURUK: ara 14, 22 Eki 21:09'den beri)

**Durum tek cümle:** hikâye donmuş sayıldı (sahibi, 22 Eki 12:59); görsel listesi ve promptlar hazır, **iş sayfası:
https://claude.ai/artifact/HowknAwGDJxYk21EawvJju** (67 görsel). Ara 14 açık (22 Eki 21:09); "başlat" deyince kapat. 45 görsel onaylı (G1–G44, G9 yenilendi); kalan Aşama 2: G45–G48. Aşama 2: G19–G24 onaylı, sıradaki G25. Onaylı: G1, G12–G18 (`vaka3_gelen/`; G17 tente yazısı rötuşlu, ham G17_ham). Onaylı ayrıca G2–G6, G9, G13–G18. G7 Ferruh ve G8 Kenan ikinci denemede onaylandı. G12 Sedat ve G14 Rüstem ikinci denemede onaylandı (G14 hesap makinesindeki iz rötuşlu). Susam dörtlüsü şeridi hazır (`ref/serit_susam_dortlu.jpg`, K39 ve afişte). **Aşama 1 TAMAM (G1–G11 + G12–G18 onaylı, 22 Eki).** Aşama 2 (G19–G48) başladı. (yüzleri eski yan karakterlerin kopyası çıktı; tarz referansları artık başı silinmiş `tarz_govde_*`, D-3).
- **Yeni düzen (sahibinin isteği):** Aşama 1 = ana referanslar G1–G11 (Peri trençkot/felaket/önlüklü, Cengo haki/unlu, Nadide,
  Ferruh, Kenan, Gizem, A23 Susam, A25 imalathane) tek pencerede → Claude hepsini onaylar → Aşama 2 (G19–G48) gruplar
  üç ChatGPT penceresinde paralel, 8–10 görsel birikince toplu gelir, Claude toplu değerlendirir → Aşama 3 kareler + afiş (G49–G67).
  "Beklemeden" G12–G18 (Sedat, Ayla, Rüstem, A26–A29) hiçbir onaya bağlı değil.
- **Yapıldı (22 Eki):** "Susam dörtlüsü şeridi" (Nadide, Ferruh, Kenan, Gizem bej zeminde tek görsel; V2 kart `ref/`
  yöntemi) → `vaka3_sayfa/ref/` + K39 (G52) ve afiş (G67) kartlarına dosya referansı olarak eklenir, sayfa yeniden yayımlanır.
- **Kaynak:** `sablon/vakalar/vaka3_sayfa/uret.py` (promptlar) → `python3 uret.py` → `veri.js`, `vaka3_gorseller.html`, `../vaka3_gorsel.md`
  (arac_paket.js'in okuduğu tablo). Elle değil, uret.py'de değiştir; aynı dosya yoluyla yeniden yayımla.
- **Nurcan dikkat:** D8 (kayıt cihazı) ve D9 (Gizem'in fotoğrafı) önlüğün sahibini ele vermemeli (kol, gömlek, beden, papyon görünmez);
  afişte önlük yok, şüpheliler eşit.

## 0000000000. ⬅️ 18 Ekim 2026 — Vaka 3 Onay 2 sürüyor (SAAT DURUK: ara 10, 21:48'den beri)

**Durum tek cümle:** Vaka 3 adım 1–5 bitti (17 Ekim); **Onay 2 açık** — sahibi oynuyor, notlarını tek tek veriyor.
Adım 8 (görsel listesi + promptlar, `vaka3_gorsel.md` + `vaka3_sayfa/`) **başlamadı**; Onay 2 kapanınca başlar.
Saat: `vaka3_baslangic.md` §2 ara tablosu (ara 8 kapandı, 21:25). (ara 9 kapandı, 21:46). Sahibi "tekrar başlat" deyince ara 10'u o anla kapat.
Aktif süre ≈ 4 sa 33 dk (20:51'e kadar) + 21:25→21:41 = ≈ 4 sa 49 dk, + 21:46→21:48 (ara 4'ün bitişi ~09:14 tahmindir; sahibi düzeltebilir).
Kim yaptı? kanıt ekranı sadeleşti (18 Eki, sahibinin onayı): kısa kanıt adları (`vaka3_diyalog.md → ## kanit`,
veride `kim_yapti.kanit_ad`; K19 eksik adı yakalar), düz liste + ▾ ile tam metin, üstte iki yuva, "Dosya çözüldü"de
✓/✗ ve "Elindeydi". **20 Eki: sızıntı kapandı** — "Eksik olan" açılmamış ipucunun kanıtını basıyordu (sahibi buldu); artık yalnız eldeki kanıt, elde tam çift yoksa tek cümle (`cozumYolu`, test_yeni_kimyapti). **22 Eki: sahne/karar sızıntıları** — farklı yollardan oynanınca 9 metin açılmamış ipucunun bilgisini veriyordu
(V3 masum Kenan/Gizem, eksper sonucu, ferruh_payi Cengo; V2 masum Lâl/Tolga, anneye_anlat, defnenin_parasi Cengo; V1 masum Kemal).
Sahibinin onayıyla yalnız yüzleşme + itirafın söylediğine indirildi. V1 sete_gotur / susmayi_sat'taki "beyaz boya / lüks yat"
bilerek kaldı (çaycı sezdiriyor; espri). Kural: masum açıklaması ve karar metni yalnız HER YOLDA oynayan sahnelerin söylediğini anar. Tarama artık araç: `arac_sizinti_tur.js` (her vakadan sonra; şablon 7. parça adım 5 ve 14). V1/V2'de kısa ad yok → tam metin + "0 / 2" sayacı — önerildi (V1: 13, V2: 15 kanıt; yalnız ad, kod hazır); sahibi YARIN karar verecek.

**Bu pencerede (18 Ekim, hepsi `main`'de; eski `index.html` md5 her adımda aynı):**
- **Dükkân sahnesi, afiş esprisi** yeniden yazıldı: Peri "Değilim" der, hemen afişin ışığını eleştirir
  ("hep söylerdim"); Ferruh "Kime söylerdiniz efendim?"; Cengo "Gizli görev yine bitti. Bu sefer kendin
  bitirdin."; sahne sonu "Fotoğrafçılara da böyle söylerdiniz herhalde." Kural: `7_uretim_sureci.md` →
  "Tekrar eden şaka büyüyor mu?". (`vaka3_form.md`'deki eski "Afişte gözlük yok" Onay 1 kaydıdır, bilerek
  değişmedi; sahnelerin tek kaynağı diyalog dosyası.)
- **Kapanış, saklanma:** Peri masanın altına girerken **K53** karesi (V2 K20'nin açısı: kapıda simit tablalı
  Gizem + unlu Cengo, masanın altında pembe önlüklü Peri; Peri'nin yüzü eli ağzında, gözler iri). Yeni kare →
  adım 8'de prompt yazılacak. Kural: `7_uretim_sureci.md` → "Saklanan kişi".
- **Gizem sahnesi:** "Hepsi susamlı teyzeciğim" K38 karesinde kalır (kare kalkınca Peri karşısında görünüyordu).
  Kural: `7_uretim_sureci.md` → "Figürü olmayan konuşmacı". Aynı sahnede Gizem gece olanları anlatırken Cengo'nun
  dinleme yüzü `kas` (önceki satırdan "gülen" kalıyordu).
- **Saat "kala" ile geriye sayılmaz** — TON-12.
- **Gizem'in fotoğrafı bilerek çekilir** (sahibinin onayı): "teyzelere atacaktım" zayıftı; Gizem kasanın başında birini görünce
  telefonla çeker, tablayı elinden bırakmamış. D9 = önde tablayı tutan eli. Fotoğraf yol 3'ün ve Gizem'in masumluğunun kanıtı —
  kamera (D8) dükkâna gitmeyen oyuncuya ulaşmaz, o yüzden kalkamaz.
- **Yeni kare eklerken üç yer** — KOD-49.
- **Açık, sahibine soruldu:** Vaka 2'deki aynı kalıp (`vaka2_diyalog.md:349`, Lâl gelirken Peri masanın arkasında,
  `gizle` aynı satırda) — Vaka 2 donmuş, dokunulmadı; sahibi isterse.

## 000000000. 17 Ekim 2026 — Vaka 3 kararları (Vaka 3 BAŞLADI 14:19; durum yukarıda)

**Durum tek cümle:** Vaka 3'ün çerçevesi sahibiyle konuşuldu; süre ölçümü ve form henüz başlamadı.
Sahibi "Vaka 3'e başla" deyince: saat `vaka3_baslangic.md` §2'ye, sonra adım 1 (form, `vaka3_form.md`).

- **Tip: Bilmece** (Vaka 1–2 gibi). Columbo/Ters tip ileride ayrı bir deneme vakasıyla (`arsiv/sablon/1_oyun_yapisi.md`).
- **Konu: Simit Soygunu** (`arsiv/kaynak/YENI_OYUN_SEZON.md`), Bilmece'ye çevrilmiş hâli: pastane sahibi sigorta için kendi
  dükkânını sahte soyduruyor; oyuncu da bilmiyor. Taslak şüpheliler: sahip (suçlu), ortak/müdür (yanıltan iz),
  Gizem (masum, tek gerçek tanık). Kararlar taslaktaki üçlü.
- **Yan karakter: Gizem** — KAR-34.
- **Peri her zaman Gizem'den üstün** — KAR-6.
- **Gizem referans seti:** şimdi yok. Vaka 3'te önce temel figür; Vaka 3 bitince sahibiyle karar: küçük set
  (8–10) ya da tam set (25). Ölçü: Cengo setinde C2–C25 ≈ 62 dk (commit saatleri, ~2,5 dk/görsel).

## 00000000. 17 Ekim 2026 — Paylaş + kart afişleri (BİTTİ; açık iş yok)

**Durum tek cümle:** Web'de paylaşım kuruldu ve iki vakanın da afişli kartı gömülü. Cengo referans seti de
**bitti** (17 Ekim, C1–C25 → `sablon/cengo_poz/` + dizin). Sıradaki iş: **Vaka 3** (aşağıdaki bölüm).

- **Ne var:** biten vakada "Arkadaşına öner" (kapanış sonrası ekran — kaçan ipucu yoksa "Dosya kapandı" — ve
  Defter → Anı). Kart 1080×1920 tarayıcıda çizilir: vakanın afişi + altta KÜÇÜK kutu (vaka no/adı, "Sen olsan
  ne yapardın?") + bağlantı. Giriş cümlesi ve "Ben bu dosyayı kapattım." kartta değil, paylaşım metninde.
  Ayrıntı ve sözleşme: `CLAUDE.md` → "Paylaş". Bağlantı önizlemesi (`og:`, `yeni/paylas.jpg`) hazır.
- **Sahibinin kararları (17 Ekim):** "önce resim, yazı az" (kutu küçük); afişler eğlenceli ve hareketli, Peri ile
  Cengo'nun kendine özgü pozu var; Vaka 2 afişi balo salonunda. Yalnız `main`'e push (CLAUDE.md). *(Kural: GOMME-21, GOMME-23, GOMME-25)*
- **Afişler:** `KART_V1` (iskele: Peri yürüyor, Cengo martıdan eğiliyor) ve `KART_V2` (balo salonu: Cengo
  Peri'yi dansa davet ediyor). İş sayfası https://claude.ai/artifact/FoLWwgaEXNtLnqBV4HCBFG, üreticisi
  `sablon/kart_sayfa/uret.py` (5 referans: mekân, Peri, Cengo, konuk şeridi, L19 yalnız poz). Yeni vakanın
  afişi nasıl yazılır: `arsiv/sablon/5_gorsel_sistemi.md` → **G. Kart afişi**.
- **Kabul edilen sapma:** `KART_V2`'de Peri'nin ceketinin altında yeşil üst (prompt "bluz yok" diyordu); ipucu
  değil, kaldı. Sahibi isterse aynı sohbette düzelttirir.
- **Sahibine hâlâ sorulmadı (düşük öncelik):** afişi olmayan vakanın yedek kapağı (V1 = A9, V2 = A15 — artık
  yalnız yedek) ve önizleme açıklaması ("İstanbul'da bir dedektiflik oyunu. İpucunu topla, suçluyu bul,
  kararı sen ver.") Claude'un seçimi.
- **Sıradaki (Android):** anı karşılaştırması (bitirmiş arkadaşa kilitli kart), davet kodu (+1 hak).

## 0000000. 17 Ekim 2026 — Defter (kısa; sıradaki iş değişmedi, aşağıdaki bölümden devam)

- **Zincir vaka başına** — ARAYUZ-9.
- **Anı zenginleşti:** her biten vakada anı özeti (2–3 cümle) + kimi suçladın · karar · kasa + Peri'nin notu.
  Yeni kural 21d (`arsiv/sablon/2_kural_kitabi.md`); formda §12 altı, diyalogda `## ani` (zorunlu, `arac_diyalog.js` yoksa
  yazmaz). Vaka 3'te yazılacak: `vaka3_baslangic.md` §1. *(Kural: ARAYUZ-11, BILGI-7)*
- **Eski dallar:** Android aşamasında sahibi toplu silecek; liste `CLAUDE.md` sonunda (hatırlat).

---

## 000000. ⬅️ YENİ PENCERE BURADAN BAŞLAR — 16 Ekim 2026 akşamı

**Durum tek cümle:** Vaka 2 **dondu** (adım 14, ≈11 sa 06 dk). Sıradaki iki iş, sırayla:
**(1) Cengo referans seti C1–C25** (**BİTTİ 17 Ekim** — `sablon/cengo_poz/`), **(2) Vaka 3** (sahibi
"Vaka 3'e başla" deyince; o an saat `sablon/vakalar/vaka3_baslangic.md` §2'ye yazılır).

### Yeni pencerede ilk iş
1. `CLAUDE.md` → 2. **bu bölüm** → 3. `sablon/vakalar/vaka3_baslangic.md` (bütün yeni kurallar orada
   özetli) → 4. `sablon/` 7 parça.
2. Cengo seti **bitti** (17 Ekim): `sablon/cengo_poz/` C1–C25 + `arsiv/uretim/OKUBENI.md` dizini. Yapılacak iş yok;
   sahibi "Vaka 3'e başla" deyince başla. Kullanım: her yeni Cengo temel figürü C1 (yüz) + G14-1 (beden),
   zor pozda uygun C "YALNIZ poz için"; ifadeler vakanın temel figürünün düzenlemesi (D-1); kıyafet V1/V2
   ile aynıysa oyundaki figür referanstır. Adım 8'de her Cengo kartına hangi C'nin gireceğini Claude yazar. *(Kural: ISTEM-11)*

### Bu oturumda yapılanlar (16 Ekim, hepsi `main`'de; eski `index.html` md5 her adımda aynı)
- **Vaka 2 bitti:** K23 gömüldü (ChatGPT düşünen kip; reddedilen 2 + kabul edilen prompt
  `vaka2_gorsel.md` sonunda). Adım 11 görselli tur (`arac_yeni_tur.js --hepsi`: her satır görüntü +
  `dokum.txt` + `adi_gecen_yok.txt`), sahne düzeltmeleri, Tolga eli (`gorseller.json → sola`).
  Onay 3: sahibinin notuyla **4 yeni görsel** (K33 son prova, K34 herkes Defne'ye dönüyor, K35
  kumaşçının adamı, `lal.kilif`). Vaka dondu; süre tablosu `vaka2_baslangic.md` §1.
- **Yeni kurallar (şablonda):** anlatıda adı geçen herkes ekranda (tek kişi `gir`, kalabalık kare —
  `7_uretim_sureci.md`); ChatGPT reddederse düşünen kip, sonra Grok (`arsiv/sablon/5_gorsel_sistemi.md` D-5);
  en çok 5 referans (D-2); her yeni kişiye künye portresi (`arac_portre.py`). *(Kural: SATIR-20)*
- **Peri poz/kıyafet kütüphanesi:** `sablon/peri_poz/` L1–L25 + dizin. L1 = her temel Peri'de yüz
  referansı; zor pozda uygun L "YALNIZ poz için".
- **Künye:** Vaka 2'nin 7 kişisine portre + **Saadet Hanım** eklendi (sahibinin onayıyla metin).
  Künye artık **yalnız içinde bulunulan vakanın kişilerini** gösterir (Peri, Cengo her vakada;
  Hilmi Bey yalnız açılışın). Eski kişi dönerse `tanisma` dizi olur. Test: eksik portre yakalanır. *(Kural: ARAYUZ-31)*
- **Test aşaması düğmeleri** — ARAYUZ-37.
- **Deneme reklamı (web; Android'de gerçek ödüllü reklam):** araştırma hakkı **bitince** "Reklam izle
  · +1 araştırma hakkı" (vaka başına bir; `reklamHakAl`, kayıtta); kapanıştan sonra **"Kaçırdığın
  ipuçları"** (her biri reklamla, olgu vermez). Kural: her vaka reklamsız 3 hakla `doğru` çözülür
  (`test_yeni_v2.js`). Vaka 2'den itibaren **3 hak** (Vaka 1: 4). *(Kural: ARAYUZ-36)*
- **Kararlar (`arsiv/kaynak/YENI_OYUN_CERCEVE.md`):** reklam yasağı gevşetildi — Android'de gardırop
  (kozmetik kıyafet, yalnız figürlerde), +1 hak, kaçırılan ipuçları; arkadaş daveti (+1 hak),
  karar istatistiği, komik rozetler. **Reddedildi:** günlük seri, sıralama tablosu. *(Kural: RAF-51, RAF-52, RAF-64, RAF-109, RAF-111, RAF-113)*
- **Vaka içinde kıyafet değişimi serbest** — SEZON-23.

### Sahibinin kararları (bu oturum, kısa)
Defne itirafta gülümsüyor → kalsın. Kremalı Peri'nin itirafta sinirli yüzü ve G2–G7 tutam → kalsın.
Nedime/garson/kumaşçının adamı künyeye girmez. Son `?v=` = 38.

---

## 00000. CİHAZ DÜZENİ — tablet, yatay, çok boy (16 Ekim 2026)

**Durum tek cümle:** Sahibi oyuna tabletten baktı; yeni oyunun (`/yeni/`) düzeni telefon dışı
ekranlara uyarlandı, çok boylu denetim aracı yazıldı. **Açık iş yok, sahibi bir şey beklemiyor.**
Vaka 2'nin durumu (aşağıdaki bölüm) bu oturumda **değişmedi** — oradan devam edilir.
Kurallar ve tuzaklar `CLAUDE.md` → **"Tablet düzeni"** ve `--cihaz` paragrafında; burada yalnız iz.

### Ne yapıldı (8 commit, hepsi `main`, eski `index.html` her adımda md5 ile aynı)
Sahibinin sırayla bildirdiği sorunlar ve çözümleri — hepsi `kaynak/yeni_arayuz.css`:
1. **Dikey tablette sahne çok uzun, yanlar kesik** (`edfee06`). Sabit 480 px sütun 800×1280'de
   sahneyi 480×1070 yapıyordu; 3:4 arka plan iki yandan ~%40 kesiliyor, Müjgan/Cengo kadrajdan
   taşıyordu. `.vn` genişliği `max(480px,56dvh)`.
2. **Tablette yazı küçük** (`49e083d`, `689fc01`). Konuşma ekranı elle ~%30; masa/araştırma/kart/
   karar/sonuç ekranları `#app > :not(.vn){zoom:1.3}`; Kişiler paneli `.vn`'i kaplar.
3. **Yatay tablette diğer ekranlar küçük** (`9a76947`). Aynı zoom, `min-width:1000px` ve
   `min-height:700px`'te. Konuşma ekranı yatayda **bilerek 480 px'te** (genişlerse üst/alt kesilir).
4. **Yatay tablette Lâl ve Defne kısa** (`32b5bf2`). Asıl kök: `gorseller.json → boy` ölçekleri
   telefonda ayarlandı ve telefonda figürler genişliğe takılıp küçülüyor, ölçek neredeyse görünmüyor;
   geniş sahnede Peri tam boya çıkınca konuk %20 kısa kaldı. Figür katmanı Pixel 5 oranına
   (393/498) kilitlendi, yüksekliği container birimleriyle. **Pixel 5 görüntüleri piksel piksel aynı.**
   Sahibinin tableti yatayda tarayıcı çubuğuyla **1280×650** — hata yalnız o boyda belirgindi.
5. **Araçlar:** `arac_yeni_tur.js --tablet` (`f6db231`, 800×1280, tam sayfa) ve **`--cihaz`**
   (`c05c12c`, `kaynak/arac_cihaz.js`): oyun bir kez oynanır, seçilen her anda 19 ekran boyunda
   görüntü + ölçüm, `YENI_UI/cihaz/` altında karşılaştırma sayfaları ve aday bayraklar.
   Düzeltmelerden önceki derlemeye karşı koşuldu: Lâl/Defne/Müjgan/Gülsüm/Rıza boy sapmasını ve
   tablet arka plan kesimini cihaz cihaz yakaladı.
6. **Yatay telefon** (`d42dc87`): araç sahnenin ~170 px'e indiğini buldu; sahibi üç seçenekten
   **"Telefonu dikey çevir" uyarısını** seçti (`body::before`, alçak + yatay + dokunmatik ekran).

### Sahibinin kararları (bu oturum)
- **Cihaza ayrı ayar yok** — ARAYUZ-7.
- **Yatay telefon** — ARAYUZ-8.
- **Yatay tablet / geniş ekran** — ARAYUZ-4.
- Sahibi değişikliği görmek için adrese `?v=N` ekliyor (önbellek); son verilen `?v=30`.

### Bundan sonra dikkat
- **Yeni vaka / yeni görsel / düzen değişikliğinden sonra** `node arac_yeni_tur.js 0 ortu dogru --cihaz`
  (~3–5 dk). Güncel derlemede tek bayrak: 1280×650 seçim ekranında arka planın ~%51'i (göze batmıyor). *(Kural: KOD-30)*
- Yeni konuk boyu (`boy`) ayarlanırken artık her ekranda telefondaki oran geçerli — telefonda bak yeter,
  ama `--cihaz` boy sapmasını yine sınar. *(Kural: GOMME-13)*
- **arac_yeni_tur.js (yeni oyun turu)** — KOD-27.
- Gözlenen, dokunulmayan: `arac_yeni_tur.js 0 defne dogru` "bu yolda doğru sonucu verecek seçim yok"
  der (Vaka 2 notundaki bilinen durum, aşağıda).

---

## 0000. VAKA 2 — DEVİR (11 Ekim 2026) — ARŞİV (Vaka 2 dondu; güncel durum en üstte)

**Durum tek cümle:** Vaka 2'nin hikâyesi dondu (Onay 2 tamam); **adım 9–10 sürüyor** — sahibi
ChatGPT'de **Sohbet 1'i (Peri, G1–G13)** üretiyor, bitince 13 görseli **tek seferde** bu pencereye
gönderecek. Bu pencerenin işi: görselleri değerlendirmek, işlemek, oyuna gömmek ve Vaka 2'yi
sona (adım 14) götürmek. Süre tablosu: `sablon/vakalar/vaka2_baslangic.md` §1. **Adım 9'un başlangıcı = sahibinin bu
pencereye İLK MESAJI verdiği an** (sahibinin kararı): o saati (TSİ, `TZ=Europe/Istanbul date`)
hemen tabloya yaz; öncesi ara, toplama girmez. **Üretim süresi de ölçülür:** §1'deki sohbet
tablosuna her sohbetin üretim başladı / üretim bitti / işleme bitti saatini yaz (sahibi "Sohbet N'e
başlıyorum" der, görselleri gönderir; ChatGPT dosya adındaki saatlerle karşılaştır). Sahibi "ara"
demedikçe sohbetler arası boşluk çalışma süresidir.

### Okuma sırası
1. `CLAUDE.md` · 2. **bu bölüm** · 3. `sablon/vakalar/vaka2_baslangic.md` (§2 Vaka 1 dersleri,
§4 görselli tur denetimi, §5 çalışma biçimi) · 4. `sablon/7_uretim_sureci.md` → **Hızlandırma
kuralları** · 5. `arsiv/sablon/5_gorsel_sistemi.md` E–F (kontrol listesi, kesim) · 6. `sablon/vakalar/vaka2_gorsel.md`
(59 görselin listesi, promptlar, sohbet sırası) · 7. gerekirse `vaka1_gorsel_devir.md` §5–6 (elle iş tarifleri, saç halesi).

### Sahibinin iş sayfası
Görsel iş listesi (59 prompt, kopyala/indir/Yapıldı): https://claude.ai/artifact/DhL2uDY7LHzMLqo8FQ5fXQ
Üreticisi `sablon/vakalar/vaka2_sayfa/uret.py`. Sohbet sırası (iş sayfası): 1 Peri (G1–13) · 2 Cengo (G14–18) ·
3 Müjgan (G19–21) · 4 Defne (G22–25) · 5 Lâl (G26–28) · 6 Tolga (G29–30) · tekli konuklar
(G31–34, her biri ayrı) · 7 Atölye (G35–37, G44) · 8 Otel (G40–42) · 9 Terzi (G43, G45) · Sokak (G38) ·
Salon (G39) · kareler en son (G46–59, her biri ayrı sohbet).

### Paket gelince ne yapılır (her sohbet için aynı)
Sahibi dosyaları **ChatGPT'nin verdiği adla** gönderir ve "Sohbet 1, G1–G13" yazar.
```
mkdir -p <scratchpad>/paket_s1 && (dosyaları oraya koy)
cd kaynak
node arac_paket.js <scratchpad>/paket_s1 --vaka 2 --sira G1-G13          # ÖNİZLEME, projeye dokunmaz
```
1. Konsoldaki `G1 ← dosya adı` eşleşmesine ve **temas sayfasına** (`kaynak/YENI_UI/paket_paket_s1.png`)
   bak: sıra doğru mu (her kartın ifadesi `vaka2_gorsel.md`'deki satırla tutuyor mu)?
   - **Bilinmeyen:** yüklenen dosyaların adı korunuyor mu henüz görülmedi. Ad değişmişse araç
     "dosya tarihine göre dizildi" der → sırayı görselden tek tek doğrula; gerekirse dosyaları
     `G1.png…` diye adlandırıp `--sira`sız çalıştır.
2. Her görsele **kontrol listesi** (`arsiv/sablon/5_gorsel_sistemi.md` E): iki kol iki el / beşer parmak,
   kıyafet promptla tutuyor mu (kartın `bak` satırı), oran, **yazı/harf** (büyütüp), Nurcan.
   Peri "vakadaki en gösterişli kadın" (kural 15b) — konuk kadınlar onu geçmemeli. *(Kural: DENETIM-19, DENETIM-20, DENETIM-22, DENETIM-23, DENETIM-24, DENETIM-31, DENETIM-33, DENETIM-34)*
3. Kesim sorunları: zemine yakın renk silinirse (Peri'nin **beyaz masa örtüsü G10–13**, beyaz
   gömlekler) `--profil` ile değiştir. Dikkat: `cengo` profilinin çerçevesi Peri'ninkinden farklı;
   Peri'ye delik doldurmasız bir profil gerekirse `arac_kes.js` PROFILLER'e `peri` çerçeveli,
   `delik:false` bir profil ekle. El çerçeveden taşarsa `--genis G<n>`. *(Kural: GOMME-2)*
4. Sorunlu görsel → sahibine **tek listede** düzeltme promptu (o sohbette "şunu düzelt").
5. Hepsi iyi → aynı komut **`--yaz`** ile: yeni_gorsel/'e yazar, `gorseller.json` günceller,
   doğrulayıcı + iki derleme koşar, eski `index.html` md5 aynı mı bakar (`bc871463456171ae79f25847a2b962ad`).
6. **Elle:** saç halesi (yalnız baş kutusu; tarif `vaka1_gorsel_devir.md` §6), yeni konuğun
   **boyu** (`gorseller.json` → `boy`; araç boysuzları söyler; kadınlar ~0.76–0.82). *(Kural: GOMME-5, GOMME-13)*
7. Görselli tur: `node arac_yeni_tur.js 0 ortu dogru` (yollar: `ortu|vale|terzi|defne`,
   sonuç: `dogru|zayif|lal|tolga`) → `kaynak/YENI_UI/`. Satır satır §4 denetimi.
8. Sahibine **paketin oyundaki son hâlini tek seferde** göster. Commit + push `main`.

### ✅✅ 16 Ekim 20:10: VAKA 2 DONDU (adım 14)
Toplam ≈ 11 sa 06 dk (tablo: `sablon/vakalar/vaka2_baslangic.md` §1). 63 görsel (59 + Onay 3'te 4). Test aşaması
(sahibinin isteği, 16 Eki 20:20): "Baştan başla" penceresinde **her vakaya düğme** ("Vaka N · Başlık (test)",
Vaka 1 dahil, açılış atlanır) — `VN_VAKA_ATLA = true`. Yeni vaka eklenince düğmesi kendiliğinden çıkar.
**Yayından önce `false` yapılır.** **Sıradaki iş: Vaka 3** — sahibi "Vaka 3'e başla" deyince `sablon/vakalar/vaka3_baslangic.md`. *(Kural: ARAYUZ-37)*

### ✅ 16 Ekim 19:31: Onay 3 sürüyor — sahibinin ilk notu uygulandı
Sahibi: "yazıda bahsedilen kişiler görünmüyor" → kural (ZORUNLU, `7_uretim_sureci.md`), `--hepsi` aday listesi,
dört yeni görsel üretilip gömüldü: K33 son prova (4 açılış), K34 herkes Defne'ye dönüyor (7 satır), K35 atölye
kapısında kumaşçının adamı, `lal.kilif` (kapanışta "Bunu giy"). Gülsüm/Bülent/Defne/Tolga tanıtım satırında
`gir`. ChatGPT en çok 5 referans alıyor (kural `arsiv/sablon/5_gorsel_sistemi.md` D-2). Sahibinin kararı (16 Eki): Defne itirafında
Peri'nin sinirli yüzü ve G2–G7'deki tutam **kalıyor**. Sırada: sahibinin Onay 3'teki öbür notları. *(Kural: SATIR-20)*

### ✅ 16 Ekim 17:40: adım 11 bitti — sırada Onay 3 (sahibi görsellere bakar)
`arac_yeni_tur.js --hepsi` her satırı `YENI_UI/satir/`'a görüntüler + `dokum.txt`. Bütün yollar ve dört karar koşuldu,
bağ düşük (karar 3) soğuk kapanış da. Düzeltilen: kapıdaki konuk anlatı satırında görünür (Müjgan, Lâl ×2), Saadet
gidince K20 kalkar, "Kısası da yakışmazdı" karşısında Cengo, K31'de etiket koridor (A5b), Tolga G30 eli
(`gorseller.json → sola`). `defne dogru` yolunun olmaması bilerek (Defne yolu çözmeyen yol, form §7).
Sahibine sorulan, karar bekleyen: kumaşçının adamı hiç görünmüyor; Lâl'in elbise kılıfı görünmüyor; Defne'nin
itirafında Peri'nin yüzü sinirli kalıyor (kremalı sette `normal` yok); G2–G7 yüze düşen tutam.

### ✅ 16 Ekim 16:47: K23 gömüldü — 59/59, adım 9–10 bitti
Sahibi K23'ü hem Grok'ta hem ChatGPT'de üretti; ChatGPT'ninki seçildi (buzdolabı levhaları elle silindi).
`yer_tutucu` boş. **Sırada adım 11: görselli tur, bütün yollar + `--cihaz`** (aşağıdaki notlar hâlâ geçerli:
Tolga G30'un eli, `defne dogru` yolu yok).

### ⏸ Ara (11 Eki 15:55) — eski not
Gömülü: G1–G49, G51–G59 (58/59). G13 Gemini'de üretildi (12 Eki). **Bekleyen yalnız K23** (G50;
ChatGPT reddetti) — Grok'ta orijinal promptla.
Grok da reddederse sahibine sor, kendiliğinden yumuşatma. İki görsel gelince → **adım 11 görselli tur (bütün yollar)** → Onay 3. Sahibi başladığını haber verince
saati `vaka2_baslangic.md` §1'e yaz. Adım 11'de bakılacaklar: Tolga G30'un eli ekran dışında;
`arac_yeni_tur.js 0 defne dogru` yolu yok. *(Kural: ISTEM-25)*

**16 Ekim notu:** K23'ün Grok denemesi 12 Ekim'den beri kayda geçmedi — yeni pencere **ilk iş sahibine
sorsun** (denendi mi, görsel var mı). 12 Ekim'deki LoRA / Forge (yerel üretim) işi Vaka 2'nin yolu
DEĞİL, ayrı bir deneme; durumu `sablon/lora_plani.md`'de (eller çözülmedi, sırada ControlNet). Vaka 2
süresine girmez. 16 Ekim cihaz düzeni oturumu da girmez (bkz. en üst bölüm). Adım 11 turunda
`--cihaz` da koşulsun (CLAUDE.md).

### Sohbet 1 (Peri, G1–G13) — gömüldü (11 Eki 10:00)
Kullanılan komut: `node arac_paket.js <paket> --vaka 2 --profil G8=peri_beyaz,…,G13=peri_beyaz --genis G3,G8 --yaz`
(dosyalar sahibinden `G1.png…` adıyla geldi, `--sira`sız). Öğrenilenler — sonraki paketler için:
- **G1 boydan (ayakkabıya kadar) geldi**; öbürleri uyluk ortasından. Ölçek 1.58 kat küçüktü → G1 elle
  kırpılıp 1122×1402'ye büyütüldü (baş tepesi/etek ucu aralığı G2–G7 ile eşlendi). Temel görselin
  kadrajı tutmazsa önce bunu ölç: baş tepesi–etek ucu aralığı setle aynı mı?
- **`peri_beyaz` profili** (`arac_kes.js`): beyaz krema ve masa örtüsü `peri` profilinde zeminle
  birlikte siliniyordu (kenar tol 28, hale tol 60). Yeni profil: kenar 8, hale 20, delik tol 5, zemin
  rengi kenardan 40 px içeriden okunur (bu üreticinin kenar sütunları ~5 birim açık; dar tolde
  zemini parça parça bırakıyordu). Beyaz giysili her Peri setinde bunu kullan.
- **Krema rengi zemine ~6 birim uzak** → renkle genel hale temizliği kremayı yer. G10–13'te topuz
  altı / boyun yanındaki zemin cebi yalnız küçük bir kutuda (sprite x 235–345, y 88–170) silindi;
  yeni G9'da el–yüz arası ve ense arkası ayrı kutularla.
- **Grok çıktısı** 912×1136 geldi; araç 1122×1402'ye büyüttü, ölçek ve parlaklık setle tuttu.
- **Çorap bandı (sahibinin kararı: kaldır).** İlk G8–G13'te çorabın üst bandı görünüyordu (bazısında
  tek, G9'da iki bacak). G8–G12 "iki bacakta KÜLOTLU çorap, bant hiçbir yerde görünmesin" promptuyla
  yeniden üretildi (Grok, 912×1136) ve gömüldü. Otomatik rötuş denendi, olmadı (bant etek ucuna
  yapışık, krema üstünden geçiyor; maske gölgeyi de bant sanıyor) — bu yola dönme. *(Kural: ISTEM-38)*
- ⚠️ **AÇIK: G13 (`peri.ortulu.utanmis`) yeniden üretilemedi** (ChatGPT yapmıyor, Grok limiti doldu).
  Geçici: `gorseller.json` → `takma` ile G12'nin (`peri.ortulu.sasirmis`) karesi görünüyor; bantlı eski
  sprite silindi. Sahibi G13'ü getirince: `arac_paket.js <klasör> --vaka 2 --profil G13=peri_beyaz --yaz`,
  sonra `takma`'daki satırı sil, boyun cebini temizle (aşağıdaki kutu).
- Hâlâ sorulmadı (beğeni): G2–G7'de yüze düşen tutam ("tek tutam bile düşmüyor" denmişti).

### Sohbet 2 (Cengo, G14–G18) — gömüldü (11 Eki 11:08)
`node arac_paket.js <paket> --vaka 2 --profil G14=cengo_beyaz,…,G18=cengo_beyaz --yaz`. Yeni profil
**`cengo_beyaz`** (`arac_kes.js`): yaka ucu zemine değince `cengo` (kenar 28) onu yiyordu; kenar 10,
hale 25, zemin 40 px içeriden. Saç halesi (üstte açık bej kıvrımlar): baş kutusunda (sprite y 0–115)
zemine <38 uzak opak pikseller silindi — koyu saçta güvenli; açık saçlı karakterde yapma.

### Sohbet 3 (Müjgan, G19–G21) — gömüldü (11 Eki 11:23)
G19 bir kez düzeltildi (saç platin değildi; metin "platin saçlı" diyor). Yeni profil **`konuk_sag`**:
`arac_kes.js` zemin rengini satırın SOL kenarından okuyor; el sol kenara uzanınca o satırda zemin
yerine ten okunuyor ve elin hizasında ince bir zemin çizgisi kalıyordu (G21). `refSag` ile sağdan
okunur. El SAĞ kenara uzanırsa tersini düşün. Platin saçın kenarı biraz tırtıklı — kabul edildi.
Boy: `mujgan` 0.82.

### Sohbet 4 (Defne, G22–G25) — gömüldü (11 Eki 11:38)
Varsayılan `konuk` profili beyaz gömleği ve bej pantolonu temiz kesti. Koyu kıvırcık saçta bej hale:
koyu saça komşu, zemine <30 uzak opak pikseller silindi (boyun altında yalnız dış kenar). **Ten
çevresi korunmalı** — korumasız ilk denemede G24'ün göz akı (zemine yakın, kirpiğe komşu) da gitti.
Boy: `defne` 0.80. Not: `arac_yeni_tur.js 0 defne dogru` yolu yok ("dogru sonucu verecek seçim
yok"); `defne zayif` çalışıyor.

### Sohbet 5 (Lâl, G26–G28) — gömüldü (11 Eki 12:13)
Üretici gözlüğün sapına (menteşe yanı) her seferinde marka yazısı benzeri bir iz koydu; düz siyah
yüzeyde, dikeyde koyu komşulardan medyanla dolduruldu (kaynak `ozgun/` scratchpad'de). Gözlük/kalem/saat
gibi markalı olabilen nesnelerde sapı ve kenarı büyütüp tara. G28 → `konuk_sag`. Boy `lal` 0.80. *(Kural: DENETIM-23)*

### Sohbet 6 (Tolga, G29–G30) — gömüldü (11 Eki 12:21)
Düzeltme yok; `konuk` profili temiz. Boy `tolga` 0.90. **Adım 11'de bak:** G30'un ("Ben mi canım?")
havadaki açık eli, sağ figür yuvasında ekranın sağ kenarından taşıyor — jest kayboluyor. Çare
`genis` listesi ya da yuva kaydırma (arayüz işi), görsel değil.

### Tekli konuklar (G31–G34) — gömüldü (11 Eki 12:32)
Sahibi dört görseli tek mesajda gönderdi; 3. ve 4. sırası tablonun tersiydi — **numarayı mesaj
sırasından değil görselden doğrula**. Yeni profil **`konuk_beyaz`** (beyaz gömlek: varsayılan
`konuk`un delik doldurması Bülent ve Sarkis'in gömleğini delik delik yiyordu). Saadet'in kızıl saçı
`hale_koyu`nun ten korumasına takıldı (kızıl = ten rengi); baş bölgesinde (y<170) yalnız saydama
komşu, zemine <32 uzak pikseller 8 tur aşındırıldı. Mezuralarda çentik/rakam benzeri işaretler var;
mezuranın doğası, oyun boyutunda okunmuyor — kabul. *(Kural: GOMME-5, GOMME-6, GOMME-2)*

### Sohbet 7 (Atölye) — gömüldü (11 Eki 12:46)
G35–G37 (A15–A17) gömüldü, temiz. **G44 (D6) düzeltilip gömüldü (12:49):** ilk hâlinde örtüyü kaldıran el siyah uzun kollu ve
kolunda toplu iğneler — Lâl'in kıyafetini çağrıştırıyor; oysa satır Gülsüm'ün ("Sabah geldim…
Kaldırdım: çıplak", ipucu gulsum). Düzeltme: dolgun çıplak kol, kısa kollu siyah tişört, gri önlük (Gülsüm).

### Sohbet 8 (Otel, G40–G42) — gömüldü (11 Eki 13:22)
G40: pasta dört katlıydı (metin "beş katlı") → düzeltildi. G42: buzdolabının üstünde 3–4 küçük marka
levhası vardı; düz çelik yüzey, satır satır yatay ara değerle silindi (kaynak `ozgun/G42.png`). Mutfak,
araç, cihaz gibi markalı olabilen nesnelerde levha/rozet ara.

### Kareler — ders (K19, 11 Eki)
Kare promptu birden çok kişi sayınca üretici kenardaki kişiyi düşürebiliyor (K19'da Cengo yoktu).
**K23 (G50) ertelendi (11 Eki 14:14):** ChatGPT reddetti. Sahibi yarın **Grok**'ta deneyecek — **ORİJİNAL promptla** (sahibinin kararı: yumuşatılmış
prompt istenmiyor; Grok da reddederse o zaman düşünülür). Yedek yumuşatılmış prompt (yalnız gerekirse): "komik bir an, çizgi film tonu", kamera YANDAN göğüs hizası, Peri pastanın alt katına
oturmuş, dizler bükülü, ayaklar kenardan sarkıyor; "seksi / bacaklar havada / etek" kelimeleri YOK.
Ref: G42 (mutfak) + G8 (kremalı Peri). Reddedilen karelerde bu kelimeleri çıkarıp açıyı yandan al.
Saklanma/görme içeren karede **kim kimi görüyor** geometrisini kur (K20: kamera masanın arkasında, ön panel kapalı → seyirci Peri'yi görür, Saadet görmez).
Her karede **metindeki kare satırını** (`vaka2_diyalog.md` → `{kare: Kn}`) aç, adı geçen herkes var mı say. *(Kural: ISTEM-25, ISTEM-35, ISTEM-36)*

### Sonra
- Bütün sohbetler bitince → adım 11 (görselli tur, bütün yollar) → **Onay 3** (sahibi yalnız
  görsellere bakar) → düzeltmeler → **adım 14 Vaka donar**. Süre tablosunu doldur, **toplamı
  hesapla** (aralar ve "sayılmaz" işler hariç) — sahibi bununla vaka başına süreyi tahmin edecek
  (önceki tahmin: 7–10 saat).
- **"Vaka N'den başla" test düğmeleri (GEÇİCİ)** — ARAYUZ-37.
- Vaka 3: `sablon/vakalar/vaka3_baslangic.md` hazır (iki yeni kural: **bulanık replik taraması**
  Onay 2'den önce, **toplu görsel işleme**). Sahibi "Vaka 3'e başla" deyince başlar.

### Bu oturumda alınan kararlar (sahibinin)
- **Yalnız satırların istediği ifade ve poz üretilir** — SATIR-35.
- **İfade ızgarası yok** — ISTEM-54.
- **Ücretli üretim (API) yok** — SUREC-31.
- **Her vakada Peri ve Cengo yeni kıyafet** — KAR-22.
- **Paket aracı ve toplu işleme** — GOMME-6.
- `arac_paket.js` yazımı ve G1 hazırlığı Vaka 2 süresine **sayılmaz**.
- Platform/tür sohbeti yapıldı (Choices benzeri platform, gazeteci/avukat gibi türler) — karar yok, iş yok.

---

## 000. VAKA 2 — EN GÜNCEL DURUM (10 Ekim 2026)

- **10 Ekim akşam: Onay 2 tamam, hikâye dondu.** 22 metin notu uygulandı (hepsi diyalogda), soğuk
  kapanış belirginleşti (+K32). **Adım 8 bitti:** 59 görsel, promptlar `sablon/vakalar/vaka2_gorsel.md`,
  numaralı referanslar `sablon/vakalar/vaka2_referans/`. **Sırada: sahibi görselleri üretiyor; gelen
  her görsel → kontrol, kesim (`arac_kes.js`), göm, `gorseller.json` yer_tutucu'dan çıkar, tur.**
  Geçici "Vaka 2'den başla" düğmesi açık (`VN_VAKA_ATLA`), yayından önce kapanacak.
  **19:44'te ara verildi.** Yeniden başlanınca süre tablosuna (`vaka2_baslangic.md` §1) başlangıç saati yazılır.

- **10 Ekim akşam: adım 1–5 bitti.** Form Onay 1 aldı (`vaka2_form.md`; kadın karakterler en çekici
  hâlde). Diyalog `vaka2_diyalog.md`, veri `yeni/game_data.json` V2, künye yazıldı. Araçlar Vaka 2'ye
  açıldı: Cengo kıyafet seti (`cset`), görseli olmayan arka plan/kare gri kutu, tur
  (`node arac_yeni_tur.js 0 ortu dogru`), `test_yeni_v2.js`. **Sırada: Onay 2 — sahibi görselsiz oynar.**
  Süre tablosu: `sablon/vakalar/vaka2_baslangic.md` §1.

- **Vaka 1 bitti** (görseller, Onay 3 notları, künye). Kalıp oldu.
- **Sıradaki iş: Vaka 2.** Yeni pencerede önce **`sablon/vakalar/vaka2_baslangic.md`** oku:
  okuma sırası, süre ölçüm tablosu, Vaka 1'de zamanın nereye gittiği ve nasıl önleneceği,
  adım adım yapılacaklar, görselli tur denetimi.
- Sahibi Vaka 2'nin süresini ölçüyor: "Vaka 2'ye başla" dediği an başlangıç.

---

## 00. ŞABLON VE VAKA 1 — EN GÜNCEL DURUM (8 Ekim 2026)

> Yeni oyun artık **`sablon/`** klasöründeki yapım şablonuyla üretiliyor (7 parça + `vakalar/`).
> Aşağıdaki §0 şablondan önceki durumdur; Vaka 1 verisi forma göre **yeniden yapılacak.**

- **Şablon dondu.** Vaka 1 formu (`sablon/vakalar/vaka1_form.md`) **Onay 1 aldı.**
- **Motor işleri bitti (8 Ekim):** `kaynak/motor_yeni.js` (Kim yaptı?, ücret sonda, kayıt),
  `yeni_arayuz.js` (Kim yaptı? ekranı → yüzleşme → kovalamaca → karar; kapanışta `bag` satırları;
  Cengo göstergesi yok), doğrulayıcı K17/K18/K19, `test_yeni_kimyapti.js`. Veri yeni düzene
  taşındı ama **metin hâlâ eski**: giriş/konuşma "yarın getiririm / peşin" diyor, karar
  sonuçlarında "ücretin tamamı geldi" ve tohum cümleleri duruyor, yüzleşmeler geçici, ipuçları
  formdaki 5'e değil eski 7'ye göre. Bunlar diyalog adımının işi.
- **Diyalog yazıldı (8 Ekim):** `sablon/vakalar/vaka1_diyalog.md` tek kaynak; `arac_diyalog.js`
  veriye yazar. 5 ipucu / 4 hak, bedava yok; Kemal figürsüz (ses). Altı yol turda temiz.
- **Onay 2 TAMAM (9 Ekim): hikâye dondu.** Sahibinin görselsiz test notlarıyla yapılanlar —
  kural 21c, kural 22a (kısa sonuç, kasaya giden, Cengo'nun tavrı, kesinti sebebi), gri yer
  tutucu, iki adımlı Kim yaptı?, Dosya çözüldü ekranı, satırdan sürdürme, Sahneyi geç onarımı.
- **Görsel işi yeni pencerede: önce `sablon/vakalar/vaka1_gorsel_devir.md` oku.**
- **9 Ekim: Vaka 1'in 11 görseli oyunda** (figürler G1–G6, kareler K15–K18, detay D4). Sırada Onay 3.
- **Sıradaki iş: adım 8, görseller.** Liste ve 11 prompt: `sablon/vakalar/vaka1_gorsel.md`
  (numaralı referanslarla sahibine gönderildi). Görsel geldikçe: kontrol (dosyanın sonu),
  figürse `arac_kes.js`, göm, `gorseller.json` → `yer_tutucu`'dan çıkar, tur. Sonra Onay 3.
- Tur: `node arac_yeni_tur.js [karar] [set|dukkan] [dogru|zayif|kemal|tuba]`.
- **Sahibiyle çalışma biçimi** — SUREC-34.

---

## 0. YENİ OYUN — EN GÜNCEL DURUM (7 Ekim 2026)

> Aşağıdaki §1 ve sonrası **eski oyunun** (dokuz vaka, `index.html`) 23 Eylül durumudur;
> eski oyun o günden beri değişmedi. Şu an üzerinde çalışılan **yeni oyun** (Peri & Cengo,
> Mavi Ay tonu). Kalıcı bilgi `CLAUDE.md` + `kaynak/yeni/OKUBENI.md`'de.

| | |
|---|---|
| Kaynak metin | `YENI_VAKA_1.md` (açılış + Vaka 1), `arsiv/kaynak/YENI_OYUN_SEZON.md` (sezon kuralları), `arsiv/kaynak/YENI_OYUN_TON.md` |
| Veri | `kaynak/yeni/` — `node dogrulayici.js yeni` PASS (3 uyarı: K8 ×2, K9) |
| Sayfa | `node build_html.js yeni` → `yeni/index.html` (yayında `…/paravan/yeni/`), tema yeni, batma uyarısı yok |
| Görsel | Vaka 1: **49/49** (`YENI_OYUN_GORSEL_PROMPTLARI.md`, son bölümler kovalamaca K10–K12) |
| Test | 24/24 (+ test_bozuk); `arac_yeni_tur.js` iki yolu da temiz oynuyor |

**Son yapılanlar:** konuşma ekranı oyunda; bütün ekranlar yeni temada; kovalamaca dört
kareye çıktı (simit → Peri çarşafta → balık kasası → yakalama); sezon kuralları
"Peri'nin felaketi" ve "Kovalamaca".

**Sahibine açık sorular:**
- **K8 uyarısı:** `sete_gotur` iki kararı hem para hem bağda geçiyor (`yeni/OKUBENI.md`).
- **Künye (Kişiler paneli) boş** — metinleri sahibinin onayıyla yazılacak.
- Ruh hâli görseli / istatistik paneli yeni sayfada yok (eski açık sorular).
- Cengo'nun "sinirli" sprite'ı yok (normal'e takma).

**Sıradaki iş:** Vaka 2'yi kâğıt üstünde yazmak (`arsiv/kaynak/YENI_OYUN_SEZON.md` sırası); kovalamacayı
karardan önceki doruğa koymak önerildi.

**Duran kurallar (sahibinin):** doğrudan `main`; her prompta referans resimleri numaralı
ve aynı mesajda; mantolu Peri'nin altında siyah kalem etek, ayakkabıları kırmızı stiletto;
Peri'nin dekoltesi asla azaltılmaz; yan karakterlere ana karakter referans verilmez; yeni
kanon eklemeden önce sor. *(Kural: ISTEM-12, ISTEM-15, ISTEM-20, ISTEM-21)*

---

## 1. NEREDE DURUYORUZ

Her şey **`main`**'de ve push edilmiş; çalışma ağacı temiz. Son commit'in hash'i burada TUTULMUYOR — kendine işaret eden bir hash `--amend`'de anında yanlışlanıyor (bu nota bir kez öyle yazıldı). `git log --oneline -5` doğrusunu söyler.

| | |
|---|---|
| Doğrulayıcı | **PASS (5 uyarı)** — 14 kural |
| Test | **22/22** (+ `test_bozuk.js`, çıkış 0, gösteri betiği) |
| Görsel | **63/63** gömülü |
| Tarayıcı turu | dokuz vakayı da oynuyor, hata yok |
| İçerik | 9 vaka · 48 ipucu · 67 olgu · 40 karar |

**Cache uyarısı** — KOD-34.

---

## 2. BU OTURUMDA NE OLDU (33 commit)

Oturum "akışta çelişki var mı" sorusuyla başladı ve **sistematik bir metin
denetimine** dönüştü. **Dokuz vakanın dokuzu da** (V1–V6 omurga, YAN-A/B/C yan)
taze göz incelemesinden geçirildi ve düzeltildi. **Metin incelemesi bitti.**

### Yöntem — tekrar kurulabilir

1. `node arac_okuma.js V3 > /tmp/v3.txt` — vakanın tam dökümü
2. `arsiv/kaynak/inceleme_brief_v3.md` — ChatGPT'ye brief (format sözlüğü + sözleşmeler
   + o vakaya özgü uyarılar + önceki turun karnesi)
3. Rapor gelince **her maddeyi veriye/motora karşı doğrula**, sonra ayıkla
4. Geçerli olanları uygula, geçmeyenlerin gerekçesini bir sonraki brief'e yaz

Altı brief `kaynak/inceleme_brief_v1..v6.md` olarak duruyor. **Yan vakalar için
aynı kalıbı kullan.**

### Tur tur bilanço

| tur | uygulanan | yanlış çıkan |
|---|---|---|
| V1 | 3 | 3 *(ikisi benim brief hatam: prolog verilmemişti, finans kuralı fazla geniş yazılmıştı)* |
| V2 | 5 | 0 |
| V3 | 5 | 3 |
| V4 | 7 | 1 |
| V5 | 6 + **kanıt eklendi** | 1 |
| V6 | 4 | 2 *(biri `arac_okuma`'nın basım hatası)* |
| YAN-A/B/C *(tek tur)* | 14 | **0** |

Yan tur üçü birden okundu: `OKUBENI` YAN-A ile YAN-B'yi *"birbirinin aynası"*
diye tanımlıyor (biri nefes aldırır, öteki hiçbir seçeneğinde para kazandırmaz) —
ayrı turlarda o karşılaştırma kaybolurdu. **Dokuz turun içinde yanlış alarmsız
tek tur bu oldu.**

Yan turun iki asıl bulgusu:

- **YAN-A'da olgu, ipucundan fazlasını söylüyordu** — V3/`tarif_yara`'nın kardeşi.
  Cengo'nun tek cümlesi *"onun yerine içeri girdim"*i kanıtlıyor, *"suç onundu"*yu
  değil. Olgu metni / çıkarım başlığı / ipucu metası cümleye indirildi; **kimlikler
  değişmedi**, o yüzden kapı, tohum ve test etkilenmedi.
- **YAN-C/`isi_reddet` "Temiz kaldın" diyordu** ve karar gerçekten `ruh=temiz`'di —
  motorun iç sınıflaması kelimesi kelimesine ekrana sızmıştı.

Aynı olgunun künye yüzeyinde ikinci bir aşım çıktı, raporda yoktu: *"sevdiği
kadın"* / *"eski sevgilisi"*. **Yazar gerçeğinde bile yok** (`truth`'ta Sevil'in
geliş sebebi "sırrı bilen tek güvenilir kişi"). Sezon boyu kovalanan "sevgili"
fazla söylemesinin son yuvasıydı; ikisi de kaldırıldı.

### Kanona eklenen tek şey (sahibinin onayıyla)

**V5'e Cavit'i cinayete bağlayan kanıt.** Vakanın adı "Cavit'in maskesi düşüyor"du
ama düşüren kanıt yoktu: eski dava dosyası yalnız **kaldıracı** gösteriyordu.
Sahibi üç şekilden **B**'yi (sokak yolu) seçti.

Yeni ipucu `cengo_mahalle_donus` (**bedelsiz**, needs `ilyas_mahkum`): Cengo
mahalleye dönüyor, kahvede biri hatırlıyor — ölümden bir hafta önce İlyas *"bir iş
var, tahsilat değil; onu yapınca eski defter kapanıyor"* demiş. Yeni olgu
`ilyas_son_is`. `cavit_azmettiren` artık üç olgunun kesişiminden doğuyor.

**Bağladığı kanon:** İlyas'ın ölümden bir hafta önce kahvede konuştuğu artık
sabit. Ekonomi korundu (adım bedelsiz, `tam_resim` yine aynı 5 ödemeyle geliyor).

### Sezon boyu yapılan iki büyük geri çekme

**"Evde ağır" kaldırıldı (V4).** İfade üç yerde geçiyordu ve hiçbiri öncesini
kurmuyordu — dahası `kaya_cevre` tam tersini söylüyor (*"iyi kalpli, sessiz,
kimseye yük olmayan"*). Boşluk değil çelişkiydi. Sahibi kurmak yerine kaldırmayı
seçti; kurmak Ceyda'nın "mağdur mu" okumasını güçlendirirdi.

**"Sevgili" yedi yüzeyde "gizlice yakın" oldu (V5+V6).** Perde arkasındaki giriş
gizli yakınlık gösteriyor, sevgililiği kanıtlamıyor.
**ÇİZGİ ŞURADA VE SEBEBİ ÖNEMLİ:** V6'daki `kaya_bilmiyordu` olgusu hâlâ
*"aldatıldığını"* diyor ve **kalacak** — o olgu `kaya_izi`'nden geliyor, o da
Kaya'nın kendi el yazısını getiriyor (*"karısıyla aralarının açıldığını görmüş,
sebebini bulamamış"*). Gözlem + kocanın kendi kalemi = hak edilmiş adlandırma.

### Araçlara eklenen beş kör nokta

`arac_akis_denetim.js` yeni yazıldı (40 kararın bütün yüzeyleri yan yana) ve
`arac_okuma.js` yeni yazıldı (bir vakayı baştan sona okunur hâlde). İkisi de
kullanıldıkça kör noktaları çıktı:

| kör nokta | sonucu |
|---|---|
| Cengo ekranda susarken defterde konuşuyor | V2/`kuru_rapor` çelişkisi yakalandı |
| `meta` koşullu varyant olabiliyor | üç varyant `[object Object]` basıyordu |
| ipucu `ad`'ı da varyant olabiliyor | iki başlık `[object Object]` |
| prolog basılmıyordu | inceleme "açılış Peri'yi kurmuyor" dedi, yanlıştı |
| `DEĞİL` parantezsiz basılıyordu | inceleme yanlış bir **P0** bildirdi |
| sessizlik kalıbı fazla harfiydi + atıf cümle sınırına takılıyordu | YAN-A/`cengoya_birak` çelişkisi kaçmıştı |
| `HUKUM` yalnız "en adil"i tanıyordu | YAN-B "en pahalı, **en dürüst** hali" göremedi |
| ruh hâli etiketi hiç taranmıyordu | YAN-C "Temiz kaldın" göremedi |

Son üçü düzeltildi ve negatif sınandı (eski metinler geçici geri konunca araç
yakaladı). Türkçe tuzağının yeni bir yüzü de burada çıktı: **JS'in `\b` sınırı
"ğ"yi harf saymıyor**, yani `/\bsordu\b/` **"sorduğu"** ile eşleşiyor. Sınır
Türkçe harf kümesiyle elle kuruldu. *(Kural: KOD-13)*

### Yeni korumalar

**K14 (Tanımsız olgu)** — doğrulayıcının 14. kuralı. Ayrıntısı §3.2'de.

`test_yedek.js` — `game_data.json` ↔ `vaka2-6/yan_a-b` eşlemesi. Kural belgede
yazılıydı ama denetlenmiyordu: **yedi yedeğin yedisi de kaymıştı** (22–80 satır).
Hepsi yeniden üretildi. Negatif sınandı.

### CLAUDE.md'ye yazılan dört tuzak

kapıya boru sokma · doğrulayıcı testlerin içinde de çalışıyor · yedek dosya
senkronu · tarayıcı turunda `text=` seçicisi kullanma (+ tur "karar düğmesi yok"
derse önce motora sor)

---

## 3. AÇIK SORU YOK

Önceki iki soru sahibince **ikisi de "uygula"** diye cevaplandı (23 Eylül 2026).

### 3.1 · `boslugu_kabul` — silindi

V6/`eldekiler` bu adla bir olgu "açıyordu" ama olgunun hiçbir yerde gövdesi yoktu:
67 olgunun tek istisnası. Motor onu bilinen kümesine ekliyor, ekranda hiçbir şey
görünmüyordu — sessiz bir no-op.

`reveals`'tan silindi, metin yazılmadı. Gerekçe: olgu hiçbir çıkarımı beslemiyor,
hiçbir kapıyı açmıyor, hiçbir künye katmanını tetiklemiyordu — yazılsa bile oyunda
işi yoktu. Metin yazmak ayrıca kanona ekleme olurdu. **`eldekiler` artık `reveals: []`**
ve bu meşrudur: hiçbir şey açmayan, yalnız oyuncuya elindekini saydıran bir ipucu.
Motor ve doğrulayıcı her yerde `c.reveals || []` okuyor, boş dizi güvenli.

### 3.2 · K14 (Tanımsız olgu) — eklendi

`reveals`/`acilan` ile açılan her olgunun bir gövdesi olmalı: ya `vaka.facts`'te bir
metni, ya bir `knowledge.turetilen` karşılığı. Yoksa **hata** — uyarı değil, çünkü bu
bir tasarım kararı olamaz. *(Kural: KOD-65)*

Tuttuğu şey: `ilyas_yuzu` yerine `ilyas_yuz` yazmak. Eskiden doğrulayıcı geçerdi,
oyun çalışırdı, ipucu açılırdı ve olgu buharlaşırdı — ona bağlı çıkarım hiç doğmaz,
o çıkarıma bağlı karar hiç açılmaz, vakanın yarısı sessizce kapanırdı.

**`needs` bilerek denetlenmiyor:** bir ipucu önceki vakadan taşınan kalıcı bir olguyu
ya da bir tohumu isteyebilir; orada "bu vakada tanımlı değil" demek yanlış pozitif
üretirdi. `reveals`/`acilan` ise BEYANDIR — bu vakanın açtığını söyler. *(Kural: KOD-65)*

Negatif sınandı ve `test_bozuk.js`'e **TEST 8** olarak eklendi (tek harflik yazım
hatası → BLOCKED). Betik artık yedi senaryo basıyor.

---

## 4. SIRADAKİ İŞLER

### 🆕 YENİ OYUN — çerçeve kararları alındı (23 Eylül 2026)

Sahibi Mavi Ay (*Moonlighting*) tonunda, **İngilizce**, İstanbul'da geçen yeni bir oyun
yapmaya karar verdi. Kararların tamamı ve gerekçeleri: **`arsiv/kaynak/YENI_OYUN_CERCEVE.md`**.

Özet: sadece İngilizce (orijinal, çeviri değil) · İstanbul kalıyor · Steam birinci,
Android ikinci · ilk 2-3 vaka bedava, gerisi tek ödeme · reklam/elmas/abonelik yok ·
metin anahtarı sistemi kurulmayacak.

Motor, doğrulayıcı, araçlar ve yöntem aynen devralınıyor (~7.100 satır). Yeniden
yazılacak olan hikâye (~3.500 satır) ve iki yeni ekran: konuşma (atışma) ve sahnede
ipucu arama.

**Sıradaki iş: tek bir vakayı kâğıt üstünde baştan sona yazmak.** Kod yok.

**Mevcut Türkçe sezon elde duruyor** — yayınlanıp yayınlanmayacağına karar verilmedi.
Aşağıdaki maddeler onun açık işleri; yeni oyun onları geçersiz kılmıyor ama
önceliklendirme değişti.


### ✅ Dokuz vakanın metin incelemesi BİTTİ
Yan turda sorulan iki sert soruya cevap veriye uydu, **hiçbiri değişmedi:**
`isi_reddet` gerçek bir kaçış (kapısız, 0 ₺, batmak game-over değil —
`test_borc.js` dokuz vakada da sınıyor); 120.000 ₺ küçülmedi, baskı vakanın
fikri; YAN-B'nin bütün seçeneklerinin para kaybettirmesi ceza değil, aynanın
kendisi.

### 🔴 Ses — DEVIR'in eski notundaki "tek gerçek eksik"
`ses/` içindeki **5 dosya sentetik yer tutucu** (12 kHz bip). Sipariş metinleri
`ses_promptlari.md` BÖLÜM 2'de. Efekt müzik değil; Suno/Udio üretemez, metinden
efekt üreten araç ya da freesound gibi kütüphane gerekiyor. `test_ses.js` üç yeri
eşliyor (EFEKT tablosu, `efektCal` çağrıları, `ses/` klasörü).

### 🟡 İncelemelerden kalan, sahibinin karar vermediği
- **Ahlak cetveli.** Dokuz vakanın dokuzunda da vicdan düşerse para artıyor.
  Testten çıkan teşhis: bu bir gözden kaçma değil **zorunluluk** — aynı vicdan +
  farklı para = baskınlık, eksen ikiyse katı sıralama ters orantı demek. Kırmanın
  yolu rakam değil **üçüncü eksen**; o eksen veride var (`cavit_karsi_konum` gibi
  tohumlar) ama karar anında görünmüyor. İnceleme "karar kartında stratejik yön
  göster, sayılaştırma" öneriyor. V6'da dört karar zaten 0/0'da düzleşiyor.
- **Ceyda'nın üç "A mı B mi"si** (V5). Fikir sözleşme gereği doğru ama üçüncü
  tekrarda oyuncu yazarın elini görüyor. V6'da aynı belirsizlik kararın bedeline
  dönüştüğü için orada çalışıyor.
- **İki hüküm kalıbı**: *"Umarım doğru olanı yaptım"* (V2), *"Doğrusu buydu"* (V3).
  `arac_akis_denetim.js --bayrak` ikisini de bayrakla basıyor. Üçüncüsü
  (*"Haklıydın olmasan bile"*, YAN-B) yan turda onarıldı — bozuk Türkçeydi ve
  üstüne, Nadire'nin suçlamadığı kurulmuşken suçlama varmış gibi bir geçmiş
  yaratıyordu. Artık *"Beni suçlamasan bile"*.
- **"Peri'nin boğazı düğümlendi"** (V4) — oyuncuya ne hissedeceğini söylüyor.
- **`cengo_yoldas` yeniden üretimi** — PAKET 8 siparişi duruyor ama **gerek
  kalmadı**: kareler takas edilerek çözüldü. Sipariş kaydı tarihsel.

### 🟢 Eski açık işler (değişmedi)
- Paket 5 görselleri (4: kriz kutusu + sezon sonu) — slot veride açılmamış
- K10 kör noktası — doğrulayıcı yalnız varsayılan metin varyantını denetliyor
- Cengo satırı / anı defteri tekrarı — `gecistir`, `oyunu_surdur`
  (`cengoya_birak` yan turda kapandı: Cengo'ya atfedilen cümle defterden çıktı)

### ⚪ Sonraki faz
Android: Capacitor, görselleri base64'ten çıkarma, donanım geri tuşu,
erişilebilirlik, `arsiv/kaynak/final_tablo_plani.md`'deki sezon sonu istatistik tablosu.

---

## 5. SAHİBİYLE ÇALIŞMA BİÇİMİ

**Kısa konuş** — SUREC-34.

**"Senin fikrin nedir?" diye sorar** — SUREC-34.

**Kanona ekleme yapmadan önce onay al** — KAR-1.

**Taslak → oku → uygula** — SUREC-34.

**Sahibinin prozasına dokunma** — SUREC-34.

---

## 6. BU OTURUMDA ISIRAN DERSLER

**Önce motora sor, sonra inan** — KOD-25.

**Tuhaf görünen şey kasıtlı olabilir** — KOD-12.

**Kendi aracına da şüpheyle bak** — KOD-24, KOD-26.

**Geri çekme, ekleme kadar iş görür** — BILGI-22.

**Aynı kök, farklı yüzey** — BILGI-23.
