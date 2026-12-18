# Suchlücken schließen + Lexikon-Verlinkung – 23.11.2026

Auftrag Dr. Görkem Atalay vom 23.11.2026 („alles umsetzen, Effektivität erhöhen“). Anlass: interne Suchen nach „Darmgesundheit“, „EMRI“ (= MRT/MRI) und „Medizinische Apparate“ ohne passenden Treffer.

## Vorprüfung (wp_search, status any)
Gesucht: Magnetresonanztomographie, MRT, MRI scan, Computertomographie, computed tomography, CT scan, Darmflora, Darmgesundheit, microbiome, Untersuchungsverfahren. Ergebnis: keine eigenständigen Seiten zu MRT, CT, Darmflora oder einem Verfahrensvergleich (nur Kurzeinträge auf den Buchstabenseiten: magnetresonanztomographie-mrt, computertomographie-ct, mikrobiom). Daher alle 4 Themen neu angelegt.

## Neue Seiten (alle publish, HTTP 200, .ma-faq vorhanden, Slugs ohne „-2“)
| Thema | DE-ID | DE-URL | EN-ID | EN-URL |
|---|---|---|---|---|
| MRT (Magnetresonanztomographie) | 17972 | /medizin-lexikon/m/mrt/ | 17979 | /en/medical-encyclopedia/m/mri-scan/ |
| CT (Computertomographie) | 17971 | /medizin-lexikon/c/ct/ | 17981 | /en/medical-encyclopedia/c/ct-scan/ |
| Darmflora (Darmmikrobiom) inkl. „Was bedeutet Darmgesundheit?“ | 17973 | /medizin-lexikon/d/darmflora/ | 17983 | /en/medical-encyclopedia/g/gut-microbiome/ |
| Untersuchungsverfahren im Vergleich (Röntgen, Ultraschall, MRT, CT, EKG) | 17974 | /medizin-lexikon/u/untersuchungsverfahren-vergleich/ | 17984 | /en/medical-encyclopedia/m/medical-imaging-compared/ |

- Format exakt nach Röntgen 15343 / X-ray 15351 (CSS per dry_run gegen 17836 identisch, 2132 Bytes): Brotkrumen, Fachgebiet + „auch:“-Zeile, Kurzantwort, H2-Abschnitte, „Was bedeuten auffällige Befunde?“, ma-warn, ma-faq (je 4 Fragen), Verwandte Begriffe, Quiz-CTA, Quellen (verlinkt), Hinweis, JSON-LD.
- Wortzahl (sichtbar in div.ma-term): MRT 865/883, CT 801/895, Darmflora 831/899, Vergleich 769/878 (DE/EN).
- Prüfskript: keine Backslashes, genau 1 Script (ld+json), kein JS, HTML wohlgeformt, alle Lexikon-Anker gegen de2en_map.json geprüft, SEO-Titel ≤ 60 Zeichen + „| Medizin Aktuell“, Beschreibung ≤ 155, HWG-Wortscan ohne Treffer. Darmflora ohne Produkt-/NEM-Empfehlung; Probiotika nur Definition (ISAPP) + „Nutzen für viele Anwendungen nicht belegt“; Stuhltests „kein gesicherter Nutzen“.
- Vergleichsseite mit Tabelle (Strahlung, Dauer, Eignung) und Links auf Röntgen 15343, Sonographie 15165, MRT 17972, CT 17971, EKG 7016, Belastungs-EKG 15877, Langzeit-EKG 15784 (EN analog 15351, 15173, 17979, 17981, 7022, 15887, 15792).
- Meta: ma_lang de/en; EN ma_translation_of = DE-ID (als Text gespeichert). Polylang hat Sprachen/Übersetzungsgruppen gesetzt.
- Anlage über 4 Subagenten, ohne Fehler, keine 502.

## Quellen (per WebSearch/WebFetch geprüft 23.11.2026)
- BfS MRT: https://www.bfs.de/DE/themen/ion/anwendung-medizin/diagnostik/alternativ/mrt.html (EN: …/EN/topics/ion/medicine/diagnostics/alternative/magnetic-resonance.html)
- BfS Dosiswerte/Röntgenpass (Thorax 0,04; CT Kopf 2, Thorax 5, Bauch 10 mSv): https://www.bfs.de/DE/themen/ion/anwendung-medizin/diagnostik/roentgen/roentgenpass.html
- BfS Häufigkeit/Exposition (CT/Angio/Intervention fast 90 % der Kollektivdosis bei ca. 15 % der Untersuchungen): https://www.bfs.de/DE/themen/ion/anwendung-medizin/diagnostik/roentgen/haeufigkeit-exposition.html
- BfS Ultraschall, BfS X-ray procedure (EN)
- NHS MRI scan (15–60 min), NHS CT scan (10–20 min), NHS ECG (Belastungs-EKG 40–60 min, Langzeit 24–48 h bis 7 Tage)
- gesundheit.gv.at Lexikon Darmflora
- Fan & Pedersen, Nat Rev Microbiol 2021 (nature.com/articles/s41579-020-0433-9) – per WebSearch bestätigt, Abruf durch Cookie-Sperre blockiert
- Hill et al., ISAPP-Konsens Probiotika 2014 (PubMed 24912386) – per WebSearch bestätigt, PubMed-Abruf durch reCAPTCHA blockiert
- BfS-Glossar CT nicht abrufbar (Rate-Limit) → nicht verwendet

