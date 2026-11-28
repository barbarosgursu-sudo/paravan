# V4 Parti 3b istemleri (detaylar D11–D13 → G65–G67, kareler K60–K78 → G68–G86, kart afişi → G87) — kalıp
# uretim/v5/uret_istem_parti3b.py (ISTEM-9, ISTEM-15, ISTEM-16, ISTEM-19, ISTEM-35, ISTEM-51). 28 Kasım 2026, Oğuz Bey'in bilgisayarı.
# Dekolteli resim referans verilmez (ISTEM-16): Peri yalnız baş kırpığı + kıyafet kartı. Çalıştır: python -I uret_istem_parti3b.py
import re, os, sys
V4 = os.path.dirname(os.path.abspath(__file__))
SR = open(os.path.join(V4, "satir_resim.md"), encoding="utf-8").read()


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
SATIRBAS = "`arac_satir_resim.js` (28 Kasım 2026, V4 dört kapı yolu). Codex bu bölümü istem metnine katmaz."
AKSAM = ("Işık: AKŞAM; pencerede alacakaranlık, oda yarı karanlık; ışık yalnız masa lambasından gelir, sıcak sarı bir ışık havuzu "
         "ve uzun gölgeler; gündüz gibi aydınlık DEĞİL.")
FINCAN = "küçük, beyaz, desensiz, tabaklı bir Türk kahvesi fincanı"

# ---------------------------------------------------------------- referanslar (onaylı)
BURO_G = ("referanslar/buro_a6.png", "büro, gündüz (ortak A6; onaylı arka plan)")
BURO_A = ("referanslar/buro_a8.png", "büro, akşam (ortak A8; onaylı arka plan)")
KAPI = ("../v6/referanslar/buro_koridor.jpg", "büronun kapısı (mekân sabiti KAR-25): kapı bunun AYNISI")
KUYTU = ("onayli/G12.png", "Kuytu Kafe içi (A30; onaylı: pencere önü, kitap rafı, kamera)")
FALKOSE = ("onayli/G13.png", "Kuytu, arka köşe, fal masası (A30b; onaylı)")
KAPANIS = ("onayli/G15.png", "Kuytu, salı akşamı kapanış (A30d; onaylı; pencere karanlık, sandalyeler masalarda, arka kapı)")
TAROT = ("onayli/G17.png", "Rana'nın tarot dükkânı (A32; onaylı)")
STUDYO = ("onayli/G18.png", "dizi stüdyosu mutfak dekoru (A33; onaylı)")
AVLU = ("onayli/G19.png", "Kuytu'nun arka avlusu (A34; onaylı; telve bidonları)")
MERDIVEN = ("onayli/G20.png", "Cihangir merdivenleri, akşam (A35; onaylı)")
PBAS = ("referanslar/peri_kase_bas.png", "Peri'nin başı (onaylı G21'in baş kırpığı; dekolteli bütün hâli verilmez)")
PK1 = ("onayli/G1.png", "Peri'nin kıyafet kartı (deve tüyü kaşe palto + kırmızı eşarp): YALNIZ kıyafetin kesimi, boyu ve rengi")
PK2 = ("onayli/G2.png", "Peri'nin kıyafet kartı (kısa siyah triko elbise, paltosuz): YALNIZ kıyafetin kesimi, boyu ve rengi")
CENGO = ("onayli/G23.png", "Cengo temel figürü (onaylı; yüz, saç, deri ceket, nazar boncuğu, bileklik)")
GIZEM_K = ("onayli/G24.png", "Gizem, kırmızı elbise temel figürü (onaylı)")
FERAYE = ("onayli/G25.png", "Feraye Hanım'ın kıyafet kartı (yüz ve kıyafet)")
SADIK = ("onayli/G26.png", "Sadık'ın kıyafet kartı (yüz ve kıyafet)")
TARIK = ("onayli/G27.png", "Tarık Bey'in kıyafet kartı (yüz ve kıyafet)")
SEBNEM = ("onayli/G30.png", "Şebnem Hanım'ın kıyafet kartı (yüz ve kıyafet)")
SERIT5 = ("referanslar/serit_feraye_tarik_rana_zerrin_sadik.jpg", "şerit: soldan Feraye, Tarık, Rana, Zerrin, Sadık (kıyafet kartları)")
SERIT4 = ("referanslar/serit_feraye_sadik_tarik_rana.jpg", "şerit: soldan Feraye, Sadık, Tarık, Rana (kıyafet kartları)")
MEKAN_IC = ("../referanslar/tarz_mekan_ic.jpg", "yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA")

# ---------------------------------------------------------------- kişi cümleleri (ISTEM-20: sabitler yeniden yazılır)
AYAK = "diz üstü kahverengi süet çizme, çorap yok"
P_KASE = ("uzun, deve tüyü kaşe palto, beli kuşaklı, KAPALI; boynunda kırmızı ipek eşarp; açık, dalgalı kızıl-kahve saç; büyük altın "
          "halka küpeler; " + AYAK)
P_ACIK = ("kısa, siyah, vücuda oturan triko elbise (derin V yaka, dekoltesi belirgin), eteği dizin üstünde; PALTO YOK; boynunda kırmızı "
          "ipek eşarp; açık, dalgalı kızıl-kahve saç; büyük altın halka küpeler; " + AYAK)
P_TELVE = ("deve tüyü kaşe palto ve altındaki kısa siyah triko elbise baştan aşağı ıslak, koyu kahverengi KAHVE TELVESİ lekeli; paltonun "
           "önü açık, kuşağı çözük; derin V yaka; saçında telve topakları; boynundaki kırmızı ipek eşarp TERTEMİZ; büyük altın halka "
           "küpeler; " + AYAK + " (çizmeler de telveli)")
