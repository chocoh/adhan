# Génère adhkar.js. Les versets viennent des fichiers coran/ (Tanzil + Hamidullah),
# les invocations prophétiques sont écrites ici avec leur source.
# Usage : python3 outils/adhkar.py   (depuis le dossier adhan)
import json, pathlib, re

RACINE = pathlib.Path(__file__).resolve().parent.parent

def verset(s, a, b=None):
    d = json.loads((RACINE / f"coran/{s}.json").read_text())["data"]
    b = b or a
    ar = " ".join(d[0]["ayahs"][i]["text"] for i in range(a - 1, b))
    fr = " ".join(d[1]["ayahs"][i]["text"] for i in range(a - 1, b))
    if a == 1 and s not in (1, 9):  # la basmala est en tête du 1er verset
        ar = re.sub(r"^\S+ \S+ \S+ \S+ ", "", ar, count=1)
    return ar, fr, f"Coran {s}:{a}" + (f"-{b}" if b != a else "")

def coran(titre, s, a, b=None, n=1, note=""):
    ar, fr, src = verset(s, a, b)
    return {"t": titre, "ar": ar, "fr": fr, "n": n, "src": src, "note": note}

def sourate(titre, s, n=3, note=""):
    d = json.loads((RACINE / f"coran/{s}.json").read_text())["data"]
    ar = " ".join(x["text"] for x in d[0]["ayahs"])
    ar = re.sub(r"^\S+ \S+ \S+ \S+ ", "", ar, count=1)
    fr = " ".join(x["text"] for x in d[1]["ayahs"])
    return {"t": titre, "ar": "بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ " + ar, "fr": fr, "n": n, "src": f"Coran, sourate {s}", "note": note}

def doua(titre, ar, fr, src, n=1, note=""):
    return {"t": titre, "ar": ar, "fr": fr, "n": n, "src": src, "note": note}

KURSI = coran("Ayat al-Kursi", 2, 255, note="Celui qui la récite le matin est protégé jusqu'au soir, et le soir jusqu'au matin (al-Hâkim, an-Nasâ'î).")
QULS = [
    sourate("Sourate al-Ikhlâs", 112, note="Les trois dernières sourates, trois fois matin et soir, suffisent contre toute chose (Abou Dawoud, at-Tirmidhî)."),
    sourate("Sourate al-Falaq", 113),
    sourate("Sourate an-Nâs", 114),
]
ISTIGHFAR = doua("Sayyid al-istighfâr (la meilleure demande de pardon)",
    "اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَٰهَ إِلَّا أَنْتَ، خَلَقْتَنِي وَأَنَا عَبْدُكَ، وَأَنَا عَلَىٰ عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ بِذَنْبِي، فَاغْفِرْ لِي، فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ",
    "Ô Allah, Tu es mon Seigneur, il n'y a de divinité que Toi. Tu m'as créé et je suis Ton serviteur. Je respecte mon engagement et ma promesse envers Toi autant que je le peux. Je cherche refuge auprès de Toi contre le mal que j'ai commis. Je reconnais Tes bienfaits envers moi et je reconnais mon péché : pardonne-moi, car nul ne pardonne les péchés à part Toi.",
    "al-Boukhârî", note="Celui qui la dit avec certitude le matin et meurt ce jour-là entre au Paradis ; de même le soir.")
BISMILLAH = doua("Protection contre tout mal",
    "بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ، وَهُوَ السَّمِيعُ الْعَلِيمُ",
    "Au nom d'Allah, avec le nom de qui rien ne peut nuire, ni sur terre ni dans le ciel, et Il est Celui qui entend tout et sait tout.",
    "Abou Dawoud, at-Tirmidhî", 3, "Rien ne lui nuira.")
RADITOU = doua("Satisfait d'Allah",
    "رَضِيتُ بِاللَّهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، وَبِمُحَمَّدٍ ﷺ نَبِيًّا",
    "Je suis satisfait d'Allah comme Seigneur, de l'islam comme religion et de Muhammad ﷺ comme prophète.",
    "Abou Dawoud, at-Tirmidhî", 3)
HASBI = doua("Allah me suffit",
    "حَسْبِيَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ، عَلَيْهِ تَوَكَّلْتُ، وَهُوَ رَبُّ الْعَرْشِ الْعَظِيمِ",
    "Allah me suffit, il n'y a de divinité que Lui. En Lui je place ma confiance, et Il est le Seigneur du Trône immense.",
    "Abou Dawoud", 7)
