# Vaka 2 Parti 1 istemleri (3 Aralık 2026, Oğuz Bey'in bilgisayarı). Kalıp: uretim/v4/uret_istem_parti1.py.
# Vaka 2'nin bütün resimleri baştan üretilir (Oğuz Bey, 3 Aralık 2026: V6–V8 kurallarıyla; eski resimler kalkar).
# Kullanım: python -I uret_istem_parti1.py <satir_resim.md>   → prompts/G1..G19.md (+ konuklarda G<n>z.md)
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
    if l.startswith("## ") or l.startswith("### "):
        cur = None; continue
    if cur and l.startswith("- "):
        SATIR[cur].append(l.rstrip("\n"))

def satirlar(anahtar):
    ls = SATIR.get(anahtar, [])
    if not ls:
        raise SystemExit(f"satır yok: {anahtar}")
    return "\n".join(ls[:7])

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

# ---------------- Kıyafet kartları ----------------
yaz("G1", f"""
# G1 — Peri, zümrüt yeşili tayyör (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8, ISTEM-17) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `tayyor` (vaka boyunca). `kremali` (pastadan sonra) ve `ortulu` (masa örtüsüne sarılı) ayrı kart DEĞİL: bu kart + istemde hâl.
- tarif (form §14): zümrüt yeşili, ince yün tayyör — derin V yakalı, belden oturan, tek düğmeli kısa ceket, altında bluz yok; dizin üstünde dar kalem etek; tek inci küpe; saç ensede sıkı, düzgün topuz; kırmızı stiletto (imza); ince ten rengi çorap (ISTEM-20, V2). "Eski günlerden kalma, Lâl işi."
- kart kuralı (ISTEM-17): çekicilik satırı YOK; formdaki "derin V" kartta "V yakalı" yazılır. Derinlik figür istemlerinde.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/peri_bas.jpg` — Peri'nin yüzü
2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ ölçek ve tarz (başı silik)
3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Kontrol

TAM BOY, TEK kişi · ZÜMRÜT YEŞİLİ ince yün TAYYÖR · ceket KISA, belden oturan, TEK DÜĞMELİ, V yakalı, altında bluz YOK · aynı yeşil DAR KALEM ETEK, dizin üstünde · İNCE TEN RENGİ ÇORAP · KIRMIZI STİLETTO · kulaklarda TEK İNCİ küpe · saç ensede SIKI TOPUZ · kolye, yüzük, çanta, kemer YOK · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

Birinci referans Peri'nin yüzüdür: aynı yüz, aynı kızıl-kahve saç, ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ ölçek ve tarz içindir (başı silik); oradaki kıyafeti ve pozu alma.

Peri: otuzlarının sonunda, eski bir güzellik kraliçesi, şimdi dedektif.

Saç: kızıl-kahve saçı ensede SIKI, düzgün, toplu bir TOPUZ; yüzün çevresinde dağınık tel yok. Kulaklarında TEK, küçük bir İNCİ küpe. Başka takı YOK.

Kıyafet: ZÜMRÜT YEŞİLİ, ince yünden, eski günlerden kalma şık bir TAYYÖR. Ceket KISA, belden oturan, TEK DÜĞMELİ, V yakalı, kolları bileğe kadar; ceketin altında bluz YOK, yaka sade. Etek aynı zümrüt yeşili kumaştan, DAR bir KALEM ETEK; dizin hemen üstünde bitiyor. Bacaklarında İNCE, TEN RENGİ, mat ÇORAP. Ayaklarında KIRMIZI, ince topuklu STİLETTO. Çanta, kemer, kolye, yüzük, şapka YOK.

{KUMAS}

{KART_SON}
```
""")

