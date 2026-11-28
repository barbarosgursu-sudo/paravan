# V4 Parti 3a istemleri (ifade figürleri ve nesneli pozlar, G31–G64) — kalıp uretim/v5/uret_istem_parti3a.py (ISTEM-11, ISTEM-14,
# ISTEM-19, ISTEM-20, ISTEM-51). Yalnız satırların istediği ifadeler (SATIR-35; satir_resim.md). 28 Kasım 2026, Oğuz Bey'in
# bilgisayarı. Çalıştır: python -I uret_istem_parti3a.py
import re, os, sys
V4 = os.path.dirname(os.path.abspath(__file__))
SR = open(os.path.join(V4, "satir_resim.md"), encoding="utf-8").read()


def satirlar(anahtar):
    m = re.search(r"^### " + re.escape(anahtar) + r" \(\d+ satır\)\n(.*?)(?=^### |^## |\Z)", SR, re.S | re.M)
    if not m:
        sys.exit("satır yok: " + anahtar)
    ls = [l for l in m.group(1).strip().split("\n") if l.startswith("- ")]
    return "\n".join(ls[:8])


YAZI = "Görselde hiçbir yazı, harf, rakam, logo ya da etiket olmasın."
ORAN_F = "Görselin oranı TAM 4:5, dikey (1122×1402)."
BAKIS = ("Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Gözler kadrajın soluna, yatay "
         "bakıyor; yukarı, aşağı ya da kameraya değil. Profil değil: uzaktaki göz de açıkça görünüyor.")
BAKIS_ASAGI = ("Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Gözler ELİNDEKİ nesneye, aşağıya "
               "bakıyor (göz kapakları hafif inik ama gözler görünüyor). Profil değil.")
BAKIS_YUKARI = ("Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Başı hafif geriye kalkık, gözler "
                "kadrajın sol ÜST köşesine, tavana doğru bakıyor. Profil değil.")
SAC = "Saçın dış çizgisi toplu ve net: arka plana taşan ince tek teller, havada kıvrılan uçlar yok."
PERI_CEK = "Çekicilik: en üst seviyede zarif ve seksi; dekolte, belin inceliği, kalçanın ve bacağın hattı korunur. Çıplaklık yok."
PERI_CEK_FELAKET = ("Çekicilik: en üst seviyede seksi ve komik, ikisi aynı anda; telveye bulanmış hâlde bile dekolte, belin inceliği ve "
                    "bacağın hattı korunur. Acı ya da aşağılanma yok. Çıplaklık yok.")
KOL = ("Kollar ve eller gövdenin dış çizgisinin içinde kalıyor: hiçbir el yana ya da öne uzanmıyor, kollar kavuşmuyor "
       "(oyunda yanındaki kişiye değer).")
KART = "Kart YALNIZ kıyafetin kesimi, boyu ve rengi içindir; kartın çizim tarzını, ışığını, yüzünü ve pozunu ALMA."
SATIRBAS = ("`arac_satir_resim.js` (28 Kasım 2026, V4 dört kapı yolu: 0 soz dogru · 1 aksam zayif · 2 ilham tarik · "
            "3 cozmez4 rana; konuk görünüşleri değiştikten sonra yeniden). Codex bu bölümü istem metnine katmaz.")
AYAK = "Ayaklarında diz üstü kahverengi süet çizme, çorap yok (bu kadrajda görünmez; bu vakada kırmızı stiletto yok)."


def kadraj(zemin):
    return ("Kadraj: DİKEY 4:5. Tek kişi, ayakta, kadrajın ortasında. Uyluk ortasından yukarısı; başın tepesinin üstünde ince "
            f"bir boşluk. Arka plan: düz, tek renk {zemin}; gölgesiz, dokusuz, lekesiz, renk geçişi yok (bilgisayarda doldurulmuş "
            "tek renk gibi); hiçbir nesne yok.")


