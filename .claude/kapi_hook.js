// COMMIT BAĞLANTISI (14 Kasım 2026, sahibinin kararı: "kapılar kendiliğinden çalışsın; kimse hatırlamak zorunda kalmasın").
// Claude Code her Bash komutundan önce bunu çağırır (.claude/settings.json → PreToolUse). Komut bir `git commit` ise, kaydedilecek
// dosyalara bakar: Vaka 6 ve sonrasının metnine ya da oyunun ortak dosyalarına dokunuluyorsa hikâye kapısı, resimlerine
// dokunuluyorsa resim kapısı çalışır (kaynak/arac_kapi.js). Kapı geçmezse commit YAPILMAZ ve neden yazılır.
// Kapı aynı girdilerle önce geçtiyse saniyede döner (önbellek).
//
// ADIM 4 BAĞLANTILARI (21 Kasım 2026, sahibinin onayı: "programları bağlayalım") — kapı bunları da yapar:
//  (a) kaynak/ değişiyorsa: doğrulayıcı (yeni oyun) + test_*.js — KOD-3. Biri geçmezse commit yok.
//  (d) gömme: gorseller.json ya da yeni_gorsel/ değişiyorsa, değişen resmin VAKASI (Vaka 6+) resim kapısına girer — yalnız o vaka.
//      Resim → vaka: anahtar uretim/v<N>/LISTE.md ya da sablon/vakalar/vaka<N>_gorsel.md'de geçiyor mu.
//      Yalnız dosyası olan resim sayılır; yer tutucu eklemek gömme değildir (27 Kasım 2026).
//  (e) diyalog: sablon/vakalar/vaka<N>_diyalog.md'nin SÖZLERİ değiştiyse (arac_soz_farki.js) commit yok — SATIR-11.
//      Sahibi söz değişikliğini onayladıysa commit iletisine `[söz onaylı]` yazılır.
//  (b) onay: uretim/v<N>/onayli/G<n>.png (Vaka 6+) kaydedilirken tarz, yüz ve benzerlik araçları yeniden koşar; GEÇTİ
//      demeyen resim onaylı kaydedilmez — DENETIM-2, DENETIM-8, DENETIM-53. Sahibinin "kalsın"ı:
//      sablon/vakalar/vaka<N>_kapi.md → ## kalsın satırı `- G<n> | tarz|yüz|benzerlik | <sebep>`. El onayı da aranır
//      (arac_el.py --kapi; DENETIM-13). 23 Kasım 2026'dan beri onaylı resim vakanın TAMAMININ resim kapısını açmaz (yalnız (d)).
//  (f) kodlama: kaydedilen .py dosyasında kodlamasız open()/read_text()/write_text() varsa commit yok — KOD-93 (kaynak/arac_kodlama.js).
//
// İKİ KİP: Claude Code'da PreToolUse (stdin JSON). Git kancası olarak: `.githooks/commit-msg` → `node .claude/kapi_hook.js --git <ileti>`
// (Codex ve terminal commit'leri de geçer; bir kez `git config core.hooksPath .githooks`). Git kancası kuruluysa Claude Code kipi
// hiçbir şey yapmaz (iki kez koşmasın).
const fs = require('fs'), path = require('path');
const { spawnSync } = require('child_process');
const kok = process.env.CLAUDE_PROJECT_DIR || path.resolve(__dirname, '..');
// maxBuffer büyük: yeni/index.html birkaç MB (gömülü resimler); varsayılan 1 MB sayfayı yarım okutuyordu (KOD-1 yanlış alarmı).
const git = a => spawnSync('git', a, { cwd: kok, encoding: 'utf8', maxBuffer: 1 << 28 }).stdout || '';
const GIT_KIPI = process.argv[2] === '--git';
let komut = '', ileti = '';
if (GIT_KIPI) {
  try { ileti = fs.readFileSync(process.argv[3], 'utf8'); } catch (e) {}
} else {
  let girdi = ''; try { girdi = fs.readFileSync(0, 'utf8'); } catch (e) {}
  try { komut = (JSON.parse(girdi).tool_input || {}).command || ''; } catch (e) { process.exit(0); }
  if (!/\bgit\b[^|;&]*\bcommit\b/.test(komut)) process.exit(0);
  if (git(['config', '--get', 'core.hooksPath']).trim() === '.githooks' && fs.existsSync(path.join(kok, '.githooks', 'commit-msg'))) process.exit(0);
  ileti = komut;
}
// `git commit -a` / `git add … && git commit` da olur: kaydedilecekler = sahnelenmiş + (-a varsa) değişmiş izlenen dosyalar.
let dosyalar = git(['diff', '--cached', '--name-only']).split('\n').filter(Boolean);
if (!GIT_KIPI && (/\bcommit\b[^|;&]*\s-[a-zA-Z]*a/.test(komut) || /\bgit add\b/.test(komut))) dosyalar = dosyalar.concat(git(['diff', '--name-only']).split('\n').filter(Boolean), git(['ls-files', '--others', '--exclude-standard']).split('\n').filter(Boolean));
dosyalar = [...new Set(dosyalar)];

