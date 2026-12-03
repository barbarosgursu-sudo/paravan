# V2 Parti 3a istemleri (ifade figürleri, hâller, nesneli pozlar, nedime; G30–G56) — kalıp uretim/v5/uret_istem_parti3a.py
# (ISTEM-11, ISTEM-14, ISTEM-19, ISTEM-20, ISTEM-51). Yalnız satırların istediği ifadeler (SATIR-35; satir_resim.md).
# 3 Aralık 2026, Oğuz Bey'in bilgisayarı. Çalıştır: python -I uret_istem_parti3a.py
import re, os, sys
V2 = os.path.dirname(os.path.abspath(__file__))
SR = open(os.path.join(V2, "satir_resim.md"), encoding="utf-8").read()


def satirlar(anahtar):
    m = re.search(r"^### " + re.escape(anahtar) + r" \(\d+ satır\)\n(.*?)(?=^### |^## |\Z)", SR, re.S | re.M)
    if not m:
        sys.exit("satır yok: " + anahtar)
    ls = [l for l in m.group(1).strip().split("\n") if l.startswith("- ")]
    return "\n".join(ls[:8])


TARZ = ("Yarı gerçekçi dijital illüstrasyon, boyalı görsel roman karakter çizimi. Gerçek insan oranları, ama fotoğraf değil: "
        "belirgin, temiz kontur çizgileri, yumuşak boyalı gölgeler, sıcak ve canlı renkler. Animasyon filmi afişi ile modern "
        "çizgi roman arası bir tarz. Anime değil, çocuk çizgi filmi değil, fotoğraf değil.")
SON_REF = ("Son referans YALNIZ bitmiş çizim tarzı örneğidir: boya dokusu, ince kontur, yumuşak gölgeler, yüz çiziminin "
           "gerçekçiliği, renkler ve ölçek onun gibi olsun. Oradaki kişinin yüzünü, saçını, kıyafetini ve pozunu ALMA. "
           "Karikatür değil: doğal yüz oranları, abartısız ifade.")
YAZI = "Görselde hiçbir yazı, harf, rakam, logo ya da etiket olmasın."
ORAN_F = "Görselin oranı TAM 4:5, dikey (1122×1402)."
BAKIS = ("Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Gözler kadrajın soluna, yatay "
         "bakıyor; yukarı, aşağı ya da kameraya değil. Profil değil: uzaktaki göz de açıkça görünüyor.")
SAC = "Saçın dış çizgisi toplu ve net: arka plana taşan ince tek teller, havada kıvrılan uçlar yok."
PERI_CEK = "Çekicilik: en üst seviyede zarif ve seksi; dekolte, belin inceliği, kalçanın ve bacağın hattı korunur. Çıplaklık yok."
PERI_CEK_FELAKET = ("Çekicilik: felaket hâlinde bile seksi ve komik; dekolte, belin inceliği ve bacağın hattı korunur. "
                    "Çıplaklık yok.")
KOL = ("Kollar ve eller gövdenin dış çizgisinin içinde kalıyor: hiçbir el yana ya da öne uzanmıyor, kollar kavuşmuyor "
       "(oyunda yanındaki kişiye değer).")
KART = "Kart YALNIZ kıyafetin kesimi, boyu ve rengi içindir; kartın çizim tarzını, ışığını, yüzünü ve pozunu ALMA."
SATIRBAS = ("`arac_satir_resim.js` (3 Aralık 2026, V2 dört kapı yolu: 0 ortu dogru · 1 vale zayif · 2 terzi lal · "
            "3 defne tolga). Codex bu bölümü istem metnine katmaz.")


def kadraj(zemin):
    return ("Kadraj: DİKEY 4:5. Tek kişi, ayakta, kadrajın ortasında. Uyluk ortasından yukarısı; başın tepesinin üstünde ince "
            f"bir boşluk. Arka plan: düz, tek renk {zemin}; gölgesiz, dokusuz, lekesiz, renk geçişi yok (bilgisayarda doldurulmuş "
            "tek renk gibi); hiçbir nesne yok.")


