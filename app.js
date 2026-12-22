{
let pipDoc = null; // document de la fenêtre flottante, quand le lecteur compact y est
const $ = id => document.getElementById(id) || pipDoc?.getElementById(id);
// Dans Claude (artifact) : pas d'accès réseau externe ni de position, données intégrées.
const ARTEFACT = typeof window.claude?.use === "function";
let bureau = null, notifBureau = "absent", barre = "";
const { METHODES, horaires, qibla, hijri, plus, dateA } = Calc;
const NOMS = { fajr: "Fajr", sunrise: "Lever du soleil", dhuhr: "Dhuhr", asr: "Asr", maghrib: "Maghrib", isha: "Isha" };
const PRIERES = ["fajr", "dhuhr", "asr", "maghrib", "isha"];
const MOIS = ["Mouharram", "Safar", "Rabi al-awwal", "Rabi ath-thani", "Joumada al-oula", "Joumada ath-thania", "Rajab", "Chaabane", "Ramadan", "Chawwal", "Dhou al-qi'da", "Dhou al-hijja"];
const FETES = { "1-1": "Nouvel an hégirien", "1-10": "Achoura", "3-12": "Mawlid", "7-27": "Isra et Miraj", "9-1": "Début du Ramadan", "9-27": "Laylat al-Qadr (veille au soir)", "10-1": "Aïd al-Fitr", "12-9": "Jour d'Arafat", "12-10": "Aïd al-Adha" };
// nom, latitude, longitude, fuseau, méthode proposée
const VILLES = [
  ["Paris", 48.8566, 2.3522, "Europe/Paris", "uoif"], ["Lyon", 45.764, 4.8357, "Europe/Paris", "uoif"],
  ["Marseille", 43.2965, 5.3698, "Europe/Paris", "uoif"], ["Lille", 50.6292, 3.0573, "Europe/Paris", "uoif"],
  ["Toulouse", 43.6047, 1.4442, "Europe/Paris", "uoif"], ["Bordeaux", 44.8378, -0.5792, "Europe/Paris", "uoif"],
  ["Nantes", 47.2184, -1.5536, "Europe/Paris", "uoif"], ["Strasbourg", 48.5734, 7.7521, "Europe/Paris", "uoif"],
  ["Rouen", 49.4432, 1.0993, "Europe/Paris", "uoif"], ["Bruxelles", 50.8503, 4.3517, "Europe/Brussels", "mwl"],
  ["Londres", 51.5074, -0.1278, "Europe/London", "mwl"], ["Montréal", 45.5017, -73.5673, "America/Toronto", "isna"],
  ["New York", 40.7128, -74.006, "America/New_York", "isna"],
  ["Conakry", 9.6412, -13.5784, "Africa/Conakry", "mwl"], ["Kankan", 10.3854, -9.3057, "Africa/Conakry", "mwl"],
  ["Labé", 11.3182, -12.2833, "Africa/Conakry", "mwl"], ["Dakar", 14.7167, -17.4677, "Africa/Dakar", "mwl"],
  ["Bamako", 12.6392, -8.0029, "Africa/Bamako", "mwl"], ["Abidjan", 5.36, -4.0083, "Africa/Abidjan", "mwl"],
  ["Ouagadougou", 12.3714, -1.5197, "Africa/Ouagadougou", "mwl"], ["Niamey", 13.5116, 2.1254, "Africa/Niamey", "mwl"],
  ["Casablanca", 33.5731, -7.5898, "Africa/Casablanca", "mwl"], ["Alger", 36.7538, 3.0588, "Africa/Algiers", "mwl"],
  ["Tunis", 36.8065, 10.1815, "Africa/Tunis", "karachi"], ["Le Caire", 30.0444, 31.2357, "Africa/Cairo", "egypte"],
  ["Istanbul", 41.0082, 28.9784, "Europe/Istanbul", "mwl"], ["La Mecque", 21.4225, 39.8262, "Asia/Riyadh", "makkah"],
  ["Médine", 24.4672, 39.6111, "Asia/Riyadh", "makkah"], ["Dubaï", 25.2048, 55.2708, "Asia/Dubai", "mwl"],
];
const lieuDe = ([nom, lat, lng, tz]) => ({ nom, lat, lng, tz });

// --- Réglages enregistrés sur l'appareil
const defaut = { lieu: lieuDe(VILLES[0]), choisi: false, methode: "uoif", hanafi: false, ajust: {}, hAdj: 0, alertes: false, cloches: Object.fromEntries(PRIERES.map(p => [p, true])), volume: 80, veille: false, voix: "adhan-1", marque: null, taille: 1, recitateur: "ar.alafasy", cMode: "arfr", suhoor: 45, phon: true, sons: {}, derniere: 0 };
let S = { ...defaut };
try { S = { ...defaut, ...JSON.parse(localStorage.getItem("adhan") || "{}") }; } catch {}
const sauver = () => { try { localStorage.setItem("adhan", JSON.stringify(S)); } catch {} };

const heure = ms => Number.isFinite(ms) ? new Intl.DateTimeFormat("fr-FR", { timeZone: S.lieu.tz, hour: "2-digit", minute: "2-digit" }).format(ms) : "--:--";
const jourTxt = (j, o) => new Intl.DateTimeFormat("fr-FR", { timeZone: "UTC", ...o }).format(Date.UTC(j.y, j.m - 1, j.d, 12));
const semaine = j => new Date(Date.UTC(j.y, j.m - 1, j.d)).getUTCDay();
const calc = j => horaires(j, S.lieu, S);
const hTxt = j => { const h = hijri(j, S.hAdj); return `${h.d} ${MOIS[h.m - 1]} ${h.y}`; };

let decal = 0, vue = "prieres";

// --- Prières
function situation(now) {
  const j = dateA(now, S.lieu.tz), t = calc(j), dem = calc(plus(j, 1));
  let periode = "isha", suivante = null;
  for (const k in NOMS) if (t[k] <= now) periode = k;
  if (now < t.fajr) periode = "isha";
  for (const k of PRIERES) if (t[k] > now) { suivante = { k, ms: t[k], jour: 0 }; break; }
  // Isha peut tomber après minuit l'été : elle appartient alors au jour précédent.
  const hier = calc(plus(j, -1));
  if (hier.isha > now) { suivante = { k: "isha", ms: hier.isha, jour: -1 }; periode = "maghrib"; }
  if (!suivante) suivante = { k: "fajr", ms: dem.fajr, jour: 1 };
  return { j, t, hier, periode, suivante };
}

const CLOCHE = { true: '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 21h4"/>', false: '<path d="M6 16V11a6 6 0 0 1 9.5-4.9M18 11v5l1.5 2H8M10 21h4M4 4l16 16"/>' };
const NUIT = { tiers: "Dernier tiers de la nuit", suhoor: "Réveil du suhûr" };
// Heure du réveil du suhûr pour la nuit qui finit au Fajr du jour j, ou null hors Ramadan.
const suhoorDe = j => S.suhoor > 0 && hijri(j, S.hAdj).m === 9 ? calc(j).fajr - S.suhoor * 6e4 : null;
const nomDe = k => NOMS[k] || NUIT[k];
function nuit(j) {
  const m = calc(j).maghrib, f = calc(plus(j, 1)).fajr, d = f - m;
  return { milieu: m + d / 2, tiers: f - d / 3, fajr: f };
}
function dessinerListe(s) {
  const j = plus(s.j, decal), t = calc(j);
  $("jTitre").textContent = decal === 0 ? "Aujourd'hui" : decal === 1 ? "Demain" : decal === -1 ? "Hier" : jourTxt(j, { weekday: "long", day: "numeric", month: "long" });
  $("liste").innerHTML = Object.keys(NOMS).map(k => {
    const suiv = decal === s.suivante.jour && k === s.suivante.k, on = S.cloches[k];
    return `<li class="${suiv ? "suiv" : ""} ${k === "sunrise" ? "lever" : ""}"><span>${NOMS[k]}${k === "dhuhr" && semaine(j) === 5 ? "<small>Vendredi : Joumou'a à la mosquée</small>" : ""}</span><time>${heure(t[k])}</time>${k === "sunrise" ? "<i></i>" : `<button class="cloche" type="button" data-k="${k}" aria-pressed="${on}" aria-label="Adhan ${NOMS[k]}"><svg viewBox="0 0 24 24">${CLOCHE[on]}</svg></button>`}</li>`;
  }).join("") + (() => {
    // La nuit va du Maghrib de ce jour au Fajr du lendemain.
    const n = nuit(j), on = !!S.cloches.tiers;
    const su = suhoorDe(plus(j, 1));
    return `<li class="lever"><span>Milieu de la nuit</span><time>${heure(n.milieu)}</time><i></i></li><li class="nuit"><span>Dernier tiers de la nuit<small>Jusqu'au Fajr à ${heure(n.fajr)}</small></span><time>${heure(n.tiers)}</time><button class="cloche" type="button" data-k="tiers" aria-pressed="${on}" aria-label="Alerte du dernier tiers de la nuit"><svg viewBox="0 0 24 24">${CLOCHE[on]}</svg></button></li>${su ? `<li class="lever"><span>Réveil du suhûr<small>Ramadan : manger avant le Fajr à ${heure(n.fajr)}</small></span><time>${heure(su)}</time><i></i></li>` : ""}`;
  })();
  $("methodeInfo").textContent = METHODES[S.methode].nom;
}

const hasard = i => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };
function dessinerScene(s, now) {
  const { t, periode } = s;
  const jour = now >= t.sunrise && now < t.maghrib;
  const f = jour ? (now - t.sunrise) / (t.maghrib - t.sunrise) : 0.78;
  const x = 40 + 320 * f, y = 205 - 150 * Math.sin(Math.PI * f);
  const etoiles = ["isha", "fajr"].includes(periode) ? Array.from({ length: 34 }, (_, i) => `<circle cx="${hasard(i) * 400}" cy="${hasard(i + 50) * 170}" r="${0.6 + (i % 3) * 0.45}" fill="#fff" opacity="${0.5 + (i % 4) * 0.12}"/>`).join("") : "";
  const astre = jour ? `<circle cx="${x}" cy="${y}" r="17" fill="#fff3c9"/>` : periode === "maghrib" ? "" : `<path d="M${x} ${y - 16}a16 16 0 1 0 15 21 13 13 0 0 1-15-21z" fill="#f4efd8"/>`;
  // Mosquée de terre, style soudano-sahélien
  const tour = (cx, l, h) => {
    const y0 = 262 - h, g = cx - l / 2;
    let o = `<path d="M${g - 4} 262L${g + 2} ${y0 + 12}Q${cx} ${y0 - 34} ${g + l - 2} ${y0 + 12}L${g + l + 4} 262z" fill="var(--mur)"/><path d="M${cx + l * 0.16} 262L${cx + l * 0.14} ${y0 - 6}Q${g + l - 4} ${y0 - 2} ${g + l - 2} ${y0 + 12}L${g + l + 4} 262z" fill="var(--ombre)"/><path d="M${cx} ${y0 - 11}v-12" stroke="var(--mur)" stroke-width="2.5"/><ellipse cx="${cx}" cy="${y0 - 25}" rx="3.4" ry="4.6" fill="#fbf4e6"/>`;
    for (let yy = y0 + 24; yy < 225; yy += 22) for (const p of [0.2, 0.5, 0.8]) o += `<path d="M${g + l * p} ${yy}h7" stroke="var(--ombre)" stroke-width="3" stroke-linecap="round"/>`;
    return o;
  };
  let mur = `<path d="M52 262V204h296v58z" fill="var(--mur)"/>`;
  for (let i = 0; i < 12; i++) { const a = 60 + i * 25.4; mur += `<path d="M${a - 7} 206Q${a} 178 ${a + 7} 206V262H${a - 7}z" fill="var(--mur)"/><path d="M${a + 2} 262V190Q${a + 6} 196 ${a + 7} 206V262z" fill="var(--ombre)"/>`; }
  $("scene").innerHTML = `${etoiles}${astre}<path d="M0 246Q110 222 220 240T400 232V262H0z" fill="var(--ombre)" opacity=".55"/>${mur}${tour(110, 44, 98)}${tour(290, 44, 98)}${tour(200, 58, 134)}<path d="M189 262V238Q200 222 211 238V262z" fill="var(--ombre)"/><path d="M0 254Q200 247 400 254V262H0z" fill="var(--ombre)"/>`;
}

