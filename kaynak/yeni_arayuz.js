/* ===== YENİ OYUN: konuşma ekranı (yeni_arayuz.js) =====
   Yalnız `node build_html.js yeni` çıktısına girer, eski oyunun betiğinin SONUNA.
   Eski arayüzün beş fonksiyonunu sarar (prolog, vakaAc, kaynakAcFaz, kararFazi,
   kararVerFaz) — onclick'ler global adı çağırdığı için sarmalanmış hâl çalışır.
   Eski oyunun sayfası bu dosyadan hiç etkilenmez.

   Veri biçimi: kaynak/yeni/OKUBENI.md. Sahne satırı { k, i, m } + isteğe bağlı
   arka / kare / set / gir / cik / kasa; seçim { secim, secenekler }.

   Figür düzeni: sol "bizim taraf" (Peri ya da Cengo), sağ karşı taraf (konuk ya da
   Cengo). Konuk yokken Peri solda, Cengo sağda. Konuk sahnedeyken konuk sağda kalır;
   Cengo konuşursa Peri'nin yerine SOLA geçer (aynalı, konuğa bakar) — konuşan ile
   karşısındaki hep ekranda (sahibinin kararı, 9 Ekim 2026). Cengo konuk varken
   Peri'ye konuşuyorsa satıra `kime: peri` yazılır: Cengo eskisi gibi sağa geçer.
   Konuk satırında `kime: peri|cengo` solda kimin duracağını seçer (yoksa sol değişmez).
   Konuk satırında `kime: <başka konuk>` (SATIR-5, 8 Kasım 2026): konuşan konuk SOLA geçer (aynalı),
   hitap edilen sağda; Peri o satırda ekranda değil. Aynı iki kişi karşılıklı konuşmayı sürdürürse
   yerleri sabit kalır, yalnız konuşan aydınlanır (16 Kasım 2026; `ekran` etiketinin sırası o an ezilmez). Peri/Cengo konuşunca ya da soldaki konuk
   `kime`siz konuşunca sol yine Peri'ye döner. */

/* Yeni oyunun motoru (motor_yeni.js, derlemede bu dosyadan hemen önce gömülür).
   `oyun` eski betikte zaten kuruldu; prototipini değiştirmek yeterli (kurucu aynı).
   Sonraki her `new Oyun(GAME)` (yükleme denemesi, baştan başla) OyunYeni kurar. */
Oyun = OyunYeni;
Object.setPrototypeOf(oyun, OyunYeni.prototype);

const YG = YENI_GORSEL;
const SAHNE_KANON = GAME.kanon.sahne;
const VN_AZ_HAREKET = matchMedia("(prefers-reduced-motion: reduce)").matches;

function vnGorsel(anahtar){
  if(GORSELLER[anahtar]) return GORSELLER[anahtar];
  const t = (YG.takma||{})[anahtar];
  return t ? GORSELLER[t] || null : null;
}
/* Yer tutucu: görseli henüz üretilmemiş ifade (manifesto 'yer_tutucu'). Görselsiz testte
   figürün yerinde adı ve ifadesi yazılı gri bir kutu durur; sessizce başka bir sprite'a
   düşmez, yoksa test eden kişi eksik görseli fark etmez. */
function vnYerTutucu(anahtar, kim){
  const p = anahtar.split("."), i = p[p.length - 1];
  const ad = { ofkeli: "öfkeli", aci: "acı", utanmis: "utanmış", sasirmis: "şaşırmış", merakli: "meraklı", gulen: "gülen", yumusak: "yumuşak" }[i] || i;
  return `<div class="vn-yer-tutucu"><b>${vnHtml(vnAd(kim))}</b><span>${vnHtml(ad)}</span><em>görsel yok</em></div>`;
}
function vnAd(k){
  if(k === "peri") return "Peri";
  if(k === "cengo") return "Cengo";
  const f = SAHNE_KANON.figurler[k];
  return (f && f.ad) || (SAHNE_KANON.sesler||{})[k] || k;
}
function vnVarsayilanIfade(k){
  const f = SAHNE_KANON.figurler[k];
  return (f && f.ifadeler && f.ifadeler[0]) || "normal";
}
/* Cengo'nun sprite anahtarı kıyafet setine göre: "cengo.takim.gulen"; set yoksa "cengo.gulen" (Vaka 1). */
function vnFigurAnahtar(kim, ifade){
  return kim === "cengo" && vn && vn.cset ? "cengo." + vn.cset + "." + ifade : kim + "." + ifade;
}
/* Görseli henüz üretilmemiş arka plan ya da kare (görselsiz test): gri bir alan, üstünde kodu ve
   ne göstereceği yazılı (manifesto 'yer_tutucu_metin'). Sessizce boş kalmaz; test eden fark eder. */
function vnYerTutucuAlan(kod){
  const metin = (YG.yer_tutucu_metin||{})[kod] || "";
  return `<div class="vn-yer-tutucu alan"><b>${vnHtml(kod)}</b><span>${vnHtml(metin)}</span><em>görsel yok</em></div>`;
}
function vnHtml(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }

let vn = null;   // çalan sahnenin durumu

/* Önceden indirme (8 Aralık 2026): resimler artık sayfaya gömülü değil, ayrı dosya (yeni/gorsel/). Sahne başlarken
   o sahnede gerekebilecek her resim arka planda istenir: arka planlar, kareler, sahnedeki kişilerin bütün ifadeleri
   (Peri yalnız sahnede geçen setlerde, Cengo kıyafetinde). Fazlası zararsız: tarayıcı önbelleğe alır, ekran beklemez. */
const vnIndirilen = new Set();
function vnOnYukle(sahne, set, cset){
  const satirlar = [], gez = l => (l || []).forEach(s => { satirlar.push(s); (s.secenekler || []).forEach(o => gez(o.satirlar)); });
  gez(sahne.satirlar);
  const kodlar = new Set([sahne.arka]), kisiler = new Set(sahne.figurler || ["peri"]);
  const setler = new Set([set]), csetler = new Set([cset || ""]);
  for(const s of satirlar){
    [s.arka, s.kare].forEach(k => k && kodlar.add(k));
    [s.k, s.gir, s.kime].flat().forEach(k => typeof k === "string" && kisiler.add(k));
    if(s.set) setler.add(s.set); if(s.cset) csetler.add(s.cset);
  }
  const istenen = [...kodlar].filter(Boolean).map(vnGorsel);
  for(const a of Object.keys(GORSELLER)){
    const p = a.split("."), kim = p[0];
    if(!kisiler.has(kim)) continue;
    if(kim === "peri" ? setler.has(p[1]) : kim === "cengo" ? csetler.has(p.length > 2 ? p[1] : "") : true) istenen.push(GORSELLER[a]);
  }
  for(const src of istenen){
    if(!src || vnIndirilen.has(src)) continue;
    vnIndirilen.add(src); const im = new Image(); im.decoding = "async"; im.src = src;
  }
}

/* GEÇİCİ (7 Ekim 2026, sahibinin isteği): sahneleri gözden geçirmek için "Geri" düğmesi.
   Sahne içinde bir önceki satıra döner. Kaldırmak için false yap. */
const VN_GERI = true;

/* Bir sahneyi oynatır, bitince sonra()'yı çağırır. baslik: üst şeritteki ad. */
/* bag: "yuksek" | "dusuk" taşıyan satır yalnız o hâlde oynar (kural 12a, eşik motor_yeni.js).
   Bağ sahne BAŞLARKEN okunur; kapanış karardan sonra oynadığı için kararın etkisi dahildir. */
function vnBagSuz(satirlar){
  const yuksek = oyun.bagYuksek ? oyun.bagYuksek() : false;
  return satirlar.filter(s => !s.bag || (s.bag === "yuksek") === yuksek)
    .map(s => s.secenekler ? { ...s, secenekler: s.secenekler.map(o => ({ ...o, satirlar: vnBagSuz(o.satirlar || []) })) } : s);
}

function sahneOynat(sahne, sonra, baslik, onceki, devam){
  if(!sahne || !Array.isArray(sahne.satirlar) || !sahne.satirlar.length){ sonra(); return; }
  if(vn) clearInterval(vn.yaziyor);
  const figurler = sahne.figurler || ["peri"];
  vn = {
    kuyruk: vnBagSuz(sahne.satirlar), sonra,
    set: sahne.set || vnSonSet || "manto",
    cset: sahne.cset || null,   // Cengo'nun kıyafeti (Vaka 2'den itibaren); yoksa düz "cengo.<ifade>"
    ifade: {}, mevcut: new Set(figurler), sol: "peri",
    sag: figurler.find(f => f !== "peri" && f !== "cengo") || (figurler.includes("cengo") ? "cengo" : null),
    arka: null, grup: null, satir: null, yaziyor: null, tamMetin: "", secimde: false,
    kasaGorunur: vnKasaGorunur, cikacak: false, gecmis: [], onceki: VN_GERI ? onceki || null : null,
    adim: 0, secimler: [], hizli: false, basSet: vnSonSet, basKasa: vnKasaGorunur,
  };
  app.innerHTML = `<div class="vn" role="application" aria-label="Konuşma">
    <div class="vn-serit"><span class="vn-baslik">${vnHtml(baslik||"")}</span>
      <span class="vn-sag"><span class="vn-kasa" id="vnKasa" hidden></span>
      ${oyun.durum && oyun.durum.aktif ? '<button class="vn-gec vn-kisi" id="vnKisi" type="button" aria-label="Kişiler">☗</button>' : ""}
      ${VN_GERI ? '<button class="vn-gec vn-geri" id="vnGeri" type="button" hidden>◂ Geri</button>' : ""}
      <button class="vn-gec" id="vnGec" type="button">Sahneyi geç ▸▸</button></span></div>
    <div class="vn-sahne" id="vnSahne">
      <div class="vn-arka" id="vnArka"></div>
      <div class="vn-figurler" id="vnFig">
        <div class="vn-figur sol pasif" id="vnSol"></div>
        <div class="vn-figur sag pasif" id="vnSag"></div>
      </div>
      <div class="vn-mekan" id="vnMekan"></div>
      <div class="vn-karartma" id="vnKarartma"></div>
    </div>
    <div class="vn-kutu-alani"><div class="vn-kutu" id="vnKutu" tabindex="0" role="button" aria-label="Devam et">
      <span class="vn-plaka sol" id="vnPlakaSol" hidden>Peri</span>
      <span class="vn-plaka sag" id="vnPlakaSag" hidden></span>
      <div id="vnIcerik"></div>
    </div></div>
  </div>`;
  const $ = id => document.getElementById(id);
  $("vnKutu").addEventListener("click", vnIlerle);
  $("vnSahne").addEventListener("click", vnIlerle);
  $("vnKutu").addEventListener("keydown", e => { if(e.key === "Enter" || e.key === " "){ e.preventDefault(); vnIlerle(); } });
  $("vnGec").addEventListener("click", e => { e.stopPropagation(); vnGec(); });
  if(VN_GERI) $("vnGeri").addEventListener("click", e => { e.stopPropagation(); vnGeri(); });
  if($("vnKisi")) $("vnKisi").addEventListener("click", e => { e.stopPropagation(); vnKisilerAc(); });
  if(sahne.arka) vnArkaKoy(sahne.arka, true);
  try{ vnOnYukle(sahne, vn.set, vn.cset); }catch(e){}
  vnKasaTazele();
  if(devam && devam.adim > 0) vnSar(devam); else vnIlerle();
}

/* Kıyafet seti ve kasa göstergesi sahneler arasında taşınır (açılışta manto
   giyilince sonraki sahne de mantolu başlar; kasa bir kez görününce kalır). */
let vnSonSet = null, vnKasaGorunur = false;

/* Kasa yok (sahibinin kararı, 16 Kasım 2026; kural 24): gösterge hiç görünmez. Satırlardaki eski
   {kasa} etiketi zararsız kalır. */
function vnKasaTazele(){
  const el = document.getElementById("vnKasa"); if(el) el.hidden = true;
}

