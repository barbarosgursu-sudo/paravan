# Vaka 4 Parti 2 istemleri (28 Kasım 2026, Oğuz Bey'in bilgisayarı). Kalıp: uretim/v5/uret_istem_parti2.py.
# Kullanım: python -I uret_istem_parti2.py satir_resim.md   → prompts/G21..G30.md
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
SATIR_BAS = ("`arac_satir_resim.js` (28 Kasım 2026, V4 dört kapı yolu: 0 soz dogru, 1 aksam zayif, 2 ilham tarik, "
             "3 cozmez4 rana). Codex bu bölümü istem metnine katmaz.")
FIG_SON = """Çıplaklık yok.

{yazi}

Görselin oranı TAM 4:5, dikey (1122×1402).

{son}"""

def peri(G, kart, anahtar, baslik, hal, kontrol, kiyafet, poz, ifade, sahne):
    yaz(f"G{G}", f"""
# G{G} — Peri, {baslik}, normal (temel)

- tür: figür · anahtar: `{anahtar}`
- önce hazır olmalı: {kart} (kıyafet kartı, onaylı)
- zemin: açık bej (`zemin.tsv`, `arac_zemin.py`)
- kıyafet hâli: {hal}

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../referanslar/peri_bas.jpg` — Peri'nin yüzü (yalnız yüz)
2. `../referanslar/tarz_govde_kadin.jpg` — YALNIZ tarz, ölçek, kadraj (başı silik)
3. `onayli/{kart}.png` — kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; yüzü, pozu alınmaz
4. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Satırlar

{SATIR_BAS}

{satirlar(anahtar)}

## Kontrol

{kontrol} · eller BOŞ · yüz peri_bas ile aynı · zemin açık bej

## İstem

```text
Birinci referans görseldeki kadının AYNISI: aynı yüz, aynı kızıl-kahve saç rengi, aynı ela-yeşil gözler, kırmızı ruj. İkinci referans YALNIZ çizim tarzı, ölçek ve kadraj içindir: başı bilerek silindi; oradaki kıyafeti ve pozu alma.

Üçüncü referans kıyafet kartıdır: kıyafet kart nasılsa öyle. {KART_REF}

Peri: eski bir güzellik kraliçesi, şimdi dedektif; {sahne}

Peri'nin kıyafeti: {kiyafet}

{poz}

{BAKIS}

{ifade}

Çekicilik: en üst seviyede zarif ve seksi; dekolte, belin inceliği, kalçanın ve bacağın hattı korunur.

{SAC}

{KADRAJ.format(z="açık bej")}

{FIG_SON.format(yazi=YAZI, son=SON_REF)}
```
""")


PERI_AYAK = "Ayaklarında diz üstüne çıkan kahverengi süet çizme, çorap yok (bu kadrajda görünmez; bu vakada kırmızı stiletto yok)."

peri(21, "G1", "peri.kase.normal", "deve tüyü kaşe palto + kırmızı eşarp",
     "`kase` (palto kapalı: dışarıda, kafede, yüzleşme). `telveli`, `salli` ve ifadeler Parti 3'te bu temelden.",
     "palto karttaki gibi (uzun deve tüyü kaşe, beli KUŞAKLI, geniş yakalı), KAPALI · boynunda KIRMIZI ipek EŞARP · BÜYÜK ALTIN HALKA küpe · saç açık, dalgalı",
     "kart referansındaki kıyafet, aynen: uzun, deve tüyü rengi kaşe palto, beli kuşakla sıkıca bağlı, geniş devrik yakalı, KAPALI; boynunda kırmızı ipek eşarp, iki ucu göğsünün önünde. Kartta görünmeyen: kuşak belini iyice inceltiyor; yakanın arasından kısa siyah triko elbisenin V yakası belli belirsiz görünüyor. Saçı AÇIK, omuzlarına dökülen iri, dalgalı bukleler. Kulaklarında büyük, ince altın halka küpeler. " + PERI_AYAK,
     "Poz: TAM İKİ KOL, İKİ EL. Bir eli kırmızı eşarbının ucunu hafifçe tutuyor, öbür kolu gövdesinin yanında, eli gevşek. Ağırlığı bir bacağında, kalçası hafif yana kırık. Elinde başka nesne yok.",
     "İfade: sakin, kendinden emin, dikkatle dinleyen bir kadın; dudaklarında belli belirsiz bir gülümseme.",
     "bugün Cihangir'de bir kafeye gidiyor; serin bir sonbahar günü.")