let cle = "";
function tick(now = Date.now()) {
  const s = situation(now), n = s.suivante;
  $("ciel").dataset.p = s.periode;
  $("pNom").textContent = NOMS[n.k];
  $("pHeure").textContent = heure(n.ms);
  const mn = Math.ceil((n.ms - now) / 6e4), h = Math.floor(mn / 60);
  $("pReste").textContent = mn <= 1 ? "dans moins d'une minute" : `dans ${h ? `${h} h ${String(mn % 60).padStart(2, "0")}` : `${mn} min`}`;
  $("kNom").textContent = NOMS[n.k]; $("kHeure").textContent = heure(n.ms); $("kReste").textContent = $("pReste").textContent;
  const c = [s.j.d, s.j.m, n.k, decal, Math.floor(now / 3e5)].join();
  if (c !== cle) {
    cle = c;
    $("lieu").textContent = S.lieu.nom;
    $("dates").replaceChildren(jourTxt(s.j, { weekday: "long", day: "numeric", month: "long" }), document.createElement("br"), hTxt(s.j));
    dessinerListe(s); dessinerScene(s, now);
  }
  verifier(s, now);
}
const rafraichir = () => { cle = ""; tick(); if (vue === "calendrier") calendrier(); if (vue === "qibla") dessinerQibla(); };