SAL = "Feraye'nin mor, ince yünlü, iri ŞAL DESENLİ (paisley), saçaklı şalı"
P_SALLI = P_TELVE + "; omuzlarına " + SAL + " sarılmış"
C_K = ("eskimiş kahverengi deri ceket, önü açık, siyah tişört, koyu kot; boynunda ince deri ipte mavi NAZAR BONCUĞU; ceketin göğüs "
       "cebinden telin ucu; sol bileğinde renkli boncuklu bileklik; koyu, dağınık saç; kısa sakal")
C_SALLI = (C_K + "; başına " + SAL + " yaşlı bir falcı kadın gibi dolanmış, saçakları yüzüne düşüyor; nazar boncuğu ipiyle yukarı "
           "kaymış, ALNINA yapışmış")
G_KIRMIZI = "parlak kırmızı, vücuda oturan, kısa kollu elbise; bal rengi kâküllü dalgalı saç, çiller, küçük altın halka küpeler"
FERAYE_K = ("altmışlarında, tombul, yuvarlak yüzlü kadın; simsiyah, dümdüz, uzun, ortadan ayrılmış saç, alnında ince işlemeli saç "
            "bandı; kalın sürme, koyu mor ruj; omuzlarında " + SAL + "; iri renkli boncuk kolyeler, her parmakta yüzük; koyu, uzun elbise")
SADIK_K = ("yirmilerinde, kısa boylu, tıknaz, yuvarlak yüzlü genç; düz siyah saç ensede AT KUYRUĞU; koyu bordo tişört; belden dizine "
           "siyah garson önlüğü; siyah pantolon")
TARIK_K = ("kırklarında, kafası TRAŞLI, İRİ SİYAH çerçeveli gözlüklü, sakalsız adam; krem keten gömlek yakaya kadar kapalı; bilekte "
           "ahşap tespih-bileklik; açık bej keten pantolon")
RANA_K = ("otuzlarında, ince kadın; siyah saç, alnında kalın KÂKÜL, tek kalın ÖRGÜ omzunun önünde; köşeli yüz, solgun ten, koyu mor "
          "ruj, burnunda küçük gümüş halka; koyu yeşil dantel bluz, uzun koyu yeşil etek, gümüş hilal kolye")
ZERRIN_K = ("ellilerinde, kısa, dik, BAKIR KIZILI saçlı kadın; okuma gözlüğü başının üstünde, iri renkli küpeler; lacivert-beyaz "
            "çizgili tişört, kot önlük, omzunda beyaz bez")
SEBNEM_K = ("kırklarında, kısa, dağınık, dikilmiş SAPSARI saçlı kadın; beyaz, çift sıra düğmeli AŞÇI CEKETİ, yakası ve manşetleri "
            "kırmızı (yazısız)")
POLIS = ("sade, koyu lacivert üniformalı, şapkasız bir polis memuru; yüzü kadrajda üç çeyrekten az, sıradan; üniformada ROZET, ARMA, "
         "AMBLEM, yazı YOK; silah görünmüyor")


def yaz(n, kod, baslik, tur, refs, kontrol, govde, satir=None, ust_ek=""):
    out = [f"# G{n} — {baslik}", "", f"- tür: {tur} · anahtar: `{kod}`",
           "- önce hazır olmalı: referanslardaki onaylı resimler" + ust_ek, "",
           "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", ""]
    out += [f"{i}. `{p}` — {d}" for i, (p, d) in enumerate(refs, 1)]
    out += ["", "## Satırlar", ""]
    out += satir if satir else [SATIRBAS, "", satirlar(kod)]
    out += ["", "## Kontrol", "", kontrol, "", "## İstem", "", "```text", "\n\n".join(p for p in govde if p), "```", ""]
    with open(os.path.join(V4, "prompts", f"G{n}.md"), "w", encoding="utf-8", newline="\n") as f:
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
detay(65, "D11", "Detay: Feraye'nin telefonu, ekranda bir mesaj balonu", [FALKOSE, FERAYE],
      "yüzüklü, mor ojeli kadın elleri bir cep telefonu tutuyor · ekranda tek bir MESAJ BALONU, içinde OKUNMAYAN gri çizgiler · harf, rakam, logo YOK · arkada mor fal masası bulanık",
      ("Detay: birinci referanstaki fal köşesi, arkada bulanık. Önde, çok yakından, her parmağında iri, renkli taşlı YÜZÜKLER olan, "
       "koyu mor ojeli, tombul iki kadın eli (ikinci referanstaki Feraye'nin elleri; bileklerde boncuklar) siyah, sade bir CEP "
       "TELEFONU tutuyor; ekran bize dönük. Ekranda tek bir konuşma MESAJ BALONU: içinde yazı yerine yalnız birkaç kısa, bulanık, "
       "gri yatay ÇİZGİ; hiçbir harf, rakam, saat, simge OKUNMUYOR. Telefonda logo yok. Mum ışığı."),
      ["Ekranda okunabilir hiçbir harf ya da rakam YOK."])
detay(66, "D12", "Detay: tarot kartı, yıldırım çarpmış kule", [TAROT, PK1],
      "koyu yeşil kadife masada YÜZÜ AÇIK tek bir tarot kartı: YILDIRIM çarpmış, alevler içinde yıkılan bir KULE · kartta harf, rakam, ad YOK · kırmızı ojeli kadın eli, deve tüyü palto kolu",
      ("Detay: birinci referanstaki tarot dükkânının koyu yeşil kadife örtülü masası, yakından, hafif yukarıdan; mum ışığı. Masada "
       "YÜZÜ AÇIK tek bir TAROT KARTI: kartın resminde kara bulutlu bir gökten inen bir YILDIRIM, tepesinden vurulmuş, alevler içinde "
       "yıkılan taş bir KULE, pencerelerinden düşen iki küçük siluet. Kartın üstünde ve altında İSİM, RAKAM, HARF YOK (yalnız süslü bir "
       "çerçeve). Kartın kenarında, ona işaret eden, kırmızı ojeli zarif bir kadın eli; bileğinde deve tüyü kaşe paltonun kolu (ikinci "
       "referanstaki kıyafet). Yüz kadrajda yok."),
      ["Kartta okunabilir hiçbir harf, rakam ya da Roma rakamı YOK."])
