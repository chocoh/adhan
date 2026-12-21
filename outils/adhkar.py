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
    {"t": "Réciter la sourate al-Baqara à la maison", "ar": "", "fr": "« Ne faites pas de vos maisons des tombeaux. Le Diable fuit la maison où l'on récite la sourate al-Baqara. »", "n": 1, "src": "Mouslim", "note": "Tu peux la lire ou la faire écouter depuis l'onglet Coran.", "sourate": 2, "sb": "Ouvrir la sourate al-Baqara"},
    KURSI,
    coran("Les deux derniers versets d'al-Baqara", 2, 285, 286, note="Récités dans une maison trois nuits de suite, le Diable ne s'en approche pas (at-Tirmidhî, al-Hâkim)."),
    {**KALIMAT, "n": 1, "note": "En s'installant dans un lieu : rien ne lui nuira jusqu'à ce qu'il le quitte (Mouslim). À dire aussi chaque soir, trois fois."},
    doua("Le soir, en fermant les portes",
        "بِسْمِ اللَّهِ",
        "Au nom d'Allah.",
        "al-Boukhârî, Mouslim", 1,
        "Ferme les portes en mentionnant le nom d'Allah, car le Diable n'ouvre pas une porte fermée. Couvre aussi les récipients et éteins les feux avant de dormir."),
]

SOMMEIL = [
    {**QULS[0], "note": "Joins tes mains, souffle dedans en récitant les trois sourates, puis passe-les sur ton corps en commençant par la tête et le visage. Trois fois (al-Boukhârî)."},
    QULS[1], QULS[2],
    {**KURSI, "note": "Un protecteur venant d'Allah veille sur toi et le Diable ne t'approche pas jusqu'au matin (al-Boukhârî)."},
    coran("Les deux derniers versets d'al-Baqara", 2, 285, 286, note="Celui qui les récite la nuit, ils lui suffisent (al-Boukhârî, Mouslim)."),
    doua("En s'allongeant",
        "بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي، وَبِكَ أَرْفَعُهُ، فَإِنْ أَمْسَكْتَ نَفْسِي فَارْحَمْهَا، وَإِنْ أَرْسَلْتَهَا فَاحْفَظْهَا بِمَا تَحْفَظُ بِهِ عِبَادَكَ الصَّالِحِينَ",
        "En Ton nom, mon Seigneur, je m'allonge, et par Toi je me relève. Si Tu reprends mon âme, fais-lui miséricorde ; si Tu la renvoies, protège-la comme Tu protèges Tes serviteurs vertueux.",
        "al-Boukhârî, Mouslim"),
    doua("Tu as créé mon âme",
        "اللَّهُمَّ إِنَّكَ خَلَقْتَ نَفْسِي وَأَنْتَ تَوَفَّاهَا، لَكَ مَمَاتُهَا وَمَحْيَاهَا، إِنْ أَحْيَيْتَهَا فَاحْفَظْهَا، وَإِنْ أَمَتَّهَا فَاغْفِرْ لَهَا، اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَافِيَةَ",
        "Ô Allah, c'est Toi qui as créé mon âme et c'est Toi qui la reprends. À Toi sa mort et sa vie. Si Tu la fais vivre, protège-la ; si Tu la fais mourir, pardonne-lui. Ô Allah, je Te demande la préservation.",
        "Mouslim"),
    doua("Préserve-moi de Ton châtiment",
        "اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ",
        "Ô Allah, préserve-moi de Ton châtiment le jour où Tu ressusciteras Tes serviteurs.",
        "Abou Dawoud, at-Tirmidhî", 3, "Le Prophète ﷺ posait sa main droite sous sa joue en le disant."),
    doua("En Ton nom je meurs et je vis",
        "بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا",
        "C'est en Ton nom, ô Allah, que je meurs et que je vis.",
        "al-Boukhârî"),
    doua("Tasbîh avant de dormir",
        "سُبْحَانَ اللَّهِ (٣٣)، الْحَمْدُ لِلَّهِ (٣٣)، اللَّهُ أَكْبَرُ (٣٤)",
        "Gloire à Allah (33 fois), louange à Allah (33 fois), Allah est le plus grand (34 fois).",
        "al-Boukhârî, Mouslim", 100, "Le Prophète ﷺ l'a conseillé à Fâtima et à Ali : c'est meilleur pour vous qu'un serviteur."),
    doua("Louange pour la nourriture et l'abri",
        "الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا، وَكَفَانَا، وَآوَانَا، فَكَمْ مِمَّنْ لَا كَافِيَ لَهُ وَلَا مُؤْوِيَ",
        "Louange à Allah qui nous a nourris et abreuvés, qui nous a suffi et nous a donné un abri. Combien n'ont personne pour leur suffire ni pour les abriter !",
        "Mouslim"),
    {"t": "Sourates as-Sajda et al-Moulk", "ar": "", "fr": "Le Prophète ﷺ ne s'endormait pas avant d'avoir récité « Alif Lâm Mîm, Tanzîl » (as-Sajda) et « Tabâraka » (al-Moulk).", "n": 1, "src": "at-Tirmidhî", "note": "La sourate al-Moulk intercède pour celui qui la récite (at-Tirmidhî).", "sourate": 67, "sb": "Ouvrir la sourate al-Moulk"},
    doua("Les dernières paroles avant de dormir",
        "اللَّهُمَّ أَسْلَمْتُ نَفْسِي إِلَيْكَ، وَفَوَّضْتُ أَمْرِي إِلَيْكَ، وَوَجَّهْتُ وَجْهِي إِلَيْكَ، وَأَلْجَأْتُ ظَهْرِي إِلَيْكَ، رَغْبَةً وَرَهْبَةً إِلَيْكَ، لَا مَلْجَأَ وَلَا مَنْجَا مِنْكَ إِلَّا إِلَيْكَ، آمَنْتُ بِكِتَابِكَ الَّذِي أَنْزَلْتَ، وَبِنَبِيِّكَ الَّذِي أَرْسَلْتَ",
        "Ô Allah, je Te soumets mon âme, je Te confie mes affaires, je tourne mon visage vers Toi et je m'appuie sur Toi, par désir de Toi et par crainte de Toi. Il n'y a de refuge ni de salut contre Toi qu'auprès de Toi. Je crois au Livre que Tu as révélé et au Prophète que Tu as envoyé.",
        "al-Boukhârî, Mouslim", 1,
        "Fais tes ablutions, couche-toi sur le côté droit, et que ce soient tes dernières paroles : si tu meurs cette nuit, tu meurs dans la fitra."),
]

