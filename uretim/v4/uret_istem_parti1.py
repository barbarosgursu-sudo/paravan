# Vaka 4 Parti 1 istemleri (28 Kasım 2026, Oğuz Bey'in bilgisayarı). Kalıp: uretim/v5/uret_istem_parti1.py.
# Kullanım: python -I uret_istem_parti1.py <satir_resim.md>   → prompts/G1..G20.md (+ konuklarda G<n>z.md)
import os, re, sys

KOK = os.path.dirname(os.path.abspath(__file__))
PR = os.path.join(KOK, "prompts")
os.makedirs(PR, exist_ok=True)

satir_dosya = sys.argv[1]
SATIR = {}
cur = None
for l in open(satir_dosya, encoding="utf-8"):
    m = re.match(r"^### ([a-z0-9_.]+) \(", l)
    if m:
        cur = m.group(1); SATIR[cur] = []; continue
    if l.startswith("## "):
        cur = None; continue
    if cur and l.startswith("- "):
        SATIR[cur].append(l.rstrip("\n"))

def satirlar(anahtar, yedek=()):
    ls = SATIR.get(anahtar, [])
    for y in yedek:
        if not ls: ls = SATIR.get(y, [])
    if not ls:
        raise SystemExit(f"satır yok: {anahtar}")
    return "\n".join(ls[:6])