// --- Adhan : son, notification, écran
let ctx, source, gain, verrou;
const audio = () => {
  ctx ||= new AudioContext();
  if (ctx.state !== "running") ctx.resume().catch(() => {});
  return ctx;
};
const base = () => new Promise((ok, ko) => {
  const r = indexedDB.open("adhan", 1);
  r.onupgradeneeded = () => r.result.createObjectStore("sons");
  r.onsuccess = () => ok(r.result); r.onerror = () => ko(r.error);
});
async function enBase(mode, fn) {
  const db = await base();
  try {
    return await new Promise((ok, ko) => { const tx = db.transaction("sons", mode), r = fn(tx.objectStore("sons")); tx.oncomplete = () => ok(r.result); tx.onerror = tx.onabort = () => ko(tx.error); });
  } finally { db.close(); }
}
// Son neutre par défaut : trois notes douces, répétées.
async function carillon() {
  const c = new OfflineAudioContext(1, 44100 * 14, 44100);
  for (let r = 0; r < 3; r++) [293.66, 369.99, 440].forEach((f, i) => [1, 2, 3].forEach(p => {
    const o = c.createOscillator(), g = c.createGain(), t = r * 4.4 + i * 0.75;
    o.frequency.value = f * p;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.28 / p ** 2, t + 0.03); g.gain.exponentialRampToValueAtTime(0.0005, t + 3.2);
    o.connect(g).connect(c.destination); o.start(t); o.stop(t + 3.3);
  }));
  return c.startRendering();
}
let demande = 0;
function arreter() {
  demande++;
  if (source) { source.onended = null; source.stop(); source = null; }
  $("sonne").hidden = true;
}
async function jouer(k) {
  arreter();
  const moi = demande, c = audio();
  let buf;
  if (k === "tiers" || k === "suhoor") buf = await carillon();
  else try {
    const f = (k === "fajr" && await enBase("readonly", s => s.get("fajr"))) || await enBase("readonly", s => s.get("adhan"));
    if (f) buf = await c.decodeAudioData(f);
  } catch (e) { console.warn("Son illisible, carillon utilisé", e); }
  if (!buf && S.voix !== "carillon") {
    try { buf = await c.decodeAudioData(await (await fetch(`sons/${S.voix}.mp3`)).arrayBuffer()); }
    catch (e) { console.warn("Adhan indisponible, carillon utilisé", e); }
  }
  buf ||= await carillon();
  if (moi !== demande) return;
  gain = c.createGain(); gain.gain.value = S.volume / 100;
  source = c.createBufferSource(); source.buffer = buf;
  source.connect(gain).connect(c.destination);
  source.onended = arreter; source.start();
}
function sonner(k, ms) {
  voix.pause();
  jouer(k);
  $("sNom").textContent = `${nomDe(k)}, il est ${heure(ms)}`;
  const titre = k === "tiers" ? "Le dernier tiers de la nuit commence" : k === "suhoor" ? "Réveille-toi pour le suhûr" : `C'est l'heure de ${NOMS[k]}`;
  $("sonne").hidden = false;
  if (bureau?.notification) bureau.notification.show({ body: `${titre} : ${heure(ms)}, ${S.lieu.nom}` }).catch(e => console.warn(e));
  else if ("Notification" in window && Notification.permission === "granted")
    navigator.serviceWorker?.ready.then(r => r.showNotification(titre, { body: `${heure(ms)}, ${S.lieu.nom}`, icon: "icon-192.png", tag: "adhan" })).catch(e => console.warn(e));
}
// Fenêtre de 3 min : les minuteries sont ralenties quand l'onglet est en arrière-plan.
function verifier(s, now) {
  if (!S.alertes) return;
  // Dernier tiers de la nuit d'hier soir (il tombe après minuit).
  const ti = nuit(plus(s.j, -1)).tiers;
  if (ti <= now && now - ti < 18e4 && ti > S.derniere) { S.derniere = ti; sauver(); if (S.cloches.tiers) sonner("tiers", ti); }
  const su = suhoorDe(s.j);
  if (su && su <= now && now - su < 18e4 && su > (S.dSuhoor || 0)) { S.dSuhoor = su; sauver(); sonner("suhoor", su); }
  for (const t of [s.hier, s.t]) for (const k of PRIERES) {
    const ms = t[k];
    if (ms <= now && now - ms < 18e4 && ms > S.derniere) {
      S.derniere = ms; sauver();
      if (S.cloches[k]) sonner(k, ms);
    }
  }
}
async function garderEcran() {
  try {
    if (S.veille && !document.hidden) { if (!verrou || verrou.released) verrou = await navigator.wakeLock?.request("screen"); }
    else if (!S.veille) { await verrou?.release(); verrou = null; }
  } catch (e) { console.warn(e); }
}
function etatAlertes() {
  const n = bureau?.notification ? notifBureau : "Notification" in window ? Notification.permission : "absent";
  $("activer").textContent = S.alertes ? "Couper les alertes" : "Activer les alertes";
  $("etat").textContent = !S.alertes ? "Les alertes sont coupées." : n === "granted" ? "Son et notifications activés." : n === "denied" ? (bureau ? "Son activé. Les notifications sont refusées : change-le dans le menu Adhan, Permissions." : "Son activé. Les notifications sont bloquées dans les réglages du navigateur.") : n === "absent" ? "Son activé. Sur iPhone, ajoute l'app à l'écran d'accueil pour avoir aussi les notifications." : "Son activé, sans notifications.";
  $("nomAdhan").textContent = S.sons.adhan || "Voix choisie ci-dessus";
  for (const k of ["adhan", "fajr"]) document.querySelector(`[data-retirer=${k}]`).hidden = !S.sons[k];
  $("nomFajr").textContent = S.sons.fajr || "Comme l'adhan";
  const muet = S.alertes && ctx?.state !== "running", a = $("alerte");
  a.hidden = S.choisi && S.alertes && !muet;
  a.replaceChildren();
  const ligne = (txt, ...btns) => { const p = document.createElement("p"); p.textContent = txt; a.append(p, ...btns.map(([nom, fn]) => { const b = document.createElement("button"); b.type = "button"; b.textContent = nom; b.onclick = fn; return b; })); };
  if (!S.choisi) ligne(`Horaires de ${S.lieu.nom}. C'est bien ta ville ?`, ["Oui", () => maj({ choisi: true })], ["Changer", () => aller("reglages")]);
  else if (!S.alertes) ligne("L'adhan ne sonne pas encore.", ["Activer les alertes", basculer]);
  else if (muet) ligne("Le navigateur a mis le son en pause.", ["Réactiver le son", () => audio()]);
  // Le navigateur bloque le son tant qu'on n'a pas cliqué : un grand écran le demande dès l'ouverture.
  $("deverrou").hidden = !(S.choisi && S.alertes && muet);
}
async function basculer() {
  S.alertes = !S.alertes;
  S.derniere = Date.now(); sauver();
  if (S.alertes) {
    audio().onstatechange = etatAlertes;
    if (bureau) await demanderBureau();
    else if ("Notification" in window && Notification.permission === "default") await Notification.requestPermission();
  } else arreter();
  etatAlertes();
}
// Le moindre clic ou touche débloque le son après une réouverture.
function debloquer() {
  if (!S.alertes) return;
  const c = audio(); c.onstatechange = etatAlertes;
  try { const s = c.createBufferSource(); s.buffer = c.createBuffer(1, 1, 22050); s.connect(c.destination); s.start(); } catch {}
  setTimeout(etatAlertes, 300);
}
addEventListener("pointerdown", debloquer, true);
addEventListener("keydown", debloquer, true);

async function importer(k, input) {
  const f = input.files[0]; input.value = "";
  if (!f) return;
  try {
    const brut = await f.arrayBuffer();
    await audio().decodeAudioData(brut.slice(0));
    await enBase("readwrite", s => s.put(brut, k));
    S.sons = { ...S.sons, [k]: f.name }; sauver(); etatAlertes();
  } catch (e) { console.warn(e); $("etat").textContent = "Ce fichier audio n'a pas pu être lu. Essaie un MP3 ou un M4A."; }
}

// --- Qibla
let cap = null, aligne = false;
function dessinerQibla() {
  const q = qibla(S.lieu), b = $("boussole");
  const ecart = cap === null ? null : ((q.cap - cap + 540) % 360) - 180;
  const ok = ecart !== null && Math.abs(ecart) < 5;
  if (ok && !aligne) navigator.vibrate?.(60);
  aligne = ok;
  let g = "";
  for (let a = 0; a < 360; a += 10) g += `<path d="M0-132V${a % 90 ? -125 : -118}" transform="rotate(${a})" stroke="var(--doux)" stroke-width="${a % 90 ? 1.5 : 3}"/>`;
  [["N", 0], ["E", 90], ["S", 180], ["O", 270]].forEach(([l, a]) => { g += `<text transform="rotate(${a}) translate(0-98) rotate(${(cap || 0) - a})" text-anchor="middle" dominant-baseline="central" font-size="19" font-weight="600" fill="var(--ink)">${l}</text>`; });
  const coul = ok ? "var(--indigo)" : "var(--argile)";
  b.innerHTML = `<circle r="140" fill="var(--actif)"/><g transform="rotate(${-(cap || 0)})">${g}<g transform="rotate(${q.cap})"><path d="M0-78L13 8 0 0-13 8z" fill="${coul}"/><path d="M-11-146h22v22h-22z" fill="#141414" stroke="var(--bg)" stroke-width="2"/><path d="M-11-140h22v4h-22z" fill="#e0b64a"/></g></g><circle r="5" fill="var(--bg)"/>${cap === null ? "" : '<path d="M0-152l-7-12h14z" fill="var(--ink)"/>'}`;
  $("qTexte").textContent = q.km < 2 ? "Tu es à La Mecque : tourne-toi vers la Kaaba." : ok ? "Tu es face à la Qibla" : ecart !== null ? `Tourne de ${Math.abs(Math.round(ecart))}° vers la ${ecart > 0 ? "droite" : "gauche"}` : `${Math.round(q.cap)}° depuis le nord, à ${Math.round(q.km).toLocaleString("fr-FR")} km`;
}
function orientation(e) {
  let c = null;
  if (Number.isFinite(e.webkitCompassHeading)) c = e.webkitCompassHeading;
  else if (e.absolute && e.alpha !== null) c = 360 - e.alpha + (screen.orientation?.angle || 0);
  if (c === null) return;
  cap = (c + 360) % 360;
  $("qActiver").hidden = true;
  if (vue === "qibla") requestAnimationFrame(dessinerQibla);
}
$("qActiver").onclick = async () => {
  const D = window.DeviceOrientationEvent;
  try { if (D?.requestPermission && await D.requestPermission() !== "granted") throw 0; }
  catch { $("qTexte").textContent = "La boussole a été refusée. Autorise les mouvements dans les réglages du navigateur."; return; }
  addEventListener("deviceorientationabsolute", orientation);
  addEventListener("deviceorientation", orientation);
  setTimeout(() => { if (cap === null) $("qTexte").textContent = `Pas de boussole sur cet appareil. Vise ${Math.round(qibla(S.lieu).cap)}° depuis le nord.`; }, 2000);
};

