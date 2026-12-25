# Brief für die Übersetzung – Geschichte des Lasers (4): Augenlaser – vom Truthahn bis SMILE

Quelle (Englisch, maßgeblich): sprachen/augenlaser/en.html
Deutsche Fassung (zum Abgleich, Fakten identisch): sprachen/augenlaser/de.html
Vorlage mit Platzhaltern: sprachen/augenlaser/template.html (zeigt, wo jeder Schlüssel steht – unbedingt lesen)
Stil-/Begriffsreferenz in der Zielsprache (gleiche Labels übernehmen!): sprachen/kilaser4/<lang>.py
  → dort: glance_h, faq_h, read_h, read_post („(alle auf Englisch)“), series_post („(auf Englisch)“), versions_pre/versions_en/versions_mid/versions_de, short_play, short_note, sources_h, link_history (= Name der Serie „Geschichte des Lasers“ in der Zielsprache mit landesüblichen Anführungszeichen – für series_h wiederverwenden).
  Für disclaimer: Kernsatz „Allgemeine Information, ersetzt keine ärztliche Beratung. Stand: Dezember 2026.“ wie in sprachen/sonne/<lang>.py disclaimer (ohne „oder juristische“).

Aufgabe: Datei sprachen/augenlaser/<lang>.py schreiben (UTF-8, reines Python):
LANG = "<lang>", TITLE, SEO_TITLE, SEO_DESC, FOCUS, SLUG, EXCERPT und ein dict T mit GENAU diesen 86 Schlüsseln
(jeder Wert ein nicht-leerer einzeiliger String; KEIN HTML in Werten; keine Backslashes; keine Anführungszeichen " in TITLE und short_title – typografische Anführungszeichen des Landes verwenden; & als &amp;):

lead, glance_h, g1, g2, g3, g4, g5,
h2_1, p1a, p1b, dyk_b, dyk1,
h2_2, p2a, p2b,
h2_3, p3a, p3b,
h2_4, p4a, p4b,
h2_5, p5a, p5b, dyk2,
h2_6, p6a, dyk3, p6c_pre, link_les, in_en,
h2_7, p7a, p7b, p7c,
h2_8, l8a_pre, link_keratoconus, l8a_post, l8b, l8c, l8d,
faq_h, q1, a1, q2, a2, q3, a3, q4, a4, q5, a5,
series_h, s3, s4, s5, series_post,
read_h, r1, r2, r3, r4, read_post,
versions_pre, versions_en, versions_mid, versions_de,
disclaimer, short_play, short_note, short_title, short_caption,
sources_h, src1 … src12

Zuordnung zur englischen Quelle (Reihenfolge wie im Text):
- lead = erster fetter Absatz („On the day after Thanksgiving 1981 …“). glance_h = „At a glance“; g1–g5 = die 5 Punkte des Kastens.
- h2_1 = „Thanksgiving 1981: A turkey in the lab“; p1a, p1b = die 2 Absätze. dyk_b = „Did you know?“ (fett, wird 3-mal eingesetzt, immer derselbe Wert); dyk1 = Rest des Absatzes („The three IBM researchers were honoured … December 1982.“) OHNE führendes Leerzeichen.
- h2_2 = „1983: From cartilage to cornea“; p2a, p2b.
- h2_3 = „PRK: The first laser eye treatment in humans“; p3a, p3b.
- h2_4 = „LASIK: Laser under the flap“; p4a, p4b.
- h2_5 = „Femtosecond: An accident with consequences“; p5a, p5b; dyk2 = Rest des Absatzes „The technique that makes … optical tweezers.“
- h2_6 = „SMILE: no flap, through a small incision“; p6a = Absatz „The next step did away …“; dyk3 = „One of the first larger studies came from Germany … September 2016.“; p6c_pre = Absatz „Today PRK and related surface procedures … is given on our page“ (Text VOR dem Link, ohne Link); link_les = „Laser eye surgery“ (Linktext in der Zielsprache); in_en = „(auf Englisch)“ in der Zielsprache OHNE Punkt – wird nach JEDEM Link auf eine nur englisch vorhandene Seite eingesetzt (2-mal, derselbe Wert; der Punkt steht in der Vorlage).
- h2_7 = „What surveys after LASIK show“; p7a, p7b, p7c = die 3 Absätze.
- h2_8 = „What does this mean for patients?“; l8a_pre = „Have a thorough eye examination beforehand. A thin or cone-shaped cornea, for example in“ (Text vor dem Link), link_keratoconus = „keratoconus“ (Fachbegriff in der Zielsprache), l8a_post = „, can rule out certain procedures.“ – ein Satzzeichen, das direkt nach dem Link folgen soll, an den ANFANG von l8a_post setzen (der Build entfernt das Leerzeichen zwischen „(auf Englisch)“ und dem Satzzeichen automatisch). l8b, l8c, l8d = die 3 weiteren Listenpunkte (l8d: „In Germany … statutory health insurance; other countries have their own rules.“ – Deutschland-Bezug beibehalten, nichts über das Zielland ergänzen).
- faq_h = „Frequently asked questions“; q1–q5 / a1–a5 = die 5 Fragen und Antworten.
- series_h = „Series "History of the laser":“ → Serienname wie link_history in kilaser4/<lang>.py, mit Doppelpunkt am Ende (z. B. it „Serie «Storia del laser»:“). s3 = „Back to Part 3: The breakthrough – selective photothermolysis“, s4 = „Part 4: Laser eye surgery – from a turkey to SMILE (this article)“ – also der eigene Titel in der Zielsprache plus „(dieser Beitrag)“ in der Zielsprache, s5 = „Continue to Part 5: Fractional lasers and the present day“, series_post = „(auf Englisch)“ ohne Punkt (wie series_post in kilaser4).
- read_h = „Read more:“ (wie read_h in kilaser4), r1 = „Laser medicine overview“, r2 = „Laser eye surgery“, r3 = „How lasers work“, r4 = „Treatment companion“, read_post = „(alle auf Englisch)“ ohne Punkt (wie read_post in kilaser4).
- versions_pre/versions_en/versions_mid/versions_de = Satz „Dieser Beitrag ist auch auf [Englisch] und [Deutsch] verfügbar“ wie in kilaser4/<lang>.py (OHNE Schlusspunkt, der steht in der Vorlage).
- disclaimer = „General information, not a substitute for medical advice. Last updated: December 2026.“
- short_play = „Play Short“, short_note = „The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.“, short_title = „Laser eye surgery began with a turkey“ (keine "), short_caption = „The key points in under a minute – our YouTube Short (in German; English transcript in the video description; AI-generated voice-over).“ – sinngemäß in der Zielsprache, Hinweis „auf Deutsch“ beibehalten.
- sources_h = „Sources“. src1–src12 = die 12 Quellenzeilen in der Reihenfolge der Quelle: Originaltitel und Autoren/Zeitschrift/Band/Seiten/Jahr BEIBEHALTEN (z. B. „Trokel SL, Srinivasan R, Braren B: Excimer Laser Surgery of the Cornea. American Journal of Ophthalmology 96(6), 710–715 (1983)“), nur Zusätze übersetzen: „(October 2016)“ → Monatsname in der Zielsprache, „(PROWL study results)“ → Zielsprache, „EyeNet: A Look at LASIK – Past, Present and Future (2009)“ Titel beibehalten. Alle Ziffern in den Quellen exakt beibehalten. Keine Verlinkung in Werten (die URLs stehen in der Vorlage).

Regeln:
- Natürliche, fachlich korrekte Laiensprache der Zielsprache, keine wörtliche Übersetzung. Fachbegriffe landesüblich: Excimerlaser, Hornhaut (Kornea), Photoablation, photorefraktive Keratektomie (PRK), LASIK, Femtosekundenlaser, Flap (Hornhautlamelle – landesüblich, in vielen Sprachen bleibt „flap“), Mikrokeratom, Lentikel, SMILE (Small Incision Lenticule Extraction – Name beibehalten), Epithel, Netzhaut, Kurz-/Weitsichtigkeit, Brechkraft, Fehlsichtigkeit, Keratokonus, trockene Augen, Halos, chirped pulse amplification (Fachbegriff beibehalten, ggf. landesüblich erläutert nicht nötig), optische Pinzette, Nobelpreis für Physik, National Medal of Technology and Innovation (Name beibehalten), Food and Drug Administration (FDA), National Eye Institute, US Department of Defense, US Navy, American Journal of Ophthalmology, British Journal of Ophthalmology, JAMA Ophthalmology (Namen beibehalten), Thanksgiving (beibehalten), Thomas J. Watson Research Center (beibehalten).
- Alle Zahlen identisch (1981, 27 November 1981, 193, 532, 1983, 20 May 1983, 20 July 1983, 1987, 1988, 1995, 1950, 20 June 1989, 1990, 1999, 1994, 2001, 1980s, 2018, 2011, 91, September 2016, 262, 21 to 52, 312, 21 to 57, 5 (five practices), 2017, 95, 46, 28, 1, 1982, 2026 usw.). Datumsformat landesüblich (z. B. fr „27 novembre 1981“, fi „27. marraskuuta 1981“, sv „27 november 1981“, tr „27 Kasım 1981“); Ziffern beibehalten, keine Zahlwörter für Jahre/Prozent. „Early 1990s“/„1980s“ landesüblich (z. B. es „años ochenta“ ist NICHT erlaubt – Ziffern verwenden: „los años 1980“ / „anni 1980“ / „1980-luvulla“ / „1980’erne“ / „1980-årene“ / „1980-talet“ / „1980’li yıllar“ / „années 1980“). Prozent landesüblich („95 %“ mit geschütztem Leerzeichen in fr/fi/nb/sv/da; „%95“ in tr; „95 %“ es/it). „fractions of a micrometre“, „a few micrometres“, „a few millimetres“, „five practices“, „one to six months“, „three to six months“, „three months“, „six-month“, „a week“, „more than twice“ dürfen als Zahlwörter bleiben, wie im Original – NICHT als Ziffern (sonst stimmt die Zahlenprüfung nicht). „quadrillionth“ sinngemäß (Billiardstel – landesüblich, z. B. fr „millionième de milliardième“ oder „10 puissance moins 15“ NICHT, keine Ziffern ergänzen).
- Namen (Rangaswamy Srinivasan, James Wynne, Samuel Blum, Stephen Trokel, Bodil Braren, Theo Seiler, Marguerite McDonald, José Barraquer, Gholam Peyman, Ioannis Pallikaris, Detao Du, Gérard Mourou, Ron Kurtz, Tibor Juhasz, Donna Strickland, Arthur Ashkin, Walter Sekundo, Marburg, Erfurt, Baltimore) und Kürzel (IBM, PRK, LASIK, SMILE, FDA, PROWL, PROWL-1, PROWL-2, Nd:YAG, JAMA) müssen exakt so vorkommen, gleich oft wie im Englischen.
- Nichts ergänzen, nichts weglassen, keine landesspezifischen Zusätze, keine Dosierungen, keine Heilversprechen, nichts erfinden.
- SEO_TITLE ≤ 60 Zeichen INKLUSIVE „ | Medizin Aktuell“ (EN-Vorbild: „History of the laser (4): Laser eye surgery | Medizin Aktuell“ – ggf. kürzen!); SEO_DESC ≤ 155 Zeichen; FOCUS = kurzes Keyword (z. B. es „historia cirugía láser ocular“ oder „láser ocular historia“); SLUG nur a-z0-9 und Bindestriche, kurz, in der Zielsprache, eindeutig – da/nb/sv und es/it dürfen NICHT denselben Slug haben, deshalb Sprachkürzel-freie, aber unterschiedliche Formen wählen (z. B. da „laserens-historie-4-oejenlaser“, nb „laserens-historie-4-oyelaser“, sv „laserns-historia-4-ogonlaser“, es „historia-del-laser-4-cirugia-laser-ocular“, it „storia-del-laser-4-chirurgia-laser-occhi“, fr „histoire-du-laser-4-chirurgie-laser-yeux“, fi „laserin-historia-4-silmalaser“, tr „lazerin-tarihi-4-goz-lazeri“).
- EXCERPT = 1–2 Sätze wie der englische Auszug: „A piece of turkey cartilage at IBM in 1981, calf eyes in 1983, then PRK, LASIK, femtosecond lasers and SMILE: the story of laser eye surgery. Part 4 of the series.“
- TITLE-Schema wie EN-Titel sinngemäß, z. B. it „Storia del laser (4): Chirurgia laser degli occhi – dal tacchino alla SMILE“, fr „Histoire du laser (4) : La chirurgie oculaire au laser – de la dinde à SMILE“.
- Keine doppelten Leerzeichen, kein „ .“/„ ,“ vor Satzzeichen, keine Zeilenumbrüche in Werten.
- Prüfen: cd sprachen/augenlaser && python3 build.py <lang> muss „<lang>: OK“ melden; Meldungen beheben (Zahlen, Tags, verbotene Reste, Leerzeichen vor Satzzeichen). Erst fertig melden, wenn OK. Nur die Datei <lang>.py anlegen/ändern, sonst nichts.