yaz("G2", f"""
# G2 — Cengo, ödünç lacivert takım + bordo kravat (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; SATIR-8) · anahtar: yok
- önce hazır olmalı: yok
- kıyafet hâli: `takim` (vaka boyunca; `buket` bu karttan).
- tarif (form §14): ödünç koyu lacivert takım, ona bir beden küçük — kolları ve paçaları kısa (bileklik görünür); beyaz gömlek; bordo kravat ilk kez boynunda; telin ucu göğüs cebinde. Bileklik SOL bilekte (KAR-24). Ayakkabı formda yok → siyah, eskice bağcıklı kundura (tam boy kart için).

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../v3/onayli/G4.png` — Cengo'nun onaylı eski resmi (Vaka 3): YÜZ, SAÇ ve ÇİZİM TARZI buradan; kıyafeti alınmaz
2. `../referanslar/cengo_beden.jpg` — bedeni ve ölçeği (kıyafeti, pozu alınmaz)
3. `../referanslar/tarz_ornek_erkek.jpg` — YALNIZ çizim tarzı örneği

## Kontrol

TARZ: v3 G4 ile aynı boyalı tarz (katalog/çizgi roman DEĞİL) · YÜZ v3 G4'ünkü · TAM BOY, TEK kişi · KOYU LACİVERT TAKIM, bir beden KÜÇÜK: ceket kolları bilekten KISA, pantolon paçaları KISA · BEYAZ gömlek, düğmeleri boyna kadar ilikli · BORDO KRAVAT, düzgün bağlı · göğüs cebinden TELİN ucu · boncuklu bileklik kadrajın SAĞındaki bilekte, kısa kolun altından görünüyor · siyah kundura · zemin açık gri

## İstem

```text
{KART_BAS}

{TARZ}

Birinci referans Cengo'nun onaylı eski resmidir: yüz, koyu dalgalı dağınık saç, kısa sakal, boyalı çizim tarzı, sıcak ışık ve renkler ONUN GİBİ olsun. Oradaki kıyafeti ve pozu ALMA. Bu resim katalog ya da moda çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok. İkinci referans Cengo'nun bedeni ve ölçeğidir; oradaki kıyafeti ve pozu alma.

Cengo: otuzlarının ortasında, uzun boylu, geniş omuzlu, yakışıklı, dağınık bir adam; bugün ödünç bir takım giymiş.

Kıyafet: ödünç alınmış, ona BİR BEDEN KÜÇÜK gelen KOYU LACİVERT bir TAKIM ELBİSE. Ceketin kolları bileklerinden KISA kalıyor, pantolonun paçaları da bileğin üstünde, KISA. Ceket önden tek düğmeyle zor iliklenmiş. Altında BEYAZ bir gömlek, düğmeleri boynuna kadar ilikli. Boynunda koyu BORDO bir KRAVAT, düzgün bağlı. Ceketin göğüs cebinden ince bir TELİN ucu görünüyor. Kadrajın SAĞ tarafında kalan bileğinde, kısa kalan kolun altından açıkça görünen RENKLİ BONCUKLU, ucuz, çocuk işi bir bileklik. Ayaklarında siyah, eskice, bağcıklı kundura. Saat, mendil, şapka YOK. Kısa sakal.

{KUMAS}

{KART_SON}
```
""")

