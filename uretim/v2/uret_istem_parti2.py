# Vaka 2 Parti 2 istemleri (3 Aralık 2026, Oğuz Bey'in bilgisayarı). Kalıp: uretim/v5/uret_istem_parti2.py.
# Peri `tayyor` ve Cengo `takim` temel figürleri karttan (G1, G2); 8 konuğun kıyafet kartı (temeller G3–G10).
# Kullanım: python -I uret_istem_parti2.py satir_resim.md   → prompts/G20..G29.md
import os, re, sys

KOK = os.path.dirname(os.path.abspath(__file__))
PR = os.path.join(KOK, "prompts")
SATIR, cur = {}, None
for l in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"^### ([a-z0-9_.]+) \(", l)
    if m: cur = m.group(1); SATIR[cur] = []; continue
    if l.startswith("## "): cur = None; continue
    if cur and l.startswith("- "): SATIR[cur].append(l.rstrip("\n"))

def satirlar(k):
    if not SATIR.get(k): raise SystemExit("satır yok: " + k)
    return "\n".join(SATIR[k][:7])

def yaz(ad, metin):
    with open(os.path.join(PR, ad + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(metin.strip("\n") + "\n")

SON_REF = ("Son referans YALNIZ bitmiş çizim tarzı örneğidir: boya dokusu, ince kontur, yumuşak gölgeler, yüz çiziminin "
           "gerçekçiliği, renkler ve ölçek onun gibi olsun. Oradaki kişinin yüzünü, saçını, kıyafetini ve pozunu ALMA. "
           "Karikatür değil: doğal yüz oranları, abartısız ifade.")
YAZI = "Görselde hiçbir yazı, harf, rakam, logo ya da etiket olmasın."
BAKIS = ("Başın açısı: burnu kadrajın soluna bakıyor; yüzü üç çeyrek, iki göz de görünüyor. Gözler kadrajın soluna, yatay "
         "bakıyor; yukarı, aşağı ya da kameraya değil. Profil değil: uzaktaki göz de açıkça görünüyor.")
SAC = "Saçın dış çizgisi toplu ve net: arka plana taşan ince tek teller, havada kıvrılan uçlar yok."
KADRAJ = ("Kadraj: DİKEY 4:5. Tek kişi, ayakta, kadrajın ortasında. Uyluk ortasından yukarısı; başın tepesinin üstünde ince "
          "bir boşluk. Arka plan: düz, tek renk {z}; gölgesiz, dokusuz, lekesiz, renk geçişi yok (bilgisayarda doldurulmuş "
          "tek renk gibi); hiçbir nesne yok.")
KART_REF = ("Kart YALNIZ kıyafetin kesimi, boyu ve rengi içindir; kartın çizim tarzını, ışığını, yüzünü ve pozunu ALMA.")
SATIR_BAS = ("`arac_satir_resim.js` (3 Aralık 2026, V2 dört kapı yolu: 0 ortu dogru, 1 vale zayif, 2 terzi lal, "
             "3 defne tolga). Codex bu bölümü istem metnine katmaz.")
FIG_SON = """Çıplaklık yok.

{yazi}

Görselin oranı TAM 4:5, dikey (1122×1402).

{son}"""

# ---------------- Peri, tayyör (temel) ----------------
yaz("G20", f"""
# G20 — Peri, zümrüt yeşili tayyör, normal (temel)

- tür: figür · anahtar: `peri.tayyor.normal`
- önce hazır olmalı: G1 (kıyafet kartı, onaylı)
- zemin: açık bej (`zemin.tsv`, `arac_zemin.py`: %0,10)
- kıyafet hâli: `tayyor` (vaka boyunca). `kas`, `merakli`, `sasirmis`, `utanmis`, `aci`; `kremali` ve `ortulu` hâlleri Parti 3'te bu temelden.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/peri_bas.jpg` — Peri'nin yüzü (yalnız yüz)
2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ tarz, ölçek, kadraj (başı silik)
3. `onayli/G1.png` — kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; yüzü, pozu alınmaz
4. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Satırlar

{SATIR_BAS}

{satirlar("peri.tayyor.normal")}

## Kontrol

tayyör karttaki gibi (ZÜMRÜT YEŞİLİ, kısa, belden oturan, TEK DÜĞMELİ ceket, altında bluz YOK) · V yaka DERİN · aynı yeşil DAR KALEM ETEK · ince ten rengi çorap (bu kadrajda görünmeyebilir) · TEK İNCİ küpe · saç ensede SIKI TOPUZ · eller BOŞ · yüz peri_bas ile aynı · zemin açık bej

## İstem

```text
Birinci referans görseldeki kadının AYNISI: aynı yüz, aynı kızıl-kahve saç rengi, aynı ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ çizim tarzı, ölçek ve kadraj içindir: başı bilerek silindi; oradaki kıyafeti ve pozu alma.

Üçüncü referans kıyafet kartıdır: kıyafet kart nasılsa öyle. {KART_REF}

Peri: eski bir güzellik kraliçesi, şimdi dedektif; bugün eski günlerden kalma zarif tayyörüyle bürosunda yeni bir müşteriyi dinliyor.

Peri'nin kıyafeti: kart referansındaki kıyafet, aynen: ZÜMRÜT YEŞİLİ ince yün tayyör; KISA, belden oturan, TEK DÜĞMELİ ceket, kolları bileğe kadar; ceketin altında bluz YOK. Aynı yeşil kumaştan DAR bir KALEM ETEK, dizin hemen üstünde. Kartta görünmeyen: ceketin V yakası DERİN, dekoltesi belirgin; ceket tek düğmesinden ilikli. Kızıl-kahve saçı ensede SIKI, düzgün bir TOPUZ. Kulaklarında TEK, küçük bir İNCİ küpe; başka takı YOK. Bacaklarında ince, ten rengi çorap; ayaklarında kırmızı stiletto (bu kadrajda görünmez).

Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbür kolu gövdesinin yanında, eli gevşek. Ağırlığı bir bacağında, kalçası hafif yana kırık, omzu hafif geride. Elinde nesne yok.

{BAKIS}

İfade: sakin, kendinden emin, dikkatle dinleyen bir kadın; dudaklarında belli belirsiz bir gülümseme.

Çekicilik: en üst seviyede zarif ve seksi; dekolte, belin inceliği, kalçanın ve bacağın hattı korunur.

{SAC}

{KADRAJ.format(z="açık bej")}

{FIG_SON.format(yazi=YAZI, son=SON_REF)}
```
""")

# ---------------- Cengo, takım (temel) ----------------
yaz("G21", f"""
# G21 — Cengo, ödünç lacivert takım + bordo kravat, normal (temel)

- tür: figür · anahtar: `cengo.takim.normal`
- önce hazır olmalı: G2 (kıyafet kartı, onaylı)
- zemin: açık bej (`zemin.tsv`, `arac_zemin.py`: %0,85)
- kıyafet hâli: `takim` (vaka boyunca). `kas`, `gulen`, `yumusak` ve `buket` Parti 3'te bu temelden.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../v3/onayli/G4.png` — Cengo'nun onaylı eski temeli (Vaka 3): YÜZ, SAÇ, ÇİZİM TARZI, IŞIK, açık bej zemin ve kadraj buradan; kıyafeti alınmaz
2. `onayli/G2.png` — kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz
3. `../referanslar/tarz_ornek_erkek.jpg` — YALNIZ çizim tarzı örneği

## Satırlar

{SATIR_BAS}

{satirlar("cengo.takim.normal")}

## Kontrol

yüz v3 G4'ünkü · KOYU LACİVERT TAKIM, bir beden KÜÇÜK: ceket kolları bilekten KISA · BEYAZ gömlek, boyna kadar ilikli · BORDO KRAVAT · göğüs cebinden TELİN ucu · boncuklu bileklik kadrajın SAĞındaki bilekte, kısa kolun altından görünüyor · eller boş · zemin açık bej

## İstem

```text
Birinci referans Cengo'nun onaylı eski resmidir: yüz, koyu dalgalı dağınık saç, kısa sakal, boyalı çizim tarzı, sıcak ışık ve renkler ONUN GİBİ olsun. Oradaki kıyafeti (haki ceket, gri tişört) ve pozu ALMA. Bu resim katalog ya da moda çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok; birinci referanstaki gibi boyalı, sıcak, dokulu. Aynı düz açık bej arka plan, aynı ölçek ve kadraj.

İkinci referans kıyafet kartıdır: kıyafet kart nasılsa öyle. {KART_REF}

Cengo: otuzlarının ortasında, uzun boylu, geniş omuzlu, yakışıklı, dağınık bir adam; bugün ödünç bir takımın içinde, alışık olmadığı bir kravatla.

Kıyafet: kart referansındaki kıyafet, aynen: ona BİR BEDEN KÜÇÜK gelen KOYU LACİVERT takım; ceketin kolları bileklerinden KISA, ceket önden tek düğmeyle zor iliklenmiş. Altında BEYAZ gömlek, düğmeleri boynuna kadar ilikli; boynunda koyu BORDO KRAVAT. Ceketin göğüs cebinden ince bir telin ucu görünüyor. Kadrajın SAĞ tarafında kalan bileğinde, kısa kalan kolun altından açıkça görünen RENKLİ BONCUKLU, ucuz, çocuk işi bir bileklik.

Poz: TAM İKİ KOL, İKİ EL. Bir eli kravatının düğümünü hafifçe gevşetiyor, öbür kolu gövdesinin yanında, eli gevşek; omuzları rahat. Elinde nesne yok.

{BAKIS}

İfade: keyifli, hafif mahcup bir yarım gülümseme; takımın içinde rahat değil ama belli etmiyor.

{SAC}

{KADRAJ.format(z="açık bej")}

{FIG_SON.format(yazi=YAZI, son=SON_REF)}
```
""")

# ---------------- Konuk kıyafet kartları ----------------
K, KI = "tarz_govde_kadin.jpg", "tarz_ornek_kadin.jpg"
E, EI = "tarz_govde_erkek.jpg", "tarz_ornek_erkek.jpg"
IRI = "tarz_govde_iri_erkek.jpg"
KONUK = [
 (22, "G3", "Müjgan Hanım", K, KI,
  "TAM BOY · belden yukarısı G3 gibi (uzun düz platin saç, başında beyaz çerçeveli güneş gözlüğü, kalın altın zincir, krem ipek elbise, ince altın kemer, iri tek taş yüzük) · elbise DİZİN ÜSTÜNDE · ince ALTIN TOPUKLU ayakkabı · çorap yok · eller boş",
  "dar, KREM rengi, parlak İPEK elbise, kruvaze V yaka, belinde ince ALTIN kemer; boynunda kalın altın zincir; başının üstünde beyaz çerçeveli güneş gözlüğü; parmağında iri tek taş yüzük (temeldeki gibi). Elbisenin eteği dizin ÜSTÜNDE bitiyor; çorap yok. Ayaklarında ince, ALTIN rengi, yüksek topuklu ayakkabı. Çanta, telefon YOK."),
 (23, "G4", "Defne", K, KI,
  "TAM BOY · belden yukarısı G4 gibi (simsiyah düz omuz boyu saç, ince siyah gözlük, beyaz ipek gömlek belde düğümlü) · BEJ yüksek bel dar PANTOLON, bileğe kadar · ince topuklu, ince bantlı TEN RENGİ SANDALET · gümüş nişan yüzüğü · eller boş",
  "üst düğmeleri açık, belde düğümlenmiş, ince BEYAZ İPEK gömlek; ince siyah çerçeveli gözlük; parmağında ince gümüş nişan yüzüğü (temeldeki gibi). Vücuda oturan, BEJ, yüksek bel, dar PANTOLON, bileğe kadar. Ayaklarında ince topuklu, ince bantlı, ten rengi SANDALET. Çanta, bardak YOK."),
 (24, "G5", "Lâl Hanım", K, KI,
  "TAM BOY · belden yukarısı G5 gibi (kabarık bembeyaz saç, iri yuvarlak siyah gözlük, kırmızı ruj, kayık yaka uzun kollu KOYU MOR elbise, gümüş makas kolye) · KALEM ELBİSE DİZİN ALTINDA biter · SİYAH STİLETTO · çorap yok · eller boş (kılıf YOK)",
  "vücudu saran, kayık yakalı, uzun kollu, KOYU MOR KALEM ELBİSE; boynunda küçük gümüş makas kolye; iri, yuvarlak, kalın siyah çerçeveli gözlük; kırmızı ruj (temeldeki gibi). Elbisenin eteği DAR, dizin hemen ALTINDA bitiyor; çorap yok. Ayaklarında ince topuklu SİYAH STİLETTO. Elbise kılıfı, çanta YOK."),
 (25, "G6", "Gülsüm", K, KI,
  "TAM BOY · belden yukarısı G6 gibi (sapsarı at kuyruğu, fıstık yeşili kazak, siyah kolluklar, krem zeminli kırmızı çiçekli önlük, mezura) · önlük DİZE kadar · KOYU GRİ kumaş pantolon · SİYAH, düz, bağcıksız ayakkabı · eller boş (çay bardağı YOK)",
  "fıstık yeşili örgü kazak, kollarında siyah kolluklar; üstünde krem zeminli, kırmızı çiçekli iş önlüğü, önlükte toplu iğneler; boynunda sarı mezura (temeldeki gibi). Önlük DİZE kadar iniyor. Altında KOYU GRİ, rahat kumaş pantolon; ayaklarında SİYAH, düz tabanlı, bağcıksız, sade ayakkabı. Çay bardağı, tabak YOK."),
 (26, "G7", "Saadet Hanım", K, KI,
  "TAM BOY · belden yukarısı G7 gibi (koyu kızıl mizanpli saç, kırmızı ruj, dar BORDO KADİFE elbise, inci kolye) · elbise DİZİN ALTINDA, baldır ortasında · ince TEN RENGİ çorap · SİYAH, alçak topuklu, kapalı ayakkabı · eller boş (tepsi YOK)",
  "dar, BORDO KADİFE elbise, uzun kollu; boynunda tek sıra inci kolye; koyu kızıl, mizanpli saç; kırmızı ruj (temeldeki gibi). Elbisenin eteği dizin ALTINDA, baldır ortasında bitiyor. Bacaklarında ince, ten rengi çorap; ayaklarında SİYAH, alçak topuklu, kapalı, sade ayakkabı. Börek tepsisi, örtü, çanta YOK."),
 (27, "G8", "Tolga", E, EI,
  "TAM BOY, UFAK TEFEK · belden yukarısı G8 gibi (sarı kısa kıvırcık saç, tek kulakta kulaklık-mikrofon, turuncu dar yelek, beyaz gömlek, lacivert papyon) · LACİVERT dar kumaş pantolon · KAHVERENGİ, parlak, bağcıksız ayakkabı · eller boş (tablet YOK)",
  "turuncu, dar, düğmeli yelek; beyaz gömlek, kolları hafif kıvrılmış; boynunda lacivert papyon; tek kulağında kulaklık-mikrofon (temeldeki gibi). Altında LACİVERT, dar kesim kumaş pantolon; ayaklarında KAHVERENGİ, parlak, bağcıksız deri ayakkabı. Tablet, telefon YOK. Ufak tefek, kısa boylu bir adam."),
 (28, "G9", "Bülent (vale)", IRI, EI,
  "TAM BOY, İRİ YAPILI · belden yukarısı G9 gibi (açık kumral kısa saç, siyah siperli vale kasketi, pirinç düğmeli HARDAL SARISI vale ceketi) · SİYAH pantolon · SİYAH, parlak, bağcıklı ayakkabı · eller boş (anahtar YOK)",
  "başında siyah, siperli vale kasketi; pirinç düğmeli, HARDAL SARISI vale ceketi, düğmeleri ilikli (temeldeki gibi). Altında SİYAH, düz kumaş pantolon; ayaklarında SİYAH, parlak, bağcıklı deri ayakkabı. Anahtar demeti, rozet, yaka kartı, yazı YOK."),
 (29, "G10", "Sarkis Usta", E, EI,
  "TAM BOY, KISA BOYLU, ince, hafif kambur · belden yukarısı G10 gibi (kömür karası geriye taranmış kısa saç, yuvarlak gözlük, gri gömlek, siyah pantolon askısı, siyah kolluklar, boynunda sarı mezura) · KOYU GRİ pileli kumaş pantolon · eskimiş KAHVERENGİ, bağcıklı ayakkabı · eller boş",
  "gri gömlek, kollarında siyah kolluklar; siyah pantolon askısı; boynunda sarı mezura; yuvarlak, ince çerçeveli gözlük (temeldeki gibi). Altında KOYU GRİ, pileli, bol kumaş pantolon; ayaklarında eskimiş, KAHVERENGİ, bağcıklı deri ayakkabı. Makas, iğne, kumaş YOK. Kısa boylu, ince, hafif kambur yaşlı bir adam."),
]
for G, temel, ad, govde, ornek, kontrol, kiyafet in KONUK:
    yaz(f"G{G}", f"""
# G{G} — {ad} (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; ISTEM-17, SATIR-8) · anahtar: yok
- önce hazır olmalı: {temel} (onaylı temel). Her konuğa kart — ISTEM-17; belden aşağısı Parti 2 onayında Oğuz Bey'e.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `onayli/{temel}.png` — bu kişinin onaylı temeli: YÜZ, SAÇ, belden yukarı kıyafet ve ÇİZİM TARZI buradan; pozu alınmaz
2. `../referanslar/{govde}` — YALNIZ tam boy ölçek (başı silik); kıyafeti, pozu alınmaz
3. `../referanslar/{ornek}` — YALNIZ çizim tarzı örneği

## Kontrol

{kontrol} · zemin açık gri

## İstem

```text
KIYAFET KARTI: bu resim kıyafetin ölçü resmidir. Kadraj TAM BOY, TEK KİŞİ: başın tepesinden ayakkabının altına kadar bütün beden kadrajda; ayaklar KESİLMİYOR, ayakkabının altında ince bir boşluk var. Önden, dimdik ayakta, ağırlık iki ayakta; kollar gövdenin yanında, hafif açık, kıyafetin önünü kapatmıyor. Yüz sakin ve nötr, hafif yana bakıyor, kameraya değil. Arka plan: düz, tek renk açık gri; gölgesiz, dokusuz, hiçbir nesne yok.

Birinci referans bu kişinin onaylı resmidir: aynı yüz, aynı saç, aynı beden yapısı; belden yukarısı (kıyafet, takılar) ONUN AYNISI; boyalı çizim tarzı, sıcak ışık ve renkler onun gibi. Bu kart yalnız belden aşağısını tamamlar. Bu resim katalog ya da moda çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok. İkinci referans YALNIZ tam boy ölçek içindir; başı bilerek silindi, oradaki kıyafeti ve pozu alma.

Kıyafet: {kiyafet}

Boya dokusu yüzde, saçta ve ışıkta; kumaş pürüzsüz, yumuşak geçişli (köşeli kırışık, buruşturulmuş kâğıt ya da folyo dokusu yok).

{SON_REF}

İKİ kolu, İKİ eli var; eller boş.

Çıplaklık yok.

{YAZI}

Görselin oranı TAM 2:3, dikey (1024×1536).
```
""")
print("yazıldı G20–G29")