// --- Calendrier
let debutMois = null;
const premier = j => plus(j, 1 - hijri(j, S.hAdj).d);
function calendrier() {
  const auj = dateA(Date.now(), S.lieu.tz), id = j => `${j.y}-${j.m}-${j.d}`;
  debutMois = premier(debutMois || auj);
  const m0 = hijri(debutMois, S.hAdj), jours = [];
  for (let j = debutMois; hijri(j, S.hAdj).m === m0.m; j = plus(j, 1)) jours.push(j);
  $("mTitre").textContent = `${MOIS[m0.m - 1]} ${m0.y}`;
  $("grille").innerHTML = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"].map(x => `<b>${x}</b>`).join("") + jours.map((j, i) => `<div class="${id(j) === id(auj) ? "auj" : ""} ${FETES[`${m0.m}-${i + 1}`] ? "fete" : ""}"${i ? "" : ` style="grid-column:${(semaine(j) + 6) % 7 + 1}"`}>${i + 1}<small>${j.d === 1 || !i ? jourTxt(j, { day: "numeric", month: "numeric" }) : j.d}</small></div>`).join("");
  const l = [];
  for (let n = 0; n < 355; n++) { const j = plus(auj, n), h = hijri(j, S.hAdj), f = FETES[`${h.m}-${h.d}`]; if (f) l.push(`<li><span>${f}<small>${h.d} ${MOIS[h.m - 1]} ${h.y}</small></span><span>${jourTxt(j, { day: "numeric", month: "short", year: "numeric" })}<small>${n ? `dans ${n} j` : "aujourd'hui"}</small></span></li>`); }
  $("fetes").innerHTML = l.join("");
}
$("mMoins").onclick = () => { debutMois = plus(debutMois, -1); calendrier(); };
$("mPlus").onclick = () => { debutMois = plus(debutMois, 32); calendrier(); };

