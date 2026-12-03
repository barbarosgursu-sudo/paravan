# V2 Parti 3b istemleri (detaylar D6, D7 → G57, G58; kareler K19–K35 → G59–G75; kart afişi → G76) — kalıp
# uretim/v5/uret_istem_parti3b.py (ISTEM-9, ISTEM-15, ISTEM-16, ISTEM-19, ISTEM-35, ISTEM-51). 3 Aralık 2026, Oğuz Bey'in bilgisayarı.
# Dekolteli resim referans verilmez (ISTEM-16): Peri yalnız baş kırpığı + kıyafet kartı. Çalıştır: python -I uret_istem_parti3b.py
import re, os, sys
V2 = os.path.dirname(os.path.abspath(__file__))
SR = open(os.path.join(V2, "satir_resim.md"), encoding="utf-8").read()


def satirlar(kod):
    m = re.search(r"^### KARE " + re.escape(kod) + r" \(\d+ satır\)\n(.*?)(?=^### |^## |\Z)", SR, re.S | re.M)
    if not m:
        sys.exit("satır yok: " + kod)
    return m.group(1).strip()


TARZ = ("Yarı gerçekçi dijital illüstrasyon, boyalı görsel roman karakter çizimi. Gerçek insan oranları, ama fotoğraf değil: "
        "belirgin, temiz kontur çizgileri, yumuşak boyalı gölgeler, sıcak ve canlı renkler. Animasyon filmi afişi ile modern "
        "çizgi roman arası bir tarz. Anime değil, çocuk çizgi filmi değil, fotoğraf değil.")
KARTLAR = ("Kart referansları YALNIZ kıyafetin kesimi, boyu ve rengi içindir; kartların çizim tarzını, ışığını, yüzünü ve pozunu "
           "ALMA. Bütün kişiler sıcak ışıklı, boyalı, ince konturlu aynı illüstrasyon tarzında.")
YAZI = "Görselde hiçbir yazı, harf, rakam, logo ya da etiket olmasın."
ORAN = "Görselin oranı TAM 3:4, dikey (1086×1448)."
PERI_CEK = "Çekicilik: en üst seviyede zarif ve seksi; dekolte, belin inceliği, kalçanın ve bacağın hattı korunur. Çıplaklık yok."
PERI_KOMIK = "Çekicilik: en üst seviyede seksi ve komik, ikisi aynı anda. Acı ya da aşağılanma yok. Çıplaklık yok."
PERI_EN = "Kadrajdaki en gösterişli, en çekici kadın Peri'dir: ışık en çok onun üstünde; öbür kadınlar Peri'yi gölgede bırakmıyor."
KALABALIK = "Yüzler üç çeyrek, gözler görünüyor; kimse kameraya bakmıyor. Her kişinin İKİ kolu, İKİ eli var."
KOMEDI = "Sahne aile dostu bir fiziksel komedi anıdır; kamera göz hizasında, alttan açı yok; müstehcen değil."
YALNIZ = "Sahnede yalnız yazılan nesneler var; başka eşya eklenmiyor."
SATIRBAS = "`arac_satir_resim.js` (3 Aralık 2026, V2 dört kapı yolu). Codex bu bölümü istem metnine katmaz."
AKSAM = ("Işık: AKŞAM; pencerede alacakaranlık, oda yarı karanlık; ışık yalnız masa lambasından gelir, sıcak sarı bir ışık havuzu "
         "ve uzun gölgeler; gündüz gibi aydınlık DEĞİL.")

# ---------------------------------------------------------------- referanslar (onaylı)
BURO_G = ("referanslar/buro_a6.png", "büro, gündüz (ortak A6; onaylı arka plan)")
BURO_A = ("referanslar/buro_a8.png", "büro, akşam (ortak A8; onaylı arka plan)")
KORIDOR = ("referanslar/buro_a5b.png", "büronun koridoru ve merdiveni, akşam (ortak A5b; onaylı arka plan)")
KAPI = ("../v6/referanslar/buro_koridor.jpg", "büronun kapısı (mekân sabiti KAR-25): kapı bunun AYNISI")
ATOLYE = ("onayli/G11.png", "Lâl'in atölyesi, salon (A15; onaylı)")
PROVA = ("onayli/G12.png", "atölyenin prova odası (A16; onaylı)")
SOKAK = ("onayli/G14.png", "Teşvikiye, atölyenin sokağı (A18; onaylı)")
BALO = ("onayli/G16.png", "otelin balo salonu, balon kemeri (A20; onaylı)")
BALO2 = ("onayli/G17.png", "balo salonu, ters açı: istifli sandalyeler, örtü yığını (A20b; onaylı)")
MUTFAK = ("onayli/G18.png", "otelin pasta mutfağı, beş katlı pasta (A21; onaylı)")
TERZI = ("onayli/G19.png", "Sarkis Usta'nın dükkânı, mankende kuyruğu sökülmüş gelinlik (A22; onaylı)")
PBAS = ("referanslar/peri_tayyor_bas.png", "Peri'nin başı (G20'nin baş kırpığı; G20 dekolteli, bütün hâli verilmez)")
PK = ("onayli/G1.png", "Peri'nin kıyafet kartı (zümrüt yeşili tayyör): YALNIZ kıyafetin kesimi, boyu ve rengi")
ORTU = ("onayli/G36.png", "Peri'nin örtülü hâli (onaylı G36): masa örtüsü ve kremalı saç bunun gibi")
CENGO = ("onayli/G21.png", "Cengo temel figürü (onaylı; yüz, saç, lacivert takım, bordo kravat, bileklik)")
MUJGAN = ("onayli/G22.png", "Müjgan Hanım'ın kıyafet kartı (yüz ve kıyafet)")
DEFNE = ("onayli/G23.png", "Defne'nin kıyafet kartı (yüz ve kıyafet)")
LAL = ("onayli/G24.png", "Lâl Hanım'ın kıyafet kartı (yüz ve kıyafet)")
GULSUM = ("onayli/G25.png", "Gülsüm'ün kıyafet kartı (kazak, kolluk, önlük)")
SAADET = ("onayli/G26.png", "Saadet Hanım'ın kıyafet kartı (yüz ve kıyafet)")
TOLGA = ("onayli/G27.png", "Tolga'nın kıyafet kartı (yüz ve kıyafet)")
SARKIS = ("onayli/G29.png", "Sarkis Usta'nın kıyafet kartı (yüz ve kıyafet)")
NEDIME = ("onayli/G56.png", "nedimenin kıyafet kartı (yüz ve pembe saten elbise)")
SERIT4 = ("referanslar/serit_mujgan_defne_lal_tolga.jpg", "şerit: soldan Müjgan, Defne, Lâl, Tolga (kıyafet kartları)")

