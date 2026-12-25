# Brief für die Übersetzung – „Zombiezellen“ entfernen: Wo die Senolytika-Forschung 2026 steht

Quelle (Englisch, maßgeblich): sprachen/senolytika/en.html
Deutsche Fassung (zum Abgleich, Fakten identisch): sprachen/senolytika/de.html
Vorlage mit Platzhaltern: sprachen/senolytika/template.html (zeigt, wo jeder Schlüssel steht – unbedingt lesen)
Stil-/Begriffsreferenz in der Zielsprache (gleiche Labels übernehmen!): sprachen/sonne/<lang>.py
  → dort: faq_h, ev_h, ev_badge („mittlere Verlässlichkeit“), ev1_b–ev4_b (Untersucht an / Studientyp / Dauer / Finanzierung), versions_pre/versions_en/versions_mid/versions_de, disclaimer-Stil, short_play, short_note, short_caption, sources_h.
  Für in_en („(auf Englisch)“ ohne Punkt): wie read_post/series_post in sprachen/kilaser4/<lang>.py, aber Singular, z. B. it „(in inglese)“, fr „(en anglais)“, tr „(İngilizce)“.

Aufgabe: Datei sprachen/senolytika/<lang>.py schreiben (UTF-8, reines Python):
LANG = "<lang>", TITLE, SEO_TITLE, SEO_DESC, FOCUS, SLUG, EXCERPT und ein dict T mit GENAU diesen 78 Schlüsseln
(jeder Wert ein nicht-leerer einzeiliger String; KEIN HTML in Werten; keine Backslashes; keine Anführungszeichen " in TITLE und short_title – typografische Anführungszeichen des Landes verwenden; & als &amp;):

lead, short_b, short_p,
h2_1, p1a, p1b_pre, link_senescence, in_en, p1b_mid, link_senolytics, p1b_post,
h2_2, l1_b, l1_pre, link_menopause, l1_post, l2_b, l2, l3_b, l3, l4_b, l4, p2,
h2_3, p3_pre, p3_mid, link_dxa, p3_post,
h2_4, p4, h2_5, p5, h2_6, p6, h2_7, p7, h2_8, p8, h2_9, p9,
faq_h, q1, a1, q2, a2, q3, a3, q4, a4_pre, link_comparison,
ev_h, ev_badge, ev1_b, ev1, ev2_b, ev2, ev3_b, ev3, ev4_b, ev4, ev_note,
disclaimer, short_play, short_note, short_title, short_caption,
hub_b, hub_link, versions_pre, versions_en, versions_mid, versions_de,
sources_h, src1, src2, src3, src4, src5

Zuordnung zur englischen Quelle (Reihenfolge wie im Text):
- lead = erster fetter Absatz („Hardly any concept …“). short_b = „In short:“ (fett, mit Doppelpunkt), short_p = Rest des Absatzes.
- h2_1 = „What are senescent cells?“; p1a = Absatz „Cells that are too badly damaged …“ (enthält „zombie cells“ in landesüblichen Anführungszeichen).
- p1b_pre = Absatz „The state itself,“ – Text VOR dem Link „senescence“ (Komma gehört dazu); link_senescence = „senescence“ (Linktext, Fachbegriff in der Zielsprache); in_en = „(auf Englisch)“ in der Zielsprache OHNE Punkt – wird in der Vorlage nach JEDEM Link auf eine englische Seite eingesetzt (6-mal, immer derselbe Wert); p1b_mid = Text nach „senescence“ bis vor „Senolytics“ („, is not harmful in principle … inflammatory signals.“ – beginnt also mit Komma, falls die Sprache das verlangt, sonst ohne); link_senolytics = „Senolytics“ (Linktext); p1b_post = Rest „are meant to reduce this burden selectively – … continuous therapy.“
  Achtung Satzbau: In der Vorlage steht `[[p1b_pre]] <a>[[link_senescence]]</a> [[in_en]] [[p1b_mid]] <a>[[link_senolytics]]</a> [[in_en]] [[p1b_post]]` – jeweils mit Leerzeichen dazwischen. Ein Satzzeichen, das direkt nach dem Link folgen soll (Komma, Punkt, Doppelpunkt), an den ANFANG des folgenden Schlüssels setzen (z. B. p1b_mid = „, ist grundsätzlich nicht schädlich: …“); der Build entfernt das Leerzeichen zwischen „(auf Englisch)“ und dem Satzzeichen automatisch. Gleiches gilt für l1_post, p3_post.
- h2_2 = „The evidence in humans“; l1_b = „Dasatinib plus quercetin (D+Q), bone:“ (fett); l1_pre = „in a randomised phase 2 trial at the Mayo Clinic with 60 women after the“; link_menopause = „menopause“; l1_post = „, D+Q missed the primary endpoint … at the wrist.“ (Satzzeichen beachten wie oben). l2_b = „D+Q, Alzheimer's disease:“, l2 = Rest (ohne führendes Leerzeichen). l3_b = „Fisetin:“, l3 = Rest. l4_b = „UBX0101 (knee osteoarthritis):“, l4 = Rest. p2 = Absatz „The bone trial ran for 20 weeks …“.
- h2_3 = „The bone trial in detail“; p3_pre = „The Mayo trial was published in“ (Text vor dem kursiven „Nature Medicine“, das in der Vorlage steht); p3_mid = Text nach „Nature Medicine“ bis vor den Link „bone density“ („in 2024 and is registered as NCT04313634. … bone resorption fell in the short term, and“); link_dxa = „bone density“; p3_post = „at the forearm was 2.7 per cent higher after 20 weeks. No serious adverse events occurred.“
- h2_4 = „Why a cancer drug of all things?“, p4. h2_5 = „New approaches“, p5. h2_6 = „Limitations of the studies so far“, p6. h2_7 = „What does this mean for patients?“, p7. h2_8 = „Conclusion“, p8. h2_9 = „What happens next?“, p9.
- faq_h = „Frequently asked questions“; q1–q4 = die 4 Fragen, a1–a3 = die 3 ersten Antworten; a4_pre = 4. Antwort bis „More in our comparison“ (ohne Link), link_comparison = „Senolytics or rapamycin“ (Linktext). Der Schlusspunkt steht in der Vorlage nach [[in_en]].
- ev_h = „How reliable is the study?“, ev_badge = „Moderate reliability“ (wie sonne), ev1_b = „Studied in“, ev1 = „humans (60 healthy postmenopausal women; plus smaller studies, e.g. 5 people with Alzheimer's)“, ev2_b = „Study type“, ev2 = „randomised, controlled, open-label (phase 2)“, ev3_b = „Duration“, ev3 = „20 weeks“, ev4_b = „Funding“, ev4 = „US National Institutes of Health (NIH)“, ev_note = „Primary endpoint missed; …“.
- disclaimer = „Note: This article is for general information only and does not replace medical advice. Dasatinib is a prescription-only cancer drug with relevant side effects. Last updated: December 2026.“ (Kernsatz „Allgemeine Information, ersetzt keine ärztliche Beratung“ wie in sonne/<lang>.py disclaimer).
- short_play = „Play short“, short_note = Datenschutz-Hinweis, short_title = „Removing “zombie cells”?“ (keine "), short_caption = „The key points in one minute – our short on YouTube (Voice: AI replica of Dr. Görkem Atalay, authorised).“ – Name unverändert.
- hub_b = „More on this topic:“, hub_link = „Longevity in 2026 – what research really shows“ (Zahl 2026 beibehalten).
- versions_pre/versions_en/versions_mid/versions_de = Satz „Dieser Beitrag ist auch auf [Englisch] und [Deutsch] verfügbar“ wie in sonne/<lang>.py (OHNE Schlusspunkt, der steht in der Vorlage).
- sources_h = „Sources“. src1–src5 = die 5 Quellenzeilen: Originaltitel BEIBEHALTEN (Mayo Clinic …, Lifespan.io …, Longevity Next …, Farr JN et al. … Nat Med 2024;30:2605-12,), nur Zusätze übersetzen: „(Nature Medicine, 2024)“ bleibt, „(2025)“ bleibt, „(updated 21.09.2026)“ → „aktualisiert“ in der Zielsprache mit landesüblichem Datumsformat, „(05.08.2026)“ landesüblich. src5 endet wie im Original mit Komma (danach folgt in der Vorlage der PubMed-Link). Keine Verlinkung in Werten.

Regeln:
- Natürliche, fachlich korrekte Laiensprache der Zielsprache, keine wörtliche Übersetzung. Fachbegriffe landesüblich: Senolytika, seneszente Zellen, Tyrosinkinase-Hemmer, Flavonoid, Knochenresorptions-/Knochenbildungsmarker (CTx, P1NP), Knochendichte, Nahrungsergänzungsmittel, Subgruppenanalyse, primärer Endpunkt, randomisiert, offen (open-label), Phase 2, Osteoporose, Kniearthrose, aktinische Keratose, CAR-T-Zellen, Senomorphika. Wirkstoffnamen (Dasatinib, Quercetin, Fisetin, Rapamycin) in der landesüblichen Schreibweise (z. B. tr dasatinib/kuersetin, es dasatinib/quercetina, fi dasatinibi/kversetiini).
- Alle Zahlen identisch (60, 5, 20, 28, 70–82, 12, 4,1 %, 7,7 %, 16, 2,7 %, 2024, 2025, 2026, NCT04313634, UBX0101, RLS-1496, p16, COVID-19, Phase 1/2). Dezimaltrennzeichen landesüblich (fr/es/it/fi/da/nb/sv/tr: Komma, also 4,1 / 7,7 / 2,7); Prozent landesüblich („4,1 %“ mit geschütztem Leerzeichen in fr/fi/nb/sv/da; „%4,1“ in tr; „4,1 %“ es/it). „two and four weeks“ und „twelve weeks“ dürfen als Zahlwörter bleiben, wie im Original. Namen D+Q, P1NP, CTx, NCT04313634, UBX0101, RLS-1496, p16, NIH, Mayo (Clinic), Unity Biotechnology, Rubedo (Life Sciences), Longevity Next, SASP, COVID-19 müssen exakt so vorkommen, gleich oft wie im Englischen.
- Nichts ergänzen, nichts weglassen, keine landesspezifischen Zusätze, keine Dosierungen, keine Heilversprechen, nichts erfinden. Name „Dr. Görkem Atalay“ unverändert.
- SEO_TITLE ≤ 60 Zeichen INKLUSIVE „ | Medizin Aktuell“ (EN-Vorbild: „Senolytics 2026: State of Research on Zombie Cells | Medizin Aktuell“ – kürzen!); SEO_DESC ≤ 155 Zeichen; FOCUS = kurzes Keyword (z. B. es „senolíticos“); SLUG nur a-z0-9 und Bindestriche, kurz, in der Zielsprache, eindeutig (z. B. it „senolitici-cellule-zombie-2026“); EXCERPT = 1–2 Sätze wie der englische Auszug: „Senolytics are intended to selectively eliminate aged, pro-inflammatory cells. After promising animal experiments, results in humans have so far been mixed – with some interesting exceptions.“
- TITLE wie EN-Titel sinngemäß, z. B. it „Eliminare le “cellule zombie”: a che punto è la ricerca sui senolitici nel 2026“.
- Keine doppelten Leerzeichen, kein „ .“/„ ,“ vor Satzzeichen, keine Zeilenumbrüche in Werten.
- Prüfen: cd sprachen/senolytika && python3 build.py <lang> muss „<lang>: OK“ melden; Meldungen beheben (Zahlen, Tags, verbotene Reste, Leerzeichen vor Satzzeichen). Erst fertig melden, wenn OK. Nur die Datei <lang>.py anlegen/ändern, sonst nichts.