# ---------------- Konuk temelleri ----------------
K = "tarz_govde_kadin.jpg"; KO = "tarz_ornek_kadin.jpg"; E = "tarz_govde_erkek.jpg"; EO = "tarz_ornek_erkek.jpg"
KONUK = [
 # (G, ad, anahtar, govde, tarz, tarif, kontrol, poz, ifade, benzemiyor, zemin1)
 (3, "Müjgan Hanım", "mujgan.normal", K, KO,
  "Müjgan Ersoy: elli sekiz yaşında, Nişantaşı'nın zengin, buyurgan annesi; kızının beş yüz kişilik düğününü kuruyor. UZUN boylu, bakımlı, alımlı. OVAL, pürüzsüz, bakımlı bir yüz. Saçı PLATİN SARI, FÖNLÜ, omuz boyunda, hacimli. Başının üstüne itilmiş iri, koyu camlı bir GÜNEŞ GÖZLÜĞÜ. Üstünde dar, KREM rengi İPEK bir elbise: V yakalı, belinden ince ALTIN bir kemerle sıkılmış, eteği dizin üstünde. Parmağında İRİ, tek taşlı bir YÜZÜK.",
  "elli sekiz yaşında, UZUN boylu · OVAL bakımlı yüz · PLATİN SARI FÖNLÜ omuz saç · başında iri GÜNEŞ GÖZLÜĞÜ · dar KREM İPEK elbise, V yaka, ince ALTIN kemer · İRİ tek taş yüzük · eller boş (çanta, telefon YOK) · Şebnem'e, Lâl Hanım'a, Saadet'e benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbürü göğsünün önünde, yüzüklü elinin parmakları hafif açık; elleri boş: çanta, telefon, mendil YOK.",
  "İfade: kibirli, soğuk, her şeyi beğenmeyen bir bakış; çenesi hafif kalkık, dudaklar kapalı, ince bir gülümseme.",
  "Şebnem Hanım'a (V4, açık kumral küt saç, aşçı önlüğü), Lâl Hanım'a (bembeyaz küt saç, mor elbise) ve Saadet Hanım'a (ufak tefek, kızıl mizanpli) benzemiyor: Müjgan uzun boylu, platin fönlü, güneş gözlüklü, krem ipek elbiseli.",
  "gri-mavi"),
 (4, "Defne", "defne.normal", K, KO,
  "Defne Ersoy: yirmi dokuz yaşında, gelin, mimar; sakin, içine kapalı, kararlı. İNCE. OVAL bir yüz, dolgun dudaklar, sakin, ağır bakan koyu gözler. Saçı UZUN, DALGALI, KOYU KESTANE, omuzlarına ve sırtına dökülüyor. Üstünde ince, BEYAZ İPEK bir gömlek: üst düğmeleri açık, uçları BELDE DÜĞÜMLENMİŞ. Altında vücuda oturan, BEJ, YÜKSEK BEL bir pantolon. Parmağında İNCE GÜMÜŞ bir nişan yüzüğü. Kolye, küpe YOK.",
  "yirmi dokuz yaşında · İNCE · OVAL yüz, dolgun dudak · UZUN DALGALI KOYU KESTANE saç · BEYAZ İPEK gömlek, üst düğmeler açık, BELDE DÜĞÜMLÜ · BEJ YÜKSEK BEL pantolon · İNCE GÜMÜŞ nişan yüzüğü · eller boş (bardak YOK) · Rana'ya, Eylül'e, Gizem'e benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Kollarını gövdesinin önünde gevşekçe kavuşturmuş; elleri boş: bardak, telefon YOK.",
  "İfade: sakin, ölçülü, biraz uzak; dudaklar kapalı, gülümsemiyor ama asık da değil.",
  "Rana'ya (V4, siyah tek kalın örgü, koyu yeşil dantel) ve Eylül'e (V6) benzemiyor; Gizem'e (bal rengi kâküllü, çilli) benzemiyor: Defne uzun dalgalı koyu kestane saçlı, kâkülsüz, beyaz ipek gömlekli, bej pantolonlu.",
  "gri-mavi"),
 (5, "Lâl Hanım", "lal.normal", K, KO,
  "Lâl Hanım: altmış iki yaşında, Teşvikiye'de modacı; eski moda dünyasının büyüklerinden, iddialı ve hâlâ çok çekici. UZUN boylu, dimdik. KARE, köşeli çeneli, belirgin elmacık kemikli bir yüz. Saçı BEMBEYAZ, düz, ÇENE HİZASINDA KÜT kesilmiş; kâkül YOK. Kırmızı ruj. Gözlük YOK. Üstünde vücudu saran, V yakalı, yırtmaçlı, KOYU MOR bir KALEM ELBİSE. Boynunda ince zincirde küçük, GÜMÜŞ bir MAKAS kolye.",
  "altmış iki yaşında, UZUN, dimdik · KARE, köşeli çeneli yüz · BEMBEYAZ, ÇENE HİZASINDA KÜT düz saç, kâkül YOK · kırmızı ruj · gözlük YOK · KOYU MOR KALEM ELBİSE · küçük GÜMÜŞ MAKAS kolye · eller boş (kumaş, makas elde YOK) · Müjgan'a, Zerrin'e, Nesrin'e benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbürü gövdesinin yanında; elleri boş: kumaş, makas, iğne YOK.",
  "İfade: kendinden emin, ölçen, biraz alaycı; tek kaşı hafif kalkık, dudaklar kapalı.",
  "Müjgan'a (platin fönlü, krem ipek), Zerrin'e (V4, kısa kır saç, çizgili tişört, önlük) ve Nesrin Hanım'a (V7, koyu örgü, gözlük) benzemiyor: Lâl bembeyaz küt saçlı, kare yüzlü, gözlüksüz, koyu mor kalem elbiseli.",
  "açık bej"),
 (6, "Gülsüm", "gulsum.normal", K, KO,
  "Gülsüm Usta: elli beş yaşında, Lâl Hanım'ın kırk yıllık ustası; rahat, cilveli, her şeyi bilen biri. İNCE ve UZUN boylu. UZUN, ince bir yüz, ince dudaklar, gülme çizgileri. Saçı KIR (gri-beyaz), arkada UZUN bir AT KUYRUĞU. Gözlük YOK. Üstünde dar, ZEYTİN YEŞİLİ ince bir kazak; kollarına SİYAH KOLLUK geçirmiş; önünde koyu gri bir İŞ ÖNLÜĞÜ, önlüğün göğsüne birkaç TOPLU İĞNE iğnelenmiş; boynunda sarı bir MEZURA.",
  "elli beş yaşında · İNCE, UZUN · UZUN ince yüz · KIR saç, uzun AT KUYRUĞU · gözlük YOK · ZEYTİN YEŞİLİ kazak · kollarda SİYAH KOLLUK · koyu gri İŞ ÖNLÜĞÜ, göğsünde TOPLU İĞNELER · boynunda MEZURA · elinde ince belli ÇAY BARDAĞI · Süheyla'ya, Nesrin'e, Nadide'ye benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Sağ elinde tabağıyla birlikte ince belli bir ÇAY BARDAĞI (yarısı çay), göğsü hizasında; öbür eli belinde. Başka nesne YOK.",
  "İfade: rahat, cilveli, her şeyi bilen; bir kaşı hafif kalkık, dudakların bir köşesi gülümsüyor.",
  "Süheyla Hanım'a (V7, tombul, siyah saç, gözlük), Nesrin Hanım'a (V7, koyu örgü, gözlük) ve Nadide Hanım'a (V3, iri, bembeyaz topuz) benzemiyor: Gülsüm ince ve uzun, kır at kuyruklu, gözlüksüz, zeytin yeşili kazaklı, kolluklu.",
  "açık bej"),
 (7, "Saadet Hanım", "saadet.normal", K, KO,
  "Saadet Hanım: yetmiş yaşında, büronun ev sahibi; minyon, \"eski dilber\", tatlı ama iğneleyici. UFAK TEFEK, minyon. YUVARLAK, tatlı bir yüz, ince kırışıklar. Saçı KOYU KIZIL, MİZANPLİ, kabarık, dalgalı. Kırmızı ruj. Üstünde vücuda oturan, BORDO, KADİFE bir elbise, uzun kollu. Boynunda tek sıra İNCİ KOLYE.",
  "yetmiş yaşında · UFAK TEFEK, minyon · YUVARLAK yüz · KOYU KIZIL MİZANPLİ saç · kırmızı ruj · BORDO KADİFE elbise · tek sıra İNCİ kolye · iki elinde üstü beyaz BEZLE ÖRTÜLÜ yuvarlak metal BÖREK TEPSİSİ · Müjgan'a, Feraye'ye benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. İki eliyle, karnının önünde, üstü BEYAZ bir BEZLE ÖRTÜLÜ, yuvarlak, metal bir BÖREK TEPSİSİ tutuyor; tepsinin kenarları iki elin arasında. Başka nesne YOK.",
  "İfade: tatlı, ama \"seni utandıracağım\" diyen bir gülümseme; gözleri kısık, dudaklar kapalı.",
  "Müjgan'a (uzun boylu, platin fönlü) ve Feraye Hanım'a (V4, tombul, simsiyah kabarık saç, mor şal) benzemiyor: Saadet minyon, koyu kızıl mizanpli, bordo kadife elbiseli, inci kolyeli.",
  "açık bej"),
 (8, "Tolga", "tolga.normal", E, EO,
  "Tolga: kırk iki yaşında, düğün organizatörü; telaşlı, herkese \"canım\" diyen, kendini çok önemli sanan biri. UFAK TEFEK, kısa boylu. YUVARLAK bir yüz, temiz traşlı (sakal, bıyık YOK). Saçı AÇIK SARI, KISA, KIVIRCIK. Tek kulağında ince, siyah bir KULAKLIK-MİKROFON (kulağın önünden ağzına uzanan ince çubuklu). Üstünde BEYAZ bir gömlek, onun üstünde dar, TURUNCU bir YELEK; boynunda LACİVERT bir PAPYON. Koyu pantolon.",
  "kırk iki yaşında · UFAK TEFEK · YUVARLAK yüz, temiz traşlı · AÇIK SARI KISA KIVIRCIK saç · tek kulakta ince KULAKLIK-MİKROFON · BEYAZ gömlek · dar TURUNCU YELEK · LACİVERT PAPYON · elinde TABLET, ekranı kendine dönük, arka yüzü düz, logosuz · Ercan'a, Bülent'e, Sadık'a benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Sol elinde göğsü hizasında bir TABLET tutuyor, ekranı kendine dönük (izleyici yalnız düz, logosuz arka yüzünü görüyor); sağ elinin işaret parmağı kulaklığına dokunuyor. Başka nesne YOK.",
  "İfade: telaşlı, yapmacık içten; kaşları kalkık, ağzı \"canım\" der gibi yarı açık bir gülümseme.",
  "Ercan'a (V7 vale, ince, siyah geriye taralı saç, yelek), Bülent'e (iri yarı, kasketli, hardal ceketli) ve Sadık'a (V4, ince uzun, siyah saç, garson önlüğü) benzemiyor: Tolga ufak tefek, sarı kıvırcık saçlı, turuncu yelekli, papyonlu, kulaklıklı.",
  "gri-mavi"),
 (9, "Bülent (vale)", "bulent.normal", "tarz_govde_iri_erkek.jpg", EO,
  "Bülent: yirmilerinin ortasında, Teşvikiye'de bir atölyenin sokağında çalışan genç bir vale; candan, saf, biraz mahcup. İRİ yapılı, GENİŞ omuzlu, kalın boyunlu, eski bir güreşçi gibi; şişman değil, güçlü. Yüzü UZUNCA, çenesi geniş, burnu iri; sinek kaydı TRAŞLI: sakal YOK, bıyık YOK. Saçı AÇIK KUMRAL, kısa ve düz, kasketin altından kulaklarının üstünde görünüyor. Başında SİYAH, siperli bir vale KASKETİ (üstünde hiçbir yazı ya da arma yok). Üstünde HARDAL SARISI, pirinç düğmeli, düz yakalı bir vale CEKETİ, önü kapalı; altında SİYAH kumaş pantolon. YELEK YOK, kulaklık YOK, gözlük YOK.",
  "yirmilerinin ortası · İRİ yapılı, geniş omuzlu · UZUNCA yüz, sinek kaydı TRAŞLI (sakal, bıyık yok) · AÇIK KUMRAL kısa düz saç · başında SİYAH siperli vale KASKETİ (yazısız) · pirinç düğmeli HARDAL SARISI vale ceketi · siyah pantolon · elinde anahtar demeti · YELEK YOK, kulaklık YOK · Tolga'ya, Cengo'ya, Ercan'a benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. Sağ elinde bir avuç araba ANAHTARI (demet hâlinde, halkada, yazısız) gövdesinin önünde tutuyor; sol eli mahcup bir tavırla ensesinde.",
  "İfade: içten, biraz utangaç, sevimli bir gülümseme; kaşları hafif kalkık, borçlu olduğu birini görmüş gibi.",
  "Tolga'ya (ufak tefek, sarı kıvırcık, turuncu yelek, kulaklık), Cengo'ya (koyu dağınık kıvırcık saç, sakal) ve Ercan'a (V7 vale, ince, siyah geriye taralı saç, yelek) benzemiyor: Bülent iri yarı, traşlı, kumral, kasketli, hardal ceketli.",
  "gri-mavi"),
 (10, "Sarkis Usta", "sarkis.normal", E, EO,
  "Sarkis Usta: yetmiş iki yaşında, Kurtuluş'ta kuyruk kesen son terzi; ağır başlı, bilge, hafif alaycı. KISA boylu, TOMBUL, göbekli. OVAL, yumuşak, kırışık bir yüz; bıyık ve sakal YOK. Saçı GÜR, KABARIK, KIR (gri-beyaz), başının çevresinde bulut gibi kabarmış, dağınık değil, toplu. KALIN camlı, yuvarlak, ince metal çerçeveli bir GÖZLÜK. Boynunda sarı bir MEZURA; ağzının köşesinde iki TOPLU İĞNE. Üstünde GRİ bir gömlek, kollarına koyu gri KOLLUK geçirmiş; koyu gri kumaş pantolon, askılı. KASKET YOK, YELEK YOK.",
  "yetmiş iki yaşında · KISA, TOMBUL, göbekli · OVAL yumuşak yüz, bıyık-sakal YOK · GÜR KABARIK KIR saç · KALIN camlı yuvarlak GÖZLÜK · boynunda MEZURA · ağız köşesinde iki TOPLU İĞNE · GRİ gömlek, koyu gri KOLLUK · pantolon askısı · KASKET YOK, YELEK YOK · eller boş (makas YOK) · İsmet Usta'ya, Tahsin Usta'ya, Vedat Bey'e benzemiyor",
  "Poz: TAM İKİ KOL, İKİ EL. İki eli göbeğinin önünde, parmakları birbirine geçmiş, sakin; elleri boş: makas, kumaş, iğne YOK.",
  "İfade: bilge, hafif alaycı; gözlüğünün üstünden bakar gibi, dudaklar kapalı, belli belirsiz bir gülümseme.",
  "İsmet Usta'ya (V5, siyaha boyalı geriye taralı saç), Tahsin Usta'ya (V6, uzun yüz) ve Vedat Bey'e (V7, iri, kel, sakallı) benzemiyor; Rıza Reis'e (V1, kasket, bıyık) benzemiyor: Sarkis kısa ve tombul, gür kabarık kır saçlı, bıyıksız, mezuralı, kolluklu.",
  "açık bej"),
]
DIGER = {"açık bej": "gri-mavi", "gri-mavi": "açık bej"}