def yaz(n, baslik, ust, refs, anahtar, kontrol, govde):
    out = [f"# G{n} — {baslik}", ""] + ust + ["", "## Referanslar (bu sırayla ekle; istemdeki \"birinci referans\" = 1.)", ""]
    out += [f"{i}. `{p}` — {d}" for i, (p, d) in enumerate(refs, 1)]
    out += ["", "## Satırlar", "", SATIRBAS, "", satirlar(anahtar)]
    out += ["", "## Kontrol", "", kontrol, "", "## İstem", "", "```text", "\n\n".join(p for p in govde if p), "```", ""]
    with open(os.path.join(V4, "prompts", f"G{n}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("yazıldı", n, anahtar)


R = "../referanslar/"
GOVDE_K = (R + "tarz_govde_kadin.jpg", "YALNIZ ölçek ve kadraj (başı silik)")
PBAS = ("referanslar/peri_kase_bas.png", "Peri'nin başı (onaylı G21'in baş kırpığı; yaka ve dekolte yok)")
TELVE = ("kahve TELVESİNE bulanmış: palto ve altındaki kısa siyah triko elbise baştan aşağı ıslak, üstlerinde koyu kahverengi, "
         "çamur gibi TELVE lekeleri ve topakları; paltonun önü AÇIK, kuşağı çözülmüş sarkıyor; elbisenin V yakası DERİN; boynundaki "
         "kırmızı ipek eşarp ise TERTEMİZ, lekesiz (fal şakası); yanaklarında birkaç telve lekesi, yüz yine tanınır ve güzel. " + AYAK)
SAL = ("Omuzlarına Feraye'nin şalı sarılmış: mor, ince yünlü, iri ŞAL DESENLİ (paisley), uçları saçaklı bir şal; şalın altından "
       "telveli palto ve kırmızı eşarp görünüyor.")

PERI = {
    "kase": dict(kart=("onayli/G1.png", "Peri'nin kıyafet kartı (deve tüyü kaşe palto + kırmızı eşarp): YALNIZ kıyafetin kesimi, boyu ve rengi; yüzü, pozu alınmaz"),
                 sac="açık, omuzlarına dökülen iri, dalgalı bukleler", taki="büyük, ince altın halka küpeler",
                 kiy=("kart referansındaki kıyafet, aynen: uzun, deve tüyü rengi kaşe palto, beli kuşakla bağlı, geniş devrik yakalı, "
                      "KAPALI; boynunda kırmızı ipek eşarp, iki ucu göğsünün önünde. Kartta görünmeyen: kuşak belini iyice inceltiyor; "
                      "yakanın arasından kısa siyah triko elbisenin V yakası belli belirsiz görünüyor. " + AYAK),
                 temel="peri.kase.normal", cek=PERI_CEK),
    "kase_acik": dict(kart=("onayli/G2.png", "Peri'nin kıyafet kartı (kısa siyah triko elbise, paltosuz): YALNIZ kıyafetin kesimi, boyu ve rengi; yüzü, pozu alınmaz"),
                      sac="açık, omuzlarına dökülen iri, dalgalı bukleler", taki="büyük, ince altın halka küpeler",
                      kiy=("kart referansındaki kıyafet, aynen: kısa, siyah, ince triko elbise, vücuda oturan, uzun kollu, eteği dizin "
                           "üstünde; boynunda kırmızı ipek eşarp. PALTO YOK. Kartta görünmeyen: V yaka DERİN, dekoltesi belirgin; eşarbın "
                           "uçları dekoltenin iki yanından sarkıyor, dekolteyi örtmüyor. " + AYAK),
                      temel="peri.kase_acik.normal", cek=PERI_CEK),
    "telveli": dict(kart=("onayli/G1.png", "Peri'nin kıyafet kartı (palto + eşarp): YALNIZ kıyafetin kesimi ve rengi; bu hâlde palto ve elbise TELVELİ"),
                    sac="darmadağın, içinde koyu kahverengi TELVE topakları", taki="büyük, ince altın halka küpeler",
                    kiy=TELVE, temel="peri.kase.normal", cek=PERI_CEK_FELAKET),
    "salli": dict(kart=("onayli/G1.png", "Peri'nin kıyafet kartı (palto + eşarp): YALNIZ kıyafetin kesimi ve rengi; bu hâlde telveli, üstünde mor şal"),
                  sac="darmadağın, içinde hâlâ birkaç TELVE topağı", taki="büyük, ince altın halka küpeler",
                  kiy=TELVE + " " + SAL, temel="peri.salli.normal", cek=PERI_CEK_FELAKET),
}


def peri(n, set_, ifade_key, baslik, poz, ifade, ayiran, kontrol, ek=None, ref_ek=None, nesne=False, bakis=BAKIS):
    p = PERI[set_]
    kart_no = p["kart"][0].split("/")[1][:-4]
    ust = [f"- tür: figür · anahtar: `peri.{set_}.{ifade_key}`",
           f"- önce hazır olmalı: {kart_no} (kart), `{PBAS[0]}` (hazır)" + (f", {ref_ek[0].split('/')[1][:-4]}" if ref_ek else ""),
           "- zemin: açık bej (`zemin.tsv`)"]
    refs = [PBAS, GOVDE_K, p["kart"]] + ([ref_ek] if ref_ek else [])
    govde = [
        ("Birinci referans Peri'nin başıdır: aynı yüz, aynı kızıl-kahve saç rengi, ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ "
         "ölçek ve kadraj içindir (başı bilerek silindi); oradaki kıyafeti ve pozu alma. Düz açık bej arka plan. Çizim tarzı "
         "boyalı, sıcak, dokulu; parlak airbrush ya da pin-up DEĞİL; onaylı Peri resimleri gibi."),
        "Üçüncü referans kıyafet kartıdır: kıyafet kart nasılsa öyle. " + KART,
        ("Dördüncü referans bu hâlin onaylı temelidir: kıyafet, telve, şal ve saçın hâli ONUN AYNISI; değişen yalnız poz ve ifade."
         if ref_ek else ""),
        f"Peri'nin kıyafeti: {p['kiy']} Saçı {p['sac']}. Takıları: {p['taki']}.",
        f"Poz: TAM İKİ KOL, İKİ EL. {poz}" + ("" if nesne else f" {KOL}"),
        bakis, f"İfade: {ifade}",
        f"Bu ifadeyi {p['temel']}'den ayıran: {ayiran}" if ayiran else "",
        ek or "", p["cek"], SAC, kadraj("açık bej"), YAZI, ORAN_F]
    yaz(n, f"Peri, {set_}, {baslik}", ust, refs, f"peri.{set_}.{ifade_key}", kontrol, govde)


C_KIY = ("Kıyafet: kart referansındaki kıyafet, aynen: eskimiş kahverengi deri ceket, önü açık; düz siyah tişört; koyu kot. Boynunda "
         "ince deri ipte tek bir mavi NAZAR BONCUĞU. Ceketin göğüs cebinden ince bir telin ucu görünüyor. Kadrajın SAĞ tarafında kalan "
         "bileğinde renkli boncuklu, ucuz, çocuk işi bileklik.")


def cengo(n, ifade_key, baslik, poz, ifade, ayiran, kontrol):
    ust = [f"- tür: figür · anahtar: `cengo.deri.{ifade_key}`", "- önce hazır olmalı: G23, G3 (onaylı)",
           "- zemin: açık bej (`zemin.tsv`). Bileklik SOL bilekte = kameraya bakınca kadrajın SAĞ tarafında (KAR-24)."]
    refs = [("onayli/G23.png", "Cengo temel figürü (onaylı G23)"),
            ("onayli/G3.png", "kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz")]
    govde = [
        ("Birinci referans görseldeki adamın (Cengo) AYNISI: aynı yüz, saç, sakal, kıyafet, nazar boncuğu ve bileklik; aynı çizim tarzı, "
         "aynı düz açık bej arka plan, aynı ölçek ve kadraj. İkinci referans kıyafet kartıdır: " + KART + " Değişen yalnız poz ve ifade."),
        C_KIY, f"Poz: TAM İKİ KOL, İKİ EL. {poz} {KOL} Elleri boş.",
        BAKIS, f"İfade: {ifade}", f"Bu ifadeyi cengo.deri.normal'den ayıran: {ayiran}",
        SAC, kadraj("açık bej"), "Çıplaklık yok.", YAZI, ORAN_F]
    yaz(n, f"Cengo, deri, {baslik}", ust, refs, f"cengo.deri.{ifade_key}", kontrol, govde)


KONUK = {"feraye": ("Feraye Hanım", "G6", "açık bej"), "sadik": ("Sadık", "G7", "açık bej"),
         "tarik": ("Tarık Bey", "G8", "açık bej"), "rana": ("Rana", "G9", "açık bej"),
         "sebnem": ("Şebnem Hanım", "G11", "gri-mavi")}


def konuk(n, kim, ifade_key, baslik, poz, ifade, ayiran, kontrol, nesne=False, ek="", bakis=BAKIS):
    ad, tem, zemin = KONUK[kim]
    ust = [f"- tür: figür · anahtar: `{kim}.{ifade_key}`", f"- önce hazır olmalı: {tem} (onaylı temel)", f"- zemin: {zemin} (`zemin.tsv`)"]
    refs = [(f"onayli/{tem}.png", f"{ad} temel figürü (onaylı {tem})")]
    eller = "" if nesne else f" {KOL} Elleri boş."
    govde = [
        (f"Birinci referans görseldeki kişinin ({ad}) AYNISI: aynı yüz, saç, kıyafet ve takılar; aynı çizim tarzı, aynı ölçek ve "
         f"kadraj. Arka plan düz {zemin} (referanstaki zemin rengi farklıysa bu renge geç). Değişen yalnız poz ve ifade."),
        ek,
        f"Poz: TAM İKİ KOL, İKİ EL. {poz}{eller}",
        bakis, f"İfade: {ifade}", f"Bu figürü {kim}.normal'den ayıran: {ayiran}",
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
FINCAN = ("küçük, beyaz, kulplu bir Türk kahvesi FİNCANI (içi telveli, desensiz, yazısız)")

# ---------------- Peri, kase
peri(31, "kase", "kas", "kaşı kalkık", EL_BEL, KAS, "kaş belirgin kalkık, gülümseme alaycı ve tek taraflı.",
     "kaş belirgin kalkık · palto kapalı, kırmızı eşarp · eller BOŞ · saç açık · zemin açık bej")
peri(32, "kase", "merakli", "meraklı", CENE, MERAK, "başı yana eğik, kaşlar meraklı, parmak uçları çenede; alay yok.",
     "parmak uçları çenede · meraklı yüz, ağız kapalı · palto, eşarp · eller BOŞ · zemin açık bej")
peri(33, "kase", "utanmis", "mahcup (zayıf kanıt)", ONDE, UTAN, "omuzlar düşük, bakış hafif aşağı, dudak büzük; eller önde birleşiyor.",
     "mahcup yüz · eller önde (kavuşmuyor) · palto, eşarp · eller BOŞ · zemin açık bej")
peri(34, "kase", "fincan", "boş fincanın içine bakıyor",
     ("Bir elinde, göğsünün önünde, " + FINCAN + " tutuyor; fincanı kendine doğru hafif eğmiş, içine bakıyor; öbür eli fincanın "
      "altında, tabak gibi açık. Dirsekleri gövdeye yakın; fincan kadrajın içinde."),
     "fala inanmayan ama merakına yenilmiş bir kadın: kaşları hafif kalkık, dudaklarında belli belirsiz, kendi kendine gülen bir ifade.",
     "elinde beyaz fincan, gözler fincanın içinde.",
     "bir elde beyaz, desensiz, yazısız kahve fincanı, öbür el altında · gözler fincana · palto, eşarp · zemin açık bej",
     nesne=True, bakis=BAKIS_ASAGI)
peri(35, "kase", "kamera", "tavandaki kameraya bakıyor",
     "Bir eli belinde; öbür eliyle yukarıyı, kadrajın sol üst köşesini işaret parmağıyla hafifçe gösteriyor, dirseği gövdeye yakın, el kadrajın içinde.",
     "dikkatli, bir şey çözmüş bir dedektif: gözleri kısık, dudakları kapalı, kaşları hafif çatık.",
     "baş hafif yukarıda, gözler tavana, bir parmak yukarıyı gösteriyor.",
     "baş hafif geriye kalkık, gözler kadrajın sol ÜST köşesine · bir el yukarıyı gösteriyor, kadrajın içinde · palto, eşarp · zemin açık bej",
     nesne=True, bakis=BAKIS_YUKARI)
# ---------------- Peri, kase_acik
peri(36, "kase_acik", "kas", "kaşı kalkık", EL_BEL, KAS, "kaş belirgin kalkık, gülümseme alaycı ve tek taraflı.",
     "kaş belirgin kalkık · PALTO YOK, kısa siyah triko · dekolte derin · eller BOŞ · zemin açık bej")
peri(37, "kase_acik", "merakli", "meraklı", CENE, MERAK, "başı yana eğik, kaşlar meraklı, parmak uçları çenede; alay yok.",
     "parmak uçları çenede · meraklı yüz · PALTO YOK · eller BOŞ · zemin açık bej")
# ---------------- Peri, telveli (hâl temeli)
peri(38, "telveli", "kas", "telveye bulanmış, kaşı kalkık (bu hâlin temeli)",
     "Bir eli belinde; öbür eli yanağındaki bir telve lekesini başparmağıyla siliyor, dirseği gövdeye yakın.",
     KAS + " Telveye bulanmış ama onurunu kaybetmemiş.",
     "palto ve elbise TELVELİ, saçta telve; eşarp tertemiz; kaş kalkık.",
     "palto ve kısa siyah elbise baştan aşağı koyu kahverengi TELVE lekeli · paltonun önü açık, kuşak çözük · saçta telve topakları · kırmızı eşarp TERTEMİZ · kaş kalkık · zemin açık bej",
     ek="Bu hâlin temelidir.")
# ---------------- Peri, salli
peri(39, "salli", "normal", "telveli, mor şala sarınmış (bu hâlin temeli)",
     "İki eli şalın iki ucunu göğsünün önünde tutuyor; dirsekleri gövdeye yakın.",
     "yorgun ama toparlanmış; sakin, dudaklarında belli belirsiz bir gülümseme.", "",
     "omuzlarda mor, iri ŞAL DESENLİ, saçaklı şal · altında TELVELİ palto ve elbise · kırmızı eşarp temiz · saçta telve · eller şalın uçlarında · zemin açık bej",
     ek="Bu hâlin temelidir: öbür ifadeler aynı hâlde çizilecek.", nesne=True,
     ref_ek=("onayli/G38.png", "telveli hâlin onaylı temeli (telvenin yeri ve miktarı bunun gibi)"))
SALLI = ("onayli/G39.png", "şallı hâlin onaylı temeli (şal, telve ve saçın hâli bunun gibi)")
peri(40, "salli", "kas", "şallı, kaşı kalkık", "Bir eli şalın ucunu göğsünün önünde tutuyor; öbür eli belinde, şalın altından.",
     KAS, "kaş belirgin kalkık, gülümseme alaycı ve tek taraflı.",
     "kaş kalkık · mor desenli şal omuzlarda (G39 gibi) · telve · zemin açık bej", ref_ek=SALLI, nesne=True)
peri(41, "salli", "kiskanc", "şallı, kıskanç",
     "İki kolu göğsünün önünde, şalın üstünden sıkıca kavuşturulmuş; omuzları hafif kalkık.",
     ("kıskanç ve inkâr eden: dudakları büzülmüş, çenesi hafif yukarıda, gözleri yana kaçmış (kadrajın soluna), kaşları hafif çatık; "
      "\"umurumda değil\" der gibi ama belli ki umurunda."),
     "kollar şalın üstünden kavuşturulmuş, dudak büzük, göz yana kaçık.",
     "kıskanç yüz, dudak büzük · kollar şalın üstünden kavuşuk · telve · zemin açık bej", ref_ek=SALLI, nesne=True)
peri(42, "salli", "sasirmis", "şallı, şaşırmış",
     "Bir eli şalın ucunu göğsünün önünde tutuyor; öbür elinin parmak uçları açık ağzının önünde.",
     "şaşırmış: gözleri iri açılmış, kaşları yukarıda, ağzı hafif açık.",
     "gözler iri, ağız hafif açık, parmaklar ağzın önünde.",
     "şaşkın yüz · parmaklar ağzın önünde · şal (G39 gibi) · telve · zemin açık bej", ref_ek=SALLI, nesne=True)
# ---------------- Cengo, deri
cengo(43, "gulen", "gülen", "Bir eli kotunun cebinde; öbür eli ensesinde, saçını hafifçe karıştırıyor, dirseği gövdeye yakın.",
      "geniş, sıcak, dişleri görünen bir gülümseme; gözleri kısılmış, keyifli.", "dişleri görünen geniş gülümseme, bir el ensede.",
      "geniş gülümseme · deri ceket, nazar boncuğu · tel, bileklik · zemin açık bej")
cengo(44, "kas", "kaşı kalkık", "Bir eli kotunun cebinde; öbür kolu gövdesinin yanında, eli gevşek.",
      "tek kaşı kalkık, dudağının bir ucu alaycı bir yarım gülümsemeyle yukarıda; takılan, hınzır.",
      "tek kaş belirgin kalkık, gülümseme tek taraflı.", "kaş kalkık · deri ceket, nazar boncuğu · tel, bileklik · zemin açık bej")
cengo(45, "yumusak", "yumuşak", "Bir eli boynundaki nazar boncuğunu parmaklarının arasında tutuyor, dirseği gövdeye yakın; öbür kolu gövdesinin yanında.",
      "yumuşak, sevecen, biraz mahcup; gözleri sıcak, küçük içten bir gülümseme; alay yok.",
      "gözler sıcak, gülümseme küçük ve içten; eli nazar boncuğunda.",
      "yumuşak yüz · eli nazar boncuğunda · deri ceket · bileklik · zemin açık bej")
# ---------------- Gizem
GBAS = ("../v3/referanslar/gizem_bas.png", "Gizem'in başı (Vaka 3 onaylı G9'un baş kırpığı)")
GK4 = ("onayli/G4.png", "Gizem'in kıyafet kartı (hardal fitilli kadife gömlek, beyaz tişört, kot): YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz")
G_KADIFE = ("Kıyafet: kart referansındaki kıyafet, aynen: hardal sarısı fitilli kadife gömlek, önü açık; altında beyaz tişört; mavi "
            "kot pantolon. Kulaklarında küçük altın halka küpeler. Kırmızı hiçbir şey yok.")
G_BAS_CUMLE = ("Birinci referans görseldeki kadının (Gizem) AYNISI: aynı yüz, bal rengi kâküllü dalgalı saç, çiller, pembe-mercan ruj. "
               "İkinci referans kıyafet kartıdır: kıyafet kart nasılsa öyle. " + KART + " Çizim tarzı boyalı, sıcak, dokulu.")
yaz(46, "Gizem, kadife4, işveli", ["- tür: figür · anahtar: `gizem.kadife4_isveli`", "- önce hazır olmalı: G4 (kart)",
                                    "- zemin: açık bej (`zemin.tsv`). Oyunda düz `gizem.kadife4` yok; bu hâl doğrudan karttan."],
    [GBAS, GK4, (R + "tarz_ornek_kadin.jpg", "YALNIZ çizim tarzı örneği")], "gizem.kadife4_isveli",
    "işveli, muzip yüz · bir el saçında · hardal fitilli kadife gömlek açık, beyaz tişört, kot · bal rengi kâküllü saç, çil · zemin açık bej",
    [G_BAS_CUMLE, G_KADIFE,
     f"Poz: TAM İKİ KOL, İKİ EL. Bir eli saçının bir tutamını parmağına doluyor, dirseği gövdeye yakın; öbür kolu gövdesinin yanında. {KOL} Elleri boş.",
     BAKIS, "İfade: işveli, cilveli, muzip: dudaklarında şımarık bir gülümseme, başı hafif yana eğik, gözleri parlıyor; fal baktırmaya hevesli.",
     "Çekicilik: genç, sevimli, cilveli; abartısız.", SAC, kadraj("açık bej"), "Çıplaklık yok.", YAZI, ORAN_F])
yaz(47, "Gizem, kadife4, kahve tepsisi", ["- tür: figür · anahtar: `gizem.kadife4_kahve`", "- önce hazır olmalı: G4 (kart)",
                                          "- zemin: açık bej (`zemin.tsv`)"],
    [GBAS, GK4, (R + "tarz_ornek_kadin.jpg", "YALNIZ çizim tarzı örneği")], "gizem.kadife4_kahve",
    "iki elde küçük yuvarlak tepsi, üstünde TAM ÜÇ fincan sade Türk kahvesi (beyaz, desensiz, tabaklı) · hardal kadife gömlek · zemin açık bej",
    [G_BAS_CUMLE, G_KADIFE,
     ("Poz: TAM İKİ KOL, İKİ EL. İki eliyle göğsünün önünde, bel hizasında küçük, yuvarlak, pirinç renkli bir TEPSİ taşıyor; "
      "tepside TAM ÜÇ küçük, beyaz, desensiz, tabaklı Türk kahvesi FİNCANI (köpüksüz, koyu kahve). Dirsekleri gövdeye yakın; tepsi "
      "kadrajın içinde."),
     BAKIS, "İfade: neşeli, biraz mahcup bir gülümseme: \"köpüksüz oldu, kusura bakmayın\".",
     SAC, kadraj("açık bej"), "Çıplaklık yok.", YAZI, ORAN_F])
yaz(48, "Gizem, kırmızı, işveli", ["- tür: figür · anahtar: `gizem.kirmizi_isveli`", "- önce hazır olmalı: G24 (onaylı temel)",
                                   "- zemin: açık bej (`zemin.tsv`)"],
    [("onayli/G24.png", "Gizem'in kırmızı elbiseli onaylı temeli (G24)")], "gizem.kirmizi_isveli",
    "işveli, kendinden emin yüz · bir el belde, öbürü saçında · KIRMIZI vücuda oturan elbise · zemin açık bej",
    [("Birinci referans görseldeki kadının (Gizem) AYNISI: aynı yüz, bal rengi kâküllü dalgalı saç, çiller, kırmızı elbise ve küpeler; "
      "aynı çizim tarzı, ölçek ve kadraj. Arka plan düz açık bej. Değişen yalnız poz ve ifade."),
     f"Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde; öbür eli saçını omzunun arkasına atıyor, dirseği gövdeye yakın. {KOL} Elleri boş.",
     BAKIS, "İfade: işveli, kendinden emin, hafif alaycı: \"her kadının çantasında bir kırmızı elbise olur, tatlım\"; yarım gülümseme, tek kaşı hafif kalkık.",
     "Bu figürü gizem.kirmizi'den ayıran: el saçında, kendinden emin işveli yüz.",
     "Çekicilik: genç, sevimli, kendinden emin; elbise vücudunu sarıyor, abartısız.", SAC, kadraj("açık bej"), "Çıplaklık yok.", YAZI, ORAN_F])
# ---------------- Feraye
konuk(49, "feraye", "cokmus", "çökmüş (itiraf ediyor)", ONDE,
      "çökmüş, yakalanmış: omuzları düşük, gözleri yorgun ve nemli, sürmesi biraz akmış, kaşları yukarı ve ortada birleşik; neşesi kaçmış.",
      "omuzlar düşük, eller önde, yüz yıkık; gülümseme yok.", "çökmüş yüz · eller önde (kavuşmuyor) · mor desenli şal, boncuklar · zemin açık bej")
konuk(50, "feraye", "dertli", "dertli (anlatıyor)",
      "Bir eli göğsünün üstünde, yüzüklü parmakları açık; öbür kolu gövdesinin yanında.",
      "dertli, kırgın: kaşları yukarı ve ortada birleşik, ağzının kenarları aşağıda; gösterişli ama samimi bir dram.",
      "kaşlar dertli, el göğüste; gülümseme yok.", "dertli yüz · el göğüste · şal, boncuklar, yüzükler · zemin açık bej")
konuk(51, "feraye", "fal", "fincana bakıp fal söylüyor",
      ("Bir elinde, göğsünün önünde, ağzı kendine dönük " + FINCAN + " tutuyor; öbür elinin yüzüklü işaret parmağı fincanın içini "
       "gösteriyor. Dirsekleri gövdeye yakın; fincan kadrajın içinde."),
      "gizemli, kendinden emin bir falcı: gözleri fincanın içinde, kaşları hafif kalkık, dudaklarında bilmiş bir gülümseme.",
      "elinde fincan, gözler fincanın içinde, parmak gösteriyor.",
      "bir elde beyaz, yazısız kahve fincanı, öbür el içini gösteriyor · gözler fincanda · şal, boncuklar · zemin açık bej",
      nesne=True, bakis=BAKIS_ASAGI)
konuk(52, "feraye", "fincan", "fincanı tabağına ters çeviriyor",
      ("İki eliyle göğsünün önünde, bel hizasında: bir elinde beyaz bir kahve TABAĞI, öbür eliyle küçük beyaz FİNCANI tabağın "
       "üstüne AĞZI AŞAĞI kapatmış, ters çeviriyor (fincanın dibi yukarıda). Dirsekleri gövdeye yakın."),
      "ciddi, ritüel yapan bir falcı; dudakları kapalı, hafif gülümsüyor.", "fincan tabağa ters kapatılıyor.",
      "bir elde beyaz tabak, öbür elle fincan AĞZI AŞAĞI tabağa kapatılmış · yazısız · şal · zemin açık bej",
      nesne=True, bakis=BAKIS_ASAGI)
konuk(53, "feraye", "kacamak", "kaçamak (yüzüklerini çeviriyor)",
      "İki eli göğsünün önünde, bel hizasında: bir elinin parmaklarıyla öbür elinin parmağındaki iri yüzüğü çeviriyor; dirsekleri gövdeye yakın.",
      "kaçamak, yalan söyleyen: gözleri yana kaçmış (kadrajın soluna ama karşısındakinin gözüne değil), dudaklarında gergin bir gülümseme.",
      "parmaklar yüzüğü çeviriyor, gözler kaçamak.", "yüzük çeviren eller · gözler kaçamak · şal, boncuklar · zemin açık bej")
konuk(54, "feraye", "ofkeli", "öfkeli", "Bir eli yumruk, göğsünün önünde, yüzükleri parlıyor; öbür kolu gövdesinin yanında, gergin.",
      "öfkeli: kaşları sert çatık, sürmeli gözleri parlak, ağzı açık bağırıyor, yüzü kızarık.",
      "ağız açık, kaşlar çatık, yumruk göğüste.", "öfkeli yüz · yüzüklü yumruk göğüste · şal, boncuklar · zemin açık bej")
# ---------------- Rana
konuk(55, "rana", "alayci", "alaycı", "Bir eli belinde; öbür elinin parmakları gümüş hilal kolyesinde, dirseği gövdeye yakın.",
      "alaycı, kendinden emin, üstten bakan: tek kaşı kalkık, koyu mor dudaklarında ince, iğneleyici bir gülümseme.",
      "tek kaş kalkık, iğneleyici gülümseme, eli kolyede.", "alaycı yüz · el kolyede · kâkül, tek örgü, burun halkası · zemin açık bej")
konuk(56, "rana", "kart", "tarot kartı karıştırıyor",
      ("İki eli göğsünün önünde, bel hizasında: arkası koyu yeşil, desenli (yazısız) bir TAROT DESTESİNİ iki eli arasında karıştırıyor; "
       "kartların yalnız ARKASI görünüyor, yüzleri görünmüyor. Dirsekleri gövdeye yakın."),
      "sakin, gizemli, kendine dalmış; dudaklarında belli belirsiz bir gülümseme.", "elinde karıştırılan tarot destesi, gözler kartlarda.",
      "iki elde tarot destesi, yalnız ARKALARI görünüyor, yazısız · kâkül, örgü · zemin açık bej", nesne=True, bakis=BAKIS_ASAGI)
# ---------------- Sadık
konuk(57, "sadik", "itiraf", "itiraf (yakalanmış)", ONDE,
      "yakalanmış, itiraf eden: omuzları çökük, gözleri yere yakın ama kadrajın soluna, dudakları titrek, yanakları kızarık; kibarlığı kalmış.",
      "omuzlar çökük, eller önde, yüz utanç dolu.", "itiraf eden yüz · eller önde (kavuşmuyor) · bordo tişört, belden önlük · zemin açık bej")
konuk(58, "sadik", "kova", "ağzına kadar dolu telve kovası taşıyor",
      ("İki eliyle gövdesinin önünde, bel hizasında, ağzına kadar koyu kahverengi KAHVE TELVESİYLE dolu, metal, saplı bir KOVA "
       "taşıyor; kovanın ağırlığıyla hafif öne eğilmiş. Kova kadrajın içinde."),
      "işine odaklı, sessiz; dudakları kapalı, nötr.", "iki elde dolu telve kovası.",
      "iki elde ağzına kadar telve dolu metal kova · bordo tişört, belden siyah önlük · at kuyruğu · zemin açık bej", nesne=True)
konuk(59, "sadik", "tepsi", "elinde tepsi",
      ("Bir eliyle göğsünün önünde, bel hizasında yuvarlak, pirinç renkli bir SERVİS TEPSİSİ taşıyor; tepside iki küçük, beyaz, "
       "tabaklı kahve fincanı; öbür eli tepsinin kenarında, dengeliyor."),
      "kibar, hizmete hazır; hafif, sakin bir gülümseme.", "elinde fincanlı tepsi.",
      "pirinç tepside 2 beyaz, yazısız fincan · bordo tişört, belden önlük · at kuyruğu · zemin açık bej", nesne=True)
# ---------------- Şebnem
konuk(60, "sebnem", "gergin", "gergin", "Kollar göğsünün önünde sıkıca kavuşturulmuş; omuzları kalkık.",
      "gergin, tedirgin: gözleri iri ve kuşkulu, kaşları hafif çatık, dudakları sıkılı; kamera gülümsemesi yok.",
      "kollar sıkı kavuşuk, gülümseme yok, gözler kuşkulu.", "gergin yüz · kollar kavuşuk · dikilmiş sarı saç, kırmızı yakalı aşçı ceketi · zemin gri-mavi")
konuk(61, "sebnem", "kasik", "elinde tahta kaşık",
      ("Bir elinde, göğsünün önünde, uzun, sade bir TAHTA KAŞIK tutuyor (kaşık temiz, dokunulmamış); öbür eli belinde."),
      "televizyon gülümsemesi ama gözleri yorgun; dudaklarında kontrollü bir gülümseme.", "elinde tahta kaşık.",
      "elde sade, temiz tahta kaşık · dikilmiş sarı saç, aşçı ceketi · zemin gri-mavi", nesne=True)
# ---------------- Tarık
konuk(62, "tarik", "ofkeli", "öfkeli", "Bir eli yumruk, göğsünün önünde; öbür kolu gövdesinin yanında, gergin.",
      "öfkeli, kendini haklı sanan: kaşları sert çatık (gözlüğün üstünden), ağzı açık bağırıyor, yüzü kızarık.",
      "ağız açık, kaşlar çatık, yumruk göğüste; kitap kapağı gülümsemesi yok.",
      "öfkeli yüz · yumruk göğüste · traşlı kafa, iri siyah gözlük · keten gömlek · zemin açık bej")
konuk(63, "tarik", "telefon", "elinde telefon ve yeşil smoothie",
      ("Bir elinde, göğsünün önünde, ekranı KENDİNE dönük, siyah, sade bir CEP TELEFONU tutuyor (ekran görünmüyor; logo yok); öbür "
       "elinde şeffaf, pipetli, yeşil SMOOTHIE dolu bir plastik bardak (yazısız, logosuz). Dirsekleri gövdeye yakın."),
      "sinirli, telaşlı; dudakları açık, konuşuyor gibi.", "bir elde telefon, öbüründe yeşil smoothie.",
      "bir elde siyah telefon (ekran kendine dönük, logo yok), öbür elde yazısız yeşil smoothie bardağı · traşlı kafa, gözlük · zemin açık bej",
      nesne=True)
konuk(64, "tarik", "utanmis", "mahcup (itiraf)", ONDE,
      "mahcup, yakalanmış: gözleri gözlüğün arkasından yere yakın ama kadrajın soluna, dudakları büzük, yanakları kızarık; kitap kapağı gülümsemesi sönmüş.",
      "eller önde, omuzlar düşük, yanaklar kızarık.", "mahcup yüz · eller önde (kavuşmuyor) · traşlı kafa, gözlük · zemin açık bej")