def yaz(ad, metin):
    with open(os.path.join(PR, ad + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(metin.strip("\n") + "\n")

TARZ = ("Yarı gerçekçi dijital illüstrasyon, boyalı görsel roman karakter çizimi. Gerçek insan oranları, ama fotoğraf değil: "
        "belirgin, temiz kontur çizgileri, yumuşak boyalı gölgeler, sıcak ve canlı renkler. Animasyon filmi afişi ile modern "
        "çizgi roman arası bir tarz. Anime değil, çocuk çizgi filmi değil, fotoğraf değil.")
SON_REF = ("Son referans YALNIZ bitmiş çizim tarzı örneğidir: boya dokusu, ince kontur, yumuşak gölgeler, yüz çiziminin "
           "gerçekçiliği, renkler ve ölçek onun gibi olsun. Oradaki kişinin yüzünü, saçını, kıyafetini ve pozunu ALMA. "
           "Karikatür değil: doğal yüz oranları, abartısız ifade.")
YAZI = "Görselde hiçbir yazı, harf, rakam, logo ya da etiket olmasın."
KUMAS = "Boya dokusu yüzde, saçta ve ışıkta; kumaş pürüzsüz, yumuşak geçişli (köşeli kırışık, buruşturulmuş kâğıt ya da folyo dokusu yok)."
KART_BAS = ("KIYAFET KARTI: bu resim kıyafetin ölçü resmidir. Kadraj TAM BOY, TEK KİŞİ: başın tepesinden ayakkabının altına kadar "
            "bütün beden kadrajda; ayaklar KESİLMİYOR, ayakkabının altında ince bir boşluk var. Önden, dimdik ayakta, ağırlık iki "
            "ayakta; kollar gövdenin yanında, hafif açık, kıyafetin önünü kapatmıyor. Yüz sakin ve nötr, hafif yana bakıyor, "
            "kameraya değil. Arka plan: düz, tek renk açık gri; gölgesiz, dokusuz, hiçbir nesne yok.")
KART_SON = f"""{SON_REF}

İKİ kolu, İKİ eli var; eller boş.

Çıplaklık yok.

{YAZI}

Görselin oranı TAM 2:3, dikey (1024×1536)."""

PERI_SAC = ("Saç: kızıl-kahve saçı AÇIK, omuzlarına dökülen iri, yumuşak, DALGALI bukleler. Kulaklarında BÜYÜK, ince, ALTIN "
            "HALKA küpeler. Boynunda KIRMIZI, ipek bir EŞARP: boynuna bir kez dolanmış, iki ucu göğsünün önüne sarkıyor; "
            "kıyafetteki TEK kırmızı şey bu eşarp. Başka takı YOK.")
PERI_AYAK = ("Ayaklarında DİZ ÜSTÜNE çıkan, KAHVERENGİ, SÜET, ince topuklu ÇİZME (bu vakada kırmızı stiletto YOK; Vaka 4'ün "
             "istisnası). Çizmenin üstüyle etek arasında bacak çıplak, ÇORAP YOK.")

# ---------------- Kıyafet kartları ----------------
yaz("G1", f"""
# G1 — Peri, deve tüyü kaşe palto + kırmızı eşarp (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8, ISTEM-17) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `kase` (palto kapalı: dışarıda, kafede, yüzleşme). `telveli` ve `salli` ayrı kart DEĞİL: bu kart + istemde hâl.
- tarif (form §14, diyalog başı): uzun deve tüyü kaşe palto, beli kuşaklı, yakası geniş; altında kısa siyah triko elbise (palto kapalıyken görünmez); boynunda kırmızı ipek eşarp; büyük altın halka küpe; saç açık, dalgalı. Ayakkabı: diz üstü kahverengi süet çizme, ÇORAP YOK (28 Kasım 2026, Oğuz Bey; KAR-23 V4 istisnası — kırmızı stiletto yok).
- kart kuralı (ISTEM-17): çekicilik satırı YOK; palto kapalı, dekolte görünmüyor.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/peri_bas.jpg` — Peri'nin yüzü
2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ ölçek ve tarz (başı silik)
3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Kontrol

TAM BOY, TEK kişi · UZUN (diz hizasına inen) DEVE TÜYÜ KAŞE PALTO, KAPALI, beli KUŞAKLI, geniş yakalı · boynunda KIRMIZI ipek EŞARP (tek kırmızı) · BÜYÜK ALTIN HALKA küpe · saç AÇIK, DALGALI · DİZ ÜSTÜ KAHVERENGİ SÜET ÇİZME · ÇORAP YOK · kırmızı stiletto YOK · çanta, şapka, eldiven YOK · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

Birinci referans Peri'nin yüzüdür: aynı yüz, aynı kızıl-kahve saç, ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ ölçek ve tarz içindir (başı silik); oradaki kıyafeti ve pozu alma.

Peri: otuzlarının sonunda, eski bir güzellik kraliçesi, şimdi dedektif.

{PERI_SAC}

Kıyafet: UZUN, DEVE TÜYÜ rengi (sıcak, açık karamel), yumuşak yün KAŞE bir PALTO; diz hizasına iniyor, KAPALI, beli aynı kumaştan bir KUŞAKLA bağlı, yakası GENİŞ ve devrik, kolları bileğe kadar. Paltonun altından yalnız kısa siyah bir elbisenin eteği hiç görünmüyor; palto önü kapalı. {PERI_AYAK} Çanta, şapka, eldiven, kemer YOK.

{KUMAS}

{KART_SON}
```
""")

yaz("G2", f"""
# G2 — Peri, kısa siyah triko elbise, paltosuz (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8, ISTEM-17 — açılıp kapanan kıyafetin ikinci hâli) · anahtar: yok
- önce hazır olmalı: G1 (onaylı)
- kıyafet hâli: `kase_acik` (yalnız büroda: palto askıda; giriş çekicilik anından sonra ve konuşma).
- kart kuralı (ISTEM-17): çekicilik satırı YOK; formdaki "derin V dekolte" kartta "V yakalı" yazılır. Derinlik figür istemlerinde.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/peri_bas.jpg` — Peri'nin yüzü
2. `onayli/G1.png` — AYNI eşarp, AYNI çizme, AYNI küpe; yalnız palto yok
3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Kontrol

PALTO YOK · KISA SİYAH TRİKO elbise, vücuda oturan, V yakalı, DİZİN ÜSTÜNDE, uzun kollu · G1'deki KIRMIZI EŞARP, ALTIN HALKA küpe, DİZ ÜSTÜ KAHVERENGİ SÜET ÇİZME aynı · ÇORAP YOK · saç açık, dalgalı · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

Birinci referans Peri'nin yüzüdür: aynı yüz, aynı kızıl-kahve saç, ela-yeşil gözler, kırmızı ruj. İkinci referans aynı kıyafetin paltolu kartıdır: eşarp, küpe ve çizme TAM ONUN GİBİ olsun; tek fark PALTO YOK.

Peri: otuzlarının sonunda, eski bir güzellik kraliçesi, şimdi dedektif.

{PERI_SAC}

Kıyafet: palto YOK. KISA, SİYAH, ince TRİKO bir elbise: vücuda oturan, V yakalı, uzun kollu, eteği DİZİN ÜSTÜNDE. {PERI_AYAK} Çanta, şapka, kemer YOK.

{KUMAS}

{KART_SON}
```
""")

yaz("G3", f"""
# G3 — Cengo, eskimiş kahverengi deri ceket + nazar boncuğu (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `deri` (vaka boyunca). `salli` (Feraye'nin mor şalı başında) ayrı kart DEĞİL.
- tarif (form §14): eskimiş kahverengi deri ceket, siyah tişört, kot, kahverengi bot; boynunda ince deri ipte mavi nazar boncuğu; bileklik görünür (SOL bilek, KAR-24); tel ceketin göğüs cebinde.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../v3/onayli/G4.png` — Cengo'nun onaylı eski resmi (Vaka 3): YÜZ, SAÇ ve ÇİZİM TARZI buradan; kıyafeti alınmaz
2. `../referanslar/cengo_beden.jpg` — bedeni ve ölçeği (kıyafeti, pozu alınmaz)
3. `../referanslar/tarz_ornek_erkek.jpg` — YALNIZ çizim tarzı örneği

## Kontrol

TARZ: v3 G4 ile aynı boyalı tarz (katalog/çizgi roman DEĞİL) · YÜZ v3 G4'ünkü · TAM BOY, TEK kişi · ESKİMİŞ KAHVERENGİ DERİ CEKET, önü açık · SİYAH tişört · koyu KOT · KAHVERENGİ bot · boynunda ince deri ipte MAVİ NAZAR BONCUĞU · göğüs cebinden TELİN ucu · boncuklu bileklik kadrajın SAĞındaki bilekte · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

Birinci referans Cengo'nun onaylı eski resmidir: yüz, koyu dalgalı dağınık saç, kısa sakal, boyalı çizim tarzı, sıcak ışık ve renkler ONUN GİBİ olsun. Oradaki kıyafeti ve pozu ALMA. Bu resim katalog ya da moda çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok. İkinci referans Cengo'nun bedeni ve ölçeğidir; oradaki kıyafeti ve pozu alma.

Cengo: otuzlarının ortasında, uzun boylu, geniş omuzlu, yakışıklı, dağınık bir adam.

Kıyafet: ESKİMİŞ, yumuşamış, KAHVERENGİ bir DERİ CEKET; dirseklerde ve yakada açılmış, önü AÇIK, kolları bileğe kadar. Altında düz SİYAH bir tişört. Koyu mavi KOT pantolon. Ayaklarında KAHVERENGİ, bağcıklı kısa bot. Boynunda İNCE bir DERİ İPE takılı tek bir MAVİ NAZAR BONCUĞU, tişörtün üstünde göğsünde duruyor. Ceketin göğüs cebinden ince bir TELİN ucu görünüyor. Kadrajın SAĞ tarafında kalan bileğinde RENKLİ BONCUKLU, ucuz, çocuk işi bir bileklik. Kravat, atkı, saat, şapka YOK. Kısa sakal.

{KUMAS}

{KART_SON}
```
""")

GIZEM_YUZ = ("Birinci referans Gizem'in başıdır: aynı yüz, bal rengi kâküllü dalgalı saç, çiller, pembe-mercan ruj. İkinci "
             "referans YALNIZ ölçek ve tarz içindir (başı silik); oradaki kıyafeti ve pozu alma.\n\n"
             "Gizem: yirmilerinin ortasında, büronun sekreteri; genç, sportif, sevimli.")
GIZEM_REF = """1. `../v3/referanslar/gizem_bas.png` — Gizem'in başı (Vaka 3 onaylı G9'un baş kırpığı)
2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ ölçek ve kadraj (başı silik)
3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği"""

yaz("G4", f"""
# G4 — Gizem, hardal fitilli kadife gömlek (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8, ISTEM-17) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `kadife4` (giriş; `kadife4_isveli`, `kadife4_kahve` bu karttan). 28 Kasım 2026, Oğuz Bey: SATIR-43 — V6/V7'nin `triko`'su değil, V5'in `hirka5`'i değil.
- tarif: hardal sarısı fitilli kadife gömlek (önü açık), altında beyaz tişört, kot pantolon; kırmızı YOK. Ayakkabı formda yok → beyaz, sade kanvas spor ayakkabı (tam boy kart için; V5'in kahverengi botundan ayrı).

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

{GIZEM_REF}

## Kontrol

TAM BOY, ayakkabı dahil · HARDAL SARISI FİTİLLİ KADİFE gömlek, önü açık, kolları bileğe kadar · altında düz BEYAZ tişört · mavi KOT pantolon · beyaz kanvas spor ayakkabı · bal rengi kâküllü saç, çil · kırmızı hiçbir şey YOK · krem triko, kiremit hırka YOK · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

{GIZEM_YUZ}

Kıyafet: HARDAL SARISI, yumuşak, FİTİLLİ KADİFE bir gömlek; önü düğmesiz bırakılmış, AÇIK, kolları bileğe kadar, kalçaya kadar uzun. Altında düz, BEYAZ bir tişört. Mavi, düz paça KOT pantolon. Ayaklarında beyaz, sade, kanvas spor ayakkabı. Kulaklarında küçük altın halka küpeler. Kırmızı hiçbir şey YOK; krem triko kazak, örgü hırka, önlük YOK; çanta, atkı YOK.

{KUMAS}

{KART_SON}
```
""")

yaz("G5", f"""
# G5 — Gizem, kırmızı elbise (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8, ISTEM-17) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `kirmizi` (yalnız kapanış; `kirmizi_isveli` bu karttan). Form §14: kapanışta "üstüme çay döküldü" der, çantasındaki kırmızı, vücudu saran elbiseyi giymiş olur (kural 15b'ye tek seferlik bilinçli istisna, sahibi 10 Kasım 2026).
- kart kuralı (ISTEM-17): çekicilik satırı YOK; "vücudu saran" yerine "vücuda oturan", yaka sade. Çekicilik kapanış karesinde (K71). Ayakkabı formda yok → siyah, ince topuklu sade ayakkabı (kırmızı ayakkabı Peri'nin imzası; Gizem'de yok).

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

{GIZEM_REF}

## Kontrol

TAM BOY, ayakkabı dahil · KIRMIZI, vücuda oturan, DİZ HİZASINDA elbise, kısa kollu, sade yuvarlak yaka · siyah ince topuklu sade ayakkabı (kırmızı ayakkabı YOK) · bal rengi kâküllü saç, çil · küçük altın halka küpe · çanta, kolye YOK · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

{GIZEM_YUZ}

Kıyafet: parlak, sıcak KIRMIZI, ince örme kumaştan bir elbise; vücuda oturan, kısa kollu, sade yuvarlak yakalı, eteği DİZ HİZASINDA. Ayaklarında SİYAH, ince topuklu, sade ayakkabı. Kulaklarında küçük altın halka küpeler. Kırmızı ayakkabı, kolye, kemer, çanta YOK.

{KUMAS}

{KART_SON}
```
""")

# ---------------- Konuk temelleri ----------------
KONUK = [
 # (G, id, ad, anahtar, yedek satır, ref gövde, ref tarz, tarif, kontrol, poz, ifade, benzemiyor, zemin1)
 (6, "feraye", "Feraye Hanım", "feraye.normal", ("feraye.dertli",), "tarz_govde_kadin.jpg", "tarz_ornek_kadin.jpg",
  "Feraye Hanım: altmış beş yaşında, Cihangir'de bir bodrum kafede kahve falı bakan, neşeli, gösterişli bir falcı. Kısa boylu, TOMBUL. YUVARLAK, dolgun yanaklı bir yüz. Saçı SİMSİYAHA BOYALI, KABARIK, hacimli (beyaz ya da kır DEĞİL; topuz DEĞİL). Gözlerinde KALIN siyah SÜRME; dudaklarında KOYU MOR ruj. Gözlük YOK. Omuzlarında MOR, KADİFE, saçaklı bir ŞAL; altında koyu renk, bol, uzun bir elbise. Boynunda İRİ, RENKLİ BONCUKLU birkaç kolye üst üste; HER PARMAĞINDA bir YÜZÜK.",
  "altmış beş yaşında, kısa, TOMBUL · YUVARLAK yüz · SİMSİYAH, KABARIK saç (beyaz değil, topuz değil) · KALIN SÜRME · KOYU MOR ruj · gözlük YOK · omuzlarında MOR KADİFE saçaklı ŞAL · İRİ RENKLİ BONCUK kolyeler · her parmakta YÜZÜK · eller boş (fincan YOK) · Gülsüm'e, Nadide'ye, Saadet'e benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Elleri göğsünün önünde, yüzüklü parmakları hafif açık, coşkulu bir karşılama hareketi; elleri boş: fincan, telefon YOK.",
  "İfade: neşeli, sıcak, biraz tiyatral; gözleri parlıyor, ağzı açık, kocaman bir gülümseme.",
  "Gülsüm'e (V2, siyah topuz, gözlük, önlük) ve Nadide Hanım'a (V3, iri, bembeyaz topuz, gözlük) benzemiyor; Saadet Hanım'a (V2, ufak tefek, kızıl mizanpli) benzemiyor: Feraye simsiyah kabarık saçlı, kalın sürmeli, mor rujlu, mor şallı, boncuk kolyeli.",
  "açık bej"),
 (7, "sadik", "Sadık", "sadik.normal", ("sadik.tepsi",), "tarz_govde_erkek.jpg", "tarz_ornek_erkek.jpg",
  "Sadık: yirmi altı yaşında, bodrum bir kafenin garsonu; sessiz, kibar, kimsenin dikkatini çekmeyen biri. İNCE ve UZUN boylu. OVAL, sade, sıradan bir yüz; temiz traşlı, bıyık ve sakal YOK. Saçı KISA, DÜZGÜN, SİYAH, yana taranmış. Üstünde BEYAZ bir gömlek, kolları dirseğe kadar KIVRIK; belinden dizine inen SİYAH bir GARSON ÖNLÜĞÜ; siyah pantolon. Rozet, yaka kartı, kafe adı YOK.",
  "yirmi altı yaşında · İNCE, UZUN · OVAL, sade yüz · temiz traşlı · KISA DÜZGÜN SİYAH saç · BEYAZ gömlek, kollar kıvrık · belden SİYAH GARSON ÖNLÜĞÜ · siyah pantolon · rozet, yazı YOK · eller boş (tepsi YOK) · Kenan'a, Bülent'e, Tolga'ya benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Elleri önünde, önlüğün üstünde hafifçe birleşmiş, kibar bir bekleyiş; elleri boş: tepsi, fincan, telefon YOK.",
  "İfade: kibar, ölçülü; dudaklar kapalı, hafif, sakin bir gülümseme.",
  "Kenan'a (V3, sakallı, lacivert) benzemiyor; Bülent'e (V2 vale, kıvırcık, kırmızı yelek) ve Tolga'ya (V2, kulaklıklı, yelekli) benzemiyor: Sadık temiz traşlı, kısa düzgün siyah saçlı, beyaz gömlekli, siyah garson önlüklü.",
  "gri-mavi"),
 (8, "tarik", "Tarık Bey", "tarik.normal", ("tarik.ofkeli",), "tarz_govde_erkek.jpg", "tarz_ornek_erkek.jpg",
  "Tarık Bey: kırk beş yaşında, kitapları ve videolarıyla tanınan bir yaşam koçu; yakışıklı ve bunun farkında. Orta boylu, formda. UZUN yüzlü, belirgin çeneli. Saçı GÜNEŞTEN AÇILMIŞ KUMRAL, tepede küçük bir TOPUZ yapılmış; yanlar kısa. BAKIMLI, kısa, kumral bir SAKAL. Üstünde KREM rengi, KETEN bir gömlek, yakası açık, kolları hafif kıvrık; açık renk kumaş pantolon. Bileğinde ahşap boncuklu, TESPİH gibi bir bileklik. Gözlük YOK.",
  "kırk beş yaşında, formda · UZUN yüz · GÜNEŞTEN AÇILMIŞ KUMRAL saç, tepede küçük TOPUZ · BAKIMLI kısa kumral SAKAL · KREM KETEN gömlek, yakası açık · bilekte ahşap TESPİH-bileklik · gözlük YOK · eller boş (smoothie, telefon YOK) · Cengo'ya, Kenan'a, Serkan'a benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Bir eli pantolonunun cebinde, öbür eli göğsünün önünde açık avuçla, konuşur gibi; elleri boş: smoothie, telefon, kitap YOK.",
  "İfade: kendinden emin, gösterişli; dişleri görünen, kitap kapağı gibi parlak bir gülümseme.",
  "Cengo'ya (koyu, dağınık kıvırcık saç, iki üç günlük sakal) benzemiyor; Kenan'a (V3, kısa siyah saç) ve Serkan'a (V1, çok kısa saç, yeşil) benzemiyor: Tarık güneşten açılmış kumral topuzlu, bakımlı sakallı, krem keten gömlekli.",
  "gri-mavi"),
 (9, "rana", "Rana", "rana.normal", ("rana.alayci",), "tarz_govde_kadin.jpg", "tarz_ornek_kadin.jpg",
  "Rana: otuz beş yaşında, tarot falcısı; gizemli, alaycı. İnce. OVAL bir yüz, belirgin elmacık kemikleri. Saçı SİYAH, uzun, TEK KALIN bir ÖRGÜ hâlinde bir omzunun üstünden göğsünün önüne düşüyor. Gözlerinde KOYU, isli göz makyajı; dudaklar koyu gül rengi. Üstünde KOYU YEŞİL, DANTEL, uzun kollu bir bluz; altında yere yakın, UZUN, KOYU YEŞİL bir etek. Boynunda ince zincirde GÜMÜŞ bir AY (hilal) kolyesi. Gotik-boho; çekici ama mat, gösterişsiz.",
  "otuz beş yaşında · İNCE · OVAL yüz · SİYAH saç TEK KALIN ÖRGÜ, omzunun önüne düşüyor · KOYU isli göz makyajı · KOYU YEŞİL DANTEL bluz · UZUN KOYU YEŞİL etek · GÜMÜŞ HİLAL kolye · eller boş (tarot destesi YOK) · Eylül'e, Defne'ye, Tuba'ya benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbürü gövdesinin yanında; elleri boş: kart, mum YOK.",
  "İfade: sakin, gizemli; tek kaşı hafif kalkık, dudaklar kapalı, ince bir yarım gülümseme.",
  "Eylül'e (V6) ve Defne'ye (V2, koyu kahve uzun dalgalı saç, beyaz) benzemiyor; Tuba'ya (V1, topuz, lacivert) benzemiyor: Rana siyah tek kalın örgülü, koyu göz makyajlı, koyu yeşil dantel bluzlu, gümüş hilal kolyeli.",
  "açık bej"),
 (10, "zerrin", "Zerrin", "zerrin.normal", (), "tarz_govde_kadin.jpg", "tarz_ornek_kadin.jpg",
  "Zerrin: elli beş yaşında, Cihangir'de bodrum bir kafenin sahibi; pratik, işinin başında, dobra. Orta boylu, dinç. OVAL bir yüz, gülme çizgileri. Saçı KISA, KIR (gri-beyaz), pratik kesim. Okuma GÖZLÜĞÜ gözünde değil, BAŞININ ÜSTÜNE itilmiş. Üstünde ENİNE ÇİZGİLİ (lacivert-beyaz) bir tişört, kolları SIVALI; önünde KOT kumaşından bir ÖNLÜK; OMZUNDA beyaz bir bez. Koyu pantolon.",
  "elli beş yaşında · orta boy, dinç · OVAL yüz · KISA KIR saç · gözlük BAŞININ ÜSTÜNDE · lacivert-beyaz ENİNE ÇİZGİLİ tişört, kollar sıvalı · KOT ÖNLÜK · omzunda beyaz BEZ · eller boş (fincan, cezve YOK) · Ayla'ya, Lâl'e, Müjgan'a benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Elleri belinde, dirsekler dışa açık, kendinden emin; elleri boş: fincan, cezve, bez elde YOK.",
  "İfade: dobra, sıcak ama yorgun; dudaklar kapalı, kısa, yan bir gülümseme.",
  "Ayla Hanım'a (V3, ince, kemikli yüz, beyaz) ve Lâl Hanım'a (V2, kemikli, siyah, gözlüklü) benzemiyor; Müjgan'a (V2, platin omuz saç) benzemiyor: Zerrin kısa kır saçlı, gözlüğü başının üstünde, çizgili tişörtlü, kot önlüklü, omzunda bez.",
  "açık bej"),
 (11, "sebnem", "Şebnem Hanım", "sebnem.normal", ("sebnem.gergin",), "tarz_govde_kadin.jpg", "tarz_ornek_kadin.jpg",
  "Şebnem Hanım: kırk beş yaşında, dizi oyuncusu, televizyonda yemek programı sunuyor; televizyon yüzü. Orta boylu, bakımlı. OVAL, pürüzsüz bir yüz. Saçı AÇIK KUMRAL, ÇENE HİZASINDA KÜT kesilmiş, düz, parlak; KÂKÜL YOK. KALIN, televizyon MAKYAJI: belirgin kaş, kirpik, pembe ruj. Üstünde programın BEYAZ AŞÇI ÖNLÜĞÜ (yazısız, logosuz), altında açık renk bir bluz ve koyu pantolon. Küçük inci küpe.",
  "kırk beş yaşında · bakımlı · OVAL yüz · AÇIK KUMRAL, ÇENE HİZASINDA KÜT saç, kâkül YOK · KALIN TV makyajı · BEYAZ AŞÇI ÖNLÜĞÜ (yazısız, logosuz) · küçük inci küpe · eller boş (tahta kaşık YOK) · Gizem'e, Tuba'ya, Müjgan'a benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Elleri önünde, önlüğün üstünde birleşmiş; elleri boş: kaşık, tencere, telefon YOK.",
  "İfade: kameraya alışkın, profesyonel; dudaklar kapalı, kontrollü bir gülümseme, gözlerinde hafif bir gerginlik.",
  "Gizem'e (bal rengi kâküllü dalgalı saç, çil) benzemiyor; Tuba'ya (V1, topuz) ve Müjgan'a (V2, platin) benzemiyor: Şebnem açık kumral küt kesim saçlı, kâkülsüz, kalın TV makyajlı, beyaz aşçı önlüklü.",
  "gri-mavi"),
]
DIGER = {"açık bej": "gri-mavi", "gri-mavi": "açık bej"}

for G, kid, ad, anahtar, yedek, govde, tarz_ref, tarif, kontrol, poz, ifade, benz, zemin1 in KONUK:
    st = satirlar(anahtar, yedek)
    for z, ek in ((zemin1, ""), (DIGER[zemin1], "z")):
        bas = (f"# G{G}{ek} — {ad}, normal (temel)" + (" — ZEMİN DENEMESİ (" + z + ")" if ek else ""))
        zsat = (f"- zemin denemesi: G{G}z ({DIGER[zemin1]}); kesilip saç kenarı temiz olan seçilir (H4)" if not ek
                else f"- zemin denemesi: asıl G{G} ({zemin1}); bu dosya yalnız zemin rengiyle ayrılır (H4)")
        yaz(f"G{G}{ek}", f"""
{bas}

- tür: figür · anahtar: `{anahtar}`
- önce hazır olmalı: yok
{zsat}

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/{govde}` — YALNIZ tarz, ölçek, kadraj (başı silik)
2. `../referanslar/{tarz_ref}` — YALNIZ çizim tarzı örneği (kişi, kıyafet, poz alınmaz)

## Satırlar

`arac_satir_resim.js` (28 Kasım 2026, V4 dört kapı yolu: 0 soz dogru, 1 aksam zayif, 2 ilham tarik, 3 cozmez4 rana). Codex bu bölümü istem metnine katmaz.

{st}

## Kontrol

{kontrol} · zemin {z}

## İstem

```text
{TARZ}

Referans görsel YALNIZ çizim tarzı, renk, ölçek ve kadraj içindir. Başı bilerek silindi: yüzü sıfırdan, aşağıdaki tarife göre çiz; referanstaki kişinin bedenini, kıyafetini ve POZUNU alma. Bu yepyeni, kimseye benzemeyen bir kişi.

{tarif} {benz}

{poz}

Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Gözler kadrajın soluna, yatay bakıyor; yukarı, aşağı ya da kameraya değil. Profil değil: uzaktaki göz de açıkça görünüyor.

{ifade}

Saçın dış çizgisi toplu ve net: arka plana taşan ince tek teller, havada kıvrılan uçlar yok.

Boya dokusu yüzde, saçta ve ışıkta; kumaş pürüzsüz, yumuşak geçişli.

Kadraj: DİKEY 4:5. Tek kişi, ayakta, kadrajın ortasında. Uyluk ortasından yukarısı; başın tepesinin üstünde ince bir boşluk. Arka plan: düz, tek renk {z}; gölgesiz, dokusuz, lekesiz, renk geçişi yok (bilgisayarda doldurulmuş tek renk gibi); hiçbir nesne yok.

Çıplaklık yok.

{SON_REF}

{YAZI}

Görselin oranı TAM 4:5, dikey (1122×1402).
```
""")

# ---------------- Mekânlar ----------------
MEKAN_SON = f"""İnsan yok; kadraj boş bir sahne gibi, figürler sonradan önüne konacak (ortası açık).

{YAZI}

Görselin oranı TAM 3:4, dikey (1086×1448)."""

KUYTU = ("Kuytu Kafe: Cihangir'de bir apartmanın altında, sokaktan birkaç basamakla inilen, ALÇAK TAVANLI, sıcak, dağınık, "
         "karakterli bir BODRUM kafe. Eski tuğla ve krem badanalı duvarlar, ahşap kirişli alçak tavan, eski ahşap döşeme; "
         "uyumsuz ahşap sandalyeler, küçük yuvarlak ahşap masalar, sarı ışıklı sarkık ampuller.")

yaz("G12", f"""
# G12 — Kuytu Kafe, içerisi (pencere önü, kitap rafı, kamera)

- tür: arka plan · anahtar: `A30`
- önce hazır olmalı: yok
- nerede: ipucu kuytu, soz/ilham yolları (diyalog "Satır → görsel").
- diyalogda görülen (SATIR-19): alçak tavanlı bodrum, sokağa bakan geniş pencere, önünde ÜÇ masa; duvarda kitap (takas) rafı, rafın hemen dibinde ortadaki pencere masası (Tarık'ın masası); tavanda TEZGÂHA dönük, rafı görmeyen küçük bir güvenlik kamerası; arkada uzakta fal köşesi. Telefon yalnız pencere önünde çeker (görünmez).
- G13 (A30b), G14 (A30c), G15 (A30d) bu resmi referans alır: aynı kafe, başka açı/saat.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/tarz_mekan_ic.jpg` — yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA

## Kontrol

ALÇAK tavanlı BODRUM kafe · sokağa bakan GENİŞ pencere (yukarıda, kaldırım hizasında; dışarıda yürüyen bacaklar YOK, sokak boş) · pencere önünde TAM ÜÇ küçük masa · pencerenin yanındaki duvarda KİTAP RAFI, ortadaki masa rafın dibinde · tavanda küçük güvenlik KAMERASI, TEZGÂHA (kadrajın sağına) dönük, rafa değil · sağda tezgâhın ucu · dipte uzakta mor örtülü küçük köşe · kitap sırtlarında yazı YOK · tabela, menü YOK · insan YOK · ortası açık

## İstem

```text
{TARZ}

Referans görselin KOMPOZİSYONUNU ALMA; yalnız boya dokusu ve renk.

Mekân: {KUYTU} Öğleden sonra. Sol duvarın üst yarısında sokağa bakan GENİŞ, alçak bir PENCERE (bodrum olduğu için pencerenin alt kenarı kaldırım hizasında; dışarıda boş, dik bir yokuşun taş kaldırımı ve gün ışığı; insan yok). Pencerenin önünde yan yana TAM ÜÇ küçük masa ve sandalyeleri; masalarda boş, beyaz kahve fincanları. Pencerenin hemen yanındaki duvarda tavana kadar ahşap bir KİTAP RAFI: dağınık dizilmiş eski kitaplar (sırtlarında yazı yok); ortadaki pencere masası rafın hemen dibinde. Tavanda, rafın biraz ilerisinde küçük, beyaz bir güvenlik KAMERASI; kamera rafa değil, kadrajın sağındaki TEZGÂHA dönük. Sağ kenarda ahşap tezgâhın ucu. Kafenin dibinde, uzakta, mor örtülü küçük bir masa ve üstünde bir mum (fal köşesi; küçük ve loş). Hiçbir tabela, menü, yazı, logo YOK.

Kompozisyon: kamera kafenin içinde, tezgâhın önünde, göz hizasında; pencere ve üç masa sol yarıda, kitap rafı ortada solda, kamera tavanda orta planda, tezgâh sağ kenarda, fal köşesi dipte. Ortası açık bir zemin; ışık pencereden giren gün ışığı ve sarı ampuller.

{MEKAN_SON}
```
""")

KUYTU_ACI = [
 (13, "A30b", "Kuytu, arka köşe: Feraye'nin fal masası", "ipucu fal_masasi (Feraye tek başına oturuyor — figürle gelir)",
  "Mekân: birinci referanstaki kafenin AYNISI (aynı duvarlar, tavan, döşeme, ampuller), ama bu kez kafenin DİBİNDEKİ arka köşe, yakından. Köşede MOR, kadife, saçaklı örtülü küçük, yuvarlak bir FAL MASASI; üstünde tabaklarının üstüne TERS KAPANMIŞ birkaç küçük kahve fincanı ve bir yanık MUM. Masanın arkasında köşeye dayalı yastıklı, eski bir koltuk ya da sandalye (BOŞ). Duvarda eski bir halı parçası ya da kilim asılı (desenli, yazısız). Köşe loş, mum ışığı sıcak. Uzakta, kadrajın bir kenarında pencere önü ve kitap rafı küçük ve aydınlık görünüyor (oradan buraya ses gelmez). Hiçbir tabela, yazı, logo YOK.",
  "Kompozisyon: kamera köşeye doğru, göz hizasında; fal masası orta planda biraz solda, boş koltuk arkada, mum ışığı masada, uzakta solda pencere ışığı. Ortası açık.",
  "AYNI kafe (G12'nin malzemesi) · arka KÖŞE · MOR kadife saçaklı örtülü küçük FAL MASASI · TERS KAPANMIŞ fincanlar tabaklarında · yanık MUM · BOŞ koltuk · loş, mum ışığı · uzakta pencere ve raf küçük · yazı YOK · insan YOK · ortası açık"),
 (14, "A30c", "Kuytu, tezgâh", "ipucu zerrin (sabah; Zerrin tezgâhta kahve çekiyor — figürle gelir)",
  "Mekân: birinci referanstaki kafenin AYNISI (aynı duvarlar, tavan, döşeme, ampuller), ama bu kez TEZGÂHIN önünden, sabah. Uzun, eski, ahşap bir TEZGÂH; üstünde elle çevrilen eski, pirinç-ahşap bir KAHVE ÖĞÜTÜCÜ, bakır cezveler, sıra sıra beyaz kahve FİNCANLARI ve tabakları, bir kavanoz kahve çekirdeği. Tezgâhın arkasında raflarda kavanozlar ve fincanlar; tezgâhın arka ucunda arka avluya çıkan dar, ahşap bir KAPI (kapalı). Tavanın köşesinde küçük beyaz güvenlik kamerası bu tezgâha dönük (yalnız kamera; ekran yok). Sabah ışığı soldan, pencereden. Hiçbir tabela, menü tahtası, fiyat, yazı, logo YOK.",
  "Kompozisyon: kamera tezgâhın önünde, göz hizasında; tezgâh kadrajın alt yarısında soldan sağa uzanıyor, öğütücü ve fincanlar tezgâhta, arka kapı sağda dipte, kamera üst köşede. Tezgâhın önü açık (figür önünde durur).",
  "AYNI kafe (G12'nin malzemesi) · uzun ahşap TEZGÂH · eski KAHVE ÖĞÜTÜCÜ, bakır cezveler, beyaz FİNCANLAR · arkada raflar · tezgâhın ucunda kapalı arka KAPI · tavanda tezgâha dönük küçük kamera · sabah ışığı · menü, yazı YOK · insan YOK · tezgâhın önü açık"),
 (15, "A30d", "Kuytu, salı akşamı kapanış", "yüzleşmeler (dört sonuç), kovalamaca başı (arka kapı)",
  "Mekân: birinci referanstaki kafenin AYNISI, AYNI açıdan, ama AKŞAM, kapanış saatinde. Pencere KARANLIK: dışarıda gece, sokak lambasının sarı ışığı kaldırıma vuruyor. Pencere önündeki üç masadan ikisinde sandalyeler TERS çevrilip masaların ÜSTÜNE konmuş; ortadaki masa ve çevresi açık (herkes orada toplanacak). Kitap rafı, tavandaki kamera, tezgâh yerli yerinde. Yalnız birkaç sarı ampul yanıyor; köşeler karanlık. Tezgâhın arka ucundaki arka avluya çıkan dar ahşap kapı görünüyor (kapalı). Hiçbir tabela, yazı, logo YOK.",
  "Kompozisyon: birinci referanstaki gibi — pencere ve masalar sol yarıda, raf ortada solda, tezgâh sağda; ek olarak sağ dipte arka kapı. Işık GERÇEKTEN akşam: sahnenin çoğu yarı karanlık, ışık yalnız ampullerden ve sokak lambasından; gündüz gibi aydınlık DEĞİL. Ortası açık.",
  "G12'yle AYNI kafe, AYNI açı · AKŞAM: pencere KARANLIK, dışarıda sokak lambası · iki masada sandalyeler TERS, MASANIN ÜSTÜNDE; ortadaki masa açık · raf, kamera, tezgâh yerinde · sağ dipte kapalı ARKA KAPI · yalnız birkaç ampul, köşeler karanlık · yazı YOK · insan YOK · ortası açık"),
]
for G, kod, ad, nerede, mekan, komp, kontrol in KUYTU_ACI:
    yaz(f"G{G}", f"""
# G{G} — {ad}

- tür: arka plan · anahtar: `{kod}`
- önce hazır olmalı: G12 (onaylı)
- nerede: {nerede}.
- aynı yer, başka açı/saat (ISTEM-46, SEZON-21): malzeme G12'den.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `onayli/G12.png` — AYNI kafe: duvar, tavan, döşeme, mobilya, ampuller bunun gibi
2. `../referanslar/tarz_mekan_ic.jpg` — yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA

## Kontrol

{kontrol}

## İstem

```text
{TARZ}

Birinci referans bu kafenin KENDİSİDİR: malzeme, mobilya ve ışık dili onun gibi kalsın. İkinci referanstan yalnız boya dokusu ve renk; onun KOMPOZİSYONUNU ALMA.

{mekan}

{komp}

{MEKAN_SON}
```
""")

MEKANLAR = [
 (16, "A31", "Cihangir yokuşu, Kuytu'nun kapısı", "ipucu kuytu, tarik, zerrin, fal_masasi (kafenin dışı)",
  "Mekân: İstanbul CİHANGİR'de DİK, dar, Arnavut kaldırımlı bir YOKUŞ, öğleden sonra. Sağda eski, cumbalı, krem-pembe badanalı bir apartman; apartmanın altında, kaldırımdan AŞAĞI inen BEŞ altı taş BASAMAK ve basamakların dibinde eski, yeşil boyalı, camlı ahşap bir KAFE KAPISI; kapının üstünde küçük, boş, YAZISIZ bir ahşap tabela; kapının yanında yarısı toprağın altında kalan alçak bir bodrum penceresi, içinden sarı ışık. Basamakların kenarında saksılarda sardunyalar. Kaldırımda ve bir basamakta iki SOKAK KEDİSİ uyukluyor (biri tekir, biri sarman). Yokuşun yukarısında eski apartmanlar, balkonlar, uzakta aralarından denizin bir parçası. Hiçbir tabela yazısı, levha, numara, logo YOK. İnsan yok.",
  "Kompozisyon: kamera yokuşun ortasında, göz hizasında, yokuşun YUKARISINA doğru bakar; kafe kapısı ve basamaklar sağda orta planda, yokuş kadrajın ortasından yukarı tırmanıyor. Ortası açık; sıcak öğleden sonra ışığı, uzun gölgeler.",
  "CİHANGİR, DİK Arnavut kaldırımlı YOKUŞ · eski cumbalı apartman · kaldırımdan AŞAĞI inen taş BASAMAKLAR · dipte yeşil camlı ahşap KAFE KAPISI, üstünde BOŞ yazısız tabela · yanında alçak bodrum penceresi, sarı ışık · İKİ SOKAK KEDİSİ · sardunyalar · tabela yazısı, numara YOK · insan YOK · ortası açık"),
 (17, "A32", "Rana'nın tarot dükkânı", "ipucu rana",
  "Mekân: Cihangir'de, Kuytu'nun karşı kaldırımında küçük, loş bir TAROT DÜKKÂNI, öğleden sonra. Ortada KOYU YEŞİL, KADİFE örtülü küçük, yuvarlak bir masa; masada üç dört yanık MUM ve yüzü aşağı kapalı, ters duran bir tarot destesi (kartların yüzü görünmüyor). İki ahşap sandalye. Duvarlarda koyu kumaşlar, kurutulmuş çiçek demetleri, raflarda kristaller ve mumlar. Ön camdan dışarısı görünüyor: yokuşun karşı tarafında bir apartmanın altında basamaklarla inilen yeşil, camlı kafe KAPISI (Kuytu'nun kapısı; tabela yazısız). Hiçbir tabela, yazı, sembol yazısı, logo YOK. İnsan yok.",
  "Kompozisyon: kamera dükkânın içinde, göz hizasında; kadife masa orta planda, ön cam ve ardındaki kafe kapısı arka planda biraz sağda, mum ışığı masada. Ortası açık; içerisi sıcak, mor-yeşil loş; camdan gün ışığı.",
  "küçük, loş TAROT DÜKKÂNI · KOYU YEŞİL KADİFE örtülü yuvarlak masa · yanık MUMLAR · yüzü KAPALI tarot destesi (kart yüzü YOK) · duvarda kumaş, kurutulmuş çiçek, kristal · ÖN CAMDAN karşıda yeşil camlı KAFE KAPISI (basamaklı) · yazı, sembol YOK · insan YOK · ortası açık"),
 (18, "A33", "Dizi stüdyosu, mutfak dekoru", "ipucu sebnem",
  "Mekân: bir televizyon STÜDYOSUNDA kurulmuş SAHTE bir MUTFAK DEKORU. Dekorun kendisi şık ve renkli: açık mavi dolap kapakları, beyaz fayans, ahşap tezgâh, raflarda kavanozlar; tezgâhta bir BAKIR TENCERE, içinde dokunulmamış, parlak bir KARNIYARIK (patlıcan). Dekorun kenarları açık: üstte ve yanlarda STÜDYO IŞIKLARI (siyah metal projektörler, sehpalar), yerde kablolar, dekorun arkasında boş kontrplak duvarın arka yüzü görünüyor. Kamera, mikrofon, ekran YOK. Hiçbir yazı, logo, program adı, tabela YOK. İnsan yok.",
  "Kompozisyon: kamera dekorun önünde, biraz yanda, göz hizasında; mutfak dekoru orta planda, bakır tencere tezgâhta ortada, stüdyo ışıkları kadrajın üst ve yan kenarlarında. Ortası açık; dekor parlak, kenarlar karanlık.",
  "TV stüdyosunda SAHTE MUTFAK DEKORU · açık mavi dolaplar, beyaz fayans · tezgâhta BAKIR TENCEREDE dokunulmamış KARNIYARIK · kenarlarda STÜDYO IŞIKLARI, kablolar, dekorun arka yüzü · kamera, ekran YOK · yazı, logo YOK · insan YOK · ortası açık"),
 (19, "A34", "Kuytu'nun arka avlusu", "kovalamaca 2 (K66 telve yığını)",
  "Mekân: Cihangir'de bir bodrum kafenin ARKA AVLUSU, akşam üstü, alacakaranlık. Dar, duvarlarla çevrili, TAŞ ZEMİNLİ küçük bir avlu. Duvar dibinde yan yana dizili iki üç büyük, mavi, plastik, kapaklı TELVE BİDONU (yazısız). Köşelerde eski SAKSILAR, toprak saksılarda sardunya ve fesleğen. Kafeden avluya açılan dar, ahşap bir arka KAPI; duvarda tek bir sarı lamba. Avlunun dibinde yukarı, sokağa çıkan dar bir geçit. Taşlar hafif ıslak. Hiçbir yazı, logo YOK. İnsan yok, yerde telve YOK (telve karede gelir).",
  "Kompozisyon: kamera arka kapının önünden avluya bakar, göz hizasında; bidonlar sol duvar dibinde, saksılar sağda ve köşelerde, dipte sokağa çıkan geçit. Ortası açık; akşam ışığı, tek sarı lamba.",
  "dar ARKA AVLU, TAŞ ZEMİN · duvar dibinde mavi kapaklı TELVE BİDONLARI (yazısız) · eski SAKSILAR · ahşap arka KAPI · tek sarı lamba · dipte sokağa çıkan geçit · yerde telve YOK · yazı YOK · insan YOK · ortası açık"),
 (20, "A35", "Cihangir merdivenleri, akşam", "kovalamaca 3–4, karar sorusu (Kapak V4)",
  "Mekân: İstanbul CİHANGİR'de iki eski apartman arasından aşağı inen uzun, DİK, TAŞ bir MERDİVEN SOKAĞI, akşam. Ortasında boydan boya demir bir TIRABZAN; basamaklar eskimiş, ortaları aşınmış. İki yanda badanalı eski duvarlar, saksılar, birkaç sokak lambası yanıyor (sarı). Merdivenin dibinde, uzakta, akşam ışığında denizin ve karşı kıyının ışıkları; gökyüzü mor-turuncu. Hiçbir tabela, yazı, levha, logo YOK. İnsan yok.",
  "Kompozisyon: kamera merdivenin üst kısmında, göz hizasında, AŞAĞIYA doğru bakar; basamaklar ve tırabzan derinliğe iner, dipte deniz ve ufuk. (Bu kurgu — uzaklaşan koridor + ufuk — vakada bir kez: SEZON-20.) Ortası açık; akşam ışığı, sarı sokak lambaları.",
  "CİHANGİR TAŞ MERDİVENLERİ, DİK · ortada boydan boya DEMİR TIRABZAN · aşınmış basamaklar · yanlarda badanalı duvarlar, saksılar · sarı sokak lambaları · dipte deniz ve karşı kıyı ışıkları · mor-turuncu akşam göğü · yazı YOK · insan YOK · ortası açık"),
]
for G, kod, ad, nerede, mekan, komp, kontrol in MEKANLAR:
    yaz(f"G{G}", f"""
# G{G} — {ad}

- tür: arka plan · anahtar: `{kod}`
- önce hazır olmalı: yok
- nerede: {nerede} (diyalog "Satır → görsel" tablosu).
- SEZON-20: uzaklaşan koridor + ufuk kurgusu vakada en çok bir kez (A35); öbür mekânlar başka açıdan.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/{'tarz_sokak.jpg' if kod in ('A31', 'A35') else 'tarz_mekan_ic.jpg'}` — yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA

## Kontrol

{kontrol}

## İstem

```text
{TARZ}

Referans görselin KOMPOZİSYONUNU ALMA; yalnız boya dokusu ve renk.

{mekan}

{komp}

{MEKAN_SON}
```
""")

print("yazıldı:", len(os.listdir(PR)), "istem")