# ---------------------------------------------------------------- kişi cümleleri (ISTEM-20: sabitler yeniden yazılır)
P_T = ("ZÜMRÜT YEŞİLİ ince yün tayyör: kısa, belden oturan, tek düğmeli ceket, altında bluz yok (derin V yaka, dekoltesi belirgin), "
       "dar kalem etek dizin üstünde; ince ten rengi çorap, KIRMIZI stiletto; kızıl-kahve saç ensede sıkı topuz; tek inci küpe")
P_KREM = ("zümrüt yeşili tayyörü (bluzsuz, derin V, dar kalem etek) baştan aşağı BEYAZ KREMAYA bulanmış, yer yer fıstık yeşili "
          "krema ve pasta kırıntısı; topuzu yarı çözülmüş, saçında krema; kırmızı stilettolar kremalı")
P_ORTU = ("kremalı zümrüt yeşili tayyörün üstüne omuzlarından dizlerine kadar BEYAZ, büyük, keten bir otel MASA ÖRTÜSÜNE sarınmış "
          "(yazısız, desensiz); topuzu dağılmış, saçında küçük krema lekeleri")
C_K = ("ona bir beden küçük KOYU LACİVERT takım, ceket kolları bileklerinden kısa; beyaz gömlek; koyu BORDO kravat; ceketin göğüs "
       "cebinden ince bir telin ucu; sol bileğinde renkli boncuklu bileklik; kısa sakal, koyu dalgalı dağınık saç")
MUJGAN_K = ("elli sekiz yaşında, uzun boylu, bakımlı; UZUN DÜMDÜZ PLATİN saç, başında beyaz çerçeveli güneş gözlüğü, kalın altın "
            "zincir; dar KREM İPEK elbise, ince altın kemer, iri tek taş yüzük, altın topuklu ayakkabı")
DEFNE_K = ("yirmi dokuz yaşında, ince; SİMSİYAH düz omuz boyu saç, ince siyah çerçeveli gözlük; belde düğümlü ince BEYAZ İPEK "
           "gömlek, BEJ yüksek bel dar pantolon, ince topuklu ten rengi sandalet; ince gümüş nişan yüzüğü")
LAL_K = ("altmışlarında, uzun boylu, köşeli çeneli; KABARIK BEMBEYAZ saç, iri yuvarlak kalın SİYAH gözlük, kırmızı ruj; kayık yakalı, "
         "uzun kollu KOYU MOR kalem elbise, boynunda küçük gümüş makas kolye, siyah stiletto")
TOLGA_K = ("kırklarında, UFAK TEFEK, yuvarlak yüzlü; SARI kısa kıvırcık saç, tek kulağında kulaklık-mikrofon; TURUNCU dar yelek, beyaz "
           "gömlek, lacivert papyon, lacivert pantolon")
SAADET_K = ("yetmiş yaşında, MİNYON; koyu KIZIL mizanpli saç, kırmızı ruj, inci kolye; dar BORDO KADİFE elbise, baldır ortasında")
SARKIS_K = ("yetmişlerinde, KISA boylu, ince, hafif kambur; kömür karası geriye taranmış kısa saç, yuvarlak gözlük; gri gömlek, "
            "siyah kolluklar, siyah pantolon askısı, boynunda sarı mezura")
NEDIME_K = ("yirmi dört yaşında, ince, uzun yüzlü; AÇIK KUMRAL uzun dümdüz saç; PEMBE SATEN nedime elbisesi, kalın askılı, kare "
            "yakalı, dizin altında")
NEDIMELER = ("öbür nedimeler de AYNI PEMBE SATEN elbiseli, ama saçları ve yüzleri birbirinden FARKLI (biri kısa siyah, biri kızıl "
             "dalgalı, biri sarı topuz); hepsi arka planda, ikinci derecede")