detay(67, "D13", "Detay: tezgâhın altında boş alüminyum lokanta kabı", [STUDYO, PK1],
      "stüdyo mutfak tezgâhının ALTI, dolap açık · içinde BOŞ, kapaklı, gümüş renkli ALÜMİNYUM lokanta kabı (paket yemek kabı), içinde yemek artığı izi · logo, yazı YOK · palto kollu kadın eli dolap kapağını tutuyor",
      ("Detay: birinci referanstaki stüdyo mutfak dekorunun tezgâhının ALTI, yakından; açık mavi dolap kapağı aralanmış. Dolabın içinde, "
       "tencere ve tavaların arkasına saklanmış, kapağı yarı açık, BOŞ, gümüş renkli ALÜMİNYUM folyo bir lokanta paket yemek kabı; "
       "içinde birkaç kırmızı sos izi. Kapta ve kapağında LOGO, YAZI, ETİKET YOK. Dolap kapağını kırmızı ojeli bir kadın eli tutuyor; "
       "bileğinde deve tüyü kaşe paltonun kolu (ikinci referanstaki kıyafet). Yüz kadrajda yok. Stüdyo ışığı, sıcak."),
      ["Kapta hiçbir yazı ya da logo YOK."])

# ================================================================ KARELER
kare(68, "K60", "Dördüncü duvar: Cengo doğrudan kameraya bakıyor; arkada Feraye fincanla, Peri eşarbına dokunuyor",
     [BURO_G, PBAS, PK1, CENGO, FERAYE],
     "TAM 3 kişi · ÖN PLANDA Cengo DOĞRUDAN KAMERAYA bakıyor, tek kaşı kalkık · arkada Peri (palto, kırmızı eşarp) farkında olmadan EŞARBINA dokunuyor · Feraye elinde beyaz fincan, Peri'ye bakıyor · büro gündüz",
     ("Sahne: birinci referanstaki büro, gündüz. Kadrajda TAM 3 kişi: Cengo, Peri, Feraye. Bu, oyunun bilerek yapılmış tek "
      "\"dördüncü duvar\" anıdır."),
     [("Cengo (dördüncü referansın yüzü ve kıyafeti: " + C_K + "): ön planda, kadrajın sağında, başını çevirmiş, DOĞRUDAN KAMERAYA, "
       "izleyiciye bakıyor; tek kaşı kalkık, dudağının ucunda belli belirsiz bir gülümseme: \"duydunuz mu?\""),
      ("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi: " + P_KASE + "): orta planda, müşteri sandalyesinin "
       "yanında ayakta; farkında olmadan bir eliyle boynundaki KIRMIZI EŞARBA dokunuyor; yüzü Feraye'ye dönük, şüpheci."),
      ("Feraye (beşinci referansın yüzü ve kıyafeti: " + FERAYE_K + "): müşteri sandalyesinde oturuyor, elinde " + FINCAN + "; "
       "Peri'ye bakıyor, bilmiş bir gülümsemeyle.")],
     [PERI_CEK, PERI_EN, "Yalnız Cengo kameraya bakıyor; öbür ikisinin yüzü üç çeyrek, gözleri görünüyor. Her kişinin İKİ kolu, İKİ eli var."])
kare(69, "K61", "Giriş (çekicilik): Peri paltosuz, kısa siyah triko elbise, bacak bacak üstüne; Feraye bakıyor; Cengo",
     [BURO_G, PBAS, PK2, FERAYE, CENGO],
     "TAM 3 kişi · Peri PALTOSUZ, kısa siyah triko elbise, sandalyede BACAK BACAK ÜSTÜNE, kırmızı eşarp, süet çizmeler · deve tüyü palto arkadaki ASKIDA · Feraye etkilenmiş bakıyor · Cengo kaşı kalkık · büro gündüz",
     ("Sahne: birinci referanstaki büro, gündüz; büro ısınmış. Kadrajda TAM 3 kişi: Peri, Feraye, Cengo."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi: " + P_ACIK + "): masasının önündeki sandalyede, BACAK "
       "BACAK ÜSTÜNE atmış oturuyor; diz üstü süet çizmeleri ve bacaklarının hattı görünüyor; bir kolu sandalyenin arkasında, kendinden "
       "emin. Deve tüyü kaşe paltosu arkadaki ayaklı askıda asılı."),
      ("Feraye (dördüncü referansın yüzü ve kıyafeti: " + FERAYE_K + "): karşıdaki müşteri sandalyesinde, kaşları kalkık, hayranlıkla "
       "Peri'ye bakıyor."),
      ("Cengo (beşinci referans: " + C_K + "): pencerenin yanında ayakta, tek kaşı kalkık, bu manzarayı hınzırca izliyor.")],
     [PERI_CEK, PERI_EN, KALABALIK])