// --- Réglages
function reglages() {
  const i = VILLES.findIndex(v => v[0] === S.lieu.nom);
  $("ville").value = i; $("methode").value = S.methode; $("asr").value = +S.hanafi;
  $("voix").value = S.voix; $("volume").value = S.volume; $("veille").checked = S.veille; $("suhoor").value = S.suhoor;
  $("ajust").innerHTML = Object.keys(NOMS).map(k => `<div class="pas"><span>${NOMS[k]}</span><button data-a="${k}" data-n="-1" type="button" aria-label="${NOMS[k]}, une minute de moins">−</button><output>${signe(S.ajust[k])} min</output><button data-a="${k}" data-n="1" type="button" aria-label="${NOMS[k]}, une minute de plus">+</button></div>`).join("");
  $("hAdj").textContent = `${signe(S.hAdj)} j`;
}
const signe = n => (n > 0 ? "+" : n < 0 ? "−" : "") + Math.abs(n || 0);
const maj = p => { Object.assign(S, p); S.derniere = Date.now(); sauver(); reglages(); rafraichir(); etatAlertes(); if (barre) majBarre(true); };
$("ville").innerHTML = `<option value="-1" disabled>Autre lieu</option>` + VILLES.map((v, i) => `<option value="${i}">${v[0]}</option>`).join("");
$("methode").innerHTML = Object.entries(METHODES).map(([k, m]) => `<option value="${k}">${m.nom}</option>`).join("");
$("ville").onchange = e => { const v = VILLES[e.target.value]; $("geoInfo").textContent = ""; maj({ lieu: lieuDe(v), methode: v[4], choisi: true }); };
$("voix").onchange = e => { S.voix = e.target.value; sauver(); jouer("adhan"); $("sNom").textContent = "Écoute de l'adhan"; $("sonne").hidden = false; };
$("methode").onchange = e => maj({ methode: e.target.value });
$("asr").onchange = e => maj({ hanafi: e.target.value === "1" });
$("volume").oninput = e => { S.volume = +e.target.value; sauver(); if (source) gain.gain.value = S.volume / 100; };
$("suhoor").onchange = e => { S.suhoor = +e.target.value; sauver(); maj(); };
$("veille").onchange = e => { S.veille = e.target.checked; sauver(); garderEcran(); };
// Recherche de ville : coordonnées et fuseau horaire exacts (Open-Meteo, sans clé).
const METHODE_PAYS = { FR: "uoif", BE: "mwl", US: "isna", CA: "isna", EG: "egypte", SA: "makkah", PK: "karachi", TN: "karachi" };
let villesTrouvees = [], tempo, numero = 0;
$("cherche").oninput = e => {
  clearTimeout(tempo);
  const q = e.target.value.trim();
  if (q.length < 2) { $("resultats").replaceChildren(); return; }
  tempo = setTimeout(async () => {
    const moi = ++numero, ul = $("resultats");
    try {
      let liste;
      if (ARTEFACT) liste = await villesLocales(q);
      else {
        const r = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(q)}&count=8&language=fr`);
        liste = (await r.json()).results || [];
      }
      if (moi !== numero) return;
      villesTrouvees = liste.filter(v => v.timezone);
      if (!villesTrouvees.length) { const p = document.createElement("p"); p.className = "petit"; p.textContent = "Aucune ville trouvée."; ul.replaceChildren(p); return; }
      ul.replaceChildren(...villesTrouvees.map((v, i) => {
        const li = document.createElement("li"), b = document.createElement("button"), s = document.createElement("small");
        b.type = "button"; b.dataset.ville = i; b.textContent = v.name;
        s.textContent = [v.admin1, v.country].filter(Boolean).join(", ");
        b.append(s); li.append(b); return li;
      }));
    } catch { if (moi === numero) { const p = document.createElement("p"); p.className = "petit"; p.textContent = "Recherche impossible sans connexion. Choisis une ville proposée."; ul.replaceChildren(p); } }
  }, 350);
};
// Recherche hors ligne : villes proposées (noms français) puis GeoNames (plus de 15 000 habitants).
let baseVilles;
const pays = new Intl.DisplayNames(["fr"], { type: "region" });
const plat = t => t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, "");
async function villesLocales(q) {
  baseVilles ||= await (await fetch("villes.json")).json();
  const n = plat(q), out = [], vu = new Set();
  const ajoute = (name, cc, lat, lng, tz) => {
    const k = `${plat(name)}${Math.round(lat)}${Math.round(lng)}`;
    if (vu.has(k) || out.length >= 8) return;
    vu.add(k); out.push({ name, latitude: lat, longitude: lng, timezone: tz, country_code: cc, country: cc ? pays.of(cc) : "" });
  };
  for (const [nom, lat, lng, tz] of VILLES) if (plat(nom).startsWith(n)) ajoute(nom, "", lat, lng, tz);
  for (const debut of [true, false]) for (const [nom, cc, lat, lng, tz, , alt] of baseVilles.v) {
    const noms = [nom, ...(alt ? alt.split("|") : [])].map(plat);
    if (noms.some(x => debut ? x.startsWith(n) : x.includes(n))) ajoute(nom, cc, lat, lng, baseVilles.tz[tz]);
    if (out.length >= 8) return out;
  }
  return out;
}
$("resultats").onclick = e => {
  const b = e.target.closest("[data-ville]"); if (!b) return;
  const v = villesTrouvees[b.dataset.ville];
  $("cherche").value = ""; $("resultats").replaceChildren();
  maj({ lieu: { nom: v.name, lat: v.latitude, lng: v.longitude, tz: v.timezone }, methode: METHODE_PAYS[v.country_code] || "mwl", choisi: true });
  $("geoInfo").textContent = `${v.name} choisie, fuseau ${v.timezone}.`;
};
$("geo").onclick = () => {
  if (!navigator.geolocation) return void ($("geoInfo").textContent = "La position n'est pas disponible ici. Choisis une ville.");
  $("geoInfo").textContent = "Recherche de ta position…";
  navigator.geolocation.getCurrentPosition(({ coords: c }) => {
    maj({ lieu: { nom: "Ma position", lat: c.latitude, lng: c.longitude, tz: Intl.DateTimeFormat().resolvedOptions().timeZone }, choisi: true });
    $("geoInfo").textContent = "Position trouvée. Elle reste sur ton appareil.";
  }, () => { $("geoInfo").textContent = "Position refusée ou introuvable. Choisis une ville."; }, { timeout: 15000, maximumAge: 6e5 });
};
$("activer").onclick = basculer;
$("fAdhan").onchange = e => importer("adhan", e.target);
$("fFajr").onchange = e => importer("fajr", e.target);
$("stop").onclick = arreter;

document.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  const d = b.dataset;
  if (d.v) aller(d.v);
  if (d.k) { S.cloches = { ...S.cloches, [d.k]: !S.cloches[d.k] }; sauver(); rafraichir(); document.querySelector(`[data-k=${d.k}]`).focus(); }
  if (d.a) { const a = d.a, n = d.n; maj({ ajust: { ...S.ajust, [a]: Math.max(-60, Math.min(60, (S.ajust[a] || 0) + +n)) } }); document.querySelector(`[data-a=${a}][data-n="${n}"]`).focus(); }
  if (d.h) { debutMois = null; maj({ hAdj: Math.max(-2, Math.min(2, S.hAdj + +d.h)) }); }
  if (d.retirer) { const k = d.retirer; enBase("readwrite", s => s.delete(k)).catch(e => console.warn(e)); const sons = { ...S.sons }; delete sons[k]; S.sons = sons; sauver(); etatAlertes(); }
  if (d.test) { $("sNom").textContent = "Écoute de l'adhan"; jouer(d.test); $("sonne").hidden = false; }
});
// --- Coran : texte arabe (Tanzil, uthmani) + traduction de Hamidullah, via AlQuran Cloud.
const API = "https://api.alquran.cloud/v1";
const NOMS_FR = ["L'ouverture","La vache","La famille d'Imran","Les femmes","La table servie","Les bestiaux","Al-A'râf","Le butin","Le repentir","Jonas","Hûd","Joseph","Le tonnerre","Abraham","Al-Hijr","Les abeilles","Le voyage nocturne","La caverne","Marie","Tâ-Hâ","Les prophètes","Le pèlerinage","Les croyants","La lumière","Le discernement","Les poètes","Les fourmis","Le récit","L'araignée","Les Romains","Luqmân","La prosternation","Les coalisés","Saba","Le Créateur","Yâ-Sîn","Les rangés","Sâd","Les groupes","Le Pardonneur","Les versets détaillés","La consultation","L'ornement","La fumée","L'agenouillée","Al-Ahqâf","Muhammad","La victoire éclatante","Les appartements","Qâf","Qui éparpillent","At-Tûr","L'étoile","La lune","Le Tout Miséricordieux","L'événement","Le fer","La discussion","L'exode","L'éprouvée","Le rang","Le vendredi","Les hypocrites","La grande perte","Le divorce","L'interdiction","La royauté","La plume","Celle qui montre la vérité","Les voies d'ascension","Noé","Les djinns","L'enveloppé","Le revêtu d'un manteau","La résurrection","L'homme","Les envoyés","La nouvelle","Les anges qui arrachent les âmes","Il s'est renfrogné","L'obscurcissement","La rupture","Les fraudeurs","La déchirure","Les constellations","L'astre nocturne","Le Très-Haut","L'enveloppante","L'aube","La cité","Le soleil","La nuit","Le jour montant","Le réconfort","Le figuier","L'adhérence","La destinée","La preuve","La secousse","Les coursiers","Le fracas","La course aux richesses","Le temps","Les calomniateurs","L'éléphant","Quraych","L'ustensile","L'abondance","Les infidèles","Le secours","Les fibres","Le monothéisme pur","L'aube naissante","Les hommes"];
const esc = t => String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const urlSourate = n => ARTEFACT ? `coran/${n}.json` : `${API}/surah/${n}/editions/quran-uthmani,fr.hamidullah`;
async function json(url) {
  if (ARTEFACT) { const r = await fetch(url); if (!r.ok) throw new Error(`HTTP ${r.status}`); return (await r.json()).data; }
  const c = await caches.open("coran-1");
  let r = await c.match(url);
  if (!r) {
    r = await fetch(url);
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    await c.put(url, r.clone());
  }
  const d = await r.json();
  if (d.code !== 200) throw new Error("Réponse inattendue");
  return d.data;
}
let sourates = null, ouverte = 0;
const arNum = n => n.toLocaleString("ar-EG");
const sansMarques = t => t.replace(/[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\uFEFF]/g, "");
async function hors() {
  if (ARTEFACT) return new Set(Array.from({ length: 114 }, (_, i) => i + 1));
  const c = await caches.open("coran-1"), k = new Set((await c.keys()).map(r => r.url));
  return new Set(Array.from({ length: 114 }, (_, i) => i + 1).filter(n => k.has(urlSourate(n))));
}
async function coranListe() {
  $("cLecture").hidden = true; $("cListe").hidden = false;
  try { sourates ||= await json(ARTEFACT ? "coran/sourates.json" : `${API}/surah`); }
  catch { $("sourates").innerHTML = `<li class="petit">La liste des sourates n'a pas pu être chargée. Vérifie ta connexion.</li>`; return; }
  const dispo = await hors();
  const norm = t => sansMarques(t).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9\u0621-\u064A\u0671]/g, "").replace(/aa/g, "a").replace(/ee|ii/g, "i").replace(/oo|ou/g, "u");
  const q = norm($("cCherche").value.trim());
  $("sourates").innerHTML = sourates.filter(s => !q || String(s.number) === q || norm(NOMS_FR[s.number - 1]).includes(q) || norm(s.englishName).includes(q) || norm(s.name).includes(q)).map(s => `<li><button type="button" data-sourate="${s.number}"><span class="num">${s.number}</span><span>${esc(NOMS_FR[s.number - 1])}<small>${esc(s.englishName)} · ${s.numberOfAyahs} versets · ${s.revelationType === "Meccan" ? "mecquoise" : "médinoise"}${dispo.has(s.number) ? ' · <span class="lu">hors connexion</span>' : ""}</small></span><span class="ar" lang="ar">${esc(s.name.replace(/^سُورَةُ\s*/, ""))}</span></button></li>`).join("") || `<li class="petit">Aucune sourate trouvée.</li>`;
  $("cEtat").textContent = dispo.size === 114 ? "Tout le Coran est disponible sans internet." : `${dispo.size} sourate${dispo.size > 1 ? "s" : ""} sur 114 disponible${dispo.size > 1 ? "s" : ""} sans internet.`;
  $("cTout").hidden = dispo.size === 114;
  const m = S.marque, a = $("cReprendre");
  a.hidden = !m; a.replaceChildren();
  if (m) { const p = document.createElement("p"), b = document.createElement("button"); p.textContent = `Ton marque-page : ${NOMS_FR[m.s - 1]}, verset ${m.a}.`; b.type = "button"; b.textContent = "Reprendre la lecture"; b.onclick = () => lire(m.s, m.a); a.append(p, b); }
}
async function lire(n, verset) {
  ouverte = n;
  $("cListe").hidden = true; $("cLecture").hidden = false;
  $("cTitre").textContent = `${n}. ${NOMS_FR[n - 1]}`;
  $("cInfo").textContent = "Chargement…"; $("versets").replaceChildren();
  $("cPrec").hidden = n === 1; $("cSuiv").hidden = n === 114;
  (matchMedia("(min-width:860px)").matches ? document.querySelector("main") : window).scrollTo(0, 0);
  let d;
  try { d = await json(urlSourate(n)); }
  catch { if (ouverte === n) $("cInfo").textContent = "Cette sourate n'a pas pu être chargée. Vérifie ta connexion, ou télécharge tout le Coran quand tu es en ligne."; return; }
  if (ouverte !== n) return;
  const [ar, fr] = d;
  $("cInfo").textContent = `${ar.numberOfAyahs} versets · ${ar.revelationType === "Meccan" ? "mecquoise" : "médinoise"}`;
  const bismi = n !== 1 && n !== 9;
  let html = bismi ? `<div class="bismi"><p class="ar" lang="ar" dir="rtl">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</p><p class="fr">Au nom d'Allah, le Tout Miséricordieux, le Très Miséricordieux.</p></div>` : "";
  html += ar.ayahs.map((v, i) => {
    let t = v.text.replace(/^\uFEFF/, "");
    if (bismi && i === 0) { const m = t.split(" "); if (sansMarques(m[0]) === "بسم") t = m.slice(4).join(" "); }
    return `<div class="verset${S.marque?.s === n && S.marque?.a === i + 1 ? " marque" : ""}" id="v${i + 1}" data-v-num="${i + 1}" tabindex="0"><p class="ar" lang="ar" dir="rtl">${esc(t)} ﴿${arNum(i + 1)}﴾</p><p class="fr">${ECOUTE ? `<button class="ecoute" type="button" data-ecoute="${i + 1}" aria-label="Écouter le verset ${i + 1}"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></button>` : ""}<b>${i + 1}.</b>${esc(fr.ayahs[i].text)}</p></div>`;
  }).join("");
  $("versets").innerHTML = html;
  majLecteur();
  $("versets").style.setProperty("--t", S.taille);
  if (verset) {
    const aller = () => document.getElementById(`v${verset}`)?.scrollIntoView({ block: "start" });
    aller(); await document.fonts.ready; if (ouverte === n) aller();
  }
}
$("sourates").onclick = e => { const b = e.target.closest("[data-sourate]"); if (b) lire(+b.dataset.sourate); };
$("cCherche").oninput = () => coranListe();
$("cRetour").onclick = () => coranListe();
$("cPrec").onclick = () => lire(ouverte - 1);
$("cSuiv").onclick = () => lire(ouverte + 1);
const taille = d => { S.taille = Math.round(Math.max(0.8, Math.min(1.8, S.taille + d)) * 10) / 10; sauver(); $("versets").style.setProperty("--t", S.taille); };
$("cMoins").onclick = () => taille(-0.1);
$("cPlus").onclick = () => taille(0.1);
$("versets").onclick = e => {
  const ec = e.target.closest("[data-ecoute]");
  if (ec) { reciter(ouverte, +ec.dataset.ecoute); return; }
  const v = e.target.closest(".verset"); if (!v) return;
  const a = +v.dataset.vNum;
  document.querySelector(".verset.marque")?.classList.remove("marque");
  if (S.marque?.s === ouverte && S.marque?.a === a) S.marque = null;
  else { S.marque = { s: ouverte, a }; v.classList.add("marque"); }
  sauver();
};
$("cTout").onclick = async () => {
  const b = $("cTout"), e = $("cEtat"); b.disabled = true;
  try {
    const ed = [];
    for (const [nom, id] of [["du texte arabe", "quran-uthmani"], ["de la traduction", "fr.hamidullah"]]) {
      e.textContent = `Téléchargement ${nom} (${ed.length + 1} sur 2)…`;
      const r = await fetch(`${API}/quran/${id}`);
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      ed.push((await r.json()).data.surahs);
    }
    e.textContent = "Enregistrement sur l'appareil…";
    const c = await caches.open("coran-1");
    for (let n = 1; n <= 114; n++) {
      const d = ed.map(l => ({ ...l[n - 1], numberOfAyahs: l[n - 1].ayahs.length }));
      await c.put(urlSourate(n), new Response(JSON.stringify({ code: 200, data: d }), { headers: { "Content-Type": "application/json" } }));
    }
    await coranListe();
  } catch (x) {
    console.warn(x);
    await coranListe();
    e.textContent = "Le téléchargement n'a pas abouti. Réessaie avec une bonne connexion.";
  }
  b.disabled = false;
};

// --- Récitation audio, verset par verset (cdn.islamic.network, données AlQuran Cloud).
// Bloquée dans l'app Claude (pas de média externe) : elle marche dans la version web.
const ECOUTE = !ARTEFACT;
const RECITATEURS = [
  ["ar.alafasy", "Mishary Alafasy", 128], ["ar.husary", "Mahmoud Al-Hussary", 128], ["ar.minshawi", "Mohamed Al-Minshawi", 128],
  ["ar.abdulsamad", "Abdel Basset Abdessamad", 64], ["ar.abdurrahmaansudais", "Abderrahmane As-Soudaïs", 64],
  ["ar.saoodshuraym", "Saoud Ash-Shuraym", 64], ["ar.mahermuaiqly", "Maher Al-Muaiqly", 128], ["ar.shaatree", "Abou Bakr Ash-Shatri", 128],
];
const voix = new Audio(), suivant = new Audio();
voix.preload = suivant.preload = "auto";
let piste = null; // { s, a } ; a = 0 pour la basmala
const recit = () => RECITATEURS.find(x => x[0] === S.recitateur) || RECITATEURS[0];
const debut = s => sourates.slice(0, s - 1).reduce((t, x) => t + x.numberOfAyahs, 0);
// Mode : "ar" (arabe seul), "arfr" (arabe puis traduction), "fr" (traduction seule, lue par Youssouf Leclerc).
const urlVerset = (s, a, l) => { const [id, , b] = l === "fr" ? ["fr.leclerc", "", 128] : recit(); return `https://cdn.islamic.network/quran/audio/${b}/${id}/${a ? debut(s) + a : 1}.mp3`; };
const langue1 = () => S.cMode === "fr" ? "fr" : "ar";
const apres = ({ s, a, l }) => {
  if (l === "ar" && S.cMode === "arfr") return { s, a, l: "fr" };
  return a < sourates[s - 1].numberOfAyahs ? { s, a: a + 1, l: langue1() } : s < 114 ? { s: s + 1, a: s + 1 === 9 ? 1 : 0, l: langue1() } : null;
};
let douaEnCours = null; // { cat, i, titre } quand une invocation est en lecture
function jouerDoua(cat, i) {
  const x = ADHKAR[cat].l[i], meme = douaEnCours?.cat === cat && douaEnCours.i === i;
  if (meme && !voix.paused) return voix.pause();
  if (meme && voix.src) return void voix.play().catch(e => console.warn(e));
  piste = null; douaEnCours = { cat, i, titre: x.t };
  voix.src = `douas/${x.au}.mp3`;
  voix.play().catch(e => console.warn(e));
  if ("mediaSession" in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: x.t, artist: "Invocations", album: "Adhan", artwork: [{ src: "icon-512.png", sizes: "512x512", type: "image/png" }] });
  majLecteur();
}
// Mini-lecteur : reste en bas pendant qu'on navigue dans l'app.
function majMini() {
  majCompact();
  const actif = !!((piste || douaEnCours) && voix.getAttribute("src")), lit = actif && !voix.paused;
  const ici = (piste && vue === "coran" && !$("cLecture").hidden && ouverte === piste.s) || (douaEnCours && vue === "douas" && dCat === douaEnCours.cat);
  $("mini").hidden = !actif || !!ici;
  document.body.classList.toggle("avecMini", !$("mini").hidden);
  $("cReduire").hidden = !(piste && piste.s === ouverte);
  for (const b of document.querySelectorAll("[data-ecouter]")) {
    const on = douaEnCours?.cat === dCat && douaEnCours.i === +b.dataset.ecouter && lit;
    b.querySelector("span").textContent = on ? "Pause" : b.dataset.txt;
    b.querySelector("path").setAttribute("d", on ? "M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" : "M8 5.5v13l11-6.5z");
  }
  if (!actif) return;
  $("miniTitre").textContent = piste ? `${piste.s}. ${NOMS_FR[piste.s - 1]}` : douaEnCours.titre;
  $("miniSous").textContent = piste ? `${piste.a ? `Verset ${piste.a}` : "Basmala"} · ${piste.l === "fr" ? "Traduction" : recit()[1]}` : "Invocation";
  $("mIcone").setAttribute("d", lit ? "M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" : "M8 5.5v13l11-6.5z");
  $("mJouer").setAttribute("aria-label", lit ? "Pause" : "Lecture");
  $("mSuiv").hidden = !piste;
}
$("mJouer").onclick = () => voix.paused ? voix.play().catch(e => console.warn(e)) : voix.pause();
$("mSuiv").onclick = () => { const n = piste && apres({ ...piste, l: "fr" }); if (n) reciter(n.s, n.a); };
$("mFermer").onclick = () => { voix.pause(); voix.removeAttribute("src"); piste = douaEnCours = null; majLecteur(); };
$("mOuvrir").onclick = async () => {
  if (piste) { aller("coran"); await lire(piste.s); majLecteur(true); return; }
  const d = douaEnCours; dCat = d.cat; aller("douas");
  document.querySelector(`[data-ecouter="${d.i}"]`)?.closest(".dou").scrollIntoView({ block: "start" });
};
$("cReduire").onclick = () => coranListe();