REVEIL = [
    doua("En se réveillant",
        "الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا، وَإِلَيْهِ النُّشُورُ",
        "Louange à Allah qui nous a redonné la vie après nous avoir fait mourir, et c'est vers Lui la résurrection.",
        "al-Boukhârî, Mouslim"),
    doua("En se réveillant la nuit",
        "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، سُبْحَانَ اللَّهِ، وَالْحَمْدُ لِلَّهِ، وَلَا إِلَٰهَ إِلَّا اللَّهُ، وَاللَّهُ أَكْبَرُ، وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ الْعَلِيِّ الْعَظِيمِ، رَبِّ اغْفِرْ لِي",
        "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Gloire à Allah, louange à Allah, il n'y a de divinité qu'Allah, Allah est le plus grand, et il n'y a de force ni de puissance qu'en Allah, le Très-Haut, l'Immense. Seigneur, pardonne-moi.",
        "al-Boukhârî", 1,
        "Celui qui se réveille la nuit et dit cela, puis demande pardon, est pardonné ; s'il fait ses ablutions et prie, sa prière est acceptée."),
    doua("Pour la santé et le souffle rendus",
        "الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي، وَرَدَّ عَلَيَّ رُوحِي، وَأَذِنَ لِي بِذِكْرِهِ",
        "Louange à Allah qui a préservé mon corps, qui m'a rendu mon âme et qui m'a permis de L'invoquer.",
        "at-Tirmidhî"),
    coran("La fin de la sourate Âl 'Imrân", 3, 190, 200, note="Le Prophète ﷺ récitait ces versets en se réveillant la nuit, en regardant le ciel (al-Boukhârî, Mouslim)."),
]

PRIERE = [
    doua("Demande de pardon et salutation",
        "أَسْتَغْفِرُ اللَّهَ (٣)، اللَّهُمَّ أَنْتَ السَّلَامُ، وَمِنْكَ السَّلَامُ، تَبَارَكْتَ يَا ذَا الْجَلَالِ وَالْإِكْرَامِ",
        "Je demande pardon à Allah (3 fois). Ô Allah, Tu es la Paix et de Toi vient la paix. Béni sois-Tu, ô Toi qui possèdes la majesté et la générosité.",
        "Mouslim", 1, "Juste après le salâm."),
    doua("Nul ne retient ce que Tu donnes",
        "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، اللَّهُمَّ لَا مَانِعَ لِمَا أَعْطَيْتَ، وَلَا مُعْطِيَ لِمَا مَنَعْتَ، وَلَا يَنْفَعُ ذَا الْجَدِّ مِنْكَ الْجَدُّ",
        "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Ô Allah, nul ne peut retenir ce que Tu donnes, nul ne peut donner ce que Tu retiens, et la fortune du fortuné ne lui sert à rien auprès de Toi.",
        "al-Boukhârî, Mouslim"),
    doua("Nous n'adorons que Lui",
        "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ، وَلَا نَعْبُدُ إِلَّا إِيَّاهُ، لَهُ النِّعْمَةُ وَلَهُ الْفَضْلُ وَلَهُ الثَّنَاءُ الْحَسَنُ، لَا إِلَٰهَ إِلَّا اللَّهُ مُخْلِصِينَ لَهُ الدِّينَ وَلَوْ كَرِهَ الْكَافِرُونَ",
        "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Il n'y a de force ni de puissance qu'en Allah. Il n'y a de divinité qu'Allah et nous n'adorons que Lui. À Lui le bienfait, à Lui la grâce et à Lui la belle louange. Il n'y a de divinité qu'Allah, nous Lui vouons un culte exclusif, même si les mécréants le détestent.",
        "Mouslim"),
    doua("Tasbîh après la prière",
        "سُبْحَانَ اللَّهِ (٣٣)، الْحَمْدُ لِلَّهِ (٣٣)، اللَّهُ أَكْبَرُ (٣٣)، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ",
        "Gloire à Allah (33 fois), louange à Allah (33 fois), Allah est le plus grand (33 fois), puis pour compléter cent : il n'y a de divinité qu'Allah, Seul, sans associé ; à Lui la royauté, à Lui la louange, et Il est capable de toute chose.",
        "Mouslim", 100, "Ses péchés sont pardonnés, seraient-ils comme l'écume de la mer."),
    {**KURSI, "note": "Celui qui la récite après chaque prière, rien ne le sépare du Paradis sinon la mort (an-Nasâ'î)."},
    {**QULS[0], "n": 1, "note": "Une fois après chaque prière, trois fois après le Fajr et le Maghrib (Abou Dawoud, at-Tirmidhî)."},
    {**QULS[1], "n": 1}, {**QULS[2], "n": 1},
    doua("Après le Fajr et le Maghrib",
        "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، يُحْيِي وَيُمِيتُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ",
        "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange. Il donne la vie et la mort, et Il est capable de toute chose.",
        "at-Tirmidhî, Ahmad", 10),
    doua("Après le Fajr : science, subsistance, œuvres",
        "اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، وَرِزْقًا طَيِّبًا، وَعَمَلًا مُتَقَبَّلًا",
        "Ô Allah, je Te demande une science utile, une subsistance licite et des œuvres acceptées.",
        "Ibn Mâjah"),
]

MOSQUEE = [
    doua("En allant à la mosquée",
        "اللَّهُمَّ اجْعَلْ فِي قَلْبِي نُورًا، وَفِي لِسَانِي نُورًا، وَفِي سَمْعِي نُورًا، وَفِي بَصَرِي نُورًا، وَمِنْ فَوْقِي نُورًا، وَمِنْ تَحْتِي نُورًا، وَعَنْ يَمِينِي نُورًا، وَعَنْ شِمَالِي نُورًا، وَمِنْ أَمَامِي نُورًا، وَمِنْ خَلْفِي نُورًا، وَاجْعَلْ فِي نَفْسِي نُورًا، وَأَعْظِمْ لِي نُورًا",
        "Ô Allah, mets de la lumière dans mon cœur, sur ma langue, dans mon ouïe et dans ma vue ; de la lumière au-dessus de moi et en dessous de moi, à ma droite et à ma gauche, devant moi et derrière moi. Mets de la lumière dans mon âme et accrois pour moi la lumière.",
        "al-Boukhârî, Mouslim", 1, "L'enregistrement donne la version longue de cette invocation."),
    doua("En entrant à la mosquée",
        "أَعُوذُ بِاللَّهِ الْعَظِيمِ، وَبِوَجْهِهِ الْكَرِيمِ، وَسُلْطَانِهِ الْقَدِيمِ، مِنَ الشَّيْطَانِ الرَّجِيمِ، بِسْمِ اللَّهِ، وَالصَّلَاةُ وَالسَّلَامُ عَلَىٰ رَسُولِ اللَّهِ، اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ",
        "Je cherche refuge auprès d'Allah l'Immense, de Son noble Visage et de Son pouvoir éternel contre le Diable maudit. Au nom d'Allah, que la prière et la paix soient sur le Messager d'Allah. Ô Allah, ouvre-moi les portes de Ta miséricorde.",
        "Abou Dawoud, Mouslim", 1, "Entre du pied droit, et prie deux rak'ats avant de t'asseoir (al-Boukhârî, Mouslim)."),
    doua("En entendant l'adhan",
        "لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ",
        "Répète ce que dit le muezzin, sauf à « Hayya 'ala s-salâ » et « Hayya 'ala l-falâh », où tu dis : il n'y a de force ni de puissance qu'en Allah.",
        "al-Boukhârî, Mouslim"),
    doua("Après les attestations du muezzin",
        "وَأَنَا أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، وَأَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ، رَضِيتُ بِاللَّهِ رَبًّا، وَبِمُحَمَّدٍ رَسُولًا، وَبِالْإِسْلَامِ دِينًا",
        "Et moi aussi j'atteste qu'il n'y a de divinité qu'Allah, Seul, sans associé, et que Muhammad est Son serviteur et Son messager. Je suis satisfait d'Allah comme Seigneur, de Muhammad comme messager et de l'islam comme religion.",
        "Mouslim", 1, "Ses péchés sont pardonnés."),
    doua("Après l'adhan",
        "اللَّهُمَّ رَبَّ هَٰذِهِ الدَّعْوَةِ التَّامَّةِ، وَالصَّلَاةِ الْقَائِمَةِ، آتِ مُحَمَّدًا الْوَسِيلَةَ وَالْفَضِيلَةَ، وَابْعَثْهُ مَقَامًا مَحْمُودًا الَّذِي وَعَدْتَهُ",
        "Ô Allah, Seigneur de cet appel parfait et de la prière qui va être accomplie, accorde à Muhammad le rang d'intercesseur et l'excellence, et ressuscite-le à la station louable que Tu lui as promise.",
        "al-Boukhârî", 1,
        "Prie d'abord sur le Prophète ﷺ. Celui qui dit cela obtiendra son intercession le Jour de la Résurrection. Entre l'adhan et l'iqâma, l'invocation n'est pas rejetée (Abou Dawoud, at-Tirmidhî)."),
    doua("En sortant de la mosquée",
        "بِسْمِ اللَّهِ، وَالصَّلَاةُ وَالسَّلَامُ عَلَىٰ رَسُولِ اللَّهِ، اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ، اللَّهُمَّ اعْصِمْنِي مِنَ الشَّيْطَانِ الرَّجِيمِ",
        "Au nom d'Allah, que la prière et la paix soient sur le Messager d'Allah. Ô Allah, je Te demande de Ta grâce. Ô Allah, protège-moi du Diable maudit.",
        "Mouslim, Ibn Mâjah", 1, "Sors du pied gauche."),
]