def yaz(n, kod, baslik, tur, refs, kontrol, govde, satir=None, ust_ek=""):
    out = [f"# G{n} — {baslik}", "", f"- tür: {tur} · anahtar: `{kod}`",
           "- önce hazır olmalı: referanslardaki onaylı resimler" + ust_ek, "",
           "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", ""]
    out += [f"{i}. `{p}` — {d}" for i, (p, d) in enumerate(refs, 1)]
    out += ["", "## Satırlar", ""]
    out += satir if satir else [SATIRBAS, "", satirlar(kod)]
    out += ["", "## Kontrol", "", kontrol, "", "## İstem", "", "```text", "\n\n".join(p for p in govde if p), "```", ""]
    with open(os.path.join(V2, "prompts", f"G{n}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("yazıldı", n, kod)


def kare(n, kod, baslik, refs, kontrol, sahne, kisiler, ekler=(), satir=None):
    kartli = any("kart" in d for _, d in refs)
    govde = [TARZ, KARTLAR if kartli else "", sahne] + list(kisiler) + list(ekler) + [YALNIZ, "Çıplaklık yok.", YAZI, ORAN]
    yaz(n, kod, baslik, "ara kare", refs, kontrol, govde, satir)


def detay(n, kod, baslik, refs, kontrol, sahne, ekler=()):
    kartli = any("kart" in d for _, d in refs)
    govde = [TARZ, KARTLAR if kartli else "", sahne] + list(ekler) + [YALNIZ, "Çıplaklık yok.", YAZI, ORAN]
    yaz(n, kod, baslik, "detay", refs, kontrol, govde)


# ================================================================ DETAYLAR
detay(57, "D6", "Detay: el örtüyü kaldırıyor, manken boş", [PROVA, GULSUM],
      "prova odasında boş, ÇIPLAK terzi mankeni YAKINDAN · bir kadın eli beyaz örtüyü mankenden KALDIRIYOR · kolda fıstık yeşili kazak ve siyah kolluk · gelinlik YOK · yüz yok",
      ("Detay: birinci referanstaki prova odası, yakından, sabah ışığı. Ortada krem rengi, ÇIPLAK bir terzi mankeni; üstünde hiçbir şey "
       "yok. Mankenin üstünden beyaz, ince bir toz örtüsünü bir kadın eli KALDIRIYOR: örtü havada yarı açılmış, altında manken boş. "
       "Elin kolunda fıstık yeşili örgü kazak ve siyah bir kolluk (ikinci referanstaki Gülsüm'ün kolu). Gelinlik YOK; yüz kadrajda yok."),
      ["Mankenin çıplak olması kumaş gövde demektir; insan çıplaklığı yok."])
detay(58, "D7", "Detay: kuyruğu yarı sökülmüş gelinlik", [TERZI],
      "mankende gelinliğin ETEK ve KUYRUĞU YAKINDAN · kuyruğun dikişi yarıya kadar sökülmüş, söküklerden iplik uçları · yerde dantel parçaları, makas, iğne yastığı · insan yok",
      ("Detay: birinci referanstaki terzi dükkânındaki mankende duran gelinlik, yakından ve hafif aşağıdan: dantelli, krem-beyaz "
       "gelinliğin eteği ve uzun KUYRUĞU. Kuyruğun eteğe birleştiği dikiş YARIYA KADAR SÖKÜLMÜŞ: sökülen yerde açık bir yarık, ince "
       "beyaz iplik uçları sarkıyor; kuyruğun sökülmüş yarısı yere doğru sarkmış. Yerde birkaç dantel parçası, büyük siyah bir terzi "
       "makası ve iğneli kırmızı bir iğne yastığı. İnsan yok. Vitrinden süzülen sıcak öğleden sonra ışığı."))

# ================================================================ KARELER
kare(59, "K19", "Giriş: Peri masanın kenarında bacak bacak üstüne; Müjgan süzüyor; Cengo kravatına bakıyor",
     [BURO_G, PBAS, PK, MUJGAN, CENGO],
     "TAM 3 kişi · Peri masanın KENARINDA oturuyor, bacak bacak üstüne, zümrüt yeşili tayyör, kırmızı stiletto · Müjgan ayakta, güneş gözlüğü başında, onu baştan aşağı süzüyor · Cengo arkada, kendi kravatına bakıyor · büro gündüz",
     ("Sahne: birinci referanstaki büro, gündüz. Kadrajda TAM 3 kişi: Peri, Müjgan Hanım, Cengo."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi: " + P_T + "): çalışma masasının KENARINA oturmuş, "
       "bacak bacak üstüne atmış; bir eli masanın kenarında, öbürü dizinin üstünde; kendinden emin, hafif muzip."),
      ("Müjgan Hanım (dördüncü referansın yüzü ve kıyafeti: " + MUJGAN_K + "): masanın önünde ayakta, tek kaşı kalkık, Peri'nin "
       "tayyörünü baştan aşağı süzüyor; bir eli belinde."),
      ("Cengo (beşinci referans: " + C_K + "): arkada, pencerenin yanında; başını eğmiş, kendi kravatına şaşkınlıkla bakıyor, bir "
       "eliyle kravatın ucunu tutuyor.")],
     [PERI_CEK, PERI_EN, KALABALIK])
