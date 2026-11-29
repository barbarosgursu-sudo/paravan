# Vaka 2 — yenileme listesi

Numara, tür ve anahtar `sablon/vakalar/vaka2_gorsel.md` ile AYNI (gömme aracı oradan okur). Eski V2 resimleri oyunda
(`kaynak/yeni_gorsel/`); yalnız yenilenen ya da yeni olanlar burada üretilir (SATIR-43: yeni resim eskisinden farklı görünmez,
yenilenen konuk hariç). Boylar GOMME-13'te (Bülent 1,02); çerçeve 4:5.

## Parti 1 (29 Kasım 2026)

| # | tür | ne | anahtar | önce hazır olmalı |
|---|---|---|---|---|
| G64 | figür | Bülent (vale), normal — yeni görünüş (G32'nin yerine), açık bej | `bulent.normal` | — |
| G64z | figür | aynısı, zemin denemesi gri-mavi | `bulent.normal` | — |

## Sırada (Parti 1 onaylanınca)

- Bülent'in kıyafet kartı (ISTEM-18; G64'ten) ve zemin kararı (`arac_zemin.py --uretim v2 G64 --kiyafet bulent --yaz`).
- `defne.bardak` yeni poz (DEVIR: temel `defne.normal`, yüz `defne.gergin` gibi; tarif `gorseller.json → yer_tutucu_metin`).
- Eski figürlerin yapay zekâyla yeniden kesimi (GOMME-1), poz tablosu (`vaka2_kapi.md → ## poz`), el onayı, `arac_kapi.js V2 resim`.