peri(22, "G2", "peri.kase_acik.normal", "kısa siyah triko elbise, paltosuz",
     "`kase_acik` (yalnız büroda: palto askıda; giriş çekicilik anından sonra ve konuşma).",
     "elbise karttaki gibi (KISA SİYAH TRİKO, vücuda oturan, uzun kollu, dizin üstünde) · PALTO YOK · V yaka DERİN · KIRMIZI eşarp boynunda · ALTIN HALKA küpe · saç açık, dalgalı",
     "kart referansındaki kıyafet, aynen: kısa, siyah, ince triko elbise, vücuda oturan, uzun kollu, eteği dizin üstünde; boynunda kırmızı ipek eşarp. Palto YOK. Kartta görünmeyen: elbisenin V yakası DERİN, dekoltesi belirgin; eşarbın iki ucu dekoltenin iki yanından sarkıyor, dekolteyi örtmüyor. Saçı AÇIK, omuzlarına dökülen iri, dalgalı bukleler. Kulaklarında büyük, ince altın halka küpeler. " + PERI_AYAK,
     "Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbür kolu gövdesinin yanında, eli gevşek. Ağırlığı bir bacağında, kalçası hafif yana kırık, omzu hafif geride. Elinde nesne yok.",
     "İfade: kendinden emin, hafif muzip; dudaklarında belli belirsiz bir gülümseme.",
     "büroda paltosunu askıya asmış, iş konuşuyor.")

yaz("G23", f"""
# G23 — Cengo, eskimiş kahverengi deri ceket + nazar boncuğu, normal (temel)

- tür: figür · anahtar: `cengo.deri.normal`
- önce hazır olmalı: G3 (kıyafet kartı, onaylı)
- zemin: açık bej (`zemin.tsv`)
- kıyafet hâli: `deri` (vaka boyunca). `salli` ve ifadeler Parti 3'te bu temelden.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../v3/onayli/G4.png` — Cengo'nun onaylı eski temeli (Vaka 3): YÜZ, SAÇ, ÇİZİM TARZI, IŞIK, açık bej zemin ve kadraj buradan; kıyafeti alınmaz
2. `onayli/G3.png` — kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz
3. `../referanslar/tarz_ornek_erkek.jpg` — YALNIZ çizim tarzı örneği

## Satırlar

{SATIR_BAS}

{satirlar("cengo.deri.normal")}

## Kontrol

yüz v3 G4'ünkü · ESKİMİŞ KAHVERENGİ DERİ CEKET, önü açık · SİYAH tişört · koyu KOT · boynunda ince deri ipte MAVİ NAZAR BONCUĞU · ceketin göğüs cebinden TELİN ucu · boncuklu bileklik kadrajın SAĞındaki bilekte · eller boş · zemin açık bej

## İstem

```text
Birinci referans Cengo'nun onaylı eski resmidir: yüz, koyu dalgalı dağınık saç, kısa sakal, boyalı çizim tarzı, sıcak ışık ve renkler ONUN GİBİ olsun. Oradaki kıyafeti (haki ceket, gri tişört) ve pozu ALMA. Bu resim katalog ya da moda çizimi DEĞİL: kalın siyah kontur, düz boya, soğuk stüdyo ışığı yok; birinci referanstaki gibi boyalı, sıcak, dokulu. Aynı düz açık bej arka plan, aynı ölçek ve kadraj.

İkinci referans kıyafet kartıdır: kıyafet kart nasılsa öyle. {KART_REF}

Cengo: otuzlarının ortasında, uzun boylu, yakışıklı, dağınık bir adam; bugün Cihangir'de, keyifli.

Kıyafet: kart referansındaki kıyafet, aynen: eskimiş, yumuşamış kahverengi deri ceket, önü açık; altında düz siyah tişört; koyu mavi kot. Boynunda ince deri ipe takılı tek bir mavi nazar boncuğu, tişörtün üstünde. Ceketin göğüs cebinden ince bir telin ucu görünüyor. Kadrajın SAĞ tarafında kalan bileğinde renkli boncuklu, ucuz, çocuk işi bir bileklik.

Poz: TAM İKİ KOL, İKİ EL. Bir eli kotunun cebinde, öbür kolu gövdesinin yanında, eli gevşek; omuzları rahat. Elinde nesne yok.

{BAKIS}

İfade: keyifli, hınzır bir yarım gülümseme.

{SAC}

{KADRAJ.format(z="açık bej")}

{FIG_SON.format(yazi=YAZI, son=SON_REF)}
```
""")