kare(60, "K20", "Konuşma: kapıda tepsili Saadet ve Cengo; Peri masanın altında saklanmış",
     [BURO_G, KAPI, CENGO, SAADET, PBAS],
     "TAM 3 kişi · büronun kapısı AÇIK (KAR-25 kapısı) · eşikte minyon Saadet Hanım, elinde ÜSTÜ ÖRTÜLÜ tepsi · Cengo kapıyı açmış · Peri masanın ALTINA girmiş, yalnız başı ve topuzu görünüyor, saklanıyor · fiziksel komedi",
     ("Sahne: birinci referanstaki büro, gündüz; büronun kapısı ikinci referanstaki kapının AYNISI, ardına kadar açık. Kadrajda TAM "
      "3 kişi: Cengo, Saadet Hanım, Peri."),
     [("Saadet Hanım (dördüncü referansın yüzü ve kıyafeti: " + SAADET_K + "): kapının eşiğinde, iki eliyle üstü beyaz bir bezle "
       "ÖRTÜLÜ, yuvarlak bir BÖREK TEPSİSİ tutuyor; sitemkâr ama tatlı bir gülümseme."),
      ("Cengo (üçüncü referans: " + C_K + "): kapıyı açmış, kapı kolunu tutuyor; mahcup bir yarım gülümsemeyle Saadet Hanım'a "
       "bakıyor."),
      ("Peri (beşinci referansın yüzü; " + P_T + "): ön planda, çalışma masasının ALTINA çömelmiş, saklanıyor; masanın kenarının "
       "altından yalnız başı, topuzu ve bir eli görünüyor; gözleri iri, işaret parmağı dudaklarında: \"şşş\".")],
     [PERI_KOMIK, KALABALIK, KOMEDI])
kare(61, "K21", "İpucu prova: Cengo kolunda nedimeyle balon kemerinin altında; Peri kapıda kollarını kavuşturmuş",
     [BALO, CENGO, NEDIME, PBAS, PK],
     "TAM 2 + arka planda nedimeler · Cengo kolunda pembe saten nedimeyle balon KEMERİNİN altından yürüyor · Peri salon kapısında, kollarını kavuşturmuş, kaşı kalkık · balo salonu",
     ("Sahne: birinci referanstaki otel balo salonu, öğleden sonra; ortada pembe-beyaz balon kemeri. Kadrajda TAM 6 kişi: Cengo, nedime, Peri ve "
      "arkada sırada bekleyen üç nedime."),
     [("Cengo (ikinci referans: " + C_K + "): kolunda nedime, balon kemerinin altından ağır ağır yürüyor; çenesi kalkık, "
       "abartılı ciddi, prova yapan bir kuzen."),
      ("Nedime (üçüncü referansın yüzü ve kıyafeti: " + NEDIME_K + "): Cengo'nun koluna girmiş, ona doğru eğilip neşeyle bir şey "
       "fısıldıyor; " + NEDIMELER + "."),
      ("Peri (dördüncü referansın yüzü; kıyafeti beşinci referanstaki kart gibi: " + P_T + "): kadrajın kenarında, salonun kapısında, "
       "kollarını kavuşturmuş, tek kaşı kalkık bu manzarayı izliyor.")],
     [PERI_CEK, PERI_EN, KALABALIK])
kare(62, "K22", "Kovalamaca 1: Defne nedimelerin arasından fırlıyor; Cengo balon kemerine dolanmış, balonlar patlıyor",
     [BALO, DEFNE, CENGO, NEDIME],
     "Defne YALINAYAK, nedimelerin arasından koşarak fırlıyor · Cengo kolunda nedimeyle BALON KEMERİNE dolanmış, balonlar PATLIYOR (patlama çizgileri, uçuşan parçalar) · nedimeler şaşkın · fiziksel komedi",
     ("Sahne: birinci referanstaki balo salonu. Kadrajda TAM 6 kişi: Defne, Cengo, nedime ve arkada üç nedime."),
     [("Defne (ikinci referansın yüzü ve kıyafeti: " + DEFNE_K + "; ama YALINAYAK, sandaletleri yok): ön planda, pembe nedimelerin "
       "arasından koşarak fırlıyor, kadrajın soluna, pasta mutfağına doğru; ipek gömleği bir omzundan kaymış (yalnız omuz), saçı "
       "uçuşuyor, yüzü panik içinde."),
      ("Cengo (üçüncü referans: " + C_K + "): ortada, kolunda nedime, Defne'nin peşine düşmek isterken pembe-beyaz BALON KEMERİNE "
       "dolanmış; balonlar PATLIYOR: küçük patlama çizgileri, uçuşan balon parçaları; kolları balonların arasında, yüzü şaşkın."),
      ("Nedime (dördüncü referansın yüzü ve kıyafeti: " + NEDIME_K + "): Cengo'nun koluna yapışmış, ağzı açık; " + NEDIMELER + ".")],
     [KALABALIK, KOMEDI])
kare(63, "K23", "Kovalamaca 2: Peri beş katlı pastanın içine oturmuş",
     [MUTFAK, PBAS, PK],
     "TAM 1 kişi · Peri BEŞ KATLI pastanın İÇİNE oturmuş, pasta ezilmiş, krema her yerde · bacakları pastanın dışında, kırmızı stilettolar havada · ıslak zemin · tayyör kremalı · fiziksel komedi",
     ("Sahne: birinci referanstaki pasta mutfağı, ıslak ve parlak zemin. Kadrajda TAM 1 kişi: Peri."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi: " + P_T + "): ıslak zeminde kaymış ve çelik tezgâhtaki "
       "BEŞ KATLI beyaz düğün pastasının TAM İÇİNE oturmuş: pasta ezilmiş, katlar iki yana yıkılmış, beyaz ve fıstık yeşili krema "
       "her yere sıçramış; Peri belinden aşağısı pastanın içinde, iki bacağı pastanın kenarından dışarı sarkıyor, kırmızı "
       "stilettolar havada. Topuzu yarı çözülmüş, yanağında ve saçında krema; bir eli pastanın kenarında, öbürüyle yüzündeki kremayı "
       "silmek üzere. Yüzünde şaşkın, onurunu toplamaya çalışan, komik bir ifade.")],
     [PERI_KOMIK, KOMEDI, "Her kişinin İKİ kolu, İKİ eli var."])