kare(70, "K62", "Salı akşamı kafe: Feraye, Tarık, Rana, Zerrin pencere önünde; Sadık tepsiyle; Peri ve Cengo karşılarında",
     [KAPANIS, PBAS, PK1, CENGO, SERIT5],
     "TAM 7 kişi · Kuytu akşam · pencere önündeki ortadaki masanın çevresinde Feraye, Tarık, Rana, Zerrin yan yana, eşit · Sadık tepsiyle servis yapıyor (ötekilerden öne ÇIKARILMIYOR) · Peri ve Cengo karşılarında · kimse suçlu gibi gösterilmiyor",
     ("Sahne: birinci referanstaki Kuytu Kafe, salı akşamı, kapanış saati; pencere karanlık, sandalyeler masalarda. Kadrajda TAM 7 "
      "kişi: Feraye, Tarık, Rana, Zerrin, Sadık (beşinci referanstaki şeritten, soldan bu sırayla), Peri, Cengo."),
     [("Feraye (" + FERAYE_K + "), Tarık (" + TARIK_K + "), Rana (" + RANA_K + ") ve Zerrin (" + ZERRIN_K + "): pencerenin önündeki "
       "ortadaki masanın çevresinde, yan yana, eşit aralıkla duruyorlar; dördü de aynı ışıkta, temkinli ve meraklı."),
      ("Sadık (" + SADIK_K + "): aralarında, elinde iki fincanlı pirinç bir servis tepsisiyle kahve dağıtıyor; ötekilerle aynı boyda ve "
       "ışıkta, öne çıkarılmıyor; sakin ve kibar."),
      ("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi: " + P_KASE + ") ve Cengo (dördüncü referans: " + C_K
       + "): ön planda, onların karşısında, bize yarı dönük; Peri bir eli belinde, kendinden emin; Cengo bir adım geride.")],
     [PERI_CEK, PERI_EN, KALABALIK, "Kimse suçlu gibi işaretlenmiyor; yüzlerin hiçbiri ötekilerden daha karanlık ya da şüpheli değil."])
kare(71, "K63", "Yüzleşme: Sadık'ın önlük cebi titriyor, tepsideki fincanlar şıngırdıyor (yakın)", [KAPANIS, SADIK],
     "TAM 1 kişi (bel ve tepsi yakından, yüz kadrajda DEĞİL) · siyah garson önlüğünün CEBİ titriyor, cepten ince SES/TİTREŞİM ÇİZGİLERİ · tepsideki iki fincan TİTREYİP şıngırdıyor · telefon GÖRÜNMÜYOR",
     ("Sahne: birinci referanstaki kafe, akşam, arkada bulanık. Yakın plan. Kadrajda TAM 1 kişi: Sadık (ikinci referansın kıyafeti: "
      + SADIK_K + "); kadrajda yalnız beli, siyah önlüğü, bordo tişörtünün alt kısmı ve tepsiyi tutan eli; YÜZÜ kadrajda değil."),
     [("Sadık'ın siyah garson önlüğünün CEBİ titriyor: cebin çevresinde, çizgi romandaki gibi ince, titreşen TİTREŞİM ÇİZGİLERİ. "
       "Cebin içindeki şey GÖRÜNMÜYOR. Bir eli bel hizasında pirinç bir servis tepsisini tutuyor; tepsideki iki beyaz kahve fincanı "
       "tabaklarında TİTRİYOR, aralarında küçük ŞINGIRTI çizgileri; bir fincandan bir damla kahve tabağa sıçramış.")],
     ["Her kişinin İKİ kolu, İKİ eli var; kadrajda görünen el tek."])
kare(72, "K64", "Yüzleşme: herkes Sadık'a dönmüş; Sadık tepsiyi bırakıp arka kapıya koşuyor", [KAPANIS, PBAS, PK1, CENGO, SERIT5],
     "TAM 7 kişi · Sadık ön planda ARKA KAPIYA koşuyor, tepsisi havada düşüyor (yüzü üç çeyrek, panik) · arkada Feraye, Tarık, Rana, Zerrin, Peri, Cengo ona dönmüş, şaşkın · kafe akşam",
     ("Sahne: birinci referanstaki kafe, akşam; tezgâhın ucundaki arka kapı. Kadrajda TAM 7 kişi: Sadık, Feraye, Tarık, Rana, Zerrin "
      "(beşinci referanstaki şerit), Peri, Cengo."),
     [("Sadık (" + SADIK_K + "): ön planda, arka kapıya doğru koşuyor; bıraktığı tepsi ve iki fincan arkasında havada düşüyor; "
       "at kuyruğu savruluyor, yüzü üç çeyrek, panik içinde omzunun üstünden geriye bakıyor."),
      ("Arkada, hepsi başlarını Sadık'a çevirmiş: Feraye (" + FERAYE_K + ") ağzı açık, eli göğsünde; Tarık (" + TARIK_K + ") kaşları "
       "gözlüğün üstünde, şaşkın; Rana (" + RANA_K + ") tek kaşı kalkık; Zerrin (" + ZERRIN_K + ") elleri belinde; Peri (ikinci "
       "referansın yüzü, üçüncü referanstaki kart: " + P_KASE + ") ve Cengo (dördüncü referans: " + C_K + ") Sadık'ın peşine atılmak üzere.")],
     [PERI_CEK, KALABALIK, KOMEDI])
kare(73, "K65", "Kovalamaca 1: Cengo mor şala dolanmış, yere kapaklanmış; şal başında, boncuk alnında", [KAPANIS, CENGO, FERAYE],
     "TAM 1 kişi · Cengo kafenin döşemesinde YÜZÜSTÜ kapaklanmış, doğrulmak üzere · Feraye'nin MOR DESENLİ SAÇAKLI şalı BAŞINA dolanmış · nazar boncuğu ALNINDA · fiziksel komedi",
     ("Sahne: birinci referanstaki kafe, akşam; arka kapıya giden yol. Kadrajda TAM 1 kişi: Cengo. Fiziksel komedi anı."),
     [("Cengo (ikinci referansın yüzü; kıyafeti: " + C_SALLI + "): kafenin ahşap döşemesine yüzüstü kapaklanmış, iki eliyle yerden "
       "doğrulmak üzere; şal başında yaşlı bir falcı kadın başörtüsü gibi duruyor (şalın deseni üçüncü referanstaki Feraye'nin şalı "
       "gibi); yüzü şaşkın ve gülünç, şalın saçakları gözlerinin önünde; mavi nazar boncuğu alnının ortasında.")],
     [KALABALIK, KOMEDI])