VOYAGE = [
    doua("En montant dans le véhicule",
        "بِسْمِ اللَّهِ، وَالْحَمْدُ لِلَّهِ، سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ، وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ، الْحَمْدُ لِلَّهِ، الْحَمْدُ لِلَّهِ، الْحَمْدُ لِلَّهِ، اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، سُبْحَانَكَ اللَّهُمَّ إِنِّي ظَلَمْتُ نَفْسِي فَاغْفِرْ لِي، فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ",
        "Au nom d'Allah, louange à Allah. Gloire à Celui qui a mis ceci à notre service alors que nous n'étions pas capables de le maîtriser, et c'est vers notre Seigneur que nous retournerons. Louange à Allah (3 fois), Allah est le plus grand (3 fois). Gloire à Toi, ô Allah, je me suis fait du tort à moi-même : pardonne-moi, car nul ne pardonne les péchés à part Toi.",
        "Abou Dawoud, at-Tirmidhî", 1, "Voiture, car, avion, bateau ou monture : à dire une fois installé."),
    doua("L'invocation du voyage",
        "اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ، وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ، اللَّهُمَّ إِنَّا نَسْأَلُكَ فِي سَفَرِنَا هَٰذَا الْبِرَّ وَالتَّقْوَىٰ، وَمِنَ الْعَمَلِ مَا تَرْضَىٰ، اللَّهُمَّ هَوِّنْ عَلَيْنَا سَفَرَنَا هَٰذَا وَاطْوِ عَنَّا بُعْدَهُ، اللَّهُمَّ أَنْتَ الصَّاحِبُ فِي السَّفَرِ، وَالْخَلِيفَةُ فِي الْأَهْلِ، اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ وَعْثَاءِ السَّفَرِ، وَكَآبَةِ الْمَنْظَرِ، وَسُوءِ الْمُنْقَلَبِ فِي الْمَالِ وَالْأَهْلِ",
        "Allah est le plus grand (3 fois). Gloire à Celui qui a mis ceci à notre service alors que nous n'étions pas capables de le maîtriser, et c'est vers notre Seigneur que nous retournerons. Ô Allah, nous Te demandons dans ce voyage la bonté et la piété, et des œuvres qui Te plaisent. Ô Allah, facilite-nous ce voyage et raccourcis-en la distance. Ô Allah, Tu es le Compagnon du voyage et Celui qui veille sur la famille. Ô Allah, je cherche refuge auprès de Toi contre les fatigues du voyage, les spectacles affligeants et un mauvais retour, pour les biens et pour la famille.",
        "Mouslim", 1, "Au retour, on la répète en ajoutant : Âyiboûn, tâ'iboûn, 'âbidoûn, li-rabbinâ hâmidoûn."),
    doua("Celui qui part, à ceux qui restent",
        "أَسْتَوْدِعُكُمُ اللَّهَ الَّذِي لَا تَضِيعُ وَدَائِعُهُ",
        "Je vous confie à Allah, auprès de qui rien de ce qu'on Lui confie ne se perd.",
        "Ibn Mâjah, Ahmad"),
    doua("Ceux qui restent, au voyageur",
        "أَسْتَوْدِعُ اللَّهَ دِينَكَ، وَأَمَانَتَكَ، وَخَوَاتِيمَ عَمَلِكَ",
        "Je confie à Allah ta religion, ce dont tu as la charge, et la fin de tes œuvres.",
        "at-Tirmidhî, Ahmad"),
    doua("Souhait au voyageur",
        "زَوَّدَكَ اللَّهُ التَّقْوَىٰ، وَغَفَرَ ذَنْبَكَ، وَيَسَّرَ لَكَ الْخَيْرَ حَيْثُ مَا كُنْتَ",
        "Qu'Allah te donne la piété pour provision, qu'Il pardonne ton péché et te facilite le bien où que tu sois.",
        "at-Tirmidhî"),
    doua("En montant et en descendant",
        "اللَّهُ أَكْبَرُ (فِي الصُّعُودِ)، سُبْحَانَ اللَّهِ (فِي النُّزُولِ)",
        "Jâbir a dit : « Quand nous montions, nous disions : Allah est le plus grand ; quand nous descendions, nous disions : Gloire à Allah. »",
        "al-Boukhârî"),
    {**KALIMAT, "n": 1, "note": "En t'arrêtant dans un lieu (hôtel, maison, étape) : rien ne te nuira jusqu'à ce que tu le quittes (Mouslim)."},
    doua("Au retour du voyage",
        "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، آيِبُونَ، تَائِبُونَ، عَابِدُونَ، لِرَبِّنَا حَامِدُونَ، صَدَقَ اللَّهُ وَعْدَهُ، وَنَصَرَ عَبْدَهُ، وَهَزَمَ الْأَحْزَابَ وَحْدَهُ",
        "Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Nous revenons, repentants, adorant notre Seigneur et Le louant. Allah a tenu Sa promesse, a secouru Son serviteur et a vaincu seul les coalisés.",
        "al-Boukhârî, Mouslim", 1, "Dis « Allâhou akbar » trois fois sur chaque hauteur, puis cette invocation."),
]