kare(64, "K24", "Kovalamaca 3: kremalı Peri pistte buz pateni gibi kayıyor, bir bacağı havada",
     [BALO, PBAS, PK],
     "TAM 1 kişi · kremalı Peri cilalı dans pistinde KAYIYOR, bir bacağı havada, kollar dengede iki yana · arkada balon kemeri · fiziksel komedi",
     ("Sahne: birinci referanstaki balo salonu, cilalı, parlak dans pisti; arkada balon kemeri. Kadrajda TAM 1 kişi: Peri."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi ama: " + P_KREM + "): kremalı stilettolarıyla cilalı "
       "pistte BUZ PATENİ gibi kayıyor: bir ayağı pistte kayarken öbür bacağı arkaya, havaya kalkmış; iki kolu dengede iki yana "
       "açık; yüzü şaşkın ama hâlâ zarif, ağzı küçük bir \"o\". Ayakkabılarından pistte parlak krema izleri.")],
     [PERI_KOMIK, KOMEDI, "Her kişinin İKİ kolu, İKİ eli var."])
kare(65, "K25", "Kovalamaca 4: Defne pirinçte kaymış, örtü yığınına düşmüş; Cengo buketle yetişiyor",
     [BALO2, DEFNE, CENGO, NEDIME],
     "Defne YALINAYAK, yerdeki PİRİNÇ tanelerinde kaymış, sandalye örtüsü YIĞININA düşmüş · Cengo elinde küçük beyaz GELİN BUKETİ, yetişiyor · arkada nedimeler, ellerinden pirinç dökülüyor · fiziksel komedi",
     ("Sahne: birinci referanstaki balo salonu (ters açı): istifli sandalyeler, beyaz sandalye örtüsü yığını, çift kanatlı kapı. Yerde "
      "dağılmış beyaz PİRİNÇ taneleri. Kadrajda TAM 4 kişi: Defne, Cengo ve arkada iki nedime."),
     [("Defne (ikinci referansın yüzü ve kıyafeti: " + DEFNE_K + "; ama YALINAYAK): pirinçte kaymış, beyaz sandalye örtüsü yığınının "
       "üstüne sırtüstü düşmüş, örtüler üstüne yığılmış; gözlüğü yamulmuş, yüzü yenilgiyle karışık bir şaşkınlık."),
      ("Cengo (üçüncü referans: " + C_K + "): koşarak yetişmiş, elinde küçük, yuvarlak, BEYAZ bir GELİN BUKETİ (beyaz gül, saten "
       "kurdele); nefes nefese, yarım gülümseme."),
      ("Arkada iki nedime (dördüncü referansın yüzü ve kıyafeti: " + NEDIME_K + "; öbürü aynı elbiseli ama kızıl dalgalı saçlı): "
       "ellerinden pirinç dökülüyor, ağızları açık gülüyorlar.")],
     [KALABALIK, KOMEDI])
kare(66, "K26", "Kovalamaca sonu: Peri masa örtüsüne sarınmış; Cengo parmağındaki kremayı tadıyor",
     [BALO, PBAS, PK, CENGO, ORTU],
     "TAM 2 kişi + bir garsonun yalnız eli · Peri BEYAZ MASA ÖRTÜSÜNE sarınmış (G36 gibi), saçında krema · Cengo işaret parmağındaki KREMAYI ağzına götürüp tadıyor · kadrajın kenarından bir garson eli örtünün ucunu bırakıyor",
     ("Sahne: birinci referanstaki balo salonu, kovalamacadan sonra; pistte krema izleri, birkaç patlamış balon. Kadrajda TAM 2 kişi: Peri ve "
      "Cengo; kadrajın kenarından yalnız bir garsonun beyaz ceketli kolu ve eli."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi, ama: " + P_ORTU + "; örtü beşinci referanstaki gibi): "
       "örtünün iki ucunu göğsünün önünde tutuyor; yorgun ama onurlu, dudaklarında kendine gülen bir gülümseme."),
      ("Cengo (dördüncü referans: " + C_K + "): Peri'nin yanında, işaret parmağına aldığı beyaz KREMAYI ağzına götürmüş, tadıyor; "
       "gözleri keyifle kısılmış."),
      "Kadrajın kenarından bir garsonun beyaz ceketli eli, örtünün ucunu Peri'ye bırakmış; garsonun yüzü kadrajda yok."],
     [PERI_KOMIK, KALABALIK])
