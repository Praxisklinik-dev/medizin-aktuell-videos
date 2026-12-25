# Brief für die Übersetzung – Laser & KI (4): Regeln, Haftung, Datenschutz

Quelle (Englisch, maßgeblich): sprachen/kilaser4/en.html
Deutsche Fassung (zum Abgleich, Fakten identisch): sprachen/kilaser4/de.html
Vorlage mit Platzhaltern: sprachen/kilaser4/template.html (zeigt, wo jeder Schlüssel steht)
Stil-/Begriffsreferenz derselben Reihe in der Zielsprache (Teil 2, gleiche Labels übernehmen!): sprachen/laserki/<lang>.py
  → dort: TITLE-Schema „Laser e IA (2): …“, glance_h, faq_h, disclaimer, sources_h, readmore, series_label, en_version/de_version, play, play_small, figcaption, in_en, in_en_all.

Aufgabe: Datei sprachen/kilaser4/<lang>.py schreiben (UTF-8, reines Python):
LANG = "<lang>", TITLE, SEO_TITLE, SEO_DESC, FOCUS, SLUG, EXCERPT und ein dict T mit GENAU diesen 104 Schlüsseln
(jeder Wert ein nicht-leerer String; KEIN HTML in Werten; keine Backslashes; keine Anführungszeichen " in TITLE und short_title – typografische Anführungszeichen des Landes verwenden; HTML-Entities wie &amp; für & in Werten verwenden, wenn ein & vorkommt):

lead, glance_h, g1, g2, g3, g4, g5, intro,
h2_1, p1a, p1b, l1a_b, l1a, l1b_b, l1b, p1c, h3_1, p1d, p1e, h3_2, p1f, p1g,
h2_2, p2a, p2b,
h2_3, p3_pre, link_safety, p3_post,
h2_4, p4a, p4b,
h2_5, p5a, p5b,
h2_6, p6_pre, link_aiact, p6_post, l6a, l6b, l6c,
h2_7, p7,
h2_8, q5_1, q5_2, q5_3, q5_4, q5_5, p8_pre, link_companion, p8_mid, link_history, p8_post,
faq_h, q1, a1, q2, a2, q3, a3, q4, a4, q5, a5,
read_h, r1, r2, r3, r4, read_post,
series_h, s3, s4, s1, series_post,
versions_pre, versions_en, versions_mid, versions_de,
disclaimer, short_play, short_note, short_title, short_caption,
sources_h, src1 … src17

Zuordnung zur englischen Quelle (Reihenfolge wie im Text):
- lead = erster fetter Absatz. glance_h = „At a glance“, g1–g5 = die 5 Punkte. intro = Absatz „This is the fourth and final part …“.
- h2_1 = „The AI Act: what applies when?“; p1a, p1b = die beiden folgenden Absätze (p1b endet mit Doppelpunkt). l1a_b = „Stand-alone high-risk AI“ (fett), l1a = Rest des Punktes mit führendem Leerzeichen („ under Annex III …“); l1b_b/l1b ebenso für „AI in regulated products“. p1c = „The AI literacy obligation …“.
- h3_1 = „When is AI in a laser “high-risk”?“; p1d, p1e = die 2 Absätze. h3_2 = „What is still open“; p1f (In December 2025 …), p1g (In Germany, the AI Market Surveillance Act …).
- h2_2 = MDR-Überschrift; p2a, p2b.
- h2_3 = NiSV-Überschrift; p3_pre = Absatz bis „Details on our page“ (ohne Link); link_safety = „Laser safety: who may treat?“; p3_post = Hinweis „(auf Englisch).“ in der Zielsprache mit Schlusspunkt, z. B. it „(in inglese).“, weil die verlinkte Seite nur auf Englisch existiert.
- h2_4 = Haftung; p4a, p4b. h2_5 = Datenschutz; p5a, p5b.
- h2_6 = „What does this mean for patients?“; p6_pre = Absatz bis „see our article“ (ohne Link), link_aiact = „The AI Act and medicine“, p6_post = „(auf Englisch).“. l6a–l6c = die 3 Listenpunkte.
- h2_7 = „Limits of the rules“; p7. h2_8 = „Five questions you can ask“; q5_1–q5_5 = die 5 Fragen.
- p8_pre = „You will find further questions for the preliminary consultation in our“, link_companion = „treatment companion“, p8_mid = „(auf Englisch). How the rules for lasers have developed since the early days is shown in our series“, link_history = „“History of the laser”“ (mit landesüblichen Anführungszeichen), p8_post = „(auf Englisch).“.
- faq_h, q1–q5/a1–a5 = die 5 FAQ.
- read_h = „Read more:“ (wie readmore in laserki), r1–r4 = die 4 Linktexte, read_post = „(alle auf Englisch)“ in der Zielsprache (wie in_en_all in laserki), ohne Punkt.
- series_h = „Series “Lasers & AI”:“ (wie series_label in laserki; & als &amp;), s3 = „Part 3: Precision by algorithm – AI in eye and stone lasers“, s4 = „Part 4 (this article, end of the series)“, s1 = „Back to the start: Part 1 – How AI could change laser treatment“, series_post = „(auf Englisch)“ ohne Punkt.
- versions_pre/versions_en/versions_mid/versions_de = Satz „Dieser Beitrag ist auch auf [Englisch] und [Deutsch] verfügbar“ – versions_pre = Satzanfang, versions_en = „Englisch“, versions_mid = „und“ (ggf. mit Rest), versions_de = „Deutsch“ (OHNE Schlusspunkt, der Punkt steht in der Vorlage). Falls die Satzstellung der Sprache ein Verb am Ende verlangt, dieses in versions_de nach dem Wort anfügen (z. B. tr „… İngilizce ve Almanca olarak da mevcuttur“ → versions_pre „Bu yazı“, versions_en „İngilizce“, versions_mid „ve“, versions_de „Almanca olarak da mevcuttur“).
- disclaimer = „General information, not a substitute for medical or legal advice. This article does not advertise any particular device, treatment or provider. Status: December 2026.“ (wie laserki, aber mit „or legal“ und Dezember 2026).
- short_play = „Play short“, short_note = Datenschutz-Hinweis, short_title = „AI in laser medicine: which rules apply?“ (keine "), short_caption = „The key points in one minute – our short on YouTube (Voice: AI replica of Dr. Görkem Atalay, authorised).“ – Name unverändert.
- sources_h = „Sources“. src1–src17 = die 17 Quellenzeilen in der Reihenfolge der Quelle: Originaltitel der Quelle (Name der Kanzlei/Behörde + Titel) BEIBEHALTEN, nur Zusätze übersetzen: „in force since 27 July 2026“, „(June 2026)“, „(June 2025)“, „(on Commission proposal …)“, „(German)“ / „(2025, in German)“ / „(October 2026, German)“, „(physician-only laser and IPL applications, German)“, „(reporting to BfArM, German)“, „(modernisation of product liability law, German)“, „(update of 7 May 2026 on the AI omnibus)“, „(10 December 2026)“. Alle Ziffern (Daten, Regelungsnummern) exakt beibehalten; Monatsnamen in der Zielsprache. Keine Verlinkung in Werten (die URLs stehen in der Vorlage).

Regeln:
- Natürliche, fachlich korrekte Laiensprache der Zielsprache, keine wörtliche Übersetzung. Rechtsbegriffe in der landesüblichen Form: AI Act = landesübliche Bezeichnung der EU-KI-Verordnung (es „Reglamento de IA“, fr „règlement sur l’IA (AI Act)“, it „AI Act / regolamento sull’IA“, fi „tekoälyasetus“, da „AI-forordningen“, nb „KI-forordningen“, sv „AI-förordningen“, tr „Yapay Zekâ Tüzüğü (AI Act)“), MDR = Medizinprodukteverordnung des Landes, GDPR = landesübliche Bezeichnung der EU-Datenschutz-Grundverordnung (es/fr „RGPD“, it/da/nb/sv „GDPR“, fi „tietosuoja-asetus (GDPR)“, tr „GDPR (AB Genel Veri Koruma Tüzüğü)“ – NICHT das türkische KVKK), „notified body“ = landesüblicher Begriff der benannten Stelle, „CE marking“, „high-risk AI“, „physician-only rule“ = Arztvorbehalt sinngemäß. Deutsche Institutionen mit deutschem Namen + kurzer Erklärung wie in EN (Bundesnetzagentur, BfArM, Bundesärztekammer, Ärztekammern, NiSV, KI-MIG, Bundestag).
- Deutschland-Bezüge bleiben wie in EN („In Germany …“) – nichts ergänzen, nichts weglassen, keine landesspezifischen Zusätze (Ausnahme keine). Keine Dosierungen, keine Heilversprechen, nichts erfinden.
- Alle Zahlen identisch (Daten, Artikel 6, Artikel 9, Regel 11, Klassen IIa/IIb/III, 2024/1689, 2026/1744, 2017/745, 2024/2853, COM(2025) 1023, MDCG 2019-11, MDCG 2025-6). Datumsformat landesüblich (z. B. fr „27 juillet 2026“, fi „27. heinäkuuta 2026“, sv „27 juli 2026“, tr „27 Temmuz 2026“); Ziffern beibehalten, keine Zahlwörter.
- SEO_TITLE ≤ 60 Zeichen INKLUSIVE „ | Medizin Aktuell“ (Vorlage EN: „AI in laser medicine: AI Act, MDR, NiSV, GDPR | Medizin Aktuell“ – kürzen!); SEO_DESC ≤ 155 Zeichen; FOCUS = kurzes Keyword; SLUG nur a-z0-9 und Bindestriche, kurz, in der Zielsprache, eindeutig (z. B. it „ia-laser-ai-act-mdr-gdpr“); EXCERPT = 1–2 Sätze wie der englische Auszug: „The AI Act’s new timetable from 2028, the Medical Device Regulation, Germany’s physician-only rule for lasers, product liability for software and GDPR for skin photos: what applies to AI in laser medicine and what patients should ask. Part 4 of the series “Lasers & AI” (status December 2026).“
- TITLE-Schema wie Teil 2 in laserki/<lang>.py, z. B. it „Laser e IA (4): Regole, responsabilità, protezione dei dati – cosa vale per l’IA nella medicina laser“.
- Keine doppelten Leerzeichen, kein „ .“ vor Satzzeichen.
- Prüfen: cd sprachen/kilaser4 && python3 build.py <lang> muss „<lang>: OK“ melden; Meldungen beheben (Zahlen, Tags, verbotene Reste). Erst fertig melden, wenn OK.