## Gesetzte Hinweis-Links (ma-hub-link, vor „Quellen“/„Sources“, expected_count 1, verified)
| Seite | Link auf |
|---|---|
| Röntgen 15343 (DE) | Untersuchungsverfahren im Vergleich |
| Sonographie 15165 (DE) | Untersuchungsverfahren im Vergleich |
| Reizdarmsyndrom 3051 (DE) | Darmflora |
| X-ray imaging 15351 (EN) | Medical imaging compared |
| Ultrasonography 15173 (EN) | Medical imaging compared |
| Irritable bowel syndrome 4934 (EN) | Gut microbiome |

## Teil 2: Lexikon-Verlinkung neuer Beiträge (09.–23.11.2026, 48 Beiträge DE+EN)
55 Links in 20 Beiträgen (je wp_replace_in_post, expected_count 1, verified; alle Ziele gegen Map geprüft; nicht in Überschriften/FAQ/Quellen). WUNDREPAIR-Beiträge 4648, 1658, 2290, 4695 nicht angefasst.

**DE (29 Links, 10 Beiträge):**
- 17930 Vitamin C: vitamin-c, husten, erkaltung
- 17389 Laser-Pflege: hautbarriere, postinflammatorische-hyperpigmentierung, dexpanthenol
- 16956 10 % Gehirn: magnetresonanztomographie-mrt, schlaganfall, neuroplastizitat
- 16139 Schwimmen: ertrinken, seitenstechen, hypoglykamie
- 15930 Zukunft der Medizin 2: hereditares-angioodem, bradykinin, hepatitis-b
- 15873 Zucker: adhs, metaanalyse, aspartam
- 15584 Rasieren: haarfollikel, pubertat (+1 vorhanden)
- 12382 Laser-Mythen 5: pikosekundenlaser, dermis, q-switch-laser
- 12377 Laser-Mythen 4: melanin, diodenlaser, netzhaut
- 15213 Kälte: erkaltung, rhinoviren (+1 vorhanden)
- Bereits ≥ 2 Links: 17548, 15443, 15433, 15399, 15398. Nicht geprüft (Limit): 3776, 12372, 15039, 3774, 12367, 12362, 14785, 3773, 14470.

**EN (26 Links, 10 Beiträge):**
- 17932 Vitamin C: vitamin-c, common-cold, diarrhoea
- 17392 Laser aftercare: post-inflammatory-hyperpigmentation, skin-barrier, ceramides
- 16958 10 % brain: neuron, stroke, neuroplasticity
- 16141 Swimming: drowning, side-stitch, hypoglycaemia
- 15875 Sugar: adhd, sweeteners, meta-analysis
- 15586 Shaving: hair-follicle, puberty
- 12383 Laser myths 5: picosecond-laser, dermis, q-switched-laser
- 12378 Laser myths 4: ipl-intense-pulsed-light, diode-laser, melanin
- 15215 Cold weather: rhinoviruses, common-cold
- 4776 AI mental health: psychotherapy, cognitive-behavioural-therapy, generalised-anxiety-disorder
- Bereits ≥ 2 Links: 17550, 15932, 15449, 15435, 15401, 15400. Nicht geprüft (Limit): 12373, 15041, 4764, 12368, 12363, 14787, 4757, 14472.

## Offen / Hinweise
- ma-lex-more auf den Buchstabenseiten (M: magnetresonanztomographie-mrt → /m/mrt/, C: computertomographie-ct → /c/ct/, M: mikrobiom → /d/darmflora/; EN analog) noch nicht gesetzt – beim nächsten Begriffsseiten-Lauf nachtragen.
- Reizdarmsyndrom 3051 enthält FAQ „Ist ein Reizdarm heilbar?“ – nach HWG-Regel der Begriffsseiten umformulieren („Kann man einen Reizdarm behandeln?“).
- Nächster Lauf Teil 2: die 17 nicht geprüften Beiträge abarbeiten.
- Fehler: keine.
