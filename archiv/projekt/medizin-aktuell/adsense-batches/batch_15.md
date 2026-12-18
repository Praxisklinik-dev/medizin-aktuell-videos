# Batch 15 – Prüflauf neuere Themenseiten (21.11.2026)

Lauf: 21.11.2026, ca. 00:15–00:22 UTC. Auftrag: 11 vorgegebene DE-Themenseiten (5–6 KB) plus EN-Gegenstück auf Standard prüfen (ma-faq, ma-warn, ≥ 3 verlinkte Quellen, ≥ 600 Wörter) und nur Fehlendes ergänzen. Teil B entfällt. Das Hauptprotokoll wurde nicht geändert.

Prüfbefund (alle 11 gleich): Seiten mit ca. 600–750 Wörtern, gut gegliedert. Es fehlten ma-faq und ma-warn. Die Quellen waren nur als Text angegeben, nicht verlinkt. Ein EN-Gegenstück gibt es zu keiner der Seiten (post_translations leer, per wp_search geprüft). Doppelungen: keine (keine Begriffsseite und kein Beitrag zum selben Thema).
Ergänzt je Seite, bestehender Text unverändert: Baustein „Wann zum Arzt?“ (ma-warn, 4–5 Warnzeichen, 112/116 117) und „Häufige Fragen“ (ma-faq, 4 Fragen), beide direkt vor „Verwandte Begriffe im Lexikon“. Dazu 3 verlinkte, per WebSearch geprüfte Quellen am Ende der vorhandenen Quellenliste. Methode: wp_replace_in_page mit expected_count 1 und expected_hash. Danach wp_verify_rendered_page: 200, .ma-faq vorhanden, index/follow.

| Datum | DE-ID | EN-ID | Thema | Ergebnis | Auffälligkeiten |
|---|---|---|---|---|---|
| 21.11.2026 | 5807 | – (keins) | Hidradenitis suppurativa | ma-warn + ma-faq + 3 Quellen (AWMF 013-012, NHS, BAD) ergänzt; 5.690→8.122 B | kein EN-Gegenstück |
| 21.11.2026 | 5809 | – | Periimplantitis | ergänzt; Quellen AWMF 083-023, PubMed EFP-Leitlinie, zm-online; 5.322→7.748 B | kein EN |
| 21.11.2026 | 6065 | – | Radiofrequenz-Hautstraffung | ergänzt; Quellen FDA RF-Microneedling, NiSV, BMUV-FAQ; 5.938→8.307 B | kein EN; Crumb verlinkt „Radiofrequenz-Microneedling“ statt „Radiofrequenz“ |
| 21.11.2026 | 6067 | – | Narben und Keloide | ergänzt; Quellen AWMF 013-030, AAD, Ärzteblatt; 5.704→8.124 B | kein EN |
| 21.11.2026 | 6069 | – | Zahnbrücke | ergänzt; Quellen G-BA Zahnersatz, NHS (2×); 5.674→8.021 B | kein EN |
| 21.11.2026 | 6071 | – | Zahnprothese | ergänzt; Quellen NHS, G-BA, patient.info; 5.982→8.160 B | kein EN |
| 21.11.2026 | 6352 | – | Oberarmstraffung | ergänzt; Quellen ASPS (2×), SGB V § 27; 5.679→7.956 B | kein EN |
| 21.11.2026 | 6353 | – | HIFU | ergänzt; Quellen PubMed Fabi 2015, NiSV, BMUV-FAQ; 5.797→8.063 B | kein EN |
| 21.11.2026 | 6354 | – | Dehnungsstreifen | ergänzt; Quellen Cochrane CD000066, PubMed BJD 2014, AAD; 5.638→7.887 B | kein EN |
| 21.11.2026 | 6355 | – | Zahnspange | ergänzt; Quellen G-BA KFO, SGB V § 29, NHS; 5.939→8.109 B | kein EN |
| 21.11.2026 | 6882 | – | Skinbooster | ergänzt; Quellen EU-MDR (EUR-Lex), FDA (2×); 5.674→7.913 B | kein EN |

Offen/Hinweise:
- Für alle 11 Seiten fehlen EN-Fassungen. Falls gewünscht, als eigene Aufgabe einplanen. In diesem Lauf wurde nichts neu angelegt.
- Rank-Math-Titel und -Beschreibungen sind vorhanden und wurden nicht geändert.
- Ein eigener Antwortabsatz (40–60 Wörter) wurde nicht ergänzt. Der vorhandene Absatz „Kurz erklärt“ erfüllt diese Funktion (50–70 Wörter).
- Cache-Header weiterhin max-age=2678400 (siehe Maßnahme 7 im Hauptprotokoll).