AFINI = doua("Pour la santé",
    "اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي فِي سَمْعِي، اللَّهُمَّ عَافِنِي فِي بَصَرِي، لَا إِلَٰهَ إِلَّا أَنْتَ",
    "Ô Allah, préserve mon corps. Ô Allah, préserve mon ouïe. Ô Allah, préserve ma vue. Il n'y a de divinité que Toi.",
    "Abou Dawoud", 3)
YAHAYY = doua("Ô Vivant, ô Subsistant",
    "يَا حَيُّ يَا قَيُّومُ، بِرَحْمَتِكَ أَسْتَغِيثُ، أَصْلِحْ لِي شَأْنِي كُلَّهُ، وَلَا تَكِلْنِي إِلَىٰ نَفْسِي طَرْفَةَ عَيْنٍ",
    "Ô Vivant, ô Subsistant, c'est Ta miséricorde que j'implore : arrange toutes mes affaires et ne me laisse pas à moi-même, ne serait-ce qu'un clin d'œil.",
    "an-Nasâ'î, al-Hâkim")
TAHLIL = doua("L'unicité d'Allah",
    "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ",
    "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose.",
    "al-Boukhârî, Mouslim", 10)
SUBHAN = doua("Gloire à Allah",
    "سُبْحَانَ اللَّهِ وَبِحَمْدِهِ",
    "Gloire et louange à Allah.",
    "Mouslim", 100, "Ses péchés sont effacés, seraient-ils comme l'écume de la mer (al-Boukhârî, Mouslim).")
SALAT = doua("Prière sur le Prophète ﷺ",
    "اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَىٰ نَبِيِّنَا مُحَمَّدٍ",
    "Ô Allah, prie sur notre Prophète Muhammad et accorde-lui la paix.",
    "at-Tabarânî", 10)
KALIMAT = doua("Refuge par les paroles parfaites d'Allah",
    "أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ",
    "Je cherche refuge auprès des paroles parfaites d'Allah contre le mal de ce qu'Il a créé.",
    "Mouslim", 3)