yaz("G24", f"""
# G24 — Gizem, kırmızı elbise (bu kıyafetin temeli)

- tür: figür · anahtar: `gizem.kirmizi`
- önce hazır olmalı: G5 (kıyafet kartı, onaylı)
- zemin: açık bej (`zemin.tsv`)
- yalnız kapanış (form §14: kural 15b'ye tek seferlik bilinçli istisna). `kirmizi_isveli` Parti 3'te bu temelden. `kadife4` hâlleri (`kadife4_isveli`, `kadife4_kahve`) Parti 3'te kart G4'ten.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `../v3/referanslar/gizem_bas.png` — Gizem'in başı (Vaka 3 onaylı G9'un baş kırpığı)
2. `onayli/G5.png` — kıyafet kartı: YALNIZ kıyafetin kesimi ve rengi; kartın çizim tarzı, yüzü, pozu alınmaz
3. `../referanslar/tarz_ornek_kadin.jpg` — YALNIZ çizim tarzı örneği

## Satırlar

{SATIR_BAS}

{satirlar("gizem.kirmizi")}

## Kontrol

yüz gizem_bas ile aynı (bal rengi kâküllü dalgalı saç, çil) · KIRMIZI, vücuda oturan elbise, kısa kollu · küçük altın halka küpe · eller boş · zemin açık bej

## İstem

```text
Birinci referans görseldeki kadının AYNISI: aynı yüz, bal rengi kâküllü dalgalı saç, çiller, pembe-mercan ruj.

İkinci referans kıyafet kartıdır: kıyafet kart nasılsa öyle. {KART_REF}

Gizem: yirmilerinin ortasında, büronun sekreteri; genç, sportif, sevimli, dilini tutamayan. Akşam büroda; üstüne çay dökülmüş, çantasındaki kırmızı elbiseyi giymiş.

Kıyafet: kart referansındaki kıyafet, aynen: parlak, sıcak kırmızı, ince örme, vücuda oturan, kısa kollu elbise. Kulaklarında küçük altın halka küpeler.

Poz: TAM İKİ KOL, İKİ EL. Bir eli belinde, öbür kolu gövdesinin yanında, eli gevşek; ağırlığı bir bacağında. Elinde nesne yok.

{BAKIS}

İfade: masum görünmeye çalışan, hafif muzip bir yüz; dudaklar kapalı, küçük bir gülümseme.

Çekicilik: genç, sevimli, kendinden emin bir çekicilik; elbise vücudunu sarıyor, abartısız.

{SAC}

{KADRAJ.format(z="açık bej")}

{FIG_SON.format(yazi=YAZI, son=SON_REF)}
```
""")