function vnArkaKoy(kod, anlik){
  const bilgi = (YG.arka||{})[kod] || {};
  const src = vnGorsel(kod);
  const arka = document.getElementById("vnArka");
  const katman = document.createElement("div");
  katman.className = "katman";
  katman.innerHTML = src ? `<img class="kaplama" alt="" src="${src}">`
    : (YG.yer_tutucu||[]).includes(kod) ? vnYerTutucuAlan(kod) : "";
  const uygula = () => {
    document.getElementById("vnFig").classList.toggle("aksam", !!bilgi.aksam);
    document.getElementById("vnMekan").textContent = bilgi.ad || "";
  };
  const ayniGrup = bilgi.grup && bilgi.grup === vn.grup;
  vn.arka = kod; vn.grup = bilgi.grup || kod;
  if(anlik || VN_AZ_HAREKET){ arka.replaceChildren(katman); uygula(); return; }
  if(ayniGrup){
    katman.style.opacity = "0"; arka.append(katman); void katman.offsetWidth; katman.style.opacity = "1"; uygula();
    setTimeout(() => { while(arka.firstChild && arka.firstChild !== katman && arka.contains(katman)) arka.firstChild.remove(); }, 650);
    return;
  }
  const kr = document.getElementById("vnKarartma"), sahip = vn;
  kr.classList.add("acik");
  // Bu arada sahne değiştiyse (Sahneyi geç) eski geçiş yeni sahnenin mekân adına dokunmasın.
  setTimeout(() => { if(vn !== sahip) return; arka.replaceChildren(katman); uygula(); kr.classList.remove("acik"); }, 300);
}

function vnKareGoster(kod){
  const eski = document.querySelector(".vn-kare");
  // Aynı kare üst üste satırlarda sürüyorsa resim yerinde kalır, yalnız yazı değişir (16 Kasım 2026, sahibinin kararı:
  // silinip yeniden belirirken arkadaki sahne bir an görünüyordu — V6 D18, Eylül'ün zarfları).
  if(eski && kod && eski.dataset.kod === kod) return;
  if(eski) eski.remove();
  // Kare ekrandayken yer etiketi gizlenir: etiket arka planın yeridir, karenin değil (16 Kasım 2026, sahibinin kararı —
  // V6 sofra karesinin üstünde "Büro · akşam" yazıyordu).
  const mekan = document.getElementById("vnMekan"); if(mekan) mekan.style.visibility = "";
  if(!kod) return;
  const src = vnGorsel(kod);
  const yt = !src && (YG.yer_tutucu||[]).includes(kod);
  if(!src && !yt) return;
  const d = document.createElement("div");
  d.className = "vn-kare";
  d.dataset.kod = kod;
  d.innerHTML = yt ? vnYerTutucuAlan(kod) : (YG.tam||[]).includes(kod)
    ? `<img class="dolgu" alt="" src="${src}"><img class="tam" alt="" src="${src}">`
    : `<img class="kaplama" alt="" src="${src}">`;
  document.getElementById("vnSahne").insertBefore(d, document.getElementById("vnMekan"));
  if(mekan) mekan.style.visibility = "hidden";
}

function vnFigurCiz(satir){
  const sol = document.getElementById("vnSol"), sag = document.getElementById("vnSag");
  // Solda Cengo: konuk sahnedeyken konuğa konuşuyor (aynalı, sağa bakar).
  const solCengo = vn.sol === "cengo" && vn.mevcut.has("cengo");
  sol.classList.toggle("cengo", solCengo);
  if(solCengo){
    const anahtar = vnFigurAnahtar("cengo", vn.ifade.cengo || "normal");
    const yt = !vnGorsel(anahtar) && (YG.yer_tutucu||[]).includes(anahtar);
    const src = vnGorsel(anahtar) || vnGorsel(vnFigurAnahtar("cengo", "normal")) || vnGorsel("cengo.normal");
    sol.hidden = false;
    if(sol.dataset.src !== "sol:" + anahtar){ sol.innerHTML = yt ? vnYerTutucu(anahtar, "cengo") : `<img alt="Cengo" src="${src}">`; sol.dataset.src = "sol:" + anahtar; }
  }
  // Solda konuk: başka bir konuğa konuşuyor (SATIR-5; aynalı, sağdakine bakar). Sağdakiyle aynı çerçeve ve boy.
  const solKonuk = !solCengo && vn.sol !== "peri" && vn.sol !== vn.sag && vn.mevcut.has(vn.sol)
    && !!SAHNE_KANON.figurler[vn.sol] ? vn.sol : null;
  sol.classList.toggle("konuk", !!solKonuk);
  if(solKonuk) sol.classList.remove("ustte");
  if(solKonuk){
    const anahtar = vnFigurAnahtar(solKonuk, vn.ifade[solKonuk] || vnVarsayilanIfade(solKonuk));
    sol.hidden = false;
    if(sol.dataset.src !== "sol:" + anahtar){
      const src = vnGorsel(anahtar);
      const olcek = (YG.boy||{})[solKonuk] || 1;
      const stil = olcek < 1 ? ` style="position:absolute;right:0;bottom:0;height:${olcek*100}%"` : "";
      // `sola` kaydırması burada uygulanmaz: satır içi transform aynalamayı (scaleX(-1)) ezer.
      sol.innerHTML = src ? `<img alt="${vnHtml(vnAd(solKonuk))}"${stil} src="${src}">` : vnYerTutucu(anahtar, solKonuk);
      sol.dataset.src = "sol:" + anahtar;
    }
  }
  // Peri
  const periVar = !solCengo && !solKonuk && vn.mevcut.has("peri") && !vn.yalniz;
  if(!solCengo && !solKonuk) sol.hidden = !periVar;
  if(periVar){
    const anahtar = "peri." + vn.set + "." + (vn.ifade.peri || "normal");
    const yt = !vnGorsel(anahtar) && (YG.yer_tutucu||[]).includes(anahtar);
    const src = vnGorsel(anahtar) || vnGorsel("peri." + vn.set + "." + SAHNE_KANON.figurler.peri.setler[vn.set][0]);
    const genis = (YG.genis||[]).includes(anahtar) ? ' class="genis"' : "";
    // Geniş poz (uzanan kol, havada tutulan nesne) karşıdakinin üstünde kalır; yoksa el onun arkasına girer.
    sol.classList.toggle("ustte", !!genis && ["peri.balikli.istavrit", "peri.manto.tel"].includes(anahtar));
    if(sol.dataset.src !== anahtar){ sol.innerHTML = yt ? vnYerTutucu(anahtar, "peri") : src ? `<img${genis} alt="Peri" src="${src}">` : ""; sol.dataset.src = anahtar; }
  }
  // Sağdaki: Cengo ya da konuk
  const kim = vn.sag && vn.mevcut.has(vn.sag) ? vn.sag : null;
  sag.hidden = !kim;
  if(kim){
    const anahtar = vnFigurAnahtar(kim, vn.ifade[kim] || vnVarsayilanIfade(kim));
    if(sag.dataset.src !== anahtar){
      const src = vnGorsel(anahtar);
      const olcek = (YG.boy||{})[kim] || 1;
      // Küçük figür tabana oturur: kesik alt kenarı sahnenin altında kalmalı, havada değil.
      const stil = olcek < 1 ? ` style="position:absolute;left:0;bottom:0;height:${olcek*100}%"` : "";
      sag.innerHTML = src ? `<img alt="${vnHtml(vnAd(kim))}"${stil} src="${src}">` : vnYerTutucu(anahtar, kim);
      sag.dataset.src = anahtar;
      // sola: eli ekranın sağ kenarından taşan poz (Tolga'nın "Ben mi canım?" eli) biraz sola kayar;
      // eksi değer sağa kaydırır (Recep: Peri'nin dirseği koluna biniyordu). Tek kişiyken .css'te sıfırlanır.
      const sola = (YG.sola||{})[anahtar];
      sag.style.transform = sola ? `translateX(${-sola}%)` : "";
    }
  }
  const k = satir.k;
  const solKim = solCengo ? "cengo" : solKonuk || "peri";
  sol.classList.toggle("aktif", k === solKim); sol.classList.toggle("pasif", k !== solKim);
  sag.classList.toggle("aktif", !!kim && k === kim); sag.classList.toggle("pasif", !(kim && k === kim));
  // Sahnede tek kişi: ortada durur (sahibinin kararı, 14 Kasım 2026). Geçiş kaymasız, anında.
  sol.parentElement.classList.toggle("tek", sol.hidden !== sag.hidden);
}

