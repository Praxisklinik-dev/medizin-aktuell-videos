# AdSense-Bereinigung – Batch 17 (Prüflauf, 21.11.2026)

Vorgabe: 11 neuere DE-Themenseiten (5–6 KB) + EN-Gegenstück prüfen; nur Fehlendes ergänzen (ma-faq, ma-warn, ≥ 3 verlinkte Quellen, ≥ 600 Wörter). Teil B entfiel.

Befund vorher (alle 11 gleich): Text ca. 550–700 Wörter, aber KEIN ma-faq, KEIN ma-warn, Quellen nur als Text ohne Links. Keine echte Doppelung gefunden. Für KEINE der 11 Seiten existiert ein EN-Gegenstück (post_translations leer, wp_search EN ohne Treffer).

Ergänzt je Seite (bestehender Text unverändert, per wp_replace_in_page, expected_count 1): Baustein „Wann zum Arzt?/Zahnarzt?“ (ma-warn) + „Häufige Fragen“ (ma-faq, 3–4 Fragen) vor „Verwandte Begriffe“ (+155–220 Wörter), dazu 3–4 per WebSearch geprüfte, verlinkte Quellen am Ende der Quellenliste. Danach wp_verify_rendered_page: alle Status 200, .ma-faq vorhanden, index.

| Datum | DE-ID | EN-ID | Thema | Ergebnis | Auffälligkeiten |
|---|---|---|---|---|---|
| 21.11.2026 | 12106 | – | Narbenkorrektur | ergänzt: ma-warn, ma-faq (4), 3 Quellen verlinkt (AWMF 013-030, NHS Scars, NHS Keloid) | kein EN-Gegenstück |
| 21.11.2026 | 12108 | – | Tattooentfernung | ergänzt: ma-warn, ma-faq (4), 3 Quellen verlinkt (BfS, BfR, NiSV § 5) | kein EN-Gegenstück; Themenüberschneidung mit Beitrag 12382 (Laser-Mythen 5), keine Doppelung |
| 21.11.2026 | 12110 | – | Dellwarzen | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (gesund.bund.de, Cochrane, NHS) | kein EN-Gegenstück |
| 21.11.2026 | 12112 | – | Zahnfüllungen | ergänzt: ma-warn, ma-faq (4), 3 Quellen verlinkt (gesundheit.gv.at, DGZMK/KZBV, SCENIHR) | kein EN-Gegenstück |
| 21.11.2026 | 12114 | – | Mundtrockenheit | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (NHS, gesundheit.gv.at, MSD Manual) | kein EN-Gegenstück |
| 21.11.2026 | 12544 | – | Fett-weg-Spritze | ergänzt: ma-warn, ma-faq (3), 4 Quellen verlinkt (FDA-Label, FDA Safety Communication, REFINE-1/-2) | kein EN-Gegenstück; FAQ nennt FDA-Warnhinweise zu Injektionen außerhalb des Kinns |
| 21.11.2026 | 12546 | – | Krätze | ergänzt: ma-warn, ma-faq (4), 3 Quellen verlinkt (RKI, gesund.bund.de EN, NHS) | kein EN-Gegenstück |
| 21.11.2026 | 12549 | – | Gingivitis | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (gesund.bund.de, AWMF 083-016, gesundheit.gv.at) | kein EN-Gegenstück; Überschneidung mit Begriffsseite 15359 Zahnfleischbluten (Symptom vs. Erkrankung, keine Doppelung) – ggf. gegenseitig verlinken |
| 21.11.2026 | 13499 | – | Hautalterung | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (AWMF 032-052OL, BfS, MSD Manual) | kein EN-Gegenstück |
| 21.11.2026 | 13503 | – | Inlays/Onlays | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (gesundheit.gv.at, DGZMK/KZBV, Morimoto 2016) | kein EN-Gegenstück |
| 21.11.2026 | 13505 | – | Zahnstein | ergänzt: ma-warn, ma-faq (3), 3 Quellen verlinkt (gesund.bund.de, AWMF 083-043, gesundheit.gv.at) | kein EN-Gegenstück |

Weitere Auffälligkeiten:
- Alle 11 Seiten ohne EN-Fassung → 11 EN-Seiten fehlen (nicht angelegt, da außerhalb des Batch-Auftrags).
- Die AWMF-Leitlinie 083-022 (mechanisches Biofilmmanagement, in 12549/13505 als Text zitiert) liegt im AWMF-Archiv als „abgelaufen“ – bei nächster Überarbeitung prüfen.
- Rank-Math-Titel/Beschreibungen waren bereits gesetzt (≤ 60/155 Zeichen), nicht geändert.
- Fehler: keine.