kare(74, "K66", "Kovalamaca 2: Peri telve yığınının içinde oturmuş, devrik bidon; Sadık kaçıyor", [AVLU, PBAS, PK1, SADIK],
     "TAM 2 kişi · arka avlu · Peri TELVE YIĞININ ortasında oturmuş, bidonun kalanı üstüne boşalıyor · palto ve elbise TELVELİ, kırmızı eşarp TERTEMİZ · devrik mavi bidon · ileride Sadık kaçıyor · seksi ve komik",
     ("Sahne: birinci referanstaki arka avlu, akşamüstü; mavi telve bidonlarından biri devrilmiş, ıslak, koyu kahverengi TELVE taş "
      "zemine yayılmış. Kadrajda TAM 2 kişi: Peri ve Sadık. Fiziksel komedi, dondurulmuş hareket."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kartın paltosu, ama: " + P_TELVE + "): telve yığınının tam "
       "ortasına oturmuş, bacakları önünde, bir çizmesi havada; devrik bidonun kalanı başının üstünden boşalıyor; ağzı şaşkınlık ve "
       "öfkeyle açık, iki elini yanlara açmış; boynundaki kırmızı eşarp hâlâ tertemiz."),
      ("Sadık (dördüncü referansın yüzü ve kıyafeti: " + SADIK_K + "): arka planda, avlunun dibindeki geçitten sokağa kaçıyor, omzunun "
       "üstünden geriye bakıyor.")],
     [PERI_KOMIK, KALABALIK, KOMEDI])
kare(75, "K67", "Kovalamaca 3: Peri tırabzandan kayarak iniyor, telveli; aşağıda Sadık", [MERDIVEN, PBAS, PK1, SADIK],
     "TAM 2 kişi · Cihangir merdivenleri akşam · Peri demir TIRABZANA YAN OTURMUŞ, kayarak iniyor, telveli, saçı uçuşuyor · aşağıda Sadık basamakları ikişer ikişer iniyor · seksi ve komik",
     ("Sahne: birinci referanstaki Cihangir merdivenleri, akşam. Kadrajda TAM 2 kişi: Peri ve Sadık. Fiziksel komedi, dondurulmuş hareket."),
     [("Peri (ikinci referansın yüzü; kıyafeti: " + P_TELVE + "): merdivenin ortasındaki demir TIRABZANA yan oturmuş, hızla aşağı "
       "KAYIYOR; bir eliyle tırabzanı tutuyor, öbür kolu denge için açık; telveli saçı ve paltonun etekleri geriye uçuşuyor; bacakları "
       "bir yana toplu, süet çizmeleri görünüyor; yüzü kararlı ve biraz korkmuş."),
      ("Sadık (dördüncü referansın yüzü ve kıyafeti: " + SADIK_K + "): aşağıda, basamakları ikişer ikişer iniyor, at kuyruğu savruluyor, "
       "omzunun üstünden yukarı bakıyor.")],
     [PERI_KOMIK, KALABALIK, KOMEDI])
kare(76, "K68", "Kovalamaca 4: Peri'nin çizmesi havada, Sadık'ın kafasına iniyor; telefon basamaklarda", [MERDIVEN, PBAS, PK1, SADIK],
     "TAM 2 kişi · havada dönen TEK kahverengi süet ÇİZME tam Sadık'ın başına iniyor · Sadık sendeliyor · siyah bir TELEFON (ekranı görünmüyor) basamaklara savrulmuş · yukarıda tırabzanda Peri, tek çizmeli · fiziksel komedi",
     ("Sahne: birinci referanstaki Cihangir merdivenleri, akşam. Kadrajda TAM 2 kişi: Sadık (ön planda) ve Peri (yukarıda, daha küçük). "
      "Fiziksel komedi, dondurulmuş hareket."),
     [("Sadık (dördüncü referansın yüzü ve kıyafeti: " + SADIK_K + "): ön planda, son basamaklarda; havada dönerek gelen TEK bir diz "
       "üstü kahverengi süet ÇİZME tam başının tepesine çarpıyor (çevresinde küçük yıldız çizgileri); sendeliyor, kolları açık, gözleri "
       "şaşkın. Önlüğünün cebinden siyah, sade bir CEP TELEFONU fırlamış, basamaklarda kayıyor (ekranı aşağı dönük, görünmüyor)."),
      ("Peri (ikinci referansın yüzü; kıyafeti: " + P_TELVE + "; bir ayağı çizmesiz): yukarıda tırabzanda, kayarken bir bacağını "
       "havaya kaldırmış, ağzı hafif açık, olanı izliyor.")],
     [PERI_KOMIK, KALABALIK, KOMEDI])
kare(77, "K69", "Kovalamaca sonu: şallı Cengo Sadık'ın üstünde oturuyor; Peri tek çizmeyle, çenesi havada", [MERDIVEN, PBAS, PK1, CENGO, SADIK],
     "TAM 3 kişi · merdivenlerin dibinde Sadık yüzüstü · ŞALLI Cengo (şal başında, boncuk alnında) üstünde oturuyor · Peri tırabzanın dibinde, TEK ÇİZMELİ, telveli, ÇENESİ HAVADA · yanında yerde öbür çizme",
     ("Sahne: birinci referanstaki Cihangir merdivenlerinin dibi, akşam. Kadrajda TAM 3 kişi: Sadık, Cengo, Peri."),
     [("Sadık (beşinci referansın yüzü ve kıyafeti: " + SADIK_K + "): basamakların dibinde yüzüstü yatıyor, pes etmiş."),
      ("Cengo (dördüncü referansın yüzü; kıyafeti: " + C_SALLI + "): Sadık'ın sırtına rahatça oturmuş, nefesleniyor; şalın altından "
       "keyifli bir yarım gülümseme."),
      ("Peri (ikinci referansın yüzü; kıyafeti: " + P_TELVE + "; bir ayağında çizme, öbürü çizmesiz): tırabzanın dibinde ayakta, bir eli "
       "belinde, ÇENESİ HAVADA, gururlu ve komik bir zafer pozu; öbür çizmesi Sadık'ın yanında yerde.")],
     [PERI_KOMIK, KALABALIK, KOMEDI])