function vnSatirGoster(satir){
  const $ = id => document.getElementById(id);
  // Önceki satırın yerleşimi (aşağıdaki kurallar vn.sol/vn.sag'ı değiştirmeden önce) — ekran çifti sabitliği için.
  const onceSol = vn.sol, onceSag = vn.sag, onceYalniz = vn.yalniz;
  const onceMevcut = new Set(vn.mevcut), onceVar = x => onceMevcut.has(x);
  if(satir.set){ vn.set = satir.set; vnSonSet = satir.set; }
  if(satir.cset) vn.cset = satir.cset;   // Cengo'nun kıyafeti satır ortasında değişir (Vaka 3: un bulutu)
  if(satir.arka) vnArkaKoy(satir.arka, vn.hizli);
  if(satir.gir){ vn.mevcut.add(satir.gir); if(satir.gir !== "peri") vn.sag = satir.gir; }
  // gizle: o figür bu satırdan itibaren ekranda değil (ör. Cengo kestirmeye koştu); konuşunca geri gelir.
  if(satir.gizle){ vn.mevcut.delete(satir.gizle); if(vn.sag === satir.gizle) vn.sag = null; if(vn.sol === satir.gizle) vn.sol = "peri"; }
  // gi: giren konuğun ilk ifadesi ({gir: kemal, gi: ofkeli}) — konuşmadan önce de doğru yüz.
  if(satir.gir && satir.gi) vn.ifade[satir.gir] = satir.gi;
  const k = satir.k;
  const figur = !!SAHNE_KANON.figurler[k];
  // Cengo yalnız SAĞDA bir konuk duruyorsa sola geçer; sağ boşsa ya da Cengo'nun kendisiyse
  // (konuk çıktı) sola geçmek iki Cengo çizer.
  const konukVar = !!vn.sag && vn.sag !== "cengo" && vn.mevcut.has(vn.sag);
  // Konuk konuğa konuşuyor ({kime: <konuk>}; SATIR-5, 8 Kasım 2026): konuşan SOLA geçer (aynalı),
  // hitap edilen sağda — ikisi de ekranda. Peri o satırda ekrandan çıkar.
  const konukMu = x => !!x && x !== "peri" && x !== "cengo" && !!SAHNE_KANON.figurler[x];
  const konukKonuga = konukMu(k) && konukMu(satir.kime) && satir.kime !== k;
  if(konukKonuga){ vn.mevcut.add(k); vn.mevcut.add(satir.kime); vn.sol = k; vn.sag = satir.kime; }
  // Peri birine konuşuyorsa ({kime: x}) o kişi sağa gelir — sahnedeyse (SATIR-3; 13 Kasım 2026, sahibinin kararı:
  // hitap bayrakları kuralla kapanır). Cengo→Peri'nin aynası; ekrandaki konuk o satırda çekilir, konuşunca döner.
  else if(k === "peri"){ vn.sol = "peri";
    if(satir.kime && satir.kime !== "peri" && vn.mevcut.has(satir.kime) && SAHNE_KANON.figurler[satir.kime]) vn.sag = satir.kime; }
  else if(k === "cengo" && konukVar && satir.kime !== "peri"){ vn.sol = "cengo"; vn.mevcut.add(k); }
  else if(figur){ vn.mevcut.add(k); vn.sag = k; if(k === "cengo" || vn.sol === k) vn.sol = "peri"; }
  // Konuk satırında kime: karşısındaki (solda) kim olsun — "Kızım…" Peri'ye.
  if(k !== "peri" && k !== "cengo" && satir.kime === "peri") vn.sol = "peri";
  if(k !== "peri" && k !== "cengo" && satir.kime === "cengo" && vn.mevcut.has("cengo")) vn.sol = "cengo";
  // Anlatıda kime: <konuk> — solda o konuk dursun (sağdakinin karşısında; "Eylül… Gizem'le çıkıyor"). 14 Kasım 2026.
  if(k === "not" && konukMu(satir.kime) && satir.kime !== vn.sag && vn.mevcut.has(satir.kime)) vn.sol = satir.kime;
  if(figur && satir.i) vn.ifade[k] = satir.i;
  // peri: Peri konuşmuyorken de ifadesi değişebilir (Hilmi Bey tacı okurken Peri onu çoktan kavramış).
  if(satir.peri) vn.ifade.peri = satir.peri;
  if(satir.cengo) vn.ifade.cengo = satir.cengo;   // dinleyen Cengo'nun yüzü
  // yuz: "peri.kas+eylul.uzgun" — dinleyenlerin (konuşmayanların) yüzü bu satırda (kural 8, 14 Kasım 2026).
  if(satir.yuz) for(const p of String(satir.yuz).split("+")){ const [kim, ...if_] = p.trim().split("."); if(kim && if_.length) vn.ifade[kim] = if_.join("."); }
  // ekran: "peri+cengo" / "cengo+eylul" / "eylul" — bu satırda ekranda TAM olarak kim var (kural 1, 14 Kasım 2026). Yukarıdaki
  // bütün yerleşimi ezer; önceki satırdan hiçbir şey taşınmaz. İlk ad solda (Peri varsa hep o), ikinci sağda; tek ad sağda
  // (Peri tekse solda). Eski vakalar bu etiketi kullanmaz, onların düzeni değişmez.
  vn.yalniz = false;
  if(satir.ekran){
    const e = String(satir.ekran).split("+").map(x => x.trim()).filter(Boolean);
    e.forEach(x => vn.mevcut.add(x));
    // Aynı iki kişi önceki satırda da ekrandaysa yerleri sabit kalır; yalnız konuşan aydınlanır (ARAYUZ-17, 16 Kasım 2026,
    // sahibinin kararı: Gizem ↔ Eylül her satırda yer değiştiriyordu). Peri hep solda, ona dokunulmaz.
    const ayniCift = e.length >= 2 && !e.includes("peri") && onceSol === e[1] && onceSag === e[0]
      && onceVar(e[0]) && onceVar(e[1]) && !onceYalniz;
    if(ayniCift){ vn.sol = onceSol; vn.sag = onceSag; }
    else if(e.length >= 2){ vn.sol = e[0]; vn.sag = e[1]; }
    else if(e[0] === "peri"){ vn.sol = "peri"; vn.sag = null; }
    else { vn.sag = e[0]; vn.sol = "peri"; vn.yalniz = true; }
  }
  if(satir.kasa){ vn.kasaGorunur = vnKasaGorunur = true; vnKasaTazele(); }
  vnKareGoster(satir.kare || null);
  // mekan: yeri tanıtan anlatı satırı — figürler çekilir, arka plan çıplak görünür
  // (aksi hâlde sahnenin ortasındaki nesne, ör. A2'deki yerdeki avize, figürlerin arkasında kalır).
  $("vnFig").classList.toggle("cekilmis", !!(satir.kare || satir.mekan));
  vnFigurCiz(satir);
  const solda = k === "peri" || (k === "cengo" && vn.sol === "cengo") || (konukKonuga && vn.sol === k);
  $("vnPlakaSol").hidden = !solda;
  $("vnPlakaSol").textContent = k === "cengo" ? "Cengo" : k === "peri" ? "Peri" : vnAd(k);
  $("vnPlakaSol").classList.toggle("cengo", k === "cengo");
  $("vnPlakaSol").classList.toggle("konuk", solda && konukMu(k));
  const sagPlaka = !solda && ((figur && k !== "peri") || !!(SAHNE_KANON.sesler||{})[k]);
  $("vnPlakaSag").hidden = !sagPlaka;
  $("vnPlakaSag").textContent = sagPlaka ? vnAd(k) : "";
  $("vnPlakaSag").classList.toggle("konuk", sagPlaka && k !== "cengo");
  const p = document.createElement("p");
  p.className = "vn-replik" + (k === "not" ? " not" : "");
  const ileri = document.createElement("span"); ileri.className = "vn-ileri"; ileri.textContent = "dokun";
  $("vnIcerik").replaceChildren(p, ileri);
  vn.tamMetin = satir.m;
  vn.cikacak = !!satir.cik;
  if(VN_AZ_HAREKET || vn.hizli){ p.textContent = vn.tamMetin; return; }
  let i = 0;
  clearInterval(vn.yaziyor);
  // Yazı efekti kendi sahnesine bağlı: sahne değiştiyse (geç, bitir) kendini durdurur.
  const sahip = vn, metin = vn.tamMetin;
  const t = setInterval(() => {
    if(vn !== sahip){ clearInterval(t); return; }
    i++; p.textContent = metin.slice(0, i);
    if(i >= metin.length){ clearInterval(t); vn.yaziyor = null; }
  }, 22);
  vn.yaziyor = t;
}

function vnSecimGoster(oge){
  vn.secimde = true;
  vnKareGoster(oge.kare || null);   // karar seçimi bir karenin üstünde durabilir (V6: bankta üçü, K117)
  document.getElementById("vnFig").classList.toggle("cekilmis", !!oge.kare);
  // Sahnenin ilk öğesi seçimse (karar sahnesinde soran satırı yok) figürler henüz çizilmedi.
  if(!document.getElementById("vnSol").dataset.src && !document.getElementById("vnSag").dataset.src) vnFigurCiz({});
  document.getElementById("vnPlakaSol").hidden = true;
  document.getElementById("vnPlakaSag").hidden = true;
  const kap = document.createElement("div"); kap.className = "vn-secimler";
  const b = document.createElement("p"); b.className = "vn-secim-baslik"; b.textContent = oge.secim;
  kap.append(b);
  oge.secenekler.forEach((s, n) => {
    const btn = document.createElement("button");
    btn.className = "vn-secim"; btn.type = "button"; btn.id = "vnSecim" + n; btn.textContent = s.m;
    btn.addEventListener("click", e => { e.stopPropagation(); vnSecimYap(oge, n); });
    kap.append(btn);
  });
  document.getElementById("vnIcerik").replaceChildren(kap);
}

function vnSecimYap(oge, n){
  // Karar seçimi (kural 22a): sahne burada biter, seçilen karar akışın sonrasına gider (kararVerFaz).
  if(oge.karar){ vn.secimde = false; vnKararId = oge.secenekler[n].karar; vn.kuyruk = []; vnBitir(); return; }
  vn.secimde = false; vn.secimler.push(n);
  vn.kuyruk.unshift(...(oge.secenekler[n].satirlar || []));
  if(!vn.hizli) vnIlerle();
}

/* cik: satır gösterildikten SONRA konuk sahneden çıkar (Rıza Reis son sözünü
   söyler ve gider). Sağdaki yer Cengo'ya döner; Cengo da yoksa boş kalır. */
function vnCikisUygula(){
  if(!vn.cikacak) return;
  vn.cikacak = false;
  const konuk = [...vn.mevcut].reverse().find(f => f !== "peri" && f !== "cengo");
  if(!konuk) return;
  vn.mevcut.delete(konuk);
  if(vn.sag === konuk) vn.sag = vn.mevcut.has("cengo") ? "cengo" : null;
  vn.sol = "peri";
}

function vnIlerle(){
  if(!vn || vn.secimde) return;
  if(vn.yaziyor){
    clearInterval(vn.yaziyor); vn.yaziyor = null;
    const p = document.querySelector(".vn-replik"); if(p) p.textContent = vn.tamMetin;
    return;
  }
  vnCikisUygula();
  if(!vn.kuyruk.length){ vnBitir(); return; }
  if(VN_GERI) vnAnlikKaydet();
  const oge = vn.kuyruk.shift();
  if(oge.secim){ vn.secimOge = oge; vnSecimGoster(oge); } else vnSatirGoster(oge);
  vn.adim++; vnYerKaydet();
}

/* Kaldığı satırdan devam (sahibinin isteği, 9 Ekim 2026): kayıttaki adım sayısına kadar
   sahne yazı ve geçiş beklemeden yeniden oynatılır; seçimler kaydedildiği gibi yapılır.
   Kuyruğu baştan oynatmak, satırların bütün etkilerini (kıyafet, giren/çıkan, arka plan,
   ifade) doğru sırayla yeniden kurmanın tek güvenli yolu. */
function vnSar(devam){
  vn.hizli = true;
  let si = 0, fren = 0;
  while(vn && vn.adim < devam.adim && fren++ < 3000){
    if(vn.secimde){
      const k = (devam.secimler || [])[si++];
      if(k === undefined || !vn.secimOge.secenekler[k]) break;
      vnSecimYap(vn.secimOge, k); continue;
    }
    if(!vn.kuyruk.length) break;
    vnIlerle();
  }
  if(vn) vn.hizli = false;
}

/* "Sahneyi geç": sahnenin SONUNA atlar, bir sonraki sahne başlar (sahibinin isteği, 9 Ekim 2026).
   Eskiden seçime kadar sarıyordu; atlanan satırların arka plan değişimi uygulanmadığı için seçim
   önceki mekânın görüntüsü üstünde çıkıyordu. Atlanan seçimlerde ilk seçenek alınır (metin
   farkı yaratır, oyun durumu değil). Kıyafet ve kasa etkileri sarılırken de uygulanır. */
function vnGec(){
  if(!vn) return;
  clearInterval(vn.yaziyor); vn.yaziyor = null;
  const sec = oge => { vn.secimler.push(0); vn.kuyruk.unshift(...((oge.secenekler[0] || {}).satirlar || [])); };
  // Karar seçimi atlanmaz: oyuncu seçer (kural 22a).
  if(vn.secimde && vn.secimOge && vn.secimOge.karar) return;
  if(vn.secimde){ vn.secimde = false; sec(vn.secimOge); }
  while(vn.kuyruk.length){
    const s = vn.kuyruk.shift(); vn.adim++;
    if(s.secim && s.karar){ vn.secimOge = s; vnSecimGoster(s); return; }
    if(s.secim){ sec(s); continue; }
    if(s.set){ vn.set = s.set; vnSonSet = s.set; }
    if(s.cset) vn.cset = s.cset;
    if(s.kasa){ vn.kasaGorunur = vnKasaGorunur = true; }
  }
  vnBitir();
}

/* Geri: her öğe gösterilmeden hemen önceki durum saklanır; geri dönmek, bir önceki
   öğenin anlık durumunu geri yükleyip o öğeyi yeniden göstermektir. */
function vnAnlikKaydet(){
  vn.gecmis.push({ kuyruk: [...vn.kuyruk], set: vn.set, cset: vn.cset, ifade: { ...vn.ifade },
    mevcut: new Set(vn.mevcut), sag: vn.sag, sol: vn.sol, arka: vn.arka, kasaGorunur: vn.kasaGorunur,
    adim: vn.adim, secimN: vn.secimler.length });
  const b = document.getElementById("vnGeri"); if(b) b.hidden = vn.gecmis.length < 2 && !vn.onceki;
}
function vnGeri(){
  if(!vn) return;
  if(vn.gecmis.length < 2){ if(vn.onceki){ clearInterval(vn.yaziyor); const o = vn.onceki; vn = null; o(); } return; }
  clearInterval(vn.yaziyor); vn.yaziyor = null;
  vn.gecmis.pop();
  const a = vn.gecmis.pop();
  Object.assign(vn, { kuyruk: a.kuyruk, set: a.set, cset: a.cset, ifade: a.ifade, mevcut: a.mevcut, sag: a.sag, sol: a.sol,
    kasaGorunur: a.kasaGorunur, secimde: false, cikacak: false, adim: a.adim });
  vn.secimler.length = a.secimN;
  vnSonSet = a.set;
  if(a.arka && a.arka !== vn.arka) vnArkaKoy(a.arka, true);
  vnKasaTazele();
  vnIlerle();
}