kare(67, "K27", "Karar (anneye anlat): cumartesi düğün; Defne uzun kuyruklu gelinlikle, Müjgan gururlu",
     [BALO, TERZI, DEFNE, MUJGAN],
     "TAM 2 kişi önde + arkada bulanık, yüzsüz kalabalık · balo salonu düğün gecesi, alkış · Defne UZUN KUYRUKLU gelinlikte (G19'daki gelinlik, kuyruğu DİKİLİ) · Müjgan yanında gururlu · Defne'nin gülümsemesi buruk, gözleri uzakta",
     ("Sahne: birinci referanstaki balo salonu, cumartesi akşamı düğün; avizeler yanık, balon kemeri, kalabalık. Kadrajda TAM 2 kişi: Defne ve Müjgan "
      "Hanım (önde); arkada alkışlayan konuk kalabalığı BULANIK ve yüzsüz (yalnız siluet ve renk)."),
     [("Defne (üçüncü referansın yüzü: " + DEFNE_K.split(";")[0] + "): ikinci referanstaki dükkânda mankende duran dantelli, "
       "krem-beyaz GELİNLİĞİ giymiş; kuyruğu yeniden DİKİLMİŞ, uzun, arkasında yerde yayılıyor; saçı topuz, kısa bir duvak. Yüzünde "
       "buruk bir gülümseme, gözleri kalabalığın üstünden uzaklara bakıyor."),
      ("Müjgan Hanım (dördüncü referansın yüzü ve kıyafeti: " + MUJGAN_K + "): Defne'nin yanında, koluna girmiş, gururla gülümsüyor, "
       "çenesi kalkık.")],
     [KALABALIK, "Damat, gelinin babası ya da başka belirgin bir yüz YOK; arka plan kalabalığı bulanık."])
kare(68, "K28", "Karar (nikâhtan sonra): terzide Defne kuyruğu kesilmiş kısa gelinlikle; Peri ve Sarkis Usta",
     [TERZI, DEFNE, PBAS, PK, SARKIS],
     "TAM 3 kişi · Sarkis'in dükkânı, cuma sabahı · Defne kuyruğu KESİLMİŞ, KISA gelinlik içinde boy aynasının önünde, mutlu · Peri yanında (tayyör), hafif buruk · Sarkis Usta arkada, makasıyla",
     ("Sahne: birinci referanstaki terzi dükkânı, cuma sabahı, vitrinden yumuşak sabah ışığı. Kadrajda TAM 3 kişi: Defne, Peri, Sarkis "
      "Usta."),
     [("Defne (ikinci referansın yüzü; saçı ve gözlüğü kartındaki gibi): birinci referanstaki dantelli gelinliği giymiş, ama kuyruğu "
       "KESİLMİŞ: etek dizin hemen altında, kısa ve sade; elinde küçük bir buket kır çiçeği. Bir boy aynasına dönmüş, kendine bakıyor; "
       "yüzü sakin ve mutlu, ilk kez gerçekten gülümsüyor."),
      ("Peri (üçüncü referansın yüzü; kıyafeti dördüncü referanstaki kart gibi: " + P_T + "): Defne'nin yanında, kollarını kavuşturmuş, "
       "dudaklarında buruk, sevecen bir gülümseme."),
      ("Sarkis Usta (beşinci referansın yüzü ve kıyafeti: " + SARKIS_K + "): arkada tezgâhın başında, elinde büyük siyah terzi makası, "
       "gözlüğünün üstünden memnun bakıyor.")],
     [PERI_CEK, KALABALIK])
kare(69, "K29", "Karar (yüz yüze): boş balo salonunda Müjgan ve Defne bir masada konuşuyor",
     [BALO2, MUJGAN, DEFNE],
     "TAM 2 kişi · boş balo salonu, istifli sandalyeler · tek örtülü yuvarlak masada Müjgan ve Defne karşılıklı oturuyor · Müjgan'ın eli Defne'nin elinin üstünde · ikisinin de gözleri nemli · sakin, sıcak",
     ("Sahne: birinci referanstaki boş balo salonu (ters açı), akşamüstü; sandalyeler istifli, salon bomboş, pencereden alçak, sıcak "
      "ışık. Ortada beyaz örtülü tek bir yuvarlak masa, iki sandalye. Kadrajda TAM 2 kişi: Müjgan Hanım ve Defne."),
     [("Müjgan Hanım (ikinci referansın yüzü ve kıyafeti: " + MUJGAN_K + "; güneş gözlüğü masada): masada oturuyor, bir eli masanın "
       "üstünde Defne'nin elinin üstünde; gözleri nemli, ilk kez yumuşak."),
      ("Defne (üçüncü referansın yüzü ve kıyafeti: " + DEFNE_K + "): karşısında oturuyor, başı hafif eğik, gözleri nemli, dudaklarında "
       "küçük, çekingen bir gülümseme.")],
     [KALABALIK])
kare(70, "K30", "Karar (Defne'nin parası): Lâl Hanım atölyesinde yalnız, iki boş mankenin arasında",
     [ATOLYE, LAL],
     "TAM 1 kişi · Lâl'in atölyesi, akşamüstü · Lâl Hanım iki BOŞ mankenin arasında yalnız · omuzları düşük, gözlüğü elinde, yorgun ve kırgın · kumaş topları rafta",
     ("Sahne: birinci referanstaki atölye, akşamüstü; ışık sönük, pencereden soluk turuncu ışık. Kadrajda TAM 1 kişi: Lâl Hanım."),
     [("Lâl Hanım (ikinci referansın yüzü ve kıyafeti: " + LAL_K + "): iki BOŞ terzi mankeninin arasında ayakta; gözlüğünü çıkarmış, "
       "bir elinde tutuyor; öbür eli mankenlerden birinin omzunda. Omuzları düşük, başı dik ama gözleri yorgun ve kırgın; "
       "gülümsemiyor.")],
     ["Her kişinin İKİ kolu, İKİ eli var.", AKSAM.replace("masa lambasından", "pencereden ve tek bir sarkıt lambadan")])