PLUIE = [
    doua('Quand la pluie tombe', 'اللَّهُمَّ صَيِّبًا نَافِعًا', 'Ô Allah, fais-en une pluie abondante et bénéfique.', 'al-Boukhârî', 1, "Le moment de la pluie est un moment où l'invocation est exaucée : profites-en pour demander ce que tu veux."),
    doua('Après la pluie', 'مُطِرْنَا بِفَضْلِ اللَّهِ وَرَحْمَتِهِ', "Nous avons reçu la pluie par la grâce d'Allah et Sa miséricorde.", 'al-Boukhârî, Mouslim', 1),
    doua('Quand il pleut trop', 'اللَّهُمَّ حَوَالَيْنَا وَلَا عَلَيْنَا، اللَّهُمَّ عَلَى الْآكَامِ وَالظِّرَابِ، وَبُطُونِ الْأَوْدِيَةِ، وَمَنَابِتِ الشَّجَرِ', 'Ô Allah, autour de nous et non sur nous. Ô Allah, sur les collines et les hauteurs, au fond des vallées et là où poussent les arbres.', 'al-Boukhârî, Mouslim', 1, 'Pour une pluie qui fait des dégâts ou des inondations.'),
    doua('En entendant le tonnerre', 'سُبْحَانَ الَّذِي يُسَبِّحُ الرَّعْدُ بِحَمْدِهِ وَالْمَلَائِكَةُ مِنْ خِيفَتِهِ', 'Gloire à Celui que le tonnerre glorifie par Sa louange, ainsi que les anges, par crainte de Lui.', "al-Mouwatta' (Mâlik)", 1, "'Abdallah ibn az-Zoubayr s'arrêtait de parler pour dire cela."),
    doua('Quand le vent souffle', 'اللَّهُمَّ إِنِّي أَسْأَلُكَ خَيْرَهَا، وَخَيْرَ مَا فِيهَا، وَخَيْرَ مَا أُرْسِلَتْ بِهِ، وَأَعُوذُ بِكَ مِنْ شَرِّهَا، وَشَرِّ مَا فِيهَا، وَشَرِّ مَا أُرْسِلَتْ بِهِ', "Ô Allah, je Te demande son bien, le bien qu'il contient et le bien pour lequel il a été envoyé, et je cherche refuge auprès de Toi contre son mal, le mal qu'il contient et le mal pour lequel il a été envoyé.", 'Mouslim', 1, 'Ne maudis pas le vent.'),
    doua('Pour demander la pluie', 'اللَّهُمَّ اسْقِنَا غَيْثًا مُغِيثًا مَرِيئًا مَرِيعًا، نَافِعًا غَيْرَ ضَارٍّ، عَاجِلًا غَيْرَ آجِلٍ', "Ô Allah, abreuve-nous d'une pluie secourable, salutaire et fertile, utile et non nuisible, prompte et non tardive.", 'Abou Dawoud', 1, 'En période de sécheresse.'),
    doua('Appel au secours (sécheresse)', 'اللَّهُمَّ أَغِثْنَا، اللَّهُمَّ أَغِثْنَا، اللَّهُمَّ أَغِثْنَا', 'Ô Allah, secours-nous ! Ô Allah, secours-nous ! Ô Allah, secours-nous !', 'al-Boukhârî, Mouslim', 1),
    doua('Pour la terre et les bêtes', 'اللَّهُمَّ اسْقِ عِبَادَكَ، وَبَهَائِمَكَ، وَانْشُرْ رَحْمَتَكَ، وَأَحْيِ بَلَدَكَ الْمَيِّتَ', 'Ô Allah, abreuve Tes serviteurs et Tes bêtes, répands Ta miséricorde et redonne vie à Ta terre morte.', 'Abou Dawoud', 1),
]

MALADE = [
    doua('Quand on a mal quelque part', 'بِسْمِ اللَّهِ (ثَلَاثًا)، أَعُوذُ بِاللَّهِ وَقُدْرَتِهِ مِنْ شَرِّ مَا أَجِدُ وَأُحَاذِرُ (سَبْعَ مَرَّاتٍ)', "Au nom d'Allah (3 fois). Je cherche refuge auprès d'Allah et de Sa puissance contre le mal que je ressens et que je redoute (7 fois).", 'Mouslim', 1, "Pose la main sur l'endroit qui fait mal pendant que tu le dis."),
    doua('Pour guérir un malade', 'اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَأْسَ، اشْفِ أَنْتَ الشَّافِي، لَا شِفَاءَ إِلَّا شِفَاؤُكَ، شِفَاءً لَا يُغَادِرُ سَقَمًا', "Ô Allah, Seigneur des hommes, fais disparaître le mal et guéris, Tu es Celui qui guérit. Il n'y a de guérison que Ta guérison, une guérison qui ne laisse aucune maladie.", 'al-Boukhârî, Mouslim', 1, "Le Prophète ﷺ la disait en passant la main droite sur le malade. Pas d'enregistrement pour celle-ci."),
    doua('En rendant visite au malade', 'لَا بَأْسَ، طَهُورٌ إِنْ شَاءَ اللَّهُ', "Ce n'est rien, c'est une purification, si Allah le veut.", 'al-Boukhârî', 1, "Celui qui rend visite à un malade marche dans les jardins du Paradis jusqu'à ce qu'il s'asseye, puis la miséricorde le recouvre (at-Tirmidhî, Ibn Mâjah)."),
    doua('Demander sa guérison', 'أَسْأَلُ اللَّهَ الْعَظِيمَ، رَبَّ الْعَرْشِ الْعَظِيمِ، أَنْ يَشْفِيَكَ', "Je demande à Allah l'Immense, Seigneur du Trône immense, de te guérir.", 'Abou Dawoud, at-Tirmidhî', 7, 'Le malade guérit, sauf si son heure est arrivée.'),
    doua('Le malade gravement atteint', 'اللَّهُمَّ اغْفِرْ لِي، وَارْحَمْنِي، وَأَلْحِقْنِي بِالرَّفِيقِ الْأَعْلَى', 'Ô Allah, pardonne-moi, fais-moi miséricorde et réunis-moi avec le Compagnon suprême.', 'al-Boukhârî, Mouslim', 1, 'Parmi les dernières paroles du Prophète ﷺ.'),
    doua("Paroles d'unicité pour le malade", 'لَا إِلَٰهَ إِلَّا اللَّهُ وَاللَّهُ أَكْبَرُ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَا إِلَٰهَ إِلَّا اللَّهُ لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، لَا إِلَٰهَ إِلَّا اللَّهُ وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ', "Il n'y a de divinité qu'Allah, et Allah est le plus grand. Il n'y a de divinité qu'Allah, Seul. Il n'y a de divinité qu'Allah, Seul, sans associé. Il n'y a de divinité qu'Allah, à Lui la royauté et la louange. Il n'y a de divinité qu'Allah, et il n'y a de force ni de puissance qu'en Allah.", 'at-Tirmidhî, Ibn Mâjah', 1, 'Celui qui les dit pendant sa maladie puis meurt, le Feu ne le touchera pas.'),
]