function vnBitir(){
  const sonra = vn.sonra;
  clearInterval(vn.yaziyor);
  vn = null;
  sonra();
}

function sahneZinciri(sahneler, sonra, baslik, n = 0, baslar = [], kayit = null, devam = null){
  const liste = sahneler.filter(Boolean);
  if(n >= liste.length){ sonra(); return; }
  if(vnAkis) vnAkis.n = n;
  // Geri düğmesi zincirde bir önceki sahnenin BAŞINA döner; o sahne başladığındaki
  // kıyafet seti ve kasa görünürlüğü geri yüklenir.
  baslar[n] = { set: vnSonSet, kasa: vnKasaGorunur };
  if(kayit) kayit(n);
  const onceki = n > 0 && baslar[n-1] ? () => { vnSonSet = baslar[n-1].set; vnKasaGorunur = baslar[n-1].kasa; sahneZinciri(liste, sonra, baslik, n - 1, baslar, kayit); } : null;
  const ilk = liste[n];
  sahneOynat(ilk, () => sahneZinciri(liste, sonra, baslik, n + 1, baslar, kayit), typeof baslik === "function" ? baslik(ilk) : baslik, onceki, devam);
}

/* ---------- Akışlar ve sahne kaydı ----------
   Her konuşma akışı (açılış, giriş, ipucu, yüzleşme+kovalamaca, kapanış) adıyla başlar;
   oynarken hangi sahnede ve kaçıncı satırda olunduğu ayrı bir anahtara yazılır. Akış
   bitince silinir. Oyunun asıl kaydı (motor durumu) ayrıdır ve değişmez. */
const SAHNE_YER_ANAHTAR = KAYIT_ANAHTAR + "_sahne";
let vnAkis = null;
function vnYerKaydet(){
  if(!vn || !vnAkis) return;
  try{ localStorage.setItem(SAHNE_YER_ANAHTAR, JSON.stringify({ ...vnAkis, adim: vn.adim, secimler: vn.secimler, set: vn.basSet, kasa: vn.basKasa })); }catch(e){}
}
function vnYerOku(){ try{ return JSON.parse(localStorage.getItem(SAHNE_YER_ANAHTAR)); }catch(e){ return null; } }
function vnYerSil(){ try{ localStorage.removeItem(SAHNE_YER_ANAHTAR); }catch(e){} }
function vnAkisKur(tur, ek){
  if(tur === "acilis") return { sahneler: ACILIS, sonra: masaGoster, baslik: s => "Açılış · " + (s.baslik || "") };
  const v = GAME.vakalar.find(x => x.id === ek.vaka), s = (v && v.sahneler) || {};
  if(!v) return null;
  if(tur === "giris") return { sahneler: [s.giris, s.konusma], sonra: arastirmaFazi, baslik: v.baslik };
  if(tur === "ipucu"){
    const c = v.clues.find(x => x.id === ek.ipucu); if(!c) return null;
    return { sahneler: [c.sahne], sonra: () => ipucuKarti(c, { meta: c.meta }, c.reveals || []), baslik: v.baslik + " · " + c.ad };
  }
  // Yüzleşme → kovalamaca → karar sahnesi (16 Kasım 2026, kural 22a): sahne kesilmez, seçim konuşmanın içinde.
  if(tur === "yuzlesme") return { sahneler: [s[ek.sahne], s.kovalamaca, kararSahnesi(v)], sonra: () => kararVerFaz(vnKararId), baslik: v.baslik };
  if(tur === "kapanis") return { sahneler: [s.kapanis], sonra: () => kacanEkrani(v.id), baslik: v.baslik };
  // Kim yaptı?'dan önceki sahne (19 Kasım 2026, ortağın kararı — Vaka 8 "ters köşe"): veride varsa bir kez oynar.
  if(tur === "ters") return { sahneler: [s.ters_kose], sonra: () => kimYaptiEkrani(), baslik: v.baslik };
  return null;
}
function akisBaslat(tur, ek = {}, n = 0, devam = null, sonraOzel = null){
  const k = vnAkisKur(tur, ek);
  if(!k){ vnYerSil(); masaGoster(); return; }
  vnAkis = { tur, vaka: ek.vaka, ipucu: ek.ipucu, sahne: ek.sahne, n };
  sahneZinciri(k.sahneler, () => { vnAkis = null; vnYerSil(); (sonraOzel || k.sonra)(); }, k.baslik, n, [], null, devam);
}
// Kayıttaki akış motorun durumuyla hâlâ tutarlı mı (eski ya da bozuk kayıt sahne açmasın).
function vnAkisGecerli(y){
  const a = oyun.durum.aktif;
  if(y.tur === "giris") return !!a && a.id === y.vaka;
  if(y.tur === "ipucu") return !!a && a.id === y.vaka && a.acilanKaynaklar.has(y.ipucu);
  if(y.tur === "yuzlesme") return !!a && a.id === y.vaka && !!a.suclama;
  if(y.tur === "kapanis") return !a && oyun.durum.tamamlanan.includes(y.vaka);
  if(y.tur === "ters") return !!a && a.id === y.vaka && !a.suclama;
  return false;
}
function akisDevam(y){
  vnSonSet = y.set || "manto"; vnKasaGorunur = !!y.kasa;
  akisBaslat(y.tur, y, y.n || 0, { adim: y.adim || 0, secimler: y.secimler || [] });
}
kayittanDevam = function(){
  const r = oyun.durumYukle(kayitOku());
  if(r.hata){ kayitSil(); vnYerSil(); prologIndex = 0; prologGoster(); return; }
  const y = vnYerOku();
  if(y && y.tur !== "acilis" && vnAkisGecerli(y)){ akisDevam(y); return; }
  vnYerSil();
  if(oyun.durum.aktif) arastirmaFazi(); else masaGoster();
};

/* ---------- Eski arayüzün sarmalanan fonksiyonları ---------- */

// Açılış: eski oyunun slayt prologu yerine konuşma sahneleri.
/* Açılışta oyun durumu yok (ilk kayıt masada yazılır); kaldığı satır genel sahne
   kaydında (akış "acilis") durur, açınca "Kaldığın yer — Açılış" ekranı oradan sürdürür. */
function acilisSil(){ vnYerSil(); }
function acilisBaslat(n, y){
  vnSonSet = y ? y.set : null; vnKasaGorunur = !!(y && y.kasa);
  akisBaslat("acilis", {}, n, y ? { adim: y.adim || 0, secimler: y.secimler || [] } : null);
}
prologGoster = function(){
  const y = vnYerOku();
  if(y && y.tur === "acilis" && (y.n > 0 || y.adim > 1) && y.n < ACILIS.length){
    let h = '<div class="faz prolog-faz">' + ustSade();
    h += `<div class="baslik" style="padding-top:32px"><div class="no">Kaldığın Yer</div><h1>Açılış</h1></div>`;
    h += `<div class="giris-metin anlati-italik">“${vnHtml(ACILIS[y.n].baslik || "")}” sahnesinde kalmıştın.</div>`;
    h += '<button class="buton" onclick="acilisDevam()">Kaldığın yerden devam et</button>';
    h += '<button class="buton ikincil" onclick="acilisSil(); acilisBaslat(0)">Baştan başla</button>';
    h += vakaAtlaDugmeleri() + '</div>';
    app.innerHTML = h; scrollUst(); return;
  }
  acilisBaslat(0);
};
function acilisDevam(){ const y = vnYerOku(); if(y && y.tur === "acilis") acilisBaslat(y.n, y); else acilisBaslat(0); }

// Vaka girişi: giriş sahnesi + Peri–Cengo konuşması, sonra araştırma.
vakaAc = function(id){
  oyun.vakaBaslat(id);
  sonAcilan = null;
  kayitYaz();
  // Vaka baştan açılınca "ters köşe" yeniden oynanabilsin (kimYaptiAc).
  try{ const t = JSON.parse(localStorage.getItem(KAYIT_ANAHTAR + "_ters")) || [];
       localStorage.setItem(KAYIT_ANAHTAR + "_ters", JSON.stringify(t.filter(x => x !== id))); }catch(e){}
  const v = oyun.durum.aktif.vaka;
  const s = v.sahneler || {};
  vnSonSet = "manto"; vnKasaGorunur = true;
  akisBaslat("giris", { vaka: v.id });
};

// İpucu: sahnesi oynanır, ardından kart — ne öğrenildi (yeni olgular + doğan çıkarımlar).
const _eskiKaynakAcFaz = kaynakAcFaz;
kaynakAcFaz = function(id){
  const a = oyun.durum.aktif;
  const c = a.vaka.clues.find(x => x.id === id);
  if(!c || !c.sahne) return _eskiKaynakAcFaz(id);
  const once = new Set(a.bilinen);
  const r = oyun.kaynakAc(id);
  if(r.hata){ efektCal('kilit'); sonUyari = r.hata; arastirmaFazi(); return; }
  kayitYaz();
  efektCal('kaynak');
  const yeni = [...a.bilinen].filter(x => !once.has(x));
  vnSonSet = "manto";
  akisBaslat("ipucu", { vaka: a.id, ipucu: id }, 0, null, () => ipucuKarti(c, r, yeni));
};
function ipucuKarti(c, r, yeni){
  const v = oyun.durum.aktif.vaka;
  const cikarim = Object.fromEntries((v.knowledge||[]).map(k => [k.turetilen, k.baslik]));
  const satirlar = yeni.map(o => v.facts[o] ? `<div class="o">${v.facts[o]}</div>`
                              : cikarim[o] ? `<div class="o cikarim">◆ ${cikarim[o]}</div>` : "").join("");
  let h = ust() + '<div class="faz kanit-ekran">';
  h += `<div class="baslik"><div class="no">${c.ad}</div></div>`;
  h += `<div class="kanit-metin"><span class="meta">${r.meta}</span></div>`;
  if(satirlar) h += `<div class="yeni-olgular"><div class="b">Deftere düştü</div>${satirlar}</div>`;
  h += `<button class="buton" onclick="arastirmaFazi()">← Araştırmaya dön</button></div>`;
  app.innerHTML = h; scrollUst();
}

/* ---------- Kim yaptı? (YAPI-13, YAPI-14) ----------
   Sıra: araştırma → Kim yaptı? → yüzleşme → kovalamaca → karar → kapanış.
   Suçlama tek haktır; yapıldıktan sonra araştırmaya dönülmez. */
const _eskiArastirmaFazi = arastirmaFazi;
const _eskiKararFazi = kararFazi;
arastirmaFazi = function(){
  const a = oyun.durum.aktif;
  if(!a || !a.vaka.kim_yapti) return _eskiArastirmaFazi();
  if(a.suclama){ kararEkrani(); return; }        // kayıttan dönüş: suçlama yapılmış
  _eskiArastirmaFazi();
  // Eski düğme ("Karar vermeye hazırım") ve "daha fazla araştırman gerek" notu yerine:
  document.querySelectorAll('.faz > .buton[onclick="kararFazi()"]').forEach(el => el.remove());
  document.querySelectorAll('.faz > .bilgi').forEach(el => { if(/Karar verebilmek/.test(el.textContent)) el.remove(); });
  const b = document.createElement("button");
  b.className = "buton"; b.textContent = "Kim yaptı? →";
  b.addEventListener("click", () => kimYaptiAc());
  document.querySelector(".faz").append(b);
  // Reklam yalnız hak bitince ve açılabilecek ipucu kaldıysa (sahibinin kararı, 16 Ekim 2026).
  if(!a.reklamHak && a.arastirmaKalan <= 0 && oyun.acikKaynaklar().length){
    const rk = document.createElement("button");
    rk.className = "buton ikincil reklam-dugme"; rk.id = "reklamHak";
    rk.textContent = "▶ Reklam izle · +1 araştırma hakkı";
    rk.addEventListener("click", () => reklamGoster(() => {
      const r = oyun.reklamHakAl(); if(r.hata){ sayfaUyari(r.hata); return; }
      kayitYaz(); arastirmaFazi();
    }));
    document.querySelector(".faz").insertBefore(rk, b);
  }
};
kararFazi = function(){
  const a = oyun.durum.aktif;
  if(a && a.vaka.kim_yapti && !a.suclama){ kimYaptiAc(); return; }
  kararEkrani();
};
// Kim yaptı?'ya giriş: vakanın `ters_kose` sahnesi varsa önce o oynar (vaka başına bir kez; araştırmaya dönüp
// yeniden gelen oyuncuya tekrar oynamaz). Hatırlama yalnız bu tarayıcıda; silinirse sahne bir kez daha oynar, zararsız.
const TERS_ANAHTAR = KAYIT_ANAHTAR + "_ters";
function kimYaptiAc(){
  const a = oyun.durum.aktif;
  const ters = a && (a.vaka.sahneler || {}).ters_kose;
  let oynanan = [];
  try{ oynanan = JSON.parse(localStorage.getItem(TERS_ANAHTAR)) || []; }catch(e){}
  if(!ters || oynanan.includes(a.id)){ kimYaptiEkrani(); return; }
  try{ localStorage.setItem(TERS_ANAHTAR, JSON.stringify([...oynanan, a.id])); }catch(e){}
  vnSonSet = "manto";
  akisBaslat("ters", { vaka: a.id });
}