// Hangi vakalar kapıya girer: Vaka 6 ve sonrası (sahibinin kararı) + kapı kaydı (vaka<N>_kapi.md) yazılmış Vaka 1–5
// (23 Kasım 2026: eski vakalar elden geçip kapıdan geçince girer; V5 ilk). Vaka listesi diyalog dosyalarından.
const kapida = n => n >= 6 || fs.existsSync(path.join(kok, 'sablon', 'vakalar', `vaka${n}_kapi.md`));
const vakalar = fs.readdirSync(path.join(kok, 'sablon', 'vakalar')).map(f => (f.match(/^vaka(\d+)_diyalog\.md$/) || [])[1]).filter(Boolean).map(Number).filter(kapida);
// YALNIZ DEĞİŞEN VAKA (20 Kasım 2026, sahibinin kararı: "kapı yalnız değişen vakayı denetlesin"). Önceden ortak bir dosyaya
// (veri, resim listesi) dokunmak Vaka 6 ve sonrasının HEPSİNİ baştan denetletiyordu; resimleri henüz üretilmemiş Vaka 7–8 her
// seferinde kalıyor, tek satırlık bir değişiklik saatlerce bekliyordu. Şimdi:
//  - Ortak veri (game_data.json, kisiler.json): yalnız içinde gerçekten değişen vakalar hikâye kapısına girer.
//  - Ortak kod (arayüz, motor, araçlar): hepsini etkiler, hepsi hikâye kapısına girer (seyrek).
//  - Ortak resim dosyaları (gorseller.json, yeni_gorsel/, kesim araçları) BÜTÜN vakalara resim kapısı açmaz (sahibi: "bitmiş
//    vakalarda neden çalışıyor?"). 21 Kasım 2026'dan beri yalnız değişen resmin vakasına açar (yukarıda (d)).
//  - yeni/index.html derleme çıktısıdır, kendi başına kapı açmaz (kaynağı zaten bakılıyor).
//  - Vakanın KENDİ dosyaları eskisi gibi: onaylı resim / görsel tablosu → resim kapısı; diyalog/kapı/bayrak → hikâye kapısı.
const ORTAK_VERI = /^kaynak\/yeni\/(game_data|kisiler)\.json$/;
const ORTAK_KOD = /^kaynak\/(yeni_arayuz\.(js|css)|motor_yeni\.js|arac_diyalog\.js|arac_kapi\.js|arac_satir_resim\.js|arac_yeni_tur\.js)$/;
const sahnede = new Set(git(['diff', '--cached', '--name-only']).split('\n').filter(Boolean));
function yeniHal(f) {   // kaydedilecek hâl: sahnelenmişse sahnedeki, değilse çalışma kopyası
  if (sahnede.has(f)) return git(['show', ':' + f]);
  try { return fs.readFileSync(path.join(kok, f), 'utf8'); } catch (e) { return ''; }
}
const ayni = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function veriDegisen(f) {   // döner: Set(vaka no) ya da 'hepsi'
  let eski, yeni;
  try { eski = JSON.parse(git(['show', 'HEAD:' + f]) || '{}'); yeni = JSON.parse(yeniHal(f) || '{}'); } catch (e) { return 'hepsi'; }
  const s = new Set(), no = id => Number(String(id).replace(/\D/g, '')) || 0;
  if (f.endsWith('game_data.json')) {
    for (const k of new Set([...Object.keys(eski), ...Object.keys(yeni)])) if (!['vakalar', '_not', 'kanon'].includes(k) && !ayni(eski[k], yeni[k])) return 'hepsi';
    const e = new Map((eski.vakalar || []).map(v => [v.id, v])), y = new Map((yeni.vakalar || []).map(v => [v.id, v]));
    for (const id of new Set([...e.keys(), ...y.keys()])) if (!ayni(e.get(id), y.get(id))) s.add(no(id));
    const kv = kanonDegisen(eski.kanon || {}, yeni.kanon || {}, [...e.values(), ...y.values()]);
    if (kv === 'hepsi') return 'hepsi';
    kv.forEach(n => s.add(n));
    return s;
  }
  // kisiler.json: defter/ani_ozet vaka anahtarlı; kişi listesinde kişinin vakası benzerlik tablolarından (K = kalıcı → hepsi)
  for (const b of ['defter', 'ani_ozet']) {
    const e = eski[b] || {}, y = yeni[b] || {};
    for (const k of new Set([...Object.keys(e), ...Object.keys(y)])) if (k !== '_not' && !ayni(e[k], y[k])) s.add(no(k));
  }
  const vakasi = {};
  for (const t of ['havuz.tsv', 'adaylar.tsv']) {
    try { fs.readFileSync(path.join(kok, 'sablon', 'kurallar', 'benzerlik', t), 'utf8').split('\n').forEach(l => { const h = l.split('\t'); if (h.length > 2 && !l.startsWith('#')) vakasi[h[1]] = h[0]; }); } catch (e) {}
  }
  const e = new Map((eski.kisiler || []).map(k => [k.id, k])), y = new Map((yeni.kisiler || []).map(k => [k.id, k]));
  for (const id of new Set([...e.keys(), ...y.keys()])) {
    if (ayni(e.get(id), y.get(id))) continue;
    const v = Number(vakasi[id]);
    if (!v) return 'hepsi';
    s.add(v);
  }
  for (const k of Object.keys(eski)) if (!['defter', 'ani_ozet', 'kisiler', '_not'].includes(k) && !ayni(eski[k], yeni[k])) return 'hepsi';
  return s;
}
// Kanondaki poz değişikliği → o pozu kullanan vaka (23 Kasım 2026, Barbaros: "50 vaka olunca her pozda hepsi mi derlenecek?").
// Önceden kanona dokunmak (ör. V4'e yeni poz `sadik.tepsi`) kapıdaki BÜTÜN vakaları baştan denetletiyordu. Şimdi yalnız
// kanon.sahne.figurler değişince, değişen her poz (kişi, [set,] ifade) eski ya da yeni veride onu KULLANAN vakaya bağlanır:
// satırda {k, i} ya da {gir, gi}, `yuz` içinde "kisi.ifade" / "kisi.set.ifade". Peri/Cengo'nun bir setine dokunmak o seti
// kullanan vakalar (set/cset/setler). Kimsenin kullanmadığı poz hiçbir vakayı denetletmez (doğrulayıcı yine koşar).
// Kanonun başka bir yeri (isimler, arkalar, kareler, sesler…) ya da bir kişinin adı/yapısı değişirse eskisi gibi: hepsi.
function kanonDegisen(eK, yK, vakaVerisi) {
  const s = new Set(), no = id => Number(String(id).replace(/\D/g, '')) || 0;
  for (const k of new Set([...Object.keys(eK), ...Object.keys(yK)])) if (k !== 'sahne' && !ayni(eK[k], yK[k])) return 'hepsi';
  const eS = eK.sahne || {}, yS = yK.sahne || {};
  for (const k of new Set([...Object.keys(eS), ...Object.keys(yS)])) if (k !== 'figurler' && !ayni(eS[k], yS[k])) return 'hepsi';
  const eF = eS.figurler || {}, yF = yS.figurler || {};
  const pozlar = [], setler = [];   // pozlar: [kişi, ifade]; setler: [kişi, set]
  const fark = (a, b) => [...a.filter(x => !b.includes(x)), ...b.filter(x => !a.includes(x))];
  for (const p of new Set([...Object.keys(eF), ...Object.keys(yF)])) {
    const a = eF[p], b = yF[p];
    if (ayni(a, b)) continue;
    if (!a || !b) return 'hepsi';
    for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) {
      if (ayni(a[k], b[k])) continue;
      if (k === 'ifadeler' && Array.isArray(a[k]) && Array.isArray(b[k])) fark(a[k], b[k]).forEach(i => pozlar.push([p, i]));
      else if (k === 'setler' && a[k] && b[k]) {
        for (const st of new Set([...Object.keys(a[k]), ...Object.keys(b[k])])) if (!ayni(a[k][st], b[k][st])) setler.push([p, st]);
      } else return 'hepsi';
    }
  }
  for (const v of vakaVerisi) {
    if (!v) continue;
    let hit = false;
    (function gez(o) {
      if (hit || !o || typeof o !== 'object') return;
      if (Array.isArray(o)) { o.forEach(gez); return; }
      for (const [p, i] of pozlar) {
        if ((o.k === p && o.i === i) || (o.gir === p && o.gi === i)) { hit = true; return; }
        if (typeof o.yuz === 'string' && o.yuz.split('+').some(t => t === `${p}.${i}` || (t.startsWith(p + '.') && t.endsWith('.' + i)))) { hit = true; return; }
      }
      for (const [p, st] of setler) {
        if ((p === 'peri' && o.set === st) || (p === 'cengo' && o.cset === st)) { hit = true; return; }
        if (o.setler && o.setler[p] === st) { hit = true; return; }
      }
      Object.values(o).forEach(gez);
    })(v);
    if (hit) s.add(no(v.id));
  }
  return s;
}
const metinVaka = new Set();
let metinHepsi = dosyalar.some(f => ORTAK_KOD.test(f));
for (const f of new Set(dosyalar.filter(f => ORTAK_VERI.test(f)))) {
  const d = veriDegisen(f);
  if (d === 'hepsi') metinHepsi = true; else d.forEach(n => metinVaka.add(n));
}
// (d) Gömme: değişen resim anahtarları → vakaları.
const resimVaka = new Set();
{
  const GJ = 'kaynak/yeni/gorseller.json';
  const anahtar = new Set();
  let eskiG = {}, yeniG = {};
  try { eskiG = JSON.parse(git(['show', 'HEAD:' + GJ]) || '{}'); } catch (e) {}
  try { yeniG = JSON.parse(fs.readFileSync(path.join(kok, GJ), 'utf8')); } catch (e) {}
  if (dosyalar.includes(GJ)) {
    // 27 Kasım 2026 (Oğuz Bey): yalnız DOSYASI olan (gömülü ya da gömülen) resmin anahtarı sayılır. Resmi henüz olmayan
    // yer tutucunun (yer_tutucu_metin, arka adı) eklenmesi gömme değildir; V5 Parti 1'de A72/A73 ve gizem.hirka5 yer
    // tutucusu, resmi hiç olmayan vakanın resim kapısını açıp 50 "poz kaydı yok" bulgusuyla commit'i durduruyordu.
    const dosyali = new Set([...Object.keys(eskiG.dosyalar || {}), ...Object.keys(yeniG.dosyalar || {})]);
    for (const b of new Set([...Object.keys(eskiG), ...Object.keys(yeniG)])) {
      if (b.startsWith('_')) continue;
      const e = eskiG[b] || {}, y = yeniG[b] || {};
      if (Array.isArray(e) || Array.isArray(y) || typeof e !== 'object' || typeof y !== 'object') continue;
      for (const k of new Set([...Object.keys(e), ...Object.keys(y)])) if (!k.startsWith('_') && dosyali.has(k) && !ayni(e[k], y[k])) anahtar.add(k);
    }
  }
  const dosyaAnahtar = {};
  for (const [k, v] of Object.entries(Object.assign({}, eskiG.dosyalar, yeniG.dosyalar))) dosyaAnahtar[String(v).replace(/\\/g, '/')] = k;
  for (const f of dosyalar) {
    const m = f.match(/^kaynak\/yeni_gorsel\/(.+)$/);
    if (m && dosyaAnahtar[m[1]]) anahtar.add(dosyaAnahtar[m[1]]);
  }
  const kac = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  for (const n of vakalar) {
    let metin = '';
    for (const t of [`uretim/v${n}/LISTE.md`, `sablon/vakalar/vaka${n}_gorsel.md`]) { try { metin += fs.readFileSync(path.join(kok, t), 'utf8') + '\n'; } catch (e) {} }
    if (!metin) continue;
    for (const k of anahtar) if (new RegExp(`(?<![\\w.])${kac(k)}(?![\\w]|\\.\\w)`).test(metin)) { resimVaka.add(n); break; }
  }
}