kare(71, "K31", "Kapanış (bağ yüksek): Cengo kravatı gevşek, merdivende gülümseyerek dönüp bakıyor",
     [KORIDOR, CENGO],
     "TAM 1 kişi · koridorun merdiveni, akşam · Cengo merdivenin başında, inmek üzere, omzunun üstünden geriye dönüp bakıyor, sıcak gülümseme · kravatı GEVŞEK ama boynunda · bileklik",
     ("Sahne: birinci referanstaki büro koridoru ve merdiveni, akşam; tek bir duvar lambası, sıcak ışık. Kadrajda TAM 1 kişi: Cengo."),
     [("Cengo (ikinci referans: " + C_K + "; kravatı GEVŞETİLMİŞ, düğümü aşağıda ama boynunda, gömleğin üst düğmesi açık): "
       "merdivenin ilk basamağında, inmek üzere; omzunun üstünden geriye, kadrajın soluna, büro kapısına doğru dönüp bakıyor; "
       "yüzünde sıcak, içten, biraz mahcup bir gülümseme.")],
     ["Her kişinin İKİ kolu, İKİ eli var.", AKSAM.replace("masa lambasından", "koridordaki tek duvar lambasından")])
kare(72, "K32", "Kapanış (bağ düşük): akşam büro; masada çözülmüş bordo kravat ve börek tepsisi; Peri örtüye sarılı, tek başına",
     [BURO_A, PBAS, PK, ORTU],
     "TAM 1 kişi · akşam büro, masa lambası · masada ÇÖZÜLMÜŞ BORDO KRAVAT ve üstü örtülü börek tepsisi · Peri beyaz masa örtüsüne sarılı, pencerenin önünde tek başına, sırtı yarı dönük, yüzü üç çeyrek · hüzünlü",
     ("Sahne: birinci referanstaki büro, akşam. Kadrajda TAM 1 kişi: Peri. Çalışma masasının üstünde, lambanın ışık havuzunda, özenle "
      "bırakılmış, ÇÖZÜLMÜŞ koyu BORDO bir KRAVAT ve yanında üstü beyaz bezle örtülü yuvarlak bir börek tepsisi."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi, ama: " + P_ORTU + "; örtü dördüncü referanstaki gibi): "
       "pencerenin önünde ayakta, örtüye sarınmış, kadrajın soluna, kapıya doğru yarı dönük bakıyor; yüzü üç çeyrek, iki göz "
       "görünüyor; dudakları kapalı, gözleri hüzünlü.")],
     [PERI_CEK, AKSAM, "Her kişinin İKİ kolu, İKİ eli var."])
kare(73, "K33", "Yüzleşme açılışı: son prova; Defne sıranın başında, dört nedime, Tolga, Lâl",
     [BALO2, DEFNE, NEDIME, TOLGA, LAL],
     "TAM 7 kişi · balo salonu son prova · Defne sıranın BAŞINDA (bej pantolon, beyaz ipek gömlek) · arkasında 4 PEMBE nedime sırada · Tolga tabletiyle sırayı diziyor · Lâl bir nedimenin elbisesine iğne takıyor · Müjgan YOK · kimse suçlu gibi öne çıkarılmıyor",
     ("Sahne: birinci referanstaki balo salonu (ters açı), ertesi gün, son prova. Kadrajda TAM 7 kişi: Defne, dört nedime, Tolga, "
      "Lâl Hanım."),
     [("Defne (ikinci referansın yüzü ve kıyafeti: " + DEFNE_K + "): sıranın BAŞINDA, gergin ama sakin görünmeye çalışıyor."),
      ("Dört nedime: biri üçüncü referanstaki nedime (" + NEDIME_K + "); " + NEDIMELER + "; Defne'nin arkasında tek sıra."),
      ("Tolga (dördüncü referansın yüzü ve kıyafeti: " + TOLGA_K + "): sıranın yanında, elinde tablet (ekranı içe dönük, görünmüyor), "
       "öbür eliyle sırayı diziyor."),
      ("Lâl Hanım (beşinci referansın yüzü ve kıyafeti: " + LAL_K + "): sıranın sonunda bir nedimenin elbisesinin eteğine iğne "
       "takıyor, gözlüğünün üstünden bakıyor.")],
     [KALABALIK, "Defne, Tolga ve Lâl aynı ışıkta, aynı boyda; kimse suçlu gibi öne çıkarılmıyor."])
kare(74, "K34", "Yüzleşme, kaçıştan önce: herkes Defne'ye dönüyor; Defne sandaletlerini çıkarıp koşuyor",
     [BALO2, DEFNE, PBAS, PK, CENGO],
     "Defne ön planda SANDALETLERİNİ fırlatmış, YALINAYAK kapıya koşmaya başlıyor · arkada Peri, Cengo ve pembe nedimeler başlarını Defne'ye çevirmiş, şaşkın · balo salonu",
     ("Sahne: birinci referanstaki balo salonu (ters açı); çift kanatlı kapı kadrajın solunda. Kadrajda TAM 7 kişi: önde Defne; arkada Peri, Cengo ve dört "
      "pembe nedime."),
     [("Defne (ikinci referansın yüzü ve kıyafeti: " + DEFNE_K + "): ön planda, ince topuklu sandaletlerini ayağından fırlatmış (biri "
       "havada), YALINAYAK kadrajın soluna, kapıya doğru koşmaya başlıyor; omzunun üstünden geriye bakıyor, yüzü panik içinde."),
      ("Arkada, herkes başını aynı anda Defne'ye çevirmiş: Peri (üçüncü referansın yüzü; dördüncü referanstaki kart: " + P_T + ") "
       "bir adım öne çıkmış, kaşları kalkık; Cengo (beşinci referans: " + C_K + ") ağzı açık; dört nedime pembe saten elbiseleriyle "
       "(" + NEDIMELER + ") şaşkın, elleri ağızlarında.")],
     [PERI_CEK, KALABALIK, KOMEDI])