kare(78, "K70", "Karar sorusu (seçim karesi): Feraye şalı Peri'nin telveli omuzlarına atıyor, telveye eğilmiş", [MERDIVEN, PBAS, PK1, FERAYE, CENGO],
     "TAM 3 kişi · merdivenlerin dibi akşam · Feraye MOR DESENLİ ŞALI Peri'nin TELVELİ omuzlarına atıyor, Peri'nin elbisesindeki telveye fal bakar gibi eğilmiş · Peri telveli, tek çizmeli, kırmızı eşarp temiz · arkada Cengo şalsız, nazar boncuğu boynunda",
     ("Sahne: birinci referanstaki Cihangir merdivenlerinin dibi, akşam; sokak lambaları yanıyor. Kadrajda TAM 3 kişi: Peri, Feraye, Cengo."),
     [("Peri (ikinci referansın yüzü; kıyafeti: " + P_TELVE + "): ön planda, ayakta, yorgun; omuzları hafif kalkık, şaşkın bir yüzle "
       "Feraye'ye bakıyor."),
      ("Feraye (dördüncü referansın yüzü ve kıyafeti: " + FERAYE_K + "): Peri'nin yanında; iki eliyle MOR DESENLİ, saçaklı ŞALINI "
       "Peri'nin telveli omuzlarına atıyor ve aynı anda başını Peri'nin elbisesindeki telve lekelerine eğmiş, bir fincanın dibine bakar "
       "gibi dikkatle inceliyor; kaşları kalkık, dudaklarında bilmiş bir gülümseme."),
      ("Cengo (beşinci referans: " + C_K + "; şal artık başında değil): arkada, merdivenin basamağına yaslanmış, bu sahneyi izliyor; "
       "nazar boncuğu boynunda.")],
     [PERI_KOMIK, PERI_EN, KALABALIK])
kare(79, "K71", "Kapanış: Gizem kapıda kırmızı elbiseyle; Peri şala sarınmış masada", [BURO_A, KAPI, PBAS, PK1, GIZEM_K],
     "TAM 2 kişi · büro AKŞAM · Gizem büro KAPISINDA (kapı KAR-25 gibi), KIRMIZI vücuda oturan elbiseyle, ön planda ve ışıkta · Peri arkada masasında, telveli, MOR ŞALA sarınmış, kırmızı eşarp, Gizem'e bakıyor",
     ("Sahne: birinci referanstaki büro, akşam; büronun kapısı ikinci referanstaki kapının AYNISI. Kadrajda TAM 2 kişi: Gizem ve "
      "Peri. Bu karede (tek seferlik, bilinçli istisna) Gizem öne çıkar; Peri telveli ve şallı, geri planda."),
     [("Gizem (beşinci referansın yüzü ve kıyafeti: " + G_KIRMIZI + "): açık kapının eşiğinde duruyor, bir eli kapının kasasında, "
       "öbürü belinde; kırmızı elbise ışıkta parlıyor; yüzünde masum görünmeye çalışan muzip bir gülümseme."),
      ("Peri (üçüncü referansın yüzü; kıyafeti: " + P_SALLI + "): arkada, masasında oturuyor, şala sarınmış; kaşları kalkık, ağzı hafif "
       "açık, kıskanç ve şaşkın Gizem'e bakıyor.")],
     [AKSAM, KALABALIK, "Gizem çekici ama zarif; abartısız. Peri bu karede ışığın merkezi değil (kapanış şakası)."])
kare(80, "K72", "Kapanış: Cengo sessiz, Gizem'e sonra Peri'nin eşarbına bakıyor", [BURO_A, PBAS, PK1, CENGO, GIZEM_K],
     "TAM 3 kişi · büro akşam · ortada Cengo, tek kaşı kalkık, bakışı Gizem'den Peri'nin BOYNUNDAKİ KIRMIZI EŞARBA kaymış · Gizem kırmızı elbiseyle bir yanda · Peri şallı, telveli, masada",
     ("Sahne: birinci referanstaki büro, akşam. Kadrajda TAM 3 kişi: Cengo, Gizem, Peri."),
     [("Cengo (dördüncü referans: " + C_K + "): orta planda, masanın kenarında ayakta, hiçbir şey demiyor; tek kaşı kalkık, bakışı "
       "Peri'nin boynundaki KIRMIZI EŞARBA çevrilmiş, dudağının ucunda belli belirsiz bir gülümseme."),
      ("Gizem (beşinci referansın yüzü ve kıyafeti: " + G_KIRMIZI + "): kadrajın bir yanında ayakta, bir eli belinde, kendinden memnun."),
      ("Peri (ikinci referansın yüzü; kıyafeti: " + P_SALLI + "): masasında oturuyor, şala sarınmış, eşarbına farkında olmadan dokunuyor, "
       "bakışı kaçamak.")],
     [AKSAM, KALABALIK])
kare(81, "K73", "Kapanış (bağ düşük): nazar boncuğu Peri'nin masasında; Cengo kapıda çıkıyor", [BURO_A, KAPI, PBAS, PK1, CENGO],
     "TAM 2 kişi · masada tek MAVİ NAZAR BONCUĞU (deri ipiyle) · Peri şallı, telveli, boncuğa bakıyor, dokunmuyor · Cengo KAPIDA (KAR-25), sırtı yarı dönük, çıkıyor, boynunda boncuk YOK",
     ("Sahne: birinci referanstaki büro, akşam; büronun kapısı ikinci referanstaki kapının AYNISI. Kadrajda TAM 2 kişi: Peri, Cengo."),
     [("Peri (üçüncü referansın yüzü; kıyafeti: " + P_SALLI + "): masasında oturuyor; önündeki masanın üstünde ince deri ipiyle tek bir "
       "mavi NAZAR BONCUĞU; ona bakıyor, dokunmuyor; yüzü düşünceli ve biraz hüzünlü."),
      ("Cengo (beşinci referans: " + C_K + ", ama boynunda nazar boncuğu YOK): açık kapının eşiğinde, sırtı bize yarı dönük, çıkıyor; "
       "yüzü üç çeyrek, omzunun üstünden son bir kez bakıyor.")],
     [AKSAM, KALABALIK])