/* İki adım (sahibinin görselsiz testi, 9 Ekim 2026): önce şüpheli, sonra kanıt.
   Kanıtlar şüpheliye göre SÜZÜLMEZ (süzmek hangi kanıtın önemli olduğunu söylemek olurdu).
   18 Ekim 2026 (sahibi: "dağınık"): tek düz liste, kanıt KISA ADIYLA (kim_yapti.kanit_ad) görünür,
   nereden öğrenildiği küçük etiket; tam metin ▾ ile okunur (seçmeden de).
   Üstte iki yuva seçileni gösterir. Kısa adı olmayan vakada (V1, V2) ad yerine tam metin durur. */
const kyAd = id => ((oyun.durum.aktif.vaka.kim_yapti || {}).kanit_ad || {})[id];
const kyMetin = id => oyun.durum.aktif.vaka.facts[id];
let kySecim = { supheli: null, kanitlar: [], acik: null };
function kyGruplar(){
  const a = oyun.durum.aktif, v = a.vaka, ky = v.kim_yapti;
  const elde = new Set(oyun.kanitlar().map(k => k.id)), atanan = new Set(), gruplar = [];
  const ekle = (ad, olgular) => {
    const k = olgular.filter(o => elde.has(o) && !atanan.has(o));
    k.forEach(o => atanan.add(o));
    if(k.length) gruplar.push({ ad, kanitlar: k });
  };
  for(const c of v.clues) if(a.acilanKaynaklar.has(c.id)) ekle(c.ad, c.reveals || []);
  ekle("Diğer", [...elde]);
  return gruplar;
}
function kimYaptiEkrani(sifirla = true){
  if(sifirla) kySecim = { supheli: null, kanitlar: [], acik: null };
  const a = oyun.durum.aktif;
  let h = ust() + '<div class="faz ky">';
  h += `<div class="baslik"><div class="no">${vnHtml(a.vaka.baslik)}</div><h1 style="font-size:24px">Kim yaptı?</h1></div>`;
  if(!kySecim.supheli){
    h += `<div class="ky-not">Kimi suçluyorsun? Tek hakkın var.` +
         (a.arastirmaKalan > 0 ? ` <b>Hâlâ ${a.arastirmaKalan} araştırma hakkın var.</b>` : "") + `</div><div class="ky-liste">`;
    for(const s of oyun.supheliler())
      h += `<button type="button" class="ky-secenek ky-kisi" onclick="kySupheli('${s.id}')">${vnHtml(s.ad)}</button>`;
    h += `</div><button class="buton ikincil" onclick="arastirmaFazi()">← Araştırmaya dön</button></div>`;
  } else {
    const s = oyun.supheliler().find(x => x.id === kySecim.supheli), f = a.vaka.facts;
    // Ad sonuna ek koymuyoruz: "Kemal Reis'ı" gibi yanlış ünlü uyumu çıkar.
    h += `<div class="ky-not">Suçladığın: <b>${vnHtml(s.ad)}</b>. Onu suça hangi iki kanıt bağlıyor?</div>`;
    if(!(a.vaka.kim_yapti || {}).kanit_ad)            // kısa adı olmayan vaka: yuvada paragraf durmasın
      h += `<div class="faz-etiket"><span class="t">Kanıtlar</span><span class="ky-sayac">${kySecim.kanitlar.length} / 2</span></div>`;
    else h += `<div class="ky-yuvalar">` + [0, 1].map(i => {
      const id = kySecim.kanitlar[i];
      return id ? `<button type="button" class="ky-yuva dolu" onclick="kyKanit('${id}')" aria-label="Çıkar">${vnHtml(kyAd(id) || f[id])}<span>✕</span></button>`
                : `<div class="ky-yuva">${i + 1}. kanıt</div>`;
    }).join("") + `</div>`;
    h += `<div class="ky-liste">`;
    for(const g of kyGruplar()) for(const id of g.kanitlar){
      const secili = kySecim.kanitlar.includes(id), ad = kyAd(id), acik = kySecim.acik === id;
      h += `<div class="ky-kanit${secili ? " secili" : ""}">` +
           `<div class="ky-kanit-ust"><button type="button" class="ky-secenek kanit${secili ? " secili" : ""}${ad ? "" : " uzun"}" onclick="kyKanit('${id}')">` +
           `${vnHtml(ad || f[id])}<span class="ky-kaynak">${vnHtml(g.ad)}</span></button>` +
           (ad ? `<button type="button" class="ky-oku" onclick="kyOku('${id}')" aria-label="Kanıtı oku">${acik ? "▴" : "▾"}</button>` : "") +
           `</div>` + (ad && acik ? `<div class="ky-kanit-metin">${vnHtml(f[id])}</div>` : "") + `</div>`;
    }
    h += `</div>`;
    h += `<button class="buton" ${kySecim.kanitlar.length === 2 ? "" : "disabled"} onclick="kyOnay()">Suçla</button>`;
    h += `<button class="buton ikincil" onclick="kySupheli(null)">← Başka şüpheli</button></div>`;
  }
  app.innerHTML = h;
  if(sifirla) scrollUst();
}
function kySupheli(id){ kySecim = { supheli: id, kanitlar: [], acik: null }; kimYaptiEkrani(false); scrollUst(); }
function kyOku(id){ kySecim.acik = kySecim.acik === id ? null : id; kimYaptiEkrani(false); }
function kyKanit(id){
  const k = kySecim.kanitlar;
  if(k.includes(id)) k.splice(k.indexOf(id), 1);
  else { if(k.length >= 2) k.shift(); k.push(id); }
  kimYaptiEkrani(false);
}
function kyOnay(){
  const s = oyun.supheliler().find(x => x.id === kySecim.supheli);
  const f = oyun.durum.aktif.vaka.facts;
  if(!s || kySecim.kanitlar.length !== 2) return;
  let h = ust() + '<div class="faz ky">';
  h += `<div class="baslik"><div class="no">Kim yaptı?</div><h1 style="font-size:24px">${vnHtml(s.ad)}</h1></div>`;
  h += `<div class="ky-ozet">${kySecim.kanitlar.map(id => `<div class="o">${kyAd(id) ? `<b>${vnHtml(kyAd(id))}</b><br>` : ""}${vnHtml(f[id])}</div>`).join("")}</div>`;
  h += `<div class="uyari">Bu suçlama geri alınamaz.</div>`;
  h += `<button class="buton" onclick="kySucla()">Evet, suçla</button>`;
  h += `<button class="buton ikincil" onclick="kimYaptiEkrani(false)">Vazgeç</button></div>`;
  app.innerHTML = h; scrollUst();
}
function kySucla(){
  const a = oyun.durum.aktif;
  const r = oyun.suclama(kySecim.supheli, kySecim.kanitlar);
  if(r.hata){ kimYaptiEkrani(); return; }
  kayitYaz();
  efektCal('muhur');
  const s = a.vaka.sahneler || {};
  vnSonSet = "manto";
  akisBaslat("yuzlesme", { vaka: a.id, sahne: r.sahne });
}

/* ---------- Karar anı (sahibinin kararı, 16 Kasım 2026; YAPI-23…26) ----------
   Eskiden: "Dosya çözüldü" sayfası → dört kartlı karar menüsü (önizleme, "Kasaya …", Cengo'nun tavrı) →
   sonuç sayfası + hesap kutusu. Şimdi sahne kesilmez:
   kovalamaca → KARAR SAHNESİ (sahnedeki biri sorar, Peri'nin ağzından seçenekler; rakam/tavır/önizleme yok)
   → SONUÇ SAHNESİ (SONUÇ anlatı satırlarına bölünür, karar karesinin üstünde)
   → CENGO, BÜRODA (karar satırı + söylenmeyen doğru kanıt, kural 22c)
   → DOSYA KAPANDI KARTI (✓/✗, Elindeydi, Peri'nin anı cümlesi) → kapanış sahnesi → kaçan ipuçları.
   Taslak: sablon/taslak_karar/vaka6_akis.jpg. */
let vnKararId = null;

// Bir sahnenin SONUNDAKİ arka plan ve Cengo kıyafeti (karar sahnesi kovalamacanın bittiği yerde açılır).
function sahneSonu(sahne){
  let arka = sahne && sahne.arka, cset = sahne && sahne.cset;
  for(const x of (sahne && sahne.satirlar) || []){ if(x.arka) arka = x.arka; if(x.cset) cset = x.cset; }
  return { arka, cset };
}

// Karar sahnesi: veride `sahneler.karar_soru` varsa onun satırları (soran ve repliği), sonunda seçim kutusu.
// Yoksa (Oğuz Bey'in metni gelmemiş vaka) kovalamacanın bittiği yerde yalnız seçim kutusu.
function kararSahnesi(v){
  const s = v.sahneler || {}, soru = s.karar_soru, son = sahneSonu(s.kovalamaca);
  const secim = { secim: "Peri ne yapsın?", karar: true, kare: (soru && soru.secim_kare) || null,
    secenekler: (v.decisions || []).map(d => ({ m: d.secenek || d.etiket, karar: d.id })) };
  return { arka: (soru && soru.arka) || son.arka, cset: (soru && soru.cset) || son.cset,
    ...(soru && soru.set ? { set: soru.set } : {}),
    figurler: (soru && soru.figurler) || ["peri", "cengo"],
    satirlar: [...((soru && soru.satirlar) || []), secim] };
}

// Suçlama yapılmış ama akış kaydı yok (sayfa kapandı): karar sahnesi yeniden açılır.
function kararEkrani(){
  const a = oyun.durum.aktif;
  if(!a.vaka.kim_yapti){                         // eski tip vaka: batma uyarısı temizlenir
    _eskiKararFazi();
    document.querySelectorAll(".karar .bedel .sonuc").forEach(el => el.remove());
    document.querySelectorAll(".karar .bedel .kalan").forEach(el => el.classList.remove("kotu", "dar", "iyi"));
    return;
  }
  vnKararId = null;
  sahneZinciri([kararSahnesi(a.vaka)], () => kararVerFaz(vnKararId), a.vaka.baslik);
}