kare(75, "K35", "Atölyeye geliş: atölyenin kapısında faturayla bekleyen kumaşçının adamı",
     [SOKAK, ATOLYE],
     "TAM 1 kişi · Teşvikiye, atölyenin kapısı · kapının önünde orta yaşlı, tıknaz, bıyıksız bir adam, elinde KATLANMIŞ bir fatura kâğıdı (yazı OKUNMUYOR), sabırsız bekliyor · camlı kapının ardında aynalar ve kumaş topları",
     ("Sahne: birinci referanstaki sokak; atölyenin yeşil camlı kapısı. Kapının camından içerideki atölye (ikinci referans) seçiliyor: "
      "boy aynası, kumaş topları, mankenler. Kadrajda TAM 1 kişi: kumaşçının adamı."),
     [("Kumaşçının adamı: ellilerinde, tıknaz, kısa boylu; kısa, düz, koyu kahve saç, kel değil, bıyıksız, tıraşlı; kahverengi "
       "kumaş ceket, açık mavi gömlek, kravatsız. Kapının önünde ayakta, elinde ikiye KATLANMIŞ beyaz bir fatura kâğıdı (üstünde "
       "okunabilir hiçbir yazı, rakam yok); öbür eliyle saatine bakıyor (saat kadranı görünmüyor); kaşları çatık, sabırsız, yüzü üç "
       "çeyrek, kadrajın soluna bakıyor. Hiçbir kalıcı karaktere benzemiyor.")],
     ["Her kişinin İKİ kolu, İKİ eli var."])

# ================================================================ KART AFİŞİ
yaz(76, "KART_V2", "Kart afişi: Gelinlik", "kart afişi", [BALO, PBAS, PK, CENGO, SERIT4],
    "TAM 6 kişi · Peri önde kameraya yürüyor, zümrüt yeşili tayyör, kırmızı stiletto · Cengo komik, kolları balonlara dolanmış · arkada müşteri Müjgan ve üç şüpheli Defne, Lâl, Tolga düz tek sıra, eşit boy ve ışık, ciddi · gelinlik, kılıf, buket, krema, pirinç YOK · alt %28 boş dans pisti · yazı yok",
    [TARZ, KARTLAR,
     ("Bir dedektif hikâyesinin afişi; ipucusuz, hareketli, eğlenceli. Mekân: birinci referanstaki otel balo salonu, öğleden sonra; "
      "avizeler, pembe-beyaz balon kemeri, pencerelerden Boğaz. Kadrajda TAM 6 kişi. Herkesin ayakları parlak dans pistine basıyor."),
     ("Önde, kameraya doğru yürüyen Peri (ikinci referansın yüzü; kıyafet üçüncü referanstaki kart gibi: " + P_T + "): uzun, kendinden "
      "emin adımlarla; bir eli belinde; yüzü üç çeyrek, iki göz görünüyor, gizemli yarım gülümseme."),
     ("Peri'nin yanında, bir adım geride Cengo (dördüncü referansın yüzü ve kıyafeti: " + C_K + "): bir kolu balon kemerinden kopmuş "
      "birkaç pembe balona dolanmış, kravatı yana savrulmuş; kaşları kalkık, gülünç."),
     ("Arkada, tek düz sıra hâlinde, eşit aralıkla, aynı boyda, aynı ışıkta dört kişi, beşinci referanstaki yüz ve kıyafetlerle "
      "(soldan sağa): Müjgan Hanım, Defne, Lâl Hanım, Tolga. Dördü de yan yana, aynı hizada, kıpırdamadan ayakta duruyor; ciddi ve "
      "temkinli, kimse gülmüyor; öne bakıyor; elleri boş ve yanlarında. Tolga'nın tableti YOK."),
     ("Görselde OLMAYACAKLAR: gelinlik, duvak, elbise kılıfı, gelin buketi, pasta, krema, masa örtüsü, pirinç, manken, makas, fatura, "
      "anahtar, telefon, kâğıt."),
     ("Düzen: kişiler kadrajda KÜÇÜK ve YUKARIDA; Peri'nin ayakkabısı dahil herkesin ayakları kadrajın yukarıdan %72'sinin içinde "
      "bitiyor. Alt %28'de yalnız salonun boş, parlak dans pisti; orada kimse ve hiçbir nesne yok."),
     PERI_CEK, PERI_EN, KALABALIK, "Çıplaklık yok.", YAZI, "Görselin oranı TAM 9:16, dikey (941×1672)."],
    satir=["Kart afişi bir satıra bağlı değildir; vaka bitince \"Arkadaşına öner\" kartının arka planı olur (GOMME-21). Codex bu "
           "bölümü istem metnine katmaz.", "", "- *kart*: vakayı oynamamış birine gösterilir — Nurcan yüzeyi."],
    ust_ek=" · GOMME-21…27, BILGI-14…16: kadro = Peri, Cengo + müşteri Müjgan + üç şüpheli (Defne, Lâl, Tolga); şüpheliler eşit; yöntem nesneleri yasak; Peri'nin dekolteli temeli verilmez (baş kırpığı + kart).")