kare(82, "K74", "Kapanış (bağ yüksek): Cengo Peri'nin fincanını tabağına kapatıyor; Peri bakıyor; Gizem arkada", [BURO_A, PBAS, PK1, CENGO, GIZEM_K],
     "TAM 3 kişi · Cengo masanın yanında eğilmiş, Peri'nin FİNCANINI tabağına AĞZI AŞAĞI kapatıyor · Peri şallı, telveli, yumuşak bir yüzle izliyor · Gizem arkada kırmızı elbiseyle, gülümsüyor",
     ("Sahne: birinci referanstaki büro, akşam. Kadrajda TAM 3 kişi: Cengo, Peri, Gizem."),
     [("Cengo (dördüncü referans: " + C_K + "): Peri'nin masasının yanında hafifçe eğilmiş; masadaki " + FINCAN + " alıp tabağının "
       "üstüne AĞZI AŞAĞI kapatıyor, ters çeviriyor; yüzü yumuşak, sevecen."),
      ("Peri (ikinci referansın yüzü; kıyafeti: " + P_SALLI + "): masasında oturuyor, şala sarınmış; Cengo'yu izliyor, açmasını "
       "istemiyor; dudaklarında gizli, küçük bir gülümseme."),
      ("Gizem (beşinci referansın yüzü ve kıyafeti: " + G_KIRMIZI + "): arkada, pencerenin önünde, bu sahneyi gizlice izliyor, eli "
       "ağzında, gülümsüyor.")],
     [AKSAM, KALABALIK])
kare(83, "K75", "Karar (polise teslim): karakol; masada zarflar ve telefon; Sadık bir polisin yanında; Tarık ve Şebnem ifade veriyor",
     [MEKAN_IC, SADIK, TARIK, SEBNEM],
     "TAM 4 kişi · sade karakol odası · masada birkaç kapalı, YAZISIZ kahverengi ZARF ve siyah bir TELEFON (ekranı görünmüyor) · Sadık başı önde, yanında AMBLEMSİZ polis · Tarık ve Şebnem masanın karşısında ifade veriyor, mahcup · rozet, arma, yazı YOK",
     ("Sahne: sade, eski bir karakol odası: gri metal masa, sandalyeler, yeşil yağlı boyalı duvar, bir dosya dolabı; hiçbir tabela, "
      "pano, yazı, bayrak, arma YOK. Birinci referanstan yalnız boya dokusu ve sıcak renk; kompozisyonunu alma. Kadrajda TAM 4 kişi: "
      "Sadık, bir polis memuru, Tarık, Şebnem."),
     [("Masanın üstünde delil olarak birkaç kapalı, YAZISIZ kahverengi ZARF ve siyah, sade bir CEP TELEFONU (ekranı aşağı dönük)."),
      ("Sadık (ikinci referansın yüzü ve kıyafeti: " + SADIK_K + "): masanın bir yanında ayakta, başı önde, omuzları çökük; yanında " + POLIS + "."),
      ("Tarık (üçüncü referansın yüzü ve kıyafeti: " + TARIK_K + ") ve Şebnem (dördüncü referansın yüzü ve kıyafeti: " + SEBNEM_K
       + "): masanın karşısında oturuyor, ifade veriyorlar; ikisi de mahcup, gergin, birbirine bakmıyor.")],
     [KALABALIK, "Kelepçe yok; sahne sakin ve ağırbaşlı."])
kare(84, "K76", "Karar (uzaklaştır): sabah Cihangir; kapının eşiğinde isimsiz zarf; arkada Sadık sırt çantasıyla merdivenlerden iniyor",
     [MERDIVEN, SADIK],
     "TAM 1 kişi · SABAH Cihangir · ön planda bir apartman kapısının eşiğinde kapalı, YAZISIZ, isimsiz kahverengi ZARF · arkada uzakta Sadık sırtında SIRT ÇANTASIYLA merdivenlerden aşağı iniyor, sırtı dönük",
     ("Sahne: birinci referanstaki Cihangir merdivenleri, ama SABAH: serin, pembe-mavi sabah ışığı, sokak lambaları sönük. Kadrajda "
      "TAM 1 kişi: Sadık (uzakta, küçük)."),
     [("Ön planda, merdivenin yanındaki eski bir apartmanın ahşap kapısının eşiğinde, kapalı, YAZISIZ, isimsiz kahverengi bir ZARF."),
      ("Sadık (ikinci referansın kıyafeti: " + SADIK_K + "; önlüksüz, sırtında eski bir SIRT ÇANTASI): arkada, merdivenlerden aşağı, "
       "denize doğru iniyor; sırtı bize dönük, başı önde; yalnız at kuyruğu ve çantası seçiliyor.")],
     ["Sahne sakin, hüzünlü. Her kişinin İKİ kolu, İKİ eli var."])
kare(85, "K77", "Karar (dosyayı sakla): büro; Peri'nin çekmecesi yarı açık, içinde Sadık'ın telefonu; masada zarf", [BURO_A],
     "insan YOK · büro akşam · Peri'nin masasının ÇEKMECESİ yarı açık, içinde siyah bir TELEFON (ekranı görünmüyor) · masanın üstünde kapalı, YAZISIZ kahverengi ZARF · masa lambası yanıyor",
     ("Sahne: birinci referanstaki büro, akşam, Peri'nin masası yakından. Kadrajda TAM 0 kişi: insan yok."),
     [("Masanın ÇEKMECESİ yarı açık; içinde siyah, sade bir CEP TELEFONU yatıyor (ekranı aşağı dönük, görünmüyor). Masanın üstünde, "
       "lambanın ışığında, kapalı, YAZISIZ, kalın kahverengi bir ZARF; yanında boş bir kahve fincanı.")],
     [AKSAM, "Kadrajda kimse yok."])