KONUK = [
 (25, "G6", "Feraye Hanım", "tarz_govde_kadin.jpg",
  "TAM BOY · belden yukarısı G6 gibi (düz uzun siyah saç, saç bandı, mor desenli saçaklı şal, boncuk kolyeler, yüzükler) · KOYU, bol, ayak bileğine inen UZUN elbise · siyah, düz babet · eller boş (fincan YOK)",
  "omuzlarında mor, ince yünlü, iri desenli, saçaklı şal; boynunda iri renkli boncuk kolyeler; her parmağında yüzük (temeldeki gibi); altında koyu, bol, ayak bileğine kadar inen UZUN elbise; ayaklarında siyah, düz, sade babet. Fincan, telefon, çanta YOK."),
 (26, "G7", "Sadık", "tarz_govde_erkek.jpg",
  "TAM BOY · belden yukarısı G7 gibi (tıknaz, at kuyruklu düz siyah saç, bordo tişört) · belden DİZE inen SİYAH garson önlüğü · SİYAH pantolon · siyah sade ayakkabı · eller boş (tepsi YOK)",
  "koyu bordo, düz, kısa kollu tişört (temeldeki gibi); belinde yalnız bele bağlı, dizine inen siyah garson önlüğü (göğüs önlüğü değil); düz siyah pantolon; ayaklarında siyah, sade, kaymaz tabanlı ayakkabı. Tepsi, fincan, telefon YOK. Gövde kısa boylu ve tıknaz."),
 (27, "G8", "Tarık Bey", "tarz_govde_erkek.jpg",
  "TAM BOY · belden yukarısı G8 gibi (traşlı kafa, iri siyah gözlük, krem keten gömlek, yakası kapalı, tespih-bileklik) · AÇIK BEJ keten pantolon · kahverengi deri loafer, çorapsız · eller boş (smoothie, telefon YOK)",
  "krem keten gömlek, düğmeleri yakaya kadar kapalı, kolları hafif kıvrık; bilekte ahşap tespih-bileklik; iri siyah çerçeveli gözlük (temeldeki gibi); açık bej, bol paçalı keten pantolon; ayaklarında kahverengi deri loafer, çorapsız, bileği görünüyor. Smoothie, telefon, kitap YOK."),
 (28, "G9", "Rana", "tarz_govde_kadin.jpg",
  "TAM BOY · belden yukarısı G9 gibi (kâkül, tek kalın örgü, koyu yeşil dantel bluz, gümüş hilal kolye, burun halkası) · UZUN KOYU YEŞİL etek, ayak bileğine kadar · siyah, bağcıklı kısa bot · eller boş (tarot destesi YOK)",
  "koyu yeşil, dantel, uzun kollu bluz; boynunda gümüş hilal kolye (temeldeki gibi); altında ayak bileğine kadar inen, uzun, koyu yeşil, dökümlü etek; ayaklarında siyah, bağcıklı, kısa deri bot. Tarot destesi, mum YOK."),
 (29, "G10", "Zerrin", "tarz_govde_kadin.jpg",
  "TAM BOY · belden yukarısı G10 gibi (kısa dik bakır kızılı saç, gözlük başının üstünde, iri renkli küpeler, lacivert-beyaz çizgili tişört, kot önlük, omzunda bez) · kot önlük DİZE kadar · KOYU pantolon · siyah spor ayakkabı · eller boş",
  "lacivert-beyaz enine çizgili tişört, kolları sıvalı; önünde dizine kadar inen kot önlük; omzunda beyaz bez; gözlüğü başının üstünde (temeldeki gibi); koyu gri, rahat pantolon; ayaklarında siyah, sade spor ayakkabı. Fincan, cezve YOK."),
 (30, "G11", "Şebnem Hanım", "tarz_govde_kadin.jpg",
  "TAM BOY · belden yukarısı G11 gibi (kısa dağınık dikilmiş sarı saç, beyaz çift sıra düğmeli aşçı ceketi, kırmızı yaka ve manşet, yazısız) · SİYAH pantolon · siyah, kapalı, kaymaz aşçı ayakkabısı · eller boş (kaşık YOK)",
  "programın beyaz, çift sıra düğmeli aşçı ceketi, yakası ve manşetleri kırmızı, üstünde hiçbir isim ya da yazı yok (temeldeki gibi); düz siyah pantolon; ayaklarında siyah, kapalı, kaymaz tabanlı aşçı ayakkabısı. Tahta kaşık, tencere YOK; önlük YOK."),
]

for G, temel, ad, govde, kontrol, kiyafet in KONUK:
    yaz(f"G{G}", f"""
# G{G} — {ad} (kıyafet kartı)

- tür: kıyafet kartı (oyuna GÖMÜLMEZ; ISTEM-17, SATIR-8) · anahtar: yok
- önce hazır olmalı: {temel} (onaylı temel). Her konuğa kart — ISTEM-17; belden aşağısı formda yok, Parti 2 onayında Oğuz Bey'e.

## Referanslar (bu sırayla ekle; istemdeki "birinci referans" = 1.)

1. `onayli/{temel}.png` — bu kişinin onaylı temeli: YÜZ, SAÇ, belden yukarı kıyafet ve ÇİZİM TARZI buradan; pozu alınmaz
2. `../referanslar/{govde}` — YALNIZ tam boy ölçek (başı silik); kıyafeti, pozu alınmaz
3. `../referanslar/{"tarz_ornek_kadin.jpg" if "kadin" in govde else "tarz_ornek_erkek.jpg"}` — YALNIZ çizim tarzı örneği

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
print("yazıldı G21–G30")
