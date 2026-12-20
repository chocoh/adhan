// Calculs purs : horaires de prière, Qibla, calendrier hégirien. Aucun accès à la page.
(() => {
  const R = Math.PI / 180;
  const sin = d => Math.sin(d * R), cos = d => Math.cos(d * R), tan = d => Math.tan(d * R);
  const asin = x => Math.asin(x) / R, acos = x => Math.acos(x) / R, atan2 = (y, x) => Math.atan2(y, x) / R;
  const mod = (a, n) => ((a % n) + n) % n;
  const JOUR = 864e5;

  // fajr / isha : angles du soleil sous l'horizon. ishaMin : minutes fixes après Maghrib.
  const METHODES = {
    uoif: { nom: "Musulmans de France, ex-UOIF (12°)", fajr: 12, isha: 12 },
    mwl: { nom: "Ligue islamique mondiale (18° / 17°)", fajr: 18, isha: 17 },
    makkah: { nom: "Umm al-Qura, La Mecque", fajr: 18.5, ishaMin: 90 },
    egypte: { nom: "Autorité égyptienne (19,5° / 17,5°)", fajr: 19.5, isha: 17.5 },
    isna: { nom: "ISNA, Amérique du Nord (15°)", fajr: 15, isha: 15 },
    karachi: { nom: "Université de Karachi (18°)", fajr: 18, isha: 18 },
  };

  function soleil(jd) {
    const D = jd - 2451545;
    const g = mod(357.529 + 0.98560028 * D, 360);
    const q = mod(280.459 + 0.98564736 * D, 360);
    const L = mod(q + 1.915 * sin(g) + 0.02 * sin(2 * g), 360);
    const e = 23.439 - 0.00000036 * D;
    const ra = mod(atan2(cos(e) * sin(L), cos(L)) / 15, 24);
    return { decl: asin(sin(e) * sin(L)), eqt: mod(q / 15 - ra + 12, 24) - 12 };
  }

  // y, m (1-12), d : date civile du lieu. Renvoie des instants en ms (NaN si le soleil ne se lève pas).
  function horaires({ y, m, d }, { lat, lng }, { methode = "mwl", hanafi = false, ajust = {} } = {}) {
    const M = METHODES[methode] || METHODES.mwl;
    const base = Date.UTC(y, m - 1, d);
    const jd = base / JOUR + 2440587.5 - lng / 360;
    const midi = t => mod(12 - soleil(jd + t / 24).eqt, 24);
    const angle = (a, t, matin) => {
      const { decl } = soleil(jd + t / 24);
      const h = acos((-sin(a) - sin(decl) * sin(lat)) / (cos(decl) * cos(lat))) / 15;
      return midi(t) + (matin ? -h : h);
    };
    const asr = t => {
      const { decl } = soleil(jd + t / 24);
      return angle(-atan2(1, (hanafi ? 2 : 1) + tan(Math.abs(lat - decl))), t, false);
    };
    let h = { fajr: 5, sunrise: 6, dhuhr: 12, asr: 13, maghrib: 18, isha: 18 };
    for (let i = 0; i < 2; i++) {
      const ou = (v, secours) => (Number.isFinite(v) ? v : secours);
      h = {
        fajr: angle(M.fajr, ou(h.fajr, 5), true),
        sunrise: angle(0.833, ou(h.sunrise, 6), true),
        dhuhr: midi(h.dhuhr),
        asr: asr(ou(h.asr, 13)),
        maghrib: angle(0.833, ou(h.maghrib, 18), false),
        isha: M.ishaMin ? NaN : angle(M.isha, ou(h.isha, 18), false),
      };
    }
    // Hautes latitudes : Fajr et Isha bornés à une part de la nuit (angle / 60).
    const nuit = mod(h.sunrise - h.maghrib, 24);
    const pf = (M.fajr / 60) * nuit;
    if (!(h.sunrise - h.fajr <= pf)) h.fajr = h.sunrise - pf;
    if (M.ishaMin) {
      h.isha = h.maghrib + (hijri({ y, m, d }).m === 9 ? 120 : M.ishaMin) / 60;
    } else {
      const pi = (M.isha / 60) * nuit;
      if (!(h.isha - h.maghrib <= pi)) h.isha = h.maghrib + pi;
    }
    const out = {};
    for (const k in h) {
      out[k] = base + Math.round((h[k] - lng / 15) * 60 + (ajust[k] || 0)) * 6e4;
    }
    return out;
  }

  const KAABA = { lat: 21.422487, lng: 39.826206 };
  function qibla({ lat, lng }) {
    const dl = KAABA.lng - lng;
    const cap = mod(atan2(sin(dl), cos(lat) * tan(KAABA.lat) - sin(lat) * cos(dl)), 360);
    const c = sin(lat) * sin(KAABA.lat) + cos(lat) * cos(KAABA.lat) * cos(dl);
    return { cap, km: 6371 * Math.acos(Math.min(1, Math.max(-1, c))) };
  }

  const fmtH = new Intl.DateTimeFormat("en-u-ca-islamic-umalqura-nu-latn", {
    day: "numeric", month: "numeric", year: "numeric", timeZone: "UTC",
  });
  function hijri({ y, m, d }, decalage = 0) {
    const p = {};
    for (const x of fmtH.formatToParts(Date.UTC(y, m - 1, d + decalage, 12))) p[x.type] = parseInt(x.value, 10);
    return { y: p.year, m: p.month, d: p.day };
  }

  const plus = ({ y, m, d }, n) => {
    const t = new Date(Date.UTC(y, m - 1, d + n));
    return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate() };
  };
  const dateA = (ms, tz) => {
    const p = {};
    for (const x of new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(ms)) p[x.type] = +x.value;
    return { y: p.year, m: p.month, d: p.day };
  };

  globalThis.Calc = { METHODES, horaires, qibla, hijri, plus, dateA };
})();