const is = [];
for (const n of vakalar) {
  const kendi = dosyalar.filter(f => f.startsWith(`sablon/vakalar/vaka${n}_`) || f.startsWith(`uretim/v${n}/`));
  // 23 Kasım 2026 (Barbaros, V7 ilk üretim denemesi): onaylı resim, el onayı ve görsel tablosu artık BÜTÜN vakanın resim
  // kapısını açmaz — üretim sürerken her onayda vakanın tamamı (poz kaydı, satır–resim) kalıyor, hiçbir onay kaydedilemiyordu.
  // Onaylı resim yalnız kendi denetimlerinden geçer (aşağıda (b): üç araç + el onayı); vakanın tamamı gömmede ((d)) denetlenir.
  const resim = resimVaka.has(n);
  const metin = metinHepsi || metinVaka.has(n) || kendi.some(f => /_(diyalog|kapi|bayrak|tur)\.md$/.test(f));
  if (resim) is.push(['V' + n, 'resim']); else if (metin) is.push(['V' + n, 'hikaye']);
}
// (a) Testler: kaynak/ değişiyorsa (görüntü klasörü hariç).
const testGerek = dosyalar.some(f => f.startsWith('kaynak/') && !f.startsWith('kaynak/YENI_UI/'));
// (e) Söz farkı: HEAD'de olan her diyalog dosyası.
const sozDosya = dosyalar.filter(f => /^sablon\/vakalar\/vaka\d+_diyalog\.md$/.test(f) && fs.existsSync(path.join(kok, f)) &&
  spawnSync('git', ['cat-file', '-e', 'HEAD:' + f], { cwd: kok }).status === 0);