// SONUÇ metnini ~110 harflik anlatı satırlarına böler (kural 5). Cümle sonunda böler; tırnağın içini bölmez.
function sonucParcala(metin){
  const cumleler = String(metin || "").match(/[^.!?…]+(?:[.!?…]+["”»']?|$)/g) || [];
  const tirnakAcik = x => ((x.match(/"/g) || []).length % 2) === 1;
  const parca = []; let cur = "";
  for(const c0 of cumleler){
    const c = c0.trim(); if(!c) continue;
    if(cur && !tirnakAcik(cur) && (cur + " " + c).length > 110){ parca.push(cur); cur = c; }
    else cur = cur ? cur + " " + c : c;
  }
  if(cur) parca.push(cur);
  // Çok kısa son parça ("Düğün oldu.") öncekine eklenir.
  if(parca.length > 1 && parca[parca.length-1].length < 40 && parca[parca.length-2].length + parca[parca.length-1].length < 150)
    parca.splice(-2, 2, parca[parca.length-2] + " " + parca[parca.length-1]);
  return parca;
}

// "Dosya kapandı" kartı (kural 22d). NURCAN (20 Ekim 2026): yalnız oyuncunun elindeki kanıtlar adıyla ya da
// metniyle anılır; açılmamış ipucunun olgusu basılırsa hem sızıntı olur hem reklamlı "kaçan ipuçları" bedavaya açılır.
// Karardan ÖNCE kurulur (karardan sonra aktif vaka yok).
const KY_SONUC_BASLIK = { dogru: "Doğru kişi, sağlam kanıt", zayif: "Doğru kişi, zayıf kanıt", yanlis: "Yanlış kişi" };
function dosyaKartiIcerik(){
  const a = oyun.durum.aktif, ky = a.vaka.kim_yapti, sc = a.suclama, f = a.vaka.facts;
  const ad = id => (ky.supheliler.find(x => x.id === id) || {}).ad || id;
  const cz = ky.cozum || { masum: {} };
  const adi = id => vnHtml(kyAd(id) || f[id]);
  let h = `<h1 style="font-size:24px">${KY_SONUC_BASLIK[sc.sonuc]}</h1></div>`;
  const ozet = sc.sonuc === "dogru" ? `Suçlu doğru: ${ad(ky.suclu)}. Kanıtların da sağlam.`
             : sc.sonuc === "zayif" ? `Suçlu doğru: ${ad(ky.suclu)}. Ama kanıtların onu suça bağlamadı.`
             : (cz.masum[sc.supheli] || `${ad(sc.supheli)} masumdu.`);
  h += `<div class="ky-not">${vnHtml(ozet)}</div>`;
  const yol = oyun.cozumYolu();                   // Nurcan: yalnız eldeki kanıtlar (motor_yeni.js)
  h += `<div class="ky-alt-baslik">Senin kanıtların</div><ul class="ky-madde isaretli">` +
       sc.kanitlar.map(k => yol.tamam.includes(k)
         ? `<li class="tamam"><span class="i">✓</span>${adi(k)}</li>` : `<li class="bos"><span class="i">✗</span>${adi(k)}</li>`).join("") + `</ul>`;
  if(yol.eksik.length){
    h += `<div class="ky-alt-baslik">Elindeydi</div>`;
    for(const id of yol.eksik) h += `<div class="ky-eksik">${kyAd(id) ? `<b>${vnHtml(kyAd(id))}</b>` : ""}<div>${vnHtml(f[id])}</div></div>`;
  } else if(sc.sonuc !== "dogru" && !yol.eldeCiftVar)
    h += `<div class="ky-eksik">Elindeki kanıtlar onu suça bağlamaya yetmiyordu. Eksik parça, açmadığın bir ipucundaydı.</div>`;
  return { html: h, eksik: yol.eksik };
}

// Kural 22c: Cengo yalnız ELDEKİ ama söylenmeyen doğru kanıtı söyler; metni yoksa susar.
function cengoKanitSatirlari(ky, eksik){
  const m = ky.cengo_kanit || {}, r = ky.cengo_kanit_replik || {};
  return eksik.filter(id => m[id]).map(id => ({ k: "cengo", ...(r[id] || {}), m: m[id], kime: "peri", ekran: "peri+cengo" }));
}

/* Kasa şeridi: eski arayüzün ekranlarının üstündeki kasa çubuğu. Kasa yok (16 Kasım 2026, kural 24). */
kasaSerit = function(){ return ""; };

let vnDosyaKarti = null;
kararVerFaz = function(id){
  const a = oyun.durum.aktif;
  if(!a || !id){ kararEkrani(); return; }
  const vid = a.id, v = a.vaka;
  const d = v.decisions.find(x => x.id === id) || {};
  const acilan = a.acilanKaynaklar;
  const kacan = (v.clues || []).filter(c => c.sahne && !acilan.has(c.id)).map(c => c.id);
  const kart = v.kim_yapti ? dosyaKartiIcerik() : null;   // karardan önce (aktif vaka henüz duruyor)
  const r = oyun.kararVer(id);
  if(r.hata){ sayfaUyari(r.hata); return; }
  kacanYaz(kacan.length ? { vaka: vid, ipuclari: kacan, izlenen: [] } : null);
  kayitYaz();
  efektCal('muhur');
  const s = v.sahneler || {}, kp = s.kapanis || {};
  vnKapanis = s.kapanis ? { vaka: vid } : null;
  // Sonuç ya da kartta kapatılırsa açınca kapanıştan sürer (sonuç yeniden kurulamaz).
  if(vnKapanis) try{ localStorage.setItem(SAHNE_YER_ANAHTAR, JSON.stringify({ tur: "kapanis", vaka: vid, n: 0, adim: 0, set: "manto", kasa: false })); }catch(e){}
  vnDosyaKarti = { vid, baslik: v.baslik, html: kart ? kart.html : "", not: defterNotu(vid, id) };
  // Sonuç sahnesi: veride `sahneler.sonuc_<karar>` varsa o; yoksa SONUÇ anlatı satırlarına bölünür, karar karesinin üstünde.
  const sonucSahne = s["sonuc_" + id] || { arka: kp.arka || sahneSonu(s.kovalamaca).arka, cset: kp.cset, figurler: ["peri", "cengo"],
    satirlar: sonucParcala(r.sonuc).map(m => ({ k: "not", m, ...(d.kare ? { kare: d.kare } : {}) })) };
  // Cengo, büroda (kapanışın mekânı ve kıyafetleri): karar satırı + söylenmeyen doğru kanıt.
  const cengoSatirlar = [
    // Etiketli satır (`**CENGO [ifade]:**`, veride d.cengo_replik) Cengo'nun repliği; etiketsiz eski satır anlatı.
    ...(r.cengoSatir ? [d.cengo_replik ? { k: "cengo", ...d.cengo_replik, m: r.cengoSatir, kime: "peri", ekran: "peri+cengo" }
                                      : { k: "not", m: r.cengoSatir, ekran: "peri+cengo" }] : []),
    ...(kart ? cengoKanitSatirlari(v.kim_yapti, kart.eksik) : []) ];
  const cengoSahne = cengoSatirlar.length ? { arka: kp.arka, set: kp.set, cset: kp.cset, figurler: ["peri", "cengo"], satirlar: cengoSatirlar } : null;
  sahneZinciri([sonucSahne, cengoSahne], dosyaKartiGoster, v.baslik);
};

function dosyaKartiGoster(){
  const k = vnDosyaKarti; vnDosyaKarti = null;
  if(!k){ vnKapanisOynat(); return; }
  let h = ust() + '<div class="faz ky dosya-karti">';
  h += `<div class="baslik"><div class="no">${vnHtml(k.baslik)} · Dosya kapandı</div>${k.html || "</div>"}`;
  if(k.not) h += `<div class="defter-not">${k.not}</div>`;
  h += `<button class="buton" id="dosyaDevam" onclick="vnKapanisOynat()">Devam →</button>`;
  if(paylasilabilir(k.vid)) h += `<button class="buton ikincil paylas-dugme" onclick="paylasAc('${k.vid}')">Arkadaşına öner</button>`;
  h += '</div>';
  app.innerHTML = h; scrollUst();
}
/* ---------- Ödüllü reklam (DENEME) — ARAYUZ-36, RAF-52, 16 Ekim 2026 ----------
   Web sayfasında gerçek reklam yok: bu pencere reklamı taklit eder (sayaç, sonra "Ödülü al").
   Android aşamasında reklamGoster'ın içi gerçek ödüllü reklam SDK'sıyla değişir; çağıranlar aynı kalır.
   Kapatırsan ödül yok (gerçek ödüllü reklamdaki gibi). Reklam hiçbir zaman sonucu, parayı, bağı
   değiştirmez: ek hak (vaka başına bir) ve kaçırılan ipucu sahneleri. */
const REKLAM_SURE = 5;
function reklamGoster(odul){
  const d = document.createElement("div");
  d.className = "reklam-perde"; d.id = "reklamPerde";
  d.innerHTML = `<div class="reklam-kutu"><div class="reklam-etiket">Reklam · deneme</div>
    <div class="reklam-alan">Burada reklam oynar</div>
    <div class="reklam-sayac" id="reklamSayac">${REKLAM_SURE}</div>
    <button class="buton" id="reklamOdul" disabled>Ödülü al</button>
    <button class="buton ikincil" id="reklamKapat">Kapat (ödül yok)</button></div>`;
  document.body.append(d);
  let kalan = REKLAM_SURE;
  const t = setInterval(() => {
    kalan--; const sy = document.getElementById("reklamSayac"); if(sy) sy.textContent = kalan > 0 ? kalan : "✓";
    if(kalan <= 0){ clearInterval(t); const b = document.getElementById("reklamOdul"); if(b) b.disabled = false; }
  }, 1000);
  const kapat = () => { clearInterval(t); d.remove(); };
  d.querySelector("#reklamKapat").addEventListener("click", kapat);
  d.querySelector("#reklamOdul").addEventListener("click", () => { kapat(); odul(); });
}

/* Kaçırılan ipuçları: vaka kapandıktan sonra, açılmamış ipucu sahneleri reklamla izlenir.
   Olgu vermez, motoru değiştirmez (vaka kapandı); yalnız sahne. Liste ayrı anahtarda durur. */
const KACAN_ANAHTAR = KAYIT_ANAHTAR + "_kacan";
function kacanYaz(k){ try{ k ? localStorage.setItem(KACAN_ANAHTAR, JSON.stringify(k)) : localStorage.removeItem(KACAN_ANAHTAR); }catch(e){} }
function kacanOku(){ try{ return JSON.parse(localStorage.getItem(KACAN_ANAHTAR)); }catch(e){ return null; } }
/* Kapanıştan sonra her zaman bu ekran gelir (vid): kaçan ipucu yoksa yalnız "Dosya kapandı" + Paylaş. */
function kacanEkrani(vid){
  const k = kacanOku();
  const v = GAME.vakalar.find(x => x.id === (k ? k.vaka : vid));
  if(!v){ kacanYaz(null); masaGoster(); return; }
  let h = ust() + '<div class="faz">';
  if(k){
    h += `<div class="baslik"><div class="no">${v.baslik}</div><h1 style="font-size:24px">Kaçırdığın ipuçları</h1></div>`;
    h += `<div class="bilgi">Bu vakada açmadığın yerler. Dosya kapandı; izlemek sonucu değiştirmez.</div>`;
  } else h += `<div class="baslik"><div class="no">${v.baslik}</div><h1 style="font-size:24px">Dosya kapandı</h1></div>`;
  for(const id of (k ? k.ipuclari : [])){
    const c = v.clues.find(x => x.id === id); if(!c) continue;
    const ad = typeof c.ad === "string" ? c.ad : (c.ad && (c.ad.varsayilan || c.ad[0] && c.ad[0].metin)) || id;
    const izlendi = (k.izlenen || []).includes(id);
    h += `<button class="buton ikincil kacan-ipucu" onclick="kacanIzle('${id}')">${izlendi ? "↻ " : "▶ "}${ad}${izlendi ? "" : " · reklam"}</button>`;
  }
  if(((v.kim_yapti || {}).hikaye || []).length){
    const gordu = !!(k && k.hikaye);
    h += `<button class="buton ikincil kacan-hikaye" id="hikayeAc" onclick="hikayeIzle('${v.id}')">${gordu ? "↻ " : "▶ "}Dosyanın tamamı${gordu ? "" : " · reklam"}</button>`;
  }
  if(paylasilabilir(v.id)) h += `<button class="buton ikincil paylas-dugme" onclick="paylasAc('${v.id}')">Arkadaşına öner</button>`;
  h += `<button class="buton" id="kacanDon" onclick="kacanYaz(null);masaGoster()">Masaya dön</button></div>`;
  app.innerHTML = h; scrollUst();
}
/* "Dosyanın tamamı" (sahibinin kararı, 17 Ekim 2026): kapanıştan sonraki ekranda AYRI bir düğme; reklam
   izleyen vakanın gerçekte nasıl olduğunu olay sırasıyla okur (diyalogda ## hikaye → kim_yapti.hikaye).
   Kaçan ipucu reklamlarından bağımsız. Bir kez izlenince o ekranda yeniden reklamsız açılır (kacan.hikaye).
   Vaka kapandı, karar verildi — sızdıracak bir şey yok. */
function hikayeIzle(vid){
  const v = GAME.vakalar.find(x => x.id === vid); if(!v) return;
  const k = kacanOku();
  const oynat = () => { if(k && !k.hikaye){ k.hikaye = true; kacanYaz(k); } hikayeEkrani(v); };
  if(k && k.hikaye) oynat(); else reklamGoster(oynat);
}
function hikayeEkrani(v){
  let h = ust() + '<div class="faz">';
  h += `<div class="baslik"><div class="no">${v.baslik}</div><h1 style="font-size:24px">Dosyanın tamamı</h1></div>`;
  h += `<div class="bilgi">Gerçekte ne oldu, baştan sona.</div>`;
  h += `<div class="sonuc-kutu hikaye-kutu">${v.kim_yapti.hikaye.map(p => `<p>${p}</p>`).join("")}</div>`;
  h += `<button class="buton" id="hikayeDon" onclick="kacanEkrani('${v.id}')">Geri</button></div>`;
  app.innerHTML = h; scrollUst();
}
function kacanIzle(id){
  const k = kacanOku(); if(!k) return;
  const oynat = () => {
    const v = GAME.vakalar.find(x => x.id === k.vaka), c = v && v.clues.find(x => x.id === id);
    if(!c || !c.sahne){ kacanEkrani(); return; }
    if(!(k.izlenen || []).includes(id)){ k.izlenen = [...(k.izlenen || []), id]; kacanYaz(k); }
    vnSonSet = "manto";
    sahneZinciri([c.sahne], () => kacanEkrani(), v.baslik + " · " + (typeof c.ad === "string" ? c.ad : ""), 0, [], null, null);
  };
  if((k.izlenen || []).includes(id)) oynat(); else reklamGoster(oynat);
}


/* Cengo bağı ekranda görünmez: sayı, alev, kelime yok (KAR-15). Bağ yalnız
   kapanışın iki hâlinde hissedilir (12a). Eski arayüzün göstergesi bu sayfada boş döner. */
cengoGosterge = function(){ return ""; };

let vnKapanis = null;
function vnKapanisOynat(){
  const k = vnKapanis; vnKapanis = null;
  if(!k){ masaGoster(); return; }
  vnSonSet = "manto";
  akisBaslat("kapanis", { vaka: k.vaka });
}

// Sezon sonu: yazılmış vakalar bitti.
sonEkrani = function(){
  let h = ust() + '<div class="faz">';
  h += `<div class="baslik"><div class="no">Şimdilik bu kadar</div><h1>Sıradaki vaka yazılıyor</h1></div>`;
  h += `<div class="bilgi">Yazılmış vakalar burada bitiyor.</div>`;
  h += `<button class="buton ikincil" onclick="defterGoster()">Anı defterini oku</button>`;
  h += `<button class="buton ikincil" onclick="yenidenBasla()">Baştan oyna</button></div>`;
  app.innerHTML = h; scrollUst();
};

/* "Baştan başla" eski sayfada confirm() soruyordu. claude.ai'nin artifact çerçevesi
   tarayıcı iletişim kutularını engelliyor: kutu görünmüyor, cevap "hayır" sayılıyor,
   düğme hiçbir şey yapmıyor. Yeni oyunda onay sayfanın içinde. */
let vnOnayOncesi = "";
yenidenBasla = function(){
  vnOnayOncesi = app.innerHTML;
  let h = '<div class="faz prolog-faz">' + ustSade();
  h += `<div class="baslik" style="padding-top:32px"><div class="no">Baştan başla</div><h1>Emin misin?</h1></div>`;
  h += `<div class="giris-metin anlati-italik">Kayıtlı ilerleme silinecek, oyun açılıştan yeniden başlayacak.</div>`;
  h += '<button class="buton" onclick="yenidenBaslaOnay()">Evet, baştan başla</button>';
  // GEÇİCİ: sahibinin testi için sonraki vakaya atlama (10 Ekim 2026). Kaldırmak: VN_VAKA_ATLA = false.
  h += vakaAtlaDugmeleri();
  h += '<button class="buton ikincil" onclick="yenidenBaslaVazgec()">Vazgeç</button></div>';
  app.innerHTML = h; scrollUst();
};
/* GEÇİCİ (sahibinin testi için): önceki vakaları motorda kendiliğinden oynatır — her ipucu
   açılır, suçlu doğru kanıtla suçlanır, ilk karar seçilir — ve masaya o vakayla döner.
   Kasa ve Cengo bağı bu varsayılan yolun sonucudur. Yayından önce false yapılır. */
const VN_VAKA_ATLA = true;
function vakaAtlaDugmeleri(){
  if(!VN_VAKA_ATLA) return "";
  // Test aşaması (16 Ekim 2026, sahibinin isteği): her vakaya doğrudan erişim, Vaka 1 dahil (açılış atlanır).
  return GAME.vakalar.filter(x => x.tur === "omurga").sort((a, b) => a.sira - b.sira)
    .map(v => `<button class="buton ikincil" onclick="vakaAtla('${v.id}')">Vaka ${v.sira} · ${v.baslik} (test)</button>`).join("");
}
function vakaAtla(hedef){
  kayitSil(); acilisSil();
  oyun.durum = new Oyun(GAME).durum;
  cengoSonAlev = null;
  for(const v of GAME.vakalar.filter(x => x.tur === "omurga").sort((a, b) => a.sira - b.sira)){
    if(v.id === hedef) break;
    oyun.vakaBaslat(v.id);
    oyun.durum.aktif.arastirmaKalan = 99;
    let acik; while((acik = oyun.acikKaynaklar()).length) oyun.kaynakAc(acik[0].id);
    const kn = oyun.kanitlar().map(x => x.id), suclu = v.kim_yapti.suclu;
    let cift = null;
    for(const a of kn) for(const b of kn) if(!cift && a !== b && oyun.suclamaSonucu(suclu, [a, b]) === "dogru") cift = [a, b];
    oyun.suclama(suclu, cift || kn.slice(0, 2));
    oyun.kararVer(v.decisions[0].id);
  }
  vnKasaGorunur = true;
  masaGoster();
}
function yenidenBaslaOnay(){
  kayitSil(); acilisSil();
  oyun.durum = new Oyun(GAME).durum;
  cengoSonAlev = null;
  prologIndex = 0; prologGoster();
}
function yenidenBaslaVazgec(){ app.innerHTML = vnOnayOncesi; scrollUst(); }

/* Konuşma sırasında Kişiler: künye konuşmanın ÜSTÜNDE pencere olarak açılır, kapanınca
   konuşma aynı satırdan sürer (sayfa değişmez, vn durumu el sürülmeden kalır). Düğme
   yalnız bir vaka açıkken çıkar — açılışta Cengo ve Hilmi Bey'le henüz tanışılmadı.
   Kart mantığı eski kisilerGoster'ın aynısı: tanışılan kişi, en derin bilinen katman. */
/* Künye yalnız İÇİNDE BULUNULAN vakanın kişilerini gösterir (sahibinin kararı, 16 Ekim 2026:
   "geçmiş vakalar geçmişte kaldı"). Tanışma koşulu açık vakanın kendi bilgisinde aranır; kalıcı
   olgular (önceki vakalardan taşınan) kişiyi göstermez. Her vakada yalnız Peri ve Cengo; Hilmi Bey
   açılışın kişisi, vakalarda görünmez. Eski bir kişi yeni vakada geri dönerse `tanisma` dizi olur
   ve o vakanın olgusu eklenir: ["gelinlik_kayip", "<yeni vaka olgusu>"]. Katman metni yine bütün
   bilgiyle seçilir. */
const VN_HER_VAKADA = ["peri", "cengo"];
function vnKisiGorunur(kisi){
  const t = [].concat(kisi.tanisma);
  if(VN_HER_VAKADA.includes(kisi.id)) return true;
  const a = oyun.durum.aktif;
  return !!a && t.some(k => a.bilinen.has(k));
}
function vnKisiKartlari(){
  const bilinen = oyun.tumBilinen();
  let h = "", n = 0;
  for(const kisi of KISILER.kisiler){
    if(!vnKisiGorunur(kisi)) continue;
    n++;
    let tanim = "";
    for(const kat of kisi.katmanlar) if(kat.kosul === "her_zaman" || bilinen.has(kat.kosul)) tanim = kat.tanim;
    let portre = kisi.portre || "";
    for(const pk of (kisi.portre_katman||[])) if(bilinen.has(pk.kosul)) portre = pk.portre;
    const src = GORSELLER[portre.replace(".jpg","")];
    h += `<div class="kisi-kart"><div class="kisi-portre">${src ? `<img src="${src}" alt="${vnHtml(kisi.ad)}">` : "☗"}</div>
      <div class="kisi-bilgi"><div class="ad">${vnHtml(kisi.ad)}</div><div class="tanim">${vnHtml(tanim)}</div></div></div>`;
  }
  return n ? h : '<div class="bos-panel">Henüz kimseyle tanışmadın.</div>';
}
kisilerGoster = function(){
  let h = ust() + '<div class="faz panel-ekran"><div class="panel-baslik">☗ Kişiler</div>' + vnKisiKartlari();
  h += '<button class="buton ikincil" onclick="geriDon()">← Geri</button></div>';
  app.innerHTML = h; scrollUst();
};
function vnKisilerAc(){
  if(document.getElementById("vnKisiler")) return;
  let h = '<div class="panel-baslik">☗ Kişiler</div>' + vnKisiKartlari();
  h += '<button class="buton ikincil" id="vnKisilerKapat" type="button">← Konuşmaya dön</button>';
  const d = document.createElement("div");
  d.className = "vn-kisiler"; d.id = "vnKisiler"; d.innerHTML = h;
  d.addEventListener("click", e => e.stopPropagation());
  document.querySelector(".vn").append(d);
  document.getElementById("vnKisilerKapat").addEventListener("click", () => d.remove());
}

/* Defter → Zincir de yalnız İÇİNDE BULUNULAN vakayı gösterir (künyeyle aynı kural: geçmiş vakalar
   geçmişte kaldı). Açık vaka yoksa (kapanış, vakalar arası) son biten vaka. Olgular yine bütün
   bilgiyle süzülür ama yalnız o vakanın olguları/çıkarımları çizilir (tahtaVaka). Eski oyunun
   defterZincir'i (bütün vakalar alt alta) bu dosya gömülmediği için değişmez. */
defterZincir = function(){
  const d = oyun.durum;
  const vid = d.aktif ? d.aktif.id : (d.tamamlanan || []).slice(-1)[0];
  const v = vid && GAME.vakalar.find(x => x.id === vid);
  const p = v ? tahtaVaka(v, oyun.tumBilinen()) : "";
  return p || `<div class="bos-panel">Tahta boş. Bir kaynak açtığında buraya işlenecek.</div>`;
};

/* Anı defteri: Peri'nin notunun üstünde vakanın kısa hatırlatması (kisiler.json → ani_ozet; yalnız
   kovalamacadaki itirafın söylediği, o sahne her yolda oynar) ve altında oyuncunun kendi izi:
   kimi suçladı, hangi kararı verdi (kasa yok, 16 Kasım 2026). Suçlama motorun tohumundan
   (`_suclama_<vaka>` = "şüpheli:sonuç"); eski kayıtta yoksa o parça yazılmaz. */
const ANI_SUCLAMA = { dogru: "kanıt sağlam", zayif: "kanıt zayıf", yanlis: "masumdu" };
defterAni = function(){
  const tamamlanan = oyun.durum.tamamlanan;
  if(!tamamlanan.length)
    return `<div class="bos-panel">Defter henüz boş. Her vaka bittiğinde Peri o günü buraya yazacak.</div>`;
  let h = "";
  for(const vid of tamamlanan){
    const v = GAME.vakalar.find(x => x.id === vid);
    if(!v) continue;
    const kararId = oyun.durum.seeds["_karar_" + vid];
    const d = (v.decisions || []).find(x => x.id === kararId);
    const ozet = (KISILER.ani_ozet || {})[vid];
    const not = defterNotu(vid, kararId);
    const iz = [];
    const sc = String(oyun.durum.seeds["_suclama_" + vid] || "").split(":");
    const ky = v.kim_yapti;
    const sup = ky && ky.supheliler.find(x => x.id === sc[0]);
    if(sup && ANI_SUCLAMA[sc[1]]) iz.push(`Suçladığın: ${vnHtml(sup.ad)} · ${ANI_SUCLAMA[sc[1]]}`);
    if(d) iz.push(`Kararın: «${vnHtml(d.etiket)}»`);
    if(!ozet && !not && !iz.length) continue;
    h += `<div class="defter-kayit"><div class="v">${vnHtml(v.baslik)}</div>${
      ozet ? `<div class="ani-ozet">${vnHtml(ozet)}</div>` : ""}${
      iz.length ? `<div class="ani-iz">${iz.map(x => `<div>${x}</div>`).join("")}</div>` : ""}${
      not ? `<div class="n">${not}</div>` : ""}${
      paylasilabilir(vid) ? `<button class="buton ikincil paylas-dugme ani-paylas" onclick="paylasAc('${vid}')">Arkadaşına öner</button>` : ""}</div>`;
  }
  return h;
};


/* ---------- Paylaş: davet kartı (17 Ekim 2026, sahibinin onayı) ----------
   Yalnız BİTEN vaka paylaşılır; kart arkadaşı vakaya davet eder. Karta giren: oyunun adı, vaka no
   ve adı, kapak (gorseller.json → kapak), vaka girişinin ilk cümlesi (oyuncunun ilk sahnede duyduğu),
   bir soru ve bağlantı. Suçlu, suçlama sonucu, karar, kasa, Peri'nin notu karta GİRMEZ — arkadaş
   vakayı oynamadı (Nurcan). Puan, sayaç, "3/3" yok — oyun not vermez. Anı karşılaştırması
   (bitirmiş arkadaşa kilitli kart) ve davet kodu Android aşamasında. */
const PAYLAS_URL = "https://barbarosgursu-sudo.github.io/paravan/yeni/";
const PAYLAS_SORU = "Sen olsan ne yapardın?";
function paylasilabilir(vid){
  return oyun.durum.tamamlanan.includes(vid) && !!((YENI_GORSEL.kapak || {})[vid]);
}
/* Girişin ilk cümlesi; çok kısaysa (V1: "Kapıda … Rıza Reis.") bir sonrakiyle. */
function paylasCumle(v){
  const g = (v.giris || []).find(x => x.kosul === "varsayilan") || (v.giris || [])[0];
  const cumleler = String(g ? g.metin : "").match(/[^.!?]+[.!?]+/g) || [];
  let t = "";
  for(const c of cumleler){ t += (t ? " " : "") + c.trim(); if(t.length >= 60) break; }
  return t;
}
function paylasMetin(v){
  return `Paravan Dedektiflik · Vaka ${v.sira}: ${v.baslik}\n${paylasCumle(v)}\nBen bu dosyayı kapattım. ${PAYLAS_SORU}\n${PAYLAS_URL}`;
}
function paylasSar(c, metin, genislik){
  const satir = []; let s = "";
  for(const k of metin.split(/\s+/)){
    const dene = s ? s + " " + k : k;
    if(s && c.measureText(dene).width > genislik){ satir.push(s); s = k; } else s = dene;
  }
  if(s) satir.push(s);
  return satir;
}
function paylasYuvarlak(c, x, y, w, h, r){
  c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath();
}
/* 1080×1920 (hikâye boyu): üstte kapak, altta kâğıt kart — oyunun kendi renkleri ve yazıları. */
async function paylasKartCiz(v){
  const GECE = "#1d2a33", KAGIT = "#fff7e8", TRAMVAY = "#c8372d", W = 1080, H = 1920;
  const yaziYukle = Promise.all(["120px Shrikhand", "800 44px Nunito", "500 40px Nunito"].map(f => document.fonts.load(f)));
  try{ await Promise.race([yaziYukle, new Promise(r => setTimeout(r, 2500))]); }catch(e){}
  // Vakanın kendi kart görseli (gorseller.json → kart) varsa o; yoksa kapak (bir arka plan).
  const img = new Image(); img.src = GORSELLER[(YENI_GORSEL.kart || {})[v.id] || YENI_GORSEL.kapak[v.id]];
  try{ await img.decode(); }catch(e){}
  const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
  const c = cv.getContext("2d");
  c.fillStyle = GECE; c.fillRect(0, 0, W, H);
  if(img.naturalWidth){
    const o = Math.max(W / img.naturalWidth, H / img.naturalHeight), iw = img.naturalWidth * o, ih = img.naturalHeight * o;
    c.drawImage(img, (W - iw) / 2, (H - ih) / 2, iw, ih);
  }
  let g = c.createLinearGradient(0, 0, 0, 300);
  g.addColorStop(0, "rgba(29,42,51,.75)"); g.addColorStop(1, "rgba(29,42,51,0)");
  c.fillStyle = g; c.fillRect(0, 0, W, 300);
  // Alt şerit yalnız bağlantının okunması için koyulaşır; resmin geri kalanı açık kalır.
  g = c.createLinearGradient(0, H - 220, 0, H);
  g.addColorStop(0, "rgba(29,42,51,0)"); g.addColorStop(1, "rgba(29,42,51,.85)");
  c.fillStyle = g; c.fillRect(0, H - 220, W, 220);
  c.textBaseline = "alphabetic"; c.textAlign = "center";
  c.fillStyle = KAGIT; c.font = "800 34px Nunito, sans-serif";
  if("letterSpacing" in c) c.letterSpacing = "8px";
  c.fillText("PARAVAN DEDEKTİFLİK", W / 2, 110);
  if("letterSpacing" in c) c.letterSpacing = "0px";
  // Kart küçük: önce resim (sahibinin kararı, 17 Ekim 2026 — "ilk ilgiyi resim yaratır"). Kutuda yalnız vaka no,
  // vaka adı ve soru; girişin cümlesi paylaşım mesajının metninde (paylasMetin). Kutu ölçülür, sonra alta çizilir.
  const KX = 64, KW = W - 128, IC = KW - 96;
  let bp = 104;
  c.font = bp + "px Shrikhand, serif";
  while(bp > 64 && c.measureText(v.baslik).width > IC){ bp -= 8; c.font = bp + "px Shrikhand, serif"; }
  const baslik = paylasSar(c, v.baslik, IC);
  const kh = 40 + 30 + 14 + baslik.length * (bp + 8) + 10 + 48 + 40;
  const KY = H - 104 - kh;
  c.fillStyle = "rgba(0,0,0,.35)"; paylasYuvarlak(c, KX + 4, KY + 14, KW, kh, 32); c.fill();
  c.fillStyle = KAGIT; paylasYuvarlak(c, KX, KY, KW, kh, 32); c.fill();
  c.lineWidth = 8; c.strokeStyle = GECE; c.stroke();
  c.textAlign = "left"; const x = KX + 48;
  let y = KY + 40 + 26;
  c.fillStyle = TRAMVAY; c.font = "800 30px Nunito, sans-serif";
  if("letterSpacing" in c) c.letterSpacing = "6px";
  c.fillText(("VAKA " + v.sira).toLocaleUpperCase("tr"), x, y);
  if("letterSpacing" in c) c.letterSpacing = "0px";
  y += 4 + 14;
  c.fillStyle = GECE; c.font = bp + "px Shrikhand, serif";
  for(const s of baslik){ y += bp + 8; c.fillText(s, x, y - Math.round(bp * .18)); }
  y += 10 + 40;
  c.fillStyle = TRAMVAY; c.font = "800 46px Nunito, sans-serif"; c.fillText(PAYLAS_SORU, x, y);
  c.textAlign = "center"; c.fillStyle = KAGIT; c.font = "700 32px Nunito, sans-serif";
  c.fillText(PAYLAS_URL.replace(/^https:\/\//, "").replace(/\/$/, ""), W / 2, H - 46);
  return cv;
}
async function paylasAc(vid){
  const v = GAME.vakalar.find(x => x.id === vid);
  if(!v || !paylasilabilir(vid)) return;
  const d = document.createElement("div");
  d.className = "reklam-perde paylas-perde"; d.id = "paylasPerde";
  d.innerHTML = `<div class="reklam-kutu paylas-kutu"><div class="reklam-etiket">Arkadaşına öner</div>
    <div class="paylas-onizleme" id="paylasOnizleme">Kart hazırlanıyor…</div>
    <div class="paylas-bilgi">Kartta vakanın adı ve resmi var; giriş cümlesi mesajda. Kimi suçladığın, kararın ve sonu yok.</div>
    <button class="buton" id="paylasGonder" disabled>Paylaş</button>
    <a class="buton ikincil" id="paylasIndir" download="paravan_vaka${v.sira}.jpg" hidden>Görseli indir</a>
    <button class="buton ikincil" id="paylasKopyala">Bağlantıyı kopyala</button>
    <button class="buton ikincil" id="paylasKapat">Kapat</button></div>`;
  document.body.append(d);
  let url = null;
  const kapat = () => { if(url) URL.revokeObjectURL(url); d.remove(); };
  d.querySelector("#paylasKapat").addEventListener("click", kapat);
  const metin = paylasMetin(v);
  const kopyala = async btn => {
    let ok = false;
    try{ await navigator.clipboard.writeText(metin); ok = true; }catch(e){
      const t = document.createElement("textarea"); t.value = metin; document.body.append(t); t.select();
      try{ ok = document.execCommand("copy"); }catch(e2){} t.remove();
    }
    btn.textContent = ok ? "Kopyalandı ✓" : "Kopyalanamadı";
  };
  d.querySelector("#paylasKopyala").addEventListener("click", e => kopyala(e.currentTarget));
  // Kart ÖNCE hazırlanır: navigator.share yalnız dokunuşun hemen ardından çalışır (Safari), beklerse reddeder.
  const cv = await paylasKartCiz(v);
  const blob = await new Promise(r => cv.toBlob(r, "image/jpeg", 0.9));
  if(!document.body.contains(d)) return;
  const on = d.querySelector("#paylasOnizleme");
  if(!blob){ on.textContent = "Kart çizilemedi."; }
  else{
    url = URL.createObjectURL(blob);
    on.innerHTML = `<img src="${url}" alt="Paylaşım kartı: Vaka ${v.sira}, ${vnHtml(v.baslik)}">`;
    const indir = d.querySelector("#paylasIndir"); indir.href = url; indir.hidden = false;
  }
  const dosya = blob && new File([blob], `paravan_vaka${v.sira}.jpg`, { type: "image/jpeg" });
  const gonder = d.querySelector("#paylasGonder");
  const dosyali = dosya && navigator.canShare && navigator.canShare({ files: [dosya] });
  if(!navigator.share){ gonder.remove(); return; }    // masaüstü: indir + kopyala yeter
  gonder.disabled = false;
  gonder.addEventListener("click", async () => {
    try{
      await navigator.share(dosyali ? { files: [dosya], text: metin } : { title: "Paravan Dedektiflik", text: metin });
    }catch(e){
      if(e && e.name === "AbortError") return;       // oyuncu vazgeçti
      kopyala(d.querySelector("#paylasKopyala"));
    }
  });
}
