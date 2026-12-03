# Vaka 2 — durum

> **Üretim Oğuz Bey'in bilgisayarında** (29 Kasım 2026'dan beri). İki bilgisayar aynı vakayı aynı anda üretmez.

**3 Aralık 2026 18:10 — PARTİ 1 ÜRETİMDE.** Onaylı: G1 Peri tayyör, G2 Cengo takım, G3 Müjgan (kalsın), G4 Defne, G5 Lâl (gri-mavi zemin),
G6 Gülsüm (kalsın), G7 Saadet (kalsın), G9 Bülent, G11 A15 atölye. Kalsınlar `vaka2_kapi.md ## kalsın`. Benzerlikte kalan konukların
görünüşü yine değişti (Müjgan, Defne, Lâl, Gülsüm, Sarkis; form + `adaylar.tsv` + Lâl/Tolga anlatısı). G8 Tolga (tarz) ve G10 Sarkis
(benzerlik) düzeltmeyle yeniden üretimde; G12–G19 mekânlar sırada. Kapı V2 hikâye GEÇTİ.

**3 Aralık 2026 akşam — VAKA 2'NİN BÜTÜN RESİMLERİ BAŞTAN (Oğuz Bey'in kararı), PARTİ 1 İSTEMLERİ HAZIR.** Metinde eksik kalmadı;
resimler V4/V5 gibi V6–V8 kurallarıyla sıfırdan üretilecek, eski V2 resimleri kalkar (SATIR-43'ün "eskisinden farklı görünmesin"i V2'de
uygulanmaz). Eski tablo `arsiv/sablon/vakalar/vaka2_gorsel_eski.md`, eski Bülent istemleri `eski/`. Yeni tablo `sablon/vakalar/vaka2_gorsel.md`.
Parti 1 (G1–G19, 27 istem): Peri `tayyor` ve Cengo `takim` kıyafet kartları, 8 konuk temeli (iki zemin), 9 mekân (A15–A22).
**Benzerlik DURDU → 4 konuk yenilendi** (Lâl, Tolga, Gülsüm, Sarkis; V7 konuklarına benziyorlardı) — form, anlatı (2 satır, `[söz onaylı]`),
`adaylar.tsv`; `arac_benzerlik.js 2` GEÇTİ. `istem_kontrol.sh` çıkış 0. Ayrıntı `LISTE.md`. Sırada: Oğuz Bey Parti 1'i onaylarsa döngü
(`KOL=2 ./dongu.sh 2`).

**29 Kasım 2026 akşam — KANIT KISA ADLARI (KOD-89).** V2'de `## kanit` yoktu (V3–V8'de var; Kim yaptı? ekranı tam metne düşüyordu). 15 kısa ad yazıldı; doğrulayıcı PASS, kapı V2 hikâye GEÇTİ, sızıntı V2 40 temiz, 8 test. Oğuz Bey resimsiz hâli oyunda deniyor; Bülent'in eski resmi yeni resim gelene dek oyunda.

**29 Kasım 2026 — RESİM ÖNCESİ DENETİM VE YENİLEME PARTİ 1 İSTEMLERİ.** V2 bugünkü kurallarla denetlendi (V3'teki gibi):
doğrulayıcı PASS, kapı V2 hikâye GEÇTİ, 8 test, sigara yok, Gizem V2'de yok, Peri ince ten rengi çoraplı (ISTEM-20).
Kalan metin işleri kapandı (Oğuz Bey): kısa replik taraması yol (a), 37 replik açıldı (ortalama 37 → 41; K21 uyarısı bilerek kalır);
"Defne'nin parası" sonucu önizlemeye uydu ("gelinliğin atölyeden çalınıp terzide bulunduğunu söyledin"); hatırlatma listesi
adım 3–5 işaretlendi (138 madde, sorun yok). **SATIR-23:** giriş 22 satır A6'daydı → "Kızımın gelinliği kayboldu…" satırında ortak büro A7.
**Resim benzerliği** (`arac_benzerlik_resim.py`, 8 konuk): Bülent~Tolga KALDI (2,37) → **Bülent'in görünüşü tamamen yenilenir**
(iri yapılı, uzunca yüz, traşlı, açık kumral kısa saç, siyah vale kasketi, hardal vale ceketi; form, diyalog anlatısı, `adaylar.tsv`;
`arac_benzerlik.js bulent` GEÇTİ). Gözle bakılıp **kalsın** (Oğuz Bey): Müjgan~Lâl 2,05, Gülsüm~Tuba 1,78, Sarkis~Vedat 1,71,
Defne~Tuba şüpheli 1,53. Lâl, Saadet GEÇTİ. İstemler G64 (açık bej) + G64z (gri-mavi deneme), `istem_kontrol.sh` çıkış 0.
