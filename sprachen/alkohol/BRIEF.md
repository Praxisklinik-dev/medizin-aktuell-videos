# Brief für die Übersetzung (Mythos-Check „Wärmt Alkohol bei Kälte?“)

Quelle (Englisch, maßgeblich): sprachen/alkohol/en.html
Deutsche Fassung (zum Abgleich, Fakten identisch): sprachen/alkohol/de.html
Vorlage mit Platzhaltern: sprachen/alkohol/template.html
Stil-/Begriffsreferenz derselben Reihe in der Zielsprache (gleiche Labels übernehmen!): sprachen/kopf/<lang>.py

Aufgabe: Datei sprachen/alkohol/<lang>.py schreiben, exakt im Format von sprachen/kopf/<lang>.py:
LANG, TITLE, SEO_TITLE, SEO_DESC, FOCUS, SLUG, EXCERPT und ein dict T mit GENAU diesen Schlüsseln
(jeder Wert ein nicht-leerer String, kein HTML außer wo angegeben, keine Backslashes, keine Anführungszeichen " in TITLE):

lead, verdict_label, verdict, short, glance_h, g1, g2, g3, g4, g5,
h2_1, p1a, p1b,
h2_2, p2a_b, p2a, p2b_b, p2b, p2c_b, p2c, p2d_b, p2d, p2e_b, p2e,
h2_3, p3a, p3b, read_pre, link_head, read_mid, link_cold, read_post,
versions_pre, versions_en, versions_mid, versions_de,
faq_h, q1, a1, q2, a2, q3, a3, q4, a4,
disclaimer, short_play, short_note, short_caption, sources_h,
s_reviewed, d_2024_02_16, s_german_bzga, in_german, d_2024_12_03

Zuordnung zur englischen Quelle:
- lead = erster fetter Absatz. verdict_label/verdict = Urteil „False“ (Label und Wert wie in kopf/<lang>.py). short = Absatz „In short: …“.
- glance_h = „At a glance“, g1–g5 = die 5 Listenpunkte.
- h2_1 = „Where the myth comes from“, p1a/p1b = die beiden Absätze.
- h2_2 = „What the research shows“; p2a_b…p2e_b = die fetten Satzanfänge („The warm feeling is deceptive.“ usw., mit Punkt), p2a…p2e = der Rest des jeweiligen Absatzes (5 Absätze: deceptive / cold defence / sense of cold / hypothermia / limits of the data).
- h2_3 = „What this means for you“; p3a = erster Absatz. p3b = zweiter Absatz BIS EINSCHLIESSLICH „… call 112 (the EU emergency number).“ – OHNE den Satz „Read more about the cold…“.
- read_pre / link_head / read_mid / link_cold / read_post bilden zusammen den Satz „Read more about the cold in our myth checks [“Do you lose most heat through your head?”] and [“Does cold weather make you sick?”] .“ Der erste Link zeigt auf die Fassung in der Zielsprache (kein Sprachhinweis), der zweite auf die englische Fassung → beim zweiten Link in read_post den Hinweis „(auf Englisch)“ in der Zielsprache und den Schlusspunkt setzen, z. B. read_post = "(in inglese)." ; read_mid = "e"; read_pre = "Altro sul freddo nei nostri miti e realtà". Keine leeren Werte.
- versions_pre/versions_en/versions_mid/versions_de: Satz „Dieser Beitrag ist auch auf [Englisch] und [Deutsch] verfügbar“ (ohne Schlusspunkt in versions_de, der Punkt steht in der Vorlage) – wie in kopf/<lang>.py.
- faq_h, q1–q4/a1–a4 = FAQ. disclaimer = „This article is for general information only and does not replace medical advice.“
- short_play/short_note/short_caption = Video-Texte wie in kopf/<lang>.py (Name „Dr. Görkem Atalay“ unverändert).
- sources_h = „Sources“. s_reviewed = „reviewed August 2026“ übersetzt; d_2024_02_16 = Datum 16. Februar 2024 landesüblich; s_german_bzga = „German, citing the BZgA“ übersetzt; in_german = „German“/„auf Deutsch“ wie in kopf; d_2024_12_03 = 3. Dezember 2024 landesüblich.

Regeln:
- Natürliche, fachlich korrekte Laiensprache der Zielsprache, keine wörtliche Übersetzung; medizinische Begriffe in landesüblicher Form (Unterkühlung = Hypothermie-Begriff des Landes, Unterzuckerung, Blutgefäße der Haut usw.).
- Alle Fakten, Zahlen, Institutionen (Cleveland Clinic, BZgA, CDC) identisch; Zahlen beibehalten: 2001 (Winter 2001, Philadelphia), „two of the three people“, 112. Keine Dosierungen, keine Heilversprechen, nichts erfinden.
- Notruf: „112 (EU-Notrufnummer)“ beibehalten. nb: zusätzlich „I Norge: ring 113.“ anfügen. tr: Hinweis, dass 112 auch in der Türkei gilt. Andere Sprachen: keine Zusatznummern.
- Kulturbezug: Glühwein/Grog/Punsch, Weihnachtsmarkt, Skifahren – landesüblich benennen (z. B. sv glögg, fi glögi, da gløgg, nb gløgg, fr vin chaud, es vino caliente, it vin brulé, tr sıcak şarap), „alcohol-free punch“ als alkoholfreier Punsch/Kinderpunsch.
- Reihenbezeichnung im TITLE wie in kopf/<lang>.py (Mito o realidad / Vrai ou faux / Mito o realtà / Myyttitarkistus / Mytetjek / Mytesjekk / Mytkoll / Efsane kontrolü).
- SEO_TITLE ≤ 60 Zeichen INKLUSIVE „ | Medizin Aktuell“; SEO_DESC ≤ 155 Zeichen; FOCUS = kurzes Keyword; SLUG nur a-z0-9 und Bindestriche, kurz, in der Zielsprache; EXCERPT = 1–2 Sätze wie der englische Auszug: „Alcohol only creates a feeling of warmth: it widens skin blood vessels, so the body loses more heat and cools down. Our verdict: false.“
- Keine Anführungszeichen " innerhalb der Werte (typografische Anführungszeichen des Landes verwenden), kein Backslash, kein <script>, keine Links in Werten.
- Prüfen: python3 sprachen/alkohol/build.py <lang> muss „OK“ melden; Meldungen beheben (Zahlen, Tags, doppelte Leerzeichen).