for G, ad, anahtar, govde, tarz_ref, tarif, kontrol, poz, ifade, benz, zemin1 in KONUK:
    st = satirlar(anahtar)
    for z, ek in ((zemin1, ""), (DIGER[zemin1], "z")):
        bas = (f"# G{G}{ek} — {ad}, normal (temel)" + (" — ZEMİN DENEMESİ (" + z + ")" if ek else ""))
        zsat = (f"- zemin denemesi: G{G}z ({DIGER[zemin1]}); kesilip saç kenarı temiz olan seçilir (H4)" if not ek
                else f"- zemin denemesi: asıl G{G} ({zemin1}); bu dosya yalnız zemin rengiyle ayrılır (H4)")
        yaz(f"G{G}{ek}", f"""
{bas}

- tür: figür · anahtar: `{anahtar}`
- önce hazır olmalı: yok
{zsat}
- görünüş: form §4/§16 ve `adaylar.tsv` (3 Aralık 2026; `arac_benzerlik.js 2` GEÇTİ). Boy GOMME-13 tablosunda.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/{govde}` — YALNIZ tarz, ölçek, kadraj (başı silik)
2. `../referanslar/{tarz_ref}` — YALNIZ çizim tarzı örneği (kişi, kıyafet, poz alınmaz)

## Satırlar

`arac_satir_resim.js` (3 Aralık 2026, V2 dört kapı yolu: 0 ortu dogru, 1 vale zayif, 2 terzi lal, 3 defne tolga). Codex bu bölümü istem metnine katmaz.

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

def mekan_yaz(G, kod, ad, nerede, mekan, komp, kontrol, ana=None, tarz="tarz_mekan_ic.jpg"):
    if ana:
        refs = (f"1. `onayli/G{ana}.png` — AYNI yer: duvar, tavan, döşeme, mobilya, ışık dili bunun gibi\n"
                f"2. `../referanslar/{tarz}` — yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA")
        giris = ("Birinci referans bu mekânın KENDİSİDİR: malzeme, mobilya ve ışık dili onun gibi kalsın. İkinci referanstan "
                 "yalnız boya dokusu ve renk; onun KOMPOZİSYONUNU ALMA.")
        once = f"G{ana} (onaylı)"
        ekbilgi = f"\n- aynı yer, başka açı/oda (ISTEM-46, SEZON-21): malzeme G{ana}'den."
    else:
        refs = f"1. `../referanslar/{tarz}` — yalnız boya dokusu ve sıcak renk; KOMPOZİSYONUNU ALMA"
        giris = "Referans görselin KOMPOZİSYONUNU ALMA; yalnız boya dokusu ve renk."
        once = "yok"; ekbilgi = ""
    yaz(f"G{G}", f"""
# G{G} — {ad}

- tür: arka plan · anahtar: `{kod}`
- önce hazır olmalı: {once}
- nerede: {nerede} (diyalog "Satır → görsel" tablosu).{ekbilgi}
- SEZON-20: uzaklaşan koridor + ufuk kurgusu vakada en çok bir kez; bu vakada yok.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

{refs}

## Kontrol

{kontrol}

## İstem

```text
{TARZ}

{giris}

{mekan}

{komp}

{MEKAN_SON}
```
""")

ATOLYE = ("Lâl'in atölyesi: Teşvikiye'de eski, zarif bir apartman katında bir moda atölyesi. Yüksek tavan, alçı tavan süsleri, "
          "krem duvarlar, eski balıksırtı parke, büyük pencerelerden yumuşak gün ışığı.")
mekan_yaz(11, "A15", "Lâl'in atölyesi, salon", "ipucu atolye",
  f"Mekân: {ATOLYE} Solda yaldız çerçeveli, ayaklı büyük bir BOY AYNASI. Sağda iki TERZİ MANKENİ, ikisinin de üstü BOŞ (kumaşsız, giysisiz). Arka duvarda tavana kadar RAFLAR, raflarda rulo hâlinde renkli KUMAŞ TOPLARI (yazısız, etiketsiz). Bir köşede geniş bir kesim masası, üstünde katlanmış birkaç kumaş. Yerde küçük, eski bir halı. Dipte, kadrajın sağ kenarında yarı aralık, ahşap bir iç kapı (prova odasına açılır). Hiçbir tabela, kâğıt, yazı, logo YOK.",
  "Kompozisyon: kamera atölyenin girişinde, göz hizasında; ayna solda, iki boş manken sağda, kumaş rafları arka duvarda, iç kapı sağ dipte. Ortası açık bir zemin; ışık pencereden giren gündüz ışığı.",
  "Teşvikiye, eski apartman katı, YÜKSEK tavan, alçı süs · solda yaldız çerçeveli BOY AYNASI · sağda İKİ BOŞ MANKEN (giysisiz) · arka duvarda renkli KUMAŞ TOPLARI rafları (etiketsiz) · kesim masası · sağ dipte yarı aralık iç kapı · gelinlik YOK · yazı YOK · insan YOK · ortası açık")
mekan_yaz(12, "A16", "Atölye, prova odası", "ipucu atolye (\"Ortada çıplak bir manken; örtüsü bir sandalyenin üstünde.\")",
  "Mekân: birinci referanstaki atölyenin AYNISI (aynı duvarlar, tavan süsü, parke), ama bu kez atölyenin küçük, arka PROVA ODASI. Ortada tek bir TERZİ MANKENİ, ÇIPLAK: üstünde hiçbir giysi, gelinlik, kumaş YOK. Mankenin yanında ahşap bir SANDALYE; sandalyenin üstünde katlanmış, büyük, BEYAZ bir ÖRTÜ. Duvarda ÜÇ KANATLI bir boy aynası. Arka duvarda kapalı, ahşap bir ARKA KAPI (avluya açılır). Küçük bir pencereden akşama dönen ışık. Hiçbir yazı, logo YOK.",
  "Kompozisyon: kamera odanın kapısından, göz hizasında; çıplak manken ortanın biraz solunda, sandalye ve üstündeki beyaz örtü mankenin sağında, üç kanatlı ayna sol duvarda, arka kapı dipte. Figürler için önde yer açık.",
  "AYNI atölye (G11'in malzemesi) · küçük PROVA ODASI · ortada TEK, ÇIPLAK MANKEN (gelinlik, kumaş YOK) · yanında SANDALYE, üstünde katlı BEYAZ ÖRTÜ · ÜÇ KANATLI boy aynası · dipte kapalı ahşap ARKA KAPI · yazı YOK · insan YOK · önü açık", ana=11)
mekan_yaz(13, "A17", "Atölyenin arka avlusu", "ipucu gulsum (Gülsüm çay molasında — figürle gelir)",
  "Mekân: birinci referanstaki atölyenin binasının ARKA AVLUSU, gündüz. Küçük, TAŞ döşeli bir avlu; SARMAŞIKLI eski taş duvarlar. Bir köşede alçak bir tabure, yanında küçük bir sehpa, üstünde demlikli bir ÇAYDANLIK ve bir şekerlik. Binadan avluya açılan ahşap ARKA KAPI (AÇIK). Avludan sokağa açılan siyah, demir bir BAHÇE KAPISI. Saksılarda kırmızı sardunyalar. Hiçbir yazı, logo YOK.",
  "Kompozisyon: kamera avlunun ortasından, göz hizasında; açık arka kapı solda, sokağa açılan demir bahçe kapısı sağda dipte, tabure ve çaydanlık sol köşede, sarmaşıklı duvar arkada. Ortası açık; gündüz ışığı, yumuşak gölgeler.",
  "atölye binasının ARKA AVLUSU, TAŞ döşeme · SARMAŞIKLI taş duvar · köşede TABURE, sehpada ÇAYDANLIK · AÇIK ahşap arka kapı · sokağa açılan DEMİR BAHÇE KAPISI · SARDUNYALI saksılar · yazı YOK · insan YOK · ortası açık", ana=11, tarz="tarz_sokak.jpg")
mekan_yaz(14, "A18", "Teşvikiye, atölyenin sokağı", "ipucu vale",
  "Mekân: İstanbul TEŞVİKİYE'de şık, AĞAÇLI, sakin bir sokak, öğleden sonra. Eski, süslü cepheli taş apartmanlar; zemin katta camı perdeli, TABELASIZ bir atölye kapısı. Kaldırım kenarında küçük, YAZISIZ bir VALE KÜRSÜSÜ ve hemen yanında duvara asılı, kapaklı bir ANAHTAR PANOSU (anahtarlar yazısız, numarasız). Kaldırımda park etmiş iki şık araba, YANA dönük, PLAKALARI GÖRÜNMÜYOR. Ağaçların gölgesi kaldırımda. Hiçbir tabela, levha, numara, yazı, logo YOK.",
  "Kompozisyon: kamera kaldırımda, göz hizasında, sokağın boyunca; atölye kapısı solda, vale kürsüsü ve anahtar panosu ortanın sağında, arabalar sağ kenarda yan dönük, ağaçlar sokak boyunca. Ortası açık; sıcak öğleden sonra ışığı.",
  "TEŞVİKİYE, ağaçlı şık sokak · süslü taş apartmanlar · zemin katta TABELASIZ, perdeli atölye kapısı · YAZISIZ VALE KÜRSÜSÜ · duvarda ANAHTAR PANOSU (numarasız) · iki araba YAN DÖNÜK, PLAKA GÖRÜNMÜYOR · tabela, yazı YOK · insan YOK · ortası açık", tarz="tarz_sokak.jpg")
mekan_yaz(15, "A19", "Ersoy'ların salonu, Nişantaşı", "ipucu defne (Defne pencerenin önünde — figürle gelir)",
  "Mekân: Nişantaşı'nda zengin, yeni, soğuk tonlu bir apartman SALONU, gündüz. Yüksek tavan, ortada KRİSTAL bir AVİZE. Beyaz-gri duvarlar, açık renk geniş parke. KREM rengi, köşeli, modern koltuklar; cam bir orta sehpa, üstünde beyaz ORKİDELER. Büyük bir PENCERE, önünde yere kadar inen uzun, ince TÜL PERDE; dışarıda karşı apartmanların cepheleri. Duvarlarda çerçevesiz, soyut, gri-mavi tablolar (yazısız). Hiçbir yazı, logo, fotoğraf YOK.",
  "Kompozisyon: kamera salonun içinden, göz hizasında; büyük pencere ve tül perde ortanın biraz sağında, koltuklar solda, avize üstte ortada. Ortası açık; gündüz ışığı, soğuk ve temiz renkler (Peri'nin sıcak, eski salonuna benzemiyor).",
  "Nişantaşı, ZENGİN, YENİ, SOĞUK tonlu salon · KRİSTAL AVİZE · KREM modern koltuklar · cam sehpada BEYAZ ORKİDE · büyük PENCERE, yere inen TÜL PERDE · soyut tablolar (yazısız) · aile fotoğrafı, yazı YOK · insan YOK · ortası açık")
mekan_yaz(16, "A20", "Otel balo salonu, balon kemeri", "ipucu prova, kovalamaca (dans pisti)",
  "Mekân: İstanbul'da, Boğaz kıyısında büyük, eski, şık bir otelin BALO SALONU, gündüz. Tavanda KRİSTAL avizeler. Ortada cilalı, parlak, ahşap bir DANS PİSTİ. Pistin çevresinde beyaz örtülü, henüz BOŞ yuvarlak masalar ve sandalyeler. Pistin ortasında PEMBE ve BEYAZ balonlardan büyük bir BALON KEMERİ. Arka duvarda büyük, kemerli pencerelerden BOĞAZ ve karşı kıyı. Bir köşede, tekerlekli bir arabanın üstünde BEŞ KATLI, beyaz bir DÜĞÜN PASTASI. Hiçbir tabela, pano, yazı, logo YOK.",
  "Kompozisyon: kamera pistin bir ucunda, göz hizasında; balon kemeri ortanın biraz arkasında, pist önde parlıyor, masalar iki yanda, pencereler ve Boğaz arkada, pasta arabası sağ köşede. Ortası açık; parlak gündüz ışığı.",
  "BOĞAZ kıyısında otel BALO SALONU · KRİSTAL avizeler · cilalı ahşap DANS PİSTİ · beyaz örtülü BOŞ yuvarlak masalar · ortada PEMBE-BEYAZ BALON KEMERİ · kemerli pencerelerden BOĞAZ · köşede arabada BEŞ KATLI beyaz pasta · yazı, pano YOK · insan YOK · ortası açık")
mekan_yaz(17, "A20b", "Balo salonu, 2. açı (prova sırası)", "yüzleşmeler (dört sonuç), kovalamaca başı",
  "Mekân: birinci referanstaki balo salonunun AYNISI (aynı avizeler, pist, masalar, balon kemeri), ama TERS açıdan: salonun giriş tarafına bakıyoruz. Önde pistin kenarı. Sağda üst üste İSTİFLENMİŞ sandalyeler ve yanlarında katlanmış BEYAZ SANDALYE ÖRTÜLERİ YIĞINI. Kadrajın üst kenarında balon kemerinin bir ucu. Dipte salonun çift kanatlı, büyük KAPISI (kapalı). Hiçbir yazı, logo YOK. Yerde pirinç YOK (pirinç karede gelir).",
  "Kompozisyon: kamera pistin ortasından girişe doğru, göz hizasında; çift kanatlı kapı dipte ortada, istiflenmiş sandalyeler ve örtü yığını sağda, balon kemerinin ucu üstte solda. Ortası açık; gündüz ışığı.",
  "G16 ile AYNI salon, TERS açı · önde pist kenarı · sağda İSTİFLİ sandalyeler + BEYAZ SANDALYE ÖRTÜSÜ YIĞINI · üstte balon kemerinin ucu · dipte büyük ÇİFT KANATLI kapı · yerde pirinç YOK · yazı YOK · insan YOK · ortası açık", ana=16)
mekan_yaz(18, "A21", "Otelin pasta mutfağı", "kovalamaca 2 (K23)",
  "Mekân: birinci referanstaki otelin PASTA MUTFAĞI. ÇELİK tezgâhlar, beyaz fayans duvarlar, tavanda parlak lambalar. Ortadaki tezgâhta tadım için hazır BEŞ KATLI, beyaz bir DÜĞÜN PASTASI (ara katlarda fıstık yeşili krema). Yer ISLAK, parlak fayans. Duvarda askıda beyaz aşçı önlükleri; raflarda çelik kaplar, pasta kalıpları. Hiçbir yazı, logo, etiket YOK.",
  "Kompozisyon: kamera mutfak kapısından, göz hizasında; çelik tezgâh ve pasta ortada, ıslak zemin önde parlıyor, askıdaki önlükler sol duvarda, raflar sağda. Ortası açık; parlak, beyaz mutfak ışığı.",
  "otel PASTA MUTFAĞI · ÇELİK tezgâhlar, BEYAZ fayans · tezgâhta BEŞ KATLI beyaz DÜĞÜN PASTASI, fıstık yeşili ara kat · ISLAK parlak zemin · askıda beyaz önlükler · yazı, etiket YOK · insan YOK · ortası açık", ana=16)
mekan_yaz(19, "A22", "Sarkis Usta'nın dükkânı, Kurtuluş", "ipucu terzi",
  "Mekân: İstanbul KURTULUŞ'ta dar bir sokakta eski, küçük bir TERZİ DÜKKÂNI, öğleden sonra. Uzun, eski, ahşap bir TEZGÂH; üstünde eski, siyah, pedallı bir DİKİŞ MAKİNESİ (markasız), makaralar, bir mezura. Duvarda askılarda KILIFLI giysiler (kılıflar düz, yazısız). Bir köşede bir TERZİ MANKENİ, üstünde fildişi DANTEL bir GELİNLİK; kuyruğu yarıya kadar SÖKÜLMÜŞ. Sokağa bakan VİTRİN CAMI (camda yazı YOK). Hiçbir tabela, yazı, logo, etiket YOK.",
  "Kompozisyon: kamera dükkânın içinden, göz hizasında; tezgâh ve dikiş makinesi solda, gelinlikli manken sağda biraz arkada, kılıflı giysiler arka duvarda, vitrin camı sol dipte. Ortası açık; sıcak öğleden sonra ışığı vitrinden.",
  "KURTULUŞ, dar, eski TERZİ DÜKKÂNI · ahşap TEZGÂH · siyah eski DİKİŞ MAKİNESİ (markasız) · askıda KILIFLI giysiler (yazısız) · köşede MANKENDE fildişi DANTEL GELİNLİK, KUYRUĞU YARIYA KADAR SÖKÜLMÜŞ · VİTRİN camı (yazısız) · tabela, yazı YOK · insan YOK · ortası açık")

print("yazıldı:", len(os.listdir(PR)), "istem")