kare(86, "K78", "Karar (gerçeği söyle): Şebnem'in kapısında Peri zarfını uzatıyor; Şebnem alıyor, yüzünde rahatlama",
     [MEKAN_IC, PBAS, PK1, SEBNEM],
     "TAM 2 kişi · bir apartman dairesinin kapı eşiği · Peri (palto, kırmızı eşarp; temiz) YAZISIZ kahverengi ZARFI uzatıyor · Şebnem (ev hâlinde, sade açık renk hırka; aynı dikilmiş sarı saç) zarfı iki eliyle alıyor, yüzünde RAHATLAMA · yazı yok",
     ("Sahne: Cihangir'de eski bir apartman dairesinin açık kapısı, öğlen; kapının iç tarafında sıcak, sade bir antre. Birinci "
      "referanstan yalnız boya dokusu ve sıcak renk; kompozisyonunu alma. Kadrajda TAM 2 kişi: Peri ve Şebnem."),
     [("Peri (ikinci referansın yüzü; kıyafeti üçüncü referanstaki kart gibi, temiz: " + P_KASE + "): kapının dış tarafında, bir eliyle "
       "kapalı, YAZISIZ, kahverengi bir ZARFI uzatıyor; yüzü ciddi ama sıcak."),
      ("Şebnem (dördüncü referansın yüzü: kısa, dağınık, dikilmiş sapsarı saç; bugün evinde, aşçı ceketi yerine sade, açık renk bir "
       "hırka): kapının eşiğinde, zarfı iki eliyle alıyor; omuzları gevşemiş, gözleri nemli, yüzünde derin bir RAHATLAMA.")],
     [PERI_CEK, KALABALIK])

# ================================================================ KART AFİŞİ
yaz(87, "KART_V4", "Kart afişi: Falcı", "kart afişi", [KUYTU, PBAS, PK1, CENGO, SERIT4],
    "TAM 6 kişi · Peri önde kameraya yürüyor, deve tüyü palto + kırmızı eşarp, süet çizme · Cengo yanında, nazar boncuğu, komik · arkada 4 kişi düz tek sıra, eşit boy ve ışık, ciddi (Feraye, Sadık, Tarık, Rana) · yöntem nesneleri YOK · alt %28 boş ahşap zemin · yazı yok",
    [TARZ, KARTLAR,
     ("Bir dedektif hikâyesinin afişi; ipucusuz, hareketli, eğlenceli. Mekân: birinci referanstaki Kuytu Kafe, öğleden sonra; alçak "
      "tavan, sarkık sarı ampuller, kitap rafı, pencereden gün ışığı. Kadrajda TAM 6 kişi. Kadrodaki herkes kafenin ahşap döşemesinin "
      "üstünde, ayakları yere basıyor."),
     ("Önde, kameraya doğru yürüyen Peri (ikinci referansın yüzü; kıyafet üçüncü referanstaki kart gibi: " + P_KASE + "): uzun, "
      "kendinden emin adımlarla; paltonun etekleri ve kırmızı eşarbın uçları yürüyüşle hafifçe dalgalanıyor; bir eli belinde; yüzü üç "
      "çeyrek, iki göz görünüyor, gizemli yarım gülümseme."),
     ("Peri'nin yanında, bir adım geride Cengo (dördüncü referansın yüzü ve kıyafeti: " + C_K + "): bir eliyle boynundaki nazar boncuğunu "
      "tutmuş, omzunun üstünden kuşkuyla arkaya bakıyor; kaşları kalkık, gülünç."),
     ("Arkada, tek düz sıra hâlinde, eşit aralıkla, aynı boyda, aynı ışıkta dört kişi, beşinci referanstaki yüzlerle (soldan sağa): "
      "Feraye, Sadık, Tarık, Rana. Dördü de yan yana, aynı hizada, kıpırdamadan ayakta duruyor; ciddi ve temkinli, kimse gülmüyor; "
      "öne bakıyor; elleri boş ve yanlarında. Sadık'ın tepsisi YOK, Rana'nın kartları YOK, Tarık'ın telefonu ve smoothie'si YOK."),
     ("Görselde OLMAYACAKLAR: telefon, zarf, yeşil kitap, not kâğıdı, para, fincan, tepsi, tarot kartı, telve, şal başta, kamera, polis. "
      "Kimse telveli değil."),
     ("Düzen: kişiler kadrajda KÜÇÜK ve YUKARIDA; Peri'nin çizmeleri dahil herkesin ayakları kadrajın yukarıdan %72'sinin içinde "
      "bitiyor. Alt %28'de yalnız kafenin boş ahşap döşemesi; orada kimse ve hiçbir nesne yok."),
     PERI_CEK, PERI_EN, KALABALIK, "Çıplaklık yok.", YAZI, "Görselin oranı TAM 9:16, dikey (941×1672)."],
    satir=["Kart afişi bir satıra bağlı değildir; vaka bitince \"Arkadaşına öner\" kartının arka planı olur (GOMME-21). Codex bu "
           "bölümü istem metnine katmaz.", "", "- *kart*: vakayı oynamamış birine gösterilir — Nurcan yüzeyi."],
    ust_ek=" · GOMME-21…27, BILGI-14…16: kadro = Peri, Cengo + müşteri Feraye + üç şüpheli (Sadık, Tarık, Rana); şüpheliler eşit; yöntem nesneleri yasak; Peri'nin dekolteli temeli verilmez (baş kırpığı + kart).")