MATIN = [
    KURSI, *QULS,
    doua("Le matin, la royauté est à Allah",
        "أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ",
        "Nous voici au matin, et la royauté appartient à Allah. Louange à Allah. Il n'y a de divinité qu'Allah, Seul, sans associé ; à Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de ce jour et le bien de ce qui le suit, et je cherche refuge auprès de Toi contre le mal de ce jour et le mal de ce qui le suit. Seigneur, je cherche refuge auprès de Toi contre la paresse et les maux de la vieillesse. Seigneur, je cherche refuge auprès de Toi contre le châtiment du Feu et le châtiment de la tombe.",
        "Mouslim"),
    doua("Par Toi nous vivons",
        "اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ النُّشُورُ",
        "Ô Allah, c'est par Toi que nous arrivons au matin et par Toi que nous arrivons au soir, par Toi que nous vivons et par Toi que nous mourons, et c'est vers Toi la résurrection.",
        "at-Tirmidhî, Abou Dawoud"),
    ISTIGHFAR, BISMILLAH, RADITOU, HASBI, AFINI, YAHAYY, TAHLIL, SUBHAN, SALAT,
]
SOIR = [
    KURSI, coran("Les deux derniers versets d'al-Baqara", 2, 285, 286, note="Celui qui les récite la nuit, ils lui suffisent (al-Boukhârî, Mouslim)."), *QULS,
    doua("Le soir, la royauté est à Allah",
        "أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذِهِ اللَّيْلَةِ وَخَيْرَ مَا بَعْدَهَا، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذِهِ اللَّيْلَةِ وَشَرِّ مَا بَعْدَهَا، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ",
        "Nous voici au soir, et la royauté appartient à Allah. Louange à Allah. Il n'y a de divinité qu'Allah, Seul, sans associé ; à Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de cette nuit et le bien de ce qui la suit, et je cherche refuge auprès de Toi contre le mal de cette nuit et le mal de ce qui la suit. Seigneur, je cherche refuge auprès de Toi contre la paresse et les maux de la vieillesse. Seigneur, je cherche refuge auprès de Toi contre le châtiment du Feu et le châtiment de la tombe.",
        "Mouslim"),
    doua("Par Toi nous vivons",
        "اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيرُ",
        "Ô Allah, c'est par Toi que nous arrivons au soir et par Toi que nous arrivons au matin, par Toi que nous vivons et par Toi que nous mourons, et c'est vers Toi le retour.",
        "at-Tirmidhî, Abou Dawoud"),
    ISTIGHFAR, BISMILLAH, KALIMAT, RADITOU, HASBI, AFINI, YAHAYY, TAHLIL, SUBHAN, SALAT,
]
ENFANTS = [
    doua("Protéger ses enfants (le mauvais œil, le mal)",
        "أُعِيذُكُمَا بِكَلِمَاتِ اللَّهِ التَّامَّةِ، مِنْ كُلِّ شَيْطَانٍ وَهَامَّةٍ، وَمِنْ كُلِّ عَيْنٍ لَامَّةٍ",
        "Je vous place sous la protection des paroles parfaites d'Allah, contre tout diable, toute bête nuisible et tout œil envieux.",
        "al-Boukhârî", 1,
        "Le Prophète ﷺ le disait sur al-Hassan et al-Houssayn. Pour un garçon : أُعِيذُكَ (ou'îdhouka) ; une fille : أُعِيذُكِ (ou'îdhouki) ; plusieurs enfants : أُعِيذُكُمْ (ou'îdhoukoum)."),
    {**QULS[0], "note": "Tu peux réciter les trois dernières sourates, souffler dans tes mains et les passer sur l'enfant, comme le Prophète ﷺ le faisait sur lui-même avant de dormir (al-Boukhârî)."},
    QULS[1], QULS[2], KURSI,
    coran("Pour des enfants pieux", 3, 38, note="Invocation de Zacharie."),
    coran("Pour des enfants vertueux", 37, 100, note="Invocation d'Ibrahim."),
    coran("Pour la joie des yeux", 25, 74),
    coran("Pour que mes enfants prient", 14, 40, note="Invocation d'Ibrahim."),
    coran("Pour la réforme de ma descendance", 46, 15),
]
MAISON = [
    doua("En entrant à la maison",
        "بِسْمِ اللَّهِ وَلَجْنَا، وَبِسْمِ اللَّهِ خَرَجْنَا، وَعَلَىٰ رَبِّنَا تَوَكَّلْنَا",
        "Au nom d'Allah nous entrons, au nom d'Allah nous sortons, et en notre Seigneur nous plaçons notre confiance.",
        "Abou Dawoud", 1,
        "Puis on salue sa famille. Quand on mentionne Allah en entrant et en mangeant, le Diable dit : pas de logement ni de dîner pour vous ici (Mouslim)."),
    doua("En sortant de la maison",
        "بِسْمِ اللَّهِ، تَوَكَّلْتُ عَلَى اللَّهِ، وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ",
        "Au nom d'Allah, je place ma confiance en Allah, et il n'y a de force ni de puissance qu'en Allah.",
        "Abou Dawoud, at-Tirmidhî", 1,
        "Il lui est dit : tu es guidé, protégé et préservé, et le Diable s'écarte de lui."),
    {"t": "Réciter la sourate al-Baqara à la maison", "ar": "", "fr": "« Ne faites pas de vos maisons des tombeaux. Le Diable fuit la maison où l'on récite la sourate al-Baqara. »", "n": 1, "src": "Mouslim", "note": "Tu peux la lire ou la faire écouter depuis l'onglet Coran.", "sourate": 2},
    KURSI,
    coran("Les deux derniers versets d'al-Baqara", 2, 285, 286, note="Récités dans une maison trois nuits de suite, le Diable ne s'en approche pas (at-Tirmidhî, al-Hâkim)."),
    {**KALIMAT, "n": 1, "note": "En s'installant dans un lieu : rien ne lui nuira jusqu'à ce qu'il le quitte (Mouslim). À dire aussi chaque soir, trois fois."},
    doua("Le soir, en fermant les portes",
        "بِسْمِ اللَّهِ",
        "Au nom d'Allah.",
        "al-Boukhârî, Mouslim", 1,
        "Ferme les portes en mentionnant le nom d'Allah, car le Diable n'ouvre pas une porte fermée. Couvre aussi les récipients et éteins les feux avant de dormir."),
]

DONNEES = {
    "matin": {"nom": "Matin", "info": "Entre le Fajr et le lever du soleil, ou dans la matinée.", "l": MATIN},
    "soir": {"nom": "Soir", "info": "Entre l'Asr et le Maghrib, ou après le Maghrib.", "l": SOIR},
    "enfants": {"nom": "Enfants", "info": "Pour protéger tes enfants et prier pour eux.", "l": ENFANTS},
    "maison": {"nom": "Maison", "info": "Pour protéger la maison et ceux qui y vivent.", "l": MAISON},
}
(RACINE / "adhkar.js").write_text(
    "// Généré par outils/adhkar.py : ne pas modifier à la main.\n"
    "// Versets : Tanzil (texte uthmani) et traduction de M. Hamidullah.\n"
    "globalThis.ADHKAR = " + json.dumps(DONNEES, ensure_ascii=False, separators=(",", ":")) + ";\n")
print({k: len(v["l"]) for k, v in DONNEES.items()})
