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
