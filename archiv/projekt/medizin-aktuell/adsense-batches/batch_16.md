# AdSense-Bereinigung – Batch 16 (Prüflauf, 21.11.2026)

Prüfkriterien: ma-faq, ma-warn (bei Krankheiten/Eingriffen), ≥ 3 verlinkte Quellen, ≥ 600 Wörter. Bei allen 10 DE-Seiten waren die Texte bereits lang genug (ca. 650–850 Wörter). Es fehlten jeweils FAQ, Warnzeichen-Baustein und verlinkte Quellen (die Quellen waren nur als Text angegeben). Ergänzt wurde per wp_replace_in_page (expected_count 1, expected_hash), bestehender Text blieb erhalten. Alle Seiten danach mit wp_verify_rendered_page geprüft: Status 200, Bausteine vorhanden.

| Datum | DE-ID | EN-ID | Thema | Ergebnis | Auffälligkeiten |
|---|---|---|---|---|---|
| 21.11.2026 | 6886 | – | Sofortimplantation | ergänzt: ma-warn, ma-faq (4), 3 verlinkte Quellen (ITI-Konsensus 2004, ITI-Datenbank, Buser 2017) | kein EN-Gegenstück gefunden |
| 21.11.2026 | 6888 | – | Keramikimplantate | ergänzt: ma-warn, ma-faq (4), 3 verlinkte Quellen (AWMF 083-039, DZZ 2024, AWMF 083-053) | kein EN-Gegenstück |
| 21.11.2026 | 8683 | – | PRP-Eigenbluttherapie | ergänzt: ma-warn, ma-faq (4), 3 verlinkte Quellen (Cochrane CD010071, PubMed Moraes 2014, PubMed Kanti 2018) | kein EN-Gegenstück; „Vampir-Lifting“ wird im Text korrekt als Werbebegriff eingeordnet |
| 21.11.2026 | 8685 | – | Lichen planus | ergänzt: ma-warn (ohne 112-Zeile), ma-faq (4), 3 verlinkte Quellen (NHS, BAD Haut, BAD oral) | kein EN-Gegenstück |
| 21.11.2026 | 8687 | – | Empfindliche Zähne | ergänzt: ma-warn, ma-faq (3), 3 verlinkte Quellen (PubMed Kanadischer Konsens, SDCEP, BSP) | kein EN-Gegenstück |
| 21.11.2026 | 8689 | – | Kreidezähne (MIH) | ergänzt: ma-warn, ma-faq (4), 3 verlinkte Quellen (PubMed Weerheijm 2001, EAPD 2022, BARMER Zahnreport 2021) | kein EN-Gegenstück |
| 21.11.2026 | 9788 | – | Aphthen | vorhandene Liste „Wann zum Arzt oder Zahnarzt?“ in ma-warn umgewandelt (Text unverändert, Zeile 116 117 ergänzt); ergänzt: ma-faq (4), 3 verlinkte Quellen (NHS, JCAD 2017, StatPearls) | kein EN-Gegenstück |
| 21.11.2026 | 11025 | – | Seborrhoische Keratose | vorhandene Liste „Wann zum Hautarzt?“ in ma-warn umgewandelt; ergänzt: ma-faq (4), 3 verlinkte Quellen (BAD, PCDS, patient.info) | kein EN-Gegenstück |
| 21.11.2026 | 11027 | – | Kiefernekrose | ergänzt: ma-warn, ma-faq (3), 3 verlinkte Quellen (AWMF 007-091, PubMed AAOMS 2022, ADA) | kein EN-Gegenstück; AWMF-Leitlinie 007-091 hat Stand 2018 (Aktualität prüfen) |
| 21.11.2026 | 11029 | – | Zahnarztangst | ergänzt: ma-warn, ma-faq (4), 3 verlinkte Quellen (AWMF 083-020, Uni Bern, zm-online) | kein EN-Gegenstück |

## Auffälligkeiten (nicht geändert)
- Für keine der 10 Seiten gibt es ein EN-Gegenstück: Polylang-Verknüpfung leer, wp_search ohne Treffer. Falls gewünscht, sollte ein eigener Lauf die EN-Fassungen anlegen.
- Alle Seiten enthalten JSON-LD (`<script type="application/ld+json">`) im Inhalt. Das ist harmlos, verstößt aber formal gegen die Regel „kein Skript im Inhalt“.
- Keine Praxisadressen, keine Werbung, keine Platzhalter- oder Weiterleitungsseiten gefunden.
- Cache-Header max-age=2678400 (31 Tage). Die Änderungen sind deshalb für Besucher eventuell erst verzögert sichtbar (bekannt, Maßnahme 7).