def yaz(n, baslik, ust, refs, anahtar, kontrol, govde):
    out = [f"# G{n} — {baslik}", ""] + ust + ["", "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", ""]
    out += [f"{i}. `{p}` — {d}" for i, (p, d) in enumerate(refs, 1)]
    out += ["", "## Satırlar", "", SATIRBAS, "", satirlar(anahtar)]
    out += ["", "## Kontrol", "", kontrol, "", "## İstem", "", "```text", "\n\n".join(p for p in govde if p), "```", ""]
    with open(os.path.join(V2, "prompts", f"G{n}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("yazıldı", n, anahtar)


R = "../referanslar/"
GOVDE_K = (R + "tarz_govde_kadin.jpg", "YALNIZ ölçek ve kadraj (başı silik)")
PBAS = ("referanslar/peri_tayyor_bas.png", "Peri'nin başı (onaylı G20'nin baş kırpığı; G20 dekolteli, bütün hâli verilmez)")
PKART = ("onayli/G1.png", "Peri'nin kıyafet kartı (zümrüt yeşili tayyör): YALNIZ kıyafetin kesimi, boyu ve rengi; yüzü, pozu alınmaz")

TAYYOR = ("kart referansındaki kıyafet, aynen: ZÜMRÜT YEŞİLİ ince yün tayyör; KISA, belden oturan, TEK DÜĞMELİ ceket, ceketin "
          "altında bluz YOK; aynı yeşilden DAR KALEM ETEK, dizin hemen üstünde. Kartta görünmeyen: ceketin V yakası DERİN, dekoltesi "
          "belirgin. İnce ten rengi çorap, kırmızı stiletto (bu kadrajda görünmez).")
PERI = {
    "tayyor": dict(sac="ensede SIKI, düzgün bir TOPUZ", taki="TEK, küçük bir İNCİ küpe", kiy=TAYYOR,
                   temel="peri.tayyor.normal", cek=PERI_CEK),
    "kremali": dict(sac="topuzu yarı çözülmüş, tutam tutam BEYAZ KREMA ve birkaç fıstık yeşili krema parçası yapışmış",
                    taki="TEK, küçük bir İNCİ küpe",
                    kiy=("az önce beş katlı bir düğün pastasının içine oturmuş: kart referansındaki zümrüt yeşili tayyör (bluzsuz, derin V "
                         "yaka, dar kalem etek) baştan aşağı BEYAZ KREMAYA bulanmış; ceketin omuzlarında, kollarında ve eteğinde kalın krema "
                         "lekeleri, yer yer fıstık yeşili krema ve pasta kırıntısı; yanağında ve burnunun ucunda birer krema lekesi. "
                         "Yüz tanınır ve güzel."),
                    temel="peri.tayyor.normal", cek=PERI_CEK_FELAKET),
    "ortulu": dict(sac="topuzu dağılmış, saçında birkaç küçük BEYAZ KREMA lekesi kalmış",
                   taki="TEK, küçük bir İNCİ küpe",
                   kiy=("kremalı tayyörün üstüne, omuzlarından dizlerine kadar BEYAZ, büyük, keten bir otel MASA ÖRTÜSÜNE sarınmış: örtü "
                        "pelerin gibi omuzlarından sarkıyor, önünü bir eliyle göğsünün önünde kapalı tutuyor; örtünün kenarında ince, "
                        "dantelsiz bir kıvrım; örtünün aralığından zümrüt yeşili tayyörün kremalı yakası ve kalem eteğin ucu görünüyor. "
                        "Örtüde yazı, amblem, desen YOK."),
                   temel="peri.ortulu.normal", cek=PERI_CEK_FELAKET),
}


def peri(n, set_, ifade_key, baslik, poz, ifade, ayiran, kontrol, ek=None, ref_ek=None, nesne=False):
    p = PERI[set_]
    ust = [f"- tür: figür · anahtar: `peri.{set_}.{ifade_key}`",
           "- önce hazır olmalı: G1 (kart), `referanslar/peri_tayyor_bas.png` (hazır)" + (f", {ref_ek[0].split('/')[1][:-4]}" if ref_ek else ""),
           "- zemin: açık bej (`zemin.tsv`)"]
    refs = [PBAS, GOVDE_K, PKART] + ([ref_ek] if ref_ek else [])
    govde = [
        ("Birinci referans Peri'nin başıdır: aynı yüz, aynı kızıl-kahve saç rengi, ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ "
         "ölçek ve kadraj içindir (başı bilerek silindi); oradaki kıyafeti ve pozu alma. Düz açık bej arka plan. Çizim tarzı "
         "boyalı, sıcak, dokulu; onaylı Peri resimleri gibi."),
        "Üçüncü referans kıyafet kartıdır: kıyafet kart nasılsa öyle. " + KART,
        ("Dördüncü referans bu hâlin onaylı temelidir: örtü, krema ve saçın hâli ONUN AYNISI; değişen yalnız poz ve ifade."
         if ref_ek else ""),
        f"Peri'nin kıyafeti: {p['kiy']} Saçı {p['sac']}. Takıları: {p['taki']}; başka takı yok.",
        f"Poz: TAM İKİ KOL, İKİ EL. {poz}" + ("" if nesne else f" {KOL}"),
        BAKIS, f"İfade: {ifade}",
        f"Bu ifadeyi {p['temel']}'den ayıran: {ayiran}" if ayiran else "",
        ek or "", p["cek"], SAC, kadraj("açık bej"), YAZI, ORAN_F]
    yaz(n, f"Peri, {set_}, {baslik}", ust, refs, f"peri.{set_}.{ifade_key}", kontrol, govde)


CENGO_KIY = ("Kıyafet: kart referansındaki kıyafet, aynen: ona BİR BEDEN KÜÇÜK gelen KOYU LACİVERT takım, ceketin kolları bileklerinden "
             "KISA; BEYAZ gömlek; boynunda koyu BORDO KRAVAT; ceketin göğüs cebinden ince bir telin ucu görünüyor. Kadrajın SAĞ "
             "tarafında kalan bileğinde, kısa kolun altından görünen renkli boncuklu, ucuz, çocuk işi bileklik. Kısa sakal, koyu "
             "dalgalı dağınık saç.")
CTEMEL = ("onayli/G21.png", "Cengo temel figürü (onaylı G21; yüz, saç, takım, kravat, bileklik)")
CKART = ("onayli/G2.png", "kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz")


def cengo(n, ifade_key, baslik, poz, ifade, ayiran, kontrol, nesne=False):
    ust = [f"- tür: figür · anahtar: `cengo.takim.{ifade_key}`", "- önce hazır olmalı: G21, G2 (onaylı)",
           "- zemin: açık bej (`zemin.tsv`). Bileklik SOL bilekte = kameraya bakınca kadrajın SAĞ tarafında (KAR-24)."]
    govde = [
        ("Birinci referans görseldeki adamın (Cengo) AYNISI: aynı yüz, saç, sakal, takım, kravat ve bileklik; aynı çizim tarzı, aynı "
         "düz açık bej arka plan, aynı ölçek ve kadraj. İkinci referans kıyafet kartıdır: " + KART + " Değişen yalnız poz ve ifade."),
        CENGO_KIY,
        f"Poz: TAM İKİ KOL, İKİ EL. {poz}" + ("" if nesne else f" {KOL} Elleri boş."),
        BAKIS, f"İfade: {ifade}", f"Bu ifadeyi cengo.takim.normal'den ayıran: {ayiran}",
        SAC, kadraj("açık bej"), "Çıplaklık yok.", YAZI, ORAN_F]
    yaz(n, f"Cengo, takım, {baslik}", ust, [CTEMEL, CKART], f"cengo.takim.{ifade_key}", kontrol, govde)


KONUK = {"mujgan": ("Müjgan Hanım", "G3", "gri-mavi"), "defne": ("Defne", "G4", "gri-mavi"),
         "lal": ("Lâl Hanım", "G5", "açık bej"), "tolga": ("Tolga", "G8", "açık bej")}


def konuk(n, kim, ifade_key, baslik, poz, ifade, ayiran, kontrol, nesne=False, ek=""):
    ad, tem, zemin = KONUK[kim]
    ust = [f"- tür: figür · anahtar: `{kim}.{ifade_key}`", f"- önce hazır olmalı: {tem} (onaylı temel)", f"- zemin: {zemin} (`zemin.tsv`)"]
    refs = [(f"onayli/{tem}.png", f"{ad} temel figürü (onaylı {tem})")]
    eller = "" if nesne else f" {KOL} Elleri boş."
    govde = [
        (f"Birinci referans görseldeki kişinin ({ad}) AYNISI: aynı yüz, saç, kıyafet ve takılar; aynı çizim tarzı, aynı ölçek ve "
         f"kadraj. Arka plan düz {zemin}. Değişen yalnız poz ve ifade."),
        ek,
        f"Poz: TAM İKİ KOL, İKİ EL. {poz}{eller}",
        BAKIS, f"İfade: {ifade}", f"Bu figürü {kim}.normal'den ayıran: {ayiran}",
        SAC, kadraj(zemin), "Çıplaklık yok.", YAZI, ORAN_F]
    yaz(n, f"{ad}, {baslik}", ust, refs, f"{kim}.{ifade_key}", kontrol, govde)


EL_BEL = "Bir eli belinde; öbür kolu gövdesinin yanında, eli gevşek."
CENE = "Bir elinin parmak uçları çenesinin altında, dirseği gövdesine yakın; öbür kolu gövdesinin yanında."
ONDE = "İki kolu gövdesinin önünde aşağıda, elleri belinin önünde hafifçe birbirine değiyor (kavuşmuyor); omuzları hafif düşük."
KAS = ("tek kaşı belirgin biçimde kalkık, dudağının bir ucu alaycı bir yarım gülümsemeyle yukarıda: \"ciddi misin?\" Takılan, "
       "iğneleyici ama sevimli. Ağzı kapalı.")
MERAK = "meraklı, dikkatle dinliyor; kaşları hafif yukarıda, başı azıcık yana eğik, gözler canlı. Dudakları kapalı."
UTAN = ("mahcup, biraz bozulmuş: gözleri hafif aşağıda ama kadrajın soluna, dudakları kapalı ve hafif büzük, yanakları hafif "
        "kızarık. Yenik değil, sevimli.")
SASIR = ("şaşkın: gözleri iri açılmış, kaşları yukarıda, ağzı hafif aralık (küçük bir \"o\"); bir an donakalmış, komik ama zarif.")
SINIR = ("sinirli, kızgın: kaşları çatık, burun kanatları hafif açık, dudakları sıkılı; gözleri parlıyor. Bağırmıyor, dişlerini "
         "sıkıyor.")

# ---------------- Peri, tayyör
peri(30, "tayyor", "kas", "kaşı kalkık", EL_BEL, KAS, "kaş belirgin kalkık, gülümseme alaycı ve tek taraflı.",
     "kaş belirgin kalkık · zümrüt yeşili tayyör, bluzsuz derin V · sıkı topuz, tek inci küpe · eller BOŞ · zemin açık bej")
peri(31, "tayyor", "merakli", "meraklı, soruyor", CENE, MERAK, "başı yana eğik, kaşlar meraklı, parmak uçları çenede; alay yok.",
     "parmak uçları çenede · meraklı yüz, ağız kapalı · tayyör · eller BOŞ · zemin açık bej")
peri(32, "tayyor", "sasirmis", "şaşırmış (kapı çalınıyor)",
     "İki eli göğsünün önünde, avuçları hafif açık, parmakları aralık, dirsekleri gövdeye yakın; omuzları hafif kalkmış.",
     SASIR, "gözler iri, ağız aralık, eller göğüs önünde açık; gülümseme yok.",
     "şaşkın yüz, ağız aralık · eller göğsün önünde, avuçlar hafif açık · tayyör · zemin açık bej")
peri(33, "tayyor", "utanmis", "mahcup (zayıf kanıt)", ONDE, UTAN, "omuzlar düşük, bakış hafif aşağı, dudak büzük; eller önde birleşiyor.",
     "mahcup yüz · eller önde (kavuşmuyor) · tayyör · eller BOŞ · zemin açık bej")
peri(34, "tayyor", "aci", "içi acıyor, ciddi",
     "Bir eli göğsünün üstünde, avucu kalbinin hizasında, dirseği gövdeye yakın; öbür kolu gövdesinin yanında.",
     ("ciddi, düşünceli ve hafifçe kederli: kaşları ortada hafif yukarı, gözleri sakin ve derin, dudakları kapalı, gülümseme yok. "
      "Bir annenin sakinliğinin ardındaki şeyi sezmiş."),
     "gülümseme yok, kaşlar hafif kederli, el göğüste.",
     "ciddi, kederli yüz · bir el göğüste · tayyör · zemin açık bej")
# ---------------- Peri, kremalı (pastadan sonra)
peri(35, "kremali", "sinirli", "kremalı, sinirli (pastadan sonra)",
     "Bir eliyle yanağındaki kremayı silmek üzere, parmakları kremalı; öbür eli belinde, dirseği gövdeye yakın.",
     SINIR + " Baştan aşağı krema; onurunu toplamaya çalışıyor.",
     "tayyör ve saç KREMAYA bulanmış; kaşlar çatık, dudaklar sıkılı.",
     "tayyör baştan aşağı BEYAZ KREMA, yer yer fıstık yeşili krema · topuz yarı çözük, saçta krema · yanakta krema · kaşlar çatık · zemin açık bej")
# ---------------- Peri, örtülü (masa örtüsüne sarılı)
peri(36, "ortulu", "normal", "masa örtüsüne sarılı (bu hâlin temeli)",
     "Bir eli örtünün iki ucunu göğsünün önünde, çenesinin altında kapalı tutuyor; öbür kolu örtünün altında, gövdesinin yanında.",
     "yorgun ama toparlanmış; sakin, dudaklarında belli belirsiz, kendine gülen bir gülümseme.", "",
     "BEYAZ keten masa örtüsü omuzlardan dizlere, pelerin gibi, yazısız · aralıktan kremalı zümrüt yeşili tayyör görünüyor · saçta krema lekesi, topuz dağınık · bir el örtüyü göğüste tutuyor · zemin açık bej",
     ek="Bu hâlin temelidir: öbür ifadeler bu hâlde çizilecek.", nesne=True)
ORTU = ("onayli/G36.png", "örtülü hâlin onaylı temeli (masa örtüsü, kremalı saç): örtü ve saçın hâli bunun gibi")
peri(37, "ortulu", "kas", "örtülü, kaşı kalkık",
     "Bir eli örtünün uçlarını göğsünün önünde tutuyor; öbür eli belinde, örtünün altından.",
     KAS, "kaş belirgin kalkık, gülümseme alaycı ve tek taraflı.",
     "kaş kalkık · beyaz masa örtüsü (G36 gibi) · zemin açık bej", ref_ek=ORTU, nesne=True)
peri(38, "ortulu", "sasirmis", "örtülü, şaşırmış",
     "Bir eli örtünün uçlarını göğsünün önünde sıkıca tutuyor; öbür eli ağzının önünde, parmak uçları dudaklarına yakın, dirseği gövdeye yakın.",
     SASIR, "gözler iri, ağız aralık, bir el ağzın önünde.",
     "şaşkın yüz · bir el ağzın önünde · beyaz masa örtüsü (G36 gibi) · zemin açık bej", ref_ek=ORTU, nesne=True)
peri(39, "ortulu", "sinirli", "örtülü, sinirli",
     "İki eliyle örtünün uçlarını göğsünün önünde sıkıca kavramış, dirsekleri gövdeye yakın.",
     SINIR, "kaşlar çatık, dudaklar sıkılı; örtüyü sıkıca kavramış.",
     "sinirli yüz · iki el örtüyü göğüste kavramış · beyaz masa örtüsü (G36 gibi) · zemin açık bej", ref_ek=ORTU, nesne=True)
peri(40, "ortulu", "utanmis", "örtülü, mahcup",
     "Bir eli örtünün uçlarını çenesinin altında tutuyor; öbür eli örtünün altından, gövdesinin önünde aşağıda.",
     UTAN, "bakış hafif aşağı, dudak büzük, yanaklar kızarık.",
     "mahcup yüz · beyaz masa örtüsü (G36 gibi) · zemin açık bej", ref_ek=ORTU, nesne=True)
# ---------------- Cengo, takım
cengo(41, "kas", "kaşı kalkık", "Bir eli pantolonunun cebinde; öbür kolu gövdesinin yanında, eli gevşek.",
      "tek kaşı kalkık, dudağının bir ucu alaycı bir yarım gülümsemeyle yukarıda; takılan, hınzır.",
      "tek kaş belirgin kalkık, gülümseme tek taraflı.", "kaş kalkık · lacivert takım, bordo kravat · tel, bileklik · zemin açık bej")
cengo(42, "gulen", "gülen", "Bir eli ensesini kaşıyor, dirseği gövdeye yakın; öbür eli pantolonunun cebinde.",
      "geniş, sıcak, dişleri görünen bir gülümseme; gözleri kısılmış, keyifli.", "dişleri görünen geniş gülümseme, bir el ensede.",
      "geniş gülümseme · el ensede · lacivert takım, bordo kravat · bileklik · zemin açık bej")
cengo(43, "yumusak", "yumuşak", "Bir eli kravatının düğümünde, onu hafifçe gevşetmiş; öbür kolu gövdesinin yanında, eli gevşek.",
      "yumuşak, sevecen, biraz mahcup; gözleri sıcak, küçük, içten bir gülümseme; kaşları hafif yukarıda.",
      "gözler sıcak, gülümseme küçük ve içten; alay yok; kravat hafif gevşek.",
      "yumuşak yüz · kravat hafif gevşek · lacivert takım · bileklik · zemin açık bej")
cengo(44, "buket", "elinde gelin buketi",
      ("Bir eliyle göğsünün önünde, bel hizasında küçük, yuvarlak, BEYAZ bir GELİN BUKETİ tutuyor (beyaz güller ve yeşil yapraklar, "
       "sapları beyaz saten kurdeleyle sarılı); buketi şaşkınlıkla kendinden biraz uzak tutar gibi, ama el kadrajın İÇİNDE. Öbür eli "
       "avucu yukarı açık, gövdesinin yanında: \"neden ben?\""),
      "şaşkın ve komik bir isyan: kaşları yukarıda, ağzı hafif açık, yarım bir gülümseme; \"bu buketler hep beni bulur\".",
      "elinde gelin buketi, kaşlar yukarıda, öbür avuç açık.",
      "elde küçük, yuvarlak, BEYAZ gelin buketi (beyaz gül, saten kurdele) · öbür avuç açık · lacivert takım, bordo kravat · bileklik · zemin açık bej",
      nesne=True)
# ---------------- Müjgan
konuk(45, "mujgan", "kas", "süzüyor, kaşı kalkık",
      "Bir eli belinde; öbür elinin parmakları başının üstündeki güneş gözlüğünün sapında, dirseği gövdeye yakın.",
      ("tek kaşı kalkık, karşısındakini baştan aşağı süzüyor; dudaklarında ince, küçümseyen bir gülümseme: \"siz şey değil "
       "misiniz?\""), "tek kaş kalkık, süzen bakış, eli gözlüğünde.",
      "süzen yüz, tek kaş kalkık · bir el gözlükte · platin uzun saç, krem ipek elbise, altın zincir · zemin gri-mavi")
konuk(46, "mujgan", "ofkeli", "öfkeli, telaşlı",
      "Bir eli yumruk, göğsünün önünde; öbür kolu gövdesinin yanında, gergin, parmakları açık.",
      "öfkeli ve telaşlı: kaşları sert çatık, gözleri parlak, ağzı açık konuşuyor, yanakları kızarık; kızının düğünü elden gidiyor.",
      "ağız açık, kaşlar çatık, yumruk göğüste.",
      "öfkeli yüz, ağız açık · yumruk göğüste · platin uzun saç, krem ipek elbise · zemin gri-mavi")
# ---------------- Defne
konuk(47, "defne", "gergin", "gergin",
      "Kollarını gövdesinin önünde sıkıca kavuşturmuş, parmakları kolunu kavrıyor; omuzları gergin.",
      "gergin, savunmada: dudakları sıkılı, çenesi kasılmış, gözleri dikkatli ve kaçamak; sakin görünmeye çalışıyor ama zorlanıyor.",
      "kollar sıkıca kavuşuk, çene kasılmış.",
      "gergin yüz · kollar sıkıca kavuşuk · siyah omuz boyu saç, ince gözlük, beyaz ipek gömlek, bej pantolon · zemin gri-mavi")
konuk(48, "defne", "itiraf", "itiraf (patlıyor)",
      "İki eli göğsünün önünde, avuçları yukarı açık, parmakları gergin; omuzları kalkık.",
      ("patlıyor, itiraf ediyor: kaşları yukarı ve ortada birleşik, gözleri nemli ve parlak, ağzı açık; \"tamam! gelinliği ben "
       "aldım!\" Öfke ve rahatlama bir arada."),
      "avuçlar açık, ağız açık, gözler nemli.",
      "itiraf eden yüz, ağız açık, gözler nemli · avuçlar yukarı açık · beyaz ipek gömlek · zemin gri-mavi")
konuk(49, "defne", "panik", "panik, yalınayak",
      "Bir eliyle omzundan kaymış gömleğini tutuyor; öbür eli gövdesinin yanında, parmakları gergin; bedeni hafif öne, kaçacakmış gibi.",
      "panik içinde: gözleri iri ve korkulu, kaşları yukarıda, ağzı açık: \"annem bilmeyecek!\"",
      "gömlek bir omzundan kaymış, gözler korkulu, beden kaçmaya hazır.",
      "panik yüz · beyaz ipek gömlek bir OMZUNDAN KAYMIŞ (çıplaklık yok, omuz görünür) · saç dağılmış · yalınayak (bu kadrajda görünmez) · zemin gri-mavi",
      ek="Defne kaçarken: ipek gömleği bir omzundan kaymış (yalnız omuz görünür), saçı dağılmış; ayakları çıplak, bu kadrajda görünmez.")
konuk(50, "defne", "bardak", "elinde su bardağı (sıkıyor)",
      ("Bir eliyle göğsünün önünde, bel hizasında ince, uzun, CAM bir SU BARDAĞI tutuyor (yarısı su, yazısız); parmakları bardağı "
       "sıkıca kavramış, eklemleri beyazlamış; öbür kolu gövdesinin yanında, gergin."),
      "sakin görünmeye çalışan ama içi kaynayan: dudakları ince bir çizgi, gözleri soğuk, çenesi kasılmış.",
      "elinde bardağı sıkıyor, çene kasılmış.",
      "elde ince uzun CAM su bardağı, yarısı su, yazısız, parmaklar sıkıca kavramış · beyaz ipek gömlek · zemin gri-mavi", nesne=True)
# ---------------- Lâl
konuk(51, "lal", "kas", "kaşı kalkık (kim olduğunu kestiremiyor)", CENE,
      ("karşısındakini tanır gibi ama emin değil: tek kaşı kalkık, gözleri kısılmış, dudaklarında ince, bilmiş bir gülümseme; "
       "\"siz… Pervin?\""), "tek kaş kalkık, gözler kısık, parmak uçları çenede.",
      "tek kaş kalkık, gözler kısık · parmak uçları çenede · kabarık bembeyaz saç, iri yuvarlak siyah gözlük, koyu mor kalem elbise, makas kolye · zemin açık bej")
konuk(52, "lal", "sinirli", "sinirli (hırsız yaptılar)", EL_BEL,
      "sinirli ve kırgın: kaşları çatık, dudakları sıkılı ve kırmızı, burun kanatları açık; başı dik, gururlu.",
      "kaşlar çatık, dudaklar sıkılı, başı dik; gülümseme yok.",
      "sinirli yüz · bir el belde · kabarık beyaz saç, iri siyah gözlük, mor elbise · zemin açık bej")
konuk(53, "lal", "kilif", "elinde siyah elbise kılıfı",
      ("Bir koluna, dirseğinin üstünden aşağı sarkan uzun, SİYAH, fermuarlı bir ELBİSE KILIFI asmış (askısı parmaklarında, kılıf "
       "kapalı, yazısız, etiketsiz); öbür kolu gövdesinin yanında. Kılıf kadrajın içinde, gövdesinin yanında aşağı iniyor."),
      "sakin, ağırbaşlı, hafif muzip; dudaklarında küçük, bilmiş bir gülümseme.",
      "kolunda kapalı siyah elbise kılıfı.",
      "kolda uzun, SİYAH, kapalı, fermuarlı elbise kılıfı, yazısız · kabarık beyaz saç, iri siyah gözlük, mor elbise · zemin açık bej",
      nesne=True)
# ---------------- Tolga
konuk(54, "tolga", "sinirli", "sinirli, savunmada",
      "Tableti göğsüne bastırmış, bir koluyla sarılmış (ekran içe dönük, görünmüyor); öbür elinin işaret parmağı kendi göğsünü gösteriyor: \"ben mi?\"",
      "alınmış ve sinirli: kaşları yukarı ve çatık, ağzı açık itiraz ediyor, yanakları kızarık.",
      "ağız açık itiraz, kaşlar çatık, parmak kendi göğsünde.",
      "itiraz eden yüz · tablet göğse bastırılmış, ekran GÖRÜNMÜYOR · parmak kendi göğsünde · kulaklık, papyon, turuncu yelek · zemin açık bej",
      nesne=True)

# ---------------- Nedime (yeni konuk, temel + zemin denemesi) ve kartı
NEDIME_TARIF = ("Nedime: yirmi dört yaşında, gelinin arkadaşı; neşeli, dedikoducu, saf. İNCE ve uzun boylu. UZUN, ince yüzlü; "
                "açık kahve gözler, hafif çekik kaşlar. Saçı AÇIK KUMRAL, UZUN ve DÜMDÜZ, sırtına iniyor, ortadan ayrılmış; kâkül "
                "YOK. Üstünde PEMBE SATEN bir NEDİME ELBİSESİ: kalın askılı, düz kare yakalı, belden oturan, eteği dizin altında. "
                "Kulaklarında küçük inci küpeler. Gözlük, çil, kâkül YOK. Gizem'e (bal rengi kâküllü, çilli), Dilek'e (V6, siyah "
                "küt kâküllü), Eylül'e (V6, koyu kestane) ve Defne'ye (siyah omuz boyu, gözlüklü) benzemiyor: nedime açık kumral, "
                "uzun dümdüz saçlı, kâkülsüz, uzun yüzlü.")
for ad, zem, dz, dosya in [("G55", "açık bej", "G55z (gri-mavi)", "G55"), ("G55z", "gri-mavi", "asıl G55 (açık bej)", "G55z")]:
    asil = ad == "G55"
    out = [f"# {ad} — Nedime, normal (temel)" + ("" if asil else " — ZEMİN DENEMESİ (gri-mavi)"), "",
           "- tür: figür · anahtar: `nedime.normal`", "- önce hazır olmalı: yok",
           (f"- zemin denemesi: {dz}; kesilip saç kenarı temiz olan seçilir (H4)" if asil else
            f"- zemin denemesi: {dz}; bu dosya yalnız zemin rengiyle ayrılır (H4)"),
           "- görünüş: `adaylar.tsv` (3 Aralık 2026; `arac_benzerlik.js 2` GEÇTİ), form §16. Karelerde (K21, K22, K25, K33) dört "
           "nedimenin önündeki bu.", "",
           "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", "",
           "1. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ tarz, ölçek, kadraj (başı silik)",
           "2. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği (kişi, kıyafet, poz alınmaz)", "",
           "## Satırlar", "", SATIRBAS, "", satirlar("nedime.normal"), "",
           "## Kontrol", "",
           f"yirmi dört yaşında · İNCE, uzun boylu · UZUN ince yüz · AÇIK KUMRAL UZUN DÜMDÜZ saç, kâkül YOK · PEMBE SATEN nedime elbisesi, kalın askılı, kare yaka, dizin altında · küçük inci küpe · eller boş · Gizem'e, Dilek'e, Eylül'e, Defne'ye benzemiyor · zemin {zem}",
           "", "## İstem", "", "```text",
           "\n\n".join([TARZ,
                        ("Referans görsel YALNIZ çizim tarzı, renk, ölçek ve kadraj içindir. Başı bilerek silindi: yüzü sıfırdan, "
                         "aşağıdaki tarife göre çiz; referanstaki kişinin bedenini, kıyafetini ve POZUNU alma. Bu yepyeni, kimseye "
                         "benzemeyen bir kişi."),
                        NEDIME_TARIF,
                        f"Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde; öbür eli göğsünün önünde, parmakları elbisenin askısında. {KOL} Elleri boş.",
                        BAKIS,
                        "İfade: neşeli, sır veren bir dedikoducu; kaşları hafif yukarıda, dudaklarında şımarık, bilmiş bir gülümseme.",
                        SAC,
                        "Boya dokusu yüzde, saçta ve ışıkta; kumaş pürüzsüz, yumuşak geçişli.",
                        kadraj(zem), "Çıplaklık yok.", SON_REF, YAZI, ORAN_F]),
           "```", ""]
    with open(os.path.join(V2, "prompts", f"{dosya}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("yazıldı", dosya)

out = ["# G56 — Nedime (kıyafet kartı)", "",
       "- tür: kıyafet kartı (oyuna GÖMÜLMEZ; ISTEM-17, SATIR-8) · anahtar: yok",
       "- önce hazır olmalı: G55 (onaylı temel). Karelerde nedimeler bu kartla çizilir.", "",
       "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", "",
       "1. `onayli/G55.png` — nedimenin onaylı temeli: YÜZ, SAÇ, belden yukarı kıyafet ve ÇİZİM TARZI buradan; pozu alınmaz",
       "2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ tam boy ölçek (başı silik); kıyafeti, pozu alınmaz",
       "3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği", "",
       "## Kontrol", "",
       "TAM BOY · belden yukarısı G55 gibi (açık kumral uzun düz saç, pembe saten elbise, kalın askı, kare yaka) · etek DİZİN ALTINDA · PEMBE SATEN, alçak topuklu, burnu kapalı ayakkabı · çorap yok · eller boş · zemin açık gri",
       "", "## İstem", "", "```text",
       "\n\n".join([
           ("KIYAFET KARTI: bu resim kıyafetin ölçü resmidir. Kadraj TAM BOY, TEK KİŞİ: başın tepesinden ayakkabının altına kadar "
            "bütün beden kadrajda; ayaklar KESİLMİYOR, ayakkabının altında ince bir boşluk var. Önden, dimdik ayakta, ağırlık iki "
            "ayakta; kollar gövdenin yanında, hafif açık, kıyafetin önünü kapatmıyor. Yüz sakin ve nötr, hafif yana bakıyor, kameraya "
            "değil. Arka plan: düz, tek renk açık gri; gölgesiz, dokusuz, hiçbir nesne yok."),
           ("Birinci referans bu kişinin onaylı resmidir: aynı yüz, aynı saç, aynı beden yapısı; belden yukarısı ONUN AYNISI; boyalı "
            "çizim tarzı, sıcak ışık ve renkler onun gibi. Bu kart yalnız belden aşağısını tamamlar. Bu resim katalog ya da moda "
            "çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok. İkinci referans YALNIZ tam boy ölçek içindir; başı "
            "bilerek silindi, oradaki kıyafeti ve pozu alma."),
           ("Kıyafet: PEMBE SATEN nedime elbisesi, kalın askılı, düz kare yakalı, belden oturan (temeldeki gibi); eteği düz, hafif "
            "dökümlü, dizin hemen ALTINDA bitiyor; çorap yok. Ayaklarında PEMBE SATEN, alçak topuklu, burnu kapalı ayakkabı. "
            "Kulaklarında küçük inci küpeler. Çanta, buket, pirinç YOK."),
           "Boya dokusu yüzde, saçta ve ışıkta; kumaş pürüzsüz, yumuşak geçişli (köşeli kırışık, buruşturulmuş kâğıt ya da folyo dokusu yok).",
           SON_REF, "İKİ kolu, İKİ eli var; eller boş.", "Çıplaklık yok.", YAZI, "Görselin oranı TAM 2:3, dikey (1024×1536)."]),
       "```", ""]
with open(os.path.join(V2, "prompts", "G56.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out))
print("yazıldı G56")