const sozOnayli = /\[söz onaylı\]/.test(ileti);
// (b) Onaylı resimler: Vaka 6+, dosya duruyor (silinen değil).
const onay = {};   // 'v7' → ['G4', …]
for (const f of dosyalar) {
  const m = f.match(/^uretim\/v(\d+)\/onayli\/(G\d+z?)\.png$/);
  if (m && kapida(Number(m[1])) && fs.existsSync(path.join(kok, f))) (onay['v' + m[1]] = onay['v' + m[1]] || []).push(m[2]);
}

if (process.env.KAPI_KURU) {
  console.log('kapı çalıştıracaktı: ' + (is.map(x => x.join(' ')).join(', ') || 'hiçbiri') +
    ' · testler: ' + (testGerek ? 'evet' : 'hayır') + ' · söz farkı: ' + (sozDosya.join(', ') || 'hiçbiri') + (sozOnayli ? ' [söz onaylı]' : '') +
    ' · onay denetimi: ' + (Object.entries(onay).map(([v, g]) => v + ' ' + g.join(' ')).join(', ') || 'hiçbiri'));
  process.exit(0);
}

const dur = [];
const KAYNAK = path.join(kok, 'kaynak');
const kos = (komut, argv, cwd) => spawnSync(komut, argv, { cwd: cwd || KAYNAK, encoding: 'utf8', maxBuffer: 1 << 26 });
const son = (r, n) => ((r.stdout || '') + (r.stderr || '') + (r.error ? String(r.error) : '')).trim().split('\n').slice(-(n || 2)).join(' — ');