DONNEES = {
    "reveil": {"nom": "Réveil", "info": "Au réveil, le matin ou au milieu de la nuit.", "l": REVEIL},
    "matin": {"nom": "Matin", "info": "Entre le Fajr et le lever du soleil, ou dans la matinée.", "l": MATIN},
    "priere": {"nom": "Prière", "info": "Après le salâm de chaque prière obligatoire.", "l": PRIERE},
    "mosquee": {"nom": "Mosquée", "info": "Pour aller à la mosquée, y entrer, en sortir, et répondre à l'adhan.", "l": MOSQUEE},
    "soir": {"nom": "Soir", "info": "Entre l'Asr et le Maghrib, ou après le Maghrib.", "l": SOIR},
    "sommeil": {"nom": "Sommeil", "info": "Avant de dormir, une fois couché.", "l": SOMMEIL},
    "voyage": {"nom": "Voyage", "info": "Pour le départ, la route, l'arrivée et le retour.", "l": VOYAGE},
    "pluie": {"nom": "Pluie", "info": "Pour la pluie, l'orage, le vent et la sécheresse.", "l": PLUIE},
    "malade": {"nom": "Malade", "info": "Quand on a mal, pour guérir un malade et en lui rendant visite.", "l": MALADE},
    "enfants": {"nom": "Enfants", "info": "Pour protéger tes enfants et prier pour eux.", "l": ENFANTS},
    "maison": {"nom": "Maison", "info": "Pour protéger la maison et ceux qui y vivent.", "l": MAISON},
}