async function reciter(s, a, l = langue1()) {
  douaEnCours = null;
  sourates ||= await json(ARTEFACT ? "coran/sourates.json" : `${API}/surah`);
  if (a === undefined) a = s === 1 || s === 9 ? 1 : 0;
  piste = { s, a, l };
  voix.src = urlVerset(s, a, l);
  voix.play().catch(e => { console.warn(e); $("cAudioInfo").textContent = "La récitation n'a pas pu démarrer. Vérifie ta connexion."; });
  const n = apres(piste); if (n) suivant.src = urlVerset(n.s, n.a, n.l);
  if ("mediaSession" in navigator) navigator.mediaSession.metadata = new MediaMetadata({ title: `${NOMS_FR[s - 1]}${a ? `, verset ${a}` : ""}`, artist: l === "fr" ? "Traduction : Youssouf Leclerc" : recit()[1], album: "Le Coran", artwork: [{ src: "icon-512.png", sizes: "512x512", type: "image/png" }] });
  if (ouverte !== s && vue === "coran" && !$("cLecture").hidden) await lire(s);
  majLecteur(true);
}
function majLecteur(suivre) {
  majMini();
  const lit = !voix.paused && piste;
  $("lecteur").hidden = !ECOUTE;
  $("cIcone").setAttribute("d", lit ? "M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" : "M8 5.5v13l11-6.5z");
  $("cJouerTxt").textContent = lit ? "Pause" : piste?.s === ouverte ? "Reprendre" : "Écouter la sourate";
  $("cAudioInfo").textContent = !ECOUTE ? "Pour écouter la récitation, ouvre la version web : chocoh.github.io/adhan" : piste && piste.s === ouverte ? `${piste.l === "fr" ? "Traduction (Youssouf Leclerc)" : recit()[1]} · ${piste.a ? `verset ${piste.a}` : "basmala"}${lit ? "" : " (en pause)"}` : "";
  document.querySelector(".verset.lit")?.classList.remove("lit");
  if (piste?.s !== ouverte) return;
  const v = document.getElementById(piste.a ? `v${piste.a}` : "x");
  const el = v || (piste.a === 0 ? document.querySelector(".bismi") : null);
  if (!el) return;
  if (v) v.classList.add("lit");
  if (suivre && lit) el.scrollIntoView({ block: el.offsetHeight > innerHeight * 0.6 ? "start" : "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
}
voix.onended = () => { const n = piste && apres(piste); n ? reciter(n.s, n.a, n.l) : (piste = douaEnCours = null, voix.removeAttribute("src"), majLecteur()); };
voix.onplay = voix.onpause = () => majLecteur();
voix.onerror = () => { if (voix.src) $("cAudioInfo").textContent = "Ce verset n'a pas pu être chargé. Vérifie ta connexion."; };
$("cJouer").onclick = () => {
  if (!voix.paused) return voix.pause();
  if (piste?.s === ouverte) return void voix.play().catch(e => console.warn(e));
  reciter(ouverte);
};
$("recitateur").innerHTML = RECITATEURS.map(([id, nom]) => `<option value="${id}">${nom}</option>`).join("");
$("recitateur").value = recit()[0];
$("cMode").value = S.cMode;
$("cMode").onchange = e => { S.cMode = e.target.value; sauver(); if (piste && !voix.paused) reciter(piste.s, piste.a); };
$("recitateur").onchange = e => { S.recitateur = e.target.value; sauver(); if (piste && !voix.paused) reciter(piste.s, piste.a); };
if ("mediaSession" in navigator) {
  const ms = navigator.mediaSession;
  ms.setActionHandler("play", () => voix.play());
  ms.setActionHandler("pause", () => voix.pause());
  ms.setActionHandler("nexttrack", () => { const n = piste && apres({ ...piste, l: "fr" }); if (n) reciter(n.s, n.a); });
  ms.setActionHandler("previoustrack", () => { if (piste && piste.a > 1) reciter(piste.s, piste.a - 1); });
}

// --- Invocations (adhkar.js) : compteur par jour et par catégorie.
let dCat = null;
const jourCle = () => new Date(Date.now()).toLocaleDateString("sv");
function douas() {
  if (S.douas?.j !== jourCle()) { S.douas = { j: jourCle(), c: {} }; sauver(); }
  if (!dCat) { const s = situation(), now = Date.now(); dCat = now >= s.t.fajr - 36e5 * 3 && now < s.t.fajr + 18e5 ? "reveil" : now >= s.t.isha + 36e5 * 1.5 || now < s.t.fajr - 36e5 * 3 ? "sommeil" : now >= s.t.dhuhr + 36e5 * 2 || now < s.t.fajr ? "soir" : "matin"; }
  const cat = ADHKAR[dCat], c = S.douas.c[dCat] ||= {};
  $("dOnglets").innerHTML = Object.entries(ADHKAR).map(([k, x]) => `<button type="button" role="tab" data-cat="${k}" aria-selected="${k === dCat}">${x.nom}</button>`).join("");
  $("dInfo").textContent = cat.info;
  $("dPhon").checked = S.phon; $("dCle").hidden = !S.phon;
  const faites = cat.l.filter((x, i) => (c[i] || 0) >= x.n).length;
  $("dProgres").innerHTML = `${faites} sur ${cat.l.length} faites aujourd'hui${faites ? ` · <button type="button" id="dZero" class="lien-txt">Recommencer</button>` : ""}`;
  $("dListe").style.setProperty("--t", S.taille);
  $("dListe").innerHTML = cat.l.map((x, i) => {
    const n = Math.min(c[i] || 0, x.n), fait = n >= x.n;
    return `<article class="dou${fait ? " fait" : ""}"><h3>${esc(x.t)}<small>${x.n > 1 ? `${x.n} fois` : "1 fois"}</small></h3>${x.ar ? `<p class="ar" lang="ar" dir="rtl">${esc(x.ar)}</p>` : ""}${x.ph && S.phon ? `<p class="ph" lang="ar-Latn">${esc(x.ph)}</p>` : ""}<p class="fr">${esc(x.fr)}</p><p class="src">${esc(x.src)}</p>${x.note ? `<p class="rem">${esc(x.note)}</p>` : ""}${x.au ? `<button type="button" class="ecouter" data-ecouter="${i}" data-txt="${esc(x.aut)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg><span>${esc(x.aut)}</span></button>` : ""}${x.sourate ? `<button type="button" class="lien" data-sourate-ouvre="${x.sourate}">${esc(x.sb)}</button>` : `<button type="button" class="compte" data-compte="${i}" aria-label="${esc(x.t)} : ${n} sur ${x.n}">${fait ? "✓ Fait" : x.n > 1 ? `${n} / ${x.n} · toucher pour compter` : "Marquer comme fait"}</button>`}</article>`;
  }).join("");
  majMini();
}
$("dPhon").onchange = e => { S.phon = e.target.checked; sauver(); douas(); };
$("v-douas").onclick = e => {
  const o = e.target.closest("[data-cat]");
  if (o) { dCat = o.dataset.cat; douas(); scrollTo(0, 0); return; }
  if (e.target.id === "dZero") { S.douas.c[dCat] = {}; sauver(); douas(); return; }
  const ec = e.target.closest("[data-ecouter]");
  if (ec) { jouerDoua(dCat, +ec.dataset.ecouter); return; }
  const so = e.target.closest("[data-sourate-ouvre]");
  if (so) { aller("coran"); lire(+so.dataset.sourateOuvre); return; }
  const b = e.target.closest("[data-compte]"); if (!b) return;
  const i = +b.dataset.compte, x = ADHKAR[dCat].l[i], c = S.douas.c[dCat];
  c[i] = (c[i] || 0) >= x.n ? 0 : (c[i] || 0) + 1; sauver();
  if (c[i] === x.n) navigator.vibrate?.(30);
  const y = b.getBoundingClientRect().top;
  douas();
  const nb = document.querySelector(`[data-compte="${i}"]`); nb.focus({ preventScroll: true });
  if (c[i] === x.n) { const suiv = document.querySelector(`[data-compte="${i + 1}"]`)?.closest(".dou"); if (suiv) suiv.scrollIntoView({ block: "start", behavior: "smooth" }); }
  else scrollBy(0, nb.getBoundingClientRect().top - y);
};

function aller(v) {
  vue = document.body.dataset.v = v;
  for (const x of document.querySelectorAll("main>section")) x.hidden = x.id !== `v-${v}`;
  for (const b of document.querySelectorAll("nav button")) b.dataset.v === v ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current");
  (matchMedia("(min-width:860px)").matches ? document.querySelector("main") : window).scrollTo(0, 0);
  if (v === "calendrier") { debutMois = null; calendrier(); }
  if (v === "qibla") dessinerQibla();
  if (v === "reglages") reglages();
  if (v === "coran") coranListe();
  if (v === "douas") douas();
  majMini();
}
$("lieu").onclick = () => aller("reglages");
$("jMoins").onclick = () => { decal--; rafraichir(); };
$("jPlus").onclick = () => { decal++; rafraichir(); };
document.addEventListener("visibilitychange", () => { if (!document.hidden) { tick(); garderEcran(); } });

aller("prieres"); reglages(); tick(); etatAlertes(); garderEcran();
setInterval(tick, 1000, undefined);
if (!ARTEFACT && "serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(e => console.warn(e));
if (ARTEFACT) { $("geo").hidden = true; window.claude.use("desktop").then(brancherBureau, e => console.warn(e)); }

// --- App de bureau Claude : icône, barre des menus, notifications du Mac.
async function brancherBureau(d) {
  if (!d) return;
  if (!d.window) {
    // Hors de la fenêtre de l'app : proposer de l'installer.
    const st = await d.install?.state().catch(() => "unavailable");
    const ouvrir = st === "installed" && d.install.open;
    if (st !== "available" && !ouvrir) return;
    const n = $("installer"), p = document.createElement("p"), b = document.createElement("button");
    p.textContent = ouvrir ? "Adhan est installée sur ton ordinateur." : "Installe Adhan comme une vraie app sur ton ordinateur : sa fenêtre, son icône, et la prochaine prière dans la barre des menus.";
    b.type = "button"; b.textContent = ouvrir ? "Ouvrir l'app" : "Installer l'app";
    b.onclick = () => d.install[ouvrir ? "open" : "request"]().then(x => { if (x === "installed" || x === "opened") n.hidden = true; }, e => console.warn(e));
    n.replaceChildren(p, b); n.hidden = false;
    return;
  }
  bureau = d;
  d.window.setOptions({ width: 1100, height: 760, minWidth: 300, minHeight: 120 }).catch(e => console.warn(e));
  const img = new Image();
  img.onload = () => { const c = document.createElement("canvas"); c.width = c.height = 256; c.getContext("2d").drawImage(img, 0, 0, 256, 256); d.app.dock.setIcon(c.toDataURL("image/png")).catch(e => console.warn(e)); };
  img.src = "icon-512.png";
  const st = await d.permissions.state().catch(() => ({}));
  notifBureau = st.notifications === "granted" ? "granted" : st.notifications === "denied" ? "denied" : "default";
  if (st["menu-bar"] === "granted") majBarre(true);
  etatAlertes();
}
// --- Mode compact : la fenêtre devient un petit lecteur (prochaine prière + lecture en cours).
// Il s'active aussi tout seul quand la fenêtre est très basse.
let tailleNormale = null;
// Fenêtre flottante (Chrome, Edge) : reste au-dessus de toutes les autres fenêtres.
async function flottant() {
  const pip = await documentPictureInPicture.requestWindow({ width: 400, height: 190 });
  // Un lancement avec une taille forcée (--window-size) l'impose aussi ici : on corrige.
  if (pip.outerHeight > 320) try { pip.resizeTo(400, 220); } catch (e) { console.warn(e); }
  for (const l of document.querySelectorAll('link[rel="stylesheet"]')) {
    const n = pip.document.createElement("link"); n.rel = "stylesheet"; n.href = l.href; pip.document.head.append(n);
  }
  pip.document.title = "Adhan";
  pip.document.documentElement.lang = "fr";
  pip.document.body.className = "compact";
  pipDoc = pip.document;
  $("epingler").hidden = true;
  pip.document.body.append($("compact"));
  pip.document.addEventListener("pointerdown", debloquer, true);
  majCompact(true);
  // Une seule fenêtre à l'écran : la grande se rétrécit et se cache juste sous la flottante,
  // et la suit si on la déplace.
  if (outerHeight > 300) tailleNormale = { width: outerWidth, height: outerHeight, x: screenX, y: screenY };
  const cacher = () => { try {
    if (outerWidth !== pip.outerWidth || outerHeight !== pip.outerHeight) resizeTo(pip.outerWidth, pip.outerHeight);
    if (screenX !== pip.screenX || screenY !== pip.screenY) moveTo(pip.screenX, pip.screenY);
  } catch {} };
  cacher(); const suivi = setInterval(cacher, 700);
  pipAgrandir = false;
  pip.addEventListener("pagehide", () => {
    clearInterval(suivi);
    document.body.insertBefore(pipDoc.getElementById("compact"), $("mini"));
    pipDoc = null; $("epingler").hidden = false;
    if (pipAgrandir) {
      document.body.classList.remove("forceCompact");
      const t = tailleNormale || { width: 1100, height: 760, x: (screen.availWidth - 1100) / 2, y: (screen.availHeight - 760) / 2 };
      try { resizeTo(t.width, t.height); moveTo(t.x, t.y); } catch {}
      focus();
    }
    majCompact();
  });
}
let pipAgrandir = false;
async function compacter(oui) {
  if (pipDoc && !oui) { pipAgrandir = true; pipDoc.defaultView.close(); return; }
  if (oui && !bureau?.window && "documentPictureInPicture" in window) {
    try { await flottant(); return; } catch (e) { console.warn(e); }
  }
  if (bureau?.window) {
    try {
      if (oui) { const b = await bureau.window.getBounds(); if (b.height > 300) tailleNormale = { width: b.width, height: b.height }; }
      await bureau.window.place(oui ? { anchor: "bottom_right", margin: 24, width: 380, height: 150 } : { anchor: "center", ...(tailleNormale || { width: 1100, height: 760 }) });
    } catch (e) { console.warn(e); }
  } else {
    // Navigateur : une fenêtre d'app (icône du bureau, app web) se laisse rétrécir ;
    // un onglet normal non, alors on affiche le lecteur compact dans la page.
    try {
      if (oui) {
        if (outerHeight > 300) tailleNormale = { width: outerWidth, height: outerHeight, x: screenX, y: screenY };
        resizeTo(400, 190); moveTo(screen.availWidth - 424, screen.availHeight - 214);
      } else if (tailleNormale) { resizeTo(tailleNormale.width, tailleNormale.height); moveTo(tailleNormale.x, tailleNormale.y); }
      else if (outerHeight < 400) { resizeTo(1100, 760); moveTo((screen.availWidth - 1100) / 2, (screen.availHeight - 760) / 2); }
    } catch (e) { console.warn(e); }
    document.body.classList.toggle("forceCompact", oui);
  }
  majCompact();
}
function majCompact() {
  const c = innerHeight < 300 || document.body.classList.contains("forceCompact");
  document.body.classList.toggle("compact", c && !pipDoc);
  if (!c && !pipDoc) return;
  const lit = !voix.paused, actif = (piste || douaEnCours) && voix.getAttribute("src");
  $("kLecture").hidden = !actif;
  if (actif) {
    $("kTitre").textContent = piste ? `${NOMS_FR[piste.s - 1]} · ${piste.a ? `v. ${piste.a}` : "basmala"}` : douaEnCours.titre;
    $("kIcone").setAttribute("d", lit ? "M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" : "M8 5.5v13l11-6.5z");
    $("kJouer").setAttribute("aria-label", lit ? "Pause" : "Lecture");
  }
}
addEventListener("resize", majCompact);
$("compacter").onclick = () => compacter(true);
$("agrandir").onclick = () => compacter(false);
// Bouton 📌 : met le lecteur dans une fenêtre flottante, toujours au-dessus.
$("epingler").hidden = !("documentPictureInPicture" in window) || !!bureau?.window;
$("epingler").onclick = async () => {
  try {
    await flottant();
  } catch (e) { console.warn(e); }
};
// Icône « Adhan Lecteur » du bureau : ouvre directement en lecteur compact.
if (new URLSearchParams(location.search).has("compact")) {
  document.body.classList.add("forceCompact"); majCompact();
  try { resizeTo(420, 200); moveTo(screen.availWidth - 444, screen.availHeight - 224); } catch {}
}
$("kJouer").onclick = () => voix.paused ? voix.play().catch(e => console.warn(e)) : voix.pause();
$("kStop").onclick = () => $("mFermer").click();
async function demanderBureau() {
  const st = await bureau.permissions.request(["notifications", "menu-bar"]).catch(e => (console.warn(e), {}));
  notifBureau = st.notifications === "granted" ? "granted" : st.notifications === "denied" ? "denied" : "default";
  if (st["menu-bar"] === "granted") majBarre(true);
}
// Prochaine prière dans la barre des menus. Avec elle, fermer la fenêtre la cache seulement : l'adhan continue.
function majBarre(force) {
  if (!bureau?.tray) return;
  const s = situation(Date.now()), t = `${NOMS[s.suivante.k]} ${heure(s.suivante.ms)}`;
  if (t === barre && !force) return;
  barre = t;
  bureau.tray.set({ title: t, toolTip: `Prochaine prière à ${S.lieu.nom}`, menu: [
    { label: `${S.lieu.nom} : ${t}`, enabled: false },
    { label: "Ouvrir Adhan", click: () => { bureau.window.show(); compacter(false); } },
    { label: "Lecteur compact", click: () => { bureau.window.show(); compacter(true); } },
    { label: "Arrêter l'adhan", click: () => arreter() },
  ] }).catch(e => { barre = ""; console.warn(e); });
}
setInterval(() => { if (barre) majBarre(); }, 15000);
}