if (testGerek) {
  {   // yalnız yeni oyun — eski oyun 22 Kasım 2026'da arşive gitti (KOD-36)
    const r = kos('node', ['dogrulayici.js', 'yeni']);
    if (r.status !== 0) dur.push('doğrulayıcı geçmedi: ' + son(r));
  }
  const kalan = [];
  for (const t of fs.readdirSync(KAYNAK).filter(f => /^test_.*\.js$/.test(f)).sort()) {
    const r = kos('node', [t]);
    if (r.status !== 0) kalan.push(t + ' (' + son(r, 1).slice(0, 160) + ')');
  }
  if (kalan.length) dur.push('test geçmedi — KOD-3: ' + kalan.join('; '));
}

if (sozDosya.length && !sozOnayli) {
  for (const f of sozDosya) {
    const r = kos('node', ['arac_soz_farki.js', path.join('..', f)]);
    if (r.status !== 0) dur.push(`${f}: SÖZLER değişti — SATIR-11 (onaylı sözler değişmez). ` + ((r.stdout || '').split('\n').slice(0, 7).join(' | ')) +
      ' … Sahibi onayladıysa commit iletisine [söz onaylı] yaz.');
  }
}

// ---- Adım 4 madde 3 (21 Kasım 2026, sahibi tek tek onayladı) ----
// CODEX-17: onaylı resim silinmez; onayli/'e png dışında dosya girmez. Sahibi bilerek siliyorsa iletiye [onaylı sil].
{
  const ONAYLI = /^uretim\/v\d+\/onayli\//;
  const silinen = dosyalar.filter(f => ONAYLI.test(f) && !fs.existsSync(path.join(kok, f)) &&
    spawnSync('git', ['cat-file', '-e', 'HEAD:' + f], { cwd: kok }).status === 0);
  const pngDisi = dosyalar.filter(f => ONAYLI.test(f) && fs.existsSync(path.join(kok, f)) && !/\/G\d+z?\.png$/.test(f));
  if (silinen.length && !/\[onaylı sil\]/.test(ileti)) dur.push(`onaylı resim silindi: ${silinen.join(', ')} — onaylı resim emektir (CODEX-17). Bilerek siliyorsan commit iletisine [onaylı sil] yaz.`);
  if (pngDisi.length) dur.push(`onayli/'e png olmayan ya da adı G<n>.png olmayan dosya: ${pngDisi.join(', ')} (CODEX-17)`);
}
// CODEX-25: üretilmiş bir resmin isteminde `## İstem` bölümü değişmez; yalnız sona `## Düzeltme` / `## ENGELLENDİ` eklenir
// (neyin denendiği kayıtta kalsın). Henüz üretilmemiş istem serbest. Sahibi onayladıysa iletiye [istem onaylı].
if (!/\[istem onaylı\]/.test(ileti)) {
  const istemBolumu = t => { const m = String(t).replace(/\r/g, '').split(/\n(?=## )/).find(b => b.startsWith('## İstem')); return (m || '').trim(); };
  for (const f of dosyalar) {
    const m = f.match(/^uretim\/(v\d+)\/prompts\/(G\d+z?)\.md$/);
    if (!m || !fs.existsSync(path.join(kok, f)) || spawnSync('git', ['cat-file', '-e', 'HEAD:' + f], { cwd: kok }).status !== 0) continue;
    const vd = path.join(kok, 'uretim', m[1]);
    const uretildi = ['uretilen', 'onayli'].some(k => fs.existsSync(path.join(vd, k, m[2] + '.png'))) ||
      (fs.existsSync(path.join(vd, 'red')) && fs.readdirSync(path.join(vd, 'red')).some(x => x.startsWith(m[2] + '_red')));
    if (!uretildi) continue;
    if (istemBolumu(git(['show', 'HEAD:' + f])) !== istemBolumu(yeniHal(f)))
      dur.push(`${f}: '## İstem' bölümü değişti, resim üretilmişti — istem değiştirilmez, sona '## Düzeltme <k>' eklenir (CODEX-25). Sahibi onayladıysa iletiye [istem onaylı].`);
  }
}
// KOD-1: oyun sayfası (yeni/index.html) elle yazılmaz, derlenir. Sayfa ya da kaynak/ kaydediliyorsa sayfa yeniden derlenir ve
// kaydedilecek sayfayla karşılaştırılır; fark varsa durur. Çalışma kopyası eski hâline döner (yan etki yok).
if (dosyalar.includes('yeni/index.html') || testGerek) {
  const SAYFA = path.join(kok, 'yeni', 'index.html');
  const once = fs.existsSync(SAYFA) ? fs.readFileSync(SAYFA) : null;
  const rb = spawnSync('node', ['build_html.js', 'yeni'], { cwd: path.join(kok, 'kaynak'), encoding: 'utf8' });
  const derlenen = fs.existsSync(SAYFA) ? fs.readFileSync(SAYFA, 'utf8') : '';
  if (once) fs.writeFileSync(SAYFA, once);
  const lf = s => String(s).replace(/\r\n/g, '\n');
  const kaydedilecek = dosyalar.includes('yeni/index.html') ? yeniHal('yeni/index.html') : git(['show', 'HEAD:yeni/index.html']);
  if (rb.status !== 0) dur.push('derleme (yeni) çalışmadı: ' + String(rb.stderr || rb.stdout).trim().split('\n').pop());
  else if (lf(derlenen) !== lf(kaydedilecek)) dur.push('yeni/index.html derlemeden çıkanla aynı değil — sayfa elle yazılmaz ya da derlenmeyi unuttun (KOD-1). ' +
    'Çözüm: cd kaynak && node build_html.js, sonra git add yeni/index.html.');
}

// KOD-1 eki (8 Aralık 2026): resimler sayfaya gömülü değil, yeni/gorsel/'de ayrı dosya (sayfa 100 MB'a dayanmıştı). Kaydedilecek
// sayfanın andığı her resim (gorsel/<dosya>?v=<özet>) bu commit'le birlikte depoda aynı içerikte durmalı; yoksa yayında resim
// kırık ya da eski çıkar. Sayfayla birlikte `git add yeni/gorsel` unutulursa burada durur.
if (dosyalar.includes('yeni/index.html')) {
  const sayfaMetin = yeniHal('yeni/index.html');
  const anilan = [...new Set([...sayfaMetin.matchAll(/"gorsel\/([^"?]+)\?v=([0-9a-f]{8})"/g)].map(m => m[1] + '|' + m[2]))];
  const izli = new Set(git(['ls-files', 'yeni/gorsel']).split('\n').filter(Boolean));
  const kirli = new Set(git(['status', '--porcelain', '--untracked-files=all', '--', 'yeni/gorsel']).split('\n').filter(Boolean).map(x => x.slice(3)));
  const eksik = [];
  for (const a of anilan) {
    const [f, oz] = a.split('|'), yolu = 'yeni/gorsel/' + f, tam = path.join(kok, yolu);
    const icerik = fs.existsSync(tam) ? fs.readFileSync(tam) : null;
    const tutuyor = icerik && require('crypto').createHash('sha1').update(icerik).digest('hex').slice(0, 8) === oz;
    const kaydediliyor = dosyalar.includes(yolu) || (izli.has(yolu) && !kirli.has(yolu));
    if (!tutuyor || !kaydediliyor) eksik.push(f);
  }
  if (eksik.length) dur.push(`yeni/index.html ${eksik.length} resmi anıyor ama resim bu commit'te yok ya da farklı (${eksik.slice(0, 5).join(', ')}${eksik.length > 5 ? ', …' : ''}). ` +
    'Çözüm: cd kaynak && node build_html.js, sonra git add yeni/index.html yeni/gorsel.');
}

// KOD-38: oyun verisi elle yazılmaz; diyalogdan `arac_diyalog.js` yazar. Veri ya da bir diyalog kaydediliyorsa kaydedilecek veri
// geçici klasöre kopyalanır, her vakanın kaydedilecek diyaloğu üstüne yeniden yazılır; sonuç kaydedilecek veriden farklıysa elle
// düzenleme var (bir sonraki yazımda kaybolur). Araçla yazılamayan diyalog (eski biçim, ör. etiketsiz **CENGO:**) atlanır ve
// bildirilir — vaka no ile değil, dosyanın biçimiyle (sahibinin kararı: denetim vakadan bağımsız).
{
  const VERI = ['kaynak/yeni/game_data.json', 'kaynak/yeni/kisiler.json'];
  if (dosyalar.some(f => VERI.includes(f) || /^sablon\/vakalar\/vaka\d+_diyalog\.md$/.test(f))) {
    const gec = fs.mkdtempSync(path.join(require('os').tmpdir(), 'kod38-'));
    for (const f of VERI) fs.writeFileSync(path.join(gec, path.basename(f)), yeniHal(f));
    const once = VERI.map(f => fs.readFileSync(path.join(gec, path.basename(f)), 'utf8'));
    const vdir = path.join(kok, 'sablon', 'vakalar'), atlanan = [];
    const diyaloglar = fs.readdirSync(vdir).map(x => x.match(/^vaka(\d+)_diyalog\.md$/)).filter(Boolean).sort((a, b) => a[1] - b[1]);
    for (const m of diyaloglar) {
      const md = path.join(gec, m[0]);
      fs.writeFileSync(md, yeniHal('sablon/vakalar/' + m[0]));
      const r = spawnSync('node', ['arac_diyalog.js', md, 'V' + m[1]], { cwd: KAYNAK, encoding: 'utf8', env: { ...process.env, VERI_DIZIN: gec } });
      if (r.status !== 0) atlanan.push('V' + m[1]);
    }
    const lf = s => String(s).replace(/\r\n/g, '\n');
    VERI.forEach((f, i) => {
      if (lf(fs.readFileSync(path.join(gec, path.basename(f)), 'utf8')) !== lf(once[i]))
        dur.push(`${f} diyalogdan yazılanla aynı değil — veri elle düzenlenmiş; bir sonraki yazımda kaybolur (KOD-38). ` +
          'Çözüm: değişikliği sablon/vakalar/vakaN_diyalog.md\'ye yaz, cd kaynak && node arac_diyalog.js ../sablon/vakalar/vakaN_diyalog.md VN. ' +
          '(Yapı alanları — ipucu koşulu, olgu, Kim yaptı? — veride elle değil arac_json_yaz.js ile yazılır; onlara bu denetim bakmaz.)');
    });
    if (atlanan.length) process.stderr.write(`KAPI (bilgi): KOD-38 — araçla yazılamayan (eski biçim) diyaloglar atlandı: ${atlanan.join(', ')}\n`);
    fs.rmSync(gec, { recursive: true, force: true });
  }
}

// KOD-93 (23 Kasım 2026, Barbaros): Python'da metin dosyası kodlama belirtilmeden açılmaz — Windows'ta cp1252 Türkçe harfi
// yazamıyor, dosya yarım kalıyordu (arac_el.py → sayim.json). Yalnız kaydedilen .py dosyalarına bakılır (arsiv/ hariç).
{
  const { bul } = require(path.join(kok, 'kaynak', 'arac_kodlama.js'));
  for (const f of dosyalar.filter(f => /\.py$/.test(f) && !f.startsWith('arsiv/') && fs.existsSync(path.join(kok, f)))) {
    const b = bul(yeniHal(f));
    if (b.length) dur.push(`${f}: kodlamasız dosya açma (${b.slice(0, 4).map(x => 'satır ' + x.satir).join(', ')}${b.length > 4 ? ' …' : ''}) — ` +
      `encoding='utf-8' ekle, ikili dosyada 'rb'/'wb' (KOD-93). Liste: node kaynak/arac_kodlama.js ${f}`);
  }
}

const ARAC = { tarz: 'arac_tarz.py', 'yüz': 'arac_yuz.py', benzerlik: 'arac_benzerlik_resim.py' };
for (const [v, gler] of Object.entries(onay)) {
  const n = v.slice(1);
  let kayit = ''; try { kayit = fs.readFileSync(path.join(kok, 'sablon', 'vakalar', `vaka${n}_kapi.md`), 'utf8'); } catch (e) {}
  const kalsin = new Set();
  for (const l of ((kayit.split(/\n(?=## )/).find(b => b.startsWith('## kalsın')) || '').split('\n'))) {
    const m = l.match(/^-\s*(G\d+z?)\s*\|\s*(tarz|yüz|yuz|benzerlik)\s*\|/);
    if (m) kalsin.add(m[1] + ' ' + (m[2] === 'yuz' ? 'yüz' : m[2]));
  }
  const ikili = gler.filter(g => fs.existsSync(path.join(kok, 'uretim', v, 'uretilen', g + '.png')));
  if (ikili.length) dur.push(`${v}: ${ikili.join(' ')} hem onayli/'de hem uretilen/'de — araçlar uretilen/'dekine bakar; birini kaldır.`);
  for (const [ad, betik] of Object.entries(ARAC)) {
    const bak = gler.filter(g => !kalsin.has(g + ' ' + ad) && !ikili.includes(g));
    if (!bak.length) continue;
    const r = kos(require(path.join(kok, 'kaynak', 'arac_python.js')).python(), [betik, '--uretim', v, ...bak]);   // python → py → python3 (KOD-33)
    if (r.status === 0) continue;
    const satir = ((r.stdout || '') + (r.stderr || '')).split('\n').filter(l => /^\s*(YÜZ\s+|BENZERLİK\s+)?(KALDI|ŞÜPHELİ|DUR)/.test(l)).slice(0, 6).join(' | ');
    const ne = { 1: 'ŞÜPHELİ', 2: 'KALDI', 3: 'DUR (sınır kurulamadı — sahibine)' }[r.status] || 'araç çalışmadı';
    dur.push(`${v} onay — ${ad} ${ne}: ${satir || son(r)} — onaylı kaydedilmez (DENETIM-2/8/53). Sahibi "kalsın" dediyse vaka${n}_kapi.md → ## kalsın: \`- G<n> | ${ad} | <sebep>\`.`);
  }
  // El onayı (DENETIM-13; 23 Kasım 2026): kişi görünen onaylı resmin el sayfasına bakılmış ve sahibince onaylanmış olmalı
  // (imza tutmalı). Kişi sayısı bilinmeyen resim (ör. kıyafet kartı, görsel tablosu yokken) araçta atlanır.
  const elBak = gler.filter(g => !/z$/.test(g));
  if (elBak.length) {
    const r = spawnSync(require(path.join(kok, 'kaynak', 'arac_python.js')).python(), ['arac_el.py', '--kapi', 'V' + n, ...elBak],
      { cwd: KAYNAK, encoding: 'utf8', maxBuffer: 1 << 26, env: Object.assign({}, process.env, { PYTHONIOENCODING: 'utf-8' }) });
    if (r.status !== 0) dur.push(`${v} onay — el onayı yok ya da resim değişti: ${((r.stdout || '') + (r.stderr || '')).split('\n').filter(l => /^K5/.test(l)).slice(0, 6).join(' | ') || son(r)} — python arac_el.py --sayfa V${n} <G…>, sahibi bakar, sonra --onay (DENETIM-13).`);
  }
}

for (const [v, tur] of is) {
  const r = kos('node', ['arac_kapi.js', v, tur]);
  if (r.status !== 0) dur.push(`${v} ${tur}: ` + son(r) + ` (rapor kaynak/YENI_UI/kapi_${v}_${tur}.md; sahibinin "kalsın"ı sablon/vakalar/vaka<N>_kapi.md → ## kalsın)`);
}
if (!dur.length) process.exit(0);
process.stderr.write('KAPI — commit durduruldu:\n- ' + dur.join('\n- ') + '\n');
process.exit(GIT_KIPI ? 1 : 2);
