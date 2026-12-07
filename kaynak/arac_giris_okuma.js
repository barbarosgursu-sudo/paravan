// Girişin (açılış: haciz → manto → Cengo → kapı çalar) okuma belgesini üretir:
//   node arac_giris_okuma.js   →  sablon/vakalar/giris_okuma.md
// Kaynak kaynak/yeni/acilis.json. Satır numarası = acilis.json'daki satır (SUREC-35'in giriş karşılığı).
// Teknik etiketler ve yüz ifadeleri yazılmaz. Metin değişirse bu araç yeniden çalıştırılır; belge elle düzeltilmez.
"use strict";
const fs = require("fs");
const path = require("path");

const KOK = path.join(__dirname, "..");
const ACILIS = path.join(__dirname, "yeni", "acilis.json");
const CIKTI = path.join(KOK, "sablon", "vakalar", "giris_okuma.md");

const ham = fs.readFileSync(ACILIS, "utf8");
const veri = JSON.parse(ham);
const dosyaSatirlari = ham.split("\n");
const gor = JSON.parse(fs.readFileSync(path.join(__dirname, "yeni", "gorseller.json"), "utf8"));
const kisiler = JSON.parse(fs.readFileSync(path.join(__dirname, "yeni", "kisiler.json"), "utf8")).kisiler || [];

const ADLAR = { ses: "SES (görünmüyor)" };
for (const k of kisiler) ADLAR[k.id] = k.ad.toLocaleUpperCase("tr-TR");
const ad = (k) => ADLAR[k] || k.toLocaleUpperCase("tr-TR");
const mekanAdi = (a) => (gor.arka && gor.arka[a] && gor.arka[a].ad) || a;

// Satırın acilis.json'daki numarası: "m" değerini sırayla arar.
let imlec = 0;
function satirNo(m) {
  const aranan = '"m": ' + JSON.stringify(m);
  for (let i = imlec; i < dosyaSatirlari.length; i++) {
    if (dosyaSatirlari[i].includes(aranan)) { imlec = i + 1; return i + 1; }
  }
  throw new Error("acilis.json'da bulunamadı: " + m);
}

function satirYaz(r, girinti = "") {
  const o = [];
  if (r.arka) o.push("", `${girinti}> **Mekân değişir (${r.arka}):** ${mekanAdi(r.arka)}`, "");
  const no = "`" + satirNo(r.m) + "`";
  let metin = r.k === "not" ? `*${r.m}*` : `**${ad(r.k)}:** ${r.m}`;
  if (r.kare) metin += ` 🖼 ${r.kare}`;
  if (r.gir) metin += ` — *${ad(r.gir)} sahneye girer*`;
  o.push(`${girinti}${no} ${metin}  `);
  return o;
}

const o = [];
o.push("# Giriş (açılış): senaryo ve diyaloglar");
o.push("");
o.push("Satır numaraları `kaynak/yeni/acilis.json` dosyasınındır; düzeltme isterken bu numarayı yazmanız yeterli.");
o.push("Teknik etiketler ve yüz ifadeleri çıkarıldı. *Eğik yazı* = sahne anlatısı. **Mekân** = o sahnenin arka plan resmi.");
o.push("🖼 = o satırda ekranı kaplayan kare ya da detay resmi. Bu belge programla üretilir (`node kaynak/arac_giris_okuma.js`);");
o.push("metin değişirse yeniden üretilir, elle düzeltilmez.");
o.push("");
o.push("## Akış");
o.push("");
o.push(veri.sahneler.map((s, i) => `${s.baslik} (${i + 1})`).join(" → ") + " → Vaka 1'in girişi (Rıza Reis kapıda).");
o.push("Girişteki tek seçim (Cengo sahnesi) yalnız renktir: bağı değiştirmez, sonraki hiçbir şeyi etkilemez.");
o.push("");

veri.sahneler.forEach((s, i) => {
  o.push("");
  o.push(`## ${i + 1}. ${s.baslik}`);
  o.push("");
  o.push(`> **Mekân (${s.arka}):** ${mekanAdi(s.arka)}`);
  o.push("");
  for (const r of s.satirlar) {
    if (r.secim) {
      o.push("");
      o.push(`> **Seçim — ${r.secim}** (oyuncu üçünden birini seçer; hepsi aynı yere çıkar)`);
      r.secenekler.forEach((sec, j) => {
        o.push("");
        o.push(`**${String.fromCharCode(97 + j)})** ${sec.m}`);
        o.push("");
        for (const alt of sec.satirlar) o.push(...satirYaz(alt, ""));
      });
      o.push("");
      o.push("> **Seçimden sonra ortak devam:**");
      o.push("");
      continue;
    }
    o.push(...satirYaz(r));
  }
});

fs.writeFileSync(CIKTI, o.join("\n").replace(/\n{3,}/g, "\n\n") + "\n", { encoding: "utf8" });
console.log("yazıldı: " + path.relative(KOK, CIKTI));