# Prononciation en lettres latines, à la française : ou = u, ch = sh, kh = j espagnol,
# gh = r grasseyé, dh = th anglais de « this », th = th de « think », ' = coup de glotte ou 'ayn,
# voyelle avec accent circonflexe = voyelle longue.
PHON = {
    "Coran 2:255": "Allâhou lâ ilâha illâ houwa l-hayyou l-qayyoûm, lâ ta'khoudhouhoû sinatoun wa lâ nawm, lahoû mâ fis-samâwâti wa mâ fil-ard, man dhâ lladhî yachfa'ou 'indahoû illâ bi-idhnih, ya'lamou mâ bayna aydîhim wa mâ khalfahoum, wa lâ youhîtoûna bi-chay'in min 'ilmihî illâ bimâ châ', wasi'a koursiyyouhou s-samâwâti wal-ard, wa lâ ya'oûdouhoû hifdhouhoumâ, wa houwa l-'aliyyou l-'adhîm.",
    "Coran 2:285-286": "Âmana r-rasoûlou bimâ ounzila ilayhi min rabbihî wal-mou'minoûn, koulloun âmana billâhi wa malâ'ikatihî wa koutoubihî wa rousoulih, lâ noufarriqou bayna ahadin min rousoulih, wa qâloû sami'nâ wa ata'nâ, ghoufrânaka rabbanâ wa ilayka l-masîr. Lâ youkallifou llâhou nafsan illâ wous'ahâ, lahâ mâ kasabat wa 'alayhâ mâ ktasabat, rabbanâ lâ tou'âkhidhnâ in nasînâ aw akhta'nâ, rabbanâ wa lâ tahmil 'alaynâ isran kamâ hamaltahoû 'ala lladhîna min qablinâ, rabbanâ wa lâ touhammilnâ mâ lâ tâqata lanâ bih, wa'fou 'annâ, waghfir lanâ, warhamnâ, anta mawlânâ fansournâ 'ala l-qawmi l-kâfirîn.",
    "Coran, sourate 112": "Bismillâhi r-rahmâni r-rahîm. Qoul houwa llâhou ahad. Allâhou s-samad. Lam yalid wa lam yoûlad. Wa lam yakoun lahoû koufouwan ahad.",
    "Coran, sourate 113": "Bismillâhi r-rahmâni r-rahîm. Qoul a'oûdhou bi-rabbi l-falaq. Min charri mâ khalaq. Wa min charri ghâsiqin idhâ waqab. Wa min charri n-naffâthâti fil-'ouqad. Wa min charri hâsidin idhâ hasad.",
    "Coran, sourate 114": "Bismillâhi r-rahmâni r-rahîm. Qoul a'oûdhou bi-rabbi n-nâs. Maliki n-nâs. Ilâhi n-nâs. Min charri l-waswâsi l-khannâs. Alladhî youwaswisou fî soudoûri n-nâs. Mina l-jinnati wa n-nâs.",
    "Coran 3:38": "Hounâlika da'â zakariyyâ rabbah, qâla rabbi hab lî min ladounka dhourriyyatan tayyibah, innaka samî'ou d-dou'â'.",
    "Coran 37:100": "Rabbi hab lî mina s-sâlihîn.",
    "Coran 25:74": "Wa lladhîna yaqoûloûna rabbanâ hab lanâ min azwâjinâ wa dhourriyyâtinâ qourrata a'youn, waj'alnâ lil-mouttaqîna imâmâ.",
    "Coran 14:40": "Rabbi j'alnî mouqîma s-salâti wa min dhourriyyatî, rabbanâ wa taqabbal dou'â'.",
    "Coran 46:15": "Wa wassaynâ l-insâna bi-wâlidayhi ihsânâ, hamalat-hou oummouhoû kourhan wa wada'at-hou kourhâ, wa hamlouhoû wa fisâlouhoû thalâthoûna chahrâ, hattâ idhâ balagha achouddahoû wa balagha arba'îna sanah, qâla rabbi awzi'nî an achkoura ni'mataka llatî an'amta 'alayya wa 'alâ wâlidayya wa an a'mala sâlihan tardâh, wa aslih lî fî dhourriyyatî, innî toubtou ilayka wa innî mina l-mouslimîn.",
    "Le matin, la royauté est à Allah": "Asbahnâ wa asbaha l-moulkou lillâh, wal-hamdou lillâh, lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamdou wa houwa 'alâ koulli chay'in qadîr. Rabbi as'alouka khayra mâ fî hâdhâ l-yawmi wa khayra mâ ba'dah, wa a'oûdhou bika min charri mâ fî hâdhâ l-yawmi wa charri mâ ba'dah. Rabbi a'oûdhou bika mina l-kasali wa soû'i l-kibar. Rabbi a'oûdhou bika min 'adhâbin fin-nâri wa 'adhâbin fil-qabr.",
    "Le soir, la royauté est à Allah": "Amsaynâ wa amsâ l-moulkou lillâh, wal-hamdou lillâh, lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamdou wa houwa 'alâ koulli chay'in qadîr. Rabbi as'alouka khayra mâ fî hâdhihi l-laylati wa khayra mâ ba'dahâ, wa a'oûdhou bika min charri mâ fî hâdhihi l-laylati wa charri mâ ba'dahâ. Rabbi a'oûdhou bika mina l-kasali wa soû'i l-kibar. Rabbi a'oûdhou bika min 'adhâbin fin-nâri wa 'adhâbin fil-qabr.",
    "Par Toi nous vivons|matin": "Allâhoumma bika asbahnâ, wa bika amsaynâ, wa bika nahyâ, wa bika namoûtou, wa ilayka n-nouchoûr.",
    "Par Toi nous vivons|soir": "Allâhoumma bika amsaynâ, wa bika asbahnâ, wa bika nahyâ, wa bika namoûtou, wa ilayka l-masîr.",
    "Sayyid al-istighfâr (la meilleure demande de pardon)": "Allâhoumma anta rabbî lâ ilâha illâ ant, khalaqtanî wa ana 'abdouk, wa ana 'alâ 'ahdika wa wa'dika mastata't, a'oûdhou bika min charri mâ sana't, aboû'ou laka bi-ni'matika 'alayya, wa aboû'ou bi-dhanbî, faghfir lî, fa-innahoû lâ yaghfirou dh-dhounoûba illâ ant.",
    "Protection contre tout mal": "Bismillâhi lladhî lâ yadourrou ma'a smihî chay'oun fil-ardi wa lâ fis-samâ', wa houwa s-samî'ou l-'alîm.",
    "Satisfait d'Allah": "Radîtou billâhi rabbâ, wa bil-islâmi dînâ, wa bi-mouhammadin (sallâ llâhou 'alayhi wa sallam) nabiyyâ.",
    "Allah me suffit": "Hasbiya llâhou lâ ilâha illâ houwa, 'alayhi tawakkaltou, wa houwa rabbou l-'archi l-'adhîm.",
    "Pour la santé": "Allâhoumma 'âfinî fî badanî, allâhoumma 'âfinî fî sam'î, allâhoumma 'âfinî fî basarî, lâ ilâha illâ ant.",
    "Ô Vivant, ô Subsistant": "Yâ hayyou yâ qayyoûm, bi-rahmatika astaghîth, aslih lî cha'nî koullah, wa lâ takilnî ilâ nafsî tarfata 'ayn.",
    "L'unicité d'Allah": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamdou, wa houwa 'alâ koulli chay'in qadîr.",
    "Gloire à Allah": "Soubhâna llâhi wa bi-hamdih.",
    "Prière sur le Prophète ﷺ": "Allâhoumma salli wa sallim 'alâ nabiyyinâ mouhammad.",
    "Refuge par les paroles parfaites d'Allah": "A'oûdhou bi-kalimâti llâhi t-tâmmâti min charri mâ khalaq.",
    "Protéger ses enfants (le mauvais œil, le mal)": "Ou'îdhoukoumâ bi-kalimâti llâhi t-tâmmah, min koulli chaytânin wa hâmmah, wa min koulli 'aynin lâmmah.",
    "En entrant à la maison": "Bismillâhi walajnâ, wa bismillâhi kharajnâ, wa 'alâ rabbinâ tawakkalnâ.",
    "En sortant de la maison": "Bismillâh, tawakkaltou 'ala llâh, wa lâ hawla wa lâ qouwwata illâ billâh.",
    "Le soir, en fermant les portes": "Bismillâh.",
    "Demande de pardon et salutation": "Astaghfirou llâh (3 fois). Allâhoumma anta s-salâm, wa minka s-salâm, tabârakta yâ dhâ l-jalâli wal-ikrâm.",
    "Nul ne retient ce que Tu donnes": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamdou wa houwa 'alâ koulli chay'in qadîr. Allâhoumma lâ mâni'a limâ a'tayt, wa lâ mou'tiya limâ mana't, wa lâ yanfa'ou dhâ l-jaddi minka l-jadd.",
    "Nous n'adorons que Lui": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamd, wa houwa 'alâ koulli chay'in qadîr. Lâ hawla wa lâ qouwwata illâ billâh. Lâ ilâha illa llâh, wa lâ na'boudou illâ iyyâh, lahou n-ni'matou wa lahou l-fadlou wa lahou th-thanâ'ou l-hasan. Lâ ilâha illa llâhou moukhlisîna lahou d-dîna wa law kariha l-kâfiroûn.",
    "Tasbîh après la prière": "Soubhâna llâh (33 fois), al-hamdou lillâh (33 fois), Allâhou akbar (33 fois). Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamdou wa houwa 'alâ koulli chay'in qadîr.",
    "Après le Fajr et le Maghrib": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamd, youhyî wa youmît, wa houwa 'alâ koulli chay'in qadîr.",
    "Après le Fajr : science, subsistance, œuvres": "Allâhoumma innî as'alouka 'ilman nâfi'â, wa rizqan tayyibâ, wa 'amalan moutaqabbalâ.",
    "En allant à la mosquée": "Allâhoumma j'al fî qalbî noûrâ, wa fî lisânî noûrâ, wa fî sam'î noûrâ, wa fî basarî noûrâ, wa min fawqî noûrâ, wa min tahtî noûrâ, wa 'an yamînî noûrâ, wa 'an chimâlî noûrâ, wa min amâmî noûrâ, wa min khalfî noûrâ, waj'al fî nafsî noûrâ, wa a'dhim lî noûrâ.",
    "En entrant à la mosquée": "A'oûdhou billâhi l-'adhîm, wa bi-wajhihi l-karîm, wa soultânihi l-qadîm, mina ch-chaytâni r-rajîm. Bismillâh, wa s-salâtou wa s-salâmou 'alâ rasoûli llâh. Allâhoumma ftah lî abwâba rahmatik.",
    "En entendant l'adhan": "Lâ hawla wa lâ qouwwata illâ billâh.",
    "Après les attestations du muezzin": "Wa ana ach-hadou an lâ ilâha illa llâhou wahdahoû lâ charîka lah, wa anna mouhammadan 'abdouhoû wa rasoûlouh, radîtou billâhi rabbâ, wa bi-mouhammadin rasoûlâ, wa bil-islâmi dînâ.",
    "Après l'adhan": "Allâhoumma rabba hâdhihi d-da'wati t-tâmmah, wa s-salâti l-qâ'imah, âti mouhammadani l-wasîlata wal-fadîlah, wab'ath-hou maqâman mahmoûdani lladhî wa'adtah.",
    "En sortant de la mosquée": "Bismillâh, wa s-salâtou wa s-salâmou 'alâ rasoûli llâh. Allâhoumma innî as'alouka min fadlik. Allâhoumma 'simnî mina ch-chaytâni r-rajîm.",
    "En montant dans le véhicule": "Bismillâh, wal-hamdou lillâh. Soubhâna lladhî sakhkhara lanâ hâdhâ wa mâ kounnâ lahoû mouqrinîn, wa innâ ilâ rabbinâ la-mounqaliboûn. Al-hamdou lillâh, al-hamdou lillâh, al-hamdou lillâh, Allâhou akbar, Allâhou akbar, Allâhou akbar. Soubhânaka llâhoumma innî dhalamtou nafsî faghfir lî, fa-innahoû lâ yaghfirou dh-dhounoûba illâ ant.",
    "L'invocation du voyage": "Allâhou akbar, Allâhou akbar, Allâhou akbar. Soubhâna lladhî sakhkhara lanâ hâdhâ wa mâ kounnâ lahoû mouqrinîn, wa innâ ilâ rabbinâ la-mounqaliboûn. Allâhoumma innâ nas'alouka fî safarinâ hâdhâ l-birra wat-taqwâ, wa mina l-'amali mâ tardâ. Allâhoumma hawwin 'alaynâ safaranâ hâdhâ watwi 'annâ bou'dah. Allâhoumma anta s-sâhibou fis-safar, wal-khalîfatou fil-ahl. Allâhoumma innî a'oûdhou bika min wa'thâ'i s-safar, wa ka'âbati l-mandhar, wa soû'i l-mounqalabi fil-mâli wal-ahl.",
    "Celui qui part, à ceux qui restent": "Astawdi'oukoumou llâha lladhî lâ tadî'ou wadâ'i'ouh.",
    "Ceux qui restent, au voyageur": "Astawdi'ou llâha dînak, wa amânatak, wa khawâtîma 'amalik.",
    "Souhait au voyageur": "Zawwadaka llâhou t-taqwâ, wa ghafara dhanbak, wa yassara laka l-khayra haythou mâ kount.",
    "En montant et en descendant": "En montant : Allâhou akbar. En descendant : Soubhâna llâh.",
    "Au retour du voyage": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamd, wa houwa 'alâ koulli chay'in qadîr. Âyiboûn, tâ'iboûn, 'âbidoûn, li-rabbinâ hâmidoûn. Sadaqa llâhou wa'dah, wa nasara 'abdah, wa hazama l-ahzâba wahdah.",
    'Quand la pluie tombe': "Allâhoumma sayyiban nâfi'â.",
    'Après la pluie': 'Moutirnâ bi-fadli llâhi wa rahmatih.',
    'Quand il pleut trop': "Allâhoumma hawâlaynâ wa lâ 'alaynâ. Allâhoumma 'ala l-âkâmi wadh-dhirâb, wa boutoûni l-awdiyah, wa manâbiti ch-chajar.",
    'En entendant le tonnerre': "Soubhâna lladhî yousabbihou r-ra'dou bi-hamdihî wal-malâ'ikatou min khîfatih.",
    'Quand le vent souffle': "Allâhoumma innî as'alouka khayrahâ, wa khayra mâ fîhâ, wa khayra mâ oursilat bih, wa a'oûdhou bika min charrihâ, wa charri mâ fîhâ, wa charri mâ oursilat bih.",
    'Pour demander la pluie': "Allâhoumma squinâ ghaythan moughîthan marî'an marî'â, nâfi'an ghayra dârr, 'âjilan ghayra âjil.",
    'Appel au secours (sécheresse)': 'Allâhoumma aghithnâ, Allâhoumma aghithnâ, Allâhoumma aghithnâ.',
    'Pour la terre et les bêtes': "Allâhoumma sqi 'ibâdak, wa bahâ'imak, wanchour rahmatak, wa ahyi baladaka l-mayyit.",
    'Quand on a mal quelque part': "Bismillâh (3 fois). A'oûdhou billâhi wa qoudratihî min charri mâ ajidou wa ouhâdhir (7 fois).",
    'Pour guérir un malade': "Allâhoumma rabba n-nâs, adh-hibi l-ba's, ichfi anta ch-châfî, lâ chifâ'a illâ chifâ'ouk, chifâ'an lâ youghâdirou saqamâ.",
    'En rendant visite au malade': "Lâ ba's, tahoûroun in châ'a llâh.",
    'Demander sa guérison': "As'alou llâha l-'adhîm, rabba l-'archi l-'adhîm, an yachfiyak.",
    'Le malade gravement atteint': "Allâhoumma ghfir lî, warhamnî, wa alhiqnî bir-rafîqi l-a'lâ.",
    "Paroles d'unicité pour le malade": 'Lâ ilâha illa llâhou wallâhou akbar. Lâ ilâha illa llâhou wahdah. Lâ ilâha illa llâhou wahdahoû lâ charîka lah. Lâ ilâha illa llâhou lahou l-moulkou wa lahou l-hamd. Lâ ilâha illa llâhou wa lâ hawla wa lâ qouwwata illâ billâh.',
    "En se réveillant": "Al-hamdou lillâhi lladhî ahyânâ ba'da mâ amâtanâ, wa ilayhi n-nouchoûr.",
    "En se réveillant la nuit": "Lâ ilâha illa llâhou wahdahoû lâ charîka lah, lahou l-moulkou wa lahou l-hamd, wa houwa 'alâ koulli chay'in qadîr. Soubhâna llâh, wal-hamdou lillâh, wa lâ ilâha illa llâh, wallâhou akbar, wa lâ hawla wa lâ qouwwata illâ billâhi l-'aliyyi l-'adhîm. Rabbi ghfir lî.",
    "Pour la santé et le souffle rendus": "Al-hamdou lillâhi lladhî 'âfânî fî jasadî, wa radda 'alayya roûhî, wa adhina lî bi-dhikrih.",
    "Coran 3:190-200": "Inna fî khalqi s-samâwâti wal-ardi wakhtilâfi l-layli wan-nahâri la-âyâtin li-ouli l-albâb. Alladhîna yadhkouroûna llâha qiyâman wa qou'oûdan wa 'alâ jounoûbihim wa yatafakkaroûna fî khalqi s-samâwâti wal-ard, rabbanâ mâ khalaqta hâdhâ bâtilan soubhânaka faqinâ 'adhâba n-nâr. Rabbanâ innaka man toudkhili n-nâra faqad akhzaytah, wa mâ lidh-dhâlimîna min ansâr. Rabbanâ innanâ sami'nâ mounâdiyan younâdî lil-îmâni an âminoû bi-rabbikoum fa-âmannâ, rabbanâ faghfir lanâ dhounoûbanâ wa kaffir 'annâ sayyi'âtinâ wa tawaffanâ ma'a l-abrâr. Rabbanâ wa âtinâ mâ wa'adtanâ 'alâ rousoulika wa lâ toukhzinâ yawma l-qiyâmah, innaka lâ toukhlifou l-mî'âd. Fastajâba lahoum rabbouhoum annî lâ oudî'ou 'amala 'âmilin minkoum min dhakarin aw ounthâ, ba'doukoum min ba'd, falladhîna hâjaroû wa oukhrijoû min diyârihim wa oûdhoû fî sabîlî wa qâtaloû wa qoutiloû la-oukaffiranna 'anhoum sayyi'âtihim wa la-oudkhilannahoum jannâtin tajrî min tahtihâ l-anhâr, thawâban min 'indi llâh, wallâhou 'indahoû housnou th-thawâb. Lâ yaghourrannaka taqallouboû lladhîna kafaroû fil-bilâd. Matâ'oun qalîloun thoumma ma'wâhoum jahannam, wa bi'sa l-mihâd. Lâkini lladhîna ttaqaw rabbahoum lahoum jannâtoun tajrî min tahtihâ l-anhârou khâlidîna fîhâ nouzoulan min 'indi llâh, wa mâ 'inda llâhi khayroun lil-abrâr. Wa inna min ahli l-kitâbi laman you'minou billâhi wa mâ ounzila ilaykoum wa mâ ounzila ilayhim khâchi'îna lillâhi lâ yachtaroûna bi-âyâti llâhi thamanan qalîlâ, oulâ'ika lahoum ajrouhoum 'inda rabbihim, inna llâha sarî'ou l-hisâb. Yâ ayyouhâ lladhîna âmanoû sbiroû wa sâbiroû wa râbitoû wattaqoû llâha la'allakoum touflihoûn.",
    "En s'allongeant": "Bismika rabbî wada'tou janbî, wa bika arfa'ouh, fa-in amsakta nafsî farhamhâ, wa in arsaltahâ fahfadhhâ bimâ tahfadhou bihî 'ibâdaka s-sâlihîn.",
    "Tu as créé mon âme": "Allâhoumma innaka khalaqta nafsî wa anta tawaffâhâ, laka mamâtouhâ wa mahyâhâ, in ahyaytahâ fahfadhhâ, wa in amattahâ faghfir lahâ. Allâhoumma innî as'alouka l-'âfiyah.",
    "Préserve-moi de Ton châtiment": "Allâhoumma qinî 'adhâbaka yawma tab'athou 'ibâdak.",
    "En Ton nom je meurs et je vis": "Bismika llâhoumma amoûtou wa ahyâ.",
    "Tasbîh avant de dormir": "Soubhâna llâh (33 fois), al-hamdou lillâh (33 fois), Allâhou akbar (34 fois).",
    "Louange pour la nourriture et l'abri": "Al-hamdou lillâhi lladhî at'amanâ wa saqânâ, wa kafânâ, wa âwânâ, fa-kam mimman lâ kâfiya lahoû wa lâ mou'wî.",
    "Les dernières paroles avant de dormir": "Allâhoumma aslamtou nafsî ilayk, wa fawwadtou amrî ilayk, wa wajjahtou wajhî ilayk, wa alja'tou dhahrî ilayk, raghbatan wa rahbatan ilayk, lâ malja'a wa lâ manjâ minka illâ ilayk, âmantou bi-kitâbika lladhî anzalt, wa bi-nabiyyika lladhî arsalt.",
}
# Audio dans douas/ : enregistrements de la Citadelle du musulman (hisnmuslim.com, h*.mp3)
# et versets récités par Mishary Alafasy (q*.mp3). Les enregistrements du matin et du soir
# ne lisent que la formule du matin : on ne les met pas sur les versions du soir.
AUDIO = {
    "Coran 2:255": "h75", "Coran, sourate 112": ("h76", "Écouter les trois sourates"),
    "Coran 2:285-286": "q2-285", "Coran 3:38": "q3-38", "Coran 37:100": "q37-100",
    "Coran 25:74": "q25-74", "Coran 14:40": "q14-40", "Coran 46:15": "q46-15",
    "Le matin, la royauté est à Allah": "h77", "Par Toi nous vivons|matin": "h78",
    "Sayyid al-istighfâr (la meilleure demande de pardon)": "h79", "Protection contre tout mal": "h86",
    "Satisfait d'Allah": "h87", "Allah me suffit": "h83", "Pour la santé": "h82",
    "Ô Vivant, ô Subsistant": "h88", "L'unicité d'Allah": "h92", "Gloire à Allah": "h91",
    "Prière sur le Prophète ﷺ": "h98", "Refuge par les paroles parfaites d'Allah": "h97",
    "Protéger ses enfants (le mauvais œil, le mal)": "h146",
    "En entrant à la maison": "h18", "En sortant de la maison": "h16",
    "Demande de pardon et salutation": "h66", "Nul ne retient ce que Tu donnes": "h67", "Nous n'adorons que Lui": "h68",
    "Tasbîh après la prière": "h69", "Ayat al-Kursi|priere": "h71", "Sourate al-Ikhlâs|priere": ("h70", "Écouter les trois sourates"),
    "Après le Fajr et le Maghrib": "h72", "Après le Fajr : science, subsistance, œuvres": "h73",
    "En allant à la mosquée": "h19", "En entrant à la mosquée": "h20", "En entendant l'adhan": "h22",
    "Après les attestations du muezzin": "h23", "Après l'adhan": "h25", "En sortant de la mosquée": "h21",
    "En montant dans le véhicule": "h206", "L'invocation du voyage": "h207", "Celui qui part, à ceux qui restent": "h211",
    "Ceux qui restent, au voyageur": "h212", "Souhait au voyageur": "h213", "En montant et en descendant": "h214",
    "Refuge par les paroles parfaites d'Allah|voyage": "h216", "Au retour du voyage": "h217",
    'Quand la pluie tombe': 'h172',
    'Après la pluie': 'h173',
    'Quand il pleut trop': 'h174',
    'En entendant le tonnerre': 'h168',
    'Quand le vent souffle': 'h167',
    'Pour demander la pluie': 'h169',
    'Appel au secours (sécheresse)': 'h170',
    'Pour la terre et les bêtes': 'h171',
    'Quand on a mal quelque part': 'h243',
    'En rendant visite au malade': 'h147',
    'Demander sa guérison': 'h148',
    'Le malade gravement atteint': 'h150',
    "Paroles d'unicité pour le malade": 'h152',
    "En se réveillant": "h1", "En se réveillant la nuit": "h2", "Pour la santé et le souffle rendus": "h3", "Coran 3:190-200": "h4",
    "Sourate al-Ikhlâs|sommeil": ("h99", "Écouter les trois sourates"), "Ayat al-Kursi|sommeil": "h100",
    "Les deux derniers versets d'al-Baqara|sommeil": "h101", "En s'allongeant": "h102", "Tu as créé mon âme": "h103",
    "Préserve-moi de Ton châtiment": "h104", "En Ton nom je meurs et je vis": "h105", "Tasbîh avant de dormir": "h106",
    "Louange pour la nourriture et l'abri": "h108", "Les dernières paroles avant de dormir": "h111",
}
for cat, d in DONNEES.items():
    d["l"] = [dict(x) for x in d["l"]]
    for x in d["l"]:
        if not x["ar"]: continue
        ph = PHON.get(f'{x["t"]}|{cat}') or PHON.get(x["src"]) or PHON.get(x["t"])
        assert ph, (cat, x["t"], x["src"])
        x["ph"] = ph
        au = AUDIO.get(f'{x["t"]}|{cat}') or AUDIO.get(x["src"]) or AUDIO.get(x["t"])
        if au: x["au"], x["aut"] = au if isinstance(au, tuple) else (au, "Écouter")

(RACINE / "adhkar.js").write_text(
    "// Généré par outils/adhkar.py : ne pas modifier à la main.\n"
    "// Versets : Tanzil (texte uthmani) et traduction de M. Hamidullah.\n"
    "globalThis.ADHKAR = " + json.dumps(DONNEES, ensure_ascii=False, separators=(",", ":")) + ";\n")
print({k: len(v["l"]) for k, v in DONNEES.items()})
